"""Offline CLI checks on synthetic OKF bundles. No project data or network required."""

import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
MODEL = "model-raw-requirements"
INDEX = '---\nokf_version: "0.3"\ntitle: 示例\ndescription: 订单流程\n---\n'
CONCEPT = "---\ntype: Reference\ndescription: 订单撤销流程与失败恢复\n---\n"
RULES = """# BR-ORDER-001
已完成订单不能重复撤销。来源为已批准的业务规则。
```mermaid
flowchart LR
  A --> B
```
```mermaid
sequenceDiagram
  A->>B: 查看
```
```mermaid
stateDiagram-v2
  Active --> Done
```
```mermaid
erDiagram
  User ||--o{ Order : owns
```
"""


def skill(name):
    return ROOT / "plugins" / name / "skills" / name


class Bundle(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.docs = self.root / "docs"
        self.docs.mkdir()
        self.index = self.docs / "index.md"
        self.index.write_text(INDEX + "* [规则](order.md) - 订单撤销流程\n", encoding="utf-8")
        self.order = self.docs / "order.md"
        self.order.write_text(CONCEPT + RULES, encoding="utf-8")

    def cli(self, plugin, *args, code=0):
        script = next((skill(plugin) / "scripts").glob("*.py"))
        result = subprocess.run([sys.executable, "-B", script, *args], cwd=self.root, capture_output=True, text=True)
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return json.loads(result.stdout) if "--json" in args else result.stdout

    def test_no_dispute_needs_no_invented_decision(self):
        out = self.cli(MODEL, "docs")
        self.assertIn("decisions=0 errors=0 warnings=0", out)
        self.assertEqual(self.cli("okf-generate", "docs", "--strict", "--json")["warnings"], 0)
        self.order.write_text(CONCEPT + RULES.replace("来源", "依据"), encoding="utf-8")
        self.assertIn("errors=0 warnings=0", self.cli(MODEL, "docs"))

    def test_only_require_diagrams_when_requested(self):
        self.order.write_text(CONCEPT + RULES.partition("```")[0], encoding="utf-8")
        self.assertIn("rules=1", self.cli(MODEL))
        self.assertIn("missing required model feature: state",
                      self.cli(MODEL, "--expect", "state,rules", code=1))
        self.order.write_text(CONCEPT + "详见 BR-ORDER-001。", encoding="utf-8")
        self.assertIn("missing required model feature: rules", self.cli(MODEL, code=1))

    def test_legacy_root_and_explicit_path(self):
        self.assertIn("errors=0 warnings=0", self.cli(MODEL))
        old = self.root / "old"
        self.docs.rename(old)
        self.docs.mkdir()
        old.rename(self.docs / "okf")
        (self.docs / "other.md").write_text("unrelated", encoding="utf-8")
        self.assertIn("files=2", self.cli(MODEL))
        self.index.write_text("---\nlayout: home\n---\n", encoding="utf-8")
        self.assertIn("files=2", self.cli(MODEL))
        self.assertIn("errors=0 warnings=0", self.cli(MODEL, "docs/okf/order.md"))

    def test_real_conflicts_and_duplicate_rules_still_fail(self):
        self.order.write_text(CONCEPT + RULES + "# DQ-001\n# DQ-001\n# BR-ORDER-001\n", encoding="utf-8")
        out = self.cli(MODEL, "docs", code=1)
        self.assertIn("duplicate business-rule ID", out)
        self.assertIn("duplicate decision ID", out)

    def test_draft_remains_searchable_but_is_not_authority(self):
        reviewed = 'verified:\n  - by: "human:reviewer"\n    at: "2026-02-01T00:00:00Z"\n'
        for name, status in (("a", "draft"), ("z", "stable"), ("old", "deprecated")):
            doc = CONCEPT.replace("type:", reviewed + "status: " + status + "\ntype:")
            (self.docs / f"{name}.md").write_text(doc, encoding="utf-8")
        result = self.cli("okf-consume", "docs", "--current", "--json")
        selected = result["concepts"]
        self.assertEqual([c["status"] for c in selected], ["stable", "stable", "draft"])
        self.assertEqual(selected[-1]["trust"], "human-reviewed")
        self.assertIn("draft", " ".join(selected[-1]["notes"]))
        self.assertIn("草稿", self.cli("okf-consume", "docs", "--grep", "订单", "--current"))

    def test_summary_can_be_shorter_than_the_concept(self):
        nested = self.docs / "sub"
        nested.mkdir()
        (nested / "order.md").write_text(CONCEPT + RULES, encoding="utf-8")
        (nested / "index.md").write_text("* [订单](order.md) - 撤销流程\n", encoding="utf-8")
        self.index.write_text(self.index.read_text(encoding="utf-8") + "* [子规则](sub/order.md) - 撤销\n", encoding="utf-8")
        report = self.cli("okf-audit", "docs", "--strict", "--json")
        self.assertEqual(report["findings"], [])
        self.order.write_text(CONCEPT + "\n".join(f"约束 {i}" for i in range(221)), encoding="utf-8")
        self.assertEqual(self.cli("okf-audit", "docs", "--strict", "--json")["findings"], [])

    def test_bundle_root_links_and_missing_root_index(self):
        sub = self.docs / "sub"
        sub.mkdir()
        self.order.rename(sub / "order.md")
        link = "* [规则](/sub/order.md) - 订单撤销流程与失败恢复\n"
        (sub / "index.md").write_text(link, encoding="utf-8")
        self.index.write_text(INDEX + link, encoding="utf-8")
        self.assertEqual(self.cli("okf-audit", "docs", "--strict", "--json")["findings"], [])
        self.index.unlink()
        self.assertEqual(self.cli("okf-audit", "docs", "--strict", "--json", code=1)["summary"]["medium"], 1)

    def test_active_compatibility_boundary_is_not_a_diary(self):
        self.order.write_text(CONCEPT + "兼容旧版接口至 2027 年 3 月，截止后拒绝旧请求。", encoding="utf-8")
        self.cli("okf-audit", "docs", "--strict")
        self.order.write_text(CONCEPT + "本次重构已移除旧入口。", encoding="utf-8")
        self.cli("okf-audit", "docs", "--strict", code=1)

    def test_audit_keeps_structural_blocks(self):
        self.index.write_text(INDEX, encoding="utf-8")
        self.assertEqual(self.cli("okf-audit", "docs", "--strict", "--json", code=1)["summary"]["high"], 1)
        self.index.unlink()
        self.assertEqual(self.cli("okf-audit", "docs", "--strict", "--json", code=1)["summary"]["medium"], 1)


class Distribution(unittest.TestCase):
    def test_active_plugins_keep_paths_and_versions_in_sync(self):
        market = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text(encoding="utf-8"))
        for plugin in market["plugins"]:
            name = plugin["name"]
            if name == "suben":
                continue
            base = ROOT / plugin["source"]["path"]
            manifest = json.loads((base / ".codex-plugin/plugin.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["name"], name)
            self.assertEqual(base / manifest["skills"] / name, skill(name))
            text = (skill(name) / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn(f'version: "{manifest["version"]}"', text)

    def test_design_and_document_reference_links(self):
        base = skill("paico-design")
        for doc in (*base.rglob("*.md"), skill("okf-consume") / "SKILL.md"):
            for target in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
                if "://" in target:
                    continue
                path, _, anchor = target.partition("#")
                linked = doc.parent / path if path else doc
                self.assertTrue(linked.is_file(), target)
                if anchor:
                    headings = re.findall(r"^#+ (.*)$", linked.read_text(encoding="utf-8"), re.M)
                    self.assertIn(anchor, [h.lower().replace(" ", "-") for h in headings], target)


if __name__ == "__main__":
    unittest.main()
