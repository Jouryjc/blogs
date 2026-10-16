---
title: "Uber 的 Agent 降本方法：先找出白花的 Token"
source: "https://x.com/UberEng/status/2093444169037762840"
source_author: "Uday Kiran Medisetty / Uber Engineering"
author: "蒸馏小余"
written_style: "蒸馏小余 2.0 · 中文编译摘要与工程解读"
created_at: "2026-09-09"
coverImage: "imgs/article-cover.png"
summary: "Uber 的 Agent 请求量增长 9.4 倍，总 AI 支出自 4 月起相对稳定。拆开成本公式，看看工具调用、缓存和任务评测能怎么改。"
tags:
  - type/article
  - topic/managed-agents
  - topic/context-engineering
  - topic/prompt-caching
  - platform/wechat
moc:
  - "[[managed-agents]]"
  - "[[context-engineering]]"
  - "[[prompt-caching]]"
related:
  - "[[uber-software-factory-20260827]]"
  - "[[running-a-software-factory-efficiently-at-uber-scale]]"
  - "[[backend-context-engineering]]"
  - "[[llm-cache-four-layers]]"
---

# Uber 的 Agent 降本方法：先找出白花的 Token

Agent 的账单涨了，先查它完成一件事的过程中，有多少次重复读取、状态轮询和无效搜索。

Uber Engineering 在 8 月 27 日发布的文章里报告：到 2026 年 8 月中旬，Agent 周活用户增至 2 月的 7 倍，周请求量增至 2 月的 9.4 倍；总 AI 支出自 4 月起相对稳定。固定一个模型观察，每千次请求成本较峰值下降近 34%，每会话成本较 6 月峰值下降 52%。这些是不同口径，不能等同于总账单下降。[来源：Uber 原文](https://www.uber.com/us/en/blog/efficient-software-factory/)

> 本文是这篇文章的中文编译摘要，并结合官方文档补充工程解读。文中的 Uber 数据属于其内部工作负载，不代表其他团队能获得相同收益。

## 先把账单拆成可检查的环节

Uber 将支出拆成六个相乘的因素：用户数、每用户会话数、每会话轮数、每轮请求数、每请求 Token 数、每 Token 价格。优化需要同时看完成任务的成本、质量和可靠性。

把这个公式用在自己的系统里，可以先问：账单增长来自更多人开始使用，还是同一任务变得更啰唆？前者可能伴随更多产出，后者需要检查执行记录。

例如，一次修复失败后重新读取仓库、重复跑同一组命令，会增加请求和上下文。即使模型单价没变，完成修复的费用也会上升。只看“每百万 Token 多少钱”，看不出这类浪费。

这里建议先选一种能验收的任务，比如代码审查。用相同样本比较模型和配置，同时记录漏报、误报、失败重试与单次审查费用。**先给质量设定验收线，再比较达标方案的成本。**

## 让程序处理等待，让模型处理判断

Uber 的工具优化包含按需加载工具、通过 CLI 访问 MCP，以及用 Code-mode 批处理调用；它把轮询等中间步骤留在脚本里。

这里的 Code-mode，可以理解为：模型先写一小段程序，再由程序组织工具执行。

假设查询数据仓库需要三个动作：提交查询、反复检查状态、读取结果。如果每次“还没完成”都交回模型判断，就会多一次模型请求，并再次处理当前上下文。

把状态轮询写成程序循环后，模型只需要知道查询最终成功还是失败，以及任务所需的结果。程序还可以先过滤行、计算统计值，再把摘要交给模型。

![把重复等待留在程序里，模型接收结果并作出判断](illustrations/uber-agent-cost/code-mode.png)

Anthropic 对 Code Execution with MCP 的说明支持这一机制：按需读取工具定义，在执行环境中处理数据，用循环和条件判断组合调用，可以减少进入模型上下文的中间内容。[来源：Code execution with MCP](https://www.anthropic.com/engineering/code-execution-with-mcp)

程序需要保留哪些结果，仍要按任务决定。模型要判断某条异常时，不能只收到“有异常”三个字；应保留相关记录、错误信息和证据位置。为了省 Token 删掉必要证据，可能导致误判或返工。

## 缓存要按复用间隔计算

Uber 根据交互会话与短任务的节奏，采用不同的缓存保留时长。对自己的系统，也应先看上下文多久会被再次使用。

Prompt Caching 复用的是符合条件的相同提示词前缀，缓存命中不会替你过滤无关内容。它改变的是重复输入的处理与计费方式。

以 Anthropic 文档中的 Claude Opus 5 为例：5 分钟缓存写入按基础输入价的 1.25 倍计费，1 小时写入为 2 倍，缓存命中读取为 0.1 倍。这里说的是对应输入部分，不能拿来计算整次会话的所有费用。[来源：Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)

只考虑同一段前缀、忽略其他开销：若 1 小时缓存能覆盖三次请求，且后两次实际命中缓存，一次写入加两次读取就是 2 + 0.1 + 0.1 = 2.2 份基础输入成本，三次都不缓存则为 3 份。若只访问一次，较长缓存的写入溢价就没有机会摊薄。

因此，先记录缓存写入量、命中量和请求间隔，再比较不同保留时长。稳定说明放前面、变化内容放后面，也更利于复用共同前缀。

## 把降本落实到一类任务

Uber 的方向是让更多工作进入托管 Agent：由统一运行环境管理模型选择、执行和评测。它还用上下文图谱减少搜索，并通过会话分析定位浪费。

对一个规模较小的团队，我建议从一条流程开始：

1. **固定验收标准。** 明确什么算成功，哪些错误必须人工处理。
2. **保留一批真实任务。** 每次换模型或配置，都回放同一批样本。
3. **记录成功任务的完整成本。** 将失败尝试、重试和必要复核放在同一账本里。
4. **找出最长的重复步骤。** 检查工具定义是否过多、轮询是否经过模型、返回内容是否超出需要。
5. **改一处，再看结果。** 同时观察费用、耗时和质量，避免省下调用费却增加返工。

这份清单是基于上述机制的工程建议。没有 Uber 的内部基准和同样的工作负载，不能据此承诺相同的降幅。

先挑出一类重复出现、结果能够验收的任务，让执行记录告诉你：钱花在哪里，哪一步值得改。

原作者：Uday Kiran Medisetty，Uber Distinguished Engineer。原文标题：Running a Software Factory Efficiently at Uber Scale。[X 原帖](https://x.com/UberEng/status/2093444169037762840)
