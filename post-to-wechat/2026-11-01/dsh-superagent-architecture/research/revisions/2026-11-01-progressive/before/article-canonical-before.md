---
title: "让 Agent 接住团队任务：拆解 dsh-superagent 的运行架构"
source: "https://github.com/deepseek-ai/dsh-superagent-prototype"
source_author: "DeepSeek Harness Team"
author: "蒸馏小余"
written_style: "蒸馏小余 2.0"
created_at: "2026-11-01"
coverImage: "imgs/article-cover.png"
summary: "从一条 GitHub 请求出发，拆开 dsh-superagent 的消息接入、授权判断、任务派工、持续跟进与故障恢复，看清团队 Agent 怎样接住工作。"
tags:
  - type/article
  - topic/agent-runtime
  - topic/agent-design
  - topic/agent-safety
  - platform/wechat
moc:
  - "[[agent-runtime]]"
  - "[[agent-design]]"
  - "[[agent-safety]]"
related:
  - "[[dsh-superagent-source]]"
  - "[[post-to-wechat/2026-08-13/deepseek-harness/deepseek-harness]]"
---

# 让 Agent 接住团队任务：拆解 dsh-superagent 的运行架构

设想一个团队协作场景：同事在 GitHub 上让 Agent 修一个 Bug。Agent 提了 PR，另一位同事补充一个边界条件，CI 随后报错。服务又在半夜重启了一次。

接下来，谁来接住这些消息？补充说明算原任务，还是新需求？PR 已经打开，任务就算完成了吗？

**dsh-superagent 把这段团队协作过程做成了一套可保存、可跟进的任务系统。** 消息先找到负责的任务，新增工作经过授权判断，再交给独立执行会话。执行结果和需要人决定的问题，回到原来的讨论中。

读这份源码，值得带走的是一套处理任务归属、授权范围和执行状态的方法。已经做过单轮 Coding Agent，正在尝试让它长期参与团队工作的开发者，会更容易遇到这里讨论的问题。

## 先看整体：DSH 提供运行能力，Superagent 管理团队工作

这个仓库打包成 **DeepSeek Harness（DSH）的 bundle**，作用范围是一个 GitHub 仓库，飞书是可选入口。

可以把两者的分工理解成：DSH 提供 Agent 会话、工具、模型调用和 Web UI 等宿主能力；Superagent 在这些能力上，安排哪些请求可以接、由谁执行、后续讨论交给谁，以及什么情况下需要找人。

这一点直接体现在入口 `src/index.ts`：插件声明依赖 `agents`、`sessionController`、`tools`、`llm` 等宿主服务，然后创建 `Runtime`。模型执行循环并没有在这里另写一套。

读目录时，可以先抓住五个位置：

| 目录 | 它回答的问题 |
| --- | --- |
| `src/sources/` | GitHub、飞书的事件怎样进入系统，结果怎样发回去？ |
| `src/core/` | 什么是任务，谁能接单，任务何时结束或恢复？ |
| `src/app/` | 各组件怎样装配、存储、调度并暴露工具？ |
| `src/executor/` | 一个任务怎样交给 DSH 会话执行？ |
| `src/client/` | 人怎样看见阻塞、审核结果、修改规则？ |

其中，`Runtime` 是装配入口：拿状态目录锁，打开 SQLite，连接 Store、Engine、SourceRegistry、Executor、Sessions、Effects 等组件，再安排启动和关闭。业务规则集中在 `Engine` 及其内部部件中。

### 从 Runtime 的装配代码看总架构

`src/app/runtime.ts` 的构造函数把组件关系写得很直接：`new Engine(...)` 接收六类主要依赖。`repo: store` 对应持久化接口 `Repositories`；`scope: sources` 由 `SourceRegistry` 判断来源范围；`policy` 提供当前准入规则；`assessor`、`executor`、`outbox` 分别连接语义研判、任务执行和对外回传。

