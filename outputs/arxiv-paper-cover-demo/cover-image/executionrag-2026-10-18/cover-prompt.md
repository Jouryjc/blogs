Generate one professional scientific graphical-abstract cover for a Chinese WeChat Official Account article about the research paper “Beyond Retrieval Failure: Understanding Why LLMs Miss Evidence in Multi-Hop RAG” (arXiv:2610.21184v1).

Canvas: 1880 × 800 pixels, landscape, exact aspect ratio 2.35:1. Deliver a single flat, crisp editorial image. This prompt describes a new conceptual cover; do not reproduce a paper screenshot or invent an experimental plot.

PAPER-GROUNDED MESSAGE
ExecutionRAG maintains an explicit requirement register of the current question’s unanswered sub-questions. An open item guides the next retrieval query. The returned evidence is added back to the corresponding register entries and notes, preserving what remains unfinished. The retriever, corpus and generation model stay fixed in the controlled comparison. This improves search guidance; the system still lacks a reliable evidence-sufficiency verifier. A retrieved passage or a model-marked resolved item must not be visually presented as guaranteed correctness.

Show just the small search-control cycle: requirement register → targeted retrieval → evidence update → requirement register. The register is per question, not permanent cross-task memory. The paper also uses seed retrieval, four states and bookkeeping rules, but those details are intentionally outside this simplified cover. Do not add extra steps to compensate for their omission.

EXACT VISIBLE TEXT
Use exactly these eight strings, once each, with the spelling and Chinese characters below. No additional text, letters, numbers, formula labels, credits, logos or small print.
1. ExecutionRAG
2. 追踪未完成问题
3. 子问题登记表
4. 待查
5. 当前目标
6. 定向检索
7. 证据回填
8. 取回证据 ≠ 验证充分

TYPOGRAPHY
Use a clean modern Chinese sans-serif font with precise, legible glyphs; complementary English sans-serif for ExecutionRAG. Dark navy title, strong hierarchy. Do not use handwriting, calligraphy or faux academic branding. The title must be readable at thumbnail scale. Module labels should be around 40–44 px at the target canvas size. The boundary sentence is important content, not tiny disclaimer text.

COMPOSITION AND GEOMETRY
All coordinates refer to the 1880×800 canvas with (0,0) at the top-left. Center-square crop region: x=540..1340, y=0..800. Keep ALL eight text strings, ALL three modules and ALL three semantic arrows inside this region. Keep essential content further inside x=590..1290. Use whitespace to separate text and structure. Nothing essential is allowed in the two side wings.

Top text:
- Center “ExecutionRAG” at approximately (940,100), about 38 px.
- Center the main title “追踪未完成问题” at approximately (940,190), about 68 px. One line if it fits cleanly, with generous space below.

Central upper module:
- A restrained table-like rectangle at x=650..1230, y=290..465, with fine consistent strokes and slight corners.
- Place “子问题登记表” prominently in its header.
- Inside, create two sparse rows labeled “待查” and “当前目标”. Use a pale muted-blue fill only on the “当前目标” row to indicate the selected open item, not correctness or completion.
- Use a few clean row separators and empty spacing. Do not fill rows with fake code, tiny gibberish, equations, checkboxes, checkmarks, numbers or task examples.

Two lower modules:
- Left rectangle: x=650..910, y=545..655, label “定向检索”. This represents querying the existing fixed retriever for the selected unanswered sub-question. It is NOT a replacement embedding model, a newly built index or a new corpus.
- Right rectangle: x=970..1230, y=545..655, label “证据回填”. This represents adding retrieved passages and evidence notes back into the register. It is NOT an evidence-verification engine.
- Equal visual weight, generous internal spacing, labels centered and readable.

Exactly three semantic arrows form one compact cycle:
- Arrow A: from the lower-left part of the register down to the top of “定向检索”. Meaning: an open register item guides the query.
- Arrow B: from the right edge of “定向检索” to the left edge of “证据回填”. Meaning: retrieved passages become input to the evidence update.
- Arrow C: from the top of “证据回填” back upward into the lower-right part of the register. Meaning: update relevant entries, notes and supporting evidence, so unfinished requirements remain tracked.
- Use consistent muted-blue thin strokes with clear arrowheads. Arrows must not cross any text. Do not add arrows leading to a final-answer box, a success gate or any other component.

Bottom boundary:
- Center “取回证据 ≠ 验证充分” at approximately (940,730), about 38 px in dark gray/navy.
- Keep this fully within the center square with comfortable bottom margin. It must remain legible; do not hide it in a wing or reduce it to a faint footnote.

SIDE WINGS AND CROP
The left wing x<540 and right wing x>1340 contain only quiet cold-white background and extremely faint, nonsemantic alignment lines. No labels, data, essential arrows, new architecture nodes or charts in the wings. A center crop to 800×800 must retain the full title, method name, all three modules, their loop and the boundary statement. The wide version and square crop must tell the same research story.

VISUAL DESIGN
Professional scientific graphical-abstract cover with precise editorial typography, a clean technical diagram, aligned grid, generous whitespace and sharp edges. Use a cold-white or very light neutral-gray background, dark navy text, one muted-blue accent, consistent fine strokes and restrained light fills. No pseudo-3D, glossy surfaces, gradients that reduce contrast or decorative visual noise. The small explicit register and its evidence-update loop must identify the paper-specific content at thumbnail size.

EVIDENCE CONSTRAINTS
- The new element is explicit state and evidence bookkeeping for unanswered sub-questions. Do not draw improved embeddings, expanded index coverage, a knowledge graph, a larger model, multi-agent roles or permanent memory as the contribution.
- Keeping entries and evidence does not ensure a correct resolved decision. Do not include “验证通过”, “正确答案”, green success checkmarks, medals, shields or guaranteed-success endpoints.
- This is a simplified mechanism cover, not a literal complete architecture diagram or an empirical result figure.
- No benchmark results or performance numbers belong on this cover. Do not invent percentages, rankings, bars, line plots, axes, accuracy claims, time savings or cost reductions.
- Do not imply all retrieval failures are search drift, that every remaining passage is unreachable, or that evidence sufficiency has been solved.

AVOID
Cartoon mascots, robots, sticky notes, handwriting, hand-drawn doodles, comic panels, neon circuits, brains, space imagery, glass dashboards, random mathematical formulas, decorative neural networks, fake paper titles, institution logos, unsourced plots and tiny illegible filler text.

Final goal: a restrained, paper-specific research cover that makes the unanswered-question search loop obvious, preserves the unsolved sufficiency boundary, and survives both the 2.35:1 WeChat display and a centered 1:1 crop.
