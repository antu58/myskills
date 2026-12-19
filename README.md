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
| `engineering-test`（工程测试） | 按需求风险和变更影响选测，复用原生测试工具；临时记录按次隔离、默认不进 Git。 | 建立 `TESTING.md` 入口、定向回归、发布验收与按次清理。 |
| `engineering-ops`（工程运维） | 核对连接与授权，只读排障，备份后受控变更并独立核验。 | 建立 `OPS.md` 入口、隔离本地凭据与记录、升级与发布前核对。 |
| `ui-auto-test`（UI自动化测试） | 跨端全交互自动化 UI 回归与视觉验收：代码驱动快速全链路回归、测试与人工验收存储物理隔离、登录态复用、严禁新建多台僵尸模拟器，并强制逐张真实截图目视复核。 | Android / iOS / Web / Electron 自动化 UI 回归测试、多视口深浅双语截图验收、测试隔离改造。 |
| `flow-closure-audit`（业务逻辑闭环审查） | 三段式多端业务闭环独立审查：先严格只读逐页盘点功能与业务流、按实证分级揪出断链/状态冲突/三端不一致与文档漂移，确认真问题后隔离修复并正向反哺文档。 | 阶段性重构体检、全端业务闭环排查、多端一致性审查与文档对齐。 |
| [PaiCo设计风格](plugins/paico-design/skills/paico-design/SKILL.md)（`paico-design`） | 极微冷灰双画布、浅深主题和原生导航，覆盖 Web、Electron、iOS / iPadOS 和 Android。 | 设计与评审会话、异步任务、项目、设备、账号授权、模型选择和 MCP 服务。 |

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

安装工程测试与运维入口（可分别安装）：

```bash
codex plugin add engineering-test@antu58-myskills
codex plugin add engineering-ops@antu58-myskills
```

安装研发设计、审查与验收三件套（PaiCo设计风格 + 闭环审查 + UI 自动化测试）：

```bash
codex plugin add paico-design@antu58-myskills
codex plugin add flow-closure-audit@antu58-myskills
codex plugin add ui-auto-test@antu58-myskills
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
codex plugin add engineering-test@antu58-myskills
codex plugin add engineering-ops@antu58-myskills
codex plugin add paico-design@antu58-myskills
codex plugin add flow-closure-audit@antu58-myskills
codex plugin add ui-auto-test@antu58-myskills
```

## 卸载

```bash
codex plugin remove okf-generate@antu58-myskills
codex plugin remove okf-consume@antu58-myskills
codex plugin remove okf-audit@antu58-myskills
codex plugin remove model-raw-requirements@antu58-myskills
codex plugin remove suben@antu58-myskills
codex plugin remove engineering-test@antu58-myskills
codex plugin remove engineering-ops@antu58-myskills
codex plugin remove paico-design@antu58-myskills
codex plugin remove flow-closure-audit@antu58-myskills
codex plugin remove ui-auto-test@antu58-myskills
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
$flow-closure-audit 先严格只读逐页排查当前项目各端的业务逻辑闭环与三端不一致，输出分级问题报告。
$engineering-test 根据本次变更选测并定向回归，汇报证据和未覆盖风险，临时记录不要进 Git。
$engineering-ops 发布前只读核对目标环境、版本差异与备份可恢复性，列出阻塞项和最小补齐步骤。
$ui-auto-test 为当前端编写隔离的全交互自动化 UI 回归测试，导出深浅双语与双视口真实截图并逐张目视复核。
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
plugins/engineering-test/.codex-plugin/plugin.json
plugins/engineering-test/skills/engineering-test/
plugins/engineering-ops/.codex-plugin/plugin.json
plugins/engineering-ops/skills/engineering-ops/
plugins/ui-auto-test/.codex-plugin/plugin.json
plugins/ui-auto-test/skills/ui-auto-test/
plugins/flow-closure-audit/.codex-plugin/plugin.json
plugins/flow-closure-audit/skills/flow-closure-audit/
plugins/paico-design/.codex-plugin/plugin.json
plugins/paico-design/skills/paico-design/
```

## License

MIT。第三方组件说明见 `THIRD_PARTY_NOTICES.md`。
