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

请生成一张 3:2 横版中文工程知识卡，输出 evidence-lifecycle.png。原创示意，不复用任何原文插图。
标题：「关联摘要，要有更新闭环」。
四张大卡片组成清楚的顺时针流程：左上「原始证据」，右上「关联判断」，右下「新证据到达」，左下「复核状态」。卡片内仅一行小标签，分别「保留来源」「标明范围」「发现变化」「更新或失效」。箭头依次连接原始证据→关联判断→新证据到达→复核状态，复核状态回到关联判断的箭头用虚线并标「重算」，避免把新证据画成由判断自动产生；在新证据到达卡片旁画外部文件输入小图标。
底部结论条：「证据变了，判断也要跟着变」。不写英文、不画公司 Logo。奶油纸底、海军蓝手绘线、蓝绿黄粉低饱和便签、大字、手机可读。这是自建系统设计示意，不标 Zep 产品实现。
