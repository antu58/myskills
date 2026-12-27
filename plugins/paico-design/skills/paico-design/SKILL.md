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

沿用户动作核实际结果。能否看到、修改、撤回，切页重开是否仍正确？例如保存失败后，留住输入并回到出错字段，不能只看成功提示。按影响验证空态、等待、重试、换账号与焦点恢复。用实际浏览器、桌面或原生端查深浅主题、宽窄屏、长文案、大字号、键盘、触控和读屏。截图只证明画面，交代操作、实际差异与未验范围。

## 仅用于宣传页

围绕用户能完成的一件事，用短句配真实界面特写展示过程和结果，保留一个清晰的下载入口。
