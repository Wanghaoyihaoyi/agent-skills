---
name: health
description: "Audits agent config, instruction drift, hooks or MCP, and AI maintainability. Use when Claude, Codex, or Pi setup looks wrong, or to evaluate a misleading AGENTS.md instruction with a controlled replay. Not for application bugs or PR review."
---

# Health: Agent-Assisted Engineering Health

> 来源：基于 [Tw93 / Waza 的 health 技能](https://github.com/tw93/Waza/tree/main/skills/health) 改编。保留 Tw93 的 [MIT 版权声明](LICENSE)。

## 先选范围

- **指令或配置审查**：只查实际使用的运行时、加载来源和优先级；不读会话、不探测 MCP。
- **运行时故障**：先定位当前主机、运行时与失败入口。只在有授权且确有必要时读相关项目的有限会话，或对相关已启用的 MCP 做已证实只读的连通检查。不以采集器失败代替连接失败。
- **AI 可维护性**：只看用户指定范围内的非显然契约、已观察到的返工和验证缺口。技能数量、文件大小或缺少文档本身不算问题。
- **单条指令效果**：直接用下面的重放方法，不先跑完整健康审计。

默认交付只读报告，不改配置，也不跑会改变项目状态的验证器、构建或安装。明确另有修复要求时，把修复当作独立步骤，复用已取得的证据。不要记录凭据值或把会话内容发给不必要的工具。

## 采集与报告

按需打开 [采集、深入检查与报告](references/audit-playbook.md) 的对应章节。只用当前环境支持的已安装采集器；遇到缺依赖或权限，先查可替代的静态证据，报告缺口。摘要足以定责就停止；只有明确要求深入或摘要暴露了关键证据缺口，才扩大采样或交给独立检查者，不把未覆盖范围报成通过。读取历史、使用外部工具和扩大范围仍服从当前授权。

每条结论给出出错的层、当前证据、影响和最小下一步。分开写项目问题与全局设置问题；全局结论只报一次。以实际配置、运行输出和只读探测为准，不以旧记忆当当前证据。

## 单条指令的对照重放

当近期会话表明某条 `AGENTS.md` 指令可能误导代理或造成无效工作时，读取 [指令对照重放](references/instruction-replay.md)。普通审计只给证据和实验方案；用户已要求实验时，在有效授权下隔离重放同一提示词、仓库快照和模型，只改变该条规则，对比任务质量、行为及成本。此模式独立于上述只读采集器，不因 health 审计自动启动；没有运行的对照不得称为效果验证。
