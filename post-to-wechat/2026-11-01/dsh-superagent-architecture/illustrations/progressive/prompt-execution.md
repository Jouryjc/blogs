用原生 image generation 编辑工具美化一张简洁中文技术图。先 view_image 检查这个参考图，再以它为 referenced_image 进行原生编辑：
/Users/yjcjour/Documents/code/2026/4/blogs/post-to-wechat/2026-11-01/dsh-superagent-architecture/illustrations/progressive/base-execution.png

保留参考图的所有中文和英文文字、节点数量、箭头、分支及方向。只改视觉样式：暖奶油纸底、深海军蓝字、浅蓝/薄荷/淡紫/浅橙卡片、轻微手绘线条，克制的线性图标可加在不挤字的位置。中文大字，手机正文326px宽也能读清主节点。保持约720×620（或640）的短图比例，绝不做纵向长图，不要缩小字体、增加组件或装饰文字，不要用大型插画取代节点。尽量1440px以上宽，原图主要文字28–34px、次级24px对应的可读性必须保留。

这张图的不可改语义：此图是跟进PR的示例：独立工作会话→提交ready报告→等待审核/跟进→满足结束条件。保留“仍有后续工作时，任务继续”和“ready报告≠任务结束”，不要改成ready立即完成。

仅进行一次原生图像编辑；如出现结构漂移，保存候选并说明未通过，不反复修图。不要使用Python/代码生成位图冒充原生结果，不使用第三方provider。输出候选名 polished-execution.png，保存后查看实际生成图检查全部文字和箭头。最终报告实际分辨率及是否有语义变化。