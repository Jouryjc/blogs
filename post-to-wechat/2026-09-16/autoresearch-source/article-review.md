# autoresearch 源码文章审稿记录

日期：2026-09-16。状态：正文事实与编辑终审通过；交付本地 Markdown 与 HTML 阅读版。

## 主张、读者与事实范围

本文帮助使用编码 Agent 的开发者，从源码判断 autoresearch 如何把代码修改、单次训练评估、实验记录与 Git 回退连接起来，以及迁移这套方法前需要补什么。

文章类型：源码机制拆解，按材料密度组织为六节，不为满足通用深度稿字数增加背景。沿用蒸馏小余 2.0：结论先行，具体机制支撑判断，短段落，必要代码与可复用检查项，结尾收在下一步动作。

依据：`raw/autoresearch-228791f-source.md` 及对应源码快照，固定提交 `228791fb499afffb54b46200aca536f79142f117`。已交叉阅读 README、program.md、prepare.py、train.py 与依赖声明；独立源码审计和独立编辑审稿均完成。未运行 GPU 训练，不给出任何亲测性能或提升幅度。

使用规则：`.agents/skills/xiaoyu-wechat-article-reviewer/SKILL.md`，以及 `/Users/yjcjour/.codex/skills/create-webchat-article/references/xiaoyu-style.md`、`anti-ai-editing.md`。内容和事实优先于词表指标，不因增长评分强加 CTA。

## 三项实际修改

1. **第 04 节计时口径：修正。** 原稿把 dt 称为完整 step 的耗时，范围略宽。根据 train.py 543–579，改为参数更新中前向、反向、数据加载等计时片段，并明确后面的日志与垃圾回收不在其中。保留前 11 个 step 不累计、最终评估另计。将“完成学习率退火”收紧为“推进学习率退火”，避免暗示最后一次更新必然使用终点学习率。
2. **第 02 节回退语义：补足。** 根据 program.md 104，只承诺文档要求 Agent 回到原版本。补充文档未指定 reset 完整命令，实际需要确认工作区恢复。没有把它写成仓库内置的可靠回滚器，也没有断言现有回退一定失败。
3. **第 03、06 节引用：补证。** 8192 词表与 2048 序列长度增加 prepare.py 30–45 链接；GPU 要求与 CPU/MPS 边界增加 README 21–23、67–71 链接。原有 14 个 Markdown 链接保留，增加 3 个精确证据链接。

## 按阅读顺序检查

- **标题/摘要/首屏：保留。** 标题承诺自动改代码做实验，首屏立即交代单 GPU、外部编码 Agent、评估与回退。源码解读边界明确，无无依据的科研突破表述，无伪造亲历。
- **第 01 节：保留。** 三份文件职责和外部 Agent 角色清楚，不把 train.py 的训练循环混同于 Agent 实验编排。
- **第 02 节：补足后保留。** 先 commit 后运行、TSV 不随提交回退、正常日志摘要读取、简化例外都有出处。TSV 没有被描述成可靠数据库。
- **第 03 节：保留并补引用。** 模型配置区分类默认值与实际值；Muon/AdamW 以显式参数组解释。每轮初始化、没有 checkpoint 读取与保存有代码依据。
- **第 04 节：收紧后保留。** 时间预算对应明确变量和累计逻辑，跨硬件与长训推断有限定。
- **第 05 节：保留。** BPB 定义、特殊 token 排除、训练分词器排除验证 shard 与源码一致。复跑、独立最终评测和过度选择风险属于工程分析，未写成仓库提供的能力。
- **第 06 节/结尾：保留。** RAG、Prompt、SQL 为迁移建议；总预算、独立保护评测器为待补项。启动命令作为读者操作入口，没有在本任务执行。结尾回到先做好单次实验，再自动重复的具体动作。

## 实际指标

脚本：`/Users/yjcjour/Documents/code/2026/4/blogs/.agents/skills/xiaoyu-wechat-article-reviewer/scripts/article_metrics.py`。

| 字段 | 初稿 | 终稿 |
| --- | ---: | ---: |
| chinese_chars_excluding_code | 2537 | 2628 |
| paragraph_count | 50 | 51 |
| heading_count_h2_to_h4 | 6 | 6 |
| link_count | 14 | 17 |
| image_count | 0 | 0 |
| code_block_count | 3 | 3 |
| ai_smell_hits | [] | [] |
| cta_keyword_hits | [] | [] |

两个版本均有原样告警：`CTA/follow-conversion signals are weak.` 和 `No images found; WeChat technical articles often need at least one visual anchor.` 本次任务是源码文章写作，正文用流程顺序、短代码与检查项解释机制；未因告警生成图片或强加关注话术。零词表命中不能证明作者身份或替代终审。

编辑评分（主观量表，非检测概率）：定位 10/10，标题 14/15，首屏 14/15，结构密度 14/15，可带走的内容 15/15，判断 9/10，移动阅读 9/10，传播资产 8/10，合计 93/100。评分不用于覆盖事实问题。

## 定稿前五问与双向核对

