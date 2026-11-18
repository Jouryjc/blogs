# 局部图验收

分析源码固定提交 c447003f72a822301e927196a4ecb5b597c308d5。

## 结构底图

- `semantic-map-base.svg/png`：业务概念（Term）、金额列映射（ColumnAttribute）、经发票关联获取日期、SQL 计算口径四个主模块。副标题明确“教学示意：假设按发票明细金额统计收入”。金额为 extendedprice，日期为发票的 invoicedate；未画成同一物理表字段。SUM(extendedprice) 是假设口径，不代表自动生成/认证事实。依据 term_extractor.py、deterministic.py、semantic_fk.py，以及 README 的字段示例。
- `query-flow-base.svg/png`：实体检索→候选及关联路径准备→模型生成 SQL→静态检查与执行→返回答案和 SQL；回路为有限修复。底部显式保留“查询前数据库预探测：可选，默认关闭”和“检查不等于结果保证”。是源码主链路简化图，不包括预测、失败输出等全部条件分支。依据 candidates_retrieval.py、candidates_preparation.py、sql_from_semantic.py、text_to_sql_graph.py、db_probe/config.py。
- 两个 SVG 经 XML 解析并由 rsvg-convert 导出 1920×2080 PNG，已目视检查基本布局、箭头方向和文字。
- 原生美化通过 codex-image-gen 脚本启动；提示词记录于 prompts/。结构底图不能当作美化成品交付。

## 原生美化采用图

- 采用 `semantic-map-final.png`、`query-flow-final.png`，均为 1254×1254 原生生成 PNG；由子进程返回成功，并保存到本地产物目录。
- 独立逐图目视验收已完成：中文标签无误，extendedprice / invoicedate / SUM(extendedprice) 字符完整；日期明确归属关联发票，教学副标题完整；概念、位置、关系、口径四块没有混为同一个数据库对象。
- 查询图五步主箭头从 1 到 5，虚线由检查阶段回到生成阶段，旁注明“有限修复”；“查询前数据库预探测：可选，默认关闭”“检查不等于结果保证”均完整。
- 原生版本增加表格、关联、终端、放大镜等有语义图标，保留奶油纸底、深蓝轮廓与淡彩卡片，不是仅重着色的底图；未发现文字遮挡、反箭头或虚构模块。
- 采用图与生成图逐字节复制；正文最终手机排版由主任务统一截图验收。
