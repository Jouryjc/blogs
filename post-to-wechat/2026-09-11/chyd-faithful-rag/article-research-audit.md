# CHyD 论文独立事实审读

核对时间：2026-09-11。范围：官方 arXiv HTML v1 全文、表 1–7、方法与限制；辅助使用已下载的 `source/paper.html`、`source/paper.txt`。本文是制作审读附件，不是公众号正文。

官方正文：[Guaranteeing Faithful Evidence Extraction in Speculative Retrieval-Augmented Generation](https://arxiv.org/html/2609.10046v1)。文首标注 2026-09-09，版本 v1，分类 cs.IR。正文作者四位，按顺序为 Quentin Signé、Mohand Boughanem、Jose G. Moreno、Thiziri Belkacem。以正文作者页为准，不从存在不一致的网页元数据扩充作者。

## 必须守住的核心结论

CHyD 在**正确进入 EEC 抽取模式后**，把当前引文的后续 token 限制为至少一个输入上下文中的连续原文片段。该约束保证引文来源，不保证所选引文回答了问题，不保证自由生成的连接词、解释、推理正确，也不保证输入文档本身准确、可信或是最新版本。作者在第 6 节明确区分 extraction faithfulness 和 reasoning faithfulness。

因此可写“让证据片段更可靠地逐字来自原文”，不可写“彻底解决 RAG 幻觉”“整个回答 100% 正确”“达到航空维修合规要求”“已可用于真实安全关键决策”。论文实验没有提供这些后一层结论的证据。

## 机制核对（第 3 节、第 4.4 节、图 1）

1. Standard 模式照常自回归生成。输出触发 token `[` 后，转入 EEC（Extraction of Evidence from Context）。
2. 推理时为 token 化后的检索上下文建立 suffix tree（后缀树），索引所有后缀。它不是重新检索文档，而是查询当前已抽取前缀还允许哪些下一个 token。
3. EEC 中的合法集合，是“把当前引文延长一个 token 后，仍能在至少一段上下文中找到连续完全匹配”的所有 token。不能简单写成“接下来从原文词袋里任选”，因为词袋不能保证连续性；也不能写成第一步就锁死唯一文档位置，因为相同前缀可以仍对应多个候选位置。
4. 合法 token 与退出 token 的 logits 保留，其他 token 的 logits 置为负无穷；softmax 后不合法 token 的概率为 0。
5. 退出 `]` 后恢复自由生成；实现也允许 `].`、`],` 等退出变体。一个答案可以多次进出 EEC，分别抽取不同段落中的证据。
6. EEC 内禁止 EOS，合法续写集为空时输出 `]`；但生成仍可能到达 max tokens，因此不要自行扩大为“任何截断都不可能产生未闭合引文”。
7. 这不是常见的“小模型起草、大模型验证”加速方案。论文使用 speculative RAG 的混合生成视角，以硬约束保真为目标，并不报告推测解码加速收益。

来源：[第 3 节](https://arxiv.org/html/2609.10046v1#S3)、[第 4.4 节](https://arxiv.org/html/2609.10046v1#S4.SS4)。

## 精准数据与指标边界

### EFA 不是答案准确率

EFA（Extraction Faithfulness Accuracy）= 整个评测集里，能作为连续子串在其对应输入上下文中找到的引文数量 / 产生的引文总数。统计单元是引文 span，且是 precision-oriented；不评估应引用多少、是否漏引、引文是否足以支持结论或是否选对。

EM/F1 比较抽取部分与 gold reference 是否完全相同或词项重叠；ALR 检查抽取部分中是否包含任一正确的逐字答案。三者与 EFA 是不同维度。ROUGE-L、BERTScore、MAUVE 等也不能直接证明引文来自原文。

来源：[第 4.3 节](https://arxiv.org/html/2609.10046v1#S4.SS3)。

### 表 4 可引用数字

| 范围 | 模型与方法 | EFA | EM | 精确解读 |
|---|---|---:|---:|---|
| 所有模型与实验配置 | CHyD | 98.1%–100% | 不适用 | 是引文逐字存在的比例区间，不是整个答案正确率 |
| MESAQA | Mistral-Nemo / SEMQA | 37.1% | 2.6% | 摘要“低于 40%”可落到这个具体结果；不能泛化成所有 RAG 只有 37.1% 正确 |
| MESAQA | Mistral-Nemo / CHyD | 99.2% | 6.3% | EFA 提升 62.1 个百分点；MESAQA gold 是抽象完整句，EM 本来就很低 |
| MedMCQA | Mistral-Nemo / SEMQA | 62.8% | 30.9% | 与下面 CHyD 同模型、同数据集比较 |
| MedMCQA | Mistral-Nemo / CHyD | 98.1% | 41.5% | EM 提升 10.6 个百分点，表中标注相对 SEMQA、NEST 的显著性 |
| MedMCQA | Mistral-Nemo / NEST | 72.1% | 13.6% | EFA 高于 SEMQA，但 EM 更低；说明“抄得到”与“选得对”不同 |
| MedMCQA | Qwen3 / SEMQA | 96.4% | 53.3% | EM 高于同模型 CHyD，不能写 CHyD 全面提升答案正确率 |
| MedMCQA | Qwen3 / CHyD | 100% | 51.4% | EFA 上升同时 EM 下降 1.9 个百分点 |
| SEMAeroSQuAD 单上下文 | Qwen3 / SEMQA | 95.8% | 39.7% | 可用于简洁展示保真与答对的区别 |
| SEMAeroSQuAD 单上下文 | Qwen3 / CHyD | 100% | 40.0% | 引文全部匹配原文，正确答案 EM 仍只有 40.0% |
| SEMAeroSQuAD 多上下文 | Qwen3 / SEMQA | 94.1% | 38.1% | 输入始终保留 gold，另加 4 个干扰片段 |
| SEMAeroSQuAD 多上下文 | Qwen3 / CHyD | 100% | 38.0% | 多干扰下 EFA 保持满分，不表示真实召回失败已解决 |

Overall EFA（四个主实验配置的简单均值，排除 SEMAeroSQuAD 多上下文）：Llama 的 SEMQA / CHyD 是 84.0% / 100%；Mistral 是 63.9% / 98.5%；Qwen 是 87.1% / 100%。不能将 Overall 当作按样本数加权的整库 pooled EFA。

这些表格值取自：[表 4](https://arxiv.org/html/2609.10046v1#S4.T4)。所有生成模型实验为两次独立运行的平均值；统一温度 0.7、top-p 0.9，few-shot 为 1–2 个。文中 1.000 是三位小数表格值，全文措辞宜用“接近 100%”。

### 延迟与质量（表 5）

| MESAQA 同一模型 | SEMQA 延迟 | CHyD 延迟 | 比值（按表值计算） |
|---|---:|---:|---:|
| Llama-3.1-8B | 1.592 秒 | 6.014 秒 | 3.78 倍 |
| Mistral-Nemo | 2.470 秒 | 6.583 秒 | 2.67 倍 |
| Qwen3-4B | 2.132 秒 | 6.414 秒 | 3.01 倍 |

建议简写“在 MESAQA 上，文中报告的单次生成延迟约从 1.6–2.5 秒增至 6.0–6.6 秒”。不能写“只增加一点延迟”或“性能几乎没损失”；也不要当作任何在线部署的吞吐、TTFT 或端到端延迟承诺。

MESAQA 的平均上下文长度 831.4 tokens，而 SEMAeroSQuAD 单上下文平均 166.3 tokens。多上下文 SEMAeroSQuAD 下，Qwen3 的 SEMQA / CHyD 延迟为 0.765 / 4.323 秒；后缀结构和抽取的成本应在真实上下文长度与引用次数下重测。

生成质量的差异没有统一方向。例如 Qwen3 的 Overall BERTScore-F1 为 SEMQA 0.715、CHyD 0.709；Llama 的 Overall ROUGE-L 为 0.447、0.445。可以写“生成质量整体仍有竞争力”，不可把自动指标理解为经过人工证明“流畅度完全没有下降”。

来源：[表 5](https://arxiv.org/html/2609.10046v1#S5.T5)、[第 5.2 节](https://arxiv.org/html/2609.10046v1#S5.SS2)。

## 实验外推边界

- 模型仅 Qwen3-4B-Instruct-2507、Llama-3.1-8B-Instruct、Mistral-Nemo-Instruct-2407；不能外推到所有 LLM 或任意 tokenizer。
- MedMCQA 2,816 题、MESAQA 2,999 题、QuoteSum 451 题、SEMAeroSQuAD 1,420 题；主要是给定 gold context 的受控实验。
- 只有 SEMAeroSQuAD 额外测试 gold + 4 distractors；没有“gold 完全未召回”的检索器端到端压力测试。
- SEMAeroSQuAD 来自 SQuAD 2.0 航空航天相关题目的筛选，保留抽取 gold，用 Gemini 2.5 生成包围 gold 的完整句。它不是来自真实、认证飞机维修手册的实战验证集；作者自己说这是任务测试集，不是新的 benchmark。
- §6 明说数据自动生成存在偏差，需要补充人工评估流畅度、全面性、正确性。
- EEC 触发仍取决于基础模型。`[S` 等合并 token 可能避开独立 `[` 触发，继续自由生成；模型也可能遗漏或延迟引用。论文把剩余 EFA 失败归因于此类 tokenization edge cases，未证明全部失败都已定位。
- 生成部分和“选哪段证据”的推理仍不受逐字约束保障。
- 有“无答案”提示不等于可靠拒答机制；表 7 只评估一个数据集的 answerable/unanswerable 分类。表中 F1 不能不加定义就改叫“拒答准确率”或“无答案召回率”。

来源：[表 1](https://arxiv.org/html/2609.10046v1#S2.T1)、[第 4.1 节](https://arxiv.org/html/2609.10046v1#S4.SS1)、[第 4.4 节](https://arxiv.org/html/2609.10046v1#S4.SS4)、[第 5.5 节](https://arxiv.org/html/2609.10046v1#S5.SS5)、[第 6 节](https://arxiv.org/html/2609.10046v1#S6)。

## 原论文内部值得避开的表述或错误

1. §5.1 写 Qwen3 + CHyD Overall EM 为 0.328；表 4 的 CHyD 是 0.326，0.328 是 SEMQA。以表为准；不复述这处文字数字。
2. §5.1 称相较 SEMQA 没有降低 extractive performance，与表 4 若干 EM/F1 下滑不完全一致。公众号应直接给具名数据集和模型，不沿用“全面无损”。
3. §5.3 写 SEMQA EFA “drops below 0.371”，表 4 最低是恰好 0.371；写 37.1% 或低于 40%。
4. 摘要、结论的“保障安全关键应用 / 合规”措辞比实验所证明的范围更大；应以第 6 节限定为“证据片段的逐字保真”，不能替整个部署做合规背书。
5. NEST 的 EFA 在许多配置本已很高，Qwen Overall 99.0%。文章不应暗示所有既有复制机制都经常伪造原文；其主要对照问题是复制片段未必是回答所需的证据，EM 常较低。

## 面向 RAG 工程师的可用判断（以下为编辑推断，不是论文实测结论）

1. 先把“回答得对”“引文抄得准”“引文真的支持结论”拆成三项验收，EFA 补的是第二项。只看相似度或给 citation 外观，容易把可读性误当可审计性。
2. 引文约束应置于生成的执行边界；单靠提示词“请逐字引用”没有相同保证。可将阈值、步骤、合同条款等需严格保真的文本设为抽取区，而把说明文字留在生成区。
3. CHyD 的具体实现要接触 logits 与 token 级约束；仅能调用普通文本输出接口的服务，不应宣称加一个提示词就实现了同等机制。
4. 若产品更适合工具调用，可让模型先选 source id 与字符 offset，再由代码回填原文，并验证边界与来源。该替代工程路径不是这篇论文所测试的 CHyD 实现，不能附会其指标。
5. 输出应保留文档身份、版本、原文位置，并独立检查是否回答问题、是否省略条件。因为连续片段中的数字即使抄对，去掉前提仍可能误导。
6. 上线测试优先覆盖触发 token 变体、引文开闭、中文及数字标点、长上下文、多片段引用、无答案、多个相似数值/条件等。论文的触发漏网和延迟结果直接说明这些边界有实际价值。

推荐文章主线：模型会给引文加外观，但逐字来源需要执行约束；解释 EEC 怎么把候选 token 限在连续原文内；用 37.1%→99.2% 说明增益，用 EFA=100% 而 EM=40.0% 说明保证的边界，最后讨论工程接入与延迟代价。
