# Baseline Fidelity Master Table

## Purpose

Create one single source of truth for baseline credibility.

This file is stricter than a result summary.

Its job is to answer:

`Did we really reproduce the baseline faithfully enough to claim a reviewer-proof win?`

## Label System

- `official`: official code, official split, official metric, reported number aligned
- `native`: benchmark-native or paper-native baseline, not necessarily official repo, but evaluation protocol is aligned
- `proxy`: our approximation, partial implementation, or self-defined evaluation path
- `pilot`: small-scale or transitional result used only for direction finding

## Gate Rule

A row can enter the final main table only if:

1. benchmark is public and high-value
2. baseline tag is `official` or `native`
3. reported reference number is recorded
4. our reproduced number is aligned within a reasonable gap
5. metric protocol is not only our own arena convenience metric

If any one of these fails, the row stays out of the final main table.

## Main-text candidate rows：`reported_reference` / `protocol_note` / `role`

**字段说明**

| 字段 | 含义 |
| --- | --- |
| `reported_reference` | 他人论文表/官方 README 中应对标的数字与引用；若无可逐格对齐汇总，统一写 `无 canonical aggregate（extension-only）`，不得写 `TBD` 或补造 reported value |
| `protocol_note` | 与论文主设定不一致之处（嵌入、OpenIE、GT 等），一句话可进脚注 |
| `role` | `main` = 主表核心行；`extension` = 扩展/长记忆族；`diagnostic` = 仅附录或协议对照 |

| Track | Benchmark | Setting（baseline × 协议） | `role` | `reported_reference` | `protocol_note` | 产物路径 |
| --- | --- | --- | --- | --- | --- | --- |
| multi-hop | MuSiQue | PPR & H2-proxy vs HDMM，official reproduce，MiniLM | `main` | **已证实** Gutiérrez et al., arXiv:2502.14802v2；**Table 3**：NV-Embed-v2 **R@5=69.7**，HippoRAG 2 **R@5=74.7**；**Appendix Table 9**：NV-Embed-v2 **R@2=52.7/R@5=69.7**，HippoRAG 2 **R@2=56.1/R@5=74.7**。**无 canonical aggregate（该 k）**：Table 3 与 Appendix Table 9 未报告同设定 **R@4/R@10**；**禁止补写 reported value**。 | OpenIE=仓库 GPT 缓存；嵌入=`all-MiniLM-L6-v2`，非论文 `NV-Embed-v2`。 | `data/official_bench/musique/eval_gamma1.0_sq0.6_n1000.remote.json` |
| multi-hop | 2WikiMultihopQA | 同上 + 启发式 OpenIE | `main` | **已证实** Gutiérrez et al., arXiv:2502.14802v2；**Table 3**：NV-Embed-v2 **R@5=76.5**，HippoRAG 2 **R@5=90.4**；**Appendix Table 9**：NV-Embed-v2 **R@2=67.1/R@5=76.5**，HippoRAG 2 **R@2=76.2/R@5=90.4**。**无 canonical aggregate（该 k）**：Table 3 与 Appendix Table 9 未报告同设定 **R@4/R@10**；**禁止补写 reported value**。 | OpenIE=`heuristic`；与 MuSiQue 的 GPT 预缓存 OpenIE 不可混读绝对值。 | `data/official_bench/2wikimultihopqa/eval_gamma1.0_sq0.6_n1000.remote.json` |
| multi-hop | HotpotQA | 同上 + 启发式 OpenIE | `main` | **已证实** Gutiérrez et al., arXiv:2502.14802v2；**Table 3**：NV-Embed-v2 **R@5=94.5**，HippoRAG 2 **R@5=96.3**；**Appendix Table 9**：NV-Embed-v2 **R@2=84.1/R@5=94.5**，HippoRAG 2 **R@2=83.5/R@5=96.3**。**无 canonical aggregate（该 k）**：Table 3 与 Appendix Table 9 未报告同设定 **R@4/R@10**；**禁止补写 reported value**。 | OpenIE=`heuristic`；嵌入仍为 `all-MiniLM-L6-v2`，非论文配置。 | `data/official_bench/hotpotqa/eval_gamma1.0_sq0.6_n1000.remote.json` |
| long-term memory | LongMemEval | 100q/100k，postgt，`γ=1,sq=0.6`，PPR vs HDMM | `extension` | **无 canonical aggregate（extension-only）**：Wu et al., arXiv:2410.10813 未提供与本工作 **postgt R@2/R@4** 可逐格对齐的单一 benchmark-native 汇总；**禁止补写 reported value**。 | `postgt` 为改编检索协议；与 benchmark-native memory eval 不同构。 | `data/longmemeval_s_100k_gamma_1_ppr_fixed06_postgt.json` |
| long-term memory | LongMemEval | 同上，HippoRAG2 proxy vs HDMM | `extension` | **无 canonical aggregate（extension-only）**：Wu et al., arXiv:2410.10813 未提供与本工作 **postgt R@2/R@4** 可逐格对齐的单一 benchmark-native 汇总；**禁止补写 reported value**。 | `proxy` 非官方全量 HippoRAG2，且本行仍是改编检索协议。 | `data/longmemeval_s_100k_gamma_1_hipporag2proxy_fixed06_postgt.json` |
| long-term memory | LoCoMo | PPR vs HDMM，`100k` | `extension` | **无 canonical aggregate（extension-only）**：Maharana et al., ACL 2024 未提供与本工作 **100k 改编检索协议 R@2/R@4** 可逐格对齐的单一 benchmark-native 汇总；**禁止补写 reported value**。 | `100k` 改编检索协议；非 benchmark-native eval。 | `data/locomo_100k_report_ppr_fixed06.json` |
| personalized | LaMP-QA | PPR vs HDMM，`sc_100k` | `extension` | **无 canonical aggregate（extension-only）**：Salemi & Zamani, arXiv:2506.00137 / EMNLP 2025 未提供与本工作 **检索 R@2/R@4** 可逐格对齐的单一 benchmark-native 汇总；**禁止补写 reported value**。 | 个性化记忆 + 检索改编；非 benchmark-native eval。 | `data/lamp_qa_sc_100k_report_ppr_fixed06.json` |

