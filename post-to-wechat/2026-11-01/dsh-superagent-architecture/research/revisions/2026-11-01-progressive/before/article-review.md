# dsh-superagent 架构文章审校

审稿范围：`article-original.md` → `article-anti-ai.md`；同内容复制到正式笔记 `dsh-superagent-architecture.md`。原稿未改，原有 frontmatter 的键、值和顺序全部保留。本文按「深度拆解」审阅，采用蒸馏小余 2.0 默认风格；没有把其他历史生成稿当成用户亲笔样文。

主张与读者决策：帮助已有单轮 Coding Agent 经验的开发者，理解团队 Agent 如何用任务归属、准入与授权、持久派工和结构化回传接住持续协作，并判断哪些机制可复用、哪些生产边界仍要补足。

## 方法与证据

- Reviewer：`/Users/yjcjour/Documents/code/2026/4/blogs/.agents/skills/xiaoyu-wechat-article-reviewer/SKILL.md`，已读其 `references/review-scorecard.md` 与 `references/anti-ai-smell.md`。
- 编辑合同：`/Users/yjcjour/.codex/skills/create-webchat-article/references/anti-ai-editing.md`，以及同目录 `xiaoyu-style.md`。依编辑合同，不因增长评分强加关注 CTA。
- 指标脚本：`/Users/yjcjour/Documents/code/2026/4/blogs/.agents/skills/xiaoyu-wechat-article-reviewer/scripts/article_metrics.py`。
- 源码：`/tmp/dsh-superagent-source-20261101`，固定提交 `6337fc823ce20251c8de8085948165c81aaa701e`。
- 双向核对：`/tmp/dsh-core-analysis.md`、`/tmp/dsh-runtime-analysis.md`、实际源码及官方 docs；测试结果核对 `/tmp/dsh-core-tests-20261101.log`。

## 标题检查

推荐标题保留原有元数据，不在审稿阶段修改 title 或 summary。五个候选供后续选题参考：

1. 推荐／行动与解释：让 Agent 接住团队任务：拆解 dsh-superagent 的运行架构。
2. 稳妥／对象与机制：dsh-superagent 源码：消息如何成为可跟进的任务。
3. 大众／场景问题：同事补了一句需求，Agent 该继续还是重开任务？
4. 专家／设计切入：以 Ticket 为中心，读懂 dsh-superagent 的授权与恢复。
5. 边界／证据明确的区分：独立目录不等于沙箱：读 dsh-superagent 时要保留的边界。

当前标题覆盖文章主线，首屏已给场景、判断、目标读者及研究范围。没有制造“全自动软件公司”或模型性能承诺。

## 第一轮：事实与论证修正