1. **段落形状：通过。** 职责、实验顺序、模型配置、计时、公式、迁移清单按不同信息展开；没有每节重复设问、三点、金句。
2. **具体性：通过。** 主判断绑定文件、变量、指标和条件；计时与回退的过宽表述已收紧。
3. **动词/过渡/列举：通过。** 三个文件和四项迁移检查均有具体对象，步骤顺序不为去模板感打乱。
4. **标点与分段：通过。** 无正文宽表格，代码保留短例子，段落按语义推进。源码链接使用短标签，不显示长 URL。
5. **模板与首尾：通过。** 标题问题由正文机制回答，结尾落在实验单元的验收，没有泛泛升华或强制 CTA。

终稿新增的是更准确的计时范围、回退边界和三个源码引用；没有新增未经验证的测试结果、个人经历或效果承诺。未删掉重要限制。初稿、终稿的 frontmatter 原键和值一致，代码块与原链接保持不变。

## 阅读版与知识库验证

- 使用本地 baoyu-md 渲染器生成 grace / #0F4C81 阅读版。HTML 保留可点击的行级源码链接，额外展示文章标题；本次未进入公众号发布流程。
- 430 × 932 宽度检查：页面 scrollWidth=430，未发现正文、标题或 pre 容器越过视口；6 个 H2、0 个 H3、15 个正文链接、3 个代码块。长代码行在代码区域内横向滚动，不撑宽页面。
- 已人工查看首屏、计时代码和文末截图，字号、引用与强调可读。截图位于 `imgs/`，原始检查结果为 `article-mobile-qa.json`。
- manifest、agent-design / agent-runtime 主题页和首页已加入文章及来源入口；apply_tags 仅修改本次两篇新笔记，0 错误。
- 仓库检查仍有 123 项历史 unclassified，以及一处原有死链：`reports/x-hot-ai-agent-engineering/2026-07-12.md` 中的 `wechat-drafts/2026-06-18-skill-self-improvement-loop`。本次新笔记均已分类，未引入新死链或裸 basename 歧义。

交付入口：`autoresearch-source.md`；正文与 `article-anti-ai.md` 一致。原稿保留为 `article-original.md`。

## 2026-09-16 配图增补

按用户要求增加两张正文图，原文上面的指标与无图说明保留为初次交付记录。本次仅在两节末尾插入图片和图注，标题、frontmatter、原有文字、代码与引用均未改变；移除新增块后，主稿哈希与增补前一致，article-original.md 哈希也保持一致。

- 第 01 节末：`imgs/autoresearch-roles.png`。1536×1024，解释 program.md、人、外部编码 Agent、train.py 与 prepare.py 的分工。核对了 Agent 位于 Python 文件边界之外、修改箭头指向 train.py、数据与评估箭头从 prepare.py 指向 train.py；固定边界明确为指令约定。
- 第 02 节末：`imgs/autoresearch-loop.png`。1536×1024，解释先提交再训练、先记录再判断，以及保留/回退后继续下一轮。核对了 300 秒计时限定、简化例外与代码回退的含义，没有把训练权重当成循环产物。

两图采用奶油纸底、深蓝手绘轮廓与低饱和卡片。生成方式为 Codex 原生图像生成：第一张经 codex-image-gen 子进程完成；第二张子进程遇到网络连接失败后，由并行子代理在当前任务中调用原生 image_gen 完成，未切换 provider API。提示词保存于 `illustrations/prompts/`，生成结果保存于各图目录。

更新指标见 `article-metrics-illustrated.json`：中文字符 2712，55 段，6 个小标题，2 张图片，3 个代码块，ai_smell_hits=[]；仅余 CTA 提示，不添加强制关注文案。

阅读版已重新渲染，并替换发布用图片占位为相对路径 img 标签。430×932 手机宽度下两图均加载成功，原始尺寸均为 1536×1024，页面宽与 scrollWidth 都为 430；正文显示宽度 366，无裁切和横向撑宽。已查看两张图片所在段落的截图，主流程可扫读，细注可通过点击图片打开原图查看。检查结果为 `article-mobile-illustrated-qa.json`，截图保存于 `imgs/mobile-*-illustrated.png`。

## 2026-09-17 封面与公众号提交准备

用户要求新增封面并提交公众号草稿。已生成 `imgs/article-cover.png`，1923×818，比例约 2.35:1，沿用正文奶油纸底知识图解风格。首版的流程卡片偏宽，经原生图像工具定向修订后，标题“让 Agent / 自己做实验”、autoresearch 标签和“改代码→跑实验→看结果”均完整落入中央方形区域。实际浏览器 1:1 裁剪已核验，证据为 `cover-image/cover-crop-qa.png`。

主稿与优化稿只新增 `author: 蒸馏小余` 和 `coverImage: imgs/article-cover.png` 两个 frontmatter 字段，旧字段、正文、原稿和两张正文图均保持原样，哈希对照通过。

Markdown 发布预演已通过：作者蒸馏小余、标题和 66 字摘要正确、placeholderImageCount=2。使用 grace / #0F4C81，发布版按当前技能默认将外部源码链接整理到文末引用。`wechat-publish-preview.html` 的 430px 浏览器检查无横向溢出、图片丢失或占位符残留。

