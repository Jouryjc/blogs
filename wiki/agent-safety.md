---
title: "Agent Safety · MOC"
tags:
  - type/moc
  - topic/agent-safety
---

# Agent Safety(安全与陷阱)

Agent 时代的新攻击面:真正要防的不只是提示词注入,而是整个外部环境都可能在给 Agent"下套"。这里收集 DeepMind 等对 Agent Traps 的系统梳理,以及现实中的安全事件。

## 文章

- [[dsh-superagent-architecture|让 Agent 接住团队任务：拆解 dsh-superagent 的运行架构]] · 2026-11-01 · [[dsh-superagent-source|官方源码快照]]

- [[claude-code-review-evidence|AI 写得越快，代码审查越要拿出证据]] · 2026-10-28

- [[llm-agent-control-loop|Agent 任务跑不完，先把记忆、工具和验收接成闭环]] · 2026-10-11
- [[autojev-source-analysis|Agent 接多个模型，先把路由、协议和回退接稳：AutoJev 源码拆解]] · 本地网关与配置恢复边界
- [[jev-agent-shadow-test|Agent 的小判断交给 Jev，先从影子模式试起]] · 见 [[agent-design]]
- [[chyd-faithful-rag|RAG 引用也会编：CHyD 把原文约束写进解码]] · 摘录保证的触发条件与推理边界

- [[post-to-wechat/2026-07-25/guardian-agent-bench/article|Agent 安全别再只改 Prompt：先给工具调用加一道闸]] · 见 [[agent-runtime]] / [[agent-design]]
- [[enterprise-plugin-governance|Codex、Claude 插件越装越乱？企业落地先管边界]] · 见 [[claude-code]] / [[agent-skills]]

## 原始素材

- [[claude-code-review-source|Claude Code 团队的代码审查实践（Addy Osmani）]] · 解读 [[claude-code-review-evidence]]

- [[maarten-llm-agents-20250317|Maarten：A Visual Guide to LLM Agents（原文）]] · 解读 [[llm-agent-control-loop]]
- [[jev-clearly-explained|Akshay: Jev Clearly Explained (X Article)]] · 见 [[agent-design]]
- [[post-to-wechat/2026-07-25/guardian-agent-bench/research-notes|GuardianAgentBench 研究笔记]] · 见 [[agent-runtime]] / [[agent-design]]
- [[post-to-wechat/2026-06-12/enterprise-plugin-governance/source/research-notes|Codex 与 Claude 企业级 Plugin 管理研究笔记]] · 见 [[agent-skills]]
- [[ai-agent-traps-xiaoyu|AI Agent Traps:真正危险的,是环境开始给 Agent 下套]]
- [[abstract-page|AI Agent Traps(论文摘要页)]]
- [[2026-04-20-nvidia-api-key-x-brief|NVIDIA API Key 泄露事件 X 简报]] · 见 [[ai-industry]]

## 相关主题

[[agent-runtime]] · [[managed-agents]] · [[ai-industry]]