| 位置／原表达 | 处理 | 依据与理由 |
| --- | --- | --- |
| 首屏直接叙述同事、CI、半夜重启 | 补“设想一个团队协作场景” | 教学例子不能伪装成本次实战经历；后文统一沿该例解释。 |
| 入口依赖中出现 `llm` | 核对后保留 | `src/index.ts:8` 明确列出 `llm`；`21` 创建 Runtime。没有把 DSH 自身模型执行循环误归本仓库。 |
| “Eval 有 Gate 和 Assessment 两层” | 重写为 Gate 准入、主 Session 语义路由与 inferred 完整 Assessment | `src/policy.ts:191-210` 的 explicit 是元数据及配置得出的准入强度；明确请求可用 route，inferred 接单需要完整评估。不能暗示所有输入都依次通过同一完整评估流水线。 |
| 原有假设 CI 主动修复规则 | 用已实现的 Copy fixes、Visual fixes 默认规则替换 | `src/policy.ts:62-65,83-85`。保留示例与配置边界，不让读者误认自动修 CI 是默认能力。 |
| observe／auto 描述 | 补 off，说明明确请求不被 observe 变成只读 | `src/policy.ts:55-58,191-212`。observe 正面研判记录 would_accept，仍不创建推断 Ticket。 |
| “Mandate 范围不可随意扩大” | 补 scope 是文本、语义约束由执行器遵守 | 避免将授权记录描述为 OS capability sandbox；保留恢复前代码复验事实。 |
| Assignment 的通俗定义 | 改为一次派工／执行尝试 | 同 Ticket 多 Assignment，通常沿用其 worker Session，并非每次更换一个新执行器身份。 |
| 独立目录、worktree、danger-full-access | 保留并具体化空目录情形 | `executor/dsh.ts:247-261,434-441`；`app/sessions.ts:152`；docs/003:51-80。未将目录隔离写成安全沙箱。 |
| 执行章节较概括 | 增加 WorkerSlots 原码节选与一个额外槽位的例子 | `executor/dsh.ts:165-198`；片段只调整换行，说明普通并发、人类跟进、预约竞争的实际关系，不称无限超额。 |
| “先处理 Effects”可能被读成等待执行完成 | 改为只唤起队列，不等修复任务完成 | `app/passes.ts:28,56-68`；补 Later、generation 等实质机制，解释调度行为。 |
| 重启和幂等只概述 | 增加 Assignment 的 settled 条件、AgentDelivery 的 inbox/history 检查 | `core/assignments.ts:78-91`；`app/delivery.ts:40-84`。保留任意 shell/git 操作不获端到端 exactly-once 保证。 |
| “human_action 上报后系统带回会话” | 明确 worker → Ticket attention → 主 Session orchestrator_reply → 原渠道 | `app/tools/executor.ts:80-100`、`app/notices.ts:121-125`、`core/replies.ts:75-86`、handoff prompts。不是 worker 报告后由宿主立即直接发送。 |
| “修改提示词不等于改硬规则” | 区分准入/授权记录校验与语义范围，并补 auto-merge 的 prompt 边界 | docs/003:84-90 明确 host 无 merge-specific 逻辑；强制审批依靠 GitHub branch protection。 |
| 仅称“仓库有测试” | 加入已执行的 5 文件、495 项通过与准确范围 | 读取本次日志核实。列 core-engine、policy、followups、stage、assessment；明确非全量 pnpm check，非真实 DSH／GitHub／飞书任务验证。 |

图 1 的图注补了“初始请求主路径、explicit 可路由、inferred 接单完整 Assessment、follow-up 直达分支”，避免简图把分支压平。图 2 保留“上下文不会自动扩大 Mandate”。图片路径完全保留，图片像素本身的终检由后续排版环节完成。

## 第二轮：表达与连贯性

- 保留“架构分工 → 对象建模 → 授权 → 跟进归属 → 执行与并发 → 持久化恢复 → 提示词与人的介入 → 阅读清单”顺序。8 个小节服务 5 千字深拆，各节内容不同，不为迎合模板压成相同三段。
- 删除“真正让它能长期工作”式标题，改成“服务重启后，从已保存的任务事实接着做”；将基础设施章节开头改为接单未派工、发送后未记账的具体失败窗口。
- 合并两段重复的面板优先级说明；减少“这是一套设计，所以很有价值”式总结，用可检查的源码行为承接。
- 保留目录二列表与末尾六问。前者是组件地图，后者是源码阅读路线，功能不同；没有用长表罗列所有类和 API。
- 前半部分加入编辑取舍“我会优先复用准入、语义判断、授权记录分工”，它是基于证据的建议，没有编造本人使用经历。
- 结尾停在“谁授权、谁负责、何时结束、失败后怎样继续”的可执行检查，不增加泛化关注请求或虚构领取资源。

## 指标与主观评分

指标来自脚本实际输出，保存为 `article-metrics-before.json` 和 `article-metrics-after.json`。

| 指标 | 原稿 | 优化稿 |
| --- | ---: | ---: |
| Chinese chars excluding code | 4373 | 5186 |
| 段落数 | 89 | 96 |
| 链接计数 | 10 | 18 |
| H2–H4 | 8 | 8 |
| 代码块 | 1 | 2 |
| 正文图 | 2 | 2 |
| ai_smell_hits | 核心、真正、这件事 | 核心、这件事 |

词语命中均已按上下文复读：“核心执行器／核心状态机”指具体对象，“谁允许它做这件事”是阅读检查问题，保留。`cta_keyword_hits=["回复"]` 命中的是消息回复机制，不能作为增长能力证据。脚本的 `CTA/follow-conversion signals are weak` 告警保留并说明：本文以可用阅读路线结束，依编辑合同无需追加关注话术。

