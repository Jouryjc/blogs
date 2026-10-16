# 蒸馏小余审稿记录

## 范围与文章目标

- 类型：5 分钟蒸馏，面向关心空间智能、3D 生成和推理系统的开发者。
- 一句话目标：在收购尚未交割的前提下，解释 World Labs 为什么要让模型研究贴近 AMD 的硬件与系统工程，以及开发者如何验证产品和性能边界。
- 文风依据：`create-wechat-article/references/xiaoyu-style.md` 与 `references/anti-ai-editing.md`，使用默认“蒸馏小余 2.0”，不虚构作者亲历或实测。
- 审稿工具：`/Users/yjcjour/Documents/code/2026/4/blogs/.agents/skills/xiaoyu-wechat-article-reviewer/SKILL.md`；指标脚本：`/Users/yjcjour/Documents/code/2026/4/blogs/.agents/skills/xiaoyu-wechat-article-reviewer/scripts/article_metrics.py`。

## 标题候选

1. 推荐：李飞飞宣布 World Labs 拟加入 AMD：世界模型要贴近 GPU
2. 稳妥：AMD 拟收购 World Labs，李飞飞将在交割后任首席科学家
3. 大众：李飞飞的世界模型团队将加入 AMD，开发者该看什么
4. 专家：Atlas 与 Instinct GPU 协同，World Labs 签下 AMD 收购协议
5. 边界：协议已签，世界模型的性能收益仍待验证

采用第 1 个。前 18 字交代新闻主体与交易状态，后半句兑现技术解释；“拟”保留交割前的状态。标题语气是双方计划，不暗示已经产生性能收益。

## 关键改动与理由

| 位置 | 原稿 | 终稿动作与理由 |
| --- | --- | --- |
| 首屏 | 先报交易金额，开发者利益到第二段才出现 | 以“新机位画面仍要保持空间关系”切入，再交代收购协议和开发者要观察的负载与可靠性问题。示例是解释性场景，不伪装为实测。 |
| 交易小标题 | “从 GPU 合作走向同一团队” | 改为“签下收购协议：双方早已在 GPU 上合作”，避免把待交割的组织安排写成已发生。 |
| 技术判断 | “至少能更快发现真实负载的瓶颈” | 改为“有机会更早定位”，并明确没有可复现的公开收益数据。 |
| 系统解释 | 原稿只在一段里概括多模态与扩散负载 | 增加“软硬件协同，要拿什么验收”，将空间上下文复用、显存、延迟和 3D 导出开销列为待测问题，不当作 AMD 的既有成绩。 |
| 结尾 | “真正值得持续跟踪的”概括性收束 | 改成三个具体观察项：接口、AMD GPU 测试和真实场景几何/物理校验。没有强制关注或评论话术。 |

## 事实保真与边界

- AMD 2026-09-28 新闻稿确认：已签署最终协议，约 82 亿美元全股票交易，预计年底前交割，仍待监管批准等条件；交割后李飞飞任 EVP / Chief Scientist。终稿始终用“拟”“交割后”。
- World Labs 公告确认此前 AMD GPU 上的训练和推理优化，以及联合创始人继续带队的预期。未写成已完成的组织整合。
- Atlas 技术机制来自 World Labs 官方说明；对其重建性能的说法归属于公司实验。未把生成补全当作真实测量，也未把部分测试外推到所有场景。
- “模型研究更靠近硬件有机会帮助定位瓶颈”是基于双方公告和 Atlas 架构的编辑推断，文中明示。没有编造芯片型号、降本倍数、开放权重日期或收购后产品安排。
- 发布稿是有署名和原链的中文技术解读，不是对李飞飞英文长文的逐段翻译。原始 X 捕获保留在 `x-to-markdown/drfeifei/2104664403681632453/to-seek-a-newer-world.md`，原文正文未编辑。

## 定稿前五问

1. 结构：新闻状态、Atlas 机制、系统验收和应用核验各推进一层，未重复同样的三段模板。
2. 具体性：“更快、更便宜”都收束为待测指标；几何补全边界在技术段落就交代。
3. 信息增量：删掉总结式“真正”过渡，保留有工程含义的因果限定。
4. 手机阅读：短段落与分项清单代替表格；配图承担空间上下文和模型/算力关系。
5. 模板痕迹：没有假亲历、泛化升华或强制 CTA；结尾落在后续可核验的三项事实。

## 指标与结论

- 改写前：见 `article-metrics-before.json`，正文汉字数 1288，3 个小标题，0 张正文图；候选词命中“真正”。
- 改写后：见 `article-metrics-after.json`，正文汉字数 1601，4 个小标题，2 张正文图，`ai_smell_hits: []`。词表零命中不代替编辑判断；`关注` 命中来自“开发者该关注”，并非关注公众号的 CTA，脚本的 CTA 告警不构成本文问题。
- 结论：交易时态、首屏、推断强度和结尾空泛问题已修复；正文配图展示已观测/模型补全和模型/算力协同，并在图中标明概念边界。`grace` / `#0F4C81` dry-run 成功，430px 预览无横向溢出。WeChat 新草稿已按同一 `media_id` 读回：1 篇文章、2 张正文图，封面和正文图的 3 个线上地址均返回 HTTP 200。

## 一手来源

- 李飞飞：[X 原帖](https://x.com/drfeifei/status/2104664403681632453)、[Substack 长文](https://drfeifei.substack.com/p/worldlabs-joining-amd)
- [AMD 新闻稿](https://newsroom.amd.com/news/amd-acquire-world-labs/)
- [World Labs 公告](https://www.worldlabs.ai/blog/amd-announcement)
- [Atlas 技术说明](https://www.worldlabs.ai/blog/atlas)
- [AMD 早期投资说明](https://www.amd.com/en/ventures/insights/investing-in-world-labs.html)
- [World API 公告](https://www.worldlabs.ai/blog/announcing-the-world-api)
