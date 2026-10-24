# 研究证据
核查日 2026-10-19；源码提交 1cfe254e8d25b15f37048c3730134686abe60335。
一手来源：README、docs/SETUP.md、docs/EXPERIMENTS.md、docs/BENCHMARKS.md、arXiv 2610.14224 与 core/{spec,recursion,library}.py、config.py、demo.py。
论文首发 2026-10-09，避免将媒体报道日期写成发布日期；不使用 star 数。
当前缺少 .env.example；按 config.py 手动给出配置结构，无真实模型 ID 假设。
本机 macOS、uv CPython 3.12.11、editable 安装成功；demo --k 2：2 done、0 failed，execution_count 28、editor_calls 32。基础账本 105.25，改后 85.15；第二题读到先前经验条目。demo 编辑器与选择器预设，不证明 LLM 自主诊断。
没有运行付费 benchmark，不报告亲测 benchmark 分数。真实 benchmark 官方目标 Linux。
任务间回到 H0，经验影响改进器；library 需要 cue/lesson/evidence；score 只在选择提交后供 judge 调用。
4k rollouts+3k stages 来自 recursion.py，额外反思、选择、judge、重试单列。网络泄题风险来自 EXPERIMENTS.md 的明确验证记录。
AgentKey 未提供 callable MCP 工具；未做无关安装，使用可用官方网页与直接仓库研究。
