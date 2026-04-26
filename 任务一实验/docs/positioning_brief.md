# HDMM 对标定位简报（Positioning Brief）

> 维护人：#1 首席科学家  
> 用途：(1) #2 写 related work 时直接照搬每个 baseline 的"区分度 2 句话"；(2) #5 在 rebuttal 时回答"你们和 X 有什么不同"的标准答案弹药库；(3) #3 #4 在写 evidence.md 时锚定文献定位。  
> 守门：所有"区分度"表述必须可在 same-runner 数字与协议上得到支持；不得空口立场。

---

## 1. 7 类 baseline family（与 claims-freeze §"baseline family" 对齐）

| 类别 | 代表 | HDMM 与之的最短区分度 |
|---|---|---|
| Full-context baseline | Long Context | HDMM 不依赖更长上下文窗口；同 token 预算下显著更好 |
| Vector / vanilla RAG | dense RAG, Contriever | HDMM 在图上做 geometry-aware 检索，不止 embedding 相似 |
| Sparse retrieval | BM25 | HDMM 不是稀疏检索，但同 retrieval budget 下显著更高 R@k |
| Summary memory | MemoryBank, MemoryOS | HDMM 显式对单条记忆做 value 评分与时间衰减，非 chunk-level summary |
| Production memory | Mem0 | HDMM 不止存与检索，还在新证据下触发 revision |
| Graph memory | HippoRAG2, PropRAG, ReGraphRAG, A-Mem | HDMM 在同 runner 下相对 PPR / proxy 取得稳定 R@k 提升；区分点是 value × 时间衰减驱动的 walk |
| Long-term dialogue agent | RMM, LD-Agent, MemGPT/Letta | HDMM 是 retrieval-centric，与 agent loop 解耦，可作为现有 agent 的 memory backend |

---

## 2. 与每个核心基线的 2 句话区分（直接抄进 related work / rebuttal）

> 格式：[Baseline] —— 是什么 / 不能做什么 / HDMM 怎么补。

### 2.1 HippoRAG2 / HippoRAG2 PPR

- **是什么**：基于 OpenIE 三元组建图后用 PPR 做 multi-hop retrieval 的强 GraphRAG 方法，是当前最直接的近邻。
- **HDMM 区分**：在同一 OpenIE 管线与同一图上，HDMM 用 *value × 时间衰减* 引导 walk，相对 PPR 在 MuSiQue / 2Wiki / HotpotQA 上分别取得 R@5 提升 +22.7 / +26.4 / +38.1 pp（same-runner）。
- **守门 / 不能 claim**：不可在主文写"超越 HippoRAG2 official"；只可说"超越 HippoRAG2 PPR / proxy 在 same-runner 下"。

### 2.2 PropRAG

- **是什么**：用 beam search over proposition paths 做 multi-hop 检索的最新强 GraphRAG 方法（EMNLP 2025 main）。
- **HDMM 区分**：PropRAG 关注 path-level reasoning；HDMM 关注 node-level value × retention 的检索调制；二者可正交组合，但本工作暂不主张组合。
- **守门**：related work 提及作为同期工作；不与 PropRAG 直接同表（除非 #4 补一行复现）。

### 2.3 ReGraphRAG

- **是什么**：通过 graph reorganization 做 multi-perspective RAG（EMNLP 2025 Findings）。
- **HDMM 区分**：HDMM 不重组图，而是改变图上 walk 的能量分布；与 ReGraphRAG 的 graph reorganization 是不同抽象层。
- **守门**：仅在 related work 提及；不在主表强行对比。

### 2.4 MemoryOS

- **是什么**：分层、动态更新的 LLM agent memory 系统（EMNLP 2025 main），最直接的"记忆系统"近邻。
- **HDMM 区分**：MemoryOS 在 chunk-level 做层次摘要与替换；HDMM 在 node-level 做 value × retention × revision，更细粒度，且支持图检索。
- **守门**：related work 必须提及；如时间允许，#3 在 LongMemEval 上加一行 MemoryOS 复现。

### 2.5 Mem0

- **是什么**：当前工业 / 研究高频提及的生产级长期记忆系统（2025）。
- **HDMM 区分**：Mem0 强调长程稳定的 memory store；HDMM 强调 retrieval-centric 的 value × 衰减建模与 evidence-triggered revision。
- **守门**：related work 提及为 production-style 近邻；如时间允许补一行复现。

### 2.6 MemoryBank

- **是什么**：经典长期记忆 baseline（AAAI 2024）。
- **HDMM 区分**：MemoryBank 是 chunk-level summary memory；HDMM 是图上 value-governed 检索；不在同抽象层。
- **守门**：作为长期记忆 family 的下界；可在 Table 2 旁边以参考行出现。

### 2.7 RMM

