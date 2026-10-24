# ExecutionRAG 官方论文核验笔记

本文件为生产核验附件，非论文原文、非最终文章。核验日期：2026-10-17（Asia/Singapore）。

## 一手来源与归档

- 摘要页：https://arxiv.org/abs/2610.21184
- v1 HTML：https://arxiv.org/html/2610.21184v1
- PDF：https://arxiv.org/pdf/2610.21184
- 正式标题：Beyond Retrieval Failure: Understanding Why LLMs Miss Evidence in Multi-Hop RAG。
- 作者：Jiaqi Wei、Wenxuan Huang、Chengdong Xu、Xiang Zhang、Wanli Ouyang。
- 首次提交：2026-10-15 03:39:25 UTC（v1）。摘要页备注为 Accepted by DAI 2026 Oral。
- 原始归档：`raw/arxiv-2610-21184/abstract.html`、`paper.html`、`paper.pdf`。下载内容未改写。
- 转换所得英文原文笔记：`raw/arxiv-2610-21184/executionrag-2610-21184.md`。来源是官方 HTML article，保留英文正文；HTML/PDF 是格式与图片的权威归档。
- 原始图下载到同目录 `imgs/`，逐图 URL 与原图说明见 `imgs/provenance.json`。
- 本次 HTML 未发现作者项目代码仓库链接，不写“已开源”。

## 文章应抓住的结论

作者把“缺少必需证据”分成两类：检索器无论怎样问都取不到（unreachable），或有查询能取到、Agent 却没有这样问（unasked/search drift）。固定检索器、语料库、生成模型后，换搜索指导方式能取回某条证据，证明该条证据原本可达。**取不到不能反向证明不可达**。

在聚合层面，基线和 ExecutionRAG 可能错在不同问题上，382→234 的差不能直接称为“至少148个基线错误被修好”，也不是 search drift 总发生率的数值下界。论文 §2.2 明确限制此推断。

核心贡献是显式保存未解决问题和证据，减少遗漏；但收集到证据后仍需验证“证据够不够”。不是只靠一个 checklist 就保证推理正确。

## 机制（§3，Appendix B/G）

1. 先以原问题进行 seed semantic search，top-k=5。模型依据问题与种子证据写 requirement register，避免只看问题空拆任务。
2. 每个条目记录具体子问题、状态、简短 evidence notes、支持 passage/chunk。
3. 状态为 pending、active、resolved、retired。active 指当前检索对象；未解决项维持可见；retired 需显式理由（如新证据推翻原先前提）。
4. 每轮围绕尚未解决条目构造查询；用新证据只更新有关条目。模型仍决定证据是否足够。
5. 两条程序规则：未解决条目不能静默消失，只能明确 retired；证据集合取并集，不能用新证据覆盖旧记录。
6. 向 Agent 上下文注入变更摘要（progress delta），而非每次重放全表。论文报告4-hop注入开销约少40%，这是与整表重放对比，不能当整个系统成本降40%。
7. 没有 open 项则回答；预算耗尽则给有边界的部分回答并说明缺口。
8. 相同检索动作缓存/去重；keyword_search 键是排序后的关键词，semantic_search 键是小写查询串。

## 实验条件（§4.2，Appendix B）

- 三个多跳 QA 数据集：HotpotQA、2WikiMultiHopQA、MuSiQue；各从 validation set 采样1,000题，沿用 HippoRAG 语料与拆分。每个数据集 n=1,000，不能写总共只有1,000题。
- 默认生成模型 GPT-4o-mini。
- 主检索 embedding：all-MiniLM-L6-v2，384维；替代 embedding：Qwen3-Embedding-0.6B，1024维。平面相似度索引，运行间不重新建索引。
- 工具：semantic_search、BM25 风格 keyword_search（默认均 top-k=5），read_chunk。
- 每题最多15轮检索；累计上下文预算128,000 token；结构化 JSON 初始化/更新温度0.0，Agent工具循环默认采样。80%循环预算时注入提醒。
- A-RAG 是匹配基线，使用同样的生成模型、工具与语料；ExecutionRAG 增加 register 与记账调用。
- Contain-Match 是 gold answer 是否为 prediction 子串；LLM-Evaluation 为模型判语义等价。两者不可混称同一准确率。

## 主表准确率（Table 1，MiniLM；百分数）

| 数据集 | A-RAG Contain | ExecutionRAG Contain | A-RAG LLM | ExecutionRAG LLM |
|---|---:|---:|---:|---:|
| HotpotQA |77.3|77.0|78.6|79.8|
| 2Wiki |66.7|73.0|59.8|74.3|
| MuSiQue |42.0|49.1|44.9|50.2|

HotpotQA Contain-Match 反而低0.3个百分点，应写基本持平，不能写所有指标全面提高。2Wiki LLM +14.5个百分点；MuSiQue LLM +5.3个百分点。

Qwen 后（§4.5/Table11）：HotpotQA 76.4→80.0、2Wiki55.2→68.3、MuSiQue42.3→42.8（LLM-Evaluation）；MuSiQue +0.5个百分点很小。

## 失败分类（Appendix E；单独分析 pass）

按优先级互斥分为 Judge Error（子串对而LLM判错）、Gave Up（明确弃答）、Reasoning Error（已取齐仍答错，或ExecutionRAG提前resolved但仍缺证据）、Missing Evidence（还缺证据且未提前resolved）。40字符指纹映射 gold supporting paragraph 到 chunk，段落级召回率87.9%。

