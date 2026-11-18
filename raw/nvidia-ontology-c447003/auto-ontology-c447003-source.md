---
title: "NVIDIA Auto Ontology 源码证据（c447003）"
source: "https://github.com/NVIDIA/auto-ontology/tree/c447003f72a822301e927196a4ecb5b597c308d5"
created_at: "2026-11-09"
tags:
  - type/source
  - topic/knowledge-base
  - topic/agent-design
  - topic/context-engineering
---

# NVIDIA Auto Ontology 源码证据（c447003）

此文件为首次采集时建立的源码分析记录。固定提交 c447003f72a822301e927196a4ecb5b597c308d5。未运行完整系统或复现基准。`upstream-readme.txt` 保留上游 README 原文，`source-c447003.tar.gz` 保留相关源码目录快照。

补充官方资料核验：
- https://catalog.ngc.nvidia.com/orgs/nvidia/-/containers/auto-ontology/1.2.0 （官方容器定位：后端 REST API 消费语义层；页面显示 2026-11-06 更新）
- https://nvidia.github.io/auto-ontology/ （官方 API 参考）

正文机制以固定源码为准，官方介绍用于定位，不当成本次执行证据。

# Auto-Ontology：编译与关系推断源码证据

分析日期：2026-11-09。源码快照：`NVIDIA/auto-ontology@c447003f72a822301e927196a4ecb5b597c308d5`。工作副本 `/tmp/auto-ontology-20261109`。以下均为静态阅读，未启动数据库、未调用模型、未运行基准；教学例另行标注。

## 先纠正题目方向

该仓库当前的主要输入是**关系数据库的元数据与有限数据样本**，输出是供 NL-to-SQL / Agent 使用的业务语义层。不是把任意文档抽成实体并聚类成类型的通用知识图谱工具。README 的 Generate → Certify → Answer 是导航；实际 Generate 主链路如下。

## 全局调用链与职责

1. `auto_ontology/ingestion_service/__main__.py:51-93`：FastAPI lifespan 检查 catalog schema 版本，启动 `DataScheduler`；`SemanticScheduler(depends_on=data_scheduler)` 只在设置开启时启动，首次运行等待 ingestion 第一轮结束。两条后台工作独立，并非每个聊天请求都重做本体。
2. `auto_ontology/catalog/extract.py:80-118`：connector 读取 tables、columns、views、queries、PK、FK；应用表过滤，检查列覆盖完整性，再标准化为 metadata dictionary。
3. `auto_ontology/catalog/ingest.py:28-56`：`extract_tabular_db_data` → `populate_tabular_data` → 返回 tables/columns DataFrame。
4. `auto_ontology/ingestion_service/ingest.py:82-164`：`run_ingest` 先写 catalog；按配置检测 PII；构造 catalog embedding rows，分块请求 embedding，并到达一块写一块至 pgvector。第一次确有 embedding 结果才 reset 对应 data VDB，避免坏模型配置直接清空上一轮结果。但这不是整体事务/全量恢复保证。
5. `auto_ontology/semantic/compile.py:33-105`：编译入口 `run_semantic_compilation` → `compile_semantic_layer` → `resolve_semantic_fks` → `suggest_sql_attributes` → `build_bridge_tables_sql_attributes`。LLM 调用并发上限默认 6（环境可调），并非不可变产品保证。
6. `auto_ontology/semantic/pipeline.py:126-239`：找尚无 Term 的表，按数据库/schema/table 的规范顺序排序，3 个 worker 并行提取；提交顺序单独串行化。昂贵模型工作并行，同名 Term 归属由固定提交顺序决定。只处理无 Term 的表，不能写成每轮全量重新发现所有定义。

## 语义层的最小对象：含义、映射、关系、可复用计算

