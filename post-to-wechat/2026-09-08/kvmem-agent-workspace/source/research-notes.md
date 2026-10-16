---
title: "KVMem 独立事实核对"
tags:
  - type/source
  - topic/agent-memory
  - topic/context-engineering
  - topic/prompt-caching
  - topic/agent-runtime
moc:
  - "[[agent-memory]]"
  - "[[context-engineering]]"
  - "[[prompt-caching]]"
  - "[[agent-runtime]]"
related:
  - "[[kvmem-2609-04852]]"
  - "[[kvmem-agent-workspace]]"
---

# KVMem 独立事实核对

核对日期：2026-09-08。只读研究；未运行作者模型或复现实验。

## 来源

- 论文 v1：[arXiv HTML](https://arxiv.org/html/2609.04852v1)，主要定位 §4.2–4.4、§5.2、§6.1/6.4/6.6、§7。
- 元数据：[arXiv abs](https://arxiv.org/abs/2609.04852)：2026-09-04 首次提交，cs.LG，5 位作者 Di Chai、Leye Wang、Zeshen Su、Zhiguo Xia、Zhihang Yu。
- [公开仓库 README](https://github.com/kvmem/kvmem-qw3)。
- [release_baseline.md](https://github.com/kvmem/kvmem-qw3/blob/main/docs/release_baseline.md)。
- [architecture.md](https://github.com/kvmem/kvmem-qw3/blob/main/docs/architecture.md)。

## 必须保留的事实边界

### 检索与位置

- §4.2：每个 Agent step 的 prefill 后、decode 前，重新选择历史工作集；decode 期间固定该集合，新增生成 KV 加在尾部。
- §4.3，式9–10：默认 32-token block；去掉历史 K 的 RoPE 后，每层、每个 KV head 对块内 K 求均值，形成 Mean-K；当前 Q 也去位置编码，在模型自身注意力空间评分。先保留配置的 sink/recent 区域，再选高分块，最后恢复时间顺序。完整索引可在内存，分块送 GPU 评分。它不是拿完整 KV 张量做全库逐 token 扫描，也不是外接 embedding 模型检索文本。
- §4.4/§5.2：保留块的历史顺序与原始 token range 元数据，但在本轮 execution view 中分配新的连续位置。不能把“保持原始位置”写成机制。GPU 外 immutable raw K 是还原依据；新载入 K 在新位置应用 RoPE；V 不改。GPU 命中的 K 可做受次数限制的 delta re-RoPE，并周期性从 raw K 重建。
- §5.2：当前 query 会在组装好的执行视图上重新 prefill；避免的是历史内容反复 prefill，不是完全取消 prefill。

### 容量与笔记本吞吐

- §3.1/§7：可寻址 workspace、模型单次原生 context、实际 GPU resident KV 是三个预算。1M/10M 是 workspace，不是一次共同 attend 的 token 数。
- §6.1/6.4/Table3：笔记本为 RTX 5090 Laptop 24GB GPU、32GB RAM、1TB NVMe。Qwen3.6/3.8-27B NVFP4-MTP，FP8 KV；单会话、1M workspace、80K execution view，约 50 generated tokens/s。native context 为 256K。不能写成普通电脑通用速度、百万 token 原生上下文速度或端到端首字速度。
- Table3 的 vLLM 10K、llama.cpp 80K 是论文这套同机配置的容量结果；不应泛化成引擎硬上限，作者也指出 vLLM 优先吞吐与并发。
- §6.1先规定 §6.2–6.5 用 Qwen3.6，§6.4行文又并列 Qwen3.6/3.8。文章若压缩描述，可写“作者以27B NVFP4-MTP配置在24GB 5090笔记本报告约50 tok/s”，避免宣称两模型分别都有独立吞吐证据。

### DeepSWE 的正确实验描述

- §6.6/Table5：DeepSWE v1.1 canonical 前16题，每题4个固定seed，两个策略各64条轨迹；是子集，未按难度挑选。
- 两组同 Qwen3.8-27B-Q8、Claude Code harness、题目、初始仓库、verifier、采样与seed。
- KVMem：1M逻辑workspace、128K selection budget、64K generation reserve、禁用文本compaction；基线：256K dense context、Claude Code原生auto-compaction。
- Pass@1：31/64=48.4375%，对照28/64=43.75%。表显示48.4%与43.8%；精确差值4.6875个百分点，论文正文四舍五入为4.7个百分点。避免写“4.6%提升”。
- Pass@4：15/16=93.75% 对13/16=81.25%；仅说明四次中至少一次成功的题目覆盖。
- Table6：平均agent time 52.5→45.8分钟，约降低12.8%；prefill 211.5→95.0秒。不要把这组端到端改善和别处最高53.8倍恢复延迟混为一谈。
- 公共模型对照使用mini-swe-agent，与这里Claude Code不同，论文明确不属于严格控制模型对比；不应写“27B全面击败Claude”。

### 论文表文不一致

- §6.2正文称AgentLongBench 1M相对Compact-only高16个百分点，但Table1为50 vs32，实际18个百分点。优先引用Table1或避开差值。
- Table1 LongMemEval-S：KVMem85.6%、FullContext86.6%、Compact+RAG86.2%；不支持“所有任务精度全面领先”。
- §6.3的11.4–53.8倍指排除摘要生成时间后的历史恢复延迟比较，不是整个Agent运行速度。

### 限制与可复现状态

- §7明确：旧KV基于旧因果上下文计算；re-RoPE保证位置一致性，不保证等价于新上下文下全量重算；检索仍会漏掉相关块。
- KV比文本大；内存、NVMe、索引与检索成本随workspace增长。§3.1脚注：后备存储满时原型仍回退文本compaction。
- 需要控制推理引擎内部KV、位置和数据搬运，无法透明叠加黑盒LLM API；多用户资源竞争仍待研究。
- README：源码Apache-2.0；Linux/x86-64、NVIDIA CUDA路径，Metal/ROCm/CPU generation未实现。仓库可访问，src/内确有kvmem_store.cpp、kvmem_archive.cpp、qwen_executor.cpp、CUDA kernels等源文件，不能写成“仅论文未开源”。
- README有模型revision/checksum、构建与smoke命令；但release_baseline仍标release preparation，KVMem与MTP为Experimental，clean GPU/model release gate尚未在该文档标为通过。README的模型pin描述比release_baseline更新，文档有滞后迹象。因此宜写“代码公开，研究原型，仍需按具体硬件验证”，不能声称已独立复现或生产稳定。
- 本次只核验论文与公开仓库页面，没有下载27B权重、跑CUDA或重跑DeepSWE。GitHub REST API查询返回403，因此未获得可锁定的当前commit SHA；不要在文章中虚构commit或发布标签。

## 推荐文章判断（作者判断，不冒充实验证明）

最值得讲的是“保留已算过的模型状态，并管理本轮真正要使用的工作集”。工程收益来自存储、检索、位置重映射和query重放的组合；它给自托管Agent runtime一个值得研究的方向，不能视为任意云API外挂插件。


## 发布与手机预览操作记录

2026-09-08 核实当前生产链：正文从 `article-anti-ai.md` 直接交给 `/Users/yjcjour/.agents/skills/baoyu-post-to-wechat/scripts/wechat-api.ts`，保留 `grace` 主题与 `#0F4C81` 经典蓝。审稿原稿、改写稿与配图各自保留。

渲染命令（本记录仅保存可执行方法，不代表该步骤已通过）：

```sh
npx -y bun /Users/yjcjour/.agents/skills/baoyu-post-to-wechat/scripts/md-to-wechat.ts /Users/yjcjour/Documents/code/2026/4/blogs/post-to-wechat/2026-09-08/kvmem-agent-workspace/article-anti-ai.md --theme grace --color '#0F4C81'
```

renderer 返回 `htmlPath` 和 `contentImages`。本地验收前将每个 `WECHATIMGPH_n` 换回对应 `localPath` 的本地 URL，写成 `doocs-wechat-rendered.html`。在 430px viewport 实际查看全文截图，要求无横向溢出、破图和占位符；封面另查看中央 1:1 裁切。当前 agent-browser 支持如下命令：

```sh
agent-browser --session kvmem-preview --allow-file-access batch 'set viewport 430 932' 'open file:///Users/yjcjour/Documents/code/2026/4/blogs/post-to-wechat/2026-09-08/kvmem-agent-workspace/doocs-wechat-rendered.html' 'screenshot /Users/yjcjour/Documents/code/2026/4/blogs/post-to-wechat/2026-09-08/kvmem-agent-workspace/mobile-preview-430.png --full'
```

Markdown dry-run 命令：

```sh
npx -y bun /Users/yjcjour/.agents/skills/baoyu-post-to-wechat/scripts/wechat-api.ts /Users/yjcjour/Documents/code/2026/4/blogs/post-to-wechat/2026-09-08/kvmem-agent-workspace/article-anti-ai.md --theme grace --color '#0F4C81' --author '蒸馏小余' --cover /Users/yjcjour/Documents/code/2026/4/blogs/post-to-wechat/2026-09-08/kvmem-agent-workspace/imgs/article-cover.png --dry-run
```

通过后用同一命令去掉 `--dry-run` 创建草稿，保存返回的 `media_id`。发布器当前由 Bun 调用 curl；同 ID 的 `draft/get` 也沿相同路径，凭据由 `wechat-extend-config.ts` 的 `loadCredentials(resolveAccount(loadWechatExtendConfig()))` 读取，不打印密钥或 token。

本次 `.codex_tmp/kvmem/readback.ts` 已做 Bun 构建检查，但尚未执行网络回读。发布后运行 `npx -y bun .codex_tmp/kvmem/readback.ts '<media_id>' '<文章绝对目录>'`，会断言单篇、标题等于最终 Markdown、作者为蒸馏小余、2 张内图、无占位符，保留 Mean-K / RoPE / 百万历史 / 80K 视图等关键边界，并实际 GET 检查封面和两张内图均为 HTTP 200 图片。交付以正式发布和这份远端证据为准。
