# 《Agent 的小判断交给 Jev，先从影子模式试起》审稿记录

## 范围与主张

- 素材：Akshay Pachaar 的 [Jev Clearly Explained](https://x.com/akshay_pachaar/status/2101037514945597645)；对照 TypeSafe 的 [发布说明](https://typesafe.ai/blog/introducing-system-one-models-and-jev)、[问题类型](https://docs.typesafe.ai/primitives)、[置信度](https://docs.typesafe.ai/confidence)、[模型局限](https://docs.typesafe.ai/model-jaggedness/jev-1.13)，以及 [LangChain 集成文档](https://docs.langchain.com/oss/python/integrations/providers/typesafe)。原帖是内容线索，技术与产品行为以一手文档核对。
- 风格依据：`/Users/yjcjour/.codex/skills/create-webchat-article/references/xiaoyu-style.md` 与 `anti-ai-editing.md`；审稿流程及指标脚本为 `/Users/yjcjour/Documents/code/2026/4/blogs/.agents/skills/xiaoyu-wechat-article-reviewer/SKILL.md`、其 `scripts/article_metrics.py`。另做了一次独立只读技术审稿。
- 中心主张与读者决策：帮助写 Agent 的开发者判断哪个有限选项节点值得试 Jev，并通过影子测试、校准和回退决定何时让它影响执行。
- 同库旧稿 `jev-system-one-model.md` 侧重模型发布和厂商评测；本稿聚焦节点选型与上线验证，保留独立溯源，不覆盖旧稿。

## 标题候选

1. **推荐并选定**：Agent 的小判断交给 Jev，先从影子模式试起（动作与验证路径）。
2. 稳妥：在 Agent 中使用 Jev：固定选项、概率与回退（说明对象与边界）。
3. 大众：让 Agent 少等模型：把重复的小判断单独处理（工作流收益）。
4. 专家：Choice、Score、Noul 怎样接入 Agent 决策链？（接口问题）。
5. 边界：Jev 的输出不会越界，错误判断仍需回退（类型安全的条件）。

## 两轮审稿与实际修改

| 位置 | 判断与动作 |
| --- | --- |
| 首屏 | 保留“开放任务与有限判断混用”的具体开发场景，把影子测试和格式/正确率边界放在第一屏；不编造小余亲测结果。 |
| 接口段 | 保留原帖 `state`、Choice/Score/Noul、并行问题与代码分支的主张；补充 Score 可以落在等级之间、相互依赖的问题需要第二次请求。示例按官方 API 结构编写，未声称实际调用。 |
| 概率段 | 保留类型安全与判断正确的区分；明确 `confidence` 是 Choice/Score 概率分布集中程度的统计值，Noul 无该字段，不把单次置信度当作准确率。RLCD 写成厂商训练目标，要求用自己的数据验证校准。 |
| 路由段 | 原稿说误路由“通常能发现”，依据不足。改成只有后续质量检查和回退真正存在时才适合试点；补明 LangChain 路由器在一次运行中选定一次模型。 |
| 门禁段 | 原帖把高风险动作描述成可暂停人工审批；官方 `AutoModeMiddleware` 只拦截明确配置的工具并返回错误，不自行请求人工批准。本稿改正，并保留权限、沙箱、确定性规则。 |
| 核查段 | 把“有没有引用证据”改为“短证据是否支持具体主张”；前者可由精确匹配完成，复杂多跳仍需更强验证。补上文本/结构化输入与早期开放限制。 |
| 评测段 | 原稿的概略倍数容易被当成通用收益。终稿写明 193.6 倍和 444.6 倍来自 TypeSafe 自建评测，以两款大型模型的平均预测作参考概率，速度测试主要从美国西海岸发起；不把它当成真值正确率或本地整链路保证。 |
| 结尾 | 删去与首屏和接口段重复的抽象总结，停在一个可执行的影子测试动作。指标里的 CTA 告警因此有意保留，不加无资产支撑的关注话术。 |

## 与原文双向核对

原文最影响本文决策的要点——固定答案空间、并行问题、概率和不确定性、不能生成文字、模型路由/门禁/验证、格式合法仍可能判断错误、厂商数字与影子模式——均保留或按一手资料收窄。创始人经历、Doom/Wikiracing 演示、255 选项上限等材料与“验证一个决策节点”的主线关系较弱，未移植；没有将原作者的经历写成小余实测。数字、价格、地域和评测基线均保留归属。文章本身是中文工程总结，不是逐段翻译。

## 指标和终审

| 指标 | 初稿 | 优化稿 |
| --- | ---: | ---: |
| 不含代码的汉字数 | 1605 | 1834 |
| 二级至四级标题 | 4 | 4 |
| 正文图 / 代码块 | 2 / 1 | 2 / 1 |
| `ai_smell_hits` | 0 | 0 |

数据保存在 `article-metrics-before.json`、`article-metrics-after.json`；零词表命中只表示没有候选词，不证明“没有 AI 味”。唯一脚本告警是 CTA 较弱；结尾已给出读者行动，故不加通用关注请求。

定稿五问已按正文检查：段落长短由示例、机制和操作步骤决定；速度/成本判断有条件与来源；删去重复的抽象过渡；代码与 6 步清单保留必要结构，手机排版另看 430px 预览；没有成组的“设问—三点—升华”模板。最终稿未发现待核实的关键事实。图片文字、封面方形裁切、HTML 外链引用和正文代码溢出检查记录如下。

## 排版与投递预检

- 原创图均已目视检查；封面 2350×1000（2.35:1），中心 1000×1000 裁切仍能看到标题与三步主图。
- 本地 `grace` / `#0F4C81` 渲染产物为 `doocs-wechat-rendered.html`。430px 浏览器检查：两张图都成功加载，页面与代码块无横向溢出，四个二级标题均为经典蓝，未发现旧紫色 `#92617E`；截图保存在 `research/mobile-preview.png`。
- `wechat-dry-run.json` 确认标题、作者、摘要与两张正文图片占位符；此阶段没有创建远端草稿。
- `_kb_build/link_check.py` 仍报 1 个与本稿无关的旧链接：`reports/x-hot-ai-agent-engineering/2026-07-12.md` 内的 `[[wechat-drafts/2026-06-18-skill-self-improvement-loop]]`。本稿与新增 wiki 链接无未解析项。
- 默认代理的 WeChat token 预检曾返回 `40164`（其出口 IP 为 `211.22.154.61`）。进一步查到它将微信请求导向 Clash Party 的 `Smart Group`；本次改用独立临时 Mihomo，仅载入现有 `sg-2c4g-reality` 节点，未改全局配置。该线路的 token 请求成功。
- 经专用线路扫描 54 条远端草稿，只有一篇来源不同的旧 Jev 稿，没有本篇同名/同源草稿，因此新建。`wechat-publish.json` 返回新 `media_id`：`GHixSPLvYVluGTAOLz6FefPdhe88F01a-UOQPp3F6on6C2InX5LHF4sJhOjjq356`。
- 同一 `media_id` 的 `draft/get` 回读见 `wechat-verification.json`：单篇文章、标题/作者/摘要、封面与两张正文图均匹配；无本地路径/占位符，经典蓝存在，远端三张图片全部 HTTP 200。完整回读保存为 `remote-draft.json` / `remote-draft.html`；路由诊断见 `publish-routing-diagnosis.json`。
- 投递及回读完成后，独立 Mihomo 已停止，含节点认证的临时配置已删除，本地临时端口确认关闭。
