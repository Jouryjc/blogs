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


# 本图要求

生成一张中文手绘技术知识卡，4:3，建议 1600x1200，面向手机显示，文字最少且足够大。标题「Gavel 如何选技能」。奶油纸底，海军蓝线条，浅蓝浅绿浅黄便签。分上下两条明确流程：上方小条为安装阶段「技能全文」→「冻结模型」→「压缩向量库」，标注「每个新技能，一次前向」。下方主流程左起「当前任务」→「Glance 快速筛选」→「Verdict 候选复核」→「加载选中技能」。压缩向量库箭头指向 Glance。Glance 卡内两行短标签「中间层状态」「逐 token 投票」。Verdict 卡内两行「任务似然」「yes / no 判断」，小字「平均约 9 个候选」。用虚线圆角边界圈住 Glance 和 Verdict，标签「主任务上下文之外的路由」。主任务上下文只收到最后的选中技能。底部结论「训练两个投影；安装新技能不重训」。绝对不要画成技能全文从未进入任何模型，复核需读候选技能。不添加论文未提供的性能数字。少量小机器人和放大镜涂鸦，全部中文字准确，不要英文段落。