MiniLM：A-RAG总失败551；ExecutionRAG总失败533。

| 类别 | A-RAG 数量/占其失败 | ExecutionRAG 数量/占其失败 |
|---|---|---|
| Judge Error |81 / 14.7%|91 / 17.1%|
| Gave Up |36 / 6.5%|70 / 13.1%|
| Reasoning Error |52 / 9.4%|138 / 25.9%|
| Missing Evidence |382 / 69.3%|234 / 43.9%|

Qwen：总失败577→572，Missing Evidence383/66.4%→274/47.9%；Reasoning Error45/7.8%→121/21.2%；Gave Up69/12.0%→99/17.3%。

四跳任务残余缺证据仍高：ExecutionRAG MiniLM 的55.3%失败属于Missing Evidence；Qwen为55.8%。这些百分比的分母都是各自系统错误数，不能写成全体样本错误率。

**重要限制：** MiniLM失败分析的ExecutionRAG总失败533，与主表LLM-Acc50.2%隐含498错题不同。作者 Appendix E “Reading the counts”明确说失败分析来自另一个pass，ExecutionRAG MiniLM失败数稍大。写作时应分开陈述“主表准确率”和“失败分析分布”，不可把533当主表对应错误总数。另，提前resolved只有ExecutionRAG有可观察事件，A-RAG缺乏类似记录，所以推理错误类上升部分来自可观察性变化，不能说基础模型推理变差。

## 成本与收益（Table9/11）

默认 MiniLM + GPT-4o-mini，每题平均值：

| 数据集 | A-RAG 检索token | ExecutionRAG 检索token | A-RAG API美元 | ExecutionRAG API美元 |
|---|---:|---:|---:|---:|
| MuSiQue |5,015|7,161|0.0034|0.0064|
| HotpotQA |2,860|3,373|0.0016|0.0033|
| 2Wiki |3,992|3,966|0.0027|0.0039|

2Wiki检索token略少，API成本仍更高（记账调用有开销），不能写所有方面更省。Token是retrieved tokens，不能写总推理token。

Qwen Table11：MuSiQue检索token5217→6060、美元0.0040→0.0083；HotpotQA3533→3568、0.0026→0.0052；2Wiki4311→4044、0.0034→0.0051。

消融 Table2/10（MuSiQue，MiniLM）：完整50.2 LLM /49.1 Contain /7161检索token /$0.0064；无seed初始化48.7/46.2/5962/$0.0047；无持续register更新48.3/48.5/6378/$0.0042。

## 原图核验与选用

生产文件都在 `post-to-wechat/2026-10-17/executionrag-search-drift/imgs/`。SVG以rsvg-convert宽2400渲染，PNG原图直接复制；没有生成/改绘论文数据图。

- **Figure1，推荐**：`fig_method.png`，3180×1458。三阶段总览：种子证据初始化→运行时证据与register更新→回答就绪判断。全图横向很宽，手机中应配中文解释；另有原图无改绘分段裁切`fig_method_stage1.png`、`fig_method_stage2.png`、`fig_method_stage3.png`，如需局部放大可用。
- **Figure2，不建议发表**：`fig_error_distribution_all.png`。官方图实际上只显示ExecutionRAG的N533/N572分布，颜色图例与Appendix Table12/14不吻合：43.9/47.9所在橙色条应是Missing Evidence，但图例该橙色标Reasoning Error，Retrieval Error是灰线。PDF也同样，不是SVG转PNG故障。勿自行改图“修正”，文章用文字/原表数据。
- **Figure3，不建议发表**：`fig_qwen.png`。原图HotpotQA的LLM准确率标81.0，正文§4.5与Table7/11为80.0；平均64.0吻合图中81.0，但按正文三项均值应63.7。故选其他图。
- **Figure4，推荐**：`fig_efficiency.png`，2400×1014。六组LLM准确率和检索token坐标已与Table11逐项核对一致。原Caption说底部有消融，但图实际只有上方三个数据集散点，这是Caption范围问题；文章只描述散点中存在的内容。另有右侧2Wiki无改绘局部`fig_efficiency_2wiki.png`，裁掉全图顶端共享legend，需靠正文解释实心MiniLM/空心Qwen。
- **Figure5**：`fig_category.png`，2400×825，分类准确率六个小面板，手机太密，非必需。
- **Figure6，推荐**：`fig_ablation_musique.png`，2400×1946。已与Table2/10核对：50.2%/7.2K、48.7%/6.0K、48.3%/6.4K，分别对应完整、无初始化、无持续register更新；token为四舍五入。适合手机正文。
- 可选原PDF表格截图：`paper-table12-minilm.png`与`paper-table14-qwen.png`，原PDF第14页无改绘裁取，含完整caption与表体。正文不一定要用。

推荐本文用Figure1+4+6，3张都保留原论文图片。Figure2/3的源内冲突仅记录核验附件，正文不必花篇幅介绍弃用图。

## 可用的工程判断（应标为解读，而非作者实验证明）

- 排查多跳RAG先看search trace：每轮追哪个未解决问题，中间实体从哪来，哪个证据让它被判resolved。
- 程序能守住状态与证据记录，LLM仍可能过早盖章；evidence verifier可作为后续独立设计点，论文没有给出其已验证解决方案。
- 用小型状态表作为调试/观测切入点，有价值，但实验只覆盖上述模型、三个QA数据集与既定工具，不能直接承诺业务生产收益。
