请只使用原生 image generation 工具美化给定结构底图，生成真实 raster 图，禁止用 SVG 重着色、Python/Pillow 重绘替代原生生成。先用 view_image 阅读参考图，然后 native generation/edit。保留准确文字、节点语义、箭头方向与证据边界，允许大幅优化卡片布局、构图比例、图标和装饰。底图仅是结构参考，不是视觉风格参考。
画风：蒸馏小余知识卡 / Deep Research Sketchnote，warm cream paper background，dark navy hand-drawn outlines，pastel sticky-note rounded cards，Chinese labels，mobile-readable，专业而亲切的手绘工程图解。不要企业 PPT/发亮胶囊/纯空方框/暗黑赛博。增加真正有解释作用的文档、表格、数据库、放大镜、机器人、SQL 小终端图标；轻微纸感，清晰粗线，浅蓝/薄荷/淡黄/桃粉。文字在 390px 手机宽仍能读懂，画面接近方形，不能画成细长海报。产出一个 PNG，写到指定输出目录。
结构参考图（先读取）：/Users/yjcjour/Documents/code/2026/4/blogs/post-to-wechat/2026-11-09/auto-ontology-source/illustrations/semantic-map-base.png
图片标题：业务词语怎样落到数据库
副标题：教学示意：假设按发票明细金额统计收入
四块主内容：
1 顶部“业务概念：发票明细”，短解释“名字与描述，让人知道在谈什么”。文档/标签图标。
2 中间左“列属性：金额”，内容“Invoice Line”“extendedprice”“映射回真实物理列”。小表格图标。
3 中间右“沿关系找日期”，内容“发票明细 → 发票”“invoicedate”“日期来自关联的发票”。画两个相连的小表图标。不可画成日期是发票明细自己的物理列。
4 下部“SQL 口径：如何计算”，内容“SUM(extendedprice)”。终端/计算器图标。
顶部概念分成左右两支，左右卡片汇合到 SQL 口径，箭头必须明确向下，无双向或反向箭头。
底部结论条：“有名字、有位置，也要有连接与计算定义”。
这是假设/教学示意，必须保留副标题，不得添加“已认证”“保证正确”“实测”。SQL 只是举例，不要加额外过滤或计算公式。最终保存 semantic-map.png。
