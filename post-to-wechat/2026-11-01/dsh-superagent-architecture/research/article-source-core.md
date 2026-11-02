# dsh-superagent 核心源码核对

仓库：deepseek-ai/dsh-superagent-prototype；快照：6337fc823ce20251c8de8085948165c81aaa701e。以下包含源码与测试阅读，并在隔离的 /tmp 克隆中实际运行了 5 个核心相关测试文件；没有运行 DSH 服务或实际模型任务。路径行号均相对仓库根目录。永久链接前缀：`https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/`。

## 适合文章的主判断

把群消息交给模型并不难；把它变成“有来源、有授权、有负责人、能继续跟进的工作”才是本仓库花力气的地方。核心是一个围绕工单的事件驱动控制系统：外部事件进入统一领域模型，确定性代码检查准入和状态，主 Session 做语义路由，执行器 Session 完成具体工作。切勿描述为“每条消息先主 Agent，再多个子 Agent 的流水线”：后续消息有独立直达路径。

## 1. 六个名词足够解释主线

| 概念 | 通俗解释 | 源码证据 |
|---|---|---|
| Trigger | 外部世界刚发生的一件事；包含来源、作者、线程、人类/机器标记、是否点名、正文。正文与 meta 标为不可信外部数据 | src/core/model.ts:22–39 |
| Thread | 一段持续对话；持有订阅者、待评估消息和当前 Eval，同一 Thread 同时只有一个 Eval | src/core/model.ts:135–181 |
| Eval / Decision | 评估一次消息批次，记录接单、忽略、停止或未完成判断；不等于模型训练评测 | src/core/model.ts:135–154、190–208 |
| Mandate | 接单时形成的工作授权记录：强度、策略版本、准入依据、请求者、scope；不会随着后续输入自动扩大 | src/core/model.ts:96–133；src/core/evals.ts:305–315 |
| Ticket | 一项持续存在的授权工作；可收到输入、跟踪 PR、有多次 Assignment | src/core/model.ts:276 起；src/core/tickets.ts:37–55 |
| Assignment | 工单交给执行器的一次派工，有 pending/running/ended；重试换派工，不重造工单 | src/core/model.ts:211–233；src/core/tickets.ts:168–179 |

Thread 和 Ticket 不是一对一。一个 Thread 可以承载几个工作；一个 Ticket 可以订阅多个 Thread。correlated 只记录多个线程共用事件的关联，不负责路由；路由由 subscriptions 完成。证据：src/core/intake.ts:31–53；docs/001-domain.md 的 Rejected concepts。图里可画 Source → Trigger → Thread，并将 Ticket 画作独立工作实体，而不是会话的同义词。

## 2. 新任务路径：先判断有无授权，再判断做什么

1. `Engine.receive()` 进入同步事务（src/core/engine.ts:40–48）。
2. Intake 依据 Trigger ID 去重，执行 Source scope 过滤，存事件与去向；scope 不允许的事件仍存记录和 filtered 原因，但不建正常后续流程（src/core/intake.ts:19–30）。
3. 先对已有订阅做 fan-out，只有没有 worker 拥有的人类消息才进入 Eval 队列；机器事件另走 Eval 检查（src/core/intake.ts:38–59）。
4. `evaluateDue()` 对 Thread 启动 Eval，每个 Thread 同时一个，期间新到事件留给下一批（src/core/engine.ts:75–84；src/core/evals.ts:70–118）。
5. Policy Gate 返回 inadmissible / explicit / inferred。Gate 是代码判断“消息从哪里来、作者是谁、是否点名、此处准入表怎样设置”，不负责理解“换个颜色”是否合理（src/policy.ts:191–212）。
6. 明确请求通过 `orchestrator_route` 接单/附加/停止/忽略；推断候选若要接单必须通过 `orchestrator_eval*` 完整研判。推断候选明显不碰任何规则时可从卡片直接忽略（src/app/tools/main.ts:88–128；src/app/assessment.ts:109–115；src/core/evals.ts:147–155、289–292）。
7. Accept 在同一事务中记录 Decision、生成 Mandate、建 Ticket、订阅相关 Thread、排队确认回复和派工（src/core/evals.ts:305–315；src/core/tickets.ts:37–55）。

默认策略只有 Copy fixes、Visual fixes 两类较窄规则，且默认 `observe`。不要把“主动性”写成默认自动修任意缺陷。src/policy.ts:62–65、83–85。

### 三档模式（只约束 inferred）

- off：推断候选不获准进入评估。
- observe（默认）：可以研判，正面判断仍落成 ignore + would_accept，不创建工单。
- auto：研判满足条件才创建工单。

Explicit 请求三档都可以处理。证据 src/policy.ts:40–60、191–212；tests/policy.spec.ts:287–301、315–323。

