---
name: human-readable
description: Use on request to simplify an existing response, or to make an unusually dense technical handoff understandable without losing facts. Do not invoke for ordinary replies or repeat a prose rewrite already handled by write.
---

# Human Readable

Optimize for successful human communication, not minimum token count.
Reduce unnecessary cognitive load without removing essential meaning.
Based on the psycholinguistic findings in arXiv:2610.29162.

## 通俗化

按读者最关心的问题组织内容。先说结论和影响，再补原因、证据与下一步。简单回答到此为止。保留要求的细节、数字、时间、业务状态、因果、例外和不确定性。

中文用自然、具体的说法。描述数据处理时用“读取、输入、生成、输出”等准确动词，避免拟人化。原话、技术术语和真实动作照原意保留。

- 口播用短句，区分已完成、进行中、失败与未知。保留必要确认，不朗读无关代码。
- 技术交接保留准确错误码、路径、接口和提交标识，分清观察、推断、已验证结果及盲区。
- 交付前核对听者能否理解、关键事实是否丢失、是否引入无依据的承诺。

## Efficiency

- Do not automatically invoke another model for every response.
- Prefer applying these rules during initial generation.
- Perform an additional rewrite only when complexity or audience mismatch warrants it.
- Avoid recursive rewriting.
- Never delay urgent or time-sensitive responses for stylistic optimization.

## Success Criteria

A successful output is easier to understand without being less accurate, less complete, or less useful.
