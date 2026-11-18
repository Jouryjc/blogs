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

# 公众号封面

生成 1 张严格 2.35:1 横版 PNG 技术知识卡封面，目标画布 1880×800 或同等比例。必须原生生成图片，禁止用代码绘制替代图。严格复用本文奶油纸海军蓝手绘便签风格。

蒸馏小余知识卡 / Deep Research Sketchnote style, warm cream paper background, dark navy hand-drawn outlines, pastel sticky-note cards, centered title, compact knowledge-card density, clear engineering flowchart, Chinese labels, mobile-readable, not photorealistic, not corporate PPT, not bright blue/orange poster.

所有重要文字和整个核心流程只放在中央 800×800 正方形安全区（若画布 1880×800，即横向 x=540..1340）；中央安全区内再留 45 px 内边距。两侧只可有无语义的小纸片、铅笔或齿轮涂鸦，绝不放正文信息。

中央上半部一块大手绘便签，主标题精确写：“让 AI 做小判断”。允许在“AI”后换行为“做小判断”，保证大字。副标题精确写：“Jev × Gemini Decisions”。
中央中下部一条简单三卡流程：“问题” → “概率” → “动作”，每个字清晰。小图标分别是问号文档、三条小概率条、普通代码开关。动作小卡下方可放一个小黄纸“保留未知”，此项也须在正方形安全区内。主体不应是纯标题海报，应是一眼可理解的小型工程流程。

无真实品牌标志，无男女符号，无真人，无性能数字，无未经证实的准确率，无额外标语。请确保中央 1:1 裁剪后标题、副标题、核心流程全部完整。
