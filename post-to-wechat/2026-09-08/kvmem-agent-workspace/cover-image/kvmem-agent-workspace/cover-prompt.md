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


生成1张微信公众号文章封面，最终PNG必须是2.35:1横幅（建议2350x1000；若生成工具只有常规比例，可用工具支持方式在保留主体基础上完成正确比例，不要裁掉文字）。全部重要内容放在画面中央40%宽度内，能承受居中1:1裁切。中央大便签分两行大字“旧历史”“随用随取”；下一行清晰英文“KVMem”。主体是中央竖排小流程：一摞档案（标签“历史 KV”）→ 小放大镜（标签“按需召回”）→ 小工作台/芯片（标签“当前一步”）。标题和小流程所有文字完全在中央正方形安全区。左右仅延续奶油纸纹理和极淡档案、便签涂鸦，没有任何必要文字或关键信息。底部中央小字“蒸馏小余”。暖奶油纸背景，深海军蓝手绘描边，浅蓝与薄荷便签、轻微暖灰阴影，信息图风封面，高质量中文标题，视觉克制。不要出现虚假的品牌logo、百万一次看完、无限记忆等描述。最终文件名article-cover.png。