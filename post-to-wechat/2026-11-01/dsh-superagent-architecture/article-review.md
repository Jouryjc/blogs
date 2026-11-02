# 递进式重写审校记录

本次按用户最新要求整篇重写：总图太复杂、太长，正文缺乏由浅入深的顺序。审稿对象为 `article-progressive-original.md` → `article-progressive-reviewed.md`。审校完成后，主任务已将正文同步到发布稿与正式笔记，保留各自已有 frontmatter。

文章类型为源码深度拆解；用户的移动阅读与递进要求优先于 scorecard 的默认 5000–8000 字建议。本稿用约 3800 中文字和 6 张短图解释完整工作链，不把内部类、端口和全部依赖塞在同一张图。

核心主张：帮助做过单轮 Coding Agent 的开发者，沿一次分页修复理解团队 Agent 如何接单、跟进、交付和恢复，从中选择可复用的工程机制。

## 依据与文风

- 源码固定在 `6337fc823ce20251c8de8085948165c81aaa701e`，路径 `/tmp/dsh-superagent-source-20261101`。
- 复用已核验的核心与运行时证据，并再次直接检查 `policy.ts`、`core/evals.ts`、`core/tickets.ts`、`core/model.ts`、`core/assignments.ts`、`app/effects.ts`、`app/sessions.ts`、`app/outbox.ts`、`executor/dsh.ts`。
- 使用 `/Users/yjcjour/.codex/skills/create-webchat-article/references/xiaoyu-style.md`、`anti-ai-editing.md`。
- 使用 `/Users/yjcjour/Documents/code/2026/4/blogs/.agents/skills/xiaoyu-wechat-article-reviewer/SKILL.md` 及其 review-scorecard、anti-ai-smell。
- 沿用默认蒸馏小余风格，不把历史生成稿当作用户亲笔样文，不添加亲历或结果提升数字。
- 首屏明确“设想一次常见协作”。后台此前删去的原型/版本声明段未恢复；固定提交与验证边界放在结尾。

## 第一轮：内容与递进

全文按“认清分工 → 区分对象 → 检查授权 → 接住追问 → 判断交付 → 保存并恢复工作”推进。

| 原稿问题或信息 | 本次处理与理由 |
| --- | --- |
| 首屏后先列目录、Runtime 装配和六端口，再给 2880×4400 全图 | 删除该开场顺序。第一张图只给职责总览，主会话与 Engine 的区别在图后两段解释。完整图归档，不再插入正文。 |
| 一张总图兼任组件地图、依赖图、状态图和运行流程 | 拆成总览、对象、准入、追问、执行状态、持久化六张图。每张图只承担一个解释任务。 |
| 提前堆 SourceRegistry、Repositories、MasterAssessor 等全部类名 | 源码中确有这些组件，但读者此刻不需要穷举。移除端口清单，读完整个流程后才用 Runtime 段收拢结构。详细证据及上一版本仍保留在附件。 |
| 领域对象逐个定义，但不容易理解为什么要分开 | 使用同一分页修复示例，解释消息增加不一定增加任务、重试增加派工不一定重建任务。Thread/Ticket 的多对多关系继续明确。 |
| 准入、明确请求和完整 Assessment 容易混成固定流水线 | 保留 Gate 的元数据/配置判断，明确主会话仍理解正文。explicit 可直接路由；inferred 接单需要完整 Assessment 与 auto。 |
| Policy 说明简化可能削弱授权一致性 | 保留 Mandate 文本边界、同事务接单、在途通知、恢复前复验；新增授权版本与模型/并发运行参数分离的源码细节。 |
| 追问说明需要保留例外 | 普通人的跟进直达已有任务；多 owner 全部交回或不再负责后才能重评；context-only 不赋权不恢复；bot/CI 不恢复已结束任务；人的 stop 不自动恢复。 |
| 执行状态容易被读作任务状态 | 保留 Ticket/Assignment 与 Session 的区别、ready/PR 状态/剩余工作的区别，以及人类输入仅多一个槽位。 |
| 授权/目录/提示词边界 | 保留 danger-full-access、prepare 可配置、空目录、Prompt 约定与 GitHub 强制评审的区别。没有把目录隔离或角色提示词说成硬沙箱。 |
| 事务、队列、发送与恢复集中在巨图中 | 用一张“先保存状态与待办，再执行”的图展开。正文继续区分 Effects、Outbox 和 Session 的幂等位置，保留不构成任意外部操作 exactly-once 的限制。 |
| Prompt/面板/微观字段长篇罗列 | Prompt 版本、默认升级差异、AGENTS.md、人工动作和面板读写保留在交付章节。Policy 放提示词末尾的缓存背景、全部工具名/字段、详细 handler 退避数值等从正文删去，不改变主结论，仍在原研究记录可查。 |
| 测试与长期运行边界 | 保留已实际完成的 5 文件、495 项通过，明确非全量 pnpm check、非真实平台交付验证；保留历史记录无自动清理。没有重新运行无改动代码的测试，也不宣称本次重写新增了验证。 |

