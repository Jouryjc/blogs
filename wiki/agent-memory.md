---
title: "Agent Memory · MOC"
tags:
  - type/moc
  - topic/agent-memory
---

# Agent Memory

让 AI Agent 拥有"永不遗忘"的长期记忆:记忆的分层架构(工作记忆 / 情景记忆 / 语义记忆)、写入与召回机制,以及大模型时代记忆系统的研究综述与工程化落地。

## 文章

- [[agent-memory-evidence-groups|Agent 查到一堆事实，接下来怎么形成判断]] · 2026-10-31 · 重写版：事实签名、记录分组与模型归纳

- [[agent-memory-observations|Agent 记得住却连不起来，给记忆补一层关联摘要]] · 2026-10-29 · Observations 精华解读与验收清单〔旧版〕

- [[tider-temporal-memory|Agent 记得内容却认错时间：TIDER 给检索加一道时间窗]] · 2026-10-20

- [[harness2-recursive-agent|让 Agent 改进自己的工作流：谷歌 Harness² 上手与原理]] · 2026-10-19 · [[harness2-source|官方仓库原文]]

- [[llm-agent-control-loop|Agent 任务跑不完，先把记忆、工具和验收接成闭环]] · 2026-10-11
- [[kvmem-agent-workspace|Agent 压缩丢了细节，KVMem 把旧上下文存成 KV]] · 见 [[context-engineering]] / [[prompt-caching]] / [[agent-runtime]]
- [[wechat-drafts/2026-08-10-agent-memory-observations/article|你的 Agent 什么都记得，却什么都不懂：记忆系统缺的不是检索，是模式识别]] · 见 [[knowledge-base]]
- [[post-to-wechat/2026-07-01/claude-code-from-scratch/article|别硬啃 50 万行源码：先读这本 Claude Code 小书]] · 见 [[claude-code]] / [[agent-runtime]] / [[agent-skills]]
- [[post-to-wechat/2026-06-29/task-specific-knowledge-bases/task-specific-knowledge-bases|别把模型当统一知识库：同一事实，换问法就换参数]] · 见 [[knowledge-base]] / [[context-engineering]]
- [[context-attention-drift|上下文没爆，模型为什么还漏指令？]] · 见 [[context-engineering]] / [[agent-design]] / [[agent-runtime]]
- [[trellis-agent-workbench|AI 编程总是失忆？Trellis 把规范和任务写回仓库]] · 见 [[agent-runtime]] / [[context-engineering]]
- [[wechat-drafts/2026-06-18-skill-self-improvement-loop/article|Agent 为什么总学不会？把反馈写回 Skill]]〔草稿〕· 见 [[agent-skills]] / [[agent-design]]
- [[agent-loop-engineering|Agent 不是靠好 Prompt，而是靠循环跑到验收]] · 见 [[agent-runtime]]
- [[agent-memory-never-forget|让 AI Agent 拥有"永不遗忘"的记忆:工程化拆解]]
- [[memory-in-llm-era-wechat-draft|大模型时代的记忆系统:一篇综述的工程化解读]]
- [[memory-in-llm-era-wechat-draft.optimized|大模型时代的记忆系统(optimized 版)]]
- [[claude-md-rules-from-x|规则文件才是记忆]] · 见 [[claude-code]]
- [[agents-md-claude-md|AGENTS.md / CLAUDE.md:把项目记忆写成工作契约]] · 见 [[claude-code]]

## 原始素材

- [[tider-2610-23598|TIDER：长期 Agent 记忆的时间定位与双通道检索（论文原文）]] · arXiv:2610.23598

- [[harness2-source|Harness²：递归改进 Agent 运行配置（官方仓库）]]

- [[maarten-llm-agents-20250317|Maarten：A Visual Guide to LLM Agents（原文）]] · 解读 [[llm-agent-control-loop]]
- [[post-to-wechat/2026-09-08/kvmem-agent-workspace/source/research-notes|KVMem 机制、实验边界与发布研究笔记]] · 解读 [[kvmem-agent-workspace]]
- [[kvmem-2609-04852|KVMem：消费级 GPU 上的百万 token Agent 工作区（论文原文）]] · 解读 [[kvmem-agent-workspace]]
- [[x-to-markdown/akshay_pachaar/2086451430580470095/your-agent-remembers-everything-and-understands-nothing|Akshay：Your Agent Remembers Everything and Understands Nothing]] · 见 [[knowledge-base]]
- [[post-to-wechat/2026-07-01/claude-code-from-scratch/research-notes|Claude Code From Scratch 研究笔记]] · 见 [[claude-code]] / [[agent-runtime]] / [[agent-skills]]
- [[post-to-wechat/2026-06-29/task-specific-knowledge-bases/research-notes|Task-specific knowledge bases 论文研究笔记]] · 见 [[knowledge-base]] / [[context-engineering]]
- [[post-to-wechat/2026-06-20/context-attention-drift/source/research-notes|上下文没爆，模型为什么还漏指令？研究笔记]] · 见 [[context-engineering]] / [[agent-design]] / [[agent-runtime]]
- [[post-to-wechat/2026-06-20/trellis-agent-workbench/source/research-notes|Trellis 研究笔记]] · 见 [[agent-runtime]] / [[context-engineering]]
- [[wechat-drafts/2026-06-18-skill-self-improvement-loop/research-notes|Agent Skill 自我改进闭环研究笔记]] · 见 [[agent-skills]] / [[agent-design]]
- [[post-to-wechat/2026-06-11/agent-loop-engineering/source/research-notes|Agent Loop Engineering 研究笔记]] · 见 [[agent-runtime]]

## 相关主题

[[claude-code]] · [[context-engineering]] · [[knowledge-base]] · [[agent-skills]]