按本次用途给出编辑主观评分 92/100：定位 10/10，标题 13/15，首屏 14/15，结构密度 14/15，可复用资产 15/15，判断 9/10，手机可读性 9/10，传播价值 8/10。分数仅记录编辑判断，不能证明作者身份、事实真实性或发布效果；手机视觉质量仍需最终渲染检查。

## 定稿五问与双向核对

1. 段落形状由内容决定：机制难点展开，短源码及操作清单维持顺序；没有每节同一设问／三点／金句结构。
2. 可检查具体性：版本、函数、对象、模式、并发边界及测试数量均有代码或日志。未写成本降低、交付提速或模型正确率数字。
3. 动词和过渡：去掉空泛强化，技术动词指明执行主体；保留用于说明真实区别的必要否定句。
4. 手机阅读：按语义分段，两段代码均短；新 WorkerSlots 片段按手机宽度换行，不改变代码内容。两个图位置与正文对应。
5. 模板组合：标题、首屏、主体和结尾围绕同一持续协作问题，末尾不复述全部组件名。

新增内容均有来源：WorkerSlots、Effects generation、AgentDelivery、prompt 版本、auto-merge 边界及真实测试记录；没有增加新模型能力或声称已经部署。删去的是重复面板总结与假设 CI 规则示例，原有关键机制、限制和结论未丢失。原有代码段、图片路径、参考链接目标和 frontmatter 逐项保留；只追加了固定提交的进一步源码链接。

**结论：文本事实与表达审校通过，可交后续图片／手机排版与草稿提交。** 仍未验证的内容是已在正文限定的真实平台权限、模型语义判断质量、生产隔离与长期运行表现，不影响本篇作为固定提交源码分析发布。


## 2026-11-01 修订：源码系列总架构图

用户指出原图仅描述初始请求流程，要求深入源码架构后给出整个系统的架构图。本次补读 Runtime 构造函数、Engine/ports、SourceRegistry、HTTP/views、Effects、Outbox 与 Sessions 的具体实现，新增“从 Runtime 的装配代码看总架构”，解释六类依赖、领域核心与模型主会话的区别、面板读写分流和宿主边界。

原请求流图保留为图 2，后续消息路由图改为图 3；新图 1 为组件总架构图，底图是 fireworks-tech-graph 的可编辑 SVG 与高清 PNG，后续使用 codex-image-gen 对照底图美化。源图、节点/连线证据与结构检查记录保存在 illustrations/system-architecture/。独立源码验收见 research/article-source-architecture-review.md。美化后的视觉与结构验收另存该目录。

回读原公众号草稿发现：与上次 readback 相比，后台删去了首屏“先交代边界……”整段，并由编辑器重新序列化 HTML。对去空白纯文本做差异比较，正文文字仅有该删除；本次同步保留该既有删除，不恢复旧首屏。旧稿、后台当前稿和审稿记录在 research/revisions/2026-11-01-system-architecture/before/ 留档。仓库固定提交仍在新增总图段、图注和引用中，测试范围仍在正文末尾。

本轮不改变已有 frontmatter 的键值和顺序。正式笔记与发布稿正文保持一致；不重新运行无改动的软件测试，保留上一轮实际执行 495 项单元测试的证据与范围。技能新增专项规则并同步 active、发行源及仓库审稿入口，5 个技能目录验证通过。


本次生成式美化尝试了两次原生图像编辑。候选在 Effects→Store 的“同库”线上新增箭头，二次修正仍产生多余连线，因此未采用该 raster 进入正文。最终处理从已验收的 SVG 保留全部文字、路径、marker 和几何，只参考候选调整色彩及视觉层次，再导出高清 PNG；此路径属于矢量图排版整理，不宣称原生编辑候选通过。具体比较见 illustrations/system-architecture/beautification-qa.json 和最终矢量 QA。

最终验收：高清总图已插入正文，公众号原草稿更新与回读通过，3 张正文图和封面全部可访问；手机页面无横向溢出，总图细标签需点击放大。后台首屏既有删除已保留。没有创建重复草稿，也没有群发。
