---
title: "Context Engineering · MOC"
tags:
  - type/moc
  - topic/context-engineering
---

# Context Engineering

上下文工程:Agent 的很多 token 其实浪费在和后端做低效沟通上。怎么把上下文组织好、把 token 花在刀刃上,从而既提速又降本。

## 文章

- [[auto-ontology-source|Agent 查数总对不上？给数据库补一层业务地图]] · 2026-11-09 · [[auto-ontology-c447003-source|固定提交源码证据]]

- [[gavel-native-skill-routing|Agent 选不准 Skill？Gavel 把路由搬出主上下文]] · 2026-09-16

- [[kvmem-agent-workspace|Agent 压缩丢了细节，KVMem 把旧上下文存成 KV]] · 见 [[agent-memory]] / [[prompt-caching]] / [[agent-runtime]]
- [[post-to-wechat/2026-09-02/cross-model-kv-sharing/cross-model-kv-sharing|模型切换别再重算长上下文：KV Cache 开始跨模型接力]] · 见 [[agent-runtime]] / [[prompt-caching]]
- [[post-to-wechat/2026-08-30/llm-cache-four-layers/llm-cache-four-layers|同样叫 Cache：前三层失效会变贵，最后一层命中却可能答错]] · 见 [[agent-runtime]] / [[prompt-caching]] / [[rag]]
- [[post-to-wechat/2026-08-22/codex-harness/codex-harness|别只盯着模型：Codex 难抄的是这套 Harness]] · 见 [[agent-runtime]] / [[agent-design]]
- [[post-to-wechat/2026-08-21/lmcache-kv-cache/lmcache-kv-cache|Agent 上下文越跑越贵，先把 KV Cache 从推理进程里拆出来]] · 见 [[agent-runtime]] / [[prompt-caching]]
- [[post-to-wechat/2026-08-10/context-graph-roadmap/context-graph-roadmap|RAG 找到 Redis，却答不出谁会挂：用 Context Graph 接起依赖链]] · 见 [[rag]] / [[knowledge-base]]
- [[post-to-wechat/2026-07-30/backend-context-engineering/backend-context-engineering|Claude Code 越聪明越烧钱？先检查后端有没有让它猜]] · 见 [[agent-runtime]] / [[agent-design]]
- [[post-to-wechat/2026-07-01/microservice-agent-context/article|微服务别直接塞给 Agent：先补上下文地图和契约测试]] · 见 [[agent-design]] / [[agent-runtime]]
- [[post-to-wechat/2026-07-01/claude-code-from-scratch/article|别硬啃 50 万行源码：先读这本 Claude Code 小书]] · 见 [[claude-code]] / [[agent-runtime]] / [[agent-skills]]
- [[post-to-wechat/2026-06-29/task-specific-knowledge-bases/task-specific-knowledge-bases|别把模型当统一知识库：同一事实，换问法就换参数]] · 见 [[knowledge-base]] / [[agent-memory]]
- [[post-to-wechat/2026-06-25/skill-hidden-configs/article|Skill 老是不听话？先看这 5 个冷门配置]] · 见 [[agent-skills]] / [[agent-runtime]]
- [[context-attention-drift|上下文没爆，模型为什么还漏指令？]] · 见 [[agent-memory]] / [[agent-design]] / [[agent-runtime]]
- [[trellis-agent-workbench|AI 编程总是失忆？Trellis 把规范和任务写回仓库]] · 见 [[agent-runtime]] / [[agent-memory]]
- [[wechat-drafts/2026-06-13-gsd-build-sdd/article|Agent 长任务总烂尾？GSD 用阶段循环跑到 PR]]〔草稿〕 · 见 [[agent-skills]] / [[agent-design]]
- [[rag-embedding-rerank|RAG 总找错资料？Embedding 和 Rerank 讲清楚]] · 见 [[rag]]
- [[claude-prompt-engineering|为什么 Claude 总是不按你想的来?从角色、上下文到约束讲清楚]]
- [[claude-context-deep-dive|Claude Code 上下文管理深度拆解]]

## 原始素材

- [[gavel-2609-15982|Gavel 论文与原文存档]]