- `Term`：业务对象名和描述，例如 Customer / Invoice Line；默认强烈偏好一表一 Term，真正 junction 才考虑第二个；不从此路径生成 IS_A / PART_OF / ROLE 分类树。`semantic/term_extractor.py:33-51`。
- `ColumnAttribute`：一个真实非 FK 列对应一个属性候选，保留 source_column 和 datatype。模型可给易读名字，不能凭空扩大可用列集合。`semantic/deterministic.py:218-278`。
- `SqlAttribute`：有名称和描述的 SQL 片段/SELECT，用于可复用计算、过滤或 join pattern，不等同于一条物理列。`server/sql_attributes/service.py:214-295` 创建时做 SQL/schema 解析验证，持久化关联，再 embedding；这一步不自动把它认证成正确业务口径。
- `SEMANTIC_FK`：从某真实列指向目标 ColumnAttribute；该属性又对应目标真实列，因此能把语义对象连回真实 JOIN 键。`dal/attributes.py:529-553`。
- 这些“图”关系存在 PostgreSQL 的实体表和关联表中，不要求另设 Neo4j。`dal/attributes.py` 和 `dal/terms.py` 的 SQLAlchemy 读写可直接证实；semantic VDB 由 `PostgresVDB` 实现，见 `semantic/embed.py:13-18,37-84`。

## 每张表怎样生成语义定义

`semantic/visit_enter.py:753-911` 是单表主线：

1. 从 live connector 做 column profiling（没有 connector 或失败时可继续，但证据减少）。
2. `suggest_potential_foreign_keys` 结合已声明 FK 和模型候选识别关系列。
3. 把 FK 列排除后为其他列建立 `ColumnAttributeSpec`。
4. `extract_term` 让模型命名 Term、给属性显示名并分派列。
5. 确定性清洗后，写 Term 与列属性映射，最后 embedding。

模型输出的约束是关键：`term_extractor.py:134-200` 丢弃不存在的 source_column、重复分派与不合法名称；未分派列补入第一个 Term；没有有效 Term 时用表名回退（`:109-131`）。同义词只要求从描述里明确写出的别名提取，不允许自由猜测（`:66-78,203-217`）。这些限制缩小了幻觉空间，但不能验证描述或命名的业务正确性。

### 采样可解释到什么程度

`visit_enter.py:52-74,406-528`：实际运行 `SELECT * ... LIMIT 1000`，对非空样本计算是否全部不同和常见值。不是随机抽样，更不是全表唯一性证明。常见值默认取 5 个；部分低基数文本列额外做 DISTINCT 探测，设置可关闭 DISTINCT，基础 1000 行采样仍执行。日期/uuid 和长值的持久化还有过滤，不应宣传“完整记录所有数据值”。

教学例（未运行）：列名 `status` 只告诉模型这是状态；采样看到 `paid / refunded / cancelled` 才能补充具体语义。若前 1000 行全是 `paid`，仍可能漏掉后面的罕见状态；代码额外 DISTINCT 探测正是在补这一类缺口。

## JOIN 候选怎样找，怎样检验

### 第一段：先判断哪些列可能引用别的实体

`semantic/fk_suggester.py:117-230`：已声明 PK/FK 和被其他 FK 指向的列不作为普通候选；LLM 看列名、类型、描述、样本、样本唯一性。返回值只保留输入候选里的真列名。另有 non-unique UUID 的补充启发式。这是候选判断，不是引用完整性约束。

### 第二段：为关系列找目标

`semantic/semantic_fk.py:158-283`：先找没有 ColumnAttribute、也没有 SEMANTIC_FK 的真实列（DAL 查询 `dal/attributes.py:447-517`）。有已声明 FK 且目标存在 ColumnAttribute 时直接连接；同表自引用在这条 semantic-FK 路径中被跳过。

无可用显式映射时，`semantic_fk.py:466-528` 的**实际代码**为：

- 以列名 + 描述 + 样本检索 top 3；再仅以列名检索 top 3；合并去重，最多 6 个候选。
- 过滤同一个 database、`ColumnAttribute`、`is_unique=True`；排除源表自身。这里的 uniqueness 来自样本，不是全表证明。
- 让 LLM 在已给 ID 里选择或弃权。未知 ID 会被拒绝（`:655-710`）。
- **只有 LLM 弃权时**才执行样本 SQL 兜底；仅探测与源列同名的候选，要求源列的已存样本都出现在目标列中；若多个匹配，取向量距离更小者（`:531-596`）。不能写成“每一个 LLM 选择都会通过完整样本校验”。

注意源码顶端注释 `:17-23` 仍写 top-5，已与实现不符。文章必须采用实际两路 top-3。

### 第三段：落库和排除明显不成立的边