推断接单的具体条件：对每条 enabled rule 恰好判断一次，至少一个命中；实现意图明确、目标已指定或已有标准、无需未决设计选择；有 intent_evidence；模式为 auto。src/policy.ts:18–60。可通俗解释为：人说“这里不好看”不足以授权 Agent 自己决定重做版式；“把这个间距恢复到既有规范”才可能满足窄规则。此例为编辑构造，不要写成官方实测案例。

允许名单不是唯一 explicit 入口：准入表 `unlistedAddressed` 可设 explicit，意味着特定范围允许未在名单的人点名请求工作。机器账号即使在 bot list 中，也至多 inferred，不能发出有效停止指令。src/policy.ts:171–187、197–209；src/core/evals.ts:293–300。

## 3. 后续消息的关键设计：负责人继续负责，主 Session 不重复接单

在已有工单自己的 Thread 中，一条人的追问先直接给 worker。只要有工单 worker 拥有这条消息，它不进入 Eval，主 Session 不能又 accept、attach 或 ignore；主 Session 仅保留依显式请求停止的权限。worker 判断消息是否在原工单范围，超出范围则 `handback`。若多个工单都拥有它，需全部交回后才重新路由。证据：src/core/model.ts:68–87；src/core/evals.ts:147–148、176–187；tests/followups.spec.ts:14–32、47–88。

工程意义（编辑分析）：把工单的上下文连续性交给当前执行者，减少同一追问被主 Session 和 worker 同时接成两份工作。并不意味着消息不通知主 Session；会有 follow_up 通知，但没有新的 Eval/Decision。

要区分两种订阅：

- 自己的工作线程：人的消息归 worker 判断，可在条件允许时恢复已结束工单。
- worker 追踪的相关线程：仅 context，不给新授权、不形成 follow-up ownership、不会凭人的消息唤醒已结束工单。来源：src/core/model.ts:163–168；src/core/intake.ts:40–45。

“所有订阅消息都绕过授权”这种写法不准确。fan-out 绕过的是**新任务准入 Gate**，提供上下文；它不会更新 Mandate，也不承诺模型绝不受恶意正文影响。

## 4. 工单结束不等于执行回合结束

代码分别记录 Assignment 状态、Report 状态、Ticket outcome；面板 stage 是从这些结构化事实推导的视图。

- Assignment：pending / running / ended。
- Report：progress / waiting / ready / blocked / failed / dropped。
- Ticket outcome：completed / merged / closed / dropped / stopped。
- `ticketStage` 优先级：ended → 消息投递失败待人处理 → attention 待回答 → ready 待 review → blocked/failed 待人处理 → pending 排队 → waiting 或 assignment ended 时 idle → working。证据 src/core/stage.ts:4–25。

`ready` 不能一律画成“任务完成”：未绑定跟踪线程时 ready 可 completed；绑定了 PR 等 Thread 时，要等相应跟踪线程结束，才得出 merged/closed 等结局。若存在自己开的 PR，完成判断关注自己的 PR；没有自己开的 Thread 时才等全部 follows 关闭。src/core/assignments.ts:128–132；src/core/tickets.ts:91–100。

已结束但不是人手动停掉的工单，可被自己工作 Thread 中人的新消息恢复；恢复前重验旧 Mandate，建立新 Assignment。不会生成新授权或新 Decision。bot / CI 不唤醒已结束工单。人停止的工单永远不能靠后续消息自动复活。src/core/tickets.ts:247–269；src/core/intake.ts:40–44；tests/core-engine.spec.ts:296–346。

## 5. Engine 的事务边界比“大模型调度器”更值得看

Engine 是修改 Triggers/Threads/Decisions/Tickets/Assignments 的唯一事务入口。内部拆为 Intake、Evals、Tickets、Assignments、Replies；对外用按角色裁剪的 Pick 类型提供接口。Sources 只能 receive/bindThread/threadClosed，主 Session 路由与回复，Executor 报告与交回，人的面板可 stop/retry/re-evaluate。src/core/engine.ts:19–37、260–270。

核心依赖 ports，而非 GitHub/Feishu/DSH 实现：SourceScope、Policy、Assessor、Executor、Outbox、Repositories。Repositories 全同步，以便 atomic 包住整个状态变化；Executor 方法在事务中只排队，外部效果之后执行并回调。src/core/ports.ts:11–27、48–83、105–133。

准确措辞：这是“事务内记录状态与待办副作用，事务外执行”的分离，不是“数据库事务能把 GitHub 回复也一起回滚”。测试模拟 prepareTicket 抛错，验证 accept/工单/订阅/确认入队全部不留下半套（tests/core-engine.spec.ts:136–144）。

## 6. 失败恢复的细节可选写入文章

Eval 超时从候选实际到达主 Session 后开始；还没送达不超时。连续前两次过期重排，第三次 unavailable。pause 会把 deadline 顺延。src/core/evals.ts:30–68；tests/core-engine.spec.ts:161–183。

