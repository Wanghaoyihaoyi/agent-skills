---
name: human-readable
description: Use on request to simplify an existing response, or to make an unusually dense technical handoff understandable without losing facts. Do not invoke for ordinary replies or repeat a prose rewrite already handled by write.
---

# Human Readable

Optimize for successful human communication, not minimum token count.
Reduce unnecessary cognitive load without removing essential meaning.
Based on the psycholinguistic findings in arXiv:2610.29162.

## Rewrite in one pass

Identify the audience and what they need to understand or do. Put the result first; separate cause, evidence and next action. Use concrete verbs, short causal chains and familiar terms without flattening necessary technical distinctions. Only rework passages that are hard to follow; ordinary clear prose is already done.

## Engineering updates: optional phrasing

Lead with the current outcome or blocker. Then choose only the lines that help the reader understand what changed or decide what to do. Treat these as examples, not headings or a required sequence; combine or skip them freely.

- 结论：“已经可以测了。” / “现在还不能测，发布还没完成。”
- 行动：“我改了……” / “我查了……，这次没改代码。”
- 影响：“现在你……时，会……”；还没验证的效果用“预计”，不要写成已经发生。
- 值得注意：“本地已通过，真机还没验。” / “这次改动不影响……”
- 额外发现：“顺手发现……，已经修了。” / “另外发现……，这次没动，因为……”
- 建议：“下一步我建议先……，因为……”；若已授权且能继续，直接推进，不把下一步推回给用户。

If it takes one or two sentences, stop there. Do not repeat the conclusion as a change summary, add an unrelated finding, or invent a recommendation to fill space.

## Chinese expression rules

When responding in Chinese, use natural, everyday wording. Keep the tone clear and plain; do not deliberately make it vivid, promotional, or overly internet-styled.

When describing inputs, outputs, features, results, or processing steps, use neutral verbs such as “读取”“生成”“输入”“输出”“筛选”和“冲突”. Avoid overly personified or body-oriented verbs, including “吃”（参考图/输入）、“吐”（结果/输出）、“盯”（功能/特性）、“画面撞”、“筛”（结果/图片）、“喂”、“啃”和“喷”.

These restrictions apply to process and product descriptions. Preserve literal physical actions, established technical terms, and direct user quotes when they are necessary for accuracy.

## Preserve semantics

Never silently alter:

- Facts, numbers, identifiers, or timestamps.
- Business states or tool execution results.
- Uncertainty, limitations, or exceptions.
- Technical constraints and causal relationships.
- User intent or requested level of detail.

Do not convert unknown outcomes into successful outcomes.

## Validate the result

Before returning, check:

- Can the intended audience understand it on the first reading or hearing?
- Is the main conclusion clear?
- Does the response directly address the user's question or goal?
- Is the amount of detail appropriate for the user's purpose and context?
- Are important details preserved?
- Has the rewrite introduced unsupported claims?
- Is any remaining complexity necessary?

If a rewrite loses important information, restore that information.

## Voice-specific rules

For spoken responses:

- Use natural spoken Chinese when responding in Chinese.
- Put the main result early.
- Avoid reading raw error codes unless needed.
- Avoid long enumerations and deeply nested explanations.
- Distinguish completed, in-progress, failed, and unknown states.
- Do not interrupt required confirmations or hide failures.
- Prefer a short immediate response followed by additional details when appropriate.

## Technical-specific rules

For engineering reports:

- Preserve exact error codes, file paths, API names, and commit identifiers.
- Separate observations, hypotheses, and verified conclusions.
- State what passed, what failed, and what remains unverified.
- Do not replace technical precision with vague reassuring language.

## Efficiency

- Do not automatically invoke another model for every response.
- Prefer applying these rules during initial generation.
- Perform an additional rewrite only when complexity or audience mismatch warrants it.
- Avoid recursive rewriting.
- Never delay urgent or time-sensitive responses for stylistic optimization.

## Success Criteria

A successful output is easier to understand without being less accurate, less complete, or less useful.
