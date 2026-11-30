---
title: "T3 Code 实战：用六步组建一支多模型 AI 开发团队"
source: "https://x.com/0xCodez/status/2124586834072330269"
source_author: "Codez (@0xCodez)"
author: "蒸馏小余"
created_at: "2026-11-25"
coverImage: "imgs/cover.jpg"
summary: "让 Fable 拆任务、Opus 分头实现、Astra 做测试、Neon 写文案，再让 Grok Bot 接单。Codez 的 T3 Code 六步教程，附中文提示词和原图。"
tags:
  - type/article
  - topic/agent-runtime
  - topic/agent-design
  - platform/wechat
moc:
  - "[[agent-runtime]]"
  - "[[agent-design]]"
related:
  - "[[codez-t3-code-source]]"
---

# T3 Code 实战：用六步组建一支多模型 AI 开发团队

假设你要给上传接口加一条限制：同一个 API 密钥，每分钟最多请求 60 次。Claude 写完了代码，你想让 GPT 测一遍。把“帮我看看”发过去，GPT 并不知道要看哪份改动，也不知道同一分钟内的第 61 次请求应该返回什么。

**交给下一个 Agent 的，至少要有改动、上下文和验收条件。** 在 Codez 的 T3 Code 教程里，负责人先写规格，开发 Agent 在各自的 Git 工作树里实现，测试 Agent 拿到汇总后的改动，按同一份规格找问题。你留在方案批准和合并这两个位置。