策略变更：当前 Evals 重排；受影响的 live Ticket 收到 policy-changed 输入，**不会立即自动取消正在工作的工单**。恢复已结束工单时才重验授权；已降级的权限、已关闭规则或不再 auto 的 inferred 工作可能无法恢复。src/core/engine.ts:251–256；src/core/evals.ts:217–220；src/core/tickets.ts:247–257；src/policy.ts:143–164、212–239。

策略版本只取 rules、mode、各 Source policy，改变模型、并发数、pause 不应使授权决策失效（src/policy.ts:111–118；tests/policy.spec.ts:224 起）。这体现了“工作授权”与“运行参数”的分离。

## 7. 能用的短代码（原样摘取，每段少于 12 行）

### 片段 A：接单生成授权，而非只丢一句 prompt

来源 src/core/evals.ts:308–315，8 行：

```ts
const basis = { ...evaluation.basis, ...(outcome.rules ? { rules: outcome.rules } : {}) }
const { strength, policyVersion, actor } = evaluation
const mandate: Mandate = { strength, policyVersion, basis, actor, scope: outcome.scope }
const ticketId = key('ticket', evaluation.id)
const audit = outcome.audit ? { audit: outcome.audit } : {}
const decision = this.finish(thread, evaluation, { kind: 'accept', reason: reasonOf(outcome.reason), ...audit, mandate, ticketId })
this.tickets.create(ticketId, decision.id, mandate, evaluation, outcome, at)
return decision
```

### 片段 B：observe 真的不接单

来源 src/policy.ts:55–58，4 行：

```ts
if (strength === 'inferred' && settings.eval.mode !== 'auto') {
  const proposal = { title, scope, worktree_name: name }
  return { kind: 'ignore', audit: { ...audit, would_accept: true, proposal }, reason: { code: 'observed', values: { text: assessment.reason } } }
}
```

### 片段 C：恢复前复验旧授权

来源 src/core/tickets.ts:252–259，8 行：

```ts
wake(ticketId: string): void {
  const ticket = this.repo.tickets.get(ticketId)
  if (!ticket || liveTicket(ticket) || ticket.ended?.by === 'human' || !ticket.undelivered.length) return
  const policy = this.policy()
  if (policy.paused) return
  if (!policy.revalidate(ticket.mandate)) { this.refuse(ticket); return }
  // Only a human's message resumes an ended ticket; bot/CI triggers wait alongside inputs from before the ticket ended.
  const first = ticket.undelivered.map(id => ticket.inputs.find(input => input.id === id)).find(input => input?.kind === 'trigger' && input.human)
```

此片段是方法开头节选，文章需标“节选，后续省略”，不要让读者以为可独立编译。若手机代码太宽，可改成作者自写伪代码并标明，不应偷偷改了原文还说原样。

## 不应越界的结论

- Mandate scope 是字符串记录，语义边界仍要靠模型/提示词遵循，不能将它写成操作系统级 capability sandbox。
- 主 Session 某些行为限制是 prompt 规则；Engine 的角色 Pick 主要是 TypeScript 接口约束，不是独立进程安全隔离。
- 不应称“完善的全自动软件公司/通用多仓库 agent 平台”；README 明确研究原型、一个 GitHub 仓库、部分设计未实现。
- 不应说默认自动接活；observe 是默认值。
- 不应说每条消息都过 Eval；follow-up 可直达 worker。
- 不应说 ready 等于 merged；PR 跟踪单独决定。
- 不应说收紧策略立即撤销在途工作；实现选择先通知，恢复时复验。
- 本轮只运行所选核心相关现有测试，不是完整 pnpm check，也不是实战端到端验证；可以准确写 5 个测试文件、495 项测试通过。


## 本轮实际测试验证

- 环境：Node v22.19.0（满足仓库 engines），通过 `npx --yes pnpm@11.7.0 install --frozen-lockfile --ignore-scripts` 使用仓库指定包管理器和锁文件安装。235 个依赖包，成功完成；没有修改 lockfile，Git 工作区仍干净。
- 命令：`./node_modules/.bin/vitest run tests/core-engine.spec.ts tests/policy.spec.ts tests/followups.spec.ts tests/stage.spec.ts tests/assessment.spec.ts`。
- 结果：Vitest v4.1.8，**Test Files 5 passed (5)，Tests 495 passed (495)**，退出码 0，输出报告耗时 1.76s。
- 日志：`/tmp/dsh-install-20261101.log`、`/tmp/dsh-core-tests-20261101.log`。
- 边界：现有测试使用内存仓库或模拟 DSH host/CLI；没有调用真实模型、没有启动部署、没有发 GitHub/飞书消息，没有跑全量类型检查或构建。日志有 Node SQLite experimental warning，不是测试失败。
- 可用于正文的准确表述：“本文固定在提交 6337fc8 阅读源码，并在本地通过了核心状态机、Policy、追问路由、状态展示和 Assessment 相关的 495 项现有测试；这不等于验证了真实团队环境下的交付质量。”
