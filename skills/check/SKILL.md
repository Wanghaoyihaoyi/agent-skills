---
name: check
description: 核对 PR、CI 或发布状态，按授权提交、推送、发布或维护队列。追查失败根因用 hunt，审代码用 code-review。
---

# 交付与状态核对

只问状态时，查清目标提交及对应的远端、CI 或运行版本就回答。是否适合发布只给判断与依据。提交、推送、评论、合并、部署、发布各按实际授权执行。

核对项目要求、账号、仓库、目标分支和环境。确认当前提交、暂存、未暂存和未跟踪内容的归属。只交付本任务改动，不隐藏、覆盖或夹带他人工作。Git 写操作串行执行，提交前审暂存差异，推送前同步比较远端。遇到并发变化重新核对，不强推、不绕过 hook。

复用覆盖当前版本与范围的审查和验证，只补缺失的证据。操作后读回实际结果，状态未知先查原操作。源码、构建、分发、服务健康和用户验收分别说明。普通提交无需安装包或部署流程。

## 按交付目标查阅

- [发布判断与交付](references/mode-ship.md) · [项目发布清单](references/project-context.md)。`scripts/release_gate.py` 只收集本地信号，逐项读状态，退出码不代表远端已通过。
- [安装包、CLI、插件与多版本](references/release-surfaces.md)
- [批量维护](references/mode-triage.md) · [对外回复与关闭](references/public-reply.md)

> 来源：基于 [Tw93 / Waza 的 check 技能](https://github.com/tw93/Waza/tree/main/skills/check) 改编，验证与交付部分参考 [Cursor pstack 的验证及交付指南](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/06-verify-and-ship.md)。保留 Tw93 的 [MIT 版权声明](LICENSE)。