这个接口边界解释了代码怎样分层。`src/core/` 管任务状态和规则，不直接访问 GitHub、飞书或模型服务。具体平台行为留在适配器中，主会话和执行器则通过工具或回调把判断、启动结果、输入投递和报告交回 Engine。Engine 的五个内部部件管理 Intake、Evals、Tickets、Assignments、Replies，状态变化由同步事务包住。

**主 Session 和 Engine 也不是同一个组件。** 主 Session 是 DSH 中运行模型的会话，负责理解候选和路由；Engine 是普通 TypeScript 领域代码，负责检查并提交状态变化。`MasterAssessor` 向主会话提供候选及研判上下文，`DshExecutor` 管理 worker 派工与并发，`Sessions` 为两种角色装配工具、提示词和消息投递。

![dsh-superagent 整体源码架构：接入、领域核心、执行适配、持久化与宿主边界](imgs/system-architecture.png)

*图 1：依据提交 6337fc8 的实际组件与接口整理的总架构图。连线表示主要调用、状态访问和异步关系，不表示固定执行顺序。可点开放大查看。*

沿图再看两条容易被忽略的路径。管理面板通过 HTTP API 读取 views 组织的状态，视图从 Store 及相关组件取数；停止、重试等写操作调用 Engine，配置和提示词修改分别交给 Settings、Prompts。面板不会自己修改工单表，配置与 Prompt 的版本也各有负责的组件。

耗时动作走另一条路径：适配器在事务中登记 Effects，提交后由队列执行；Outbox 保存回传消息，再通过 SourceRegistry 找到对应 Channel。`Passes` 推进队列和到期评估，`Runtime` 管组装、启动、恢复与关闭。图中的 SQLite 保存这些业务记录，DSH 另提供会话持久化、模型、工具和子进程能力；二者不能混画成一块“Agent 长期记忆”。

这样阅读，总架构先回答“谁负责什么、依赖谁”，下面的请求流程再回答“一次工作怎样经过它们”。

## 一条消息进来，先分清“讨论”和“工作”

继续用开头那个修 Bug 的例子，沿着源码看请求往哪里走。

![dsh-superagent 请求流程：从消息接入到授权任务与结果回传](imgs/architecture.png)

*图 2：依据固定提交源码整理，展示初始请求的主路径。明确请求可直接路由，推断候选要接单则需完整 Assessment；后续消息还可直达原任务。*

有人在 Issue 中写：“请修复分页漏数据的问题，并补一个回归测试。”GitHub Source 把这条平台消息转换成一个 `Trigger`。

Trigger 保存消息本身及来源元数据，身份信息由 Source 提供。它是系统去重和审计的基本单位。`Intake` 先按 Trigger ID 查重，重复事件不会重新走接收流程。

消息所在的讨论叫 `Thread`。一个 Issue、PR 的相关讨论，由 Source 映射成系统能识别的 Thread。Thread 持有消息顺序、订阅关系，以及正在进行的评估。

这里有个容易忽略的建模选择：**Thread 和 Ticket 不是一对一。** 一段讨论可能提出几件独立工作，一个任务也可能同时跟进原 Issue 和新开的 PR。

`Ticket` 才是“一件已经获得授权的工作”。比如“修复分页并补测试”。它持有输入、回传渠道和派工记录，并引用授权依据。

而 `Assignment` 是“这个任务的一次派工”。执行中断后可以重新派工，因此一个 Ticket 在时间上可以有多个 Assignment；任务身份和执行尝试的身份分开保存。

这几个对象分开之后，协作过程才有地方落脚：讨论继续增加，不必重建任务；执行会话结束，不必把业务任务也判为完成；重试时保留任务身份，同时记录新一轮执行。

源码在 `src/core/engine.ts` 中为状态变更保留统一入口。例如，接收消息的实现很短：

```ts
receive(trigger: Trigger): ReceiveResult {
  return this.repo.atomic(() => this.intake.receive(trigger))
}
```

这段来自源码，换行做了排版处理。`atomic` 的意义是：一次接收涉及的状态修改放进同一个事务。至于调用外部服务、启动 Agent 等耗时工作，另有提交之后执行的队列。