这个分工起自 T3 Code 开发者 Theo。11 月 9 日到 18 日接连有新模型发布，他让 Fable 带开发、Astra 做测试、Neon 写文案，各用原厂工具和订阅。Codez 又给这支队伍配了一个在云端接单的 Grok Bot。下文由蒸馏小余据原文译整，安装命令另按项目文档核对。[Theo 的分工](https://x.com/theo/status/2123273253850628260) · [Codez 原文](https://x.com/0xCodez/status/2124586834072330269)

![T3 Code 在桌面和手机上的界面](imgs/img-002-HXvTbPHWkAAd3sN.jpg)

看图里的两个屏幕：桌面正在汇总离线同步功能的测试结果，手机上等待批准的是另一项任务的数据库迁移。代码、分支和 Agent 会话都在项目所在的电脑上。T3 Code 把它们放到同一个界面，手机也能连回来审批。

![五个角色如何协作](imgs/img-003-HXvVJ5BXoAAKdW0.jpg)

图里有五个角色。**Fable 5.2** 拆任务，最难的一块自己做。两个 **Opus 5.5** 分别处理 API 和界面，各占一个工作树。**GPT-6.2 Astra** 读两边的改动，**Gemini 4 Neon** 等功能定下来再写文档和界面文案。**Grok Bot** 在云端看收件箱、X、Slack 和问题单，发现需求后往 T3 Code 里建任务。你可以先把前四个角色跑通，最后再接 Grok Bot。

## 01　先在放代码的电脑上跑通一个模型

桌面应用和命令行版都能使用 T3 Code。Codez 给安装和首次登录预留了 20 分钟。照着桌面界面操作，装桌面版最省事；想从项目目录启动服务，再选命令行版。[官方安装说明](https://github.com/pingdotgg/t3code/blob/v0.1.11/docs/user/install.md)

### 想从应用列表打开：装桌面版

**macOS · 在终端运行（需要 Homebrew）**

```bash
brew install --cask t3-code
```

**Windows · 在 PowerShell 运行（需要 winget）**

```powershell
winget install T3Tools.T3Code
```

装好后，直接打开 **T3 Code**，进入 Settings → Providers。Intel Mac 也选桌面版。用这一条路线的读者可以跳到下面的“登录并检查模型”。

### 想从项目目录启动：装命令行版

**Apple Silicon Mac 或 Linux（x64、ARM64）· 在终端运行**

```bash
curl -fsSL https://t3.codes/install.sh | sh
```

**Windows（x64、ARM64）· 在 PowerShell 运行**

```powershell
irm https://t3.codes/install.ps1 | iex
```

安装器装的是 `t3` 命令。先在终端输入 `t3 --version`，看到版本号就可以进入项目目录，运行下面这条命令。它会启动本地服务，并在浏览器里打开工作界面。

```bash
t3
```

如果终端提示找不到 `t3`，按安装器输出的提示把命令目录加入 PATH，再开一个终端。只想临时试用、电脑上已有 Node.js 和 npx，也可以直接运行下面这条。遇到是否安装长期使用的 `t3` 命令的询问，选 No 仍能继续试用。

```bash
npx t3@latest
```

### 登录并检查模型

T3 Code 能打开，只代表控制界面已经就绪。模型要在运行项目的那台机器上登录。教程里的四个本地角色用到三个工具：

- **Claude Code** 承担 Fable 和 Opus 两个角色。安装 Claude Code 后运行 `claude auth login`。如果有两个 Claude 账号，在 macOS 或 Linux 的 shell 里可用 `CLAUDE_CONFIG_DIR=~/.claude_personal claude auth login` 给第二个账号单独登录，再到 Settings → Providers 为它加一个指向同一配置目录的 Claude 实例。
- **Codex** 运行 Astra。可以在首次设置时连接 ChatGPT 账号，也可以在已装好的 Codex CLI 里运行 `codex login`。Codez 特别提到，他这套配置要用 Fast 速度档，需要已有的 CLI 登录状态。
- **Antigravity** 运行 Neon。在 Settings → Providers 启用它，安装运行时，再点 Sign in。原文也给出了 Gemini API 密钥登录这条路，能选到的模型取决于 Google 为账号开放的范围。

![运行工具与登录方式](imgs/img-004-HXv5KeIXIAAVor5.jpg)

先给一个模型开线程，发下面这条消息。它只需要回一行字。第一个跑通，再用相同方法检查另外三个，出错时能看出是哪一路登录出了问题。

```text
严格按以下格式回复，把占位符换成你自己的模型名：
ok from <你的模型名>
不要读取文件、执行命令或编辑任何内容。
```

侧栏应有四个线程，各自收到回复。模型名和推理档位以输入框的选择器为准。下图选中的是 Opus 5.5 Medium。

![输入框中的模型名称和推理档位](imgs/img-007-HXv6NYXX0AE7TRY.jpg)

### 这套分工怎么算钱

Codez 把实现分给 Opus，还有一个很实际的理由。按他 11 月 22 日截取的价格，每百万输入和输出 token，Fable 5.2 分别是 8、40 美元，Opus 5.5 是 4、20 美元。相同 token 数下，把能独立完成的任务交给 Opus，这部分 API 费用是 Fable 的一半。

![各角色的 API 价格与订阅月费](imgs/img-005-HXv5xfLWQAA_uwA.jpg)

图里 Gemini 4 Neon 的全球区域为 3、15 美元。Astra 的 8、40 美元取自作者引用的 11 月 17 日发布报道。Grok Bot 单列月费，Premium 30 美元、Super 100 美元、Ultra 200 美元。Astra 和 Grok Bot 两张价格卡都是 Codez 按当时的报道重绘的。用现有订阅登录时，还要看订阅本身的额度。

![输出价格和智能指数](imgs/img-006-HXv5tSXXUAAud2c.jpg)

这张图把输出价格和 Artificial Analysis 智能指数放在一起。Fable 在 max 档是 65 分，Opus 在 max 档是 59 分，Neon 在 xhigh 档是 61 分。Astra 只有价格，没有对应分数。选谁来测上传接口，可以拿同一份改动，看谁能报出可复现的限流、并发或权限问题。

## 02　两个人同时改代码，先分开工作目录

如果两个开发 Agent 同时在一个目录里写代码，打开 diff 时，连哪些改动该一起评审都难说清。Flavio Copes 在 T3 指南里给了一个好用的规矩：**主工作目录只留一个写入者，可以独立开发的任务各用一个 Git 工作树。**

![线程、分支和 Git 工作树](imgs/img-009-HXv6xoDXMAIXNez.jpg)

这张图里，API 改动在 `t3/feat-api`，界面改动在 `t3/feat-ui`，文档在 `t3/docs`。评审时可以逐支查看，再决定哪些合进 main。工作树能隔开文件，同时启动两份服务时，端口和数据库仍可能共用。

**新线程默认怎么开？** Harry Smaje 每天在一台 MacBook 上跑十几个线程。Codez 参考他的做法，在 Settings → Threads 里把新工作区设为 Worktree，默认用 Opus 5.5 High。额度耗尽时可转给 Codex 的 GPT-6.2 Astra，标题、分支名、提交说明和 PR 文案则交给 Neon。

![线程设置、默认模型与备用模型](imgs/img-008-HXv6h88XkAAI6Zq.jpg)

图中还启用了两个开关：额度恢复后继续运行，等待额度期间隐藏受限会话。新线程权限在这份配置里设成了 Supervised，具体项目可以覆盖它。

**谁可以动文件？** Tailkits 的指南曾记录，新线程一开始是 Full access。你可以先看自己线程上显示的权限，再照角色配置。Codez 给负责人和测试员选 Supervised，保留操作审批；给文案选 Auto-accept edits，允许编辑，执行命令仍要询问；独立工作树里的开发 Agent 用 Auto，由服务商审查操作。Full access 会跳过询问，作者只建议在沙箱里使用。

![各角色适用的权限模式](imgs/img-010-HXv7J9HWkAAQ8nQ.jpg)

权限也取决于运行工具。Antigravity 的登录方式要支持 Auto 才会显示这个选项，否则走 Supervised。Grok Build 没有 Auto-accept edits。还有个容易漏掉的区别：提示词写“只读”表达的是你交给测试员的职责，文件能不能写仍取决于实际权限。测试员发来写入请求时，人要能看见，也要能拒绝。

**多开一个线程，要多付多少内存？** Smaje 在 24 GB 内存的 M4 Pro 上跑 19 个 Claude 会话时，看到 371 个 MCP 进程，交换空间用到 11 GB。他那套配置里，各会话会各自加载同一批 MCP 服务。

![单个会话中各 MCP 服务的内存开销](imgs/img-011-HXv7eoKWQAAteWN.jpg)

光看一份会话，BigQuery 就占 345 MB，n8n、Kubernetes 和 Slack 分别是 216、171 和 161 MB。GitHub、Grafana 和 PlanetScale 的 Go 实现各占 11–14 MB，加起来这套服务约 930 MB。准备再开两个开发线程时，值得先看一眼：这次改上传接口，两边真的都要用 BigQuery 吗？

## 03　把交接写进文件，让下一个 Agent 能直接开工

假设负责人已经和你讨论了十分钟，把上传限额定在“每个 API 密钥每分钟 60 次”。分给 Opus 的时候只说一句“按刚才说的做”，它拿不到那十分钟的讨论。GILD 在 T3 Code 里运行研究 Agent 时就遇到过这个问题。子 Agent 拿到的是这次委派的提示词，父线程里的决定得有人交给它。

Codez 在仓库里放了两样东西。**团队章程记长期规则，每次任务的 BRIEF 记这一次的决定。** 一个告诉 Agent 哪些事需要问人，另一个告诉它今天改哪个接口、怎样算做完。

### 团队共用的 TEAM.md

把 `TEAM.md` 放在仓库根目录，再从各个工具自己的项目指令文件引用它。这样用 Claude Code、Codex、Antigravity 或 Grok Build 开线程，读到的分工相同。Grok Build 支持的项目指令文件包括 `AGENTS.md`。

```markdown
# TEAM.md · 开始任何任务前先读本文件

## 角色
- 技术负责人（Fable 5.2）：写 SPEC.md，拆任务，自己做最难的一块。
- 开发（Opus 5.5）：每人一块任务，各用一个工作树。
- 测试（GPT-6.2 Astra）：只读。报告缺陷，不动手修。
- 文案（Gemini 4 Neon）：只改 docs/、README.md、
  CHANGELOG.md 和 src/i18n/。
- 调度（Grok Bot）：登记任务。不得合并代码或部署。

## 规则
- 每次交接都用下面的 BRIEF 模板。
- 只有 DONE WHEN 里的验收检查通过，任务才算完成。
- 评审最多 3 轮。没有人介入时，Agent 之间最多交接 4 次。
- 修改 .env*、迁移文件或 CI 配置前，先问人。

## BRIEF 模板
BRIEF FOR / ROLE / GOAL / CONTEXT / DONE WHEN / DO NOT / RETURN
```

### 一份交接说明，七个字段

```text
BRIEF FOR: @<模型>
ROLE:      <负责人 | 开发 | 测试 | 文案>
GOAL:      <用一句话说明要交付什么>
CONTEXT:   <相关文件、已经定下的事、SPEC.md 链接>
DONE WHEN: <某项测试通过、某个命令返回 0，或清单条件全部满足>
DO NOT:    <别碰哪些文件、禁止运行哪些命令>
RETURN:    <回来时要报告的具体内容>
```

上传接口这个例子里，最容易写虚的是 `DONE WHEN`。“完成限流”很难验收；写出已有测试要通过、新测试要覆盖 HTTP 429，开发者和评审者就知道各自要交什么。以下是教程给四个角色的提示词。

**负责人 · Fable 5.2**

```text
你是技术负责人。先读 TEAM.md，暂时不要写功能代码。

任务：<功能>
验收测试：<我如何判断功能已实现>

1. 阅读代码库。写 SPEC.md，列明目标、涉及的文件、风险和测试计划。
2. 停下来，等我批准 SPEC.md。
3. 把工作拆开，让不同任务修改不同的文件。
4. 对每块任务使用 delegate_task，在独立工作树中启动一个
   @opus 开发 Agent，并给它一份完整的 BRIEF。
5. 最难的一块由你自己做。
6. 开发完成后，把 diff 交给 @astra 做只读评审。
7. 修复它发现的问题。最多评审 3 轮，然后停下来报告。
8. 最后再把 README、CHANGELOG 和界面文案交给 @neon。

报告各块任务、负责人、测试结果和尚存的风险。
```

Theo 给自己选了 High 推理档。在他的使用中，xhigh 更耗 token，max/extra 消耗更大，结果也未必更好。这里用 High，是沿用他的取舍。[Theo 的使用记录](https://x.com/theo/status/2072481845363822914)

**开发 · Opus 5.5**

```text
BRIEF FOR: @opus
ROLE:      开发
GOAL:      给 POST /api/upload 加限流：每个 API 密钥每分钟 60 次请求。
CONTEXT:   见 SPEC.md 第 2 节。使用 lib/redis.ts 里的 Redis 客户端。
DONE WHEN: npm test -- upload 通过，并新增一项覆盖 429 响应的测试。
DO NOT:    不要修改 /ui 或 package.json，不要执行迁移。
RETURN:    改动的文件、测试输出，以及你没把握的地方。
```

**测试 · GPT-6.2 Astra**

```text
BRIEF FOR: @astra
ROLE:      测试（只读）
GOAL:      想办法把这次改动用出问题，找出真实用户可能遇到的缺陷。
CONTEXT:   任务：<任务>。各开发 Agent 的改动汇总（diff），以及 SPEC.md。
DONE WHEN: 试过空输入、超大输入、同时打开两个标签页、慢速网络、
           Unicode（如“Piña”）、登录过期和权限不足。
DO NOT:    不要编辑或修复任何内容，只报告。
RETURN:    编号列出问题。每项写明复现步骤、预期结果、实际结果，
           并给出 1 至 3 级的严重程度。
```

**文案 · Gemini 4 Neon**

```text
BRIEF FOR: @neon
ROLE:      文案
GOAL:      为这个功能更新 README.md、CHANGELOG.md 和界面文字。
CONTEXT:   参考 SPEC.md 和最终 diff。用短句，不用行话，不夸大。
DONE WHEN: 每一处新增的用户界面文字都已写好。变更日志最多 3 行，
           说清改了什么、用户为什么需要关心。
DO NOT:    只可编辑 docs/、README.md、CHANGELOG.md、src/i18n/。
RETURN:    改过的文件和新增的变更日志条目。
```

这四份提示词可以跟着项目一起改。比如这次只改了接口、界面上没有新增文字，文案 Agent 可以只更新说明和变更日志。反过来，“谁能改 `package.json`”“数据库迁移先问谁”，最好在开发开始前就写清楚。

## 04　让负责人把一个真实功能分出去

按 Cmd/Ctrl+K 新建线程，选择 Claude → Fable 5.2，推理档位选 High，权限选 Supervised。贴入上一节的负责人提示词，把任务和验收条件换成你自己的。**第一次停下来，应该是 Fable 请你批准 `SPEC.md`。** 这时就能看出文件会不会撞车、测试能不能判断任务做完了。

Theo 演示新项目时也从这里起步。他创建 `personal-cli-proxy` 项目，选 Claude → Opus 5.5，贴上参考链接，让 Agent 照那个例子配置代理。模型可以换，给它的目标和参照要具体。[Theo 的操作示例](https://x.com/theo/status/2114500712168292431)

![T3 Code 的任务委派顺序](imgs/img-012-HXv9YbUWcAAxT9t.jpg)

方案获批后，Fable 通过 T3 Code 自带的 MCP 工具 `delegate_task` 点名 Opus，把 BRIEF 一并交过去。Opus 在自己的线程和工作树里实现，完成后返回 diff 和测试输出，T3 Code 再唤醒 Fable。你可以在同一个界面创建、搜索和中断线程，也能等候或读取子线程的回复。[Theo 的功能说明](https://x.com/theo/status/2106123856759120317)

有三个界面操作，用到时容易混。

- **指定接手的人。** 在消息中写 `@opus`、`@astra` 或 `@neon`，指的是委派时要用的模型。当前线程仍用原模型。需要点名服务商时，可以写 `@opus:opencode`。
- **指定何时收工。** 在 Claude、Codex，以及 2.2.5 或以上版本的 OpenCode 中，`/goal` 可以让线程跨轮次继续，直到 Agent 判断目标达成。线程里会显示进度。目标最好落在测试结果上，例如“覆盖 429 的测试通过”。
- **中途问一句。** `/btw` 或 `/side` 会用主线程已有的上下文开侧聊。你可以问它为什么这么拆，主线程继续做事。

```text
/btw 为什么把上传功能拆成两块，不能放在同一块里做吗？
/btw 到目前为止，哪个文件的改动风险最高？为什么？
```

![离线同步功能的并行开发示例](imgs/img-013-HXv-AiyXwAAyIXk.jpg)

这张离线同步的示例图值得看的是两条分支何时汇合。一个 Opus 写 IndexedDB 队列和重放逻辑，另一个写界面上的同步状态，Gemini 补文档。Fable 用 `t3_thread_wait` 等开发结果到齐，再把两份 diff 交给 Astra。点开 Agents 可以分别查看子线程；子线程的审批经由负责人交给你，停止负责人也会停止它的子线程。

## 05　把 diff 交给另一个模型，人来决定合不合

为什么让 Astra 接评审？看一个 GILD 的例子：Opus 提交 1,287 条新增记录，**GPT-6 Astra 驳回 417 条，接受 870 条**。反过来，Claude 也发现过 Astra 给出的日期有误。这说明两边能抓到对方漏过的东西。417 是这批记录中被驳回的数量，用它推算别的项目能少多少缺陷，依据还不够。

![GILD 的跨模型审查结果](imgs/img-014-HXv-gejWUAA6b7J.jpg)

留意模型名：案例里的评审者是 **GPT-6 Astra**，Codez 给新团队配的是 **GPT-6.2 Astra**。可以照用的是评审的分工方式。比如对上传接口，测试员应当交回“第几次请求、预期状态码、实际状态码”，开发者才能判断该修哪里。GILD 把评审上限定在三轮，三轮还谈不拢，就把分歧交给人。

T3 Code 右侧面板里能看当前分支相对 main 的 diff，也能提交、推送和发起拉取请求（PR）。原文给出的手机配对命令如下，在项目所在的电脑上执行，手机端装好 T3 Code 后再连接。

```bash
npx t3 connect
```

Theo 发布移动端时提到，iOS 和 Android 都能远程操作 Claude 和 Codex，项目开源，应用免费。他后来也说，到了 Fable 5.1 和 GPT-6 Astra 那一代，他已经愿意让对改动有把握的 Agent 自行合并。这是 Theo 给自己项目定的权限。按这篇教程里的章程，最后一次合并仍要等人批准。[移动端发布说明](https://x.com/theo/status/2082613200441524514) · [Theo 谈合并权限](https://x.com/theo/status/2095691652442837310)

## 06　你下线以后，Grok Bot 负责接单

前面五步已经能跑完一个功能。最后才用得到 Grok Bot：有人在 Slack 提了需求，而你没坐在电脑前，希望有人先把它整理成一条 T3 任务。

Grok Bot 运行在自己的云端电脑上，可以登录已有工具，持续接收消息，需要批准时再找人。xAI 在 8 月 11 日推出测试版，11 月 11 日发布 1.0，支持团队在 Slack 和 Teams 里共享 Bot，也能邀请它参加会议。[Grok Bot 发布说明](https://x.com/bot/status/2120582957782200586)

它通过 MCP 找到运行项目的那台电脑。按 Codez 的做法，连接分三步：

1. 在 T3 Code 打开 **Settings → Environments**，启用 T3 Connect，再到对应环境的菜单选择 **Copy MCP URL**。云端 Bot 要用这个可以从外部访问的地址。
2. 在 Grok Bot 添加远程 MCP 服务，填入地址，认证方式选 **OAuth**。
3. 在 T3 的登录页批准连接，权限选 **Supervised**。Bot 可以整理需求并建任务，章程把合并和部署留给人。

**第一次试这套配置，拿上传限流这样的小改动就够了。** 看 Opus 能不能照着 BRIEF 做出第 61 次请求的测试，再看 Astra 能不能凭规格把预期和实际说清楚。两边能在没有你转述的情况下完成这次交接，再把云端接单加进来。

*原文说明：Codez 的介绍帖提到 14 份提示词，正文集中给出四份角色提示词。关于定时任务和 Webhook，原文只写到 Grok Bot 的 MCP 授权。* [Codez 的专栏](https://substack.com/@0xmovez) · [作者原文](https://x.com/0xCodez/status/2124586834072330269)
