# EMNLP 2026 Reviewer Dashboard

Date: 2026-05-21
Active manuscript: `paper/main.tex`

## Submission Target

- Venue: EMNLP 2026 main conference via ARR May cycle
- Deadline: 2026-05-25 AoE
- Current template status: ACL/EMNLP review style; `paper/main.tex` compiles cleanly.

## Current Cold-Start Score

| Mock | Date | Overall | Decision | Main Reason |
|---|---:|---:|---|---|
| `mock_v4.5-cold` | 2026-04-24 | 2/5 | Reject | comparison fairness, geometry framing, LLM judge brittleness |
| current working package | 2026-05-12 | not re-scored | needs cold mock | K23 bge-m3 trio completed, K50/K52/K12 patched, K13 scoped, build/bib clean |
| `mock_round_3` | 2026-05-12 | 3.2/5 | borderline | fixed Mem0 protocol contradiction, multi-hop mechanism attribution, and stale traceability risk |
| `mock_round_4_rar` | 2026-05-12 | 3.45/5 | high borderline | RAR-style LongMemEval evidence added: 5-seed stability, task split, MRR/nDCG, refreshed traceability |
| `mock_round_5_strict` | 2026-05-12 | 3.52/5 | weak accept | fixed revision-trigger protocol mismatch and added K23 strict retest execution pack |
| `mock_round_6_v6_bgem3_nv_blocker` | 2026-05-12 | 3.68/5 | stronger weak accept | completed bge-m3 public trio; historical NV-Embed-v2 placement OOM logged |
| `mock_round_7_v9_packaging_sanity` | 2026-05-12 | 3.72/5 | stronger weak accept | page-limit packaging risk reduced with review-only and full builds |
| `mock_round_8_v11_table_evidence_review` | 2026-05-12 | 3.86/5 | strong weak accept / borderline accept | table-image QA fixed delayed floats; lightweight evidence gates rerun cleanly |
| `mock_round_9_v12_boundary_baseline` | 2026-05-12 | 3.94/5 | very close weak accept / low accept | MemoryOS boundary baseline integrated safely; V12 figure strategy upgraded |
| `mock_round_10_v14_active_nv_answerability` | 2026-05-12 | 4.04/5 | low accept, still fragile | stale NV blocker wording removed; answer-bearing context audit added; strict NV full result still pending |
| current V15 working state | 2026-05-13 | not re-scored | strong 4+ candidate | strict NV-Embed-v2 full trio passed gate and secondary bootstrap audit is positive in all 24 cells |
| `mock_round_11_v16_score9_readiness` | 2026-05-13 | 4.62/5 | accept / near-strong accept | strict NV full trio, strong baselines, fixed-generator answer transfer, mechanism cases, reproducibility pack, and thesis compression integrated |
| `mock_round_12_v17_final_package_review` | 2026-05-13 | 4.70/5 | accept / strong accept boundary | V17 PDFs staged, workspace/Desktop final package organized, figure prompt package updated, and remaining risks reduced to visual QA plus upload logistics |
| `mock_round_13_theory_upgrade_review` | 2026-05-15 | 4.25--4.40/5 | accept-leaning weak accept under theory-focused review | Method now has unified memory state, matrix-form retrieval, PPR reduction proposition, Algorithm 1, and de-physicalized appendix; remaining risks are visual polish and same-runner framing |
| `mock_round_14_2026_05_16_chief_reviewer_global` | 2026-05-16 | 4.30--4.50/5 | accept-leaning weak accept / low accept | Whole-project review after Amygdala rename and wording polish; experiments/evidence are no longer the blocker, but Figure 1 and final upload packaging remain acceptance-sensitive |
| `mock_round_15_2026_05_16_fresh_theory_review` | 2026-05-16 | 4.20--4.35/5 | theory-first accept-leaning, not stable 9/10 | Fresh cold-start theory review: method is coherent but still needed a stronger unifying principle; main text now adds expected contextual utility under temporal drift and graph reachability plus falsifiable prediction framing |
| `mock_round_16_2026_05_16_with_figure1_fresh_review` | 2026-05-16 | 4.45--4.60/5 | accept-leaning, close to stable accept | Fresh review after inserting Figure 1 and restoring page budget; remaining lift is pilot-backed theory prediction analysis, not broad new experiments |
| `mock_round_17_2026_05_16_theory_pilot_stable9_review` | 2026-05-16 | 4.55--4.70/5 | accept / near-strong accept boundary | Fresh review after cached theory-prediction pilot: value-decoupled PPR-miss bucket supports the central theory, while temporal/path probes are honestly scoped as mixed diagnostics |
| `mock_round_18_2026_05_17_stable95_multidim_review` | 2026-05-17 | 4.70--4.80/5 | accept / strong-accept leaning | Stable-95 multidimensional review after TikZ Figure 1 replacement, conclusion fully ending on page 8, and delivery-state cleanup |
| `mock_round_19_2026_05_17_chief_ac_brutal_review` | 2026-05-17 | 4.0/5 | weak accept / accept-leaning under hostile AC read | Deliberately brutal review: main remaining risks are composite-reranker novelty, LLM-judged value leakage perception, postgt protocol suspicion, Mem0 statistical tie, and lack of one concrete mechanism trace |
| `mock_round_20_2026_05_17_six_issue_scientist_review` | 2026-05-17 | 4.45--4.60/5 | clear accept / near strong-accept boundary | Six Round-19 attacks patched with cached mechanism trace, memory-only value-scorer leakage statement, Mem0 positioning table, theory-status table, scoped fixed-answer caveat, and clean page/log QA |
| `mock_round_21_2026_05_17_conditioned_theory_casebook_review` | 2026-05-17 | 4.65--4.75/5 | accept / plausible strong-accept from mechanism-focused reviewer | Conditioned theory audit, three-case mechanism gallery, and score-margin certificate upgrade H2/H3 from coarse mixed diagnostics to conditional support inside the predicted failure regime |
| `mock_round_22_2026_05_17_water_squeezed_97_push_review` | 2026-05-17 | 4.75--4.85/5 | strong accept candidate; 9.5--9.7/10 but not fully stable across all reviewer types | Main text water squeezed: defensive caveats compressed, conditioned mechanism evidence surfaced, score-margin certificate surfaced, evidence values machine-checked, and clean build/page QA preserved |
| `mock_round_23_2026_05_17_visual_narrative_97_review` | 2026-05-17 | 4.80--4.88/5 | strong accept candidate; 9.6--9.75/10 for mechanism-oriented reviewers | Figure 1 visual hierarchy improved, first-two-page story less defensive, mechanism evidence visible early, and full/review PDFs remain clean and page-compliant |
| `mock_round_25_2026_05_18_final_cold_review` | 2026-05-18 | 4.82--4.90/5 | strong accept / high accept depending on reviewer taste | Final three-persona cold review after V28 checklist sync, Mem0 qualitative audit, score-margin instantiation audit, human-readable casebook, first-two-page polish, and clean final PDF QA |
| `mock_round_26_2026_05_18_strong_paper_reinforcement_review` | 2026-05-18 | 3.8/5 | weak accept / borderline accept under reset-harsh AC standard | Rebased to the independent 3.25/5 harsh review standard; added falsifiable failure-regime framing, gamma-8 exact score traces, 100-question Mem0 boundary study, revision demotion, and narrower LongMemEval-centered narrative |
| `mock_round_27_2026_05_18_independent_reviewer_repair_review` | 2026-05-18 | 3.7/5 | high borderline / weak accept under 3.2 reset standard | Repaired the independent-review score drop by aligning formula vs. implementation, narrowing the main claim to LongMemEval, bounding the LLM value snapshot, surfacing Mem0 boundary results in main text, and removing revision from co-equal contribution status |
| `mock_round_28_2026_05_18_45_sprint_fresh_review` | 2026-05-18 | 4.10/5 | weak accept / low accept under strict AC read | 4.5 sprint: failed general-score gate handled by single-track `S_LME`; LaMP-QA second-source slice added; value scorer reframed as memory-state channel with cross-LLM robustness; Mem0 rewritten as complementary boundary; revision compressed to non-core hook |
| `mock_round_29_2026_05_21_system_refinement_review` | 2026-05-21 | 4.28/5 | accept-leaning weak accept / stable low accept | Round 29 system refinement: added LaMP-QA slice robustness audit, Amygdala mechanism-flow sanity evidence, clearer scorer decision rule, reduced main-text dossier feel, and caption-protected Figure 1 against graph-diffusion/composite-score confusion |

