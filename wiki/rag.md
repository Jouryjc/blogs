---
title: "RAG · MOC"
tags:
  - type/moc
  - topic/rag
---

# RAG(检索增强)

检索增强生成的工程实践:从把整个代码仓库变成可对话的知识图谱,到 RAG 系统里 TTFT(首 token 时延)的来源与优化手段。

## 文章

- [[rag-chunk-update-cost|文档只改一点，RAG 却重算一大片]] · 2026-10-25 · 分块边界、精确输入缓存与真实修订评测

- [[tider-temporal-memory|Agent 记得内容却认错时间：TIDER 给检索加一道时间窗]] · 2026-10-20

- [[executionrag-search-drift|RAG 漏证据，先查 Agent 有没有搜偏]] · 2026-10-17

- [[portable-skills-agentic-rag|RAG 维护太重？Airbnb 用 Skill 简化客服流程]] · 2026-10-15

- [[chyd-faithful-rag|RAG 引用也会编：CHyD 把原文约束写进解码]] · 受约束摘录、EFA 与答案正确率的区别

- [[vector-movie-guide|AI 怎么算出「像不像」？从选电影认识向量]] · 向量、维度与距离入门

- [[post-to-wechat/2026-08-30/llm-cache-four-layers/llm-cache-four-layers|同样叫 Cache：前三层失效会变贵，最后一层命中却可能答错]] · 见 [[prompt-caching]] / [[context-engineering]] / [[agent-runtime]]
- [[post-to-wechat/2026-08-30/rag-knowledge-gap-canaries/rag-knowledge-gap-canaries|RAG 幻觉不只怪模型：你的评测可能在奖励硬猜]] · 见 [[agent-design]]
- [[post-to-wechat/2026-08-10/context-graph-roadmap/context-graph-roadmap|RAG 找到 Redis，却答不出谁会挂：用 Context Graph 接起依赖链]] · 见 [[context-engineering]] / [[knowledge-base]]
- [[rag-ideablock|RAG 总答偏，先查 chunk]]
- [[wechat-drafts/2026-06-20-scholarquest/article|论文 Agent 搜得多还找偏？ScholarQuest 把坑量出来了]]〔草稿〕 · 见 [[managed-agents]] / [[agent-design]]
- [[rag-embedding-rerank|RAG 总找错资料？Embedding 和 Rerank 讲清楚]]
- [[google-agentic-rag|RAG 为什么总漏一跳？Google Agentic RAG 讲清楚]]
- [[rag-ttft|RAG 系统的 TTFT 优化:从原理到工程实践]]
- [[long-context-kv-cache|长上下文和 KV Cache:为什么上下文不是免费的]] · 见 [[prompt-caching]]
- [[wechat-drafts/2026-05-25-self-hosted-deep-research/article|Deep Research 最大坑:数据和流程都不在你手里]]〔草稿〕
- [[gitnexus-code-intelligence|GitNexus:把整个代码仓库变成可对话的知识图谱]]
- [[claude-context-deep-dive|Claude Code 上下文管理深度拆解]] · 见 [[context-engineering]]

## 原始素材

- [[chunk-recomputation-2610-31019|真实文档修订下的分块重计算（论文原文）]] · arXiv:2610.31019

- [[tider-2610-23598|TIDER：长期 Agent 记忆的时间定位与双通道检索（论文原文）]] · arXiv:2610.23598

- [[executionrag-2610-21184|ExecutionRAG：多跳 RAG 搜索漂移与证据验证]] · arXiv:2610.21184

- [[portable-skills-2610-14428|Portable Skills：Airbnb 客服 Agentic RAG 论文原文]] · arXiv:2610.14428
- [[post-to-wechat/2026-10-15/portable-skills-agentic-rag/research-notes|Portable Skills Agentic RAG 研究笔记]]

- [[chyd-2609-10046|CHyD：推测式 RAG 中的忠实证据摘录]] · arXiv:2609.10046

- [[xuanyuan-math-01-vector|轩辕：什么是向量]]

- [[x-to-markdown/avichawla/2093265776266637739/kv-prefix-prompt-and-semantic-caching-in-llms-clearly-exp|Avi：KV、Prefix、Prompt 与 Semantic Cache（X Article）]] · 见 [[prompt-caching]] / [[context-engineering]] / [[agent-runtime]]
- [[post-to-wechat/2026-08-30/llm-cache-four-layers/source/research-notes|LLM 四层缓存研究笔记]] · 见 [[prompt-caching]] / [[context-engineering]] / [[agent-runtime]]
- [[post-to-wechat/2026-08-30/rag-knowledge-gap-canaries/source/research-notes|RAG 惩罚感知评测与知识缺口金丝雀研究笔记]] · 见 [[agent-design]]
- [[x-to-markdown/0xMorlex/2086754640968732729/from-rag-to-context-graphs-the-9-step-roadmap|Morlex：From RAG to Context Graphs]] · 见 [[context-engineering]] / [[knowledge-base]]
- [[post-to-wechat/2026-08-10/context-graph-roadmap/research-notes|Context Graph 公众号改写研究笔记]] · 见 [[context-engineering]] / [[knowledge-base]]
- [[wechat-drafts/2026-06-20-scholarquest/research-notes|ScholarQuest 论文编译研究笔记]] · 见 [[managed-agents]] / [[agent-design]]
- [[raw/arxiv-2606-20235/github-readme|ScholarQuest README]] · 见 [[managed-agents]] / [[agent-design]]
- [[post-to-wechat/2026-06-09/rag-embedding-rerank/source/research-notes|RAG Embedding 和 Rerank 研究笔记]]
- [[post-to-wechat/2026-06-08/google-agentic-rag/source/research-notes|Google Agentic RAG research notes]]
- [[wechat-drafts/2026-05-25-self-hosted-deep-research/research-notes|Self-hosted Deep Research 研究笔记]]
- [[wechat-drafts/2026-05-25-self-hosted-deep-research/raw/source-normalized|Self-hosted Deep Research 原文(规范化)]]

## 相关主题

[[managed-agents]] · [[agent-runtime]] · [[prompt-caching]] · [[context-engineering]] · [[knowledge-base]]
