# EMNLP 2026 Current-State Blocker Map

Date: 2026-05-11
Scope: submission-facing audit of the active HDMM manuscript and supporting evidence.

## Source Of Truth

- Active legacy manuscript: `HDMM_NeurIPS_2026/main.tex`
- Submission workspace manuscript: `paper/main.tex`
- Cold-start baseline: `docs/review/simulated_reviewer_4_5_cold_2026-04-24.md`
- Attack registry: `docs/review/attack_list_v3.md`
- Primary evidence packets:
  - `docs/rebuttal/musique/k23_writer_packet_v1.md`
  - `docs/rebuttal/k50_poincare_empirical_memo_v1.md`
  - `docs/rebuttal/k52_value_estimator_principled_rule_memo_v2_2026-04-24.md`

## Overall Status

The paper is not submission-ready in the legacy form. The latest cold-start review is Overall 2/5 Reject, with reviewer trust concentrated around four still-dangerous attack surfaces: baseline fairness, geometry framing, estimator choice, and revision over-claiming.

## Blocker Matrix

| ID | Issue | Current Risk | Required Closure | Evidence Anchor |
|---|---|---|---|---|
| K23 | HippoRAG2-style proxy / same-runner fallacy | Largely closed: bge-m3 full trio and strict `NV-Embed-v2` full trio are complete and positive | Keep published HippoRAG2 numbers as external anchors; claim same-runner strict-NV robustness, not exact original-stack reproduction | `docs/rebuttal/musique/k23_bge_m3_trio_audit_2026-05-12.md`; `docs/rebuttal/musique/k23_nv_trio_gate_2026-05-13.md`; `data/official_bench/musique/eval_gamma1.0_sq0.6_n1000_NV-Embed-v2_full_musique.json`; `data/official_bench/2wikimultihopqa/eval_gamma1.0_sq0.6_n1000_NV-Embed-v2_overnight.json`; `data/official_bench/hotpotqa/eval_gamma1.0_sq0.6_n1000_NV-Embed-v2_overnight.json`; `data/ablation/proprag/musique_n1000_contriever_no_props.json` |
| K50 | Poincare math-washing | Reopened because prior scalar disclaimer overreached | Distinguish scalar retention from runtime arccosh geodesic ranking, add appendix formula and ablation contribution | `docs/rebuttal/k50_poincare_empirical_memo_v1.md` |
| K52 | Value estimator hand-tuning | Reopened because NPMI/LLM-judge split looks benchmark-specific | Add annotation-availability decision rule, cross-family LLM judge robustness, and entity-free prompt evidence | `docs/rebuttal/k52_value_estimator_principled_rule_memo_v2_2026-04-24.md` |
| K12 | Revision module null contribution | Still dangerous if revision appears as a core contribution | Keep revision as provisional safety mechanism, not a headline ranking contributor | `docs/review/reviewer_to_scientist_pre_handoff_v1.md` |
| K13 | N=100 LongMemEval noise | Overall lift closed, mechanism extrapolation still scoped: N=500 confirms HDMM beats PPR, but N=500 mechanism ablations reverse under the coarse snapshot | Use N=500 only as sample-size robustness evidence; keep N=100 W1-builder rows as the mechanism ablation panel | `docs/rebuttal/longmemeval/n500_robustness_audit.md` |

## Pass/Fail Gates

- K23 passes for this draft only if `paper/main.tex` avoids claiming a faithful HippoRAG2 reproduction, clearly labels the NV-Embed-v2 gap, and treats the completed bge-m3 trio / PropRAG rows as supporting evidence rather than a strict NV-Embed-v2 replacement.
- K50 passes only if no sentence says all runtime arithmetic is Euclidean/scalar while the implementation still uses arccosh ranking.
- K52 passes only if estimator choice is explicitly governed by annotation availability and query structure.
- K12 passes only if abstract, contribution, method, ablation, limitations, and conclusion do not put revision on the same evidentiary footing as the three persistent mechanisms.
- K13 passes only if N=500 is described as robustness for the overall
  HDMM-vs-PPR lift, not as a replacement mechanism-ablation table.

## Immediate Action

Use `paper/main.tex` as the active editing target. Keep legacy paths intact and record all migrated assets in `MIGRATION_INDEX.md`.
