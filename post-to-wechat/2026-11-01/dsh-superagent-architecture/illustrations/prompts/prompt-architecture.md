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


Generate one polished high-resolution Chinese technical sketchnote infographic, landscape 3:2, about dsh-superagent code architecture. All required labels must be correct, readable on mobile. No logo. Save architecture.png. Use native image generation, not code illustration.
Title: “一条请求，如何变成可执行任务”
Subtitle: “dsh-superagent · 初始请求主路径”
Layout: a centered 6-card serpentine flow in two rows, with numbered cards 1–6 and unambiguous arrowheads. First row left-to-right cards 1,2,3. Down arrow from card 3 to card 4 on right of second row, then second row right-to-left cards 4,5,6. Each card only the stated text:
1 “GitHub / 飞书” and “Source 收事件”
2 “Trigger / Thread” and “事件与会话”
3 “Eval 接单判断” and two inset labels “Gate 硬规则” → “Assessment 研判”
4 “Ticket + Mandate” and “任务 + 授权范围”
5 “Assignment” and “DSH Executor Session”
6 “Channel” and “结果回原会话”
Around cards 2–6 place one very light boundary labeled “dsh-superagent 编排层”. The label DSH Executor Session must visually sit on the boundary between the bundle and a separate bottom host band “DeepSeek Harness 宿主：Session · 工具 · 模型”. Connect host band to card 5 using a subtle line labeled “承载执行”.
A small slim upper bar for “Runtime 调度” spans flow. A small slim support bar under flow inside bundle reads “SQLite 状态 · Effects 队列 · Outbox 回信”. These are side rails, not flow steps.
Bottom takeaway: “先决定能否接单，再执行并回传”
Very small footer: “依据源码整理 · 6337fc8”
Avoid implying all follow-up messages need Eval. Explicitly retain subtitle 初始请求主路径. Don't add isolation, guarantee, distributed cluster, memory claims. Clear 3–7 cards not dense tiny text. Warm cream paper and navy outlines, muted pastel cards. Ensure arrows do not cross any text.
