---
title: "Agent 的小判断交给 Jev，先从影子模式试起"
source: "https://x.com/akshay_pachaar/status/2101037514945597645"
source_author: "Akshay Pachaar (@akshay_pachaar)"
written_style: "蒸馏小余 2.0"
created_at: "2026-09-23"
author: "蒸馏小余"
coverImage: "imgs/article-cover.png"
summary: "Jev 用固定选项和概率处理 Agent 工作流里的路由、分类与风险判断。看清类型安全和判断正确的边界，再用影子模式验证一个决策节点。"
tags:
  - type/article
  - topic/agent-design
  - topic/agent-safety
  - platform/wechat
moc:
  - "[[agent-design]]"
  - "[[agent-safety]]"
related:
  - "[[jev-clearly-explained]]"
  - "[[jev-system-one-model]]"
---

# Agent 的小判断交给 Jev，先从影子模式试起

写 Agent 时，经常让同一个大模型干两类事：一类是规划、写代码、解释结果；另一类只需要在几个已知选项里做判断，例如把请求交给哪个模型、某次工具调用是否有风险、检索结果是否值得继续读。后一类判断可能在一次运行中反复出现，每次都调生成模型，延迟和费用会逐步叠上去。

Akshay Pachaar 最近写了一篇 [Jev 的解释文章](https://x.com/akshay_pachaar/status/2101037514945597645)。它提出了一个值得试的分工：**让生成模型处理开放任务，让 Jev 回答边界清楚的小问题，再由代码决定下一步。** 但接入前要先弄清两件事：输出格式不会越界，不代表判断不会出错；厂商报告的低延迟，也不等于你的整条工作流会按同样比例提速。

## Jev 交给代码的，究竟是什么

TypeSafe AI 把 Jev 称为 *System One* 模型。调用时提供当前状态 `state`，再列出要问的 `questions`。它不生成一段解释，而是按预先声明的形状返回答案。官方 [API 入门文档](https://docs.typesafe.ai/introduction/quickstart)用客服工单说明了这套接口；换成一次故障分流，可以写成下面的请求：

```json
{
  "model": "jev-latest",
  "state": "部署失败两次，线上开始出现 500 错误。",
  "questions": {
    "urgent": {"type": "noul", "instructions": "是否需要立即处理？"},
    "team": {
      "type": "choice",
      "instructions": "哪个团队应接手？",
      "criteria": {
        "infra": "部署、可用性和线上事故",
        "billing": "付款与账单",
        "other": "上述类别之外"
      }
    }
  }
}
```

这里的 `noul` 回答“是否成立”，返回 0 到 1 的概率；`choice` 从给定选项里选一个，同时返回各选项概率和 `confidence`。第三种 `score` 适合有顺序的等级，例如轻微、部分受影响、全站不可用。三个问题类型能放在同一次请求里，对同一份状态独立评估。细节见 [TypeSafe 的问题类型文档](https://docs.typesafe.ai/primitives)。

接口里最重要的设计决定，其实不在模型：**选项、等级、阈值和后续动作仍由程序拥有。** 如果“哪个团队负责”可能没有合适选项，就把 `other` 明确放进去；如果答复很不确定，就让现有流程处理。不要把整个工单处理政策塞进一个含糊的分类问题。

![Jev 在 Agent 中处理固定选项判断，代码保留分支控制](imgs/jev-decision-flow.png)

## 格式一定对，判断仍可能错

Jev 的类型安全解决了一个真实麻烦：声明了 `infra`、`billing`、`other`，结果不会凭空多出第四个部门。但 `infra` 也可能是**格式合法的错误答案**。如果这个判断会触发发布、退款或删除文件，格式约束并不能替你承担后果。

概率字段也要分开看。`choice` 和 `score` 的 `confidence` 是从整组概率分布的集中程度计算出来的摘要，**不是最高选项的概率，更不是这一次判断的正确率**。`noul` 只有“是”的概率，没有单独的 `confidence`。例如 `noul = 0.5` 表示模型在“是/否”之间犹豫，不表示风险程度“中等”。[TypeSafe 对 confidence 的定义](https://docs.typesafe.ai/confidence)把这几种用法分得很清楚。

TypeSafe 说 Jev 经过 RLCD 训练，目标是让模型报告的概率与长期准确率相称。这是模型的训练目标和厂商主张；在自己的工单、仓库命令或检索语料上，仍要用带标注的样本检查校准。尤其要看那些**自信但判断错误**的例子，而不只看平均准确率。

## 放进 Agent，先挑哪一个节点

我会从**低风险、高频、答案空间稳定**的节点开始。模型路由是一个候选：简单查询走轻量模型，复杂任务走强模型，模糊输入回到默认路线。它的错误通常可以通过后续质量检查发现，再调整路由规则。

工具调用风险门禁也很有吸引力，但要求更严。LangChain 已提供 Jev 的 `ModelRouterMiddleware` 和 `AutoModeMiddleware`，目前都属于实验性集成。后者能在 `wrap_tool_call` 阶段拦住高风险调用并返回错误消息；**它本身不负责向人请求批准**，人工审批要另接相应中间件。无论分类器给什么分数，权限、沙箱、命令白名单和确定性检查仍要执行。[LangChain 集成文档](https://docs.langchain.com/oss/python/integrations/providers/typesafe)给出了具体接口和限制。

结果核查也可以试：让 Jev 判断回答有没有引用到检索证据、一次任务是否陷入重复。已经能由测试、精确匹配或权限规则确定的事情，继续交给代码。TypeSafe 自己的 [模型局限说明](https://docs.typesafe.ai/model-jaggedness/jev-1.13)也提醒，算术、计数、日期比较和多步推理都可能让 Jev 出错。

## 六步影子测试，比直接替换稳妥

不要先改整套 Agent。只选一个现有决策点，在不改变线上行为的情况下，让 Jev 与旧流程同时给出结果：

1. **定答案空间。** 写清每个选项的含义；有覆盖不到的输入，就加 `other` 或回退路径。
2. **留一批真实样本。** 包含容易混淆的边界案例，并由人或可信业务记录给出期望结果。
3. **并行跑影子结果。** 记录输入版本、问题定义、模型版本、概率和旧流程动作，但先不让 Jev 控制执行。
4. **分开看三项指标。** 判断正确率、概率与实际正确率是否匹配，以及整条链路的延迟和费用；误路由引出的重试也计入成本。
5. **按后果设阈值。** 只让低风险且表现稳定的分支自动执行；不确定或高风险的输入回退到旧流程或人工复核。
6. **上线后继续抽检。** 问题定义、模型版本或输入分布变化时，重跑样本并检查自信的错误有没有增加。

![从影子模式到有限自动化的 Jev 上线流程](imgs/jev-shadow-rollout.png)

厂商在 [发布文章](https://typesafe.ai/blog/introducing-system-one-models-and-jev) 中报告了 70–500 毫秒的端到端响应，以及每百万输入 token 0.042 美元、输出 token 免费的价格；最高的“近 200 倍更快、400 多倍更便宜”来自它自己的工作流评测，官方也说明这是偏高的一端。是否划算，取决于你的状态长度、调用次数、回退比例和误判代价。这里没有我们的独立基准结果。

如果手头已有一个 LLM 调用只为返回标签，先按上面六步做影子测试。Jev 最值得借鉴的不是某个倍数，而是一个接口边界：模型给出有类型的判断和不确定性，代码保留分支与约束，团队用自己的数据决定何时交出执行权。
