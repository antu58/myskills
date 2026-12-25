"""在目标 Git 项目根离线检查测试索引、清单、脚本引用和记录隔离。"""

import argparse
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote

sys.dont_write_bytecode = True
import runs

TESTS = runs.TESTS
CHARTER = Path("TESTING.md")
INDEX = TESTS / "index.md"
ENV = TESTS / "shared/environment.md"
ENVIRONMENTS = TESTS / "environments"
COMMON = {"shared", "fixtures", "environments", "__pycache__", "node_modules"}
LAYERS = ("api", "ui", "e2e", "evals")
SUFFIXES = set(".py .sh .bash .zsh .fish .ps1 .bat .cmd .js .jsx .mjs .cjs "
               ".ts .tsx .mts .cts .rb .pl .php .lua".split())
DIRECTORY = re.compile(r"^\|\s*`(?:\./|tests/)?([\w.-]+)/`\s*\|")
LINK = re.compile(r"\[[^\]]*\]\(\s*<?([^\s)>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
# 文档内的命令按项目根执行；技术层短路径相对所属模块。排除 URL 与路径片段。
PATH = re.compile(r"(?<![\w./:-])(?:[\w@+.-]+/)+[\w@+.-]+(?![\w@+./-])")
ITEM = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")
MARK = re.compile(r"\[(自动|实拍复核|人工必核)\]")


def is_script(path):
    return (path.name != "__init__.py" and not path.name.endswith(".d.ts")
            and (path.suffix.lower() in SUFFIXES or os.access(path, os.X_OK)))


def lines(text):
    """保留行号，不把注释或示例代码块当作登记和清单。"""
    text = re.sub(r"<!--.*?-->", lambda m: "\n" * m[0].count("\n"), text, flags=re.S)
    fence = None
    for num, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith(("```", "~~~")):
            token = line.lstrip()[:3]
            fence = None if token == fence else fence or token
        else:
            yield num, line.strip(), bool(fence)


class Audit:
    def __init__(self):
        self.errors = []
        self.warnings = []

    def target(self, base, name, where, script=False):
        path = Path(os.path.normpath(base / name))
        if (path.is_absolute() or ".." in path.parts or {".local", ".runs"}.intersection(path.parts)
                or path.resolve() != path.absolute()):
            self.errors.append(f"{where}：路径越界、私有或经过软链：{path}")
        elif not (path.is_file() if script else path.exists()):
            self.errors.append(f"{where}：{'脚本' if script else '链接目标'}不存在：{path}")
        return path

    def references(self, line, doc, where, module, code):
        refs = set()
        for link in ([] if code else LINK.findall(line)):
            if re.match(r"(?:[a-zA-Z][\w+.-]*:|//|#)", link):
                continue
            name = unquote(re.split(r"[#?]", link)[0])
            refs.add(self.target(doc.parent, name, where))
        if not code and doc == INDEX:
            directory = DIRECTORY.match(line)
            if directory and not (TESTS / directory[1]).is_dir():
                self.errors.append(f"{where}：模块目录不存在：tests/{directory[1]}/")
        if doc == CHARTER:
            return refs
        for token in PATH.findall(LINK.sub("", line)):
            path = Path(token.rstrip("."))
            if len(path.parts) < 2:
                continue
            root = path.parts[0]
            base = Path()
            if root == "..":
                base = doc.parent
            elif module and root in LAYERS:
                base = module
            # 无扩展名的入口也须显式登记；目录示例以 / 结尾。
            in_layer = root in LAYERS or (root == "tests" and any(p in LAYERS for p in path.parts[:-1]))
            if in_layer or path.suffix.lower() in SUFFIXES:
                refs.add(self.target(base, path, where, script=True))
        return refs

    def document(self, doc, module=None, checklist=False):
        refs = set()
        if not doc.is_file() or doc.resolve() != doc.absolute():
            self.errors.append(f"缺少普通文件或经过软链：{doc}")
            return refs
        text = doc.read_text(encoding="utf-8-sig")
        if doc == CHARTER and not 80 <= len(text.splitlines()) <= 150:
            self.warnings.append("TESTING.md 建议保持 80–150 行，只放流程和目录导航")
        items = 0
        table = False
        for num, line, code in lines(text):
            where = f"{doc}:{num}"
            found = self.references(line, doc, where, module, code)
            refs.update(found)
            if not checklist or code:
                continue
            # 每个列表项或 Markdown 表格数据行是一条用例。
            row = line.startswith("|")
            data = row and table and not re.fullmatch(r"[|\s:-]+", line)
            table = row
            if not (ITEM.match(line) or data):
                continue
            items += 1
            marks = MARK.findall(line)
            if len(marks) != 1:
                self.errors.append(f"{where}：每项须有且仅有一个覆盖标记 [自动] / [实拍复核] / [人工必核]")
            elif marks == ["自动"] and not (any(p.suffix != ".md" for p in found)
                                         or re.search(r"`[^`]+`", line.partition("[自动]")[2])):
                self.errors.append(f"{where}：[自动] 缺脚本路径或反引号内的原生选择器")
        if checklist and not items:
            self.errors.append(f"{doc}：缺少测试清单条目")
        return refs

    def registered(self, folder, owner, entries):
        if folder.is_symlink() or (folder.exists() and not folder.is_dir()):
            self.errors.append(f"非普通清单目录：{folder}")
            return []
        docs = sorted(folder.glob("*.md"))
        for doc in docs:
            if doc not in entries:
                self.errors.append(f"{owner}：未登记 {doc}")
        return docs

    def module(self, module, entries):
        index = module / "index.md"
        if index not in entries:
            self.errors.append(f"{INDEX}：未登记 {index}")
        refs = self.document(index, module)
        docs = self.registered(module / "checklists", index, refs)
        common = module / "checklist.md"
        if common.exists() or not docs:
            if common not in entries:
                self.errors.append(f"{INDEX}：未登记 {common}")
            docs.append(common)
        for doc in docs:
            refs.update(self.document(doc, module, checklist=True))
        for layer in LAYERS:
            folder = module / layer
            if folder.is_symlink():
                self.errors.append(f"脚本目录不可为软链：{folder}")
                continue
            for parent, files in runs.public_tree(folder):
                for name in sorted(files):
                    path = parent / name
                    if is_script(path) and path not in refs:
                        self.errors.append(f"孤儿脚本：{path}；请在所属模块索引或清单中引用")

    def project(self):
        if INDEX not in self.document(CHARTER):
            self.errors.append(f"{CHARTER}：缺少到 {INDEX} 的相对链接")
        entries = self.document(INDEX)
        for required in (CHARTER, ENV):
            if required not in entries:
                self.errors.append(f"{INDEX}：缺少到 {required} 的相对链接")
        self.document(ENV)
        if not TESTS.is_dir():
            return
        for doc in self.registered(ENVIRONMENTS, INDEX, entries):
            self.document(doc, checklist=True)
        for module in sorted(TESTS.iterdir()):
            if module.name.startswith(".") or module.name in COMMON or not module.is_dir():
                continue
            if module.is_symlink():
                self.errors.append(f"不检查软链模块：{module}")
                continue
            self.module(module, entries)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--strict", action="store_true", help="警告也判失败")
    args = parser.parse_args()
    audit = Audit()
    try:
        runs.verify()
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError) as exc:
        audit.errors.append(f"Git 隔离检查失败：{exc}")
    try:
        if not TESTS.is_symlink():
            audit.project()
    except (OSError, ValueError, RuntimeError) as exc:
        audit.errors.append(f"无法检查文档或目录：{exc}")
    for label, messages in (("错误", audit.errors), ("警告", audit.warnings)):
        for msg in messages:
            print(f"{label}：{msg}")
    print(f"汇总：{len(audit.errors)} 个错误，{len(audit.warnings)} 个警告")
    return int(bool(audit.errors or (args.strict and audit.warnings)))


if __name__ == "__main__":
    sys.exit(main())