Engine 内部再分为 Intake、Evals、Tickets、Assignments、Replies。它们分别管理接入、评估、任务生命周期、执行汇报和回传。主会话、执行器、Source 等调用方拿到各自角色允许使用的接口。

## 能不能接单，先过准入规则，再理解请求

新工作进入 `Eval`。这里的 Eval 指一次接单评估，不是模型训练里的评测。读这部分，先分清 **Gate 的准入判断**与**主 Session 对内容的理解**。

Gate 是确定性代码。它看 Source、发送者身份、是否点名 Agent，以及这个接入范围的规则表，给候选赋予 `explicit` 或 `inferred` 强度，也可能直接拒绝。

比如，允许名单中的人直接点名 Agent，可以获得 `explicit` 强度；配置也可以允许特定范围中不在名单的人点名请求。这里的 explicit 是准入结果，不代表代码已经读懂正文、确认它一定要求改代码。

正文意思仍由主 Session 判断。对明确请求，它可以用 `orchestrator_route` 接单、附加到已有任务、停止或忽略。对 `inferred` 候选，如果想接单，则必须经过完整的 Assessment：逐条判断启用的规则，提供实现意图的证据，确认目标已指定或存在可恢复的标准，而且没有悬而未决的设计选择。

源码把这些条件落在 `src/policy.ts`，没有仅写一句“你要谨慎”。假设有人说“这个页面不好看”，模型不能自行选一种新风格开始重做；“把这个间距恢复到既有规范”才可能符合局部视觉修复规则。这仍是用于说明条件的例子，是否接单取决于实际上下文和配置。

仓库内置的主动工作规则也很窄：文案修正，以及目标明确的局部视觉修复。它没有默认授权 Agent 自动修所有 CI 故障或重构项目。

**默认 `observe` 模式只记录推断任务的“本来会接单”，不会创建 Ticket。** `off` 关闭推断候选的准入；`auto` 允许满足条件的推断任务被接受。符合条件的明确请求在这三种模式中都能处理，所以 observe 不是整个 Agent 的“只读模式”。

一旦 accept，系统保存 Decision，生成 `Mandate`，再创建 Ticket、订阅相关讨论并排队派工。Mandate 是工作授权记录，包含范围、强度、策略版本和准入依据。

原任务是修分页，后来有人说“再把支付服务重构一下”，这句话即便出现在同一个聊天里，也不能自动扩大原任务范围。需要执行器识别范围变化，再走新的路由与授权。

策略版本还参与一致性检查：评估中途规则变了，旧判断不能直接落地。已经运行的任务会收到策略变化通知，不会一律被强行中断；已结束任务要恢复时，代码会重新验证原 Mandate。

我会优先复用这里“准入、语义判断、授权记录”的分工。允许名单和模式交给代码检查，模型负责理解讨论，出了误接单再追具体 Decision。但 Mandate 里的 scope 仍是文本，语义范围要靠执行器遵守，不能把它当成操作系统级权限隔离。

## 后续讨论直接找到执行器，主会话不用重复接单

Agent 已经开始修分页。有人在原 Issue 下补充：“空结果集也有同样的问题。”这条消息该怎么走？

原任务订阅了这个 Thread。新的消息会通过 `Subscription` 分发给相关 Ticket，作为输入交给执行器。**人类后续消息已经交给任务负责时，就不再走一遍新任务评估。**

![初始请求与后续讨论：任务归属和授权范围分开处理](imgs/followup.png)

*图 3：后续消息成为任务上下文，并不自动扩大 Mandate；超范围需求需要交回重新处理。*

执行器最了解修复进行到哪一步，也更容易判断“空结果集”是否属于原来的缺陷。让它处理后续讨论，可以保留这段工作上下文。

主 Session 仍然会收到后续消息的通知，但当执行器还负责处理这条消息时，主 Session 不能拿它再创建一份任务；停止工作是特殊允许的动作。