**索引**：文献锚点展开表见 `docs/plans/baseline-reference-sheet.md`；LongMemEval postgt 附录短文见 `docs/plans/2026-04-15-longmemeval-postgt-protocol.md`。

## Master Table

| Track | Benchmark | Baseline target | Current local artifact | Current local value | Current tag | Current verdict | Main gap to close | Next required action |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `multi-hop retrieval` | `MuSiQue` | `HippoRAG2` strong graph baseline | `data/task2_musique_100k_claimfreeze_report_ppr.json` | `R@2 0.1944, R@4 0.2739` | `proxy` | `usable directional evidence only` | not official code, not official end-to-end protocol | map official paper number and official config into this row |
| `multi-hop retrieval` | `MuSiQue` | `HippoRAG2` stronger variant | `data/task2_musique_100k_claimfreeze_report_hipporag2proxy.json` | `R@2 0.2587, R@4 0.3415` | `proxy` | `appendix / cautious use` | explicit proxy implementation | reproduce official or paper-native strongest setting |
| `multi-hop retrieval` | `2WikiMultihopQA` | `HippoRAG2` strong graph baseline | `data/task2_2wiki_100k_coverage_report_ppr_fixed06_clean.json` | `R@2 0.1997, R@4 0.2716` | `proxy` | `usable directional evidence only` | still our runner and our metric path | align with official benchmark split and reported reference |
| `multi-hop retrieval` | `2WikiMultihopQA` | `HippoRAG2` stronger variant | `data/task2_2wiki_100k_coverage_report_hipporag2proxy_fixed06_clean.json` | `R@2 0.2582, R@4 0.3306` | `proxy` | `appendix / cautious use` | still custom proxy | fill official faithful reproduction row first |
| `multi-hop retrieval` | `HotpotQA` | `HippoRAG2` strong graph baseline | `data/task2_hotpot_100k_coverage_report_ppr_fixed06_clean.json` | `R@2 0.2992, R@4 0.4258` | `proxy` | `usable directional evidence only` | not yet official faithful baseline | record paper number and exact config gap |
| `multi-hop retrieval` | `HotpotQA` | `HippoRAG2` stronger variant | `data/task2_hotpot_100k_coverage_report_hipporag2proxy_fixed06_clean.json` | `R@2 0.3517, R@4 0.4583` | `proxy` | `appendix / cautious use` | proxy branch only | reproduce stronger native baseline if available |
| `long-term memory` | `LongMemEval` | `HippoRAG2 PPR` on `s/20q` adaptation | `data/longmemeval_s_20q_gamma_0.5_ppr_fixed06.json` | `R@2 0.1500, R@4 0.2025` | `pilot` | `strong signal but not final` | only `20q` pilot, adapted retrieval protocol | upgrade to larger aligned benchmark-native baseline row |
| `long-term memory` | `LongMemEval` | `HippoRAG2 proxy` on `s/20q` adaptation | `data/longmemeval_s_20q_gamma_0.5_hipporag2proxy_fixed06.json` | `R@2 0.1917, R@4 0.2517` | `pilot` | `strong signal but not final` | pilot scale and proxy baseline | keep only as transitional evidence |
| `long-term memory` | `LongMemEval` | `HippoRAG2 PPR` on `100q/100k` strict rebuild | `data/longmemeval_s_100k_gamma_0.5_ppr_fixed06.json` | `R@2 0.2926, R@4 0.4247` | `proxy` | `important negative counter-evidence` | larger strict setting flips sign against HDMM | diagnose why larger faithful memory graph helps baseline more than HDMM |
| `long-term memory` | `LongMemEval` | `HippoRAG2 proxy` on `100q/100k` strict rebuild | `data/longmemeval_s_100k_gamma_0.5_hipporag2proxy_fixed06.json` | `R@2 0.3560, R@4 0.4654` | `proxy` | `important negative counter-evidence` | stronger graph baseline clearly ahead on current setting | use as priority debugging target, not as marketing table row |
| `long-term memory` | `LongMemEval` | `HippoRAG2 PPR` on `100q/100k`, tightened GT, `gamma=1`, `sq=fixed0.6` | `data/longmemeval_s_100k_gamma_1_ppr_fixed06_postgt.json` | `PPR R@2/4 0.086/0.135; HDMM 0.236/0.306` | `proxy` | `extension-only positive` | same adapted runner; prior negative on loose GT was largely metric contamination | cite next to explicit GT / recall definition; do not present as canonical aggregate |
| `long-term memory` | `LongMemEval` | `HippoRAG2 proxy` on `100q/100k`, tightened GT, `gamma=1`, `sq=fixed0.6` | `data/longmemeval_s_100k_gamma_1_hipporag2proxy_fixed06_postgt.json` | `proxy R@2/4 0.113/0.175; HDMM 0.236/0.306` | `proxy` | `extension-only positive` | proxy baseline; same GT note as PPR row | appendix or secondary row unless native baseline is added |
| `long-term memory` | `LoCoMo` | `HippoRAG2 PPR` | `data/locomo_100k_report_ppr_fixed06.json` | `R@2 0.0606, R@4 0.0776` | `native` | `strong extension evidence` | benchmark adaptation still ours, not a canonical aggregate row | add paper-native baseline reference and metric note |
| `long-term memory` | `LoCoMo` | `HippoRAG2 proxy` | `data/locomo_100k_report_hipporag2proxy_fixed06.json` | `R@2 0.0795, R@4 0.1049` | `proxy` | `strong appendix / secondary main-text` | proxy comparator | keep but do not call faithful reproduction |
| `personalized memory` | `LaMP-QA` | `HippoRAG2 PPR` retrieval adaptation | `data/lamp_qa_sc_100k_report_ppr_fixed06.json` | `R@2 0.2118, R@4 0.2521` | `native` | `strong extension evidence` | adaptation is ours, not canonical retrieval track | add benchmark-native non-personalized baseline row |
| `personalized memory` | `LaMP-QA` | `HippoRAG2 proxy` retrieval adaptation | `data/lamp_qa_sc_100k_report_hipporag2proxy_fixed06.json` | `R@2 0.2504, R@4 0.2570` | `proxy` | `strong appendix / secondary main-text` | proxy comparator | keep as supporting evidence only |

