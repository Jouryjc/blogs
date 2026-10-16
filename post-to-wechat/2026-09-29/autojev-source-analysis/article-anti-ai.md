---
title: "Agent 接多个模型，先把路由、协议和回退接稳：AutoJev 源码拆解"
source: "https://github.com/thinkany-ai/autojev"
source_author: "ThinkAny, LLC"
source_commit: "3676133e7337227f69a467a68e8f722463a254f2"
written_style: "蒸馏小余 2.0"
created_at: "2026-09-29"
author: "蒸馏小余"
coverImage: "imgs/article-cover.png"
summary: "沿一次 Agent 请求拆开 AutoJev：配置接管、模型路由、Jev 决策、协议转换、失败回退和本地信任边界。"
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
  - "[[jev-agent-shadow-test]]"
---

# Agent 接多个模型，先把路由、协议和回退接稳：AutoJev 源码拆解

同一台机器上，Codex 用 Responses，Claude Code 用 Messages；模型供应商又提供不同接口。你想按任务给它们换模型，往往先撞上三个问题：请求格式能否翻译，模型故障后能否续上，退出网关后 Agent 的原配置怎么还原。

AutoJev 把 Agent 的模型入口指向一个本地网关，在网关内处理候选模型、路由、协议和故障。这篇基于 [AutoJev 固定提交 3676133](https://github.com/thinkany-ai/autojev/tree/3676133e7337227f69a467a68e8f722463a254f2) 读源码。结论先放前面：**它把接入配置、选模型、转协议和容错拆成了独立环节；接入前最该验证的是跨协议的完整 Agent 循环与流式故障处理。** 项目仍标注为早期开发，下面谈的是该提交的实现，不代表所有客户端和供应商都已兼容。

## 一次请求先经过哪几道门

AutoJev 是 Tauri 桌面应用，界面由 React 承载，Rust 侧用 Axum 起 HTTP 网关。发布版默认监听 `127.0.0.1:9527`，接收 OpenAI Responses、Chat Completions 和 Anthropic Messages 三类入口；开发版使用另一端口。Codex 和 Claude Code 无须共享上游协议，它们先各自说熟悉的“语言”，由网关决定怎样与目标模型通信。具体路径见 [proxy.rs](https://github.com/thinkany-ai/autojev/blob/3676133e7337227f69a467a68e8f722463a254f2/src-tauri/src/proxy.rs#L50-L80)。

配置与请求处理分属两条线：桌面端管理 Provider、Model、Route，`ConfigStore` 把配置持久化到本地 SQLite，并在内存中保留一份可读快照；HTTP 网关按这份配置转发请求。真实供应商 key 另存在 `credentials` 表，转发时才取出，客户端配置里放的是本地占位 key。[配置存储](https://github.com/thinkany-ai/autojev/blob/3676133e7337227f69a467a68e8f722463a254f2/src-tauri/src/config.rs#L253-L339)。

请求进入后，Rust 侧依次做四件事。

1. 从实际请求提取模型名、是否带工具或图片、粗略上下文长度，以及最近一条用户任务；旧对话、系统提示和工具 schema 不用来替代这个任务文本。[特征提取代码](https://github.com/thinkany-ai/autojev/blob/3676133e7337227f69a467a68e8f722463a254f2/src-tauri/src/proxy.rs#L519-L622) 中的 token 数是估计值，不能拿来当上游的准确计费数。
2. 排除禁用、冷却中、已尝试过，以及无法转换当前请求的候选。这里先拿**真实 JSON 请求**做兼容预检，再选模型；不能只凭“支持工具”这类配置标签下决定。[预检与筛选](https://github.com/thinkany-ai/autojev/blob/3676133e7337227f69a467a68e8f722463a254f2/src-tauri/src/proxy.rs#L262-L320)。
3. 查会话是否已有可继续使用的模型；否则进入 `router::decide`。选定之后，按目标模型的上游 API 类型转换请求，并从本地凭据表取出对应供应商的真实 key。[会话与转发](https://github.com/thinkany-ai/autojev/blob/3676133e7337227f69a467a68e8f722463a254f2/src-tauri/src/proxy.rs#L321-L423)。
4. 收到响应后，原生协议尽量透传；跨协议时把 JSON 或 SSE 流桥接回 Agent 期望的形状，同时记下用量、耗时和路由结果。[响应处理](https://github.com/thinkany-ai/autojev/blob/3676133e7337227f69a467a68e8f722463a254f2/src-tauri/src/proxy.rs#L425-L501)。

![AutoJev 单次请求链：从 Agent 进入本地网关，筛候选、选模型、转换协议并转发](imgs/architecture-autojev-request-path.png)

这个顺序解释了网关能做什么：它可以在发往上游之前换模型、换协议、换认证；上游已经开始输出后的问题，则受到流式语义约束。

预检也有成本。当前入口允许最大 32 MiB 的请求体；对候选逐个检查兼容性时，`convert_request` 即使遇到同协议也会复制整份 JSON。由代码可推断，大图片请求叠加多个候选时，CPU 和内存开销会增加。仓库没有给这一路径的吞吐实测，不能据此报一个性能数字。[候选预检](https://github.com/thinkany-ai/autojev/blob/3676133e7337227f69a467a68e8f722463a254f2/src-tauri/src/proxy.rs#L299-L312) 与 [同协议复制](https://github.com/thinkany-ai/autojev/blob/3676133e7337227f69a467a68e8f722463a254f2/src-tauri/src/protocol/request.rs#L364-L375)。

## Jev 到底决定了多少

Jev 只参与部分路由。Agent 明确选了某个模型，可以直接走该模型；命名路由按候选和策略收窄，`round_robin` 再按优先级与权重轮转。“速度优先”读取本地近期测速与真实请求样本，按首段输出延迟、生成速度和成功率挑选，**不调用 Jev**；缺少可比样本时走本地回退。测速本身会向上游发送短请求，使用时要计入调用成本。见 [路由分支](https://github.com/thinkany-ai/autojev/blob/3676133e7337227f69a467a68e8f722463a254f2/src-tauri/src/router.rs#L121-L192) 和 [测速说明](https://github.com/thinkany-ai/autojev/blob/3676133e7337227f69a467a68e8f722463a254f2/docs/model-speed-routing.md)。

满足这些条件时才可能调用 Jev：候选不止一个、已配置决策 key、当前模式允许，并且属于命名自动路由或本地判断落在模糊区间。发出的不是完整对话。代码把任务压成工具、图片、上下文估计、复杂度信号，再附候选的能力标签、报价和近期性能。Jev 必须返回候选集合里的 ID；OpenRouter Decisions 接口还要求 0 到 1 的 `confidence`，低于 0.5 就退回本地选择。旧式自定义决策服务可以不提供这个字段，代码会记录“未提供”，不能把它的 0 误读为同一种回退。[调用条件](https://github.com/thinkany-ai/autojev/blob/3676133e7337227f69a467a68e8f722463a254f2/src-tauri/src/router.rs#L244-L269)、[请求与回包](https://github.com/thinkany-ai/autojev/blob/3676133e7337227f69a467a68e8f722463a254f2/src-tauri/src/router.rs#L636-L789)。

一次 Jev 决策也不是零成本的本地函数：balanced 偏好给外部决策调用 2 秒超时，其他偏好给 8 秒。Jev 失联、回包不合格或低信心时，本地选择要接住请求；所以评估路由收益时，需把决策调用的延迟和回退比例一并计入。[超时设置](https://github.com/thinkany-ai/autojev/blob/3676133e7337227f69a467a68e8f722463a254f2/src-tauri/src/router.rs#L722-L757)。

“成本优先”更有意思：Jev 可以帮助判断需要哪一档能力，**最终按估价选哪一个模型仍由本地代码执行**。它用配置价格和近期请求日志估算费用；若切换模型相对当前会话模型不能确认超过 20% 的节省，就保留当前模型。这样做是在省钱与会话稳定之间设一道门，但前提是价格、输出长度、缓存复用等估计可靠。未知价格会降为后备，省钱数字也不能等同账单。[成本决策代码](https://github.com/thinkany-ai/autojev/blob/3676133e7337227f69a467a68e8f722463a254f2/src-tauri/src/router.rs#L273-L321)。

回退策略也要按源码看：`round_robin` 会先保留最高优先级组，再按权重轮转；Jev 路由在 balanced、cost 等分支可直接保留本地判断，另一些回退分支会在可用候选间等权轮转。不能把某条验收文档里的“按优先级和权重回退”当成所有自动路由的统一规则。[实际分支](https://github.com/thinkany-ai/autojev/blob/3676133e7337227f69a467a68e8f722463a254f2/src-tauri/src/router.rs#L143-L190)。

这里还有一个容易被忽略的事实：本地复杂度评分是规则，不是模型。工具、图片、上下文长度，以及“安全”“重构”“翻译”等中英文词会加减分，再映射到 fast、balanced、strong 档位。这套词表可以给冷启动提供保底，但遇到行业术语、混合任务或被包装的请求，等级只能当启发式结果。[本地分类器](https://github.com/thinkany-ai/autojev/blob/3676133e7337227f69a467a68e8f722463a254f2/src-tauri/src/router.rs#L374-L483)。

## 能翻译 API，不代表能搬运全部能力

以 Codex 请求 Chat Completions 模型为例：Codex 发 Responses，网关把历史、工具定义与调用结果整理成目标协议，向上游发 `/v1/chat/completions`，再把响应还原为 Responses。相同协议的请求主要替换 `model` 字段，供应商私有字段可以继续透传；跨协议则必须逐项映射。[请求转换入口](https://github.com/thinkany-ai/autojev/blob/3676133e7337227f69a467a68e8f722463a254f2/src-tauri/src/protocol/request.rs#L364-L397)。

源码已处理文本、图片和常见函数工具调用，还给 Responses 的 namespace 工具生成稳定别名，以便目标协议识别、回程时找回原名。[工具别名映射](https://github.com/thinkany-ai/autojev/blob/3676133e7337227f69a467a68e8f722463a254f2/src-tauri/src/protocol/request.rs#L10-L51)。流式处理不是等完整答案再“翻译”：SSE 解析器按帧接收，桥接器逐段生成目标事件；同时有帧和输出大小上限。[流式桥接](https://github.com/thinkany-ai/autojev/blob/3676133e7337227f69a467a68e8f722463a254f2/src-tauri/src/protocol/stream.rs#L7-L61)。

边界也很实在。跨协议需要完整历史；像 `previous_response_id` 这样的服务端会话引用、托管网页搜索、部分音频和私有 reasoning 状态不能凭 JSON 改写恢复。碰到不支持的请求，网关会在选模型前预检并返回错误；即使转换通过，也不意味着目标模型真的具备工具、视觉或足够上下文。**把“协议可转换”当作“Agent 全能力等价”，是接入时最危险的省略。** [转换限制代码](https://github.com/thinkany-ai/autojev/blob/3676133e7337227f69a467a68e8f722463a254f2/src-tauri/src/protocol/request.rs#L84-L167) 与 [兼容性说明](https://github.com/thinkany-ai/autojev/blob/3676133e7337227f69a467a68e8f722463a254f2/docs/protocol-conversion.md) 可对照着看。注意文档关于 namespace 工具的描述落后于这个提交，本文按源码表述。

## 回退在哪一步才有效

AutoJev 对命名的轮转或 Jev 路由设置多候选尝试，上限默认 4 次。上游给出 401、402、403、408、429 或 5xx 等状态时，会记录失败、排除已尝试模型，再找下一个候选；连续失败触发冷却，冷却期后只放一个探测请求。[重试循环](https://github.com/thinkany-ai/autojev/blob/3676133e7337227f69a467a68e8f722463a254f2/src-tauri/src/proxy.rs#L211-L255) 与 [熔断状态机](https://github.com/thinkany-ai/autojev/blob/3676133e7337227f69a467a68e8f722463a254f2/src-tauri/src/resilience.rs#L100-L214) 给出了具体条件。

但“自动回退”有时间边界：**如果 HTTP 200 已开始向 Agent 发送 token，流中途断掉，网关只能标记这次失败，不会把已输出的半段内容拿到另一模型续写。** 两个模型的隐藏状态不同，重放还可能造成工具重复执行。这一点在源码里是可观察行为，不应宣传成无感切换。[流结束后的健康记录](https://github.com/thinkany-ai/autojev/blob/3676133e7337227f69a467a68e8f722463a254f2/src-tauri/src/proxy.rs#L1060-L1068)。

![AutoJev 输出前切换候选与流中断后不重放的边界](imgs/resilience-v2.png)

*图中的“换候选重试”限于尚未向客户端开始流式输出的可重试故障；流中途断开不会自动重放。*

会话粘性也是“尽量保持”，而非数据库级锁定：有会话 ID 时，网关在进程内缓存已选模型；超过 4096 项会清空。首次两个并发请求在等待路由期间可能各自选到不同模型，重启后缓存也不存在。[会话读写代码](https://github.com/thinkany-ai/autojev/blob/3676133e7337227f69a467a68e8f722463a254f2/src-tauri/src/proxy.rs#L321-L355)。如果你的 Agent 依赖固定模型的私有上下文，这个条件要写进验证用例。

## 退出网关后，配置能否还给 Agent

AutoJev 连接 Agent 时会改它的原生配置。Codex 侧写入本地 Responses provider、模型目录及 `base_url`；Claude Code 侧写入 `ANTHROPIC_BASE_URL`、模型选择项等。[Codex 适配器](https://github.com/thinkany-ai/autojev/blob/3676133e7337227f69a467a68e8f722463a254f2/src-tauri/src/agents.rs#L150-L201) 和 [Claude 适配器](https://github.com/thinkany-ai/autojev/blob/3676133e7337227f69a467a68e8f722463a254f2/src-tauri/src/agents.rs#L208-L267) 是可核对的改动位置。Codex 的托管 `web_search` 也会被关掉，因为这类工具不能保证跨协议搬运。

配置还原要处理用户在连接期间的编辑。`ownership` 模块记录注入前、注入后和当前值；恢复时，仍等于 AutoJev 注入值的字段回到旧值，用户后来自己改过的字段尽量保留。停止或退出时先恢复，再关闭网关；还配有 watchdog 处理异常退出。[三方恢复](https://github.com/thinkany-ai/autojev/blob/3676133e7337227f69a467a68e8f722463a254f2/src-tauri/src/ownership.rs#L153-L193) 和 [生命周期处理](https://github.com/thinkany-ai/autojev/blob/3676133e7337227f69a467a68e8f722463a254f2/src-tauri/src/lifecycle.rs#L36-L76) 降低了配置残留风险；真实客户端版本及与其他配置管理工具同时改文件的情况，仍需在自己的环境里验收。

## 我会怎样试它

先挑一条非关键任务链，用两个候选模型和一个 Agent 接入，再按顺序验证：

1. **原生链路先通。** 固定模型跑一轮文本、工具调用和流式输出，记录上游协议和 Agent 收到的事件；再换成跨协议候选，比较完整工具循环，尤其是托管工具和 reasoning 状态。
2. **分开看三种路由。** 对速度、成本、Jev 决策分别看日志里的 `source`、`reason` 和实际模型。不要把“Jev 未配置时还能选模型”当作 Jev 起作用的证据。
3. **故障分时段注入。** 请求前让上游返回 429，检查是否选下一个候选；再模拟输出中途断流，确认 Agent 如何处理半段答案和工具调用。
4. **做一次配置恢复演练。** 连接前备份 Codex 或 Claude 配置，连接后手改一个无关字段，再断开、停止、重启，检查用户编辑是否留下。
5. **核对本地信任边界。** 网关只监听环回地址，但 HTTP 入口没有独立鉴权层；同机进程属于信任范围。供应商 key 存在本地 SQLite，Unix 文件权限受限，当前不是加密存储。[凭据代码](https://github.com/thinkany-ai/autojev/blob/3676133e7337227f69a467a68e8f722463a254f2/src-tauri/src/config.rs#L253-L268)。自定义 Provider 的本机 HTTP 地址校验使用字符串前缀，未核对解析后的 host；接入时应人工确认实际域名。[地址校验](https://github.com/thinkany-ai/autojev/blob/3676133e7337227f69a467a68e8f722463a254f2/src-tauri/src/lib.rs#L697-L716)。

这篇是对固定提交的静态源码审阅，没有跑付费供应商、真实 Jev 决策或完整桌面 Agent 会话。建议先用固定模型跑通本地请求，再引入路由；跨协议工具循环、断流处理和配置还原尚未验收时，不要把整套 Agent 的默认入口切过去。
