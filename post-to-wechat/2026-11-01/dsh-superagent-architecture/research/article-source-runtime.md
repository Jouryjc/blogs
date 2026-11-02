# dsh-superagent Runtime / Executor 源码核验

分析版本：`6337fc823ce20251c8de8085948165c81aaa701e`。本报告来自实际 TypeScript、测试代码与官方 docs 的交叉阅读；未部署、未连接 GitHub/飞书账号、未跑真实任务，未执行测试。以下路径均相对目标仓库，引用链接可使用 `https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/<path>#L<line>`。

## 适合文章的主线

“一个长驻的调度会话负责接单与交接，每个被接受的 Ticket 有自己的工作会话和目录；SQLite 记录任务事实与待办副作用，外部动作经重试和去重执行。人从同一任务线索继续补充需求，面板优先暴露需要人回答、审阅或处理的事。”

这比“多个大模型协作写代码”更贴近代码。此仓库是 DSH bundle；DSH 提供 Agent、Session、工具、子进程和持久化接口，superagent 在其上实现事件接入、授权、任务生命周期、工作调度与管理面板。

## 1. Runtime 是组装根，Passes 是短调度回合

- `src/app/runtime.ts:87-166` 构造 `Store → Setup/Prompts/Commands/Effects/SourceRegistry/Sessions/Settings → DshExecutor/MasterAssessor/Outbox → Engine → Passes`；组件之间依赖通过端口或 host 对象连接。
- `src/app/runtime.ts:90-98` 先对 stateDir 加 `proper-lockfile` 锁，再打开 `orchestrator.sqlite`，锁丢失则 abort lifetime。它防止两个宿主进程同时写同一目录，**不是分布式多活调度**。
- `src/app/runtime.ts:201-217` 设置完成后安装 Session 与 worker 事件监听、保证主 Session 存在、同步来源成员表、恢复执行、启动 Passes 和 Effects。管理 HTTP 在 setup 完成前就注册，便于面板修配置。
- `src/app/passes.ts:28` 每两秒请求一次 pass；`34-38` 新 Trigger 存储后立即 request；`56-61` 并发请求合并为一次后续 pass，避免调度重入。
- `src/app/passes.ts:63-68` 一次 pass 只 kick effects 并运行 `engine.evaluateDue()`，不是在大循环内等待一个代码任务跑完。
- `tests/runtime-concurrency.spec.ts:84-105` 模拟两个慢 prepare，同时验证第三条消息仍可入库并成为 candidate。注意这是测试覆盖的场景，不能说本次实测了生产吞吐。

可用通俗说法：调度员登记“下一步该做什么”后即可处理下一条消息，耗时动作交给独立队列启动。

## 2. Effects：任务状态与“待执行动作”一起落盘

- `src/app/store.ts:64` SQLite 使用 WAL 与 `synchronous=FULL`；`72-82` 存储 trigger、disposition、thread、ticket、decision、outbox、effect 等，effect 主键为 `(kind,key)`。
- `src/app/store.ts:140-152` `atomic()` 采用 savepoint，支持嵌套回滚，最外层提交后才执行 afterCommit 回调。
- `src/app/effects.ts:11-23` 副作用种类为 `assessment / launch / delivery / relay / notice / reply`。它们对应候选评估卡、启动 worker、投递输入、唤醒主会话、静默通知和对外回复。
- `src/app/effects.ts:60-65` enqueue 在调用方事务中写 SQLite；同 kind/key 合并成最新 payload，递增 generation，保持原队列位置。
- `src/app/effects.ts:103-127` dispatch 按种类限流，正在运行的 key 不重入；`130-144` 成功删除，失败指数退避，`Later` 只是暂时不能运行，不计为失败。删除时同时匹配 seq/generation，防止旧执行吞掉新版本。
- `src/app/effects.ts:70` 默认重试从 2 秒增加到 60 秒；`151-159` 连续失败达到 3 次才把该类 health 标为 error。
- `src/app/effects.ts:98-101,136-139` 停机不再拉新动作，留下等待/被中断动作供下次恢复。
- `tests/effects.spec.ts:29-36` 覆盖提交后执行、回滚后不执行；`39-48` 覆盖运行中更新 payload；`105-120` 覆盖停机恢复。

可用 7 行原码片段（`src/app/outbox.ts:26-32`，也体现事务外盒模式）：

```ts
send(message: OutboundMessage): void {
  if (message.kind === 'reply' && message.channel.source === 'feishu') checkedImText(message.text)
  const { store, effects } = this.host
  store.atomic(() => { if (store.receipts.add(message)) effects.enqueue('reply', message.id, {}) })
}
```

文章无需解释所有 SQL；用“接下任务和登记派工意图一起提交，避免数据库说接了、内存里的派工却丢了”即可。

## 3. Executor：每 Ticket 长驻 Session，每 Assignment 一次执行尝试

