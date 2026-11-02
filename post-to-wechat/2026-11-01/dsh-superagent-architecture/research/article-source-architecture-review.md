# dsh-superagent 总架构图独立验收

验收日期：2026-11-01。源码：`/tmp/dsh-superagent-source-20261101`，固定提交 `6337fc823ce20251c8de8085948165c81aaa701e`。

范围：`illustrations/system-architecture/dsh-superagent-system-architecture.svg` 及其 2880×4400 PNG；`article-anti-ai.md` 的“从 Runtime 的装配代码看总架构”小节。直接阅读实际源码，未部署、未运行测试、未修改图文或技能。

## 结论

**结构验收通过，没有发现应阻断本次总架构图交付的错误。** 图已从上一版请求流程转为组件依赖视图，覆盖接入、管理端、领域核心、策略、执行适配、持久化队列、会话适配及 DSH 宿主；主要调用和回调方向与源码一致。正文解释了 Engine 与主 Session 的区别，并明确这不是固定执行顺序。

## 核对依据

| 核对项 | 实际源码证据 | 结果 |
| --- | --- | --- |
| Runtime 装配、Engine 六类端口 | `src/app/runtime.ts:98-138`；`src/core/ports.ts:12-82,105` | Store/SourceRegistry/Policy getter/MasterAssessor/DshExecutor/Outbox 均有真实实例或接口，图文一致。 |
| Engine 五个内部部件及事务入口 | `src/core/engine.ts:19-48` | Intake、Evals、Tickets、Assignments、Replies 完整；没有把模型会话当 Engine。 |
| Engine 依赖 SourceRegistry 与 Policy | `src/app/runtime.ts:136-138`；`src/sources/registry.ts:13,124-131`；`src/core/ports.ts:12-27` | 蓝色调用/依赖线由 Engine 指向 Registry/Policy，方向正确。 |
| Source 消息接入 | `src/app/runtime.ts:158-163`；`src/app/passes.ts:34-38` | SourceContext receive 最终到 Engine.receive；图省略中间 Passes.receive，但标明接口名，不构成行为错误。 |
| 面板读写分流 | `src/app/http.ts:156-212` | GET 通过 views/Store 及相关组件取状态；停止、重试调用 Engine；Settings/Prompts 各自更新配置。图“GET 查询 Store”是代表性读路径，正文补充了相关组件，未声称所有 GET 只读一个表。 |
| Assessor 评估与候选投递 | `src/app/assessment.ts:94-115`；`src/core/ports.ts:48-52` | assessment effect 登记后投递主会话；明确请求走主 Session route、推断接单用 Assessment 的说明正确。图把此区别写在 MasterAssessor 区域，是上下文说明，正文已明确路由主体。 |
| Executor 派工、输入与回调 | `src/executor/dsh.ts:232-268,325,440-469` | launch/delivery 入队；启动和输入交付回到 Engine；独立目录按 Ticket 而不是每 Assignment 新建。 |
| Effects 登记与实际执行 | `src/app/effects.ts:60-65,84-87,103-143`；`src/app/passes.ts:63-67` | 同步登记、微任务调度、事务完成后运行 handler；图标注“事务提交后”，没有把外部动作当成 SQL 可回滚操作。 |
| Outbox 到平台渠道 | `src/app/outbox.ts:24-31,39-50`；`src/sources/registry.ts:95-98` | receipt 与 reply effect 原子保存，实际发送走 Registry 的 Channel；图的回原会话线正确。 |
| Store 与 Session Persistence 分开 | `src/app/store.ts:60-82`；`src/app/sessions.ts:102-105,138-166`；`src/app/delivery.ts:40-59` | SQLite 保存业务状态与 effect/outbox；Session 持久历史通过 DSH sessionPersistence 读取，没有虚构向量记忆库。 |
| 服务端与宿主边界 | `src/index.ts:8-23`；`src/app/runtime.ts:98-166` | Web Panel 在服务端边界外，属于 bundle 前端；DSH 独立标注为宿主能力，源码没有另造模型循环。 |

## 视觉与语义简化

- 查看实际 PNG，未发现文字溢出、线条穿过组件正文或关键标签遮挡；长边回传线避开节点，颜色/线型图例齐全。
- 图为核心组件视图而非全量调用图。Settings/Prompts → Store、Passes → Effects、Notices → Sessions 等关系以节点文字表达，没有每条都拉线；这是可接受的去拥挤处理。
- `Settings + Prompts` 合并为配置组不等于两者都生成 Policy。正文已区分各自版本写入者，图中“生成策略”应按 Settings 分支理解；无需为此新增线条或节点。
- 图底部保留“独立目录 ≠ 安全沙箱”和“持久化重试 ≠ 任意外部操作恰好一次”。
- PNG 是高密度总图，手机缩略图适合识别分层与主要标题；细标签需点开放大。正文已说明可放大，且逐层解释了读图路径。

本报告只批准结构底图和新增文字。后续 codex-image-gen 美化版仍需与此底图逐项比较，不能以底图通过替代美化图验收。
