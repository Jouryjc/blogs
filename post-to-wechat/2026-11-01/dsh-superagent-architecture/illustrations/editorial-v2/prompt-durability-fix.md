请用原生image editing对这张已完成的图片作一次极小的定向修复。先view_image检查，然后用referenced_image_paths包含这一张目标图：
/Users/yjcjour/Documents/code/2026/4/blogs/post-to-wechat/2026-11-01/dsh-superagent-architecture/illustrations/editorial-v2/native-durability/final-durability.png

只改右下角“发送回复 / Outbox→渠道”旁的网页窗口内部：它现在有绿色微信图标和蓝色品牌图标，这是错误平台暗示。删除这两个品牌图标，换成两个中性的对话气泡/评论框，在两个气泡旁分别清楚写“GitHub”和“飞书”。不得出现微信、钉钉或其他新增平台，也不要使用官方商标Logo。保留这个窗口的大小位置、信封和Outbox篮子。

严格保持其余画面像素风格和所有语义内容、文字、箭头方向、分组、颜色、角色、标题、脚注不变。不重构整张图。1536×1024。一定使用原生图像编辑，不通过代码修改图片，不返回原文件假称已修好。

保存到指定目录，文件名 final-durability.png。生成后view_image核对修复，确认右下是GitHub / 飞书中性对话窗口，其他内容没有漂移；如实返回JSON。
