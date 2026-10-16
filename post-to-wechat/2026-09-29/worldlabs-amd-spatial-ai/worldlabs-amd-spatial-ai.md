---
title: "李飞飞宣布 World Labs 拟加入 AMD：空间智能要打通模型与硬件"
source: "https://x.com/drfeifei/status/2104664403681632453"
source_author: "Fei-Fei Li (@drfeifei)"
written_style: "蒸馏小余 2.0"
created_at: "2026-09-29"
author: "蒸馏小余"
coverImage: "imgs/article-cover.png"
summary: "AMD 拟以约 82 亿美元全股票收购 World Labs。李飞飞为何要让世界模型靠近硬件？从 Atlas 的空间上下文和实际应用边界看这次变化。"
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

# 李飞飞宣布 World Labs 拟加入 AMD：空间智能要打通模型与硬件

李飞飞在 [X 长文](https://x.com/drfeifei/status/2104664403681632453)中宣布，World Labs 将加入 AMD。更准确地说，双方已签署收购协议，**交易尚未完成**。AMD [新闻稿](https://newsroom.amd.com/news/amd-acquire-world-labs/)披露：这是一笔估值约 **82 亿美元的全股票交易**，预计在 2026 年底前完成，仍需监管批准等条件。交割后，李飞飞将担任 AMD 执行副总裁兼首席科学家，向 CEO 苏姿丰汇报。

对做 AI 应用的开发者，这条新闻值得看的不只是金额。World Labs 在做的 Atlas，要从少量图像和相机位置推断一个可换视角、可导出 3D、还能服务仿真的场景。它的训练与推理负载和普通文本聊天并不一样。李飞飞给出的选择是：**让模型研究离算力与系统工程更近**。这可能改变世界模型的开发速度，但还不能直接推出某个产品会降价、提速或开放权重。

## 先看交易：从 GPU 合作走向同一团队

World Labs 和 AMD 并非临时凑在一起。AMD [今年早些时候披露](https://www.amd.com/en/ventures/insights/investing-in-world-labs.html)已投资 World Labs，并在 AMD Instinct GPU 上合作扩展空间智能模型的算力。[World Labs 公告](https://www.worldlabs.ai/blog/amd-announcement)说，双方去年开始深入合作，起点是 AMD GPU 上的模型训练与推理优化。

收购协议把这种合作推进到组织层面。AMD 的说法是，World Labs 的研究团队能帮助它理解新模型负载如何变化，进而影响未来硬件、软件与系统路线。World Labs 的表述则更直接：要扩大研究规模和触达范围，就得更靠近硬件。交割后团队继续做模型研究，李飞飞与联合创始人 Justin Johnson、Ben Mildenhall 继续带队，这是双方公告中的安排；具体产品路线和交易后的组织细节仍要等后续披露。

## Atlas 为什么会把问题带到硬件层

World Labs 在 9 月发布的 [Atlas 技术说明](https://www.worldlabs.ai/blog/atlas)给出了比“世界模型”三个字更具体的对象。Atlas 是从头训练的多模态自回归扩散 Transformer：文本、图像、相机位姿和 3D 深度图等输入进入同一个**空间上下文**；模型再按序生成新视角图像、视频或 3D 结果。这里的关键输入之一是相机位置，而不只是“镜头向左转”这样的文字提示。

想象你给模型一间房的两张照片。它需要知道两张照片分别从哪里拍，才能在指定的新机位生成视图，并尽量让桌子、门和墙保持同一个空间关系。Atlas 还可输出点云或 3D Gaussian splats，让结果进入需要显式 3D 表示的工作流。World Labs 展示了受控镜头生成、稀疏图像重建和机器人仿真等用途；它报告在部分重建评测中胜过专用模型。**这些性能结论来自 World Labs 自己的实验与展示，不能当作所有场景的独立验证。**

还有一个容易被漂亮画面掩盖的边界：输入照片没拍到的地方，模型会生成一个合理的补全。World Labs 自己也写明，视角越少，“想象”所占的部分越多。做创意场景时这很有用；做施工测量、机器人安全验证时，合理外观不能代替真实几何和物理校验。

从工程角度看，Atlas 同时要处理多模态上下文、连续图像生成和 3D 输出。它的技术说明提到可借用 LLM serving 的 KV cache 等方法，也要处理扩散模型的多步生成。**由此推断**，模型团队与 GPU、编译和推理系统团队一起优化，至少能更快发现真实负载的瓶颈。至于会快多少、成本降多少，双方没有给出可复现的公开结果，不能预先写进收益表。

## 开发者现在该观察什么

如果你正在评估世界模型，先把“能看”“能用”“能信”拆开，不要被一段流畅视频一次性说服：

1. **能否按你的相机路径工作？** 用自己的场景检查新视角一致性，而不是只看精选演示。
2. **哪些部分来自真实观测？** 对重建结果标出输入覆盖区与生成补全区；需要物理精度时，另做几何、尺度和碰撞验证。
3. **能否进入现有工作流？** 看输出格式、接口、延迟、费用与使用条款。Marble 已有 [World API](https://www.worldlabs.ai/blog/announcing-the-world-api)；Atlas 的 [官方页面](https://www.worldlabs.ai/blog/atlas)目前写的是向选定合作方提供 early access，不能把它当成已全面开放的 API。

双方提出建设覆盖硬件、软件、平台和开放模型的生态，但**没有公布 Atlas 权重开放日期、具体许可证或收购后产品的变更计划**。这次交易真正值得持续跟踪的，是模型与算力协同能否从战略表述变成开发者可用的接口、可复核的性能，以及在真实场景中可靠的 3D 结果。

本文依据李飞飞的 [X 原帖](https://x.com/drfeifei/status/2104664403681632453)与 [Substack 长文](https://drfeifei.substack.com/p/worldlabs-joining-amd)，结合 AMD、World Labs 的公告和 Atlas 技术说明整理；属于中文技术解读，并非逐段翻译。
