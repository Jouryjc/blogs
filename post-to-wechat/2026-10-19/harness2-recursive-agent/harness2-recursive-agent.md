---
title: "让 Agent 改进自己的工作流：谷歌 Harness² 上手与原理"
source: "https://github.com/google-research/harness2"
source_author: "Google Research / Harness² authors"
author: "蒸馏小余"
written_style: "蒸馏小余 2.0"
created_at: "2026-10-19"
coverImage: "imgs/article-cover.png"
summary: "从无密钥 demo 到真实任务，拆解 Harness² 如何用执行对照改进 Agent 的提示词、工具和记忆，以及递归的成本与边界。"
tags:
  - type/article
  - topic/agent-design
  - topic/agent-runtime
  - topic/agent-memory
  - platform/wechat
moc:
  - "[[agent-design]]"
  - "[[agent-runtime]]"
  - "[[agent-memory]]"
related:
  - "[[harness2-source]]"
---

# 让 Agent 改进自己的工作流：谷歌 Harness² 上手与原理

一个 Agent 做错任务，我们常常会补一句提示词、加一条 Skill，再跑一遍。难的是判断：改动到底有没有帮上忙？下一次遇到类似任务，什么经验值得留下？

谷歌研究团队近期开源的 **Harness²，把“改配置、重跑、比较、留经验”做成了一套递归流程**。模型权重保持不变，系统改的是模型周围的运行配置：提示词、工具使用说明、脚本、记忆和编排方式。

它适合想研究 Agent 工作流优化的开发者。你可以先运行一个不需要模型密钥的本地 demo，再接入模型和 benchmark。下面先把入口跑通，再拆解它怎样改进、凭什么采用一次改动，以及什么时候不值得付出这些额外执行成本。

本文按 2026 年 10 月 19 日核查的仓库版本整理，提交为 `1cfe254`。这是研究项目，README 明确说明它不是 Google 官方支持的产品。[1]

## 01 先弄清楚，它改的是哪一部分

Harness 可以理解为 Agent 的“工作环境与操作规程”。模型负责推理，Harness 决定模型拿到什么上下文、调用什么工具、按什么流程做事。

Harness² 开放了八类可编辑组件：[1][5]

- **系统提示词、guardrails、memory**：规定角色、行为约束和可复用背景。
- **工具使用说明、subagents、skills**：影响工具选择、任务分工和按需加载的操作知识。
- **scripts、plugins**：把可执行辅助逻辑和运行时扩展纳入改进范围。

这些组件最终要映射到执行器支持的文件和接口。当前发行版支持 OpenCode 和 Codex 两种执行器；两者允许编辑的文件和支持的能力存在差异，不能把所有组件原样互换。

假设一个对账 Agent 漏算负数，单纯重写最终回答可能只能救这一次。修改它调用的汇总脚本，再用同一份账本重跑，才能观察错误行为是否发生变化。Harness² 把这种对照放进了改进流程。

## 02 无需密钥，先看一遍完整流程

官方建议 benchmark 使用 Linux、Python 3.12 和 uv。第一次体验，先跑本地 demo，不用安装三个 benchmark，也不用配置 Vertex AI。[2]

```bash
git clone https://github.com/google-research/harness2.git
cd harness2

uv venv --python 3.12 .venv
source .venv/bin/activate
uv pip install -e '.[render]'

harness2-demo --output runs/demo --k 2
```

默认会运行 parallel、sequential 两种递归方式。`--k 2` 表示任务级递归预算为 2，具体含义在后面解释。

本文在本机 macOS 的 Python 3.12 环境运行了这条 demo 命令，结果为 2 个任务完成、0 个失败；这不代表 Linux benchmark 环境也已验证。

这个 demo 处理两份交易账本。基础脚本只累加正数，漏掉负数；预设的编辑器会移除正数过滤条件，系统再执行脚本、比较结果，并把经验写入库。[6]

