---
name: model-raw-requirements
description: Turn fragmented or conflicting requirements into a traceable OKF v0.3 business model. Use for project scoping, reconciling stakeholder sources, modeling workflows and deciding which behavior is approved before design.
license: MIT
metadata:
  version: "0.2.2"
  publisher: antu58
---

# 碎片需求业务建模

先还原一个真实用户想完成的事。用 `okf-generate` 的 OKF v0.3 约定，默认用简体中文。遵守项目约束、用户指定的来源和交付范围。

## 先看事实和分歧

- 查原文、附件、工单和实际行为。结论就地标来源位置、日期或版本。区分已确认、推断、草案默认、冲突和未定。技术方案、原型和默认值不能代替业务授权。
- 同一输入出现相反预期，只暂停争议部分。产品在原任务给出应发生和绝不能发生的例子。没有争议就不造决策项。
- 从动作追到谁收到、哪里可见、下次是否生效。配置怎么查看、修改、撤回？失败或取消后谁能恢复？例如撤销订单后重开仍显示已撤销，晚到的通知不能重复扣款。

## 按需建模

用可验证的规则写清角色、条件、结果、禁止结果和例外。保留既有编号，新增可用 `BR-ORDER-001`，真实争议用 `DQ-001`。每条事实只维护一处，其他地方链接。若删掉图不影响理解或裁决，就省掉图。

- 分支多时画流程。跨主体且先后顺序关键时画时序，分开已发送、已收到和已完成。
- 有独立生命周期才画状态，区分主任务与子结果。只有归属、数量或持久关系容易混淆时才画实体关系。
- 用户明确要全套时按约交付。复杂情况查[建模要点](references/modeling-patterns.md)。交付前用同一例子贯穿规则与所选图，核对异常、权限、重试和终止。

## 写入与校验

沿用已指定或已有的 OKF 根，包括 `docs/okf/`，新项目默认 `docs/`。保留未知元数据、现有链接和非 OKF 原件。按 `okf-generate` 维护索引、来源脚注和变更记录。

运行 [业务校验](scripts/validate_business_model.py) `<根目录>`。默认查规则定义、冲突编号、链接与代码围栏。需要图时显式传 `--expect process,sequence,state,erd,rules` 的适用子集。其他编号约定按原项目核对。再用 `okf-generate` 校验包结构。脚本看不到原始授权，逐条核实争议、依据和实际结果。缺来源或工具就明确缺口，不补造结论。
