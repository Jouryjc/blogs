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

生成 1 张横版中文技术图解，建议 1536×1024、3:2。主题是一轮 Evals 的输入、执行、评分与校准。请使用紧凑但清楚的手绘知识卡版式，不是空白矩形流程图。

顶部大标题准确写："产品要评，评分器也要评"

主体上半部分，从左到右四个大小相近的 pastel 卡片，用清楚的实线箭头依次连接：
1. 蓝色卡："测试任务"，图标为客户工单，副标签 "输入＋初始状态"。
2. 薄荷绿卡："运行系统"，小机器人与文档图标，副标签 "输出＋执行记录"。
3. 浅黄色卡："逐项评分"，放大镜检查文档图标，副标签 "规则／模型／人工"。
4. 淡粉卡："查看结果"，小报告图标，副标签 "通过率＋退化样本"。

主体下半部分只画一个居中的宽便签："校准评分器"。里面左侧是人工复核对勾图标＋两行标签 "验收依据"、"人工标注"，右侧是两张对照文档＋"核对漏判与误判"。从该便签右上方有一支清楚的弯箭头指向上方第 3 张 "逐项评分" 卡，箭头旁写 "检查这把尺子"。校准分支不是产品额外评分结果，不要指向第4张结果卡。验收依据和人工标注只连到评分器，不连到被评系统，不能暗示把标准答案作为产品输入。

底部结论条准确写："分数可追溯，才知道该修哪里"

简短中文字尽量 2–8 字，四张主卡标题同级且手机可读。辅助字也不可过小。全图除上述指定文字外不添加段落说明。保留一定纸张边距，插图占比适中，卡片之间箭头不拥挤。