- `dal/attributes.py:520-553` 写入前再次核对两端属于同一个数据库；这比仅依赖 vector filter 更稳妥，但不是跨数据库语义融合。
- `semantic_fk.py:91-155` resolve 后跑 `prune_disjoint_semantic_fks`。它查源列有无非空值、与目标是否至少有一个相同值，**仅删掉无任何交集或空源列的关系**。查询异常时跳过检查。它不计算完整覆盖率，不证明一对一/一对多，也不证明业务关系正确。
- `semantic_fk.py:286-405` 对同一表对多种角色（例如 created_by / approved_by）选择一个默认 join role；有 LLM 选择与确定性回退。默认不意味着用户问题一定要这个角色。

教学例（未运行）：`orders.customer_id` 看起来应连 `customers.id`，显式 FK 是最直接证据。没有 FK 时，名字/描述帮助召回候选，已出现的 ID 帮助排除部分错误目标。`employees.id` 恰好也含 1、2、3，数值相交仍不能把“买家”证明成“员工”；必须保留关系语义审校。

## 两个容易被宣传写法抹掉的细节

### 同名 Term 没有自动跨库归一

`dal/terms.py:417-505` 的 `upsert_table_term` 以表为所有者。另一个表已有 Customer 时，会尝试 `Customer (database.schema.table)`，再退到 ID 限定名。`pipeline.py:116-147` 的顺序正为决定谁先占用未限定名。因此不能把 README “reconcile definitions”扩写成“自动证明两个系统的客户就是同一个概念”。当前可证实的是避免同名合并污染，保留可追溯映射。

### SQL 使用频率排序目前不生效

`semantic/sql_attribute_suggester.py:69-118` 明确将 `_usage_score` 固定返回 `0.0`，保留已知旧行为。注释解释历史 writer 使用 `count_8_2026`，旧 scorer 期望 `count_monthly_YYYY_MM`，所有表达式曾一直同分。不能复述该模块顶部“按近 3 个月频率排名”而忽略执行代码。`semantic/tests/test_usage_score.py:44-85` 明确测试恒零和全部同分；这里只阅读，未执行测试。

历史 SQL 仍会被解析：`sql_attribute_suggester.py:130-227` 用 sqlglot 提取过滤、聚合、函数、CASE 等表达式，排除纯列引用和纯 FK 等值；再由模型建议命名 SQL 属性。结论应是“从历史查询提出可复用计算候选”，不是“自动挑出团队最可靠的指标口径”。

## bridge table 是为了补上图里不显眼的路

`dal/datasources.py:1223-1236` 仅纯 FK bridge 满足至少两列、每列都解析到目标、没有列属性且尚未建 bridge SQL 属性。`semantic/bridge_tables.py:151-213,216-272` 让 LLM 用已给 FK pairs 构造结构性 SELECT JOIN，不添加字面业务过滤，挂在目标 Term 上；需要时 reranker 选所属 Term。不会给该纯 bridge 另建 Term。

教学例（未运行）：`student` 和 `course` 之间的 `enrollment(student_id, course_id)` 本身未必值得成为业务概念，却是“某学生选了哪些课”的必经路线；保存 join pattern 的意义是让检索不会跳过中间表。

较宽且有 payload 的 junction 另有入口：`visit_enter.py:825-838` 要求模型判断 + 至少两种 FK role，才标记 junction。不能把所有含两个外键的业务表都叫中间表。

## 推荐正文主张和讲解顺序

主张：Agent 问数要把“业务含义如何映射到真实数据、如何连接、如何计算”做成可检查的外部定义；Auto-Ontology 的机制是先编译这些定义，再供问答检索使用，并保留人工修订与认证空间。

建议：先一个“营收该 SUM 哪列、退款算不算、客户怎么连”的教学问题 → 总览 → Term/ColumnAttribute/SqlAttribute/relationship 的具体映射 → 编译的模型/代码分工 → JOIN 证据链 → 问答主线（交由另一组证据）→ 限制和起步验证。

可复用工程检查：先选一个业务域，核对 3 个常见指标定义、2 条关键 join path、1 个无法回答的问题；检查 source mapping、粒度/重复计数、过滤口径和结果核对。该建议是编辑推导，不是项目自带评测或已复现实验。


---

# Auto-Ontology 核心算法审计

分析版本：`c447003f72a822301e927196a4ecb5b597c308d5`。本记录基于静态源码和测试阅读；未运行模型、数据库或端到端评测。所有行号相对于该提交，仓库根：`https://github.com/NVIDIA/auto-ontology/blob/c447003f72a822301e927196a4ecb5b597c308d5/`。

## 最适合文章的主判断

