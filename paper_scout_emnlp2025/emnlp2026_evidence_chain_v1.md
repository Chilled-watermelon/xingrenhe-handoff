# EMNLP 2026 Evidence Chain v1

## 0. 这篇论文先定成什么

### 论文类型

`方法论文`，不是纯理论论文，也不是纯 benchmark 论文。

### 一句话主张

现有长期记忆与 GraphRAG 方法大多按 `语义相关性` 或 `拓扑连通性` 存取记忆，却没有统一建模：

- 什么信息对用户真正重要
- 记忆为何会随时间衰减
- 新证据出现时何时应该更新或推翻旧记忆

我们提出一个暂名为 `HDMM` 的价值驱动动态记忆框架，统一建模 `价值重要性`、`时间衰减`、`曲率引导的图检索` 与 `冲突触发更新`，并在 `长期个性化记忆`、`多跳检索`、`动态更新` 三类任务上优于现有 memory/RAG baselines。

### 这篇论文的核心审稿问题

审稿人最终只会问 4 件事：

1. 你的问题是不是现有方法真正没解决的？
2. 你的方法是不是不是“换个说法的 PPR / memory store”？
3. 你的提升是不是跨任务、跨 baseline、跨设置都成立？
4. 你的每个关键模块是不是都必要？

下面的实验矩阵就是围绕这 4 个问题来设计。

---

## 1. 证据链总图

### Claim A: 现有方法缺少“价值优先级”建模

证据需要：

- 合成验证：证明仅靠 surprisal / semantic similarity 会被 hard negatives 误导
- 长期记忆任务：证明我们更能保留“对用户重要”的记忆，而不是只是记住稀有词

### Claim B: 现有方法缺少“时间衰减 + 长期保留”的统一机制

证据需要：

- 长期对话/个性化任务：证明我们在长期跨度上更稳
- 机制分析：证明不是简单 summary 或 full-context 堆 token

### Claim C: 现有 GraphRAG 缺少“非平坦空间中的优先检索”

证据需要：

- 多跳 QA / GraphRAG 任务：证明我们不只是能检索，而且更能抗干扰、跨跳更稳
- 和 `HippoRAG / PropRAG / ReGraphRAG` 的正面对比

### Claim D: 现有 memory 系统对“新证据覆盖旧记忆”处理不够好

证据需要：

- 动态更新 benchmark：证明我们更少 stale memory、更少 contradiction
- update ablation：证明 stress-triggered update 真有用

### Claim E: 方法不是概念堆砌

证据需要：

- 模块 ablation
- flat-PPR vs curved walk
- value-aware vs semantic-only
- update on vs off
- 效率与 token 开销

---

## 2. 统一实验协议

### 主 backbone

- 主模型：`Qwen2.5-7B-Instruct`
- 副模型：`Llama-3.1-8B-Instruct`

理由：

- 这是 EMNLP 更容易接受的开源、可复现实验设置
- 两个 backbone 足以支撑“不是只对一个底座有效”
- 先用一个 backbone 做 pilot，最终投稿版至少在主任务上补到两个 backbone

### 公平性协议

所有 baseline 和我们的方法尽量统一：

- 相同 answer model
- 相同 retrieval budget
- 相同上下文长度上限
- 相同 memory budget
- 相同 evaluation prompts

如果某些 baseline 自带固定实现，则在文中明确：

- 哪些配置跟原论文一致
- 哪些是为公平性重新对齐

### 命名策略

正文里尽量少用过重物理词汇，主文采用：

- `value importance` / `episodic weight`
- `time-aware retention`
- `curvature-guided graph retrieval`
- `conflict-triggered memory revision`

物理映射放在方法动机或附录，不放在主 claim 里压审稿人。

---

## 3. 实验矩阵

