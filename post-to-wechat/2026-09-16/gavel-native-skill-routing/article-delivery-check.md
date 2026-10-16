# 交付检查

- 成品：article-anti-ai.md，2506 汉字（含图注），6 节，2 张正文图，1 张封面。
- 审稿：已完成两轮内容与表达审查；数字、基线、裁决口径、gate 和 API 访问限制均对照原文。审稿不等于检测器保证。
- 图像：原生 Codex imagegen，流程图和指标图 1448×1086；封面 2350×1000。已查看全部图，1:1 居中裁剪文字、流程完整。
- 渲染：原 create-wechat-article 单独 renderer 文件不存在，采用发布技能当前 baoyu-md 渲染引擎；grace/#0F4C81。正文保持纯 HTML 内联样式。
- 微信兼容：清理渲染器字面量列表标记，恢复 ul/disc、ol/decimal 与 li/list-item，防止双编号或丢编号。发布目标为规范化后的 doocs-wechat-rendered.html，来自 article-anti-ai.md；优化 Markdown 已另做 dry-run，识别两张图和正确元数据。
- 430px 浏览器 QA：scrollWidth=430、overflow=0，两张图成功加载；H2=6/H3=0，table=0，无旧紫色，无图片占位符。证据位于 research/mobile-check.json、mobile-first-screen.png、mobile-routing.png、mobile-full.png。
- 知识库：新增两条 manifest，apply_tags 仅修改两篇新笔记；关联写入 frontmatter 与 wiki。原始捕获 HTML/PDF 未修改。inventory 的 123 个未分类（包含依赖目录等）和 link_check 的 1 条历史死链在修改前已存在，没有本次新增错误。工作区另有其他任务的变更，本任务未覆盖。
- 当前远端状态：未创建草稿。微信 token 接口返回 40164。代理出口 104.251.232.224、直连出口 121.32.254.147 均不在白名单；没有获得 token，也没有上传素材或调用 draft/add。
- 等待用户将直连出口 121.32.254.147 加入公众号 IP 白名单后，用仅本次进程禁用代理的方式重新调用相同发布脚本，再以相同 media_id 执行 research/verify-draft.ts。凭据始终从现有受控文件读取，不写入产物。