Auto-Ontology 在关系数据库上先编译业务含义与物理位置的对应关系，再让问答链路检索这些关系、补齐连接路径、生成 SQL。它不是拿文档抽实体类型的通用本体发现器，也不是形式化推理证明系统。

## 1. 名词怎样落到实际列

- `semantic/term_extractor.py:33-51`：提示词强烈偏好每表一个 Term，候选列都归入某一 Term，明确不生成 IS_A/PART_OF/ROLE。例外是可提第二个 Term 的真实 junction；不是无限层级概念归并。
- `semantic/deterministic.py:218-278`：排除已声明和推测 FK 列，其他列一对一形成 ColumnAttribute 候选。LLM 可补列描述，但物理 source_column 来自已有 schema。
- `semantic/term_extractor.py:134-200`：输出净化以真实候选列为白名单，忽略不存在列、重复分配；未分配列归第一 Term。这是对模型输出结构的约束，不是对业务定义正确性的证明。
- `semantic/term_extractor.py:220-260`：最多前 40 个列候选进入命名 prompt；剩余未分配候选仍由净化阶段归入第一 Term。不能夸大成每列都被 LLM 完整理解。
- `semantic/term_extractor.py:66-78,203-217`：别名提示词要求从表描述中抽显式别名，不应表述为自动发现所有行业同义词。
- `semantic/embed.py:206-288`：嵌入文本是 Term/ColumnAttribute 的名字、描述、归属、样本等；metadata 保留 catalog ID、数据库、表、source_column、is_unique 等。向量负责找相近语义，ID/映射负责回到可执行位置。

## 2. 外键关系如何发现

先识别哪些列像 FK，再决定 FK 指向哪里；这两个步骤不要混写。

- `semantic/fk_suggester.py:117-233`：排除显式主键、显式 FK、被其他声明 FK 引用的目标列，LLM 提供潜在 FK 及 junction 粒度判断。结果还受真实列名白名单约束。重复 UUID 且非推定主键有确定性补充规则；重复普通字符串本身不等于 FK。
- `semantic/visit_enter.py:413-451,461-503`：列 profiling 读 `SELECT * ... LIMIT 1000`，对非空样本计算唯一性与 top-5 常见值。样本唯一不等于全表唯一，也不等于已声明主键。部分低基数文本列可追加 DISTINCT 扫描；开关只关闭后者，不会取消前面 1000 行采样。
- `semantic/semantic_fk.py:182-219`：已声明外键有快速路径，查目标列的 ColumnAttribute 直接连语义边；拒绝同表自引用。目标没有属性等情况进入推断。
- `semantic/semantic_fk.py:466-528`：实际是“列名+描述+样本”与“仅列名”两路检索各 top-3，去重最多 6 个。过滤为相同数据库的 `ColumnAttribute`、`is_unique: True`，并排除本表。文件顶部写 top-5 属陈旧注释，正文以实现为准。
- `semantic/semantic_fk.py:659-710`：LLM 只能从候选 ID 中选一个，unknown ID 被拒；无把握或失败返回 None。
- `semantic/semantic_fk.py:531-596`：只有 LLM 没选出结果，才对同名物理列候选做样本 SQL 探测，要求 FK 已存样本全部包含于目标列；多候选都满足则按向量距离择优。不是对全部数据做引用完整性校验。
- `semantic/semantic_fk.py:91-155`：建边之后做 overlap prune，只删除完全无交集或全空源列；有一项交集就可能保留，低覆盖率不会自动删除。读失败跳过该项。
- `semantic/semantic_fk.py:286-413`：同源表多列指向同目标属性时选一条默认 join。LLM 无法选择就按源列名、ID 做稳定回退；可重复不等于业务角色一定正确。
- `dal/attributes.py:520-554`：写语义边时再核对源列、目标属性属同一数据库；不能描述为透明跨库联邦 JOIN。

## 3. 向量、图与 LLM 各自负责什么

