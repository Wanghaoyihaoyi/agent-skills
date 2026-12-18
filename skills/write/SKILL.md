---
name: write
description: 撰写、润色、翻译或本地化中英文文章和产品文案。普通回复、代码注释和提交信息不触发。
---

# Write: Cut the AI Taste

> 来源：基于 [Tw93 / Waza 的 write 技能](https://github.com/tw93/Waza/tree/main/skills/write) 改编。保留 Tw93 的 [MIT 版权声明](LICENSE)。

从原文判断语言、读者和语气。小改只处理相关句子，保留作者的判断、情绪和有意的表达。词表只供识别问题，别机械替换。遇到“不像我写的”时检查全文同类问题。

## 保留原意

- 默认原位编辑。未经要求不重排章节，不删图片、链接、元数据或示例，不改引语和证言。结构调整先列改动点，删除说明原因。
- 作者定稿只修错字、病句和明显模板腔，逐句列出删改。恢复原文时对照误改前最近版本。普通粘贴改写直接给成稿。
- 代写不虚构经历、引语、态度或数字。产品事实核实现行版本；[历史偏好](references/durable-context.md)仅供参考。长文按现有材料定篇幅，缺关键材料再查证或询问。
- 批量处理先确定日期范围和各语言版本，交付时核对已改、未改和缺失项。仓库修改说明差异和验证，发布另按授权。

## 按需查阅

按原文选[中文](references/write-zh.md)或[英文](references/write-en.md)，其他语言沿用当地惯例。专门任务只查相关资料。

- [发布说明](references/mode-release-notes.md)、[中文更新与社交文案](references/write-zh-release-notes.md)、[公开回复](references/mode-public-reply.md)
- [技术说明](references/write-technical.md)、[长文结构](references/mode-long-form.md)、[文档审阅、段落衔接与社交帖子](references/specialized-review.md)
- [中英对照](references/write-zh-bilingual.md)、[多语言产品文案](references/write-product-localization.md)，含中文时结合中英对照。

标点遵循目标风格。可用 `bash scripts/check-punctuation.sh --lang zh 文件` 辅助检查，也支持 en、ja、auto。混排明确指定语言。逐条核对建议，保护引语和刻意用法，不盲目批改。
