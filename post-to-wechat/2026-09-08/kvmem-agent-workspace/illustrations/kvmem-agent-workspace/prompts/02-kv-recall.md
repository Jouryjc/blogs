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


生成一张原创中文技术流程知识卡，3:2横版，建议1536x1024。标题“旧 KV 怎样回到当前一步”。采用两行蛇形流程6个模块，方向和箭头非常清楚：第一行左到右“当前查询” → “Mean-K 选块” → “调回历史 KV”；第二行右到左“按时间排序” → “K 修正位置” → “重算当前查询”。第二行最左最后连到下方小胶囊“开始生成”。每个节点用简洁纸张、放大镜、档案、时钟、坐标、查询图标。细节只在2个节点放短副注：“K 修正位置”下写“re-RoPE”；“Mean-K 选块”下写“开头与近期保留”。底部结论条“复用旧历史的计算，当前查询仍需重算”。右上角小注“每步选一次”。不要写完全无损、零计算、无限记忆。暖奶油纸，深海军蓝手绘线、浅蓝薄荷黄便签，大字号，手机可读。保存最终PNG文件名02-kv-recall.png。