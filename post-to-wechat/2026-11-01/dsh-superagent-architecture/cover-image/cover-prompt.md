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


生成一张真实 AI 绘制的微信公众号封面图，准确宽高比 2.35:1（例如 2350x1000），不要留白边。奶油纸底，深海军蓝圆润手绘线，浅蓝/浅绿/淡黄便签，克制清晰。
封面内容必须全部集中在居中 1:1 安全区（横向中间约 42.5%），左右只放无文字装饰。主要文字严格如下，大标题分两行：“让 Agent”“接住团队任务”；小副标题：“dsh-superagent”“源码拆解”。标题必须是最显眼的主体，中文清晰可读。
中央安全区下方放一个极简工程流程三块小卡片：接单 → 执行 → 回传，只有这三个短标签，可搭配小小机器人和文件夹；不要复杂架构。底部小字：“蒸馏小余”。不使用官方 Logo，不暗示生产可用，不添加其它文案。图形不能侵占文字。输出 article-cover.png。使用原生图像生成工具，不用代码画占位图。
