生成 1 张原创中文工程流程知识图，供微信公众号正文使用。16:9 或 3:2 高分辨率横版。必须用 Codex 原生图像生成工具生成 raster 图片，不能用 Python、Pillow、SVG、HTML、Canvas、程序绘制或排字替代出图。保存为 dual-channel.png。

蒸馏小余知识卡 / Deep Research Sketchnote style, warm cream paper background, dark navy hand-drawn outlines, pastel sticky-note cards, centered title, compact knowledge-card density, clear engineering flowchart, Chinese labels, mobile-readable, not photorealistic, not corporate PPT, not bright blue/orange poster.

单一解释目标：TIDER 用时间定位辅助检索，语义通道始终开启；时间窗不能全局硬过滤语义候选。保留下面准确关系，宁可精简装饰，也不要改变箭头。

标题：“两路找证据，合并后再排序”
上方一条短链：
“问题 + top 30 时间线摘要” → “Qwen3-1.7B 定位器” → 小输出卡“需要时间？”以及“预测时间窗”。
主区中部为上下平行两条通道：
上条浅蓝便签“语义通道 · 常开”，小字“BGE-M3 + BM25”，独立直达合并处；语义通道不穿过时间开关，不穿过时间窗，不经过时间过滤器。
下条浅绿便签“时间通道 · 按需”，由“需要时间？”控制启用；经过“时间窗重叠候选”，再指向同一合并处。
两路清楚汇合到“候选合并”，随后 → “距离重排” → “top 20 证据” → “下游回答模型”。
主区可以采用左侧两路、右侧纵向三步来提高中文字大小。禁止画成所有数据先过时间窗再分两路，禁止把时间定位器画成回答模型。
在语义通道旁用小标签强调：“始终保留”。在时间通道旁用小标签：“按需开启”。
底部浅黄色 takeaway 条，大字：“时间补线索，语义留容错”

视觉：暖奶油纸底，深海军蓝圆润手绘轮廓与箭头，低饱和浅蓝、浅绿、浅黄圆角便签。中文短标签大而清楚，top 30、top 20、Qwen3-1.7B 拼写准确。只用一个很小的机器人或放大镜辅助，禁止大面积装饰，禁止真实品牌 logo。