- `utils/retriever.py:43-75`：普通 Retriever 是 query embedding + pgvector kNN，没有通用必经 rerank 步骤。
- `semantic/bridge_tables.py:100-148`：明确使用 reranker 的机制之一是为桥表生成的 SqlAttribute 在多个目标 Term 中选择归属。单候选直接选；失败回退第一 Term。不要把 README 的模型角色表画成所有查询依次“embedding→rerank→LLM”。
- `retrieval/text_to_sql/agents/candidates_retrieval.py:456-731`：每个抽取实体取 2 个 ColumnAttribute 候选；整问句取 3 个 SQLAttribute、存在时取 3 个 CustomAnalysis；有 evidence 时另取 3 个列属性；subject 取 1 个 Term。随后去重。SQL/custom 候选做 LLM 意图过滤。文件头称每实体列候选都做 LLM 过滤，但 execute 当前没有调用 `_llm_filter`，不能照抄头注释。
- 同文件 `135-179,594-713`：未指定库时，优先选择覆盖实体最多的一个数据库，再按 hit 数、距离、名字稳定破同分，并丢弃其他库候选，在选中库补查漏掉的实体。
- `dal/attributes.py:756-855,1037-1103`：把语义 FK 转成表级邻接关系，边携带真实源/目标列，用 BFS 找最短路径。FK→所属表方向可走，反向要求目标列是目标表声明 PK。只取 use_in_join_paths 的边、同库路径。当前 max_hops=(30+2)//4=8。不要照旧注释说“只单向走”；实际满足 PK 条件可反向。
- `retrieval/text_to_sql/agents/candidates_preparation.py:33-39,376-460,683-712`：准备阶段补路径、关联表；筛选之后还恢复已见候选中连接保留表所需的 bridge 及精确 join keys。桥表不是多余噪声，缺桥会让 SQL 在两张貌似相关表之间猜连接列。
- `retrieval/text_to_sql/agents/sql_from_semantic.py:90-149`：LLM 用准备后的属性、表、关系等上下文生成 SQL；图本身不负责自然语言理解或全部查询规划。

## 4. 验证机制与必须保留的边界

- `retrieval/text_to_sql/db_probe/config.py:33-69` 及 `.env.example:125-136`：执行前 literal、JSONB、join path 预探测都是 opt-in，默认关闭。另有 `validate_sql_values` 请求开关，`main.py:230` 默认 False。不要声称每次 SQL 都经完整数据库预探测。
- `retrieval/text_to_sql/agents/combined_precheck.py:102-135`：如启用，合并多类问题供一次重建；join 不过时本轮跳过依赖 join 的 JSONB 检查，literal 可独立检查。
- `retrieval/text_to_sql/db_probe/join_path_check.py:101-144`：实现检查 JOIN ON 和 WHERE 中裸列等式（含相关子查询），不只文件头所称 JOIN ON。同表、无法消歧、列不参与 FK 图等情况跳过（246-274）。
- 同文件 `157-204,278-466`：对图不一致或图没覆盖的 join，可探测 distinct 值重叠；阈值 0.2，达到就保留。这是宽松启发式，不是关系正确的证明。无路径/无 hub 末尾会返回 unverified（468-475）；函数文档称无探测不判错，和此实现存在差异，正文避免依赖该注释作保证。
- `retrieval/text_to_sql/agents/join_path_check.py:102-177`：部分错误列可直接补换，部分 bridge 可直接补并跑静态检查，其余给 LLM 重建。代码也承认路径合法仍可能多对多扇出（125-133），不能说“找到路径即正确聚合”。
- `retrieval/text_to_sql/text_to_sql_graph.py:82,105-118,131-158`：硬 SQL 重建上限 7；软检查超过 INTENT_VALIDATION_SKIPPED_AFTER（定义值 5）会跳过。是有限修复策略，不是永久硬闸。
- 本次没有复现 README 的 WWI 数值或 BIRD 分数，不能写“小余实测提升”。

## 5. 已读测试及其证据强度

这些是测试代码阅读，未执行。多为 mock 单元测试，只说明意图与受检行为，不替代真实模型/真实数据库性能验证。

- `semantic/tests/test_term_extractor.py:18-53`：display name 落回真实列、遗漏列仍保留。
- `semantic/tests/test_fk_suggester.py:106-190`：重复 UUID 补 FK、唯一 UUID 不自动补、无 profiling 不补、重复 UUID 不接受成推定 PK。
- `semantic/tests/test_semantic_fk.py:62-136`：排除自身表、LLM abstain 后走样本回退。
- 同文件 `190-288`：全部样本匹配才接受、部分匹配拒绝、多个匹配择最小距离、探测失败继续、无样本/无 connector/不同列名跳过。
- 同文件 `383-478`：默认 join 选择及非法 LLM 输出时确定性回退。
- 同文件 `500-527`：完全不相交和全空源列剪枝。

## 可用于正文的合成教学例

