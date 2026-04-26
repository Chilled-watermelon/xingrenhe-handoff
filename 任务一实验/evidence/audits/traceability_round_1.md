# Traceability Round 1

Date: 2026-05-12
Manuscript: `paper/main.tex`

## Claim-To-Evidence Map

| Claim Surface | Manuscript Target | Evidence Required | Current Evidence |
|---|---|---|---|
| HDMM improves same-runner multi-hop recall | Table `tab:multihop-main` | JSON outputs for MiniLM/OpenIE runner | `data/official_bench/musique/eval_gamma1.0_sq0.6_n1000.json`; corresponding `2wikimultihopqa` / `hotpotqa` JSON outputs |
| HippoRAG2 official numbers are only anchors | Table notes and limitations | HippoRAG2 paper table audit | `docs/rebuttal/baseline_truth_audit_2026-04-23.md` |
| bge-m3 invariance supports embedder robustness | Section `sec:exp-multihop`, Appendix `app:protocol-delta` | bge-m3 trio fairness audit | `data/official_bench/musique/eval_gamma1.0_sq0.6_n1000_bge_m3.json`; `data/official_bench/2wikimultihopqa/eval_gamma1.0_sq0.6_n1000_bge_m3.json`; `data/official_bench/hotpotqa/eval_gamma1.0_sq0.6_n1000_bge_m3.json`; `docs/rebuttal/musique/k23_bge_m3_trio_audit_2026-05-12.md` |
| Strict stronger-embedder retest status | Section `sec:exp-multihop`, limitations | completed bge-m3 rows plus command-level NV retest pack and low-memory/offload evidence | bge-m3 trio completed; `docs/rebuttal/musique/k23_strict_retest_execution_pack_2026-05-12.md`; `docs/rebuttal/musique/k23_nv_lowmem_attempts_2026-05-12.md`; `docs/rebuttal/musique/k23_nv_trio_gate_2026-05-13.md`; `docs/rebuttal/musique/k23_nv_trio_secondary_audit_2026-05-13.md`; `docs/rebuttal/musique/k23_nv_reproduction_commands_2026-05-13.md`; strict `nvidia/NV-Embed-v2` full-trio run completed and passed `gate-deltas` with HDMM R@5 `0.5052` / `0.7258` / `0.9270`; secondary audit shows positive 95% CIs in all 24 dataset/baseline/cutoff cells |
| PropRAG is stronger on MuSiQue multi-hop QA | Section `sec:exp-multihop`, limitations, Appendix `app:proprag-musique` | PropRAG MuSiQue N=1000 JSON | `data/ablation/proprag/musique_n1000_contriever_no_props.json` |
| Strict NV-Embed-v2 retest is complete | Table note, Appendix `app:protocol-delta` | low-memory/offload smoke plus final strict-NV trio JSONs | local M4 OOM and first 24GB placement OOM are superseded by successful multi-GPU/offload execution; MuSiQue, 2Wiki, and Hotpot all passed gate; see `docs/rebuttal/musique/k23_nv_trio_gate_2026-05-13.md` |
| Strict NV gains have interpretable mechanisms | Section `sec:exp-multihop`, Appendix `app:protocol-delta` or mechanism discussion | per-question strict-NV wins/losses sampled without API/model calls | `docs/rebuttal/musique/k23_nv_mechanism_case_audit_2026-05-13.md`; `data/official_bench/strict_nv_mechanism_case_audit_2026-05-13.json`; 12/12 sampled HDMM wins are interpretable, mostly earlier-hit cases, while 6 H2 boundary cases are retained |
| Runtime geometry is real arccosh ranking | method/appendix | code line evidence and w/o geometry ablation | `docs/rebuttal/k50_poincare_empirical_memo_v1.md` |
| Retention is scalar, not hyperbolic embedding learning | method/appendix | formula and code explanation | `docs/rebuttal/k50_poincare_empirical_memo_v1.md` |
| LLM judge is annotation-availability driven | value method and appendix | decision tree and cross-family audit | `docs/rebuttal/k52_value_estimator_principled_rule_memo_v2_2026-04-24.md` |
| Revision is provisional | ablation/limitations/conclusion | 15-cell cosine sweep, null paired bootstrap, and NLI null | `docs/rebuttal/longmemeval/revision_provisional_pack_v1.md`; `docs/rebuttal/longmemeval/k12_revision_sweep_findings.md`; `docs/rebuttal/longmemeval/nli_revision_v2_audit.md`; existing appendix |
| LongMemEval N=100 lift is not sample-size noise | Appendix robustness note | N=500 same-source robustness run | `docs/rebuttal/longmemeval/n500_robustness_audit.md`; `data/ablation/v1_llm_n500/longmemeval_s_500k_gamma_8_hdmm_ablation_full_n500.json` |
| LongMemEval lift is stable across seeds | Section `sec:exp-ablation-table`, Appendix `app:bootstrap-ci` | 5-seed RAR stability audit | `docs/rebuttal/longmemeval_multiseed_2026-05-12.md`; `data/ablation/v1_llm_multiseed/longmemeval_multiseed_aggregate_2026-05-12.json` |
| LongMemEval gain is not recall-only | Section `sec:exp-ablation-table`, Appendix `app:bootstrap-ci` | MRR@4 / nDCG@4 audit at main `gamma=8` setting | `docs/rebuttal/longmemeval_ndcg_mrr_2026-05-12.md`; `experiments/audit/longmemeval_ndcg_mrr_audit.py` |
| LongMemEval gain improves answer-bearing context | Section `sec:exp-ablation-table`, Appendix `app:bootstrap-ci` | API-free top4 answer-string presence audit | `docs/rebuttal/longmemeval/answerability_audit_v13_n100.md`; `data/ablation/longmemeval_answerability_audit_v13_n100.json`; HDMM 0.290 vs PPR 0.180 and H2-proxy 0.190 |
| LongMemEval retrieval gain transfers to fixed answer generation | Section `sec:exp-memory` / memory-family paragraph | fixed top-4 contexts, fixed answer model, raw + sanitized generated-answer audit | `docs/rebuttal/longmemeval/downstream_answer_audit_n100_2026-05-13.md`; `docs/rebuttal/longmemeval/downstream_answer_audit_n100_sanitized_2026-05-13.md`; sanitized N=100 EM/F1: HDMM `0.130/0.208`, PPR `0.030/0.060`, H2 `0.060/0.093`; insufficient rate HDMM `0.540` vs `0.770/0.730` |
| LongMemEval gain is not one task bucket | Section `sec:exp-ablation-table`, Appendix `app:bootstrap-ci` | question-type split audit | `docs/rebuttal/longmemeval_5task_split_2026-05-12.md`; `experiments/audit/longmemeval_task_split_audit.py` |
| MemoryOS boundary on atomic recall | Appendix `app:future-work-baselines` | MemoryOS same-snapshot run and paired bootstrap | `data/ablation/memoryos/longmemeval_n100.json`; `data/ablation/memoryos/_bootstrap_hdmm_vs_memoryos.json`; `docs/rebuttal/longmemeval/memoryos_baseline_audit_2026-04-22.md` |

