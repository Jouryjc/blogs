---
title: "Agent Design · MOC"
tags:
  - type/moc
  - topic/agent-design
---

# Agent Design(设计空间)

Agent 与 AI 产品的设计方法与取舍:Claude Code 这类工具背后的设计空间,以及一线设计者怎么看待 AI 时代的产品设计与"快慢设计"。

## 文章

- [[agent-critical-thinking|当 Agent 接手工作，怎样保持批判性思维？]] · 2026-11-30 · [[addy-critical-thinking-source|Addy Osmani 的 X 原文]]

- [[post-to-wechat/2026-11-26/graph-engineering/graph-engineering|一条提示词如何调度 1000 个 Agent？Claude Code 图工程五步课]] · 2026-11-26

- [[t3-code-agent-team|Claude 写代码，GPT 做评审：用 T3 Code 交接一个需求]] · 2026-11-25 · [[codez-t3-code-source|Codez 的 X 原文]]

- [[decision-models-name-example|让 AI 做小判断：从中文姓名看懂 Jev 和谷歌决策 API]] · 2026-11-13 · [[decision-models-official-source|官方资料核查]]

- [[evals-judge-evidence|AI 测试分数涨了，先确认评分器有没有判对]] · 2026-11-09 · [[sermakarevich-2106453816757354947|Sergii：Evals 原文]]

- [[auto-ontology-source|Agent 查数总对不上？给数据库补一层业务地图]] · 2026-11-09 · [[auto-ontology-c447003-source|固定提交源码证据]]

- [[dsh-superagent-architecture|让 Agent 接住团队任务：拆解 dsh-superagent 的运行架构]] · 2026-11-01 · [[dsh-superagent-source|官方源码快照]]

- [[oo-harness|Agent 总在同类任务上翻车？把执行策略分开改]] · 2026-10-22 · [[oo-harness-source|论文原文]]

- [[harness2-recursive-agent|让 Agent 改进自己的工作流：谷歌 Harness² 上手与原理]] · 2026-10-19 · [[harness2-source|官方仓库原文]]

- [[executionrag-search-drift|RAG 漏证据，先查 Agent 有没有搜偏]] · 2026-10-17

- [[llm-agent-control-loop|Agent 任务跑不完，先把记忆、工具和验收接成闭环]] · 2026-10-11
- [[autojev-source-analysis|Agent 接多个模型，先把路由、协议和回退接稳：AutoJev 源码拆解]] · 见 [[agent-runtime]] / [[agent-safety]]
- [[worldlabs-amd-spatial-ai|李飞飞宣布 World Labs 拟加入 AMD：世界模型要贴近 GPU]] · 见 [[ai-industry]]
- [[jev-agent-shadow-test|Agent 的小判断交给 Jev，先从影子模式试起]] · 见 [[agent-safety]]
- [[post-to-wechat/2026-09-19/jev-system-one-model/jev-system-one-model|决策节点别再调 LLM 了：RLHF 发明人的新模型只要 100 毫秒]] · 见 [[ai-industry]]
- [[autoresearch-source|让 Agent 自己改代码做实验：autoresearch 源码拆解]] · 见 [[agent-runtime]]

