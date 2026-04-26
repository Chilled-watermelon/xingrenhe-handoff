# Paper Change Log Round 1

Date: 2026-05-11

## Intended Changes

- Move active editing from `HDMM_NeurIPS_2026/main.tex` to `paper/main.tex`.
- Patch K23/K50/K52/K12 wording in the active manuscript.
- Preserve legacy manuscript and evidence files unchanged.
- Convert the public multi-hop table to a two-column float to stop the visible table overflow found in page-image review.
- Add a main-text K23 evidence summary: bge-m3 embedder-invariance holds, PropRAG dominates MuSiQue in its native multi-hop setting, and strict NV-Embed-v2 remains a camera-ready retest rather than a claimed result.
- Follow up LongMemEval N=500 robustness: completed missing N=500
  `wo_retention`, `wo_graph`, and `wo_revision` rows plus one v3 full check;
  did not promote them to the main manuscript because the coarse N=500 snapshot
  makes mechanism ablations reverse while preserving the overall HDMM-vs-PPR
  lift.
- Replace inherited `Anonymous` bibliography placeholders for MemoryOS,
  PropRAG, and ReGraphRAG with public ACL Anthology metadata.
- Add RAR-style LongMemEval evidence hardening after user feedback that the
  experimental chain was not yet strong enough: 5-seed stability audit,
  task-type split, and MRR@4/nDCG@4 audit aligned to the main `gamma=8`
  configuration.
- Update traceability, dashboard, checklist, QA snapshot, and mock review to
  record `mock_round_4_rar` (Overall 3.45/5) and the remaining K23/page-limit
  blockers.
- Run a new strict review pass (`mock_round_5_strict`) and fix a protocol
  mismatch in the revision method: main experiments now consistently use the
  cosine-conflict trigger, while the NLI cross-encoder is described as a
  diagnostic replacement.
- Add `docs/rebuttal/musique/k23_strict_retest_execution_pack_2026-05-12.md`
  with exact bge-m3 and `NV-Embed-v2` retest commands, expected outputs, and
  acceptance gates.
- Complete the bge-m3 public multi-hop trio on the remote GPU server and add
  `docs/rebuttal/musique/k23_bge_m3_trio_audit_2026-05-12.md`: HDMM remains
  positive over PPR and H2-proxy at R@2/R@4/R@5/R@10 on MuSiQue,
  2WikiMultihopQA, and HotpotQA.

## Reviewer-Judgement Targets

- Improve Meaningful Comparison by making the HippoRAG2 proxy boundary explicit.
- Improve Soundness by separating scalar retention from runtime Poincare geodesic ranking.
- Improve Reproducibility by adding decision-rule evidence for value estimator selection.
- Improve Substance by demoting revision to a provisional safety mechanism.
- Improve experimental credibility by showing the LongMemEval gain is stable
  across seeds, not confined to a single question type, and not specific to
  Recall@k.
- Improve Soundness by eliminating a method/experiment inconsistency around the
  revision trigger.
- Improve Meaningful Comparison / Reproducibility by completing the bge-m3
  trio and narrowing the remaining K23 gap to strict `NV-Embed-v2`.

## Verification Plan

- Compile `paper/main.tex` after edits (`latexmk -pdf -interaction=nonstopmode main.tex`, passed on 2026-05-11).
- Run grep checks from `evidence/audits/traceability_round_1.md`.
- Run lints on edited markdown/tex files where available.
- Render pages 6--8 after table rewrite and visually confirm the multi-hop table no longer overflows into the right column.
- Re-run RAR audit scripts for table consistency, postgt consistency,
  task split, MRR/nDCG, and multiseed aggregation; recompile `paper/main.tex`
  and confirm no overfull boxes or undefined references remain.
- Run `experiments/summarize_official_bench.py --gate-deltas --datasets
  musique,2wikimultihopqa,hotpotqa --eval-suffix _bge_m3 --require-embedder
  BAAI/bge-m3 --no-prefer-remote --markdown` after copying remote JSONs back.
