你是中文技术知识卡的插画设计师。用户明确嫌上一版“巨字+空方框”太丑，这次必须恢复初始参考图的精致手绘工程图解风格。请用原生 image generation/edit 完成，不允许只输出SVG渲染或用代码把底图变色假装原生图。

工作顺序：先view_image看下面四个图；原生工具调用 referenced_image_paths 必须实际包含四个绝对路径：第一张仅为信息结构与文案底稿，第二/第三张提供最初视觉风格；第四张是本次已审美验收的总览图，优先统一到第四张的新整套风格。不能把第二/第三张的逻辑、文字抄进新图。
- /Users/yjcjour/Documents/code/2026/4/blogs/post-to-wechat/2026-11-01/dsh-superagent-architecture/illustrations/editorial-v2/base-durability.png
- /Users/yjcjour/Documents/code/2026/4/blogs/post-to-wechat/2026-11-01/dsh-superagent-architecture/imgs/architecture.png
- /Users/yjcjour/Documents/code/2026/4/blogs/post-to-wechat/2026-11-01/dsh-superagent-architecture/imgs/followup.png
- /Users/yjcjour/Documents/code/2026/4/blogs/post-to-wechat/2026-11-01/dsh-superagent-architecture/illustrations/editorial-v2/final-overview.png

视觉目标：1536×1024、3:2横版，奶油纸张、深海军蓝略不规则的手绘描线、低饱和淡蓝/薄荷/黄/紫铅笔排线填色、黄色马克笔标题带、精致便签与资料档案、物件小场景、鲜明易识别的工程图标。原始两张风格参考那样，有可爱的工程师/机器人辅助讲解。必须有视觉叙事，而不是仅给矩形加图标：终端像一个工作现场、报告像一份真实画出来的报告、审核有操作PR的人、数据落盘有账本和队列。可重新安排构图、卡片形状、字大小及画面重心；这是视觉重设计，不锁原图坐标！只锁信息含义、节点、方向和边界。图形场景应占约三分之一到一半，不要满图都是超大文字；标题低于画面高度15%，标签短而清楚，主次有层次，所有主要标签在手机上可辨。

拒绝：干净企业PPT、光滑发亮圆角胶囊、巨大字海报、纯文字方框、大片无意义留白、阴影玻璃感、无语义装饰、增加新模块、错箭头、缩小为不可读细字。请从原始style refs借鉴粗细线与铅笔细节，不能再沿用前次progressive图的扁平空框视觉。

内容规范：
标题：“先记下要做什么，再执行”。副标题：“服务重启后，沿着已保存的记录恢复”。
左侧一个完整“同一笔数据库事务”分组，里面分别画任务账本“保存状态”和堆叠待办卡“登记动作”，中间加号，下方一个SQLite存储圆柱，短注“状态与待办一起落盘”。这两个写入在一个事务，不是两个外部服务。
中间 Effects 的齿轮/调度工作台，标签“Effects 调度执行”。从事务分组向它的箭头上写“提交后”，表示外部动作在事务提交后才执行。
右侧上方编程worker的终端工作场景，标签“执行任务”；右侧下方信封/发件盘飞向讨论网页，标签“发送回复”，小标“Outbox → 渠道”。这两路都由Effects分出去，不要画所有任务经Outbox。
从Effects下方返回左侧存储的细回环箭头标“重启读取”，表现从已保存的待办恢复。
底部结论条：“提交之后执行，失败后按记录重试”。不要增加“恰好一次”“永不丢失”“任意命令无缝续跑”的保证。

标记仅需右下角短注“依据源码整理 · 6337fc8”。只输出一张最终原生PNG，文件名 final-durability.png。出图后用view_image查看是否有中文字错、节点缺失、箭头或条件漂移，且是否明显恢复style refs的视觉层次；如果有明显错误，最多做一次定向原生编辑修复。不可自动把SVG底图当成最终结果，也不把没美化的底图声称成功。最终回复实际文件路径和如实QA。
