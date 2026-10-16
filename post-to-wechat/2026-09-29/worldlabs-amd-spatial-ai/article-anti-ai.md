---
title: "李飞飞宣布 World Labs 拟加入 AMD：世界模型要贴近 GPU"
source: "https://x.com/drfeifei/status/2104664403681632453"
source_author: "Fei-Fei Li (@drfeifei)"
written_style: "蒸馏小余 2.0"
created_at: "2026-09-29"
author: "蒸馏小余"
coverImage: "imgs/article-cover.png"
summary: "AMD 拟以约 82 亿美元全股票收购 World Labs。看 Atlas 的空间上下文为何需要模型与 GPU 协同，以及开发者该验证哪些应用边界。"
tags:
  - type/article
  - topic/ai-industry
  - topic/agent-design
  - platform/wechat
moc:
  - "[[ai-industry]]"
  - "[[agent-design]]"
related:
  - "[[x-to-markdown/drfeifei/2104664403681632453/to-seek-a-newer-world]]"
---

# 李飞飞宣布 World Labs 拟加入 AMD：世界模型要贴近 GPU

给一张房间照片，让模型生成另一机位的画面，难点不只是“画得像”：桌子、门和墙还得在不同视角里保持空间关系。World Labs 的 Atlas 正在做这类任务。9 月 28 日，AMD 宣布拟收购 World Labs；李飞飞在 [X 长文](https://x.com/drfeifei/status/2104664403681632453)中解释，团队希望让模型研究更靠近硬件。开发者该关注的，是空间模型的负载如何影响 GPU 和推理系统，以及生成的 3D 世界在自己的任务里是否可靠。

先把交易状态说清。AMD [新闻稿](https://newsroom.amd.com/news/amd-acquire-world-labs/)披露：双方已签署协议，拟以约 **82 亿美元进行全股票交易**，预计在 2026 年底前完成，仍需监管批准等条件。**这不是已经交割的收购。** 交割后，李飞飞将担任 AMD 执行副总裁兼首席科学家，向 CEO 苏姿丰汇报。金额说明 AMD 愿意把模型研究纳入自身路线，但不能据此推断 Atlas 已经降价、提速或开放权重。

## 签下收购协议：双方早已在 GPU 上合作

World Labs 和 AMD 并非临时凑在一起。AMD [今年早些时候披露](https://www.amd.com/en/ventures/insights/investing-in-world-labs.html)已投资 World Labs，并在 AMD Instinct GPU 上合作扩展空间智能模型的算力。[World Labs 公告](https://www.worldlabs.ai/blog/amd-announcement)说，双方去年开始深入合作，起点是 AMD GPU 上的模型训练与推理优化。

收购协议把这种合作推进到组织层面。AMD 的说法是，World Labs 的研究团队能帮助它理解新模型负载如何变化，进而影响未来硬件、软件与系统路线。World Labs 的表述则更直接：要扩大研究规模和触达范围，就得更靠近硬件。交割后团队继续做模型研究，李飞飞与联合创始人 Justin Johnson、Ben Mildenhall 继续带队，这是双方公告中的安排；具体产品路线和交易后的组织细节仍要等后续披露。

## Atlas 为什么会把问题带到硬件层

World Labs 在 9 月发布的 [Atlas 技术说明](https://www.worldlabs.ai/blog/atlas)给出了比“世界模型”三个字更具体的对象。Atlas 是从头训练的多模态自回归扩散 Transformer：文本、图像、相机位姿和 3D 深度图等输入进入同一个**空间上下文**；模型再按序生成新视角图像、视频或 3D 结果。这里的关键输入之一是相机位置，而不只是“镜头向左转”这样的文字提示。

如果给模型同一间房的两张照片，它需要知道两张照片分别从哪里拍，才能在指定的新机位生成视图，并尽量让桌子、门和墙保持同一个空间关系。Atlas 还可输出点云或 3D Gaussian splats，让结果进入需要显式 3D 表示的工作流。World Labs 展示了受控镜头生成、稀疏图像重建和机器人仿真等用途；它报告在部分重建评测中胜过专用模型。**这些性能结论来自 World Labs 自己的实验与展示，不能当作所有场景的独立验证。**

![Atlas 从输入照片与相机位姿建立空间上下文，生成新视角与 3D 结果；图中区分已观测和模型推断区域](imgs/atlas-spatial-context.png)

还有一个容易被漂亮画面掩盖的边界：输入照片没拍到的地方，模型会生成一个合理的补全。World Labs 自己也写明，视角越少，“想象”所占的部分越多。做创意场景时这很有用；做施工测量、机器人安全验证时，合理外观不能代替真实几何和物理校验。

从工程角度看，Atlas 同时要处理多模态上下文、连续图像生成和 3D 输出。它的技术说明提到可借用 LLM serving 的 KV cache 等方法，也要处理扩散模型的多步生成。**由此推断**，模型团队与 GPU、编译和推理系统团队一起工作，有机会更早定位真实负载的瓶颈。至于会快多少、成本降多少，双方没有给出可复现的公开结果，不能预先写进收益表。

## 软硬件协同，要拿什么验收

对于文本模型，大家习惯看 token 吞吐和首 token 延迟。Atlas 这类模型还要问另一组问题：同一场景换机位时，能复用多少空间上下文？随着输出分辨率、视频长度与扩散步数增加，显存峰值和生成时间怎么变化？导出点云或 3D Gaussian splats，又增加多少处理开销？这些是根据 Atlas 架构提出的**评估问题**，不是 AMD 已公布的优化成绩。

如果合作让模型训练、GPU 内核和推理服务能围绕同一负载迭代，上述数字才有机会改善。但开发者最终拿到的是接口和结果，不是组织结构图。Atlas 何时向更多人开放、不同规模场景的成本与延迟如何、生成结果能否进入机器人或设计流程，都需要后续公开材料或自己的试用来回答。

![World Labs 世界模型与 AMD GPU 优化之间的协同方向，应用场景属于待验证用途](imgs/model-hardware-loop.png)

## 开发者现在该观察什么

如果你正在评估世界模型，先把“能看”“能用”“能信”拆开，不要被一段流畅视频一次性说服：

1. **能否按你的相机路径工作？** 用自己的场景检查新视角一致性，而不是只看精选演示。
2. **哪些部分来自真实观测？** 对重建结果标出输入覆盖区与生成补全区；需要物理精度时，另做几何、尺度和碰撞验证。
3. **能否进入现有工作流？** 看输出格式、接口、延迟、费用与使用条款。Marble 已有 [World API](https://www.worldlabs.ai/blog/announcing-the-world-api)；Atlas 的 [官方页面](https://www.worldlabs.ai/blog/atlas)目前写的是向选定合作方提供 early access，不能把它当成已全面开放的 API。

双方提出建设覆盖硬件、软件、平台和开放模型的生态，但**没有公布 Atlas 权重开放日期、具体许可证或收购后产品的变更计划**。接下来我会看三件事：Atlas 接口何时扩大开放，AMD GPU 上是否给出可复核的性能数据，以及生成的 3D 场景在真实任务中能否通过几何与物理校验。

本文依据李飞飞的 [X 原帖](https://x.com/drfeifei/status/2104664403681632453)与 [Substack 长文](https://drfeifei.substack.com/p/worldlabs-joining-amd)，结合 AMD、World Labs 的公告和 Atlas 技术说明整理；属于中文技术解读，并非逐段翻译。