- `src/executor/dsh.ts:237-268` 为 Ticket 生成 execution 元数据，再排入 launch effect；后续输入排入 delivery effect。
- `src/executor/dsh.ts:424-469` launch 每次关键 await 后重新检查 Ticket 是否仍存活、Assignment 是否仍是最新、是否暂停；防止人已经停止任务，异步返回却继续启动。
- `src/executor/dsh.ts:440-468` worker Session ID 由 Ticket ID 导出；首次传 assignment 与源 Trigger，后续 Assignment 可沿用 Session 已持有的任务上下文，仅传新增信息或重试说明。
- `src/app/sessions.ts:138-154` `ensure()` 通过 DSH SessionController resolve/create、选择 worker/router preset、初始化角色模型、装饰工具/提示词、重命名。此处不是自己实现一次 LLM 请求循环。
- `src/executor/dsh.ts:329-342` 后续 Input 通过 `steer` 送进同一个 worker；发送前重新确认任务权限和最新 Assignment。
- `src/executor/dsh.ts:493-502` 区分“交到 inbox”和“进入 Session history”：消息被读入历史之后才记 `inputsRead`，避免取消的 step 被当作已经读过。

目录边界必须写准：

- `src/executor/dsh.ts:247-261` 只执行配置中的 `executor.prepare` shell 命令；`434-438` 仅目录不存在时准备。
- `docs/003-execution.md:51-53` 未配 prepare 时是空目录，典型例子用 Git worktree。
- `docs/006-deployment.md:149-154` 提供先 fetch、再 `git worktree add` 的示例。
- 因此不能写“每个任务自动 clone 一个仓库”，也不能写“底层强制采用 Git worktree”。可以写“每任务独立工作目录，通常通过 prepare 配成 Git worktree”。

## 4. 并发不是简单的 Promise.all：人类补充消息有一个额外槽位

- `src/executor/dsh.ts:166-198` `WorkerSlots` 同时统计运行中的 Ticket 和启动预约。先同步 reserve，后 await，避免两个启动抢最后一个槽位。
- `192-195` `person` wake 允许 `maxWorkers + 1`，普通 launch/wake 无此额外槽。它是一个额外槽，不能描述为人类消息无限超额执行。
- `src/executor/dsh.ts:303-309` 空闲 worker 被唤醒时，检查待投递输入中是否有人类消息，选择 person/wake。
- `src/executor/dsh.ts:231-235` launch 的并发容量从 slots 取；delivery handler 的 4 路并发仍须遵循每个被唤醒 Ticket 的 worker slot 检查。
- `tests/runtime-concurrency.spec.ts:146-155` maxWorkers=1 时，一个任务运行，人的补充仍唤醒另一个空闲 worker；`158-176` bot 输入没有该待遇。
- `docs/003-execution.md:33-43` worker 的 shell job/子代理仍在跑时继续占槽；向人交接则释放槽。后台 job 和子代理还有不同生命周期处理，因此不能将“模型 turn idle”直接等同“任务完成”。

可用 5 行原码（`src/executor/dsh.ts:192-196`）：

```ts
reserve(ticketId: string, by: 'launch' | 'wake' | 'person'): void {
  if (this.starting.has(ticketId)) return
  if (this.used() >= this.max() + (by === 'person' ? 1 : 0)) throw new Later('No worker slot is free')
  this.starting.set(ticketId, by)
}
```

建议讲它背后的产品取舍：新任务排队不能把已经来回答问题的人晾着。

## 5. 重启恢复依赖已保存的事实，不是从头让模型猜

- `src/app/runtime.ts:214` 启动时 `executor.resume()`。
- `src/executor/dsh.ts:524-535` 遍历 open Tickets，按接受时间恢复；运行中的 Assignment 标 interrupted，停止仍遗留的 Session/background work；pending Assignment 重新入队，failed/blocked 等人状态不自动重跑。
- `src/app/runtime.ts:230-250` shutdown 先标 closing、停止 passes、abort、取消会话并保留 inbox、排空 effects/会话、停止 worker jobs/subagents、flush Session persistence、关闭 DB、释放锁。
- `src/executor/dsh.ts:446-448` 清掉持久 inbox 里会被重新投递的输入副本，避免恢复后双份进入同一 step。
- `src/app/delivery.ts:40-64` `AgentDelivery` 读取持久化会话历史，并查 nextTurn/nextStep inbox，识别稳定 request ID。
- `src/app/delivery.ts:65-84` 发到 queue/steer/inject 后 flush 持久化再确认；`tests/delivery.spec.ts:89-96` 覆盖持久化 barrier 失败重试时不重复交付。

准确表述：“用 Ticket/Assignment 事实和持久化消息恢复工作，并对会话消息去重”。不要承诺断电后任意 shell 命令都只运行一次。

## 6. Outbox 是可靠回复链路，但不能扩大成端到端 exactly-once

