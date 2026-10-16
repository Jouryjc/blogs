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


生成一张原创中文技术知识卡，3:2 横版，建议1536x1024。标题“历史很大，每轮只取一部分”。用一个大档案柜和一张小工作台解释KVMem：左侧档案柜名“历史工作区”，大字“100万 token”，小标签“内存 + SSD”；中间放大镜和箭头标“按需召回”；右侧工作台名“GPU 执行视图”，大字“80K token”，小标签“当前使用”。上方独立尺子样标签“模型原生窗口：256K”。不要将256K画为GPU容量，不要画一条能同时看完百万token的箭头。底部结论条“存得下的历史 ≠ 一轮看完的上下文”。角落小注“论文笔记本配置”。暖奶油纸、海军蓝手绘描边、蓝绿黄圆角卡、少量机器人辅助，所有中文字清晰、稀疏、大字号。概念比例可示意，不要精确面积比例。图片内不要完整文章标题、网址、复杂英文、真实品牌logo。保存最终PNG文件名01-workspace-capacity.png。