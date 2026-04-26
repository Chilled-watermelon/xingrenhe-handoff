# EMNLP 2026 Evidence Chain v2

## Public-Consensus Tasks and Strong Baselines

这版的目标只有一个：

`把主实验严格收敛到公开、被社区认可、并且和你方法主张强相关的 benchmark 与 baseline 上。`

它直接修正 v1 里最容易被审稿人质疑的点：

- 不再把 `自造 dynamic update benchmark` 放进主表
- 不再把 `BYOKG-RAG` 这种 KGQA 专用方法放进文本多跳主线
- 不再让 `LoCoMo` 单独承担整篇论文的长期记忆证明

---

## 1. 这版的硬规则

### 规则 1

主文结果只使用 `公开可获取` 的 benchmark。

### 规则 2

主文 benchmark 优先使用：

- 顶会/顶刊正式发表
- 已被近两年代表论文重复使用
- 与你的主 claim 直接对应

### 规则 3

`合成实验` 可以保留，但只能作为 `mechanism sanity / appendix`，不能承担主结论。

### 规则 4

baseline 必须满足至少一个条件：

- 是该 benchmark 的常见公开 baseline
- 被近两年相关代表论文用作强对照
- 是当前方向公认的强系统

### 规则 5

跨任务汇总时，不能直接平均原始分数；应使用：

- `per-dataset rank`
- `win count`
- 或 `normalized improvement`

否则不同任务的指标量纲不一致，表会虚。

---

## 2. 最终保留的主文 benchmark

### 2.1 主文一级 benchmark

| Benchmark | 来源 | 任务属性 | 为什么保留 | 在论文中的角色 |
| --- | --- | --- | --- | --- |
| `LoCoMo` | ACL 2024 | 超长、多 session 对话记忆；含 QA/时间/多跳 | 长期对话记忆方向的核心 benchmark 之一，近两年 memory 系统大量使用 | 长期对话记忆主证据之一 |
| `LongMemEval` | ICLR 2025 | 信息抽取、多 session 推理、时间推理、knowledge updates、abstention | 比 LoCoMo 更直接覆盖 `knowledge updates`，适合证明“更新”和“长期交互记忆” | 长期交互记忆与更新主证据之一 |
| `LaMP-QA` | EMNLP 2025 main | personalized long-form QA | 直接打你论文里的“个性化记忆是否有用” | 个性化主证据 |
| `HotpotQA` | EMNLP 2018 | canonical multi-hop QA，带 supporting facts | 文本多跳推理的标准 benchmark | 多跳检索主证据 |
| `2WikiMultihopQA` | COLING 2020 | explainable multi-hop QA，实体桥接强 | `HippoRAG / PropRAG` 这类方法的标准战场 | 多跳检索主证据 |
| `MuSiQue` | TACL 2022 | 强 connected multi-hop QA | 对真正多跳依赖更严格 | 多跳检索主证据 |

### 2.2 可加但不建议主打的补充 benchmark

| Benchmark | 状态 | 为什么不放主表 |
| --- | --- | --- |
| `PersonaMem` | 公开、2025、新 | 很适合“偏好演化”，但社区沉淀还不如 LoCoMo / LongMemEval / HotpotQA 系列；更适合作为补充结果或附录 |
| `MEBench` | EMNLP 2025 | 很适合跨文档多实体整合，但更偏补充“复杂整合”而不是你主问题的核心 benchmark |
| `EvoWiki` | ACL 2025 | 更偏 evolving world knowledge，不是用户/agent memory 主战场 |

### 2.3 一个关键策略

`LoCoMo` 不单独承担主结论。

原因：

- 它很强，也很有代表性
- 但已有公开讨论指出它在 answer key 和 judge pipeline 上存在一定噪声风险

因此最稳妥的写法是：

- `LoCoMo + LongMemEval` 共同承担长期记忆主结论
- `LaMP-QA` 承担个性化主结论
- `HotpotQA + 2Wiki + MuSiQue` 承担多跳检索主结论

这样就不会被一句“你只在单一 benchmark 上有效”打穿。

---

## 3. 最终任务划分

### Track A: 长期交互记忆

主 benchmark：

- `LoCoMo`
- `LongMemEval`

要证明：

- 不是只会 recall 片段
- 而是能跨 session 保留、检索、更新和时间对齐

### Track B: 个性化记忆与用户画像利用

