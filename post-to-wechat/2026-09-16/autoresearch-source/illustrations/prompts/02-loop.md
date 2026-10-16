Generate ONE polished Chinese technical flowchart infographic for the same WeChat article about Karpathy autoresearch. Output a real raster PNG, landscape 3:2 aspect ratio, at least 1536×1024. All labels in crisp legible Simplified Chinese, short and large enough for mobile reading.

STYLE: 蒸馏小余知识卡 / Deep Research Sketchnote. Warm cream paper #FAF4E8, subtle texture. Clean dark navy #0B1538 slightly hand-drawn outlines. Low-saturation pastel blue, mint, light yellow, pale peach cards. Same visual family as an editorial engineer notebook. Strong visual hierarchy, simple uncluttered arrows, restrained shadows. No real logos, no photos, no 3D, no dense tiny text. Minimal icon doodles only where useful.

Centered exact title: “一轮实验，怎样留下改进”
Small subtitle, exact: “先跑原版，建立基线”

Main workflow, very clear numbered cards. A single top row of FOUR cards flows left to right:
1 “改 train.py”
2 “Git 提交”
3 “训练与评估” with an extra small line “训练计时 300 秒”
4 “记录结果” with an extra small line “results.tsv”

From card 4, a downward arrow to a simple decision below, labeled “Agent 判断”. Split into exactly TWO branches, spacious and visually balanced:
LEFT green branch card: “保留代码”, below it “分数更低”.
RIGHT peach branch card: “回退代码”, below it “未改善或失败”.
Both branches rejoin a clear shared bottom return arrow labeled “下一轮实验”, which loops back to card 1. Ensure directions make sense and there are no ambiguous arrows. The decision is made by the external Agent following program.md, not by a repository-built scheduler.

Two short readable annotation lines immediately above the bottom takeaway strip:
“简化例外：近似同分，代码更简洁，也可保留”
“300 秒仅指训练计时，启动与评估另计”

BOTTOM TAKEAWAY STRIP, exact text: “代码可回退，实验记录留下来”

Factual requirements: Git commit MUST come before training. Record the result before the keep/revert decision. The 300-second number is NOT total end-to-end time. Do not mention saving weights/checkpoints or resuming previous training. Do not add sample benchmark numbers. Do not add other text. Keep large text and a very clear mobile-friendly control flow.