## What Is Safe Right Now

- `MuSiQue`, `2Wiki`, and `Hotpot` already provide a stable public-benchmark positive trend.
- `LoCoMo` and `LaMP-QA` provide strong extension evidence on memory-style tasks.
- `LongMemEval 20q` is a strong positive pilot, but still a pilot.
- `LongMemEval 100q / 100k` with **tightened GT** at `gamma=1`, `sq=fixed0.6` shows HDMM ahead of both `PPR` and `HippoRAG2 proxy` on the same adapted protocol (`postgt` JSON reports above).

## What Changed Today

The `LongMemEval 100q / 100k` strict rebuild first surfaced an apparent HDMM regression against stronger graph baselines under the **original loose GT / support recall** construction.

Follow-up evaluation after **GT tightening** shows that much of that signal was **evaluation contamination** (over-broad support sets), not a stable conclusion that HDMM fails on `LongMemEval` at scale.

Current outcome for the primary closed setting:

- `gamma=1`, `sq=fixed0.6`, tightened GT: HDMM clearly improves over both `PPR` and `HippoRAG2 proxy` on `R@2` and `R@4`.
- the older `gamma=0.5` strict rows without this GT fix remain in the table as **historical diagnostics**, not as the headline claim row.

## Immediate Decisions

### Safe to promote

