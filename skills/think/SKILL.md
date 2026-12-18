---
name: think
description: 比较有实质取舍的产品或技术方案，形成设计决策或实施交接。仅整理提示词用 goal-prompt。
---

# 方案判断

从当前实现、合同和用户目标确认约束。弄清原设计保护了什么、妨碍了什么，区分历史动机与推测。涉及外部能力时对照项目实际版本和官方依据。

用相同标准比较可行方案。以最直接的实现为参照，考虑状态归属、调用方成本、失败如何发现与恢复。若结论取决于某个假设，优先用安全、已授权的小实验验证。只提出会改变决定的选项。

给出推荐、关键取舍、什么证据会改变判断，以及如何验证。大型任务按能独立验证的结果分阶段，写清合同变化、前提和每阶段的验收依据。决策改变时同步修订受影响的阶段并说明原因。只要方案就保持只读，有实施授权就按已定方向继续。方案认可不扩大发布或外部操作权限。

按问题查阅 [价值判断](references/mode-evaluation.md)、[需求取舍](references/mode-triage.md)、[系统与 Agent 设计](references/system-design.md)、[产品实验](references/product-experiments.md) 或 [历史决策](references/durable-context.md)。

> 来源：基于 [Tw93 / Waza 的 think 技能](https://github.com/tw93/Waza/tree/main/skills/think) 改编，形状比较的做法参考 [Cursor pstack 的 architect](https://github.com/cursor/plugins/tree/main/pstack/skills/architect)。保留 Tw93 的 [MIT 版权声明](LICENSE)。
