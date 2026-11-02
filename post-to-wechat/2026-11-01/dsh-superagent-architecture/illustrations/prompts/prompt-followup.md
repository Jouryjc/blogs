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


生成一张横版 3:2 高分辨率中文技术知识卡，解释 dsh-superagent 的订阅追问机制。使用原生图像生成工具，保存 followup.png。
标题：“追问接着做，授权不变大”
副标题：“同一段讨论里的后续消息怎么走”
画三条清晰泳道，左至右流向，箭头不交叉：
第一条（浅蓝）：左卡“首次请求” → 中卡“Eval 接单判断” → 右大卡“Ticket 任务”，右大卡内部下方有小纸条“Mandate：原授权范围”。
第二条（浅绿）：左卡“已订阅 Thread”下方小字“人的后续消息” → 中卡“Subscription 投递” → 右卡“送入已有 Ticket”；在该路径上方写短注“已送达任务的追问，不再走 Eval”。右卡下方小字“作为上下文，按原授权处理”。
第三条（浅粉）：左卡“人明确停止任务” → 右卡“禁止新消息自动恢复”，配小停止标志。
底部单独黄色提示条：“上下文可以增加，授权范围不会自动扩大”
底部很小注：“依据源码整理 · 6337fc8”
技术边界：第二条讲已有普通订阅的追问，不讲 context-only 订阅；不写‘所有消息都可发起新任务’，不写‘任何人都能扩权’。人明确停止任务的结论不要改成模型结束任务。不要画锁代表系统沙箱，不声称运行隔离。排版紧凑清晰，大字足够手机阅读。无真实 Logo，无照片，无 3D。
