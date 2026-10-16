# 来源、事实与改写边界

- 原始网址：https://www.xuanyuancode.com/ai-llm/lessons/math-01-vector
- 网页标题：第 1 课 什么是向量｜AI大模型原理免费教程 · 轩辕的编程宇宙·AI
- 抓取日期：2026-09-11。原始HTML存 illustrations/vector-movie-guide/source-page.html；main.lesson-body正文纯文本存 raw/xuanyuan-math-01-vector.md。正文包含内联SVG而非普通img，共4个SVG；未复用任何源图。
- 创作目标：保留向量入门概念，重新组织为电影资料卡、维度、地图比较、比较边界、AI表示、独立练习。面向完全零基础，所有动物案例、原测验及图形全替换。
- 所有电影名称和0–10评分均为本篇自造教学数据。没有真实用户实验、电影评分或模型输出。嵌入图中[0.2,-0.4,…]同为示意。

## 独立核对

1. Mathematics for Machine Learning，https://mml-book.github.io/book/mml-book.pdf ：有限维实数向量、坐标表示、点和原点箭头视图。正文限定“本文讨论的数字表示”和“同一套坐标”，不把有序数列当作所有抽象向量的完整定义。
2. scikit-learn 官方 Feature Scaling 示例，https://scikit-learn.org/stable/auto_examples/preprocessing/plot_scaling_importance.html ：数值尺度会影响基于距离的比较，无关特征不必有助于表现。本文用同一评分的8分/80分展示尺度一致性，不把统一到同一数值范围写成充分条件；说明等权比较只是教学选择。
3. Stanford Speech and Language Processing，https://web.stanford.edu/~jurafsky/slp3/ ：Words and Tokens 与 Embeddings 章节支持token不总等于完整词、学习型向量维度一般不能逐项命名。模型内部token表示与整段检索表示分开说明。

## 原文纠错与取舍

- 用“按选定两项评分更接近”替代无条件的“相似度=距离”。
- 补齐位置顺序、计分规则、尺度与相对重要性，避免把数学距离误写成客观整体相似度。
- 用有用新信息增加维度，纠正“区分不开就一味加维度”的暗示。
- 删除GPT-3的12288维示例：只对175B配置成立，零基础理解不依赖型号数字。
- 不复用数字照片比喻、动物地图、原文问答或其表达；使用原创电影资料卡与新自测。
- 新计算：(2,8)与(3,8)距离1；(2,8)与(2,1)距离7。人工选择水平/竖直差异，避免先讲平方根。

## 交付范围

本次是文章改写与替换图片，交付本地Markdown、配图、封面、HTML阅读版与审稿记录。没有执行微信写入或GitHub推送。