- `src/app/outbox.ts:24-31` reply effect 并发为 1，退避 5 秒至 5 分钟；receipt 与 effect 原子登记，同 message ID 忽略。
- `src/app/outbox.ts:42-50` 发送前检查 receipt pending、Source 是否可用、会话是否仍允许；同 Ticket/会话后续消息等前一条，前一条多次失败时避免永远堵住；目标消失时标 dropped。
- **GitHub 去重不止本地 receipt：** `src/sources/github-channel.ts:34-39` 将 message ID 放进 HTML marker，重试先读评论查找已有 marker，找到则视为已发送。
- **飞书：** `src/sources/feishu-channel.ts:23` 把 message ID 作为 `--idempotency-key`。
- **Session 内部：** 上述 AgentDelivery 使用稳定消息 ID、持久历史和 inbox 去重。
- 有这些机制，不能武断说“send 后崩溃就必然重复发评论”；同时 marker 检查、第三方服务语义、git push 和任意 shell 操作，并不组成代码已证明的全链路 exactly-once。用“持久化重试 + 分层幂等”最准确。

## 7. 提示词可版本化；core/memory.ts 不是 Agent 长期记忆模块

- `src/app/prompts.ts:35-40` PromptConfig 的团队三块是 communication、scope、delivery，加 skills 与 overrides；版本记录含 revision、previousRevision、savedAt、source。
- `src/app/prompts.ts:102-115` 组合顺序：共享/角色 → 团队段 → 订阅/回复/dispatch 或 work → admission（仅主会话）→ handoff → 环境 → Policy（仅主会话）。
- `src/app/prompts.ts:92-96` Policy 从当前 settings 生成；末尾追加 Policy 使它变化不扰动前缀。可说明有利于保持稳定前缀，但没有本次缓存命中率或成本实测，不给节省数字。
- `src/app/sessions.ts:244-249` 每个模型请求装配当前 prompt revision；`329-337` 保存 Session 使用过的 revision。不是只在启动时写死 prompt。
- `docs/004-prompts.md:61` worker 还会读取 DSH coding prompt 和仓库 AGENTS.md，主会话不读仓库 AGENTS.md。
- `src/core/memory.ts:1-10` 明确是 `MemoryRepositories` 测试/临时实例的内存仓储适配器，不是向量库、情景记忆或自动学习系统。
- 本仓库确有 SQLite 业务状态、DSH Session 历史、分页面资源读、版本化 prompt；应称“可恢复的任务状态和上下文管理”，不要自行拔高成“实现了长期记忆系统”。
- `docs/007-architecture.md:482-484` 缓存重启失效，历史记录尚无自动清理，Trigger/Decision/结束 Ticket/outbox receipt/配置版本等会持续增长；运行维护需留意留存策略。不能把“全量保存”当作已经实现高质量记忆筛选。

## 8. Panel 的第一屏是人的待办，视图由领域事实计算

- `src/app/views/overview.ts:38-78` overview 汇总 setup/source/runtime/发送错误，`person` 直接筛选 `ticketStage(ticket).stage === 'person'`，显示 worker load 和最近 24 小时流量。
- `docs/005-panel.md:17-24` 六个页签：Overview、Source、Trigger、Eval、Execution、Settings。链条能追溯 Trigger → Decision/Eval → Ticket → Assignment。
- `docs/005-panel.md:30-32` 一个跟进若由 worker 持有，标“已投递 Ticket”且无需 Eval，避免用户误把“没重新评估”看成丢消息；Retry、问题与授权范围直接在 Ticket 页面。
- `docs/005-panel.md:39-42` Prompt 支持版本历史和升级时 Default updated 差异；部署限额可以热更新。
- 适合文章的判断：面板不是把所有日志铺成聊天记录，而是把“该谁做下一步”放到最前。这个判断有 overview 源码对应，不是功能宣传。

## 9. 必须保留的安全/产品边界

1. **不是 OS 安全沙箱。** `src/app/sessions.ts:152` 设置 `danger-full-access`；`docs/003-execution.md:27,80` 明确使用操作者 OS 用户、无需命令审批，目录和 CLI 包装不是安全边界，绝对路径仍能调用程序。
2. **确有防误用措施。** `src/infra/environment.ts:79-115` 生成代理账号 CLI shim、blocked command wrapper、专用 gitconfig；`149-156` 检查本地/worktree gitconfig 不得私带 credential 或 extraheader。不能把这些说成毫无约束，但也不能称强隔离。
3. **merge 条件在 prompt。** `docs/003-execution.md:84-90` 自动合并由 Delivery requirements 提示词管理，host 没 merge-specific 决策代码；审批强制应落 GitHub branch protection。这是“语义约束与硬约束的区分”的好例子。
4. **原型范围。** README 标记研究原型、非官方 DeepSeek 产品、与内部版本/设计文章并不完全相同。架构启发可提炼，生产可靠性不能由文件结构或测试数量推定。

## 建议选入文章的 3 个最有信息量细节

- 接单和派工意图同事务落库：解释掉电后为何还能继续，而不需要读者理解全部数据库表。
- 人类跟进多一个 worker 槽位：通过 5 行源码让“节省团队注意力”变成可见的调度行为。
- 独立目录不等于沙箱、提示词 merge 条件不等于 GitHub 强制：帮助读者判断可复用设计与仍要补的工程边界。

