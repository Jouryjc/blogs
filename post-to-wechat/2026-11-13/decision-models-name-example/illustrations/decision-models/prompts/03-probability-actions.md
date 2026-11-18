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

# 图 3：同样是不判断，原因并不相同

生成横版 3:2 中文技术知识卡，建议 1536×1024。
标题精确写：“四组概率，四种处理”。紧挨标题下用醒目浅黄标签精确写：“手工构造示意 · 非实测”。

主体是四行横向圆角卡片，从上到下：每行左侧范围概率，中间候选概率示意，右侧动作。每行内容必须逐字/逐数准确，不得编造姓名或追加概率。
上方一次性给出三色小图例：“男性化 / 女性化 / 无法区分”。每行中间可使用三个短条或三格数字，保持大字。

第 1 行：左“适用性 0.96”；中“0.88 / 0.06 / 0.06”；右薄荷绿“采用命名联想”。
第 2 行：左“适用性 0.96”；中“0.52 / 0.43 / 0.05”；右浅黄“弃答：拿不准”。
第 3 行：左“适用性 0.96”；中“0.05 / 0.05 / 0.90”；右浅蓝“保留：无法区分”。
第 4 行：左“适用性 0.10”；中只写“某一联想 0.98”，配单条高概率小条，不补其它两项数字；右浅桃“弃答：题目不适用”。

卡片下方小注仅写：“演示门槛：适用性 ≥ 0.90，候选 ≥ 0.85”。
底部结论条精确写：“拿不准、明确未知、题目不适用，要分别记录”。

不要使用 confidence 标签，不要乘两个概率，不要写正确率或准确率，不要关联真实人名。必须把“非实测”做成醒目可读标签。文字和数字优先，不要装饰抢位置。