第一份账本包含 `100.25、-20.10、5.00`。基础脚本算出 `105.25`，保留全部正负金额后得到 `85.15`。阅读输出时，重点看三个位置：

```text
runs/demo/demo.json       总体运行结果
runs/demo/executions/     每次执行的答案和轨迹
runs/demo/library/        被采用的配置和经验
```

在 library 里继续找到 `INDEX.md`、`EXPERIENCE.md` 和对应的 `harness/`，就能顺着“改了什么、执行发生什么变化、为什么保留”往回查。

**demo 的编辑和选择逻辑是预设的，Python 执行是真实的。** 它验证的是流程能连起来，不能用来证明大模型会自主发现这个漏洞，也不能代表真实任务的效果。

## 03 接入模型，先只跑一个领域的一道题

真实任务还需要 Node.js 20+、Google Cloud CLI，以及对应 benchmark 的依赖。LAB 需要 Pandoc、Poppler；WorkBuddy-Bench 需要 Docker。官方提供的配置路径以 Vertex AI 为主。[2]

配置时有个小坑：当前提交的文档写着 `cp .env.example .env`，但仓库没有这个文件。可以在仓库根目录手动创建 `.env`，按下面的结构填写：

```dotenv
GOOGLE_CLOUD_PROJECT=your-project-id
GOOGLE_CLOUD_LOCATION=global
HARNESS2_SOLVER_MODEL=google-vertex/YOUR_EXECUTOR_MODEL_ID
HARNESS2_IMPROVER_MODEL=google-vertex/YOUR_IMPROVER_MODEL_ID
HARNESS2_JUDGE_MODEL=YOUR_JUDGE_MODEL_ID
HARNESS2_RUNS_DIR=runs/lab-first
```

这是一份配置结构示例，`YOUR_*` 都要换成账号有权限调用的模型 ID。solver 是执行任务的模型；improver 负责提出和组合配置改动；judge 用于事后评分。前两者使用 OpenCode 的 `provider/model` 格式，judge 填裸模型 ID。improver 不填时，默认使用 solver 的配置。[2][7]

然后完成认证、安装 LAB，并预览任务选择：

```bash
gcloud auth application-default login

harness2-setup lab
harness2-check --bench lab

harness2 --bench lab --k 1 --mode parallel \
  --only-domains antitrust-competition \
  --max-tasks 1 --dry-run
```

`harness2-check` 检查依赖、凭据和配置，不会调用模型，也不能保证模型实际可用。`--dry-run` 预览选中的任务，不执行模型推理。[2][3]

确认模型、权限和任务选择后，移除 `--dry-run` 执行，再评分和生成报告：

```bash
harness2 --bench lab --k 1 --mode parallel \
  --only-domains antitrust-competition --max-tasks 1

harness2-judge --bench lab --k 1 --mode parallel
harness2-report --bench lab --k 1 --mode parallel
```

这里仅选一个领域，所以 `--max-tasks 1` 限制为一道题。**这个参数限制的是每个领域的任务数**；如果不限制领域，一次运行仍可能包含许多题。

评分、报告要使用与运行相同的 benchmark、执行器、subset、k、mode 和 seed。更换模型或任务集合时，换一个 `HARNESS2_RUNS_DIR`，避免与旧运行混用。默认结果写入 `runs/`，重复相同命令可恢复运行。[3]

要试 Codex，可安装 `.[render,bridge]` 并启动 `harness2-bridge`，按输出填写 `HARNESS2_CODEX_*`，再给 setup、check、运行、评分、报告统一加 `--substrate cx`。这里的 Codex 是执行器接口，背后的模型由 endpoint 配置决定，并不等同于自动使用当前桌面账号。[2]

以上是真实 benchmark 的官方使用路径，本文没有调用付费模型完成 benchmark，因此不提供自测分数或费用结论。

## 04 一次改进，要经历“提案—探测—组合”

