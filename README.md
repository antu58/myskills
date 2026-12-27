# Antu58 My Skills

这是一个公开的 ChatGPT、Codex 与 Antigravity Skill Marketplace：[github.com/antu58/myskills](https://github.com/antu58/myskills)。

仓库中的每个 Skill 都使用同名的独立 Plugin 打包，可以按需安装、更新和卸载。后续新增的 Skill 也会继续发布到这个 Marketplace，不需要为每个 Skill 单独注册仓库。

## Skill 列表

| Plugin / Skill | 作用 | 典型用途 |
| --- | --- | --- |
| `okf-generate` | 按 **OKF v0.3** 规范创建、更新、迁移和校验中文优先的项目文档包，内置来源溯源、AI/人工核验分级、生命周期与过期管理（纯 Markdown，不生成预览网页）。 | 架构文档、服务/API/数据/事件文档、Runbook、ADR、项目知识库维护与迁移。 |
| `okf-consume` | 只读检索与问答 **OKF v0.3**（并兼容 v0.1/v0.2）项目知识库，自带扫描脚本精准定位概念，自动汇报可信层级、状态、过期提示、冲突裁决与知识盲区。 | 查阅项目文档、排查过期/未核验文档、带来源依据的知识库问答。 |
| `okf-audit` | **OKF v0.3 三件套第三部分**：检验项目文档与代码是否偏移、清理历史过程噪音与一次性验收流水账、保护核心红线，并核对跨文件摘要与 README 一致性。 | 文档质量评审、防代码偏移巡检、精简 AI 生成的冗长文档并复验。 |
| `model-raw-requirements` | 将零散、非正式或互相冲突的需求材料整理为可评审、可追溯的 OKF v0.3 业务模型（依赖 `okf-generate`）。 | 从文档、表格、会议记录、聊天和利益相关者陈述中提炼范围、角色、流程、时序和状态模型。 |
| `suben`（溯本） | 主动调用后以第一性原理审视问题，补足领域知识与原始证据，比较方案并独立验证；实施决策由用户确定。 | 重新定义问题、追溯系统因果、评估方案及长期代价。 |
| [PaiCo设计风格](plugins/paico-design/skills/paico-design/SKILL.md)（`paico-design`） | 极微冷灰双画布、浅深主题和原生导航，覆盖 Web、Electron、iOS / iPadOS 和 Android。 | 设计与评审会话、异步任务、项目、设备、账号授权、模型选择和 MCP 服务。 |

**迁移说明**：工程测试与工程运维已移至独立仓库，不再由此 Marketplace 分发。已安装旧插件的用户请先卸载旧版，再按需安装：

- [工程测试 · `antu58/engineering-test`](https://github.com/antu58/engineering-test)：`npx skills add antu58/engineering-test`
- [工程运维 · `antu58/engineering-ops`](https://github.com/antu58/engineering-ops)：`npx skills add antu58/engineering-ops`

## 首次安装

### 1. 注册 Marketplace

每台机器只需执行一次：

```bash
codex plugin marketplace add antu58/myskills
```

注册后的 Marketplace 名称是 `antu58-myskills`。

### 2. 按需安装 Skill

安装 OKF v0.3 三件套（写 + 查 + 检）：

```bash
codex plugin add okf-generate@antu58-myskills
codex plugin add okf-consume@antu58-myskills
codex plugin add okf-audit@antu58-myskills
```

安装原始需求建模 Skill：

```bash
codex plugin add model-raw-requirements@antu58-myskills
```

安装溯本 Skill：

```bash
codex plugin add suben@antu58-myskills
```

安装 PaiCo设计风格 Skill：

```bash
codex plugin add paico-design@antu58-myskills
```

安装完成后请创建一个新的 Codex 任务，让 Codex 加载新安装的 Skill。

### 3. 检查安装状态

```bash
codex plugin marketplace list
codex plugin list --marketplace antu58-myskills
```

## 更新

刷新 Git Marketplace 后重新执行 `codex plugin add`：

```bash
codex plugin marketplace upgrade antu58-myskills
codex plugin add okf-generate@antu58-myskills
codex plugin add okf-consume@antu58-myskills
codex plugin add okf-audit@antu58-myskills
codex plugin add model-raw-requirements@antu58-myskills
codex plugin add suben@antu58-myskills
codex plugin add paico-design@antu58-myskills
```

## 卸载

```bash
codex plugin remove okf-generate@antu58-myskills
codex plugin remove okf-consume@antu58-myskills
codex plugin remove okf-audit@antu58-myskills
codex plugin remove model-raw-requirements@antu58-myskills
codex plugin remove suben@antu58-myskills
codex plugin remove paico-design@antu58-myskills
```

如果不再需要这个 Marketplace：

```bash
codex plugin marketplace remove antu58-myskills
```

## 使用示例

```text
$okf-generate 为当前项目创建或更新中文 OKF v0.3 项目文档。
$okf-consume 从当前 OKF 文档库查询订单服务的鉴权逻辑，并说明是否已人工核验或过期。
$okf-audit 巡检当前项目的 OKF 文档与 README，找出与代码偏移、历史过程噪音或流水账并给出修改建议。
$model-raw-requirements 将这些零散需求整理为可评审的业务模型。
$suben 补足领域知识与原始证据，从目标和基本事实推导方案，提出独立验证办法。
$paico-design 按 PaiCo设计风格评审桌面、网页和手机的会话、任务、设备与账号页，检查深浅主题、界面边界、原生导航与异步反馈。
```

`okf-generate`、`okf-consume`、`okf-audit` 和 `model-raw-requirements` 也可以通过直接描述想要的结果，由 Agent 根据 Skill 的 `description` 自动选择工作流。

## 从旧版 `okf-project-docs` 迁移

早期版本将 OKF 文档规则打包在单体 `okf-project-docs`（OKF v0.1 + 静态预览网页）中。现已升级至 **OKF v0.3**，移除预览网页并按官方模式拆分为 `okf-generate` 与 `okf-consume`。如果仍安装着旧版，请执行：

```bash
codex plugin marketplace upgrade antu58-myskills
codex plugin remove okf-project-docs@antu58-myskills
codex plugin add okf-generate@antu58-myskills
codex plugin add okf-consume@antu58-myskills
codex plugin add model-raw-requirements@antu58-myskills
```

## 维护与新增 Skill

每个 Skill 使用一个同名 Plugin：

```text
plugins/<plugin-name>/.codex-plugin/plugin.json
plugins/<plugin-name>/skills/<skill-name>/SKILL.md
```

新增 Skill 时，在 `.agents/plugins/marketplace.json` 中增加对应 Plugin 条目。更新现有 Skill 时，修改对应 Plugin 内容、更新 Plugin 版本，然后提交并推送 Git。

## 仓库结构

```text
.agents/plugins/marketplace.json
plugins/okf-generate/.codex-plugin/plugin.json
plugins/okf-generate/skills/okf-generate/
plugins/okf-consume/.codex-plugin/plugin.json
plugins/okf-consume/skills/okf-consume/
plugins/okf-audit/.codex-plugin/plugin.json
plugins/okf-audit/skills/okf-audit/
plugins/model-raw-requirements/.codex-plugin/plugin.json
plugins/model-raw-requirements/skills/model-raw-requirements/
plugins/suben/.codex-plugin/plugin.json
plugins/suben/skills/suben/
plugins/paico-design/.codex-plugin/plugin.json
plugins/paico-design/skills/paico-design/
```

## 本地回归

在仓库根运行 `python3 -B -m unittest discover -s tests -v`，用临时知识包复核需求建模、生成、检索、审计与设计引用。YAML 解析沿用脚本已有的 PyYAML 或 Ruby Psych。

## License

MIT。第三方组件说明见 `THIRD_PARTY_NOTICES.md`。