| 实验层 | 目标 | 数据/任务 | 主要 baseline | 核心指标 | 要证明什么 | 优先级 |
| --- | --- | --- | --- | --- | --- | --- |
| E0 机制 sanity | 验证 value 与 rarity 不是一回事 | 自建 synthetic set：高价值低频、低价值低频、冲突更新、hard negatives | semantic-only retrieval、surprisal-only retention、flat PPR | Recall@k、hard-negative rejection、update accuracy | 我们的核心变量确实可观测，不是叙事包装 | P0 |
| E1 长期个性化记忆 | 验证长期保留和个性化 | `LoCoMo`、`LaMP-QA` | full context、MemoryBank、MemoryOS、Mem0 | F1、BLEU、judge、personalization consistency、temporal correctness | 我们更会记住“重要的用户信息” | P0 |
| E2 多跳图检索 | 验证图游走不是换壳 PPR | `HotpotQA`、`2Wiki`、`MuSiQue`，可补 `MEBench` | dense RAG、HippoRAG、PropRAG、ReGraphRAG | EM/F1、support recall、evidence hit、hard-negative robustness | curved retrieval 对复杂检索更有效 | P0 |
| E3 动态更新与冲突修复 | 验证 memory revision | 自建 dynamic update benchmark | summary memory、MemoryOS、Mem0、vector memory | update precision、stale-memory rate、contradiction rate | 我们不仅“记得住”，还“改得对” | P0 |
| E4 效率 | 验证方法不是高成本换准确率 | 取 E1/E2 的代表设置 | full context、Mem0、HippoRAG | latency、token cost、memory size | 精度提升不是纯靠更长上下文换来的 | P1 |
| E5 模块 ablation | 验证每个模块必要 | 从 E1/E2/E3 各抽 1 个代表任务 | our full、w/o value、w/o decay、flat walk、w/o update | 主任务指标 + 误差分析 | 不是概念堆叠 | P0 |
| E6 泛化/扩展 | 验证跨 backbone 稳定 | 在 E1/E2 上换第二 backbone | 同主实验 | 相对提升幅度 | 不是绑定单一底座 | P1 |

### 推荐的最小投稿闭环

如果只做最小可投稿版本，保留：

- `E0 + E1 + E2 + E3 + E5`

如果时间允许，再补：

- `E4 + E6`

这会非常像强对标论文的证据链结构：

- 先做机制解释
- 再做多任务主实验
- 再做效率和 ablation

---

## 4. baseline 表

### 4.1 baseline family 总表

| 家族 | baseline | 作用 | 适用实验 | 必须保留 |
| --- | --- | --- | --- | --- |
| 无外部记忆 | `Full-context` | 证明不是靠长上下文硬堆 | E1/E3 | 是 |
| 简单压缩记忆 | `Summary-only memory` | 证明不是 summary 就够 | E1/E3 | 是 |
| 经典长期记忆 | `MemoryBank` | 早期代表性长期记忆系统 | E1 | 是 |
| 分层 memory OS | `MemoryOS` | 2025 主会最相关 memory 系统 | E1/E3 | 是 |
| 生产级 memory | `Mem0` | 当前最常被提及的实用系统 | E1/E3/E4 | 是 |
| 稠密 RAG | `Dense RAG / vector retrieval` | GraphRAG 的基础比较对象 | E2 | 是 |
| 图记忆 | `HippoRAG` | 你最重要的正面对照 | E2 | 是 |
| 路径检索 | `PropRAG` | 强 multi-hop 路径发现 baseline | E2 | 是 |
| 图重组 | `ReGraphRAG` | 强 GraphRAG 近邻 | E2 | 是 |
| 图工具 KGQA | `BYOKG-RAG` | 仅当 E2 用 KGQA setting 时加入 | E2 | 可选 |

### 4.2 我们自己的 ablation 表

| 版本 | 去掉了什么 | 主要要回答的问题 |
| --- | --- | --- |
| `HDMM-full` | 完整方法 | 全部模块共同效果 |
| `w/o value importance` | 去掉价值评分，只保留语义/拓扑 | 提升是否来自“重要性建模” |
| `w/o time-aware decay` | 去掉时间衰减 | 长期保留是否真来自衰减机制 |
| `flat retrieval` | 用普通 PPR / flat graph walk | 曲率引导检索是否必要 |
| `w/o conflict-triggered update` | 只存不改 | 动态修订是否必要 |
| `semantic-only memory` | 只按 embedding 相似度保留 | 我们是否超越 vanilla retrieval memory |

