# autoresearch 正文配图

使用 codex-image-gen，沿用蒸馏小余奶油纸底手绘工程知识卡风格。两张独立 3:2 横图，大字、少模块，适合缩到手机正文宽度。

1. `autoresearch-roles.png`：放在第 01 节末。解释人编写 program.md、外部编码 Agent 执行、train.py 可修改、prepare.py 按约定固定的职责。不可把外部 Agent 画成仓库内置，也不可把约定固定画成 OS 安全隔离。
2. `autoresearch-loop.png`：放在第 02 节末。先建基线，之后改代码→提交→训练与评估→记账→保留/回退→下一轮。注明 300 秒是训练计时预算、记录留在 results.tsv、近似同分但明显简化可例外保留。不要写保存训练权重。

两图都依据原文已核验的 commit 228791f，不引入新能力或性能数据。原稿 article-original.md 不变，只在正文主稿和 article-anti-ai.md 添加图与图注，再更新 HTML 和图片检查。
