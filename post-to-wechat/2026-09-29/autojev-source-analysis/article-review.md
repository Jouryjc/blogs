# 《Agent 接多个模型，先把路由、协议和回退接稳：AutoJev 源码拆解》审稿记录

## 范围、主张与证据

- 素材：ThinkAny 的 [AutoJev 仓库](https://github.com/thinkany-ai/autojev)，固定提交 `3676133e7337227f69a467a68e8f722463a254f2`（2026-09-28）。正文涉及的代码链接均锁定此提交；研究边界另见 `research/source-notes.txt`。
- 目标读者与决策：已在 Codex、Claude Code 等 Agent 间切模型的开发者，判断本地网关该怎样验收路由、协议、故障处理和配置恢复，再决定是否接管默认模型入口。
- 文风依据：`/Users/yjcjour/.codex/skills/create-webchat-article/references/xiaoyu-style.md` 与 `anti-ai-editing.md`；审稿技能和实际指标脚本为 `/Users/yjcjour/Documents/code/2026/4/blogs/.agents/skills/xiaoyu-wechat-article-reviewer/` 与其 `scripts/article_metrics.py`。
- 证据类型：源码直接确认、由源码推断的工程成本、给读者的验收建议分别表述。没有写成本人亲测、真实 Jev 在线推理或供应商兼容结果。

## 标题候选

1. **选定**：Agent 接多个模型，先把路由、协议和回退接稳：AutoJev 源码拆解（工程动作与源码路径）。
2. 稳妥：AutoJev 源码拆解：本地网关怎样连接 Agent 与模型（对象说明）。
3. 大众：让 Codex 和 Claude Code 共用模型入口，需要接住哪些故障（读者场景）。
4. 专家：从 Axum 入口到 SSE 桥接，读 AutoJev 的一次请求（代码调用链）。
5. 边界：流式输出断了还能换模型吗？看 AutoJev 的回退实现（能力限制）。

## 两轮审稿与实际修改

- **首屏与主线**：初稿用三个具体接入问题开头，保留；压短总判断，明确适用范围是固定提交的静态源码审阅。每节沿一次请求推进，收尾给出固定模型、路由、故障和配置还原的验收顺序。
- **事实精度**：明确速度优先在本地使用样本，不调用 Jev；成本优先在本地终裁，20% 是确认节省的切换门槛。写清 OpenRouter Decisions 对 `confidence` 的要求，旧式自定义服务不提供该字段时不应误当作低信心回退。源码与文档对自动回退、namespace 工具的描述不一致时，以固定提交的当前代码为准。
- **边界**：把协议转换写成有损映射；把故障转移限制在输出开始前的可重试状态；会话亲和说明缓存上限与首次并发请求的竞态。Provider URL 校验仅写成代码级待修复缺口，未暗示已发生泄露。预检复制大请求的开销明确标为源码推断，没有补造吞吐数字。
- **表达**：删去两处以“真正”抬重点的句式，去掉“配置接管容易，还原才是工程细节”式空对照，改为三方恢复具体动作。保留必要的路由分支和接入清单；结尾停在验收条件，不加通用关注请求。
- **手机排版**：首版 430px 预览的 `/v1/messages` 行内代码使页面宽度达到 560px；终稿改用协议名称，复查 `document.documentElement.scrollWidth=430`、视口为 430。正文两张图在浏览器中加载成功；故障图重做后无底部遮挡，并加图注限定流中断不重放。封面为 2350×1000，中心 1000×1000 裁剪保留标题和主图。

## 指标与事实回查

- 初稿 `article-metrics-before.json`：不含代码汉字 2500、二级标题 6、正文图 0、`ai_smell_hits=["真正"]`。优化稿 `article-metrics-after.json`：汉字 2945、标题 6、正文图 2、`ai_smell_hits=[]`。
- 脚本仍提示 CTA 较弱。本文的最后五步是可复用的接入验收对象，结尾回答标题承诺；没有额外关注/转发要求。词表零命中只表示无候选词，不证明“真人写作”或事实正确。
- 定稿前五问：段落长度随机制和边界变化；成本与性能数字有条件及代码来源；过渡句和列表都承担信息；手机截图核查了标点、行内代码与图片；没有成组的设问、整齐三点、空泛升华。标题、摘要、图注只核对具体性与事实。
- 双向核对初稿与固定提交：未引入真实测试、供应商效果、用户事故或作者经历；保留 Jev 有条件参与、速度/成本本地路径、协议损失、流断不重放、配置三方恢复、明文凭据和本机信任范围。新增的 2 秒/8 秒决策超时和预检复制开销均有源码定位。
- 验证范围：仓库有 Rust/前端测试代码，但当前审稿未运行真实上游或 Jev。独立源码审计尝试 Rust 测试时环境没有 `cargo`，前端独立克隆未安装依赖，因此不把仓库自述测试当作本次运行通过。

## 版式与知识库

- 本地 `grace` / `#0F4C81` 渲染见 `doocs-wechat-rendered.html`；430px 截图见 `research/mobile-first-screen.png`、`mobile-architecture.png`、`mobile-resilience.png`。两张正文图均正常加载，最终视口无横向溢出。
- 知识库新文章在 `_kb_build/manifest.json`、`wiki/INDEX.md` 及 agent-runtime、agent-design、agent-safety MOC 中已关联。`apply_tags.py` 无额外改动，新笔记已分类且无新死链；`link_check.py` 只报旧 `reports/x-hot-ai-agent-engineering/2026-07-12.md` 的一处 wikilink。

## 投递结果

- `wechat-dry-run.json`：`news` 文章，标题/作者/摘要正确，2 张正文图被识别为占位图；该阶段没有提交草稿。
- 默认系统代理取微信 access token 时返回 `40164`，未创建草稿。采用独立临时 Mihomo，仅加载用户机器上已有的 `sg-2c4g-reality` 出口；同时覆盖大小写代理环境变量后，微信 API 成功。没有修改 Clash Party 全局配置。
- `wechat-publish.json` 返回 `success=true`，新建草稿 `media_id=GHixSPLvYVluGTAOLz6Fec_PcbA-BSx9ezTLPiGiUe4M7frGsmSTYHUdFdCjQ2x7`。
- `wechat-verification.json` 用同一 `media_id` 的 `draft/get` 回读：单篇文章，标题/作者/摘要匹配；封面与 2 张正文图存在，正文无本地路径或占位符，源码链接和关键机制章节仍在，经典蓝保留。封面和两张 CDN 正文图均 HTTP 200；完整回读保存为 `remote-draft.json` / `remote-draft.html`。
- 回读后关闭独立代理并删除含节点配置的临时文件；临时端口已确认关闭。浏览器预览会话及其临时配置也已清理。

## 2026-09-29 配图风格改版

- 用户指出首版配图不像“蒸馏小余”。复看规范指名的《Claude 总跑偏？做个 Plugin 固化工作流》本地封面、`plugin-is-package.png` 和 `dev-loop.png`：首版配色基本正确，但封面过空，正文图是等宽卡片模板，缺少具象工程场景、手绘角色、主次层级和编辑式结论条。
- 重新生成封面及两张正文图，参考上述原图的视觉语言，不复制其具体构图或文案。封面从候选 V2 中剔除无源码依据的宣传性边角文字，最终采用 V3；新图保留在 `imgs-v2/`，生成提示词在 `cover-image/redo/`、`illustrations/redo-architecture/` 与 `illustrations/redo-resilience/`。首版远端回读及旧图备份在 `research/previous-style/`、`imgs/previous-style/`。
- 发布路径仍是 `imgs/article-cover.png`、`imgs/architecture-autojev-request-path.png`、`imgs/resilience-v2.png`；三者字节哈希都与旧图不同。封面 2350×1000（2.35:1），430px 宽幅与中心 1:1 裁切可读；两张正文图在 430px 文章页加载成功，页面宽度仍为 430px、无横向溢出。故障图显示“输出前换候选、流中断不重放”，正文图注同步核对。
- `wechat-dry-run-v2.json` 确认同一草稿 `media_id`、`index=0`、2 张正文图。`wechat-update-v2.json` 返回 `success=true, updated=true, index=0`，`media_id` 保持 `GHixSPLvYVluGTAOLz6Fec_PcbA-BSx9ezTLPiGiUe4M7frGsmSTYHUdFdCjQ2x7`。
- `wechat-verification-v2.json` 用该 `media_id` 回读：单篇文章、标题/作者/摘要未变、封面与两张正文图都替换为新远端资源，三张资源 HTTP 200，正文无本地路径或图片占位符；完整回读另存 `remote-draft-v2.json` / `remote-draft-v2.html`。
