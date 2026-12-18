---
name: hunt
description: 定位已发生的故障、性能回退、异常费用或 CI 失败，按授权修复。只查状态用 check，主动多轮调优用 optimize。
---

# 故障定位

从用户看到的偏差追到最早出错的决策。核对实际版本、配置和输入，优先复现原入口。偶发问题用同一请求或会话的事件顺序还原现场。无法复现时可沿日志、合同和调用链继续，区分观察与推断。只问原因就交诊断。

选最能区分候选原因的检查。证据不支持原假设时换方向，允许多个原因并存。分清合法状态被处理错，还是上游产生了非法状态。修复放在能阻止错误结果的地方，核对确实共用该机制的入口。

有条件时让同一场景在旧版因目标错误失败、修复后通过，再验证受影响的正常路径。已有有效回归就复用。说明根因、用户可感知的结果及未验证部分。

重启、重装或部署前保存现场证据。扣费、写入或发送结果未知时先核实原操作，避免重复执行。排障不扩大操作权限。

## 按症状查阅

- [执行版本、缓存与反复故障](references/failure-patterns.md)
- [缺日志或原生卡顿](references/logging-techniques.md)
- [跨服务耗时、成本与关键路径](references/performance-diagnosis.md)
- [CI 负载与偶发失败](references/ci-maintenance.md)
- [PDF、字体与打印](references/rendering-debug.md) · [输入法与编码](references/ime-unicode.md)

> 来源：基于 [Tw93 / Waza 的 hunt 技能](https://github.com/tw93/Waza/tree/main/skills/hunt) 改编，步骤参考 [Cursor pstack 的修 Bug 手册](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/bug-fix.md)。保留 Tw93 的 [MIT 版权声明](LICENSE)。
