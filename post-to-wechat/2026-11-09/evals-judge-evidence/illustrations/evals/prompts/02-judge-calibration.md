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

生成 1 张横版中文数据知识图解，建议 1536×1024、3:2。用两条横向分流呈现一组作者教程的评分器结果，禁止做密集表格或拥挤矩阵。

顶部大标题："26 条坏回复，评分器漏掉 16 条"
标题下一行小字号但清晰的来源限定："作者教程数据，未独立复跑"

主体是两条上下平行的泳道，从左到右：
上泳道：左侧蓝色起点 "人工判通过" + 大数字 "34 条"。从此卡右侧分出两根箭头，分别到两个并列结果卡。薄荷绿结果卡："正确放行" 大数字 "26"；淡黄结果卡："误拦" 大数字 "8"。两张结果卡带小文档对勾／叉号示意。请保持数字34=26+8。
下泳道：左侧淡粉起点 "人工判不通过" + 大数字 "26 条"。从此卡右侧分出两根箭头，分别到两个并列结果卡。薄荷绿结果卡："正确拦截" 大数字 "10"；淡粉强调结果卡："漏判放行" 大数字 "16"。16 要以明显但克制的粉色圈和放大镜强调。请保持数字26=10+16。

泳道下有两个紧凑统计徽章，文字："人工通过率 ≈57%" 与 "模型通过率 70%"。不得把这两个数字写成一致率，不要添加未经要求的准确率或κ。

底部结论条："先查漏判和误判，再相信通过率"

每张卡片信息只有动作标签与数字，数字醒目、中文标签清晰。不用人群图标数量暗示比例，以免出现计数错误。所有数字和箭头必须忠实上述关系。全图最多6个主卡，两个起点稍宽，结果卡统一宽度。暖奶油纸底、深蓝手绘线、低饱和配色、小纸张和放大镜涂鸦，紧凑手机可读。