- [[post-to-wechat/2026-08-30/webmcp-browser-tools/webmcp-browser-tools|别再让 Agent 猜按钮：WebMCP 把网页能力变成工具]] · 见 [[agent-runtime]]
- [[post-to-wechat/2026-08-30/agentjudgebench-llm-judge/agentjudgebench-llm-judge|给 Agent 判卷，AI 裁判先撞上了结构性天花板]] · 见 [[agent-runtime]]
- [[post-to-wechat/2026-08-30/rag-knowledge-gap-canaries/rag-knowledge-gap-canaries|RAG 幻觉不只怪模型：你的评测可能在奖励硬猜]] · 见 [[rag]]
- [[post-to-wechat/2026-08-22/codex-harness/codex-harness|别只盯着模型：Codex 难抄的是这套 Harness]] · 见 [[agent-runtime]] / [[context-engineering]]
- [[post-to-wechat/2026-08-13/deepseek-harness/deepseek-harness|DeepSeek 没做第二个 Claude Code：它把 Agent 拆成了插件]] · 见 [[agent-runtime]]
- [[post-to-wechat/2026-07-30/backend-context-engineering/backend-context-engineering|Claude Code 越聪明越烧钱？先检查后端有没有让它猜]] · 见 [[context-engineering]] / [[agent-runtime]]
- [[post-to-wechat/2026-07-27/graph-engineering/graph-engineering|多 Agent 别急着画 Graph：先守住这 4 条工程边界]] · 见 [[agent-runtime]] / [[managed-agents]]
- [[post-to-wechat/2026-07-25/nl2dashboard/nl2dashboard|别让 Agent 重写整个页面：NL2Dashboard 用 IR 管住修改边界]] · 见 [[agent-runtime]]
- [[post-to-wechat/2026-07-25/claude-opus-5/article|Opus 5 不是全面替换：先把最难的任务交给它]] · 见 [[claude-code]] / [[agent-runtime]]
- [[post-to-wechat/2026-07-01/microservice-agent-context/article|微服务别直接塞给 Agent：先补上下文地图和契约测试]] · 见 [[context-engineering]] / [[agent-runtime]]
- [[post-to-wechat/2026-07-01/claude-code-from-scratch/article|别硬啃 50 万行源码：先读这本 Claude Code 小书]] · 见 [[claude-code]] / [[agent-runtime]] / [[context-engineering]]
- [[wechat-drafts/2026-06-30-multi-agent-skills-management/article|多 Agent 最大坑不在数量，而在 Skill 边界]]〔草稿〕· 见 [[agent-skills]] / [[managed-agents]]
- [[context-attention-drift|上下文没爆，模型为什么还漏指令？]] · 见 [[context-engineering]] / [[agent-memory]] / [[agent-runtime]]
- [[wechat-drafts/2026-06-20-scholarquest/article|论文 Agent 搜得多还找偏？ScholarQuest 把坑量出来了]]〔草稿〕· 见 [[managed-agents]] / [[rag]]
- [[trellis-agent-workbench|AI 编程总是失忆？Trellis 把规范和任务写回仓库]] · 见 [[agent-runtime]] / [[agent-memory]]
- [[wechat-drafts/2026-06-18-skill-self-improvement-loop/article|Agent 为什么总学不会？把反馈写回 Skill]]〔草稿〕· 见 [[agent-skills]] / [[agent-memory]]
- [[enterprise-plugin-governance|Codex、Claude 插件越装越乱？企业落地先管边界]] · 见 [[claude-code]] / [[agent-skills]]
- [[wechat-drafts/2026-06-13-gsd-build-sdd/article|Agent 长任务总烂尾？GSD 用阶段循环跑到 PR]]〔草稿〕· 见 [[context-engineering]] / [[agent-skills]]
- [[agent-loop-engineering|Agent 不是靠好 Prompt，而是靠循环跑到验收]]
- [[claude-code-workflow-goal|Agent 长任务别乱开:Claude Code workflow 和 goal 怎么选]]
- [[goal-command-claude-code-codex|用 /goal 让 Claude Code 和 Codex 跑到有证据]]
- [[jxnlco-codex-workbench|别只让 Codex 写代码:把它用成工作台]] · 见 [[agent-runtime]]
- [[akshay-agent-harness|别再怪模型了,Agent 真正拼的是 Harness]] · 见 [[agent-runtime]]
- [[multi-agent-team|多 Agent 为什么越跑越乱?从分工、交接到评审讲清楚]] · 见 [[agent-runtime]]

## 原始素材

- [[graph-engineering-source|codila 的 X 原文]] · Graph Engineering 五步课

- [[decision-models-official-source|Jev 与 Gemini Decisions API：官方资料核查（2026-11-13）]]

- [[harness2-source|Harness²：递归改进 Agent 运行配置（官方仓库）]]

- [[executionrag-2610-21184|ExecutionRAG：多跳 RAG 搜索漂移与证据验证]] · arXiv:2610.21184

- [[maarten-llm-agents-20250317|Maarten：A Visual Guide to LLM Agents（原文）]] · 解读 [[llm-agent-control-loop]]
- [[to-seek-a-newer-world|李飞飞：To Seek a Newer World（X 长文）]] · 见 [[ai-industry]]
- [[jev-clearly-explained|Akshay: Jev Clearly Explained (X Article)]] · 见 [[agent-safety]]
- [[x-to-markdown/sydneyrunkle/2100754364545761643/typesafe-jev-system-one-models|Diogo Almeida 宣布 TypeSafe AI 首个 System One 模型 Jev(推文)]]
- [[autoresearch-228791f-source|autoresearch 源码事实与写作依据（228791f）]] · 见 [[agent-runtime]]

