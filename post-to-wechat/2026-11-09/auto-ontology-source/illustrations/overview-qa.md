# 整体架构图 QA

2026-11-09。对应源码 c447003f72a822301e927196a4ecb5b597c308d5。

- 确定性底图：`overview.svg`（960×1100），`overview.png`（1920×2200）。按 fireworks-tech-graph 结构抽取、Python list SVG、rsvg-convert 导出流程生成。
- 原生美化成图：`overview-final.png`（1172×1342），由 codex-image-gen 子 Codex 原生图片能力生成，非 SVG 重新着色。提示词 `prompts/overview.md`。
- 原生来源文件：`/Users/yjcjour/.codex/generated_images/01a1bd88-bc20-7b70-9842-0d65134560f4/exec-70b0d0e8-8a6f-465f-93be-e0a4a0b1f2cf.png`。
- 已实际查看成图与 390×447 缩放预览 `/tmp/auto-ontology-overview-mobile.png`。六组主标题、方向和结论可读；次级技术标签作为补充。
- 结构通过：业务数据源和模型服务均在系统边界外；编译、共享 Postgres+pgvector、问答和访问/校准在内；写入、检索、提问、校准和回源查询方向正确。回源线绕过组件，无交叉合流。
- 权限与证据界限：MCP 明示只读；人工维护定义与模型辅助分开。图是职责概览，模型辅助连线不是语义正确性证明。校准箭头表示 Web/API 人工维护，不扩大 MCP 写权限。
- 视觉通过：奶油纸底、深蓝手绘线、淡彩知识卡；数据库、编译齿轮、语义卡、问答终端、人工笔触提供语义，字无乱码/遮挡。
- 底图概览证据：ingestion_service/__main__.py:51-93；semantic/compile.py:33-105；semantic/visit_enter.py:753-911；semantic/embed.py:37-84；README 组件描述与 AGENTS MCP 只读入口约定。问答细节由相应正文与分图展开。
