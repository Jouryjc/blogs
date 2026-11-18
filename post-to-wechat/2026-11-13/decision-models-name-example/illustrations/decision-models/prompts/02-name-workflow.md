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

# 图 2：两个独立判断，由代码组合

生成横版 4:3 中文技术知识卡，建议 1536×1152。
标题精确写：“姓名示例：先问范围，再用结果”。

构图自上而下，中央大虚线框体现同一个 API 请求的并行问题。顶部小卡“虚构姓名”，可写“林知予（虚构）”；向下一张“代码规则”卡片，副字“空值 · 长度”。代码规则的合格路径用“通过”箭头指向“共享输入”。规则未通过的细支路标“未通过”直接绕到最底部“保留未知”，路径不要交叉。

中央虚线容器标题精确写：“同一请求 · 两题独立”。“共享输入”分别画两根箭头给左右并排卡片：左为浅蓝卡“Noul：适用性”，副字“像中文姓名吗？”；右为浅桃卡“Choice：用字倾向”，下面三个短选项“男性化联想”“女性化联想”“无法区分”。左右卡片之间不允许存在箭头、顺序编号或连接线，它们只读取共享输入，互相看不到答案。

两张卡各有向下箭头，汇聚到大卡“代码组合”，副字“先看适用性，再看候选概率”。再分流到薄荷绿“采用命名联想”和浅黄“保留未知”。底部结论条精确写：“只作命名联想，不写回真实性别”。

范围与采用先后由代码完成，图中必须表现问题并行、代码组合，不可画成 Noul 结果送入 Choice。不得加入任何真人性别判断或男女符号。