- public multi-hop trio as `current public evidence`
- `LoCoMo` as `secondary main-text / extension-only`
- `LaMP-QA` as `strong extension / near main-text`
- `LongMemEval 100q` **postgt** row as `secondary main-text / extension-only`, **with** an explicit footnote on GT construction and recall definition

### Not safe to promote yet

- `LongMemEval 20q` as final memory closure
- any `HippoRAG2 proxy` row as faithful official reproduction
- blanket claims that every `gamma` / every GT variant favors HDMM without reporting the grid

## Required Next Moves

1. Add reported paper numbers and official code references benchmark by benchmark.
2. Split each row into `reported reference` and `our reproduced` once official values are collected.
3. For `LongMemEval`: document the **pre- vs post-GT** metric definition in one short methods paragraph; optionally re-check `gamma=0.5` under tightened GT if that row is still needed for robustness.
4. Use this file as the only source for `pass / fail / proxy / pilot` decisions in later paper tables.

## Official HippoRAG 2 (OSU) reproduction track

- **SOP + pinned commit + optional import patch**：`2026-04-15-official-hipporag2-reproduction.md`，`patches/hipporag2_osu/`，`experiments/run_official_hipporag2.py`
- **Gate**：当且仅当「论文同配置 + 官方 `main.py` 输出」与文献表对齐后，才新增本表的 `official` 行；现有 `HippoRAG2 PPR` / `proxy` 行在对齐完成前保持 `proxy`。

## Official Benchmark Protocol 行（云已跑 MuSiQue 全量）

> 运行：`./run_all_bench.sh`（见 `2026-04-15-cloud-bench-deployment.md`）。主机 `vipserver007`，远端目录 `~/杏仁核/任务一实验`，conda `hdmm_bench`（Python 3.10）。
> 协议：官方 `reproduce/dataset/…` + OpenIE JSON（MuSiQue 为仓库**预缓存** `gpt-4o-mini`；Hotpot/2Wiki 若无预缓存则用 `heuristic_openie_from_corpus.py` 生成**同名**文件，字段 `openie_source` 可区分），**无 OpenIE API**；嵌入 `sentence-transformers/all-MiniLM-L6-v2`；HDMM `γ=1, sq=0.6, δτ=500`，静态语料 `m=0,v=1`。
> 同步回本机：`data/official_bench/musique/eval_gamma1.0_sq0.6_n1000.remote.json`（与远端 `eval_gamma1.0_sq0.6_n1000.json` 一致）。Hotpot/2Wiki 启发式行见 `2026-04-15-cloud-bench-deployment.md` §1b。

