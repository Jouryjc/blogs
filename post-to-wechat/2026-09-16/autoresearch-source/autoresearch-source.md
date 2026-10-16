---
title: "让 Agent 自己改代码做实验：autoresearch 源码拆解"
source: "https://github.com/karpathy/autoresearch"
source_author: "Andrej Karpathy and repository contributors"
written_style: "蒸馏小余 2.0"
created_at: "2026-09-16"
summary: "读懂 autoresearch 的三个文件：外部编码 Agent 怎样修改训练代码、比较验证分数，再用 Git 保留改进、回退失败。"
tags:
  - type/article
  - topic/agent-design
  - topic/agent-runtime
  - platform/wechat
moc:
  - "[[agent-design]]"
  - "[[agent-runtime]]"
related:
  - "[[autoresearch-228791f-source]]"
author: "蒸馏小余"
coverImage: "imgs/article-cover.png"
---

# 让 Agent 自己改代码做实验：autoresearch 源码拆解

让 AI 改一次训练代码，已经很容易。让它连续试几十种方案，每次都知道改了什么、有没有进步、失败后回到哪里，工作流就得重新安排。

Karpathy 的 **autoresearch** 给出了一个很小的样本：把一套单 GPU 语言模型训练环境交给编码 Agent，让它修改代码、训练、读取验证分数，再决定保留还是回退。

这套设计值得开发者借鉴的地方，是它把“继续研究”拆成了可以检查的动作：**限制修改范围，固定评测规则，让每次尝试留下代码版本和实验记录。**

沿着三个文件读下去，就能看清这个循环。本文基于仓库提交 `228791f` 做源码分析，没有运行 GPU 训练或复现性能提升。

## 01　三份文件，分清谁改代码、谁定规则

仓库把主要职责放在三个文件里。

**`prepare.py` 管实验条件。** 它准备数据、训练分词器，同时提供数据加载与评估函数。训练时间预算、评估长度等常量也放在这里。默认实验规则要求 Agent 保持这个文件不变。

**`train.py` 是实验对象。** 模型结构、优化器、超参数、训练循环都在这里。Agent 可以调整学习率，也可以改注意力结构、模型大小或整个优化器实现。

**`program.md` 管实验怎么做。** 人通过这份 Markdown 告诉 Agent：从哪里开始、允许改哪里、怎么跑实验、怎样记账、什么情况下回退。[源码：文件分工与修改边界](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/program.md#L11-L39)

还有一个组件在仓库外面：你启动的编码 Agent。

它负责提出实验想法、编辑文件、调用终端、读取日志和操作 Git。执行一次 `uv run train.py`，只会得到一次训练结果；要连续实验，需要外部 Agent 读懂并执行 `program.md`。

从工程上看，可借鉴的分工已经很清楚：人安排研究规则，Agent 修改候选方案，训练与评估代码返回反馈。

![autoresearch 的三个文件与外部编码 Agent 的分工](imgs/autoresearch-roles.png)

*图 1：人编写规则，外部 Agent 执行实验；prepare.py 按实验约定固定。*

## 02　一轮实验怎么走：先提交，再训练

`program.md` 要求先运行未修改的代码，建立基线。后面的循环可以按源码归纳成下面这条路径：

**查看当前版本 → 修改 `train.py` → Git 提交 → 训练 → 读取指标 → 记录结果 → 保留或回退。**

这里有个容易忽略的顺序：**提交发生在训练之前。** 因而一次实验的结果可以对应到一个明确的代码版本。

实验状态则写入独立的 `results.tsv`：提交哈希、`val_bpb`、峰值显存、状态、改动说明。状态只有 `keep`、`discard`、`crash` 三种。该文件被要求留在 Git 提交之外，仓库也将它加入了忽略列表。回退失败的代码时，实验账本可以继续留下。

按这份规则的预期，Git 分支保留当前接受的代码，TSV 记录试过的方案，包括失败的尝试。具体回退仍由 Agent 执行：`program.md` 只写了 `git reset` 的目标，没有指定完整命令；实际接入时，还要确认工作区确实恢复到准备重试的版本。[源码：结果记录与实验循环](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/program.md#L64-L110)

Agent 读取反馈时也很节制。完整训练日志写入 `run.log`，正常情况下只提取验证分数和显存指标；没有读到指标，再查看日志末尾排查错误。这样，逐步刷新的训练输出就不必全部进入 Agent 上下文。

保留规则主要看 `val_bpb` 是否降低，但同一份指令还允许一种例外：分数几乎没变化，代码却明显简化，也值得保留。这个取舍仍由 Agent 判断，仓库没有另写一个程序来统一裁决。

![autoresearch 从代码修改到训练评估、记录和回退的实验循环](imgs/autoresearch-loop.png)

*图 2：先提交代码，再训练和记账；保留与回退由 Agent 按规则执行，300 秒仅指训练计时预算。*

## 03　Agent 改的，确实是一套训练程序

打开 `train.py`，能看到完整的 GPT 模型：因果注意力、RoPE 位置编码、MLP、残差连接，以及前向计算和交叉熵损失。

优化器也留在同一文件。Transformer block 的矩阵参数走 Muon 路径，embedding、输出层和部分标量参数走 AdamW 路径。Agent 能试的范围因此覆盖了网络结构与训练方法。[源码：模型与优化器分组](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/train.py#L61-L290)

读配置时要再往下看。文件前面的 `GPTConfig` 定义了类默认值，实际运行会由后面的配置函数覆盖。当前默认 `DEPTH = 8`，按宽深比例计算后，得到 **8 层、512 维、4 个注意力头**；分词器词表默认是 8192，序列长度为 2048。[源码：实际配置入口](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/train.py#L432-L479) · [源码：数据与序列常量](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/prepare.py#L30-L45)

这会直接影响实验解释。比如改大模型，可能让每一步学到更多，也可能让训练吞吐下降；改小 batch，可能解决显存不足，却改变优化过程。哪种调整值得留下，要回到同一预算下的评估结果。

另一个细节更关键：**每次启动脚本都会重新构建并初始化模型。** 当前实现没有读取上一轮权重接着训练，脚本结束时也没有保存模型 checkpoint 的流程。循环积累的是训练方案、代码版本和指标；如果需要最终权重，还要补上保存与后续训练步骤。[源码：初始化](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/train.py#L457-L508) · [源码：最终评估与输出](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/train.py#L610-L630)

## 04　“每轮 5 分钟”，源码具体怎么算

`prepare.py` 里写着 `TIME_BUDGET = 300`。固定训练时间，会把一个问题交给 Agent：在这张 GPU 上，给定这些时间，哪种训练方案能得到更低的验证损失？

训练循环中的计时与停止条件，摘出来是：

```python
if step > 10:
    total_training_time += dt

# 中间省略日志等处理
step += 1

if step > 10 and total_training_time >= TIME_BUDGET:
    break
```

这里的 `dt` 覆盖一轮参数更新中的前向、反向、数据加载等操作，不包含后面的日志打印和垃圾回收。由于计数从 0 开始，当前实现跳过了前 **11 个 step** 的计时，用来避开启动阶段的编译等开销；它在一轮更新结束后判断是否达到预算，最后再单独跑验证。[源码：训练计时](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/train.py#L538-L624)

所以，300 秒是这些训练计时片段的累计值。启动、前 11 步训练和最终评估还会占用额外时间，整个命令不会恰好在第 300 秒结束。Agent 思考和改代码的时间也在命令之外。

学习率调度也跟着时间走：`progress` 取累计训练时间除以预算，再据此计算学习率倍率。不同吞吐的方案由此都能按累计训练时间推进学习率退火。

固定时间还有一个边界：结果带着硬件条件。换一张卡，五分钟能处理的数据量会变化。某个配置在 H100 上领先，不能直接推断它在另一张卡上也领先，更不能直接推断长时间训练后的排名。

## 05　谁说改好了：看 `val_bpb` 怎样算出来

每轮训练结束，`train.py` 调用 `prepare.py` 里的 `evaluate_bpb()`。它在验证数据上累计逐 token 的交叉熵损失，再除以对应的字节数，换算成 **bits per byte**：

```text
val_bpb = 累计负对数似然 / (ln(2) × 累计字节数)
```

可以把它理解为：模型预测这批验证文本，平均每个字节还需要多少信息。**数值越低，预测越好。** 分母按字节归一，减少了每 token 损失对切词粒度的依赖；字节长度为零的特殊 token 不参与这项统计。[源码：evaluate_bpb](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/prepare.py#L343-L365)

数据准备也有明确边界：验证集固定到指定 shard，训练分词器时排除这个验证 shard。默认实验又禁止修改 `prepare.py`，把数据加载和评估口径从候选修改中分离出来。[源码：验证集与分词器数据](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/prepare.py#L38-L45) · [源码：分词器训练输入](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/prepare.py#L125-L138)

对自动实验来说，这个分工很有用：Agent 可以解释方案为什么可能更好，是否保留则有一个算出来的数作为依据。

但这个数的含义到这里为止。`val_bpb` 衡量的是验证文本上的语言建模表现，不能当成问答正确率。连续在同一验证集上选方案，也可能逐渐适应该验证集；源码固定了随机种子，但没有替你完成多次重复实验和独立最终评测。

因此，把它用于方案筛选很合理。要宣布稳定收益，还需要复跑，并在独立数据与目标训练规模上验证。这是基于实验流程的工程建议。

## 06　把这套方法搬进自己的项目，先补哪几项

autoresearch 把单次尝试压得很小：一个修改文件，一次有限时训练，一个主要指标，再加一条可回退的代码路径。

类似做法可以借到 RAG 检索策略、Prompt 优化或 SQL 性能实验中，但这些都需要自己接入，仓库没有现成实现。先检查四件事：

- **改哪里：** 候选方案有明确范围，例如检索配置或一个模块，改动能单独审查。
- **怎么算好：** 准确率、延迟、成本等指标能重复计算，评测器与候选代码分开管理。
- **失败怎么退：** 每次尝试能定位到版本，退回代码后仍能查看失败记录。
- **什么时候停：** 除了单轮上限，还要定义总时长、总花费和连续失败上限。

最后一项尤其值得自己补上。原版 `program.md` 要求 Agent 在开始实验后持续运行，直到人手动打断；它还规定单次运行超过 10 分钟就终止并按失败处理。这是交给 Agent 执行的指令，仓库没有配套的独立超时守护程序。[源码：超时与持续执行规则](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/program.md#L108-L114)

同样，`prepare.py` 的“不可修改”也是指令层的约定。如果评测正确性很重要，工程上还应把评测器放到 Agent 无法随意改写的位置，并从外部核验结果。

想先跑通原版，官方要求单张 NVIDIA GPU，注明在 H100 上测试；当前代码使用 CUDA，Mac 的 CPU/MPS 需要另做适配或参考社区分支。[来源：运行要求](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/README.md#L21-L23) · [来源：平台支持](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/README.md#L67-L71)

在准备好 Python 和 `uv` 的环境中，可以依次执行：

```bash
git clone https://github.com/karpathy/autoresearch.git
cd autoresearch
uv sync
uv run prepare.py
uv run train.py
```

这几步先验证单轮训练能跑通。随后在仓库目录启动编码 Agent，让它阅读 `program.md`，完成基线和实验设置，才进入连续实验。[来源：官方启动说明](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/README.md#L31-L56)

读完源码，最适合带走的是这个启动顺序：**先把一次实验做成可测量、可记录、可回退的单元，再交给 Agent 反复执行。** 如果一次人工实验都说不清“好在哪里”，自动跑一百次也只会留下更多难以判断的结果。