![先跑一次，再改配置：Propose–Probe–Compose](imgs/ppc.png)

进入算法之前，先分清两套配置：**execution harness 负责干活，improvement harness 负责指导怎样改进干活方式**。当前任务里，后者保持固定；任务完成后，经验库才更新。[5]

任务级的一次基本改进叫 **Propose–Probe–Compose**。它先运行基础配置，拿到轨迹和交付物作为参照，再做三件事。

**Propose：针对观察到的行为，提出两类可执行配置。**

一类面向通用问题，例如规划、工具调用、上下文管理；另一类面向当前领域的知识、流程与约束。提案可以复用旧经验，但旧任务中的具体事实必须重新核对。

**Probe：让候选配置在相同任务、匹配的模型和环境下执行。**

例如某个 Agent 生成电子表格后没有检查公式。候选配置加入“重新打开文件并检查公式”的流程，再观察它有没有真的执行检查、产物是否改变。这是机制示例，不是本文运行的 benchmark 案例。

对比对象包括执行轨迹和交付物。只看“新提示词更专业”没有用，系统需要看到改动带来了什么行为差异。

**Compose：根据对照证据，组合下一份配置，并再执行。**

组合器可以合并有支持的改动、处理冲突、只采用一个候选，也可以保留原配置。它并不要求每次都改。形成新配置后再执行，得到本轮交付物，并保留决策依据。

这里最需要克制的是“验证”二字。**行为发生改善，不等于答案已经正确。** 两次执行可能受到随机性影响，同一个模型也可能在提案、执行和判断时共享同一种偏差。论文的方法在改进阶段不依赖标准答案或评分反馈，事后 benchmark judge 则是另外一条评估路径。[5]

## 05 “平方”来自两层递归，k 也有两种用法

![两层递归：任务内改配置，任务间留经验](imgs/layers.png)

第一层递归在当前任务内部，继续探索和修改 execution harness。

**parallel 是加宽搜索。** 当 `k=3` 时，系统先取得 3 次基础执行，再探测 3 个通用候选、3 个领域候选。接着进行 3 次独立组合，每次都能看到完整候选池与执行证据，并执行组合结果。

**sequential 是加深修改。** 同样的 `k=3`，表示连续做 3 轮 Propose–Probe–Compose。后一轮接着上一轮配置和积累的证据继续改，能够保留、修正或撤回之前的修改。[3][5]

因此 `k` 不能简单解释成“重试次数”。当 `k>1` 时，还有选择器对匿名交付物做比较，选择一个已有结果；它看不到产物来自哪套配置，也不会重新合成答案。`k=1` 时绕过这一步。

第二层递归发生在任务之间，更新的是指导后续改进的经验库。

完成任务后，反思过程回看基础执行、候选探测、组合决策和最终采用结果。库条目保留可执行的 harness，并用 `EXPERIENCE.md` 记录适用线索、经验与支持证据；证据不足就不新增经验条目。[4][5]

**下一道题仍从共同的基础 execution harness 开始。** 改进器可以查阅过去的条目，选择性复用组件与经验；它不会把上一题那套高度定制的配置直接当成下一题默认值。

这对防止经验污染很关键。一次法律任务中有效的检索步骤，可以留下适用条件；其中的当事人、金额和结论不能顺手成为下一份案件的“背景知识”。当前实现按领域组织库，同一领域任务顺序执行，只读取更早的条目，不同领域可以并发。[3][4]

## 06 真要落地，先算清重跑成本

![k 决定搜索宽度或深度，以及额外执行成本](imgs/budget.png)

从当前递归调度代码看，两种模式都安排约 `4k` 次任务执行和 `3k` 个提案／组合阶段；反思、`k>1` 时的选择、事后评分与失败重试还要另外计算。[8]

