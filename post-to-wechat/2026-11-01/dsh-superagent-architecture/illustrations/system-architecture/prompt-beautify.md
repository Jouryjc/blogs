请使用原生 image generation 编辑工具美化一张已经源码核对过的整体软件架构图。必须先用 view_image 检查参考 PNG，再以该 PNG 为 referenced_image 编辑输入；不能只根据文字另画一张概念图。
参考图绝对路径：/Users/yjcjour/Documents/code/2026/4/blogs/post-to-wechat/2026-11-01/dsh-superagent-architecture/illustrations/system-architecture/dsh-superagent-system-architecture.png
可核对 SVG：/Users/yjcjour/Documents/code/2026/4/blogs/post-to-wechat/2026-11-01/dsh-superagent-architecture/illustrations/system-architecture/dsh-superagent-system-architecture.svg

任务：把严谨的平面组件总架构图美化成专业中文技术博客配图。保留完整纵向布局和所有内容，约1440:2200纵横比，尽可能高分辨率输出，文字需可放大清晰阅读。暖米白纸底、深海军蓝文字、极轻手绘描边、浅蓝/薄荷/淡橙/淡紫模块分区、克制的线性图标。不要机器人卡通遮挡信息，不要海报式大标题挤占内容，不要放大留白，不要删减为了美观简化。

严格不变项：所有组件名、中文说明、分组、关键连接、箭头方向、线型语义、宿主边界、底部限制和图例。尤其 Engine→Policy(读规则)、Engine→SourceRegistry(SourceScope) 方向必须保留，Source插件→Engine receive，HTTP写→Engine，Views只读→Store，Engine→Store atomic，Engine→MasterAssessor 与 decide 回调、Engine→DshExecutor 与汇报回调，Engine→Outbox，三个适配器登记Effects，Effects提交后运行各自handler，只有会话类handler下接Sessions；Outbox通过Registry/Channel回原会话。Settings+Prompts、Passes、Runtime服务端范围、SQLite与DSH Session Persistence是不同层次，不能混成长期记忆。主Session与Engine不是同一组件。保留Engine五部件Intake/Evals/Tickets/Assignments/Replies与领域对象行，保留外部GitHub、可选飞书、Web Panel。不要添加不存在的长期记忆数据库、沙箱、消息中间件或新Agent。

不要改图的知识内容。正文代码英文和中文标签要求正确无缺字；不允许翻译、更名、把API名换成概念名。图例与箭头颜色可协调但含义不变。保留6337fc8版本标签和“独立目录≠安全沙箱；持久化重试≠任意外部操作恰好一次”的边界。

只调用原生图片编辑来美化，不使用代码重绘来伪造美化结果，不使用Gemini等provider fallback。最终文件命名 system-architecture-polished.png。完成后查看生成图，报告是否保留全部组件及边界，若有结构漂移如实告知，不要声称通过。