## Open High-Risk Issues

| Priority | ID | Status | Owner File | Next Manuscript Action |
|---:|---|---|---|---|
| 1 | Figure 1 / first-page visual anchor | V28 AI-drawn figure selected after multi-candidate screening; Round 29 caption now protects against graph-diffusion/composite-score confusion | `paper/main.tex`; `reviews/figure1_round29_method_consistency_audit_2026-05-21.md`; `figures/prompts/figure1_architecture_prompt_v29_round29_method_consistency.md` | Human portal zoom check only; if redrawing, use V29 prompt to demote graph diffusion to baseline/audit substrate. |
| 2 | Upload logistics | not yet human-confirmed in ARR/EMNLP portal | `submission/upload_checklist_2026-05-16.md`; `submission/arr_metadata.md`; `submission/checklist.md` | Confirm route, appendix upload convention, anonymity, and supplementary/code fields before submission. |
| 3 | K23 comparison scope | materially strengthened; strict NV full trio passed gate with positive bootstrap CIs | `evidence/audits/traceability_round_1.md`; `docs/rebuttal/musique/k23_bge_m3_trio_audit_2026-05-12.md`; `docs/rebuttal/musique/k23_nv_trio_gate_2026-05-13.md`; `docs/rebuttal/musique/k23_nv_trio_secondary_audit_2026-05-13.md` | Preserve published HippoRAG2 cells as external anchors and strict NV as same-runner retest. |
| 4 | Theory depth / value scorer / fixed-answer transfer | upgraded and audited: headline scoring is now single-track `S_LME` after a failed general-score gate; value-decoupled PPR-miss prediction is supported on LongMemEval and a slice-level LaMP-QA second-source audit; value scorer is a memory-state channel with cross-LLM robustness and a clearer decision rule; mechanism-flow evidence shows value affects retention/availability rather than an additive final score; Mem0 is framed as a complementary boundary rather than a defeat | `paper/main.tex`; `docs/rebuttal/longmemeval_mechanism_casebook_2026-05-17.md`; `docs/rebuttal/longmemeval/score_margin_exact_trace_2026-05-18.md`; `docs/rebuttal/longmemeval/general_score_gate_2026-05-18.md`; `docs/rebuttal/round29_lampqa_slice_robustness_2026-05-21.md`; `docs/rebuttal/longmemeval/round29_mechanism_flow_sanity_2026-05-21.md`; `docs/rebuttal/longmemeval/value_scorer_robustness_2026-05-18.md`; `docs/rebuttal/longmemeval/mem0_boundary_study_2026-05-18.md`; `reviews/mock_reviews/mock_round_29_2026_05_21_system_refinement_review.md` | Preserve the narrowed single-score mechanism claim; do not re-promote general retained-graph scoring or extension benchmarks into the main novelty claim. |
| 5 | K12 revision | patched, lower risk; explicitly demoted after negative/marginal revision evidence | `paper/main.tex`; `docs/rebuttal/longmemeval/revision_demotion_decision_2026-05-18.md`; `docs/todo/2026-05-16_issue_resolution_matrix.md` | Keep revision as optional/provisional future-state maintenance hook, not headline-ranking contributor. |