**远端状态：未创建草稿。** 获取 access_token 的预检被微信接口以 40164 拒绝：默认代理出口 `104.251.232.224`、本次直连出口 `121.32.254.149` 都不在公众号接口 IP 白名单中。没有 token，未上传素材，未调用 draft/add，因此没有 media_id 或 draft/get 成功证据。已请用户将默认出口加入白名单。原因与就绪文件记在 `publish-error.json` / `publish-result.json`；这里只记录失败状态，不能当成成功发布证据。

解除后直接使用当前 `article-anti-ai.md`、明确封面路径与同样主题参数提交；成功返回 media_id 后运行 `verify-draft.ts`，核对同一草稿标题、作者、摘要、封面、两张正文图和三张远端图片的可达性。凭据只从现有受控配置读取，没有写入任何交付产物。

## 2026-09-17 路由纠正与实际提交完成

用户指出应当通过 `sg-2c4g-reality` 访问微信 API 后，进一步核查了本机 Clash Party。源订阅 `sg-weixin-cnix` 中的规则为 `DOMAIN,api.weixin.qq.com,WeChat API`，且该组唯一节点就是 `sg-2c4g-reality`；应用设置启用了 `enableSmartCore` 和 `enableSmartOverride`，生成的工作配置及运行态规则却把目标改成了 `Smart Group`。对一次无凭据微信 API 请求抓取运行态连接，确认链为 `Smart Group → 新加坡 A06 移动优化`。

因此，上一节要求用户新增 `104.251.232.224` 白名单的建议被撤回：该出口来自被覆写后的分流，并不是用户预期的专用线路。该失败记录保留为历史，并在 publish-error.json 中标记 resolved。

本次通过一个只含现有 `sg-2c4g-reality` 节点的临时本地代理完成验证与提交，没有更改 Clash Party 的全局设置。经该节点获取 access_token 成功，随后调用 draft/add 成功，并对返回的同一 media_id 执行 draft/get 回读。

- 草稿 media_id：`GHixSPLvYVluGTAOLz6FeYCDtMzqx1XPGvQd9MNg84MqgNDnyT6l9qy5P_EK7e4y`
- 标题、作者蒸馏小余、摘要均匹配；一篇文章、一个封面、两张正文图。
- 封面和两张正文图的远端地址均返回 HTTP 200。
- 正文无本地路径或占位符，固定源码提交引用与经典蓝样式保留。
- 证据：publish-result.json、publish-verification.json、remote-draft.json、remote-draft.html、publish-routing-diagnosis.json。

提交与回读结束后，临时代理已停止，其临时配置中的节点认证信息已删除。Clash Party 默认 7890 入口的智能覆写规则仍属于单独的长期配置修复范围；本次发布并未修改它。

## 2026-09-17 小余原始人物形象更新

用户提供 `/Users/yjcjour/Desktop/Jouryjc/头像.png` 作为人物形象依据。使用原生 imagegen 对封面左侧工程师和分工图左上工程师做定向编辑，保留黑色蓬松头发、黑框墨镜、露齿笑容、深蓝灰白拼色连帽外套，并沿用使用电脑的姿态。AI Agent 机器人保留技术角色含义；第二张流程图没有人类角色，因此原图保持不变。

- 新封面：`imgs/article-cover-xiaoyu-v2.png`，1922×818。
- 新分工图：`imgs/autoresearch-roles-xiaoyu-v2.png`，1536×1024。
- 经检查后同步替换主稿已引用的 `imgs/article-cover.png` 与 `imgs/autoresearch-roles.png`；Markdown、旧 frontmatter、原始稿、流程图均通过哈希不变校验。
- 旧资产、原头像副本、编辑提示词与核验记录保存于 `illustrations/identity-update-v2/`。此规则只作用于本篇文章，没有修改其他历史文章或全局技能。
- 人物特征、图中文字、箭头方向、封面方形裁剪和 430px 正文展示均检查通过；无图片丢失与页面横向溢出。

同步远端前，原 media_id 的 draft/get 返回 40007（invalid media_id）。随后扫描全部 52 份草稿，没有找到 autoresearch 匹配项；原编号失效的具体原因不作推断。沿既有草稿交付流程，将更新后的本篇重新保存为一份草稿。

新 media_id：`GHixSPLvYVluGTAOLz6FeU98OsPyfBnLF10_zFQn8qExoN6I8t3l6CrnJwh65V97`。

本次仍使用仅供本次任务的 `sg-2c4g-reality` 出口。Markdown dry-run 通过，draft/add 成功，新 media_id 的 draft/get 回读通过。封面素材 ID 与第一张正文图 URL 已与旧记录对照，确认确实更换；标题、作者、摘要、两张正文图数量与文章内容正确，三张远端图片均 HTTP 200。完整状态见 `illustrations/identity-update-v2/delivery-result.json` 与当前 `publish-verification.json`。任务结束后临时代理及含节点认证信息的临时配置已清理。
