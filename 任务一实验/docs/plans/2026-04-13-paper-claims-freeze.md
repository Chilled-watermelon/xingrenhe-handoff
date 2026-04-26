# HDMM Main-Claim Freeze

## Method Name

Use `HDMM` as the formal method name.

Do not use `杏仁核` as the paper method name.

Reason:

- `HDMM` is already the documented project method identifier.
- `杏仁核` currently behaves like a workspace nickname, not a paper-ready research method name.

## Paper Type

The paper should remain a `method paper`, not a pure benchmark paper and not a pure theory paper.

## One-Sentence Main Claim

`HDMM is a value-governed dynamic memory framework that unifies user-relevant memory weighting, time-aware retention, geometry-aware graph retrieval, and evidence-triggered revision for long-term LLM agents.`

## Four Keywords To Keep Fixed

- `value-governed memory`
- `time-aware retention`
- `geometry-aware retrieval`
- `evidence-triggered revision`

These four are enough.

Do not let the story expand again into a longer list of loosely connected modules.

## What The Paper Is Not Claiming

To reduce reviewer resistance, do not claim:

- that HDMM fully solves all long-term agent memory
- that current proxy baselines equal official faithful reproductions
- that the gains already prove universal superiority over all memory systems
- that the geometric formulation alone is the source of all gains

## Main Task Families

The paper should freeze around three task families:

1. `Long-term interactive memory`
2. `Personalized memory / user modeling`
3. `Multi-hop retrieval and evidence discovery`

Dynamic update can remain a core mechanism claim, but if the benchmark evidence is weaker than the first three, it should not be allowed to destabilize the whole main-paper framing.

## Current Main-Table Candidates

### Keep as current evidence

- `MuSiQue`
- `2WikiMultihopQA`
- `HotpotQA`

These already show stable positive deltas and should anchor the current graph-retrieval part of the story.

### Must still be added for full main-paper closure

- `LongMemEval`
- `LoCoMo`
- `LaMP-QA`

Without these, the current paper still looks strongest on graph retrieval but not yet fully closed on long-term and personalized memory.

## Table Labeling Rules

### Safe labels

- `HippoRAG2 PPR`
- `HippoRAG2 proxy`
- `HDMM`

### Unsafe labels

- `official HippoRAG2 reproduction`
- `faithful HippoRAG2`
- `fully reproduced strong baseline`

unless and until we actually complete that audit and reproduction.

## Title Direction

Preferred title direction:

`Beyond Semantic Similarity: Value-Governed Dynamic Memory for Long-Term LLM Agents`

Why this direction is better:

- It clearly identifies the gap in prior work.
- It centers the real conceptual innovation: value-governed memory.
- It is easier for EMNLP reviewers to parse than a title dominated by geometry or physics terminology.

## Abstract Skeleton

### Sentence 1

State the gap:

Existing memory and GraphRAG systems mostly rely on semantic relevance or graph connectivity, without explicitly modeling which memories matter more to the user, how memory state evolves over time, or when stale memories should be revised.

### Sentence 2

State the method:

We propose HDMM, a value-governed dynamic memory framework that unifies memory weighting, time-aware retention, geometry-aware retrieval, and evidence-triggered revision.

### Sentence 3

State the evaluation scope:

We evaluate HDMM across public benchmarks for multi-hop retrieval, long-term memory, and personalized question answering.

### Sentence 4

State the evidence shape:

HDMM consistently improves over similarity-only and graph-retrieval baselines, with the strongest current gains already visible on multi-hop public benchmarks.

### Sentence 5

State the mechanism takeaway:

These results suggest that modeling memory as a value-governed state can provide a common principle for retention, retrieval, and revision in long-term LLM agents.

## Writing Guardrails

In the main text:

- prefer `value`, `retention`, `retrieval`, `revision`
- avoid leading with heavy physical terminology
- avoid making the paper sound broader than the benchmark coverage actually supports
- keep the abstract and introduction aligned with what we can really prove

## Bench-level claims（one-liner per benchmark）

每条：**能 claim 什么** / **不能 claim 什么**。口径与 `baseline-reference-sheet.md`、`2026-04-16-main-text-tables-freeze.md` 一致。HippoRAG 2 文献锚点统一为 **Gutiérrez et al., arXiv:2502.14802v2**；对标其报告数字时引用 **Table 3** 与 **Appendix Table 9**。

| Benchmark | 能 claim | 不能 claim |
| --- | --- | --- |
| **MuSiQue** | 在 official reproduce + 已披露协议下（MiniLM、MuSiQue 侧 GPT 预缓存 OpenIE），同 runner 内相对 **PPR** 与 **HippoRAG2 proxy** 的稳定增益；并可诚实对照文献 **Table 3 / Appendix Table 9** 中 **R@2 / R@5** 的 NV-Embed 与 HippoRAG 2 报告值（作锚点，非逐字复现）。 | 与 HippoRAG 2 论文 **NV-Embed + Llama OpenIE** 全链路 **逐字一致**；对标文献的 **R@4 / R@10**（写 **`无 canonical aggregate（该 k）`**，禁止补 reported）；将 **γ/sq** 在 official trio 上当作主消融（该设定下为 **ranking-equivalence**）。 |
| **2WikiMultihopQA** | 同上（同 runner 相对增益 + 文献 **R@2/R@5** 锚点）；并披露 **启发式 OpenIE** 与 MuSiQue 非同质。 | 与 MuSiQue **同一 OpenIE 管线**的绝对值混读；对标文献 **R@4/R@10**；省略启发式 OpenIE 脚注。 |
| **HotpotQA** | 同 2Wiki：同 runner 相对增益 + 文献锚点 + 启发式 OpenIE 披露。 | 同 2Wiki 的「不能」列。 |
| **LongMemEval** | 在 **postgt**、与基线 **同一 gold 规则**下报告 **R@2/R@4** 及相对 PPR / H2-proxy；附录保留 **loose GT** 作 protocol-delta。 | Benchmark-native **canonical aggregate**；将 **loose GT** 作主文 headline；补 Wu et al. 与本工作 postgt **逐格对齐**的 reported 汇总（**`无 canonical aggregate（extension-only）`**）。 |
| **LoCoMo** | **extension-only**：100k 改编检索协议上相对 PPR / H2-proxy 的结果与同向叙事。 | 官方 LoCoMo 评测表的 **canonical aggregate**；补 Maharana et al. 与本工作协议 **逐格对齐**的 reported 行（**`无 canonical aggregate（extension-only）`**）。 |
| **LaMP-QA** | **extension-only**：`sc_100k` 改编检索上相对 PPR / H2-proxy 的扩展证据。 | LaMP 主赛道非个性化表的 **canonical aggregate**；补 Salemi & Zamani (2025) 与本工作检索 R@2/R@4 **逐格对齐**的 reported 汇总（**`无 canonical aggregate（extension-only）`**）。 |

---

## Frozen Decision

From this point forward:

- `HDMM` is the method name
- the paper story is centered on `value-governed memory state`
- current graph benchmark results are real but must be labeled carefully
- the next evidence gap to close is `LongMemEval + LoCoMo + LaMP-QA`
