# Benchmark Panel Freeze

## Purpose

Freeze which benchmarks belong to the main paper, which belong to secondary evidence, and which must stay in appendix.

**文献锚点总表**：`docs/plans/baseline-reference-sheet.md`。

This file answers:

`What benchmark panel is valuable enough, public enough, and recognized enough for EMNLP 2026 main-text use?`

## Frozen Task Families

The paper keeps exactly three task families:

1. `multi-hop retrieval`
2. `long-term interactive memory`
3. `personalized memory / user modeling`

Everything else is secondary.

## Main-Text Benchmark Panel

| Task family | Benchmark | Current role | Why it stays |
| --- | --- | --- | --- |
| `multi-hop retrieval` | `MuSiQue` | `main-text anchor` | public, recognized, directly tests evidence composition |
| `multi-hop retrieval` | `2WikiMultihopQA` | `main-text anchor` | public, recognized, multi-hop retrieval consensus benchmark |
| `multi-hop retrieval` | `HotpotQA` | `main-text anchor` | highly recognizable, reviewer-friendly benchmark name |
| `long-term interactive memory` | `LoCoMo` | `secondary main-text / extension-only` | public memory benchmark, but no canonical aggregate aligned to this retrieval adaptation |
| `long-term interactive memory` | `LongMemEval` | `secondary main-text / extension-only` | `100q/100k` `postgt` row is usable only with explicit GT / recall definition and no canonical aggregate claim |
| `personalized memory` | `LaMP-QA` | `secondary main-text / extension-only` | public personalization benchmark, but no canonical aggregate aligned to this retrieval adaptation |

## Secondary or Appendix Panel

| Benchmark family | Current role | Why not main-text first |
| --- | --- | --- |
| private arena / legacy sandbox | `appendix only` | not public-consensus evidence |
| synthetic sanity tasks | `appendix only` | useful for mechanism checks, weak for acceptance leverage |
| proxy-only stronger baselines | `appendix or cautious secondary table` | useful but cannot carry final credibility alone |
| `LongMemEval 20q` pilot | `appendix / transition evidence` | strong signal but superseded by larger strict run |

## Why These Benchmarks Matter

### `MuSiQue`, `2Wiki`, `HotpotQA`

These give the paper a clean public retrieval spine.

They support the claim that `HDMM` improves evidence discovery beyond similarity-only and flat graph baselines.

### `LoCoMo`

This is the current strongest memory-style success story.

It is valuable because it supports the claim that the same memory-state story extends beyond classic multi-hop retrieval.

Current quantitative note from `data/locomo_100k_analysis.md` and
`data/locomo_100k_proxy_analysis.md`:

- vs `PPR`: `R@4 0.0776 -> 0.3597` (`+0.2821`), question-level `win/tie/loss = 58 / 37 / 5`
- vs `HippoRAG2 proxy`: `R@4 0.1049 -> 0.3597` (`+0.2548`), question-level `win/tie/loss = 54 / 40 / 6`

### `LongMemEval`

This benchmark was the highest-risk memory row while the larger strict run looked negative.

After **GT tightening** on the same `100q / 100k` adaptation, `HDMM` is ahead of both `PPR` and `HippoRAG2 proxy` at `gamma=1`, `sq=fixed0.6`. The panel logic stays the same: it is high-value public memory evidence, but the paper must define recall / support sets transparently so reviewers do not read the win as metric hacking.

Current quantitative note from `data/longmemeval_postgt_ppr_only_analysis.md` and
`data/longmemeval_postgt_proxy_analysis.md`:

- vs `PPR`: `R@4 0.1352 -> 0.3063` (`+0.1710`), question-level `win/tie/loss = 57 / 33 / 10`
- vs `HippoRAG2 proxy`: `R@4 0.1753 -> 0.3063` (`+0.1310`), question-level `win/tie/loss = 52 / 31 / 17`
- loose GT -> postgt protocol shift: on the same 100 questions, `(HDMM - baseline)` becomes **more positive on 70 questions at R@4** and on **57 questions at R@2**

### `LaMP-QA`

This benchmark keeps the personalization claim honest.

It prevents the paper from reading like only a graph-retrieval paper with memory-themed language.

Current quantitative note from `data/lamp_qa_sc_100k_analysis.md` and
`data/lamp_qa_sc_100k_proxy_analysis.md`:

- vs `PPR`: `R@4 0.2521 -> 0.4843` (`+0.2322`), question-level `win/tie/loss = 57 / 38 / 5`
- vs `HippoRAG2 proxy`: `R@4 0.2570 -> 0.4843` (`+0.2273`), question-level `win/tie/loss = 56 / 38 / 6`

## Main-Text Table Rules

- the first main result table must contain the public multi-hop trio
- the second main result table or secondary block must contain the memory-family benchmarks
- `LongMemEval` can enter the memory table only as an **extension-only** row using the **tightened-GT** strict `100q` reports; the loose-GT strict numbers must not be presented as the final story
- `LaMP-QA` can enter main text only as a public personalization **extension-only** row unless we later match a more canonical benchmark-native protocol

## Unsafe Panel Decisions

Do not do any of the following:

- swap out `LongMemEval` just because the larger strict run looks worse
- replace public benchmarks with private arenas to manufacture a cleaner story
- call proxy-heavy benchmark rows `final main-table proof`
- overload the paper with too many minor benchmarks that dilute the core narrative

## Reviewer-Facing Panel Logic

The main-text panel should read as:

- three recognized public retrieval benchmarks
- public long-memory evidence presented as **extension-only** where no canonical aggregate exists
- one high-value long-memory **extension-only** row with resolved strict `100q` evidence under tightened GT
- one public personalization benchmark **extension-only** row

That is much more credible than:

- many small custom arenas
- one or two lucky benchmark wins
- or a benchmark list chosen only because it flatters the method

## Decision

From this point forward:

- the benchmark panel is frozen around `MuSiQue`, `2Wiki`, `HotpotQA`, `LoCoMo`, `LongMemEval`, and `LaMP-QA`
- private or synthetic tasks cannot rescue the main claim
- the highest-priority unresolved row is `LongMemEval 100q / 100k`
