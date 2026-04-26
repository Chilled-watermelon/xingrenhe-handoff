# HDMM 术语表与物理→工程双语映射（Glossary & Bilingual Map）

> 维护人：#1 首席科学家  
> 用途：(1) 锁死中英文主要术语唯一译法；(2) 给 #2 在主文/abstract 写作时一份"工程术语对照表"，杜绝物理隐喻在 intro/abstract 渗透；(3) 给 #5 在 review 时一个守门标尺。

---

## 1. 主文术语唯一译法表（中英对照）

| 中文 | 英文（主文唯一） | 别名（禁用 / 仅口头） |
|---|---|---|
| 价值驱动动态记忆框架 | value-governed dynamic memory framework | value-driven memory（不一致，禁用） |
| 价值评分 / 价值重要性 | value scoring / value importance | mass、`m`（仅 method §3.2 末段或附录） |
| 时间感知保留 / 时间衰减 | time-aware retention / temporal decay | escape velocity、`v`（仅 method 末或附录） |
| 几何感知图检索 | geometry-aware graph retrieval | hyperbolic walk、curved walk、Poincaré radius、`r`（仅附录 derivation） |
| 证据触发的修订 | evidence-triggered revision | stress-triggered update（禁用，物理感太强） |
| 长期 LLM agent | long-term LLM agent | long-term agent memory（OK 作为同义） |
| 长期对话记忆 | long-term conversational memory | long-context memory（不同概念，禁混） |
| 个性化记忆 | personalized memory / user modeling | persona memory（禁用，特指特定子文献） |
| 多跳证据发现 | multi-hop evidence discovery | multi-hop QA（OK，但只用于讲 benchmark） |
| 记忆冲突 | memory conflict / stale memory | memory contradiction（OK 作为同义） |

---

## 2. 物理 → 工程双语映射（主文写作直接照搬）

> 守门规则：abstract / introduction / related work 严禁出现"物理列"任何词；method 节正文用"工程列"词；method 末段或附录可出现"物理列"作为 derivation。

| 物理列（仅 method 末或附录） | 工程列（主文与 intro / abstract 用） | 说明 |
|---|---|---|
| Hyperbolic Dynamic Memory Model | value-governed dynamic memory framework | 主文用工程定义，物理只在附录展开 |
| Hyperbolic / Poincaré ball | geometry-aware graph space | 主文用 geometry-aware；附录用 Poincaré derivation |
| Soul node | high-value persistent memory | 主文不用 soul/灵魂节点 |
| Stress / 应力累积 | evidence accumulation | revision 触发条件 |
| Mass `m` | value weight | NPMI 与公理对齐度 |
| Escape velocity `v` | retention rate | 文本熵的指数衰减 |
| Effective drift `A` | revision pressure | 净逃逸系数 |
| Poincaré radius `r(t)` | retention trajectory | 时间演化下的保留状态 |
| γ / μ / ε 物理常数 | hyperparameters (fixed) | 主文用 hyperparameter；附录列物理含义 |
| 杏仁核（Amygdala） | （不出现） | 仅是 workspace nickname |
| HDMM 名字解释 | value-governed Hierarchical Dynamic Memory | 用扩展为工程缩略语解释，不用 Hyperbolic |

---

## 3. 基线名称与标签锁定

| 主文唯一标签 | 等价标签（口头允许，主文禁用） | 出处 / 文献锚点 |
|---|---|---|
| HippoRAG2 PPR | PPR baseline、PPR-only | Gutiérrez et al., arXiv:2502.14802v2 |
| HippoRAG2 proxy | H2-proxy、HippoRAG2-style | 本工作同 runner 复现，非官方 |
| HDMM | ours、本方法 | — |
| MemoryBank | memory bank baseline | AAAI 2024 |
| MemoryOS | OS memory baseline | EMNLP 2025 main |
| Mem0 | production memory baseline | 2025 |
| RMM | retrieval-augmented memory model | ACL 2025 |
| MemGPT / Letta | LLM as OS baseline | 公开论文 |
| Long Context | full-context baseline | RMM ACL 2025 |
| RAG | dense RAG baseline | 通用 |
| No History | no-history lower bound | RMM ACL 2025 |

> **禁用标签**：`official faithful reproduction`、`fully reproduced strong baseline`、`our re-implementation matches the paper`。这三类除非通过 #5 fidelity audit 绿灯，否则一律禁用。

---

## 4. Benchmark 名称与口径

| 主文唯一名 | 等价名（禁混） | 主文报告口径 |
|---|---|---|
| MuSiQue | — | TACL 2022；R@2/R@4/R@5/R@10 |
| 2WikiMultihopQA | 2Wiki | COLING 2020；同上 |
| HotpotQA | — | EMNLP 2018；同上 |
| LongMemEval (postgt) | LongMemEval（不限定）→ 禁用，会被怀疑用 loose | ICLR 2025；R@2/R@4 |
| LoCoMo (100k 改编) | LoCoMo→ 必须加"100k 改编 retrieval 协议" | ACL 2024；R@2/R@4，extension-only |
| LaMP-QA (sc_100k 改编) | LaMP-QA→ 必须加"sc_100k 改编"标识 | EMNLP 2025；R@2/R@4，extension-only |

---

## 5. 4 个主张关键词的写法约束

| 关键词 | 在 abstract / intro 必须出现 ≥1 次的等价表述 |
|---|---|
| value | "user-relevant value"、"value weighting"、"value-governed memory"（任选其一） |
| retention | "time-aware retention"、"temporal retention"、"long-term retention"（任选其一） |
| retrieval | "geometry-aware retrieval"、"graph-based retrieval"、"multi-hop retrieval"（任选其一） |
| revision | "evidence-triggered revision"、"memory revision"、"contradiction-aware revision"（任选其一） |

---

## 6. 数字标度与单位

- 所有 Recall 数字主文用百分数（如 `30.3%`），但脚注必须给 0–1 原值（如 `0.3032`）。
- 所有 Δ 用百分点（如 `+23.2 pp`），不用百分比。
- 所有 latency 用毫秒 `ms`；token 用千 `k`；memory size 用 `MB`。

---

## 7. 写作中禁用语句模式（#5 重点核查）

- "We solve long-term memory" — 不许说"解决"
- "HDMM is the first to..." — 不许说"first"
- "achieves SOTA on X" 但 X 是 extension-only — 禁止
- "outperforms HippoRAG 2" — 必须改为 "outperforms HippoRAG2 PPR / HippoRAG2 proxy under the same runner"
- "based on hyperbolic geometry" 出现在 abstract — 禁止
- "amygdala-inspired" 出现在主文任何位置 — 禁止

---

## 8. 版本

- 2026-04-18 v1：初版术语表 + 双语映射；与 claims-freeze + main-text-tables-freeze 一致。
