---
name: okf-audit
description: Audit and optionally refine a Chinese-first Open Knowledge Format (OKF) v0.3 documentation bundle (and companion READMEs) for code-to-doc drift, concise positive phrasing, removal of historical/process noise and one-off acceptance diaries, preservation of critical architectural/security redlines, and cross-file consistency. Part 3 of the OKF v0.3 suite alongside okf-generate (write/validate) and okf-consume (read-only Q&A). Use when asked to review documentation quality, check whether docs drifted from code, clean up verbose or AI-generated docs, or enforce team writing standards.
license: MIT
metadata:
  version: "0.3.3"
  spec: "OKF v0.3"
  publisher: antu58
---

# OKF v0.3 项目文档质量与一致性检验

默认只读，中文报告。明确获准修正时才改写。先比对项目实际入口和规则，按需查[判据](references/rubric.md)。

## 核心检验原则

1. **以当前事实为准，防偏移**：文档必须反映仓库当前真实的代码、配置、部署路径与产品形态；未落地的远期规划必须明确标注为规划，不与现状混写。
2. **正向描述目标与能力，去过程噪音**：直接说清“是什么、做什么、怎么运作”，清除“以前怎样/现在改为怎样”“本次重构删除了 XX”等一次性过程说明，以及一次性日期验收流水账和阶段性汇报口吻。
3. **只清噪音，绝不误删核心红线**：必须严格区分“无用逆向废话”和“必须强调的硬性红线”（安全准入、数据保护、架构边界、禁止旁路或破坏性操作），红线要保留且表达直白有力。
4. **结论先行，精炼紧凑**：开篇直奔定位与核心契约，同一事实在权威概念文档写清，其余文件用链接引用，避免跨文件重复或互相矛盾。
5. **诚实联动 OKF 元数据**：不伪造 `verified`；仅在实质修改语义时更新 `generated`，纯排版与措辞精简不无故篡改原署名；索引简介可准确精简 `description`。

## 初筛

定位带 OKF 元数据的根索引、相关 README 和真实调用点。

从本 Skill 目录运行轻量启发式扫描脚本，快速收集客观信号：

```bash
python3 "$SKILL_DIR/scripts/audit.py" "$BUNDLE_ROOT" --repo-root "$REPO_ROOT"
```

`--json` 输出结构化结果。`--strict` 拦高、中级问题。简介由人核对权限与例外，脚本不按字面或篇幅打分。漏收概念、缺失目录索引仍会拦。

若同环境存在 `okf-generate` 的 `validate.py`，同时执行一次严格规范校验，把结构问题纳入同一份巡检结论：

```bash
python3 "$OKF_GENERATE_DIR/scripts/validate.py" --strict "$BUNDLE_ROOT"
```

## 复核

- 沿同一示例核生产、消费、授权和撤回。先查会让人做错事的差异，尤其是已删除入口、旧默认、命令和权限。规划与现状分清。
- 复核索引与正文的主体、条件和例外。同一约束只写一次。绑定 `sources` 与脚注，标出过期核验。删流水账时保留仍有效的兼容期限和决策依据。
- 按风险给出位置、实际影响与最小改法。获准后同步受影响的索引、README 和简短倒序日志，重跑结构和内容检查。说明剩余分歧与未验证范围。
