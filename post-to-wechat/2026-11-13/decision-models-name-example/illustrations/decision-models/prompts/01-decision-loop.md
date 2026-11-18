# Default Image Prompt: 蒸馏小余 Sketchnote

本仓库所有微信公众号封面和正文插图，除非用户明确指定其他风格，默认使用 Sketchnote / 蒸馏小余知识图解风格。

Core visual direction:

- Deep Research Sketchnote, hand-drawn technical explainer infographic.
- Chinese AI engineering / agent workflow education article, optimized for mobile WeChat reading.
- Prefer the reference style from 蒸馏小余 article https://mp.weixin.qq.com/s/GaEdNZRgPV4ofNXvJsJQjQ.
- Warm off-white / cream paper texture as the default background. Use low-saturation blue, mint, yellow, and pink sticky-note blocks.
- Deep navy thin hand-drawn outlines, rounded sticky-note panels, marker-like arrows, small corner doodle icons.
- Centered title, compact but readable information density, 3-5 concept blocks, arrows or comparison lanes, compact Chinese labels, bottom takeaway strip.
- Technical but friendly: explain architecture, workflow, trade-offs, failure modes, and mental models through sketches.
- Keep text short and readable in Chinese. Prefer labels such as "计划", "执行", "检查", "回滚", "自动化", "上下文", "子代理", "人工确认".

Avoid:

- Clean corporate PPT templates.
- Generic flat vector flowcharts.
- Photorealistic, 3D, cyberpunk, neon, glossy SaaS marketing poster, or stock illustration style.
- Dense unreadable text, tiny labels, cluttered diagrams, random English filler.
- Overly bright blue/orange full-background posters, excessive clouds/gears, loose decorative composition.

Only use a local reference image when the user explicitly asks for it or the current article prompt explicitly names it.  When a reference is used, borrow only the visual language; do not copy exact composition, text, branding, or protected visual details.


严格复用上述共享风格。必须用原生图像生成，不要用 Python/SVG/HTML 绘制替代图。生成 1 张成品 PNG，所有中文逐字准确；奶油纸背景 #FAF4E8，深海军蓝 #0B1538 手绘描边，浅蓝/薄荷绿/淡黄/桃色圆角便签，紧凑而清晰。无真实品牌 Logo，无真人，无性别符号。手机宽度 390 px 时仍能辨认主标签，单个正文标签不超过两行。不添加未指定的概率、性能、保障、步骤编号或水印。

# 图 1：先输出概率，再决定动作

生成横版 3:2 中文技术知识卡，建议 1536×1024。
标题精确写：“模型给概率，代码定动作”。

阅读路径由上而下、由左到右。上半区左边有两个输入便签，一张“语义上下文”，小字“相关事实”；另一张“问题与候选”，小字“标准写清”。两张分别向中间“决策模型”卡片画单向箭头；模型内只画抽象阅读器，不画解码器结构或神经网络层。中间向右侧“候选概率”卡片画单向箭头，里面用 A / B / 未知 三个示意条，不写具体数字，不表达真实模型输出。

再从“候选概率”向下方大卡片“代码策略”画箭头。卡片副标题“检查范围 · 验证门槛”。从“代码策略”分出两支清晰箭头：左下薄荷绿“采用结果”，右下浅黄“保留未知”。未知卡可画一个温和问号，采用卡可画勾，不要把未知画成故障。

底部结论条精确写：“类型正确，不等于判断正确”。
主模块总数适中，所有箭头方向明确。禁止从候选概率直接跨过代码流入动作。不要把模型画成执行器。