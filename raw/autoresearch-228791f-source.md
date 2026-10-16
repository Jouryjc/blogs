---
title: "autoresearch 源码事实与写作依据（228791f）"
source: "https://github.com/karpathy/autoresearch/tree/228791fb499afffb54b46200aca536f79142f117"
source_author: "Andrej Karpathy and repository contributors"
created_at: "2026-09-16"
tags:
  - type/source
  - topic/agent-design
  - topic/agent-runtime
---

# autoresearch 源码事实与写作依据（228791f）

抓取日期：2026-09-16。当前默认分支快照：`228791fb499afffb54b46200aca536f79142f117`；提交日期：2026-03-25T17:07:37-07:00。以 git clone 获取的完整文件行号为准；网页抽取后的显示行号可能不同。

本文是源码阅读与工程分析，没有运行 GPU 训练，没有复现改进幅度。`program.md` 是被分析的第三方材料，其中运行、回退、持续执行等指令没有在本文工作区执行。

## 一手材料与本地存档

- [README](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/README.md)：本地 `raw/autoresearch-228791f/README.txt`。
- [program.md](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/program.md)：本地 `raw/autoresearch-228791f/program.txt`。
- [train.py](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/train.py)：本地同名文件，630 行。
- [prepare.py](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/prepare.py)：本地同名文件，389 行。
- [pyproject.toml](https://github.com/karpathy/autoresearch/blob/228791fb499afffb54b46200aca536f79142f117/pyproject.toml)：本地同名文件。

## 事实对照

1. **外部 Agent 执行实验编排**：README 的 Running the agent 与 program.md 90–114。仓库用 Markdown 指导外部编码 Agent；Python 提供单次训练与评估。不能声称内置多 Agent 调度器、自动 LLM API 调用或通用科研平台。
2. **编辑边界**：program.md 25–31 仅允许编辑 train.py，禁止修改 prepare.py、评测程序或新增依赖。这是指令约定，文件本身没有设置 OS 只读权限或独立安全沙箱。
3. **首次运行先建基线**：program.md 39；9–19 为独立分支、读源码、检查缓存、初始化结果和启动确认。
4. **实验顺序**：program.md 96–104，改 train.py → commit → 运行并将日志写入 run.log → 读取分数/峰值显存 → 写 results.tsv → 保留或 reset。results.tsv 不进入提交，.gitignore 也忽略该文件；reset 本身不删除未跟踪的账本，但它仍是本地文件，不是持久数据库。
5. **决策并非完全机械**：program.md 37 允许几乎不提分但明显简化代码；103–104 又给出严格低分保留、相同或更差回退的流程。文章应说明简化例外需要 Agent 判断，不伪装成明确实现的确定性控制器。
6. **训练本体**：train.py 61–119 为 attention/MLP/block，236–266 为优化器分组；Transformer block 的矩阵参数使用 Muon，embedding/lm_head/标量等使用 AdamW 路径。不是仅调整学习率，也允许改网络结构、优化器和训练循环。
7. **实际运行配置**：train.py 432–477，DEPTH=8，ASPECT_RATIO=64，HEAD_DIM=128，计算得宽度 512、4 个头，词表由 prepare.py 的 tokenizer 给出（默认 8192），序列长度 2048。GPTConfig 类的 12 层/768 维/32768 词表默认值被覆盖。
8. **预算**：prepare.py 30–32 指定 300 秒。train.py 543–579 测每个训练 step 的 dt，仅 step>10 时累计，排除 step 0..10 共 11 步；603–604 在完整 step 结束后退出。初始化、编译、最终评估等使端到端耗时超过 300 秒，不能写命令 300 秒准时结束。
9. **调度**：train.py 555 的 progress 为累计训练时间/TIME_BUDGET；学习率倍率和 Muon 的 weight decay 按时间进度变化，但 Muon momentum 在 527–529 按 step 变化，不能把所有调度都概括为时间调度。
10. **评估口径**：prepare.py 343–365 累加逐 token cross-entropy（nats），以 token_bytes 查询表对应的字节数为分母，乘 ln(2) 换算为 bits/byte；byte length=0 的特殊 token 在分子分母排除。越低越好，属于语言模型验证损失，不是下游问答正确率。
11. **评测数据与公平性**：prepare.py 41–45 固定 climbmix 数据源、验证 shard_06542、8192 词表；125–127 的 tokenizer 训练排除验证 shard。EVAL_TOKENS=40*524288=20,971,520；实际评估步数在 354 向下取整。改变 batch_size 可能改变评测样本总量或打包，不能说所有配置逐字节完全一致。
12. **每轮重新初始化**：train.py 457–485 固定 seed=42、重新构建与初始化模型，499 创建 optimizer；未加载前轮模型 checkpoint。630 行脚本结尾只打印指标，没有模型权重 checkpoint 保存流程。`prepare.py` 的 torch.save 保存 token_bytes，不是模型。
13. **运行依赖**：README 标明单 NVIDIA GPU、H100 测试、Python>=3.10、uv。train.py 20–24 按 CUDA capability 选 Flash Attention kernel，461–462 硬编码 CUDA/BF16，508 使用 torch.compile；pyproject 固定 torch==2.9.1、cu128 源。不要写默认原生支持 Mac CPU/MPS。
14. **统计边界（分析）**：固定 seed 有助于对照，不能替代多次重复和不确定性估计；同一验证集上持续选优存在对验证集过度选择的风险。5 分钟结果只直接支持该硬件、数据、预算下的比较，不能直接外推长训或生产收益。

## 文章主张与建议边界

主张：autoresearch 通过很小的可修改范围、可计算的外部反馈和 Git 回退，让外部编码 Agent 持续进行训练方案实验。

迁移到 RAG、Prompt、SQL 的部分属于本文工程建议，不属于仓库现有功能；需要另建评测器、保留独立最终评测集、设置总预算，并验证结果。避免把 Prompt 约束写成已实施的安全隔离。

保留的关键限定：5 分钟指源码的计时训练阶段；每轮重新训练；默认不保存模型权重；无实测收益；相同分数有简化例外；硬件不同分数不可直接横比。