### 4.3 各实验推荐 baseline 组合

#### E1 长期个性化记忆

- `Full-context`
- `Summary-only memory`
- `MemoryBank`
- `MemoryOS`
- `Mem0`
- `HDMM-full`
- `HDMM w/o value`
- `HDMM w/o decay`

#### E2 多跳图检索

- `Dense RAG`
- `HippoRAG`
- `PropRAG`
- `ReGraphRAG`
- `HDMM-full`
- `HDMM flat retrieval`
- `HDMM w/o value`

#### E3 动态更新

- `Full-context`
- `Summary-only memory`
- `MemoryOS`
- `Mem0`
- `HDMM-full`
- `HDMM w/o update`

---

## 5. 论文主表设计

强对标论文的一个关键优点是“主表一眼就让人懂”。你这篇也需要同样策略。

### Table 1: 主结果表

建议做成 `三块任务 + 一列平均值`：

- 长期个性化记忆
- 多跳图检索
- 动态更新
- Overall average / normalized win count

### Table 2: baseline family 对比表

把 baseline 按 family 分组，而不是混成一坨：

- no-memory
- memory system
- vector RAG
- graph RAG
- ours

这样会让审稿人直接看到你是“系统性超越”，不是只赢一两个弱 baseline。

### Table 3: ablation

只保留 5-6 个版本，不要做过多碎 ablation。

### Table 4: 效率表

- latency
- token cost
- memory size / storage size

### Figure 1: 方法图

必须一眼看到 4 个模块：

1. value scoring
2. time-aware retention
3. curvature-guided retrieval
4. conflict-triggered revision

### Figure 2: 证据链图

画成一条线：

- synthetic sanity
- long-term memory
- multi-hop retrieval
- dynamic update
- efficiency + ablation

这张图非常重要，它会把“理论很多”变成“结构很完整”。

---

## 6. 推荐标题方案

### 推荐标题 1

`Beyond Semantic Similarity: Value-Driven Dynamic Memory for Long-Term Personalized LLM Agents`

优点：

- 不重物理黑话
- gap 很清楚
- 直接点出核心 novelty：不是只看 semantic similarity
- 适合 EMNLP

### 推荐标题 2

`HDMM: Value-Driven Dynamic Memory and Graph Retrieval for Long-Term LLM Agents`

优点：

- 有方法名
- 比较工整

风险：

- `HDMM` 目前还不是社区熟词

### 推荐标题 3

`Learning What Matters: Value-Driven Memory Revision and Graph Retrieval for Long-Term LLM Agents`

优点：

- 更强调“重要什么”
- 对 E3 动态更新也更友好

### 推荐标题 4

`From Retrieval to Remembering: Value-Aware Dynamic Memory for Personalized LLM Agents`

优点：

- 叙事感强
- 个性化/记忆导向更明显

### 当前最建议

如果你先求稳，选：

`Beyond Semantic Similarity: Value-Driven Dynamic Memory for Long-Term Personalized LLM Agents`

---

## 7. 摘要骨架

### 7.1 摘要句子骨架

#### 句 1：背景

Large language model agents increasingly require long-term memory to support personalization, multi-session consistency, and knowledge reuse across interactions.

#### 句 2：问题

However, existing memory and GraphRAG methods primarily retain or retrieve information based on semantic similarity or graph connectivity, without explicitly modeling which memories matter to the user, how memories should decay over time, or when outdated memories should be revised.

#### 句 3：方法

To address this gap, we propose `HDMM`, a unified memory framework that combines value-driven memory weighting, time-aware retention, curvature-guided graph retrieval, and conflict-triggered memory revision.

#### 句 4：实验范围