- [[x-to-markdown/akshay_pachaar/2093452397402317239/webmcp-clearly-explained|Akshay: WebMCP Clearly Explained (X Article)]] · 见 [[agent-runtime]]
- [[post-to-wechat/2026-08-30/webmcp-browser-tools/source/research-notes|WebMCP 一手资料核查与写作边界]] · 见 [[agent-runtime]]
- [[post-to-wechat/2026-08-30/agentjudgebench-llm-judge/source/paper-source|AgentJudgeBench 论文事实快照]] · 见 [[agent-runtime]]
- [[post-to-wechat/2026-08-30/agentjudgebench-llm-judge/source/research-notes|AgentJudgeBench 工程解读研究笔记]] · 见 [[agent-runtime]]
- [[post-to-wechat/2026-08-30/rag-knowledge-gap-canaries/source/research-notes|RAG 惩罚感知评测与知识缺口金丝雀研究笔记]] · 见 [[rag]]
- [[post-to-wechat/2026-08-22/codex-harness/source/research-notes|Codex Harness 架构研究笔记]] · 见 [[agent-runtime]] / [[context-engineering]]
- [[post-to-wechat/2026-08-22/codex-harness/source/official-snapshot|Codex Harness 官方事实快照]] · 见 [[agent-runtime]] / [[context-engineering]]
- [[post-to-wechat/2026-08-22/codex-harness/source/source-manifest|Codex Harness 一手资料清单]] · 见 [[agent-runtime]] / [[context-engineering]]
- [[post-to-wechat/2026-08-13/deepseek-harness/source/research-notes|DeepSeek Harness 研究笔记]] · 见 [[agent-runtime]]
- [[post-to-wechat/2026-08-13/deepseek-harness/source/official-snapshot|DeepSeek Harness 一手资料快照]] · 见 [[agent-runtime]]
- [[post-to-wechat/2026-07-27/graph-engineering/research-notes|Graph Engineering 原文与一手资料研究笔记]] · 见 [[agent-runtime]] / [[managed-agents]]
- [[post-to-wechat/2026-07-25/nl2dashboard/research-notes|NL2Dashboard 论文研究笔记]] · 见 [[agent-runtime]]
- [[post-to-wechat/2026-07-25/claude-opus-5/research-notes|Claude Opus 5 官方发布资料]] · 见 [[claude-code]] / [[agent-runtime]]
- [[post-to-wechat/2026-07-01/microservice-agent-context/source/research-notes|跨微服务 Agent 上下文与契约验证研究笔记]] · 见 [[context-engineering]] / [[agent-runtime]]
- [[post-to-wechat/2026-07-01/microservice-agent-context/source/dotey-microservice-agent-source|宝玉：跨微服务 Agent 问答源文]] · 见 [[context-engineering]] / [[agent-runtime]]
- [[post-to-wechat/2026-07-01/claude-code-from-scratch/research-notes|Claude Code From Scratch 研究笔记]] · 见 [[claude-code]] / [[agent-runtime]] / [[context-engineering]]
- [[post-to-wechat/2026-06-20/context-attention-drift/source/research-notes|上下文没爆，模型为什么还漏指令？研究笔记]] · 见 [[context-engineering]] / [[agent-memory]] / [[agent-runtime]]
- [[wechat-drafts/2026-06-20-scholarquest/research-notes|ScholarQuest 论文编译研究笔记]] · 见 [[managed-agents]] / [[rag]]
- [[raw/arxiv-2606-20235/github-readme|ScholarQuest README]] · 见 [[managed-agents]] / [[rag]]
- [[post-to-wechat/2026-06-20/trellis-agent-workbench/source/research-notes|Trellis 研究笔记]] · 见 [[agent-runtime]] / [[agent-memory]]
- [[wechat-drafts/2026-06-18-skill-self-improvement-loop/research-notes|Agent Skill 自我改进闭环研究笔记]] · 见 [[agent-skills]] / [[agent-memory]]
- [[post-to-wechat/2026-06-12/enterprise-plugin-governance/source/research-notes|Codex 与 Claude 企业级 Plugin 管理研究笔记]] · 见 [[agent-skills]]
- [[wechat-drafts/2026-06-13-gsd-build-sdd/research-notes|GSD Core 与 SDD 对比研究笔记]] · 见 [[context-engineering]] / [[agent-skills]]
- [[post-to-wechat/2026-06-11/agent-loop-engineering/source/research-notes|Agent Loop Engineering 研究笔记]]
- [[post-to-wechat/2026-06-07/claude-code-workflow-goal/source/research-notes|Claude Code workflow / goal 研究笔记]]
- [[claude-code-design-space|Claude Code 的设计空间]]
- [[claude-design-ryan-mather|和 Ryan Mather 聊 Claude 的设计]]
- [[2045162321589252458|Flomerboy:Claude 设计相关推文]]

## 相关主题

[[claude-code]] · [[agent-runtime]] · [[managed-agents]]