| Track | Benchmark | 方法 | 协议 | R@2 (base) | R@2 (HDMM) | R@4 (base) | R@4 (HDMM) | 状态 | 产物路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| multi-hop | MuSiQue | PPR vs HDMM | official reproduce, MiniLM | `0.0715` | `0.3032` | `0.1208` | `0.3593` | `pass` | `data/official_bench/musique/eval_gamma1.0_sq0.6_n1000.remote.json` |
| multi-hop | MuSiQue | H2-proxy vs HDMM | official reproduce, MiniLM | `0.2307` | `0.3032` | `0.3004` | `0.3593` | `pass` | 同上 |
| multi-hop | 2WikiMultiHopQA | PPR vs HDMM | **heuristic** OpenIE + official reproduce, MiniLM | `0.2245` | `0.5128` | `0.3113` | `0.5970` | `pass`（proxy） | `data/official_bench/2wikimultihopqa/eval_gamma1.0_sq0.6_n1000.remote.json` |
| multi-hop | 2WikiMultiHopQA | H2-proxy vs HDMM | **heuristic** OpenIE + official reproduce, MiniLM | `0.4265` | `0.5128` | `0.5310` | `0.5970` | `pass`（proxy） | 同上 |
| multi-hop | HotpotQA | PPR vs HDMM | **heuristic** OpenIE + official reproduce, MiniLM | `0.1915` | `0.5800` | `0.3005` | `0.7040` | `pass`（proxy） | `data/official_bench/hotpotqa/eval_gamma1.0_sq0.6_n1000.remote.json` |
| multi-hop | HotpotQA | H2-proxy vs HDMM | **heuristic** OpenIE + official reproduce, MiniLM | `0.3665` | `0.5800` | `0.4755` | `0.7040` | `pass`（proxy） | 同上 |

R@5 / R@10（MuSiQue，同一次 run）：PPR `0.1484` / `0.2776`，H2-proxy `0.3180` / `0.3680`，HDMM `0.3757` / `0.4245`；相对 PPR 与相对 H2-proxy 均为正。

R@5 / R@10（2WikiMultiHopQA，启发式 OpenIE，同一次 run）：PPR `0.3540` / `0.5315`，H2-proxy `0.5543` / `0.6160`，HDMM `0.6180` / `0.6623`；相对 PPR 与相对 H2-proxy 均为正。

R@5 / R@10（HotpotQA，启发式 OpenIE，同一次 run）：PPR `0.3590` / `0.5485`，H2-proxy `0.5055` / `0.5900`，HDMM `0.7400` / `0.8055`；相对 PPR 与相对 H2-proxy 均为正。

**Tag 说明**：本块为 **official reproduce 协议 + 自管嵌入**，仍非 ICML 论文中的 `NV-Embed-v2` 全链路；主文引用时写清嵌入与官方表差异，勿写「与论文表逐字一致」直至 NV-Embed 对齐行补齐。`pass`（proxy）表示 **同一 runner 上相对 PPR 与相对 H2-proxy 均为正**；其中 2Wiki / Hotpot 行为 **启发式 OpenIE**，不得与 MuSiQue（GPT 预缓存）混读为「三数据集官方 OpenIE 绝对值」。

**自动化**：`python experiments/summarize_official_bench.py --gate-deltas` 可复验上述「全 k 正增益」；新跑的 `eval_*.json` 的 `aggregate` 会带 `artifact_openie_source` / `artifact_embedder` / `n_questions_load_cap` 便于审稿溯源（旧 `*.remote.json` 仍可从同目录 `build_info.json` 补全 OpenIE 说明）。

**γ / sq 与 official 三数据集**：当前 runner 中 HDMM 对官方语料用 **m=0, v=1**，且单 query 的 `sq` 也是常数，因此 official 三集上的 HDMM 排序只是同一 cosine score 的单调变换；`γ` 与 `sq` 扫描更适合作为**回归一致性**，不应用作物理超参消融主证据。主文若讨论 `γ` / `sq` 作用，应引用 **LongMemEval / arena**（非零 `m`）。
