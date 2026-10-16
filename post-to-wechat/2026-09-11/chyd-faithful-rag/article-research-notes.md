# CHyD 公众号制作研究记录

- 原始素材：arXiv:2609.10046v1，2026-09-09 提交；官方 HTML/PDF 原样存于 source/，提取文本登记为 raw/chyd-2609-10046.md。作者四人，以正文为准。
- 授权：论文官方 HTML 标明 CC BY 4.0；成文为有归属的中文编译摘要与工程解读，原文与版本在文尾注明。
- 读者决策：对 RAG 中承诺“原文摘录”的字段实施连续原文约束；逐字来源、证据选择、外围推理分开验收。
- 独立事实核对：见 article-research-audit.md，含表 4/5 与论文内部数字不一致记录；正文采用核对后的具名数据，不引用错误 Overall 数字。
- 补充来源：Hugging Face Transformers 的 LogitsProcessor 官方文档；2026-09-11 确认 __call__(input_ids, scores) 返回处理后的生成分数。https://huggingface.co/docs/transformers/main/en/internal/generation_utils#transformers.LogitsProcessor 。用于说明接口位置，不宣称论文使用了该具体实现。
- 工程外推：模型输出 source id / 位置、服务端回填原文；版本与位置验证；中文解释和英文原文分别展示。均在正文标明为建议，不冒充本次实测。
- 本任务无模型基准复现实验。所有论文模型数字属于作者报告。
- 发布范围：用户要求推送公众号，采用既有 API 草稿工作流，目标为草稿箱；实际完成以 wechat-publish.json、同 media_id 的 wechat-draft-readback-summary.json 及资源 GET 状态为准。
- 知识库：新增原始素材与主文章两条一级笔记，标签和相关 wiki 链接已登记；生产附件 article-* 与 prompts/ 不进入知识网络。
- 全库检查发现既有问题：123 条未分类路径来自 site/（122 条依赖文档及 site/README.md）；唯一未解析 wikilink 位于旧报告 reports/x-hot-ai-agent-engineering/2026-07-12.md。新增 CHyD 文件没有未分类或新增死链。
