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

生成一张中文手绘知识卡，4:3，建议 1600x1200，奶油纸底、深海军蓝线、低饱和便签，所有字手机清晰。主题标题「选对技能 ≠ 完成任务」。两块上下卡片。第一块标题「书面任务：SRA-Bench」，呈现两条清晰对比条，文字「Gavel 87.34%」「8B 检索 + 8B 重排 73.98%」，旁边大字「+13.4 个百分点」。卡片下标注「裁决后 Hit@1 · 作者报告」。第二块标题「运行中：Skill-Use」，主数字「90.9%」，下面写「正确技能触发率」，旁边简单流程图「触发」→「选对」→「执行」→「交付」，仅前两步高亮，后两步空心浅灰，表达触发不代表交付成功。底部结论条「看清指标，再判断收益」。最底小字「来源：arXiv:2609.15982v1」。不使用任何夸大词，不画任务完成90.9%。