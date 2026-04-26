# EMNLP 2026 Still-Open Attack List

This is the distilled submission-facing attack list. Historical attacks remain in `docs/review/attack_list_v3.md`; this file tracks only issues that can still change reviewer judgement.

## K23: Meaningful Comparison / HippoRAG2 Proxy

- Severity: Largely closed; residual scope risk remains
- Reviewer version: The paper calls a MiniLM/OpenIE same-runner baseline "HippoRAG2-style" while HippoRAG2's published numbers use NV-Embed-v2 and a stronger stack. The comparison may be seen as a strawman.
- Current answer: The manuscript now states that the local comparison is
  same-runner only, HippoRAG2 published numbers are external anchors, the
  bge-m3 trio retest is complete and positive across R@2/R@4/R@5/R@10,
  PropRAG dominates MuSiQue in its native multi-hop setting, and the strict
  `nvidia/NV-Embed-v2` full-trio retest has passed `gate-deltas` on MuSiQue,
  2WikiMultihopQA, and HotpotQA. Amygdala R@5 is 0.5052 / 0.7258 / 0.9270 on the
  three datasets, compared with PPR 0.2115 / 0.4450 / 0.5145 and H2-proxy
  0.3944 / 0.6830 / 0.6300. A secondary paired-bootstrap audit over
  per-question rows has positive 95% CIs in all 24 dataset/baseline/cutoff
  cells.
- Remaining risk: this is still a same-runner evaluator retest rather than a
  claim of exactly reproducing every published HippoRAG2 implementation detail.
  Keep published HippoRAG2 cells as external anchors, not cells that Amygdala is
  claimed to beat directly.
- Evidence: `docs/rebuttal/musique/k23_writer_packet_v1.md`;
  `docs/rebuttal/musique/k23_bge_m3_trio_audit_2026-05-12.md`;
  `docs/rebuttal/musique/k23_nv_lowmem_attempts_2026-05-12.md`;
  `docs/rebuttal/musique/k23_nv_trio_gate_2026-05-13.md`;
  `docs/rebuttal/musique/k23_nv_trio_secondary_audit_2026-05-13.md`;
  `evidence/audits/traceability_round_1.md`

## K50: Geometry Framing / Math-Washing

- Severity: Largely closed; residual wording risk only
- Reviewer version: The Poincare appendix may be read as mathematical theater if the runtime is described as scalar-only.
- Current answer: The manuscript distinguishes scalar retention from runtime
  Poincare arccosh ranking, includes the geodesic formula, and scopes geometry
  as a ranking component rather than manifold learning.
- Evidence: `docs/rebuttal/k50_poincare_empirical_memo_v1.md`

## K52: Value Estimator Choice

- Severity: Largely closed after theory-prediction pilot
- Reviewer version: Switching among NPMI, LLM judge, and query-aware mixing looks like benchmark-specific tuning.
- Current answer: The paper now states an annotation-availability and query
  structure decision rule before results. A cached LongMemEval audit shows the
  main gain concentrates in value-decoupled PPR-miss cases, which is the central
  theory-facing prediction.
- Remaining risk: a skeptical reviewer may still see LaMP-QA query-aware mixing
  as benchmark-specific unless the decision rule reads clearly.
- Evidence: `docs/rebuttal/k52_value_estimator_principled_rule_memo_v2_2026-04-24.md`
  and `docs/rebuttal/longmemeval_theory_prediction_pilots_2026-05-16.md`

## K-FIG: Figure 1 Readability

- Severity: Medium residual polish risk
- Reviewer version: The paper now has an architecture figure, but the first
  inserted raster candidate was single-column and had small formula/panel text at
  normal reviewer zoom.
- Current answer: Figure 1 is inserted and page-compliant. A full-width raster
  trial improved readability but pushed Conclusion to page 9, so it was rejected.
  The active V21 manuscript uses an in-source one-column TikZ/vector figure,
  which is less decorative but cleaner and more camera-ready.
- Remaining risk: a visually sensitive reviewer may prefer a polished
  Illustrator redraw, but the current vector figure is no longer a raster
  legibility blocker.
- Evidence: `reviews/page_by_page_visual_review_v21.md`;
  `figures/candidates/figure1_banana_generation_review_2026-05-16.md`

## K12: Revision Null Contribution

- Severity: Medium
- Reviewer version: Revision is statistically null but still visually presented as a core contribution.
- Current answer: The manuscript treats revision as a provisional
  conflict-handling mechanism and future work, not a headline ranking contributor.
- Evidence: `docs/review/reviewer_to_scientist_pre_handoff_v1.md`

## K13: N=100 Robustness / Mechanism Ablation Scope

- Severity: Medium
- Reviewer version: LongMemEval N=100 may be too small, and N=500 follow-up
  could be read as contradicting the mechanism ablation table.
- Current answer: N=500 confirms the overall Amygdala-vs-PPR lift with tight CI,
  but N=500 mechanism rows are explicitly scoped as a coarse-snapshot caveat and
  are not promoted to the main table.
- Evidence: `docs/rebuttal/longmemeval/n500_robustness_audit.md`

## K14: Retrieval Gain vs Downstream Answerability

- Severity: Largely closed; residual scope risk remains
- Reviewer version: Recall/MRR/nDCG gains may still not improve answer quality.
- Current answer: The API-free answerability audit remains positive, and a fixed
  answer-model audit is now completed at N=100 with frozen top-4 contexts and
  sanitized scoring. Amygdala reaches EM/F1 0.130/0.208, compared with PPR
  0.030/0.060 and H2-proxy 0.060/0.093; insufficient answers drop to 0.540 from
  0.770/0.730.
- Remaining risk: This is a scoped transfer check under top-4 retrieved contexts
  and one fixed generator. It should support retrieval-to-answer transfer, not a
  benchmark-native generation leaderboard claim.
- Evidence: `docs/rebuttal/longmemeval/answerability_audit_v13_n100.md`;
  `data/ablation/longmemeval_answerability_audit_v13_n100.json`;
  `docs/rebuttal/longmemeval/downstream_answer_audit_n100_sanitized_2026-05-13.md`;
  `data/ablation/longmemeval_downstream_answer_eval_n100_sanitized_2026-05-13.json`

## Packaging: Page Limit / Supplement Split

- Severity: Lower after V11 build split and table-image QA
- Reviewer version: A long full PDF including appendices could be mistaken for a
  page-limit violation if the content boundary is not clear.
- Current answer: V11 provides a 10-page review-only inspection build and a
  20-page full-with-appendix build. The actual content boundary reaches
  Conclusion / Limitations on page 8; appendices follow references and are
  double-column. Page-image QA confirms Tables 1--3 appear in the experiment
  section instead of drifting to the appendix tail.
- Remaining risk: final EMNLP commitment portal may have upload-specific
  bundling expectations; verify at submission time.
- Evidence: `submission/checklist.md`; `evidence/audits/final_submission_qa.md`;
  `reviews/page_by_page_visual_review_v11.md`

## K49: Protocol Scope / postgt

- Severity: Medium
- Reviewer version: postgt could look cherry-picked if loose-GT is worse.
- Required answer: Frame postgt as the reference protocol, loose-GT as a diagnostic coverage-first protocol, and the gap as a precision/coverage trade-off.
- Evidence: `docs/rebuttal/musique/protocol_reference_note_v1.md`