所以，`k=1` 也不是“多调用一次模型”。其中已经有基础执行、两个候选执行和一个组合后执行。长时办公任务、联网检索、生成文档的 Agent，预算可能主要花在反复干活上。

论文在 WorkBuddy-Bench、JobBench 和 LAB 上报告了收益，但这些结果对应特定模型、执行器与实验条件，不能直接推导成你自己的业务收益。落地时应该把基础配置和改进配置放在同一批任务上，同时比较交付质量、调用成本、耗时及回归情况。[5]

更现实的适用场景，是单次交付价值较高、失败行为能从轨迹和产物中观察到、同类任务会重复出现的工作。低延迟聊天、很便宜的单次分类，以及错误几乎无法从产物观察的任务，都应先验证额外搜索是否值得。

接自己的业务也需要适配工作。当前代码围绕 benchmark adapter 提供任务读取、领域划分、执行、轨迹和交付物提取等接口，并没有提供“传入任意目录即可优化”的通用业务命令。[9]

还有一项会直接影响评估可信度：项目默认不限制执行器联网，Codex 执行关闭 sandbox。官方记录过验证运行中，执行器自行下载 JobBench 评分 rubric 的情况。正式测评应在依赖下载完成后，用网络层策略阻止执行器访问 benchmark 答案和评分材料，并记录限制条件。可编辑的 guardrails 文件本身不能替代进程与网络隔离。[3]

如果准备第一次试用，顺序很明确：先从 demo 找到一条配置改动和对应的执行证据；再选一个领域的一道真实任务，用 `k=1` 建立质量与成本基线。只有当改进收益足以覆盖重跑开销时，再扩大递归预算。

Harness² 值得借鉴的工程做法，是把“修改配置”与“观察行为后果”绑在一起，再把有适用条件的经验留给后续任务。先确认这条链路在你的业务里有效，再谈让 Agent 持续改进。

---

参考资料与代码（核查于 2026-10-19）：

[1] 项目介绍与安装入口：<span style="word-break:break-all;overflow-wrap:anywhere;">https://github.com/google-research/harness2</span>

[2] 环境、模型配置与 Codex 接入：<span style="word-break:break-all;overflow-wrap:anywhere;">https://github.com/google-research/harness2/blob/1cfe254e8d25b15f37048c3730134686abe60335/docs/SETUP.md</span>

[3] 递归预算、结果与评估网络限制：<span style="word-break:break-all;overflow-wrap:anywhere;">https://github.com/google-research/harness2/blob/1cfe254e8d25b15f37048c3730134686abe60335/docs/EXPERIMENTS.md</span>

[4] 经验库实现：<span style="word-break:break-all;overflow-wrap:anywhere;">https://github.com/google-research/harness2/blob/1cfe254e8d25b15f37048c3730134686abe60335/harness2/core/library.py</span>

[5] 论文《Harness²: Recursive Agent Harnessing for an Open World》：<span style="word-break:break-all;overflow-wrap:anywhere;">https://arxiv.org/abs/2610.14224</span>

[6] 本地 demo 实现：<span style="word-break:break-all;overflow-wrap:anywhere;">https://github.com/google-research/harness2/blob/1cfe254e8d25b15f37048c3730134686abe60335/harness2/demo.py</span>

[7] 配置项读取与模型格式校验：<span style="word-break:break-all;overflow-wrap:anywhere;">https://github.com/google-research/harness2/blob/1cfe254e8d25b15f37048c3730134686abe60335/harness2/config.py</span>

[8] 递归执行实现：<span style="word-break:break-all;overflow-wrap:anywhere;">https://github.com/google-research/harness2/blob/1cfe254e8d25b15f37048c3730134686abe60335/harness2/core/recursion.py</span>

[9] 业务适配接口：<span style="word-break:break-all;overflow-wrap:anywhere;">https://github.com/google-research/harness2/blob/1cfe254e8d25b15f37048c3730134686abe60335/harness2/core/spec.py</span>
