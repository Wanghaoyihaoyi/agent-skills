---
name: work-duck
description: "手动开启开工鸭：按任务选用开发手册和协作规则。用于用户点名开工鸭、/work-duck，或要求按这套方式工作。"
disable-model-invocation: true
---

# 开工鸭

按目标选用下方手册。小改直接做，复杂任务围绕关键依赖和验收结果安排工作。已有明确方向就继续，出现会改变结果的取舍再比较方案。长任务或无人值守时，用 [决策日志](references/decision-log.md) 留下恢复工作所需的信息。

主代理核对结果和证据。只在有分工价值且允许委派时派发工作。子代理任务说明开头指向 [worker.md](worker.md) 的绝对路径，再写明范围、依据和验收标准。较大改动交给未参与编写的独立审查者。跨厂商审查需相应授权。

遵守用户和项目的授权范围。要求持续推进不会新增合并、部署、生产访问、删除数据、外发或付费权限。优先完成不受阻的部分，交付时说明实际影响、证据、尚缺的验证和必要决定。

改编自 Lauren Tan 的 [pstack / poteto-mode](https://github.com/cursor/plugins/tree/main/pstack)，保留 [MIT 许可证](LICENSE)。

## 原则

遇到具体问题再查 [设计取舍](principles/core.md)、[架构与状态](principles/architecture.md)、[验证与度量](principles/verification.md) 或 [协作分工](principles/delegation.md)。

## 手册

| 情况 | 手册 |
| --- | --- |
| 只问原因、怎么运作、为什么这样设计，不改代码 | `playbooks/investigation.md` |
| 报错、不动作、回归、偶发失败，要修 | `playbooks/bug-fix.md` |
| 一次性的慢、卡、贵 | `playbooks/perf-issue.md` |
| 对一个可测指标持续优化到目标 | `playbooks/hillclimb.md` |
| 进程正在出问题，要抓现场 | `playbooks/runtime-forensics.md` |
| 已有日志、追踪、堆快照等产物，从中诊断 | `playbooks/trace-forensics.md` |
| 做新功能、新行为 | `playbooks/feature.md` |
| 改结构不改行为 | `playbooks/refactoring.md` |
| 要定一个设计或行为分歧 | `playbooks/prototype.md` |
| 迁移界面，要像素级一致 | `playbooks/visual-parity.md` |
| 已有 diff 或 PR，问对不对、是不是在打补丁 | `playbooks/review.md` |
| 改完有没有用、真机或用户可见效果验收 | `playbooks/acceptance.md` |
| 提示词、人设、技能等的前后对照评测 | `playbooks/eval.md` |
| 新建或修改技能、规则文档 | `playbooks/authoring-a-skill.md` |
| 只要多阶段或多 PR 计划，不实施 | `playbooks/multi-phase-plan.md` |
| 给了完成条件，要求一直做到完成 | `playbooks/autonomous-run.md` |
| 接手别人或上一轮没做完的工作 | `playbooks/session-pickup.md` |
| 用户明确要求暂停、收尾留档 | `playbooks/pause-safely.md` |
| 开 PR（其他手册的最后一步） | `playbooks/opening-a-pr.md` |
| 盯 PR、CI、评审意见 | `playbooks/babysit.md` |
| 合入、部署、发布 | `playbooks/shipping.md` |
| 清理工作树、模拟器、磁盘 | `playbooks/worktree-cleanup.md` |
| 大型、跨领域、无人值守，或以上都不合适 | `playbooks/figure-it-out.md` |