如果执行器发现要求超出了任务范围，它可以调用 `orchestrator_trigger_handback`，附上原因交回。只有所有负责的任务都交回，或不再继续负责，消息才有机会重新进入评估。

这里的“订阅”还有一层区别。执行器可以跟踪相关讨论，仅把它作为上下文；这种 context-only 订阅不给它新的授权，也不会据此唤醒已结束的任务。

普通任务结束后则可以保留订阅：后来的人类消息可能在原 Mandate 下恢复任务。机器人或 CI 消息不会这样恢复已结束任务；人明确停止过的任务也不会被这条路径重新唤醒。

一条消息可以值得阅读，却不足以让 Agent 开始新工作。做客服工单、代码审查或运维协作时，也可以把“需要提供上下文”和“允许创建工作”拆开处理。

## 执行器怎样工作，任务又在什么时候结束

`DshExecutor` 把 Ticket 接到 DSH 上。每个 Ticket 对应自己的执行 Session 和工作目录，具体执行尝试由 Assignment 记录。

主 Session 负责路由和协调，Executor 读取原始材料、修改代码、验证并汇报。主 Session 的“不做技术决策”主要写在提示词里；它仍有部分文件和 shell 工具。因此，角色分工既有工具检查，也有模型需要遵守的行为规则。

执行目录怎么准备，由配置中的 `prepare` 命令决定。部署文档给出了使用 Git worktree 的做法；核心执行器没有把 worktree 或 clone 固定成唯一实现。没有准备命令时，worker 从空目录开始，仓库代码不会凭空出现。

这会影响你怎样看待“隔离”。独立目录能帮助分开任务文件和会话上下文，但**当前执行会话设置使用 `danger-full-access`，独立目录不构成硬沙箱。** 如果团队需要更强的文件、网络或凭据隔离，需要在部署层补足，不能从目录结构推导出来。

执行器通过结构化 Report 汇报：progress、waiting、ready、blocked、failed、dropped。报告和任务结局分别记录，面板再根据这些事实算出当前阶段。

这样，面板可以依据字段判断“等回答”“待审核”“输入投递失败”，不必在一大段自然语言里猜 Agent 是否卡住。

`ready` 也不总等于 Ticket 已结束。对于跟进 PR 的任务，还要结合其绑定的讨论是否关闭、PR 是否合并，以及是否仍有待处理的后续工作。Agent 自己说“代码写好了”，和团队确认交付完成，是不同的状态。

并发控制里还有个很具体的取舍。普通工作受 `maxWorkers` 限制，但人回来补充消息、继续已有任务时，可以使用一个额外槽位。`WorkerSlots.reserve` 中的检查如下，摘自源码，仅调整换行：

```ts
if (
  this.used() >=
  this.max() + (by === 'person' ? 1 : 0)
) throw new Later('No worker slot is free')
```

假设普通上限是 2，两个任务都在忙，另一个等待回答的任务收到人的回复，仍有机会被唤醒。这个额外容量只有 1 个，机器人和 CI 输入也不能借用它。代码在异步启动前先预约槽位，防止两个启动同时抢走最后一个名额。

它还会把 worker 留下的后台任务和子代理计入工作状态。模型刚结束一轮输出，并不代表任务已空闲。这些细节共同决定了系统该继续执行、排队，还是把下一步交给人。

## 服务重启后，从已保存的任务事实接着做

回到半夜重启的场景：数据库里已经记下“接单”，worker 却还没来得及启动，怎么办？或者评论已经发出，进程来不及保存发送结果就退出了，重试会不会重复刷屏？

**Store 保存业务事实。** SQLite 中保存 Trigger、Thread、Ticket、Decision，以及派工、配置版本等记录。状态目录有进程锁，避免两个实例同时操作同一份状态。

**Effects 保存待执行的外部动作。** Engine 在事务中改变状态，同时入队需要执行的动作。事务提交后，适配器再做实际工作。这样不必让数据库事务一直等外部网络返回，也能在重启后找到未完成动作。

