# 总架构图源码证据

固定提交：`6337fc823ce20251c8de8085948165c81aaa701e`。总图是组件/关键依赖视图，非请求时序图。

## 节点与证据

- **Runtime / Setup / 状态锁**：[src/app/runtime.ts:87](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/app/runtime.ts#L87) — 构建 Store、Registry、Sessions、Settings、Assessor、Executor、Outbox、Engine、Passes；并不承担领域规则。
- **启动恢复 / 关闭**：[src/app/runtime.ts:201](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/app/runtime.ts#L201) — 准备主会话、同步成员、恢复执行、启动调度；关闭时排空并释放资源。
- **GitHub / 飞书 Source 插件**：[src/sources/github.ts:112](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/sources/github.ts#L112) — 以 SourceKind 注册到 Runtime 的 registry，并用 SourceContext 接入。
- **飞书可选接入**：[src/sources/feishu.ts:132](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/sources/feishu.ts#L132) — 注册 feishuKind 并启动其监听组件。
- **SourceRegistry 与 SourceScope**：[src/sources/registry.ts:13](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/sources/registry.ts#L13) — 保存 source kind/instance、读取 scope 与 channel；Engine 构造参数 scope: sources。
- **SourceHost / SourceContext**：[src/sources/host.ts:23](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/sources/host.ts#L23) — Source 插件面对窄 host/context 接口，不直接拿全应用服务。
- **HTTP API / Views 读写分离**：[src/app/http.ts:145](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/app/http.ts#L145) — GET 调 views/read 查询；动作调用 Engine；配置交给 Settings/Prompts。不是所有写都由 Engine 执行。
- **管理面板视图**：[src/app/views/overview.ts:38](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/app/views/overview.ts#L38) — 从 Store、Source 状态、health 组合读视图，按 ticketStage 选择待人工任务。
- **Engine 五部件及事务**：[src/core/engine.ts:24](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/core/engine.ts#L24) — Engine 内建 Intake、Evals、Tickets、Assignments、Replies；同步命令包在 repo.atomic 中。
- **核心六端口**：[src/core/ports.ts:12](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/core/ports.ts#L12) — SourceScope、Policy、Assessor、Executor、Outbox、Repositories；图中的调用方向遵循 caller→callee。
- **Gate / Mandate / 模式**：[src/policy.ts:191](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/policy.ts#L191) — 确定性准入和旧 Mandate复验；不能把scope文本解释为OS强制隔离。
- **Settings 保存及 policyChanged**：[src/app/settings.ts:156](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/app/settings.ts#L156) — 保存配置及版本；策略变化时通知 Engine；Prompts 并不是生成Policy的代码主体。
- **角色 Prompt 组装**：[src/app/prompts.ts:92](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/app/prompts.ts#L92) — Policy段根据当前settings生成；按角色组装 prompt；版本化配置。
- **Passes 调度**：[src/app/passes.ts:28](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/app/passes.ts#L28) — 2秒/按需，合并并发调度；先effects.kick再engine.evaluateDue，不等待整个任务执行完。
- **MasterAssessor 入队评估**：[src/app/assessment.ts:89](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/app/assessment.ts#L89) — request排队assessment，handler投递主Session；explicit走route而非完整Assessment。
- **DshExecutor + WorkerSlots**：[src/executor/dsh.ts:171](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/executor/dsh.ts#L171) — 实现Executor端口，注册launch/delivery；prepare为可配置命令，独立目录不等于安全沙箱。
- **Outbox / Channel 回传**：[src/app/outbox.ts:23](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/app/outbox.ts#L23) — receipt与reply effect原子保存；handler实际发送，经SourceRegistry.send走来源Channel。
- **持久副作用队列**：[src/app/effects.ts:46](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/app/effects.ts#L46) — enqueue写同一个Store.db中的effect表，提交后kick、按类执行handler、失败退避。
- **Store / SQLite**：[src/app/store.ts:51](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/app/store.ts#L51) — 实现Repositories，单个SQLite使用WAL，保存领域表、outbox/effect及KV。
- **Store事务与afterCommit**：[src/app/store.ts:140](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/app/store.ts#L140) — 提交后才执行afterCommit；图中的事务不会使外部网络动作可以回滚。
- **Sessions / AgentDelivery**：[src/app/sessions.ts:93](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/app/sessions.ts#L93) — 注册relay/notice handlers，通过sessionController创建装饰主/工作会话，以AgentDelivery去重。
- **Notices 转换事件 / 汇报**：[src/app/notices.ts:92](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/app/notices.ts#L92) — 将领域事件和 worker 汇报组织为主 Session 消息；并非外部平台的独立消息服务。
- **DSH 宿主依赖**：[src/index.ts:8](https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/src/index.ts#L8) — 宿主提供agents/sessionController/sessionPersistence/workspace/tools/skills/webServer/llm/subprocess；此仓库只装配Runtime。

## 抽象边界

- The dashed boundary is the server-side runtime, not the entire bundle; client Web Panel is drawn separately.
- Source receive is a logical input path via Runtime and Passes, not a claimed direct import of Engine in each Source plugin.
- Engine is the single writer of the core domain records; Source metadata, settings, prompts, receipts and effect rows retain their owning writers.
- Effects→Sessions only represents session-facing handlers. reply dispatch goes via Outbox and SourceRegistry/Channel.
- Settings/Prompts is a visual group; settingsPolicy constructs the Policy, while Prompts composes role instructions.
- The diagram omits some dependency arrows for readability. Text inside nodes documents shared services; it does not mean a sequential pipeline.
- No long-term-memory/vector database or OS sandbox is inferred.
- Changing permission semantics by prompt text is not guaranteed; scope is textual and Sessions set danger-full-access.

## 输出

- `dsh-superagent-system-architecture.svg`：可编辑主稿。
- `dsh-superagent-system-architecture.png`：2880×4400 导出，适合点击放大。
- `generate-system-architecture.py`：Python list 生成器。
- `architecture-evidence.json`：节点、边和源码定位。
