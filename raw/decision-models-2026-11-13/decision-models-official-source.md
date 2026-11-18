---
title: "Jev 与 Gemini Decisions API：官方资料核查（2026-11-13）"
source: "https://docs.typesafe.ai/llms.txt"
created_at: "2026-11-13"
tags:
  - type/source
  - topic/agent-design
  - topic/agent-runtime
---

# Jev 与 Gemini Decisions API：官方资料核查（2026-11-13）

本笔记记录本篇文章实际读取的一手资料与事实边界。原始网页和文档保存在同目录 snapshots/，按 Google 与 Jev 区分前缀。未调用远程决策模型，未验证中文姓名任务准确率或性能。本文示例使用构造的虚构姓名，研究命名用字联想，不对真实个人推断性别。

## Google 产品身份与推理方式

- 正式名称 Gemini Decisions API，模型 ID gemini-decision-1，Google 公告日期 2026-11-11。
- 官方描述单次前向评分、零生成文本 tokens；支持文本与多模态输入；同请求独立题目共享输入，但彼此不能读取答案。
- 当前 Python 指南要求 google-genai 3.2+，v1beta，client.decisions.create(model, input, questions)。应用 JSON 状态序列化为字符串后可用作 input。
- Choice confidence 等于最大选项概率；Noul confidence 为 max(p, 1-p)。Score 是等级索引的概率加权平均，不是最高级别的概率。
- 官方延迟数字包含范围条件，不是所有输入长度、题目数和网络环境的保证。本篇不采用性能数字或厂商排行榜比较。
- 未发现足以支持 Google 也使用 Jev RLCD 训练配方的证据。

来源：

- [发布公告](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/)
- [API 指南](https://aistudio.google.com/docs/decisions-api)
- [模型说明](https://aistudio.google.com/docs/models/gemini-decision-1)
- [定价与功能](https://aistudio.google.com/docs/pricing#gemini-decision)

## Jev 的训练目标与接口

- Jev 是 TypeSafe 首个 System One 模型。接口把输入 state 与 typed questions 分开，输出选项、概率和有序分数，不生成一段推理解释。
- 官方训练路线称 RLCD，reinforcement learning for calibrated decisions；未公开足以复现的完整网络结构、参数量、损失函数与训练数据配方。
- 当前版本 jev-1.14.0，模型别名会移动；已验证阈值应绑定模型与题目版本。
- Python 包 typesafe-sdk，TypeSafeClient.system_one；Choice、Noul、Score 为问题类型；response.answers、response.choices、response.nouls 为响应读取方式。
- Choice confidence = (p_max - 1/n) / (1 - 1/n)。三选一最高概率 0.8 时 confidence 为 0.7；固定 n 时它不是独立于最高概率的额外证据。该公式不能套到 Score。Noul 没有额外 confidence 字段。

来源：

- [System One](https://docs.typesafe.ai/concepts/system-one)
- [AI primer / RLCD](https://docs.typesafe.ai/introduction/machine-learning-primer)
- [模型版本](https://docs.typesafe.ai/models)
- [Python SDK](https://docs.typesafe.ai/sdk/python)
- [HTTP System One API](https://docs.typesafe.ai/api/system-one)
- [Confidence](https://docs.typesafe.ai/confidence)

## 设计与评估边界

- Choice 即使候选全不合适也要分配概率。未知选项和独立适用性判断可帮助程序选择弃答，但不会保证识别所有范围外输入。
- 同请求内的多个问题独立评估、不共享答案；不能因执行并行就假设统计独立，或直接把概率相乘当作最终正确率。
- 命名联想标签和真实人物自报性别是不同目标。教学模型只评估前者；真实称呼业务应使用用户主动提供信息或中性称呼。
- 示例阈值、模拟概率仅用于演示程序分支。覆盖率、接受样本错误率、校准和端到端开销均须在独立数据上测量；本篇不报告模型实测指标。
- 评估建议是基于接口机制提出的工程方案，不是厂商已验证的中文姓名解决方案。

来源：

- [题型与并行问题](https://docs.typesafe.ai/primitives)
- [构建指南](https://docs.typesafe.ai/concepts/how-to-build-with-system-one)
- [Companion Noul](https://docs.typesafe.ai/patterns/companion-noul)
- [Choice](https://docs.typesafe.ai/primitives/choice)
- [Noul](https://docs.typesafe.ai/primitives/noul)
- [Score](https://docs.typesafe.ai/primitives/score)

## 本地证据索引

snapshots/google-source-index.json 与 snapshots/jev-source-index.json 记录来源和哈希。网页快照只作为附件证据，不把每份 SDK 文档单独加入知识网络。正文代码的离线验证报告保留在成品目录 research/example-validation.json，远程模型调用状态明确为未执行。