**Outbox 保存待回传的消息。** 准备发给 GitHub 或飞书的内容，先保存发送记录并入队，再由 Source 对应的 Channel 发送。Source 关闭时，消息可以等待；目标会话消失或不再允许接收时，会记录丢弃原因。

Source 还补了一层幂等处理：GitHub 回复使用稳定标记检查已存在的评论；飞书发送携带幂等键。把“准备发送”“实际发送”“记录发送结果”分开处理，才有条件讨论重试时怎样避免重复通知。

不过，这些机制不能推出任意外部动作都“恰好执行一次”。Git push、自定义准备命令以及工具调用，各有自己的失败窗口和副作用。阅读 durable queue 时，要继续追到具体适配器，才能知道幂等覆盖到哪里。

调度本身由 `Passes` 驱动，每两秒触发，也会在新消息到达时请求运行。每轮只唤起到期 Effects，再调用 `Engine.evaluateDue`，不会在这里等一个修复任务从头跑到尾。并发的 pass 请求合并为一轮后续执行；同一 Thread 的 Eval 串行，评估期间到来的消息留给下一批。

Effects 失败后会退避重试。若只是没有空闲 worker 槽位，抛出的 `Later` 表示“稍后再试”，不计为执行失败。同类、同 key 的动作会合并；运行中又收到新版 payload，旧执行结束时也不会误删新版。队列记录的不只是一个待办名字，还包括重试时间、次数和代次。

重启时，系统检查中断的 Assignment。还在忙的执行会带恢复说明重新派工；已报告 waiting、ready、blocked 或 failed，且之后没有新输入交付的执行，可以保留原会话状态。

消息也区分“交到 inbox”和“进入 Session 历史”。`AgentDelivery` 检查持久历史与待处理 inbox 中的稳定消息 ID，投递后再刷新持久化记录。恢复时就能识别哪些消息已接收，减少把同一条补充说明重复塞进上下文的情况。

这些机制支持根据保存的事实恢复工作，不能承诺从任意工具调用的中间指令无缝续跑。

如果自己的 Agent 也要长期运行，可以沿这条边界排查故障：任务状态是否提交了，副作用是否入队了，目标系统有没有可用的幂等标识。漏做、重做和重复发消息，经常需要分别检查这三个位置。

## 提示词和面板，也围绕“什么时候需要人”设计

提示词并非一份不可维护的大文件。`src/app/prompts.ts` 按角色、团队约定、订阅与回复规则、工作指令、环境和策略等部分组装文本。

团队可以修改沟通方式、任务范围和交付要求，还能加入按需加载的 Skills。Executor 会读取 DSH 的编码提示词和目标仓库的 `AGENTS.md`；主 Session 的职责和输入有所不同。

Prompt 保存有版本记录，团队覆盖的内置内容也保留基准。上游默认指令变了，面板会提示差异，让人决定保留自己的版本还是采用新默认。每次模型请求装配当前提示词时，还会记录该 Session 使用过的版本。

主 Session 的 Policy 段根据当前配置生成，放在提示词末尾；策略变化时，前面的文本可以保持不变。这是源码中的编排选择，本文没有测量它带来的缓存命中率或成本变化。

修改提示词并不会绕过代码里的准入检查、授权记录校验和工具参数校验。但“主会话不深入读代码”这样的约定，主要靠模型遵循提示词。

自动合并也要这样辨别。默认交付提示词规定何时可以启用 auto-merge，宿主没有专门的合并决策逻辑。需要强制审批时，仍应在 GitHub 分支保护里设置；把要求写进 prompt，不等于平台已经替你拦住不合规的合并。

面板首页优先列需要回答、审核或排障的任务，其后才是系统健康和历史流量。正常进度主要留在 Ticket 中，不必每一步都在群里通知。实际能节省多少注意力，还要在团队任务中观察。

需要提问时，Executor 在 `orchestrator_report` 中填 `human_action`，系统将问题记为 Ticket 的 attention 并通知主 Session。主 Session 再用 `orchestrator_reply` 发出问题，代码核对它对应当前仍待回答的问题。