## Round 1 Required Grep Checks

```bash
rg -n 'all .*runtime arithmetic is Euclidean|runtime arithmetic is Euclidean / scalar' paper/main.tex
rg -n 'faithful reproduction|reproduce.*NV-Embed' paper/main.tex
rg -n 'annotation availability|decision rule|entity-free|cross-family' paper/main.tex
rg -n 'revision.*provisional|not a ranking optimizer|not.*headline' paper/main.tex
rg -n 'MRR@4|nDCG@4|five .*seeds|question type|single-session-user' paper/main.tex
rg -n 'k23-strict-retest-pack|completed trio-wide retest|cosine-conflict trigger' paper/main.tex
```

## Known Traceability Risks

- Bibliography placeholder risk is closed for the current draft:
  `paper/references.bib` and compiled `paper/main.bbl` no longer contain
  `Anonymous` entries for MemoryOS, PropRAG, or ReGraphRAG.
- Strict `NV-Embed-v2` same-runner final numbers are now available for the full
  multi-hop trio and pass gate. The manuscript must still frame published
  HippoRAG 2 numbers as external anchors, because this is the project
  same-runner evaluator rather than a claim of exact original-stack reproduction.
- The N=500 LongMemEval follow-up strengthens the overall HDMM-vs-PPR lift but
  does not support promoting N=500 mechanism ablations: `wo_value`,
  `wo_retention`, and `wo_graph` outperform full under the coarse N=500
  snapshot. Keep the N=100 W1-builder mechanism table as the main ablation and
  use N=500 only as a sample-size robustness check.
- RAR-style multiseed / MRR-nDCG / task-split / answerability audits are now
  present for LongMemEval. They strengthen the evidence chain but do not close
  the strict NV-Embed-v2 same-runner gap on the public multi-hop trio.
- MemoryOS is included only as an architecture-boundary appendix result, not as
  a main-table SOTA victory, because its hierarchical summarization is not
  designed for particle-ID recall.
- Dynamic revision is closed as honest negative/boundary evidence, not as a
  missing experiment: cosine sweep and NLI replacement both fail conventional
  significance, so the paper correctly demotes revision to a provisional safety
  mechanism.
- The bge-m3 stronger-embedder trio and strict `NV-Embed-v2` trio are both
  completed and gate-checked. The remaining K23 risk is wording scope, not
  missing evidence.
- The strict-NV mechanism audit now gives a small but concrete explanation layer:
  sampled HDMM wins mostly come from earlier gold hits, with boundary cases
  retained where H2-proxy is better. This should be used as qualitative
  mechanism support, not as a new statistical table.
- Secrets present in user-provided context are excluded from this audit and must not enter repository files.
