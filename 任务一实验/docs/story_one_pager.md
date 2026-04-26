# HDMM 一页纸故事脊柱（Story One-Pager）

> 维护人：#1 首席科学家  
> 用途：#2 写主文每一节都必须对照本页；任一段落如不能直接服务于本页 5 行 narrative，必须删除或重写。  
> 守门：#5 在 review 时按本页核查 narrative 一致性。

---

## 1. 五行故事（Five-Sentence Narrative）

> 这五句必须能在 60 秒内把整篇论文讲清楚。

1. **Gap**：现有长期记忆与 GraphRAG 系统按 *语义相关性* 或 *拓扑连通性* 存取记忆，缺少对 *用户价值重要性、时间衰减、新证据触发的修订* 的统一建模。
2. **Method**：HDMM 是一个 *value-governed dynamic memory framework*，在统一框架内整合 value weighting / time-aware retention / geometry-aware retrieval / evidence-triggered revision 四件事。
3. **Evidence**：在 6 个公开 benchmark（multi-hop trio + memory family）上，HDMM 在 same-runner 协议下相对 HippoRAG2 PPR / proxy 取得稳定且大幅的 R@k 提升。
4. **Why it works**：提升不是来自任意加权或更大上下文，而是来自把"重要性 × 衰减"显式纳入图上检索与修订。
5. **Implication**：这给 long-term LLM agent 的记忆系统提供了一种可统一 retention / retrieval / revision 的可计算原则。

---

## 2. 一句话主张（已冻结，不得改）

`HDMM is a value-governed dynamic memory framework that unifies user-relevant memory weighting, time-aware retention, geometry-aware graph retrieval, and evidence-triggered revision for long-term LLM agents.`

---

## 3. 主文 6 节如何服务这 5 行

| 节 | 必须做的事 | 不许做的事 |
|---|---|---|
| Abstract | 用 5 句严格按 §1 顺序复述 | 不出现物理隐喻 / "first" / "solve" |
| Introduction | 把 §1 第 1 句（gap）展成 1.5 页；末尾给出 3 条 contribution；明确点 4 关键词 | 不讲 Poincaré、不讲杏仁核 |
| Related Work | 按 7 类 baseline family 串讲（见 `positioning_brief.md`）；每类一段落 | 不堆砌 25 篇引用而无主线 |
| Method | §3.1 problem setup → §3.2 value scoring → §3.3 time-aware retention → §3.4 geometry-aware retrieval → §3.5 evidence-triggered revision；末段一段物理直觉 | 物理 derivation 不进正文 |
| Experiments | Table 1（multi-hop trio）→ Table 2（memory family）→ Table 3（efficiency）→ Table 4（ablation）→ analysis | 不写 dynamic update 主张 |
| Discussion | 限定 contribution 范围；列 limitations；点出未来方向 | 不暗示击败所有 baseline |

---

## 4. 三条 Contribution（intro 末尾必须明示）

1. We **frame** memory in long-term LLM agents as a *value-governed dynamic state*, unifying weighting, retention, retrieval, and revision under a single principle.
2. We **instantiate** this principle with HDMM, a concrete framework that is compatible with existing graph-based retrieval and dense retrieval pipelines.
3. We **demonstrate** consistent gains across 6 public benchmarks under same-runner protocol, with full protocol delta and reproducibility appendix.

---

## 5. Narrative 一致性自检（每节写完都要过一次）

- [ ] 是否服务 §1 五行中的至少一句？
- [ ] 是否使用 4 关键词中的至少一个等价表述？
- [ ] 是否使用 `glossary.md` 中的工程术语，不是物理列？
- [ ] 是否所有数字都能 1:1 指向 frozen json？
- [ ] 是否所有"超过基线"的表述都加了 same-runner 限定？

---

## 6. 风险触发表（narrative 漂移信号）

| 信号 | 处置 |
|---|---|
| Abstract 出现 `hyperbolic` / `amygdala` / `soul` | #5 立即打回；#1 复审 |
| Intro 把 dynamic update 写成 main claim | #5 打回；保留为 mechanism |
| Method 节正文出现 Poincaré 公式 | #5 移到 appendix |
| Discussion 出现 "we solve / we are first" | #5 改为 "we propose / we demonstrate" |
| Related work 不能在 1 页内完成 | #2 砍引用，保 7 类 baseline family |

---

## 7. 版本

- 2026-04-18 v1：初版故事脊柱；与 claims-freeze + glossary 一致。