- **是什么**：retrieval-augmented memory model（ACL 2025），近一年公开发表的强长期记忆 baseline。
- **HDMM 区分**：RMM 偏向"对话内增强检索"；HDMM 偏向"图上长期 value × 衰减检索"。
- **守门**：related work 提及；可借用 RMM 的 No History / Long Context / RAG 三组下界 baseline 作为公平参考。

### 2.8 MemGPT / Letta

- **是什么**：把 LLM 当作 OS，内外存分层的 agent memory（公开论文）。
- **HDMM 区分**：MemGPT / Letta 是 OS-style memory + tool calling；HDMM 是 retrieval-centric memory backend，与 agent 解耦，可作为 OS 内 archival memory 的 retrieval 替换。
- **守门**：related work 必须提及；不在主表对比（任务定义不同）。

### 2.9 A-Mem

- **是什么**：graph-based agent memory（NeurIPS 2025）。
- **HDMM 区分**：A-Mem 强调 graph-based agent memory 构建；HDMM 强调 value × retention × revision 的 retrieval 调制；可视为正交。
- **守门**：related work 提及为 graph memory family。

### 2.10 LD-Agent

- **是什么**：long-term personalized dialogue agent（NAACL 2025）。
- **HDMM 区分**：LD-Agent 在对话粒度做长期个性化；HDMM 在 retrieval 粒度做长期 value-governed 记忆；任务定义不同。
- **守门**：related work 提及；不进主表。

### 2.11 LaMP-QA / Personalized QA with User Profile Generation and Compression

- **是什么**：个性化 long-form QA 方向（EMNLP 2025）。
- **HDMM 区分**：LaMP-QA 提供 benchmark 与 baseline；HDMM 在 LaMP-QA 的 sc_100k 改编 retrieval 协议上取得 same-runner 提升。
- **守门**：作为 Table 2 一行；仅 extension-only 口径，不可宣称击败 LaMP-QA canonical aggregate。

---

## 3. Rebuttal 标准答案模板（按问题类型）

### Q-1：你们和 HippoRAG2 / PropRAG / GraphRAG 到底有什么不同？

> 答：我们在同一 OpenIE 与同一图谱上工作，区分点是 value × 时间衰减驱动 walk 的能量分布；这与 path-based PropRAG、reorganization-based ReGraphRAG、PPR-based HippoRAG2 在不同抽象层。Same-runner 数字（详见 Table 1）显示 HDMM 在 R@k 上稳定大幅领先 PPR 与 proxy。

### Q-2：你们的提升是不是只是因为 retrieval budget 更大？

> 答：不是。Table 3 efficiency 表显示 HDMM 在与基线相同 retrieval budget / context tokens / memory size 下取得提升；ablation 第 3 行（flat retrieval）进一步证明同 budget 的非图基线显著较弱。

### Q-3：你们用的 MiniLM 不是 HippoRAG2 论文的 NV-Embed-v2，怎么算公平？

> 答：我们与基线在同一 runner 下使用同一嵌入模型 MiniLM-L6-v2；主表声明的是 same-runner 相对增益，并明确在脚注 `fn_embed` 中说明绝对值不对标论文 NV-Embed-v2 表。Appendix Protocol Delta §A 提供完整说明。

### Q-4：LongMemEval 你们用的是 postgt 不是 loose GT，会不会作弊？

> 答：postgt 是对原 LongMemEval gold 支持集做严格收紧，统一应用于 PPR / proxy / HDMM 三条；详见附录 §B 与 `2026-04-15-longmemeval-postgt-protocol.md`。loose GT 行作为附录 protocol delta 保留，可观察基线在更宽松判据下的偏好。

### Q-5：LoCoMo / LaMP-QA 你们用的是 100k 改编，不是原 benchmark 的 canonical 评测，怎么算 SOTA？

> 答：本工作不宣称 canonical SOTA。Table 2 标注 extension-only 口径；只报 same-runner 相对 PPR / proxy 的提升。附录 §C 给出改编规则。

### Q-6：dynamic update 你们说很重要，但主表没有？

> 答：dynamic update 在我们方法中是 evidence-triggered revision 模块，作为 mechanism analysis 出现在附录；主张分散到 3 个公开 benchmark 上的核心增益已足够支撑主文。Update 的更系统 benchmark 留为后续工作。

---

## 4. 守门规则（适用于 #2 #5）

- 区分度表述不许虚浮："unique"、"novel"、"first"、"superior" 在没有 same-runner 数字背书时一律禁用。
- 任何对其他工作的负面对比必须给具体 token / latency / R@k 证据，不许空口指责。
- related work 段落每段落末尾必须出现"和 HDMM 的不同是 ..."一句话定位。

---

## 5. 版本

- 2026-04-18 v1：初版定位简报；覆盖 11 个核心 baseline + 6 类 rebuttal 标准答案。