1. **样本筛选（合成，非项目实测）**：未声明 FK 列 `tags.id` 样本为 `{72,35}`。同名候选 A 目标只有 `72`，候选 B 有 `72,35`，模型没有选出候选时回退探测会排除 A、保留 B。若未来行出现 `999`，此前样本验证并不保证它也存在于 B。真实单测恰使用 72/35，若引用测试必须写“单元测试中的模拟样本”。
2. **聚合粒度（纯教学反例）**：某客户有 2 张发票（100、200 元）和 3 条联系记录，沿客户相连会产生 6 行，直接 SUM 发票金额得 900 而不是 300。图中每条外键都可能正确，仍须检查业务粒度和 SQL 聚合方式。这是关系模型的合成反例，不是声称仓库出现了该错误，也不应描述为其能自动完全解决。

建议正文优先用第二例解释“SQL 能执行、路径能连通，仍不等于数字正确”，把第一个样本过程放进关系推断段，保持简短。


---

# 在线问答源码证据

分析日期：2026-11-09。仓库：NVIDIA/auto-ontology。固定提交：`c447003f72a822301e927196a4ecb5b597c308d5`。本记录基于静态源码交叉阅读，没有启动完整服务、连接数据库或复现准确率基准。以下路径均相对该仓库根目录，链接可使用 `https://github.com/NVIDIA/auto-ontology/blob/c447003f72a822301e927196a4ecb5b597c308d5/<path>#L<line>`。

## 可以进入正文的主结论

Auto Ontology 的在线主线是：**先从语义层找到业务词对应的列和公式，再补齐表之间的连接路径，把这些上下文交给 LLM 写 SQL，随后用代码检查、模型检查和真实数据库反馈做有限次修复。** 它把“业务词是什么意思、数据在哪、表怎么连”的知识提前存起来并在提问时调取，但最终 SQL 仍由 LLM 合成，不是消除了模型不确定性的确定性编译器。

前端 Chat 和 MCP 的 `ask_question` 最终复用同一条 Text-to-SQL 主流程。源文件里还有面向交互澄清与评测的 `retrieval/interactive/` 协调器，不能仅因该目录存在，就画成所有 Web Chat 请求的必经节点。

## 1. 入口与编排

- `mcp/auto_ontology_mcp/chat.py:149-204`：注册 `ask_question`，把 question、可选 conversation_id、独立 evidence 字段发送到公开网关的 `POST /api/chat/completions`，读取 SSE 事件。它没有在内部先调用 `check_answerable`。
- `auto_ontology/server/chat/worker.py:174-200`：先解析追问，加载 custom prompts；把数据层 retriever、语义层 retriever、connectors、问题和 evidence 注入 `agent_payload`，调用 `stream_agent_response`。
- `auto_ontology/retrieval/text_to_sql/text_to_sql_graph.py:329-463`：用 LangGraph `StateGraph(AgentState)` 装配一组固定职责的节点。不是让一个模型随意发明全部工作步骤。
- 同文件 `465-533`：主线为 intent → extraction → retrieval → preparation →（有 evidence 时 refinement）→ SQL generation。元数据问题分流到 InformationAgent；预测分支只有配置 Kumo 服务后才加入图，见 `183-199`、`478-513`。
- `auto_ontology/retrieval/text_to_sql/main.py:421-535`：流式返回节点开始/结束、将执行的 SQL、最终结果等事件。代码里的 thoughts 是显式记录的步骤解释，不能称作模型完整内部思维。

## 2. 检索拿到的是可映射到表列的语义对象

- `auto_ontology/retrieval/text_to_sql/agents/candidates_retrieval.py:456-581`：完整问题检索 SQL attributes（top 3），有 custom analysis 时也检索这类对象（top 3）；每个抽取实体检索 ColumnAttribute（top 2）；问题主体再检索 Term（top 1）；有 evidence 还会用 evidence 补列属性召回。
- 同文件 `684-698`：当前 execute 对 SQL attributes / custom analyses 做 LLM 意图过滤后去重；纯桥表 SQL attributes 有跳过意图过滤的分支。文件头和 `200-243` 仍保留列候选 LLM 过滤 helper，但当前 execute 没调用它，不能写成每实体列候选都被模型精筛。
- `auto_ontology/utils/retriever.py:43-75`：查询文本做 embedding，然后 pgvector kNN。这里本身没有 reranker；正文不能根据 README 的“有 reranking 模型”就画成每次语义检索后必经 rerank。
- `auto_ontology/retrieval/data_access/semantic_search.py:304-347`：按 label/database 等元数据筛选并整理召回结果。