主 benchmark：

- `LaMP-QA`

补充 benchmark：

- `PersonaMem`（若时间和算力允许）

要证明：

- 不是 generic answer 更强
- 而是更会利用与当前用户相关的长期记忆

### Track C: 图上多跳检索与抗干扰

主 benchmark：

- `HotpotQA`
- `2WikiMultihopQA`
- `MuSiQue`

要证明：

- 不是换壳 PPR
- 而是确实比 `flat retrieval / dense retrieval / GraphRAG baseline` 更会做 multi-hop evidence discovery

### Track D: 效率与稳健性

主 benchmark：

- 从 A/B/C 各抽一个代表任务

要证明：

- 提升不是靠更长上下文和更大 memory budget 暴力换来的

### Track E: 机制 sanity

只放附录或机制分析：

- 高频低价值
- 低频低价值
- 低频高价值
- 更新冲突
- hard negatives

要证明：

- `value importance` 不是在拟合 rare words

---

## 4. 最终实验矩阵

| 实验层 | 主 benchmark | 主问题 | 指标 | 是否主文 P0 |
| --- | --- | --- | --- | --- |
| E1 长期交互记忆 | `LoCoMo`, `LongMemEval` | 模型是否真的能跨 session 保留、调用、更新时间相关记忆 | F1 / BLEU / judge / accuracy / Recall@k | 是 |
| E2 个性化记忆 | `LaMP-QA` | 模型是否比 generic baseline 更会给当前用户定制回答 | benchmark metric + human/judge consistency | 是 |
| E3 多跳图检索 | `HotpotQA`, `2Wiki`, `MuSiQue` | graph retrieval 是否真提升多跳证据发现与 QA | Recall@5, support recall, EM/F1 | 是 |
| E4 效率 | 代表子集 | 提升是否依赖更大开销 | latency, token cost, memory size | 是 |
| E5 模块 ablation | A/B/C 各取代表任务 | 每个模块是否必要 | 主指标 + error breakdown | 是 |
| E6 机制 sanity | synthetic | value / update 机制是否自洽 | rejection, update precision | 否，附录 |
| E7 泛化 | 第二 backbone | 是否绑定单一底座 | relative gain | 否，若时间允许 |

### 主文最小闭环

如果你想先做一版 `最稳投稿闭环`，就跑：

- `E1 + E2 + E3 + E4 + E5`

其中：

- `E6` 进附录
- `E7` 作为后补增强

---

## 5. 最终 baseline 表

### 5.1 长期记忆 / 个性化 baseline

#### P0 必跑

| baseline | 公开出处 | 为什么必须跑 |
| --- | --- | --- |
| `No History` | RMM ACL 2025 | 下界，证明历史上下文本身必要 |
| `Long Context` | RMM ACL 2025 | 证明不是靠堆更长上下文 |
| `RAG` | RMM ACL 2025 | 证明不是普通检索就够 |
| `MemoryBank` | AAAI 2024；RMM/MemoryOS 都对比 | 经典长期记忆 baseline |
| `RMM` | ACL 2025 | 近一年公开发表的强长期记忆 baseline |
| `MemoryOS` | EMNLP 2025 main | 你最直接的近邻公开系统 |
| `Mem0` | 2025 公开论文与代码 | 当前工业/研究都高频提及的强 baseline |

#### P1 强化

| baseline | 公开出处 | 什么时候加 |
| --- | --- | --- |
| `MemGPT` | 公开论文；MemoryOS 对比 | 若要覆盖 OS-style memory family |
| `A-Mem` | NeurIPS 2025；MemoryOS 对比 | 若要覆盖 graph-based agent memory |
| `LD-Agent` | NAACL 2025；RMM 对比 | 若要覆盖长期个性化 dialogue agent |
| `TiM` | 公开论文；MemoryOS 对比 | 若要覆盖 thought-centric memory |

### 5.2 多跳检索 / GraphRAG baseline

#### P0 必跑

| baseline | 公开出处 | 为什么必须跑 |
| --- | --- | --- |
| `Contriever` | canonical dense retriever | 强稠密检索基线 |
| `NV-Embed-v2` 或同级强 embedding retriever | PropRAG 主表使用 | 强 embedding-based retriever |
| `IRCoT` | ACL 2023 | 公认强 iterative multi-step baseline |
| `HippoRAG 2` | 2025 强 GraphRAG baseline | 你最核心正面对照之一 |
| `PropRAG` | EMNLP 2025 main | 最新强 path-based GraphRAG baseline |