- [[post-to-wechat/2026-09-08/kvmem-agent-workspace/source/research-notes|KVMem 机制、实验边界与发布研究笔记]] · 解读 [[kvmem-agent-workspace]]
- [[kvmem-2609-04852|KVMem：消费级 GPU 上的百万 token Agent 工作区（论文原文）]] · 解读 [[kvmem-agent-workspace]]
- [[post-to-wechat/2026-09-02/cross-model-kv-sharing/source/paper-source|跨模型 KV 共享论文事实快照]] · 见 [[agent-runtime]] / [[prompt-caching]]
- [[post-to-wechat/2026-09-02/cross-model-kv-sharing/source/research-notes|跨模型 KV 共享工程解读研究笔记]] · 见 [[agent-runtime]] / [[prompt-caching]]
- [[x-to-markdown/avichawla/2093265776266637739/kv-prefix-prompt-and-semantic-caching-in-llms-clearly-exp|Avi：KV、Prefix、Prompt 与 Semantic Cache（X Article）]] · 见 [[agent-runtime]] / [[prompt-caching]] / [[rag]]
- [[post-to-wechat/2026-08-30/llm-cache-four-layers/source/research-notes|LLM 四层缓存研究笔记]] · 见 [[agent-runtime]] / [[prompt-caching]] / [[rag]]
- [[post-to-wechat/2026-08-22/codex-harness/source/research-notes|Codex Harness 架构研究笔记]] · 见 [[agent-runtime]] / [[agent-design]]
- [[post-to-wechat/2026-08-22/codex-harness/source/official-snapshot|Codex Harness 官方事实快照]] · 见 [[agent-runtime]] / [[agent-design]]
- [[post-to-wechat/2026-08-22/codex-harness/source/source-manifest|Codex Harness 一手资料清单]] · 见 [[agent-runtime]] / [[agent-design]]
- [[x-to-markdown/akshay_pachaar/2074502882812952666/your-kv-caching-is-broken|Akshay: Your KV Caching Is Broken (X Article)]] · 见 [[agent-runtime]] / [[prompt-caching]]
- [[post-to-wechat/2026-08-21/lmcache-kv-cache/source/research-notes|LMCache 与 KV Cache 复用研究笔记]] · 见 [[agent-runtime]] / [[prompt-caching]]
- [[x-to-markdown/0xMorlex/2086754640968732729/from-rag-to-context-graphs-the-9-step-roadmap|Morlex：From RAG to Context Graphs]] · 见 [[rag]] / [[knowledge-base]]
- [[post-to-wechat/2026-08-10/context-graph-roadmap/research-notes|Context Graph 公众号改写研究笔记]] · 见 [[rag]] / [[knowledge-base]]
- [[post-to-wechat/2026-07-30/backend-context-engineering/research-notes|Backend Context Engineering 研究笔记]] · 见 [[agent-runtime]] / [[agent-design]]
- [[post-to-wechat/2026-07-01/microservice-agent-context/source/research-notes|跨微服务 Agent 上下文与契约验证研究笔记]] · 见 [[agent-design]] / [[agent-runtime]]
- [[post-to-wechat/2026-07-01/microservice-agent-context/source/dotey-microservice-agent-source|宝玉：跨微服务 Agent 问答源文]] · 见 [[agent-design]] / [[agent-runtime]]
- [[post-to-wechat/2026-07-01/claude-code-from-scratch/research-notes|Claude Code From Scratch 研究笔记]] · 见 [[claude-code]] / [[agent-runtime]] / [[agent-skills]]
- [[post-to-wechat/2026-06-29/task-specific-knowledge-bases/research-notes|Task-specific knowledge bases 论文研究笔记]] · 见 [[knowledge-base]] / [[agent-memory]]
- [[post-to-wechat/2026-06-25/skill-hidden-configs/research-notes|Skill 冷门配置研究笔记]] · 见 [[agent-skills]] / [[agent-runtime]]
- [[post-to-wechat/2026-06-20/context-attention-drift/source/research-notes|上下文没爆，模型为什么还漏指令？研究笔记]] · 见 [[agent-memory]] / [[agent-design]] / [[agent-runtime]]
- [[post-to-wechat/2026-06-20/trellis-agent-workbench/source/research-notes|Trellis 研究笔记]] · 见 [[agent-runtime]] / [[agent-memory]]
- [[wechat-drafts/2026-06-13-gsd-build-sdd/research-notes|GSD Core 与 SDD 对比研究笔记]] · 见 [[agent-skills]] / [[agent-design]]
- [[post-to-wechat/2026-06-09/rag-embedding-rerank/source/research-notes|RAG Embedding 和 Rerank 研究笔记]]
- [[post-to-wechat/2026-05-20/khairallah-2057030983044710442/source/original-article|How to Master Claude Prompt Engineering(原文)]]
- [[avi-context-engineering-claude-code|Claude Code 成本怎么降 3 倍?真正该优化的,是后端上下文]]
- [[2046500537584218438|Avi Chawla:用 Karpathy 式上下文把 Claude Code 成本降 3 倍(推文)]]

## 相关主题

[[claude-code]] · [[prompt-caching]] · [[rag]] · [[agent-memory]]

## Uber 软件工厂降本实践

- [[uber-agent-cost|Uber 的 Agent 降本方法：先找出白花的 Token]] · 中文编译摘要与工程解读，2026-09-09
- [[uber-software-factory-20260827|Uber 官方来源索引]]
- [[running-a-software-factory-efficiently-at-uber-scale|Uber Engineering：软件工厂效率实践原文]]