解释方式：用户问“收入”，系统需要找到的不只是一个含“收入”二字的段落，而是能指到具体列、所属表、SQL 表达式的对象。向量检索负责找近似含义，实体关系负责把含义落回数据库。

## 3. 连接路径为什么有用：被选中的列未必就是 JOIN 列

- `auto_ontology/retrieval/text_to_sql/agents/candidates_preparation.py:326-415`：从列属性取回物理表列上下文，LLM 识别 anchor attribute，然后为 anchor 到其余候选构建 join paths。
- `auto_ontology/dal/attributes.py:280-397`：属性可以被多列引用，获取上下文时优先其 `HAS_ATTRIBUTE` 所属列，而不是任意引用该属性的 FK 列。这避免把“产品名称”误定位到一张只保存 product_id 的订单表。
- `auto_ontology/dal/attributes.py:792-855`：实际算法是在表级邻接图做 BFS，边保留真实的 FK/owner 列对。FK→owner 可走；反向 owner→FK 只在 owner 列是表声明主键时加入。不要照抄某些旧注释把它称为绝对 forward-only。
- `auto_ontology/dal/attributes.py:1037-1103`：两个输入列用来确定起止表，不要求就是 join columns。返回每一跳的真实表和列。跨数据库直接拒绝路径（1057-1063）；这不是任意跨数据源联邦 JOIN。
- `auto_ontology/retrieval/text_to_sql/agents/candidates_preparation.py:612-712`：还会处理表补全、桥表等，不能把系统画成只有一次向量召回、完全不扩展上下文。

适合正文的合成例子（须明确“假设”）：用户要按地区看收入，召回的是 `invoice_lines.extended_price` 和 `regions.region_name`。这两列不能直接相等连接；要找出的可能是 `invoice_lines.invoice_id → invoices.id → customers.id → regions.id` 所在的多段表关系。图里若写精确字段，须自拟一套自洽 schema，不把它冒充仓库自带数据库的实际 schema。

## 4. SQL 的生成和验证是两种不同机制

- `auto_ontology/retrieval/text_to_sql/agents/sql_from_semantic.py:144-171`：取得 anchor、join paths、表 schema、SQL attributes、同义词等。
- 同文件 `207-312`：将这些内容组织成模型提示上下文。`243-261` 明确把 SQL attributes 的 expression/full query 作为 guidance。
- 同文件 `354-380`：调用 `safe_invoke_with_structured_output(llm, messages, SQLGenerationModel)` 生成 SQL。因此“模板和图谱让 SQL 完全确定”超出了实现证据。
- `auto_ontology/retrieval/text_to_sql/agents/sql_parse_validation.py:787-958`：先确定性校验，包含混合大小写标识符处理、SQL 解析与 schema 对应、占位假 SQL、无意义或不安全聚合检查；再调 LLM 检查 intent。
- 同文件 `960-983`：解析 SQL，提取实际表/列 ID；不认识任何目录表就拒绝。
- 同文件 `985-1128`：意图检查关注 JOIN、聚合、投影和 evidence；但 LLM 调用异常会放行静态有效 SQL（1072-1078），返回 None 也会放行（1090-1099）。这里是降低错误风险，不是形式化证明业务答案正确。

## 5. 修复来自真实失败信号，但检查不全是强制项

- `auto_ontology/retrieval/text_to_sql/text_to_sql_graph.py:546-610`：校验失败或执行失败 → reconstruct → 重新校验；执行成功后检查空结果再生成回答。
- `auto_ontology/retrieval/text_to_sql/agents/sql_execution.py:227-318`：真实运行 SQL，保留结果；可修错误进入重写，基础设施错误（例如数据库无法连接）直接止损，不靠改 SQL 盲重试。
- `auto_ontology/retrieval/text_to_sql/agents/sql_reconstruction.py:565-667`：保留错误与过去 SQL；必要时判断是否缺表并重新发现表；累积失败 SQL 和错误反馈给下一轮。
- `auto_ontology/retrieval/text_to_sql/agents/empty_result_value_repair.py:86-146`：非空结果不触发该 probe；空结果时对实际值做检查，例如拼写/大小写/数值尺度不符。无诊断的空结果最多做一次再推导，仍空可以返回。
- `auto_ontology/retrieval/text_to_sql/db_probe/config.py:33-69`：提前检查分类值、JSONB 路径和 JOIN 路径都是环境开关控制，函数默认关闭。不要写成“每个请求在执行前都验证过滤值和 JOIN”。
- `auto_ontology/retrieval/text_to_sql/text_to_sql_graph.py:87-161`：单轮 reconstruction 有上限 7；部分 soft checks 在失败次数超过阈值 5 后不再阻塞。
- `auto_ontology/retrieval/text_to_sql/main.py:72,266-340`：还允许最多两轮完整流水线尝试；最后可能返回最近一次“静态有效但被意图检查拒绝”的 SQL。这是恢复策略，不代表返回 SQL 已经通过全部检查，更不保证已经执行成功。