## Review Loop Definition

Each loop must produce:

- `reviews/mock_reviews/mock_round_N.md`
- `reviews/attack_list.md`
- `evidence/audits/traceability_round_N.md`
- `paper/change_log_round_N.md`
- `reviews/rebuttal_packs/rebuttal_round_N.md`

## Daily Board

| Day | Goal | Exit Criteria | Status |
|---:|---|---|---|
| 1 | Current-state audit and dashboard | blocker map, dashboard, migration index | done |
| 2 | Directory migration and manuscript stabilization | active paper workspace builds | done |
| 3 | Baseline fairness closure | K23 is defensible limitation | upgraded: bge-m3 trio complete; strict NV trio gate passed |
| 4 | Geometry/value estimator closure | K50/K52 text and evidence in paper | done, needs cold mock |
| 5 | Revision demotion | K12 no longer reads as core contribution | done |
| 6 | ACL/EMNLP template migration | paper compiles in ACL style | done |
| 7 | Cold mock round 1 | Overall at least 3/5 | done: mock_round_3 estimates 3.2/5 |
| 8-10 | RAR evidence hardening | multiseed, task split, MRR/nDCG, traceability | done: mock_round_4_rar |
| 11 | Figure prompt package | prompts, captions, source data listed | pending |
| 12 | Citation audit | no unverified new citation in final bibliography | pending |
| 13 | Cold mock round 2 | Overall about 3.5/5; Meaningful Comparison at least 3 | done: `mock_round_5_strict` estimates 3.52/5 |
| 13b | Cold mock after bge-m3 trio | Overall improves if K23 evidence is real | done: `mock_round_6_v6_bgem3_nv_blocker` estimates 3.68/5 |
| 14-18 | Final QA | traceability, anonymity, page, ARR metadata pass | done through V13: clean logs, table-image QA, bge-m3/LongMemEval gates rerun, evidence-boundary table image reviewed |
| 19-20 | Buffer and final mock | only blocking defects changed | active: mock_round_14 estimates 4.30--4.50/5; remaining lever is a strong Figure 1 / final visual QA plus upload-format check, not new heavy experiments |
| 21 | 2026-05-16 chief-reviewer worklist | long-range today plan with concrete exit criteria | active: `docs/todo/2026-05-16_chief_reviewer_acceptance_worklist.md` |
| 22 | 2026-05-16 issue-resolution matrix | every chief-reviewer issue has a scientist solution, execution checklist, and status | active: `docs/todo/2026-05-16_issue_resolution_matrix.md`; non-figure manuscript patches applied |
| 23 | 2026-05-16 theory-first closed loop | fresh theory review, reconstruction, memory methodology, and first manuscript theory patch | active: `reviews/mock_reviews/mock_round_15_2026_05_16_fresh_theory_review.md`; `docs/plans/2026-05-16_theory_first_closed_loop_methodology.md`; build clean with Conclusion on page 8 |
| 24 | 2026-05-16 Figure 1 insertion loop | best Banana Figure 1 inserted, Related Work compressed, PDF remains compliant, fresh score updated | done: `mock_round_16_2026_05_16_with_figure1_fresh_review`; Desktop PDFs staged as V20 WithFigure1 |
| 25 | 2026-05-16 theory-prediction pilot loop | cached LongMemEval pilot validates value-decoupling prediction, scopes H2/H3 as mixed, and moves fresh score to 4.55--4.70/5 | done: `data/ablation/longmemeval_theory_prediction_pilots_2026-05-16.json`; `docs/rebuttal/longmemeval_theory_prediction_pilots_2026-05-16.md`; `mock_round_17_2026_05_16_theory_pilot_stable9_review.md` |
| 26 | 2026-05-17 stable-95 cleanup loop | replaced raster Figure 1 with page-compliant TikZ/vector figure, compressed conclusion so content ends on page 8, refreshed stale delivery docs | done: `reviews/page_by_page_visual_review_v21.md`; `mock_round_18_2026_05_17_stable95_multidim_review.md` |
| 27 | 2026-05-17 six-issue scientist loop | Round-19 hostile AC attacks addressed with real mechanism trace, leakage audit wording, Mem0 tie positioning, answer-transfer caveat, page/log QA, and fresh strict score | done: `docs/todo/2026-05-17_six_issue_scientist_resolution_plan.md`; `reviews/mock_reviews/mock_round_20_2026_05_17_six_issue_scientist_review.md` |
| 28 | 2026-05-17 conditioned theory loop | cached conditional diagnostics and score-margin certificate added; mechanism evidence now covers value, temporal order, and knowledge update traces | done: `data/ablation/longmemeval_conditioned_mechanism_casebook_2026-05-17.json`; `reviews/mock_reviews/mock_round_21_2026_05_17_conditioned_theory_casebook_review.md` |
| 29 | 2026-05-17 water-squeezed 9.7 push | abstract/introduction/discussion compressed; conditioned PPR-miss evidence and score-margin certificate surfaced in main text; evidence and PDF QA pass | done: `docs/todo/2026-05-17_round22_97_target_workplan.md`; `reviews/mock_reviews/mock_round_22_2026_05_17_water_squeezed_97_push_review.md` |
| 30 | 2026-05-17 visual/narrative 9.7 push | Figure 1 TikZ hierarchy polished and first two pages visually reviewed; clean build maintained; fresh score enters 9.6--9.75/10 range | done: `reviews/page_by_page_visual_review_round23.md`; `reviews/mock_reviews/mock_round_23_2026_05_17_visual_narrative_97_review.md` |
| 31 | 2026-05-18 final acceptance QA | Mem0 qualitative comparison, score-margin instantiation audit, human-readable casebook, first-page polish, Round 25 cold review, and final PDF/log/page QA | done: `docs/rebuttal/longmemeval/mem0_qualitative_failure_modes_2026-05-18.md`; `docs/rebuttal/longmemeval/score_margin_instantiation_audit_2026-05-18.md`; `reviews/mock_reviews/mock_round_25_2026_05_18_final_cold_review.md`; `reviews/final_qa_2026-05-18.md` |
| 32 | 2026-05-18 strong-paper reinforcement from 3.25 baseline | novelty reframed around falsifiable failure regimes; exact gamma-8 trace generated; Mem0 full boundary study added; revision demoted; main narrative narrowed; fresh harsh review rebased to 3.8/5 | done: `data/ablation/longmemeval_score_trace_casebook_2026-05-18.json`; `docs/rebuttal/longmemeval/score_margin_exact_trace_2026-05-18.md`; Mem0/Amygdala boundary JSON artifact; `docs/rebuttal/longmemeval/mem0_boundary_study_2026-05-18.md`; `docs/rebuttal/longmemeval/revision_demotion_decision_2026-05-18.md`; `reviews/mock_reviews/mock_round_26_2026_05_18_strong_paper_reinforcement_review.md` |
| 33 | 2026-05-18 independent-review score-drop repair | repaired the 3.2/5 independent-review failure by making `S_LME=-d_geom` explicit, narrowing claims, de-risking the LLM value snapshot, surfacing Mem0 boundary results, demoting revision, and restoring the PDF to 22 pages | done: `paper/main.tex`; `reviews/mock_reviews/mock_round_27_2026_05_18_independent_reviewer_repair_review.md` |
| 34 | 2026-05-18 4.5-point sprint | tested general retained-graph score and demoted it after R@4 0.168 gate failure; added LaMP-QA second-source value-decoupled slice; added value-scorer robustness audit; rewrote Mem0 as complementary boundary; compressed revision; clean build remains 22 pages; fresh strict review reaches 4.10/5 | done: `experiments/audit/general_score_gate_longmemeval.py`; `experiments/audit/second_source_value_decoupled_slice.py`; `experiments/audit/value_scorer_robustness_audit.py`; `paper/main.tex`; `reviews/mock_reviews/mock_round_28_2026_05_18_45_sprint_fresh_review.md` |
| 35 | 2026-05-21 system refinement loop | produced fresh Round 29 attack list; added LaMP-QA slice robustness and LongMemEval mechanism-flow audits; refined main text around value-to-retention-to-availability spine; audited Figure 1; clean build remains 22 pages; fresh strict review reaches 4.28/5 | done: `reviews/attack_list_round29_2026-05-21.md`; `experiments/audit/round29_light_audits.py`; `docs/rebuttal/round29_lampqa_slice_robustness_2026-05-21.md`; `docs/rebuttal/longmemeval/round29_mechanism_flow_sanity_2026-05-21.md`; `reviews/figure1_round29_method_consistency_audit_2026-05-21.md`; `reviews/mock_reviews/mock_round_29_2026_05_21_system_refinement_review.md` |

## Safety Notes

- Secrets in user-provided plan context are not copied here.
- Large raw artifacts stay in legacy `data/` until specifically needed.
- Use `README_EMNLP_WORKSPACE.md` as the current directory entry point.