图路径固定为 `imgs/progressive-{overview,domain,admission,followup,execution,durability}.png`。本文只检查图注和语义任务，实际图片及手机排版仍由主任务验收。

## 第二轮：表达与双向核验

- 首屏只引入一个协作场景和文章结论，约 250 中文字后进入简洁总览图。没有在开头列出后续全部名词。
- 术语在遇到问题时再引入：第一次重试才引出 Assignment，决定接单才引出 Mandate，服务重启才引出 Effects 与 Outbox。
- 六节不是等长模板。授权与恢复多解释条件；总览短写，避免把架构说明再复制一遍。
- 保留两段实际源码，仅调整换行：`Engine.receive` 与 `WorkerSlots.reserve` 中容量判断。两段分别服务事务入口与人类跟进调度，未写伪代码冒充原码。
- 删除重复的完整目录表和长类名清单；结尾仅保留三条源码阅读路线，读者可由说明返回具体实现。
- 编辑判断放在对象分离后，属于基于源码的复用建议，不是个人实测经历。
- 结束于工作线和读源码的下一步，不强加关注、转发或虚构资源领取。
- 原 frontmatter 与当前 `article-anti-ai.md` 逐字一致。六张新图替换原巨图是用户授权的重构，不属于无依据删除。标题沿用原值；本轮不重复制造五个新候选。

实际核对的新增事实：Trigger 身份由 Source 提供（`core/model.ts:22-39`）；accept 创建 Decision/Mandate/Ticket/Subscription/Assignment（`core/evals.ts:305-315`、`core/tickets.ts:37-55`）；Policy version 不含模型/并发（`policy.ts:111-118`）；Effects generation 防旧任务覆盖新版本（`app/effects.ts:60-65,130-143`）；重启 settled 条件（`core/assignments.ts:78-91`）。这些均来自已有实现，无新增产品承诺。

## 指标

脚本：`/Users/yjcjour/Documents/code/2026/4/blogs/.agents/skills/xiaoyu-wechat-article-reviewer/scripts/article_metrics.py`。实际结果存为 `article-progressive-metrics-before.json` 与 `article-progressive-metrics-after.json`。

| 指标 | 新结构初稿 | 审校稿 |
| --- | ---: | ---: |
| 中文字数（代码外） | 3475 | 3834 |
| 段落 | 72 | 76 |
| H2–H4 | 6 | 6 |
| 正文图 | 6 | 6 |
| 代码块 | 2 | 2 |
| 词表命中 | 核心 | 核心 |
| warnings | 无 | 无 |

“核心”出现在测试范围说明，是必要术语，保留。CTA 命中的“回复”“留言”描述团队消息机制，不代表转化能力。零 warnings 不替代语义审阅。

编辑主观评分 90/100：定位 10、标题 13、首屏 14、结构 14、实用性 14、判断 9、手机阅读 8、传播资产 8。手机阅读分仅评价文字与拟定图密度，实际图片与页面通过前不将此分数作为发布证明。

定稿五问已逐项检查：段落按知识难度展开；具体判断均对应组件/条件；过渡围绕同一工作场景，无多轮空泛总结；中文分段与短代码适合手机；不存在成组重复的设问—整齐列点—升华结构。

**文字审校通过。** 主任务可将审校稿接管为发布源，配好六张短图后做手机视觉验收、最终图文一致性核对和原草稿更新。完整巨图只留附件，不进入本次正文。


最终图文验收：六张短图全部采用原生美化版，经与SVG底图对照无节点、文字或箭头漂移。390px视口/约326px正文宽度的主标签与关系可直接阅读，单张约280–290px高；整篇无横向溢出。原公众号草稿已更新并回读，六节、六图和封面均通过，图片全部加载正常。没有新建重复草稿，没有群发。


## 2026-11-01 视觉修订：保留粒度，恢复手绘图解风格

用户否定上一版大字方框外观。本轮保留3834字正文及六图顺序，重新用fireworks绘制带语义图形的结构稿，再以最初手绘图为独立风格参考，用codex-image-gen进行原生视觉重设计。锁定含义和箭头，不冻结全部坐标与尺寸。六张最终图恢复人物、机器人、文档、终端、账本等解释性场景，奶油纸/深蓝轮廓/彩铅层次与初始系列一致。

结构与视觉均已核对；恢复图修掉了额外平台图标，执行图修掉了无关便签。六张最终PNG均1536×1024，全部为原生美化结果，可编辑SVG保留为语义底稿。文章正文和正式笔记的SHA-256与本轮修改前一致。手机页面无横向溢出；原草稿已更新，回读确认六个新图URL全部替换，六图和封面可访问。详见 illustrations/editorial-v2 的原生QA与 research/editorial-remote-check.json。