建议正文用“有限次校验与修复”概括。若放具体次数，必须同时注明七次是单轮重写上限，不能声称整次请求最多七次模型调用。

## 6. check_answerable 是覆盖度预检，不是答案正确率

- `mcp/auto_ontology_mcp/tools.py:123-132`：该工具绑定 `/api/question-entity-coverage`，说明为 cheap pre-flight。
- `auto_ontology/retrieval/entity_coverage/graph.py:26-46`：独立图：实体抽取 → 候选检索 → coverage grade，没有 SQL 生成与执行。
- `auto_ontology/retrieval/entity_coverage/agents/coverage.py:24-66,172-205`：对召回按距离阈值过滤，然后计算 `被列属性候选覆盖的实体数 / 抽取实体总数`。SQL attributes/custom analyses 也列入返回候选，但分数本身在 `190` 行只使用 `col_hits`。
- `mcp/auto_ontology_mcp/chat.py:159-163`：工具描述建议“不确定是否在范围内时”先调用；实际 ask_question 函数不强制调用。

合成教学例：抽到“收入”“地区”“广告支出”三个实体，假设列属性候选仅覆盖前两个，则 coverage≈2/3。这不等于“有 67% 概率答对”，也不能据此计算广告投入产出比。

## 7. 人工认证有实现，但不等于 certified-only 查询闸门

- `auto_ontology/dal/terms.py:156-234`：term badge 按名称、描述、列属性、SQL 属性认证情况聚合为 certified/partial/pending。
- `auto_ontology/server/terms/service.py:91-142`：可更新列属性认证；仅认证 flag 改动不重算 embedding。名称、描述、样本等内容改变才触发重建向量内容。
- `auto_ontology/dal/sql_attributes.py:566-595`：在线取 SQL attributes 的查询只按候选 ID 和存在 SQL 过滤，没有 `certified=true` 条件，也没有将 certified 字段投射到该生成上下文。
- `candidates_retrieval.py`、`candidates_preparation.py`、`sql_from_semantic.py` 整个实际问答实现没有 certified 过滤分支。

可写：人审核并修订术语与计算口径，能改善后续检索和生成的依据；认证状态帮助管理。不可写：只有认证内容可用于回答、认证自动让结果正确、修改一次必然完成全组织语义一致性。

## 8. 适合画的在线机制图

图题建议：“问一句收入，先补齐计算依据”。主链最多五组：

1. 问题：业务词与限制条件；
2. 召回语义：业务词 → 列属性 / SQL 公式；
3. 补齐关系：找锚列、连接路径、相关表；
4. 生成与校验：LLM 生成，代码 + 意图检查；
5. 数据库执行：结果 → 答案 / SQL / 步骤。

执行错误或空结果修复用一条回到生成的反馈箭头，标“有限次修复”。预检 `check_answerable` 可放旁支，标“可选预检：看覆盖度”，避免主图表示必经。人工管理放总体架构图的语义层旁，标“编辑 / 认证”，不能画成每次 SQL 的人工审批。

## 9. 对 README 宣称的写作边界

README 中的业务能力、示例结果和 benchmark 指针可作导航，不应据此声称本次复现实测。GitHub About 的 deterministic query generation 与实际 LLM 合成路径需区分：本次文章应按源码讲确定性的查图、SQL 解析等环节，不把整条 SQL 生成说成确定性。

可以说“把业务知识从一次问答的临时猜测，变成可维护、可检索的语义依据”。不应说“消灭幻觉”“让任意数据库都能正确问答”“全量数据都变成知识图谱”“跨库直接自动联邦执行”。