#### P1 强化

| baseline | 公开出处 | 什么时候加 |
| --- | --- | --- |
| `BM25` | 经典 sparse baseline | 需要补“传统检索”下界时加 |
| `RAPTOR` | structure-augmented RAG | 需要补结构增强 family 时加 |
| `GraphRAG` | widely used graph retrieval baseline | 需要补通用 GraphRAG family 时加 |
| `ReGraphRAG` | EMNLP 2025 Findings | 若要补“graph reorganization”近邻时加 |

### 5.3 明确移出主表的 baseline

| baseline | 原因 |
| --- | --- |
| `BYOKG-RAG` | 它是 KGQA 强 baseline，但你主文当前选的是文本多跳 benchmark，不应强行放进核心对照 |
| `LightRAG` | 公开且常见，但在 PropRAG 主表里明显偏弱，更适合 appendix 而非主表必跑 |

---

## 6. 建议的主表结构

### Table 1: 长期记忆与个性化主结果

列建议：

- `LoCoMo`
- `LongMemEval`
- `LaMP-QA`
- `Avg. Rank`

注意：

- 不直接平均不同量纲指标
- 统一转为 per-benchmark rank 或 standardized win

### Table 2: 多跳检索与 QA 主结果

列建议：

- `HotpotQA`
- `2Wiki`
- `MuSiQue`
- `Avg. Rank`

注意：

- retrieval 指标和 end-to-end QA 指标最好分两个子表
- 或者主文放 QA，附录放 retrieval

### Table 3: 效率表

列建议：

- context tokens
- memory size
- retrieval latency
- end-to-end latency

### Table 4: Ablation

推荐只保留：

- `full`
- `w/o value`
- `w/o time-aware retention`
- `flat retrieval`
- `w/o revision`

### Figure 1

方法总图，必须让人一眼看到：

1. `value scoring`
2. `time-aware retention`
3. `curvature-guided retrieval`
4. `conflict-triggered revision`

### Figure 2

证据链图，直接画成：

- public long-term memory
- public personalization
- public multi-hop retrieval
- efficiency
- ablation

---

## 7. 这版对标题和摘要的影响

### 标题不变，仍推荐

`Beyond Semantic Similarity: Value-Driven Dynamic Memory for Long-Term Personalized LLM Agents`

### 为什么这标题现在更稳

因为 v2 的 benchmark 组合真的能支撑：

- `Beyond Semantic Similarity`
  - 由 `LaMP-QA + LongMemEval + multi-hop retrieval`
  - 证明不是只看 embedding 相似度

- `Dynamic Memory`
  - 由 `LongMemEval` 的 knowledge updates
  - 以及可选 `PersonaMem`

- `Long-Term Personalized`
  - 由 `LoCoMo + LongMemEval + LaMP-QA`

### 摘要主结果句改法

把原来的：

`Across LoCoMo, LaMP-QA, and multi-hop QA benchmarks...`

改成更硬的：

`Across public benchmarks spanning long-term conversational memory (LoCoMo, LongMemEval), personalized question answering (LaMP-QA), and multi-hop evidence discovery (HotpotQA, 2WikiMultihopQA, MuSiQue), ...`

这句会显著更 solid。

---

## 8. 最终执行建议

### 第一批必须先跑

1. `LongMemEval`
2. `LaMP-QA`
3. `2Wiki` + `MuSiQue`

为什么不是先跑 LoCoMo：

- `LongMemEval` 更直接覆盖 knowledge updates
- `2Wiki/MuSiQue` 更能看出 graph retrieval 是否真有提升
- `LaMP-QA` 能最快验证个性化主张

### 第二批再跑

1. `LoCoMo`
2. `HotpotQA`
3. `效率表`

### 第三批补强

1. `PersonaMem`
2. 第二 backbone
3. appendix 机制实验

---

## 9. 一句话结论

从现在开始，这篇论文的主证据链应当写成：

`我们在公开、被社区认可的长期记忆、个性化 QA 和多跳检索 benchmark 上，系统性优于近两年强 memory/GraphRAG baselines；因此提升不是来自任务想象或私有评测，而是来自一个更合理的长期记忆建模方式。`
