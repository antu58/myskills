---
name: paico-design
description: >-
  PaiCo设计风格适用于派派协作及同类 AI 工作台的界面设计、实现和评审。覆盖深浅主题、跨端布局、表单、消息与异步反馈的视觉及无障碍规范。业务规则以项目为准。
  Use to design, build or review minimal cool-gray AI collaboration interfaces on Web, Electron, iOS, iPadOS and Android, including streaming chat, async decisions, device and account settings.
license: MIT
metadata:
  version: "2.3.1"
  display_name: "PaiCo设计风格"
  publisher: antu58
---

# PaiCo设计风格

先读目标项目的 `DESIGN.md`、`AGENTS.md` 和相关共用清单，复用主题令牌与现有组件。只管呈现和无障碍。业务冲突请产品用同一输入裁决应有和禁止的结果，别从示例猜默认值。

## 按场景查阅

- [视觉基础](references/DESIGN.md)与[视觉细节](references/visual-craft.md)涵盖配色、头像、边界、圆角、阴影和顶部提示。
- [跨端导航](references/cross-platform-craft.md#导航与布局)区分手机底栏、大屏侧栏与折叠切换。同篇查窗口、原生控件和表单。
- [主会话与话题](references/workspace-patterns.md#主会话与话题)、[输入与浮层](references/workspace-patterns.md#对话底部与异步活动)、[消息反馈](references/workspace-patterns.md#消息反馈)和[任务动态](references/workspace-patterns.md#任务与动态)。
- [设备与个人设置](references/workspace-patterns.md#设备与个人设置)、[登录换机](references/workspace-patterns.md#登录换机)、[添加来源](references/workspace-patterns.md#添加来源)、[模型选择](references/workspace-patterns.md#模型选择与继承)、[MCP 服务](references/workspace-patterns.md#mcp-服务)和[运营管理](references/workspace-patterns.md#运营管理)。

## 实现与评审

**改一处看一处。** 只验本次改动直接影响的页面、组件和状态。共享组件按实际受影响的用法扩测，不重拍整个应用。开源仓与商业仓的相同界面只拍一次，仅补拍两仓差异和商业专属页面。

在实际浏览器、桌面或原生端核对操作结果。例如保存失败后保留输入，焦点回到出错字段。按影响查空态、等待、重试、换账号、切页重开、键盘、触控和读屏。交代操作、实际差异与未验范围。

- **功能与防呆。** 用轻量交互脚本断言应用不闪退、页面不白屏、图片正常加载、核心按钮可点、无遮挡且不误触相邻控件、关键提示在可视区内，不逐步截图。
- **视觉抽样。** 只拍需要目检的关键差异，不设张数上限。用正交抽样选取默认态和核心交互后的画面，把边界条件叠加到少数关键态，例如在深色窄屏下用大字号展开面板。不穷举仓库、平台、主题、字号、横竖屏与操作步骤的全部组合。
- **逐张看图。** 验收 Agent 必须逐张打开截图，检查整体排版、对齐、留白和多余元素。
- **主观质感。** 安装到真机或本机，由人实际滑动，确认模糊、渐隐、动画顺滑度和手感。这些体验不做自动化截图，也不用像素或对比度断言。

## 仅用于宣传页

围绕用户能完成的一件事，用短句配真实界面特写展示过程和结果，保留一个清晰的下载入口。
