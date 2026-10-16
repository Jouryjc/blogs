# 研究与事实台账

来源：arXiv:2609.15982v1，2026-09-14，清华 IIIS 五位作者；CC BY 4.0。2026-09-16 获取 HTML、PDF，本地保存在 research/。

核心判断：大技能库需要把触发、选择、加载与执行分开衡量；Gavel 是需内部状态的模型侧路由，不是通用 API 外挂。

## 机制

- §3.2：两个 768×5120 的无偏置投影，约 7.9M 参数，主模型冻结；任务/技能第 45/64 block 之后状态。51,104 训练查询、9,084 训练技能；安装新技能一次前向，不重训。
- §3.2：训练 span mean；推理 token-wise top-k voting，k=min(10,max(3,round(0.1N)))，不等同于候选数量。
- §3.3：ε-cover，ε=0.83，约 8.5 倍压缩，最大掉分 1.6 点。压缩后任务投影微调 3000 步；并非完全免训练。误差界有 top-k margin 前提，不写作无损。
- §3.4–3.5：技能前缀＋任务 continuation＋yes/no 提问；任务似然 L、log odds V 和 Glance g 加权。α=1、γ=.025；候选 Δ=.133，平均约 9。
- §4.3：372 模拟轨迹（116/106/105/45）；Glance 历史权重半衰期 64 token，Verdict 使用最近消息。不能声称复核重读全部历史。
- §4.4、附录 K：单独训练线性 gate，连续两个 token 触发；V<0 拒绝加载。两投影说法不能覆盖完整 gate。

## 结果与边界

- 表 6 SRA：Gavel raw .8223 / adj .8734；8B+8B raw .6458 / adj .7398；裁决后差 .1336≈13.4 点。861 stratified tasks/26262 skills。
- SkillTraj 四类领先最强基线 8.6–21.9 点；模型生成并经另一模型筛选，不是生产日志。
- 表 1 Skill-Use：177 tasks/79 skills；Gavel .909，same Qwen3-32B PD .011，8B+8B .897。Trigger metric only，非完成率；frontier 不同 harness，来自原论文。
- 裁决人工检查 200 pairs，171 给分一致≈86%；raw Hit@1 同方向，但仍限制模型裁判外推。
- 附录 J 定价与约半秒为成本/服务栈估算，避免当成实测或当前 API 报价；不引用具体费率。索引压缩非整体显存压缩。
- 未发现作者在本文中给出 Gavel 代码仓库链接，不写“已开源可用”。

## 补强一手材料

Agent Skills 官方接入文档：https://agentskills.io/client-implementation/adding-skills-support 。渐进披露三层、目录约 50–100 tokens/skill；1000 个约 5万–10万是明确计算示例，非论文实测。

## 编辑范围

约 5–8 分钟开发者向解读；不逐段翻译。正文不使用表格，不造亲测经历。小余建议与作者实验分开归属。审稿和证据留在附件，不注入发布正文。