We evaluate HDMM through a complete evidence chain, including synthetic mechanism tests, long-term personalized memory benchmarks, multi-hop retrieval benchmarks, and dynamic memory update scenarios.

#### 句 5：主结果

Across `LoCoMo`, `LaMP-QA`, and multi-hop QA benchmarks such as `HotpotQA`, `2Wiki`, and `MuSiQue`, HDMM consistently outperforms strong memory and retrieval baselines including `MemoryOS`, `Mem0`, `HippoRAG`, and `PropRAG`, while also reducing stale-memory errors in dynamic update settings.

#### 句 6：贡献总结

These results show that explicitly modeling memory importance, temporal decay, and revision dynamics provides a more effective foundation for long-term personalized reasoning than similarity-only memory systems.

---

## 8. 摘要草稿 v0

Large language model (LLM) agents increasingly require long-term memory to support personalization, multi-session consistency, and knowledge reuse across interactions. However, existing memory systems and GraphRAG methods mainly retain or retrieve information based on semantic similarity or graph connectivity, without explicitly modeling which memories matter to the user, how memories should decay over time, or when outdated memories should be revised. To address this gap, we propose `HDMM`, a unified memory framework that combines value-driven memory weighting, time-aware retention, curvature-guided graph retrieval, and conflict-triggered memory revision. We validate HDMM with a complete evidence chain, including synthetic mechanism tests, long-term personalized memory benchmarks, multi-hop retrieval benchmarks, and dynamic memory update scenarios. Across `LoCoMo`, `LaMP-QA`, and multi-hop QA benchmarks, HDMM is expected to outperform strong baselines such as `MemoryOS`, `Mem0`, `HippoRAG`, and `PropRAG`, while further improving robustness to hard negatives and reducing stale-memory errors under conflicting updates. These results suggest that explicitly modeling memory importance, temporal decay, and revision dynamics offers a stronger foundation for long-term personalized reasoning than similarity-only memory systems.

### 这个摘要还缺什么

- 具体数字：`X% / Y points`
- 具体 backbone：至少写一个
- 动态更新 benchmark 名称
- 1 句更具体的 experimental scope 描述

---

## 9. 贡献列表骨架

主文 Introduction 里建议只写 4 条贡献：

1. 我们提出一个统一的长期记忆框架，把 `value importance`、`time-aware retention`、`curvature-guided retrieval` 与 `conflict-triggered revision` 放到同一个系统里。
2. 我们建立一条从 `机制 sanity` 到 `长期记忆`、`多跳检索`、`动态更新` 的完整证据链，而不是只做单点任务提升。
3. 我们在长期个性化记忆和图检索任务上系统性超过强 baseline，包括 `MemoryOS`、`Mem0`、`HippoRAG`、`PropRAG` 等。
4. 我们通过消融与效率分析表明，提升来自显式的记忆重要性与修订机制，而不是更长上下文或更多存储预算。

---

## 10. 接下来补实验的顺序

### 第一轮 pilot

只做 3 组：

- `E0` synthetic sanity
- `E1` on `LoCoMo`
- `E2` on `2Wiki` 或 `HotpotQA`

目标：

- 尽快知道 `value-aware` 和 `flat-vs-curved` 有没有真实提升

### 第二轮

- `LaMP-QA`
- `MuSiQue`
- `E3` dynamic update benchmark

### 第三轮

- 第二 backbone
- 效率表
- 主文表格和图

---

## 11. 当前版本的硬性取舍

### 这版必须坚持

- 主任务只保留三条：长期记忆、多跳检索、动态更新
- baseline 必须成 family，不要零散堆名字
- 一定先做 synthetic sanity，不然抽象变量容易被审稿人质疑

### 这版先不要做

- 大量心理学/神经科学附加实验
- 过多自造 benchmark
- 过多标题黑话和物理术语

---

## 12. 一句话执行口令

先把论文写成：

`一个价值驱动的长期记忆方法论文，用完整证据链证明它比 similarity-only memory 和 flat GraphRAG 更会记、更会找、更会改。`
