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


蒸馏小余知识卡 / Deep Research Sketchnote style, warm cream paper background, dark navy hand-drawn outlines, pastel sticky-note cards, centered title, compact knowledge-card density, clear engineering flowchart, Chinese labels, mobile-readable, not photorealistic, not corporate PPT, not bright blue/orange poster.
奶油纸张 #FAF4E8、海军蓝描边 #0B1538、浅蓝/薄荷绿/奶油黄/淡粉便签卡片、轻微手绘偏移阴影。优美克制的编辑插图，有小纸片、文档、放大镜、机器人涂鸦，装饰只辅助理解。中文必须工整、清楚、准确，使用足够大的字号，不要把正文塞进图中。不要品牌 Logo，不要水印，不要随机文字。所有箭头都有具体语义，避免箭头交叉。请直接使用原生 image generation 生成文件，不要用代码绘制替代品。

生成 1 张微信公众号封面，目标尺寸 2350×1000，宽高比严格 2.35:1。请优先直接原生生成这个比例的成品。大面积暖奶油纸张背景。它是一张紧凑精致的知识图解封面，而不是巨型标题海报。

关键裁切要求：2350像素宽画布的中心1000像素宽（x=675至1675）是居中1:1安全区域。标题、全部关键文字、中央小流程必须完全放在安全区内，左右两翼只能放装饰性的淡色纸片、终端/放大镜/文档图标，无任何必要文字。安全区不要真的画边框或参考线。

中央顶部：清晰醒目的两行中文粗标题，准确写：
"AI 分数涨了"
"评分器判对了吗"
两行居中，不超出1:1安全区。第二行允许稍小，但每个字清晰，不换成文章全文标题。

中央标题下是小型双输入结构：
左上小卡 "产品输出"（文档图标）→ 右侧主卡 "评分器"（小机器人举放大镜）。
左下小卡 "人工标注"（工程师检查文档）→ 同一张 "评分器" 主卡。
两条箭头清楚地指向评分器，表达产品被评分、评分器与人工结果核对；不要画从评分器指回人工的箭头，不要把产品输出和人工标注连成一条产品流程。
底部短结论小纸条："产品与评分器，都要验证"

中间保留足够密度和卡片层次，主标题占中央区域上半部分，小结构占下半部分。奶油纸、海军蓝手绘线、浅蓝/薄荷绿/浅黄，轻微暖灰阴影。左右装饰轻盈、低对比，不抢文字。没有真实Logo、没有大段英文、没有多余标签，没有商业宣传感。请确保中心方形裁切时标题和结构完整。
