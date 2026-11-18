请只使用原生 image generation 工具美化给定结构底图，生成真实 raster 图，禁止用 SVG 重着色、Python/Pillow 重绘替代原生生成。先用 view_image 阅读参考图，然后 native generation/edit。保留准确文字、节点语义、箭头方向与证据边界，允许大幅优化卡片布局、构图比例、图标和装饰。底图仅是结构参考，不是视觉风格参考。
画风：蒸馏小余知识卡 / Deep Research Sketchnote，warm cream paper background，dark navy hand-drawn outlines，pastel sticky-note rounded cards，Chinese labels，mobile-readable，专业而亲切的手绘工程图解。不要企业 PPT/发亮胶囊/纯空方框/暗黑赛博。增加真正有解释作用的文档、表格、数据库、放大镜、机器人、SQL 小终端图标；轻微纸感，清晰粗线，浅蓝/薄荷/淡黄/桃粉。文字在 390px 手机宽仍能读懂，画面接近方形，不能画成细长海报。产出一个 PNG，写到指定输出目录。
结构参考图（先读取）：/Users/yjcjour/Documents/code/2026/4/blogs/post-to-wechat/2026-11-09/auto-ontology-source/illustrations/query-flow-base.png
标题：一次问题怎样变成 SQL
副标题：主路径示意 · 修复次数有限
五块主内容，推荐紧凑竖向五层，整体接近正方形而不是狭长海报，每层短而有语义图标：
① 实体检索：把问题里的概念定位到属性。放大镜+标签。
② 准备候选与路径：补齐相关表、连接列与 SQL 定义。小连接表格。
③ LLM 生成 SQL：结合业务含义与物理 Schema。小机器人+SQL 终端。
④ 静态检查与执行：发现问题后，按限额修复。检查清单+数据库。
⑤ 返回答案与 SQL：保留可检查的查询依据。结果卡片。
主线单向 1→2→3→4→5。4 到 3 一条侧边虚线回箭头，旁边横写“有限修复”，不得构成无限循环语义。没有成功不能继续返回答案的暗示无需增加。
底部结论条两行：“查询前数据库预探测：可选，默认关闭”“虚线为有限修复；检查不等于结果保证”。这一条件必须清楚可读。不要添加 rerank 必经阶段，不画跨库联合查询，不画已认证必然正确。最终保存 query-flow.png。