如果问题由某条人的消息引起，回复回到那条消息的渠道；否则回到任务原来的讨论。报告可以保持 progress，让无歧义、已获授权的部分继续做。这样既不必停下所有工作，也不会仅把一句问题埋在执行日志里等人发现。


## 带着这六个问题读，你会更快抓住架构

如果准备把类似设计放进自己的 Agent，建议按下面的顺序核对。它也是一条可以直接照着走的源码阅读路线。

1. **事件重复到达，会不会重复接单？** 从 `sources/` 追到 `core/intake.ts`，看 Trigger ID、保存和去向记录。
2. **谁允许它做这件事？** 读 `admission.ts`、`policy.ts`、`core/evals.ts`，分别找 Gate、语义判断、observe/auto 和 Mandate。
3. **后续消息交给谁？** 读 `core/tickets.ts`，核对订阅、context-only、handback，以及已结束任务的恢复条件。
4. **执行会话挂了，任务还在不在？** 读 `executor/dsh.ts` 和 `core/assignments.ts`，区分 Ticket 与 Assignment 的状态。
5. **消息发送失败，怎样补发且少打扰人？** 读 `app/effects.ts`、`app/outbox.ts`，继续追到 GitHub、飞书 Channel 的实现。
6. **哪个状态需要人采取什么动作？** 读 `core/stage.ts` 和 `client/`，确认任务报告能映射到明确操作。

这次除了读源码，还在临时克隆中运行了 5 个现有测试文件：`core-engine`、`policy`、`followups`、`stage` 和 `assessment`，**495 项测试全部通过**。它们覆盖核心状态机、策略判断、追问路由、阶段计算和接单评估等规则。

这不是完整的 `pnpm check`，没有完成全量类型检查、测试与构建，也没有启动真实 DSH 服务或连接 GitHub／飞书执行任务。测试使用内存仓储或模拟宿主，不能据此推断模型判断质量和长期交付效果。

另外，架构文档明确指出历史记录目前没有清理机制。长期运行时，消息、决策、已结束任务、发送记录和配置版本会持续累积。单仓库范围、部署权限和记录增长，都是评估这个原型时应该保留的条件。

回到开头的修 Bug 场景：一条补充消息、一次 CI 失败、一次重启，分别落在上下文路由、规则评估和执行恢复上。dsh-superagent 把这些事情拆成了有身份、有归属、有状态的对象。

要让 Agent 持续参与团队工作，可以先把这几个问题写清楚：谁授权，谁负责，什么时候结束，失败后从哪里接着做。再决定需要多少个 Agent、配什么模型。

---

**源码与参考**

- [项目 README 与研究原型边界](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/README.md)
- [领域模型与任务关系](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/docs/001-domain.md)
- [授权机制](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/docs/002-authorization.md)
- [实现架构与模块索引](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/docs/007-architecture.md)
- [Engine 源码](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/core/engine.ts)
- [DSH 会话与权限设置](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/app/sessions.ts)
- [Policy 的准入与 Assessment 校验](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/policy.ts)
- [WorkerSlots 并发槽位](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/executor/dsh.ts#L165-L198)
- [执行恢复](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/executor/dsh.ts#L519-L535)
- [Outbox 的发送记录与重试](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/app/outbox.ts#L22-L50)
- [GitHub Channel 的评论去重](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/sources/github-channel.ts#L17-L43)
- [飞书 Channel 的幂等键](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/sources/feishu-channel.ts#L18-L29)
- [Effects 的持久化与重试](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/app/effects.ts)
- [执行边界与自动合并说明](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/docs/003-execution.md)
- [Runtime 的组件装配](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/app/runtime.ts#L87)
- [领域核心的依赖接口](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/core/ports.ts#L1)
- [管理 API 与视图适配](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/app/http.ts#L30)
- [DeepSeek Harness 官方介绍](https://www.deepseek.com/en/harness/)
