# Final Submission QA Snapshot

Date: 2026-05-17

## Build

- Commands: `latexmk -pdf -interaction=nonstopmode main.tex` and
  `latexmk -pdf -interaction=nonstopmode main_review.tex`
- Working directory: `paper/`
- Result: PASS
- Outputs: `paper/main.pdf`; `paper/main_review.pdf`
- Current build PDF pages: `paper/main.pdf` 21 pages;
  `paper/main_review.pdf` 10 pages. After the Figure 1 and theory-prediction
  audit pass, Conclusion begins and ends on page 8; page 9 starts with
  Limitations and References begins later on page 9.
- Latest user-facing copy:
  `/Users/ginger/Desktop/Amygdala_EMNLP2026_V22_Stable95_Review_TikZFigure_Content8_2026-05-17.pdf`
  and
  `/Users/ginger/Desktop/Amygdala_EMNLP2026_V22_Stable95_Full_TikZFigure_Content8_2026-05-17.pdf`
- Submission staging note: active PDFs are currently `paper/main_review.pdf` and
  `paper/main.pdf`; copy to `submission/final_pdf/` only after final human visual
  QA.
- Final log gate: no `Overfull \hbox`, no undefined citations, and no
  undefined references in `paper/main.log` or `paper/main_review.log`.
- Workspace entry gate: `README_EMNLP_WORKSPACE.md`, `submission/README.md`,
  `evidence/README.md`, `reviews/README.md`, and `figures/README.md` are present.

## Template

- `paper/main.tex` now uses `\documentclass[11pt]{article}` and `\usepackage[review]{acl_latex/acl}`.
- Official ACL files downloaded to `paper/acl_latex/acl.sty` and `paper/acl_latex/acl_natbib.bst`.
- A root copy of `acl_natbib.bst` is present for BibTeX resolution.
- The official style file remains unmodified, but the active `main.tex` overrides
  only the anonymous banner text so the rendered EMNLP upload candidate says
  `Anonymous EMNLP submission`. The prior ACL-branded anonymous banner is not
  present in the active PDF or desktop upload candidate.
- PDF page size is A4 (`595.276 x 841.89` pts) under the latest build.

## Grep Gates

- Dangerous K50 string `runtime arithmetic is Euclidean / scalar`: not present in active `paper/main.tex`.
- K50 corrected framing: retention is scalar; runtime retrieval uses a closed-form Poincare geodesic for ranking.
- K23 fair-comparison caveat: present in abstract, table note, limitations, conclusion, and appendix.
- K52 annotation-availability rule: present in abstract/method/appendix.
- K12 revision demotion: present in method, ablation, limitations, and conclusion.
- K12 protocol consistency: method now states the main experiments use the
  conservative cosine-conflict trigger, while the NLI cross-encoder is an
  appendix diagnostic replacement.
- K13 sample-size robustness: N=500 confirms the overall LongMemEval
  Amygdala-vs-PPR lift; N=500 mechanism rows remain scoped as a coarse-snapshot
  caveat and are not promoted to the main mechanism table.
- RAR evidence hardening: LongMemEval now has a 5-seed stability audit
  (`delta_r4` mean +0.224, 95% CI [+0.207,+0.237]), a task-type split
  showing positive R@4 deltas across the main question-type buckets, and a
  main-configuration MRR@4/nDCG@4 audit (0.254/0.155 -> 0.617/0.411).
- K14 answerability support: an API-free answer-bearing context audit shows
  Amygdala top-4 retrieval contains the gold answer string in 0.290 of questions,
  versus 0.180 for PPR and 0.190 for H2-proxy. This supports downstream
  answerability but is not claimed as generated-answer F1/EM.
- Bibliography hygiene: inherited `Anonymous` entries for MemoryOS, PropRAG,
  and ReGraphRAG were replaced with public ACL Anthology metadata; `main.bbl`
  contains no `Anonymous` references.
- Mock round 3 consistency fixes: Mem0 is consistently described as
  `infer=True` in the main table/caption/footnote path; static multi-hop gains
  are no longer attributed to an active value-governed mechanism.
- Mock round 5 strict fixes: revision-trigger wording is consistent across
  method/ablation/appendix, and K23 has a command-level strict retest pack.
- Visual QA: V11 page-image review confirms Tables 1--3 appear on page 7 in
  both review-only and full builds, Table 2 no longer drifts to the appendix
  tail, and the memory-family table is readable. V13 image review additionally
  confirms that the evidence-boundary matrix is readable in the full appendix,
  while flagging the old strict-NV blocker row as stale for V14. V21 image review
  confirms Figure 1 insertion, 10-page review-only length, Conclusion on page 8,
  and no table drift. The active V21 Figure 1 is now TikZ/vector rather than the
  smaller raster candidate.
- Evidence gates rerun cleanly: bge-m3 multi-hop trio `gate-deltas`,
  LongMemEval MRR/nDCG, LongMemEval task split, table consistency, and postgt
  protocol consistency.
- V12 baseline-boundary update: MemoryOS is integrated only as an appendix
  architecture-boundary check, with paired bootstrap Amygdala - MemoryOS
  (+0.236 R@2, +0.317 R@4; both 95% CIs strictly positive), not as an unfair
  main-table SOTA win.
- Figure package status: Figure 1 was generated through the Xiaoyun Banana path
  and selected from V24 as the best raster base. The active manuscript now uses a
  one-column TikZ/vector Figure 1 in `paper/main.tex` to avoid raster small-text
  artifacts. Generated candidates and prompts are archived under
  `figures/candidates/` and `figures/prompts/`.
- V13 table update: Appendix Table `tab:evidence-boundary` now provides the
  same evidence-boundary matrix in manuscript form, so the non-figure package
  already exposes positive, scoped, and boundary/negative evidence rows.
- Citation audit: all citation keys used by `paper/main.tex` resolve in
  `paper/references.bib`; no `Anonymous`, `TODO`, `TBD`, `PLACEHOLDER`, or `??`
  strings remain in the bibliography.

## Remaining Risks

- Final EMNLP portal packaging still needs confirmation, but the workspace now
  provides both a 10-page review-only inspection build and a 20-page full
  appendix build with content ending on page 8.
- Strict `NV-Embed-v2` same-runner retest is no longer blocked: the low-memory
  multi-GPU/offload path completed the full MuSiQue / 2WikiMultihopQA / HotpotQA
  trio, and all three pass `gate-deltas`. Amygdala R@5 is `0.5052` / `0.7258` /
  `0.9270`, compared with PPR `0.2115` / `0.4450` / `0.5145` and H2-proxy
  `0.3944` / `0.6830` / `0.6300`. A secondary paired-bootstrap audit over
  per-question rows gives positive 95% CIs in all 24 dataset/baseline/cutoff
  cells; the weakest cell is 2Wiki vs H2-proxy at R@10 with CI
  `[+0.0092,+0.0445]`.
- The latest N=500 LongMemEval follow-up did not produce a stronger main-table
  result: it supports overall sample-size robustness but not mechanism-ablation
  replacement, because coarse-snapshot N=500 ablations reverse.
- MemoryOS remains a boundary check: the low score is explained by
  hierarchical summarization losing atomic particle identifiers, so the paper
  must not overclaim a general MemoryOS defeat.
- The new RAR-style evidence block, answerability audit, strict-NV trio gate
  pass, and secondary bootstrap audit materially close K23. The remaining risk
  is wording: the paper should call this a same-runner strict embedder retest,
  while keeping published HippoRAG2 cells as external anchors.
- A command-level strict-NV reproduction pack is now present at
  `docs/rebuttal/musique/k23_nv_reproduction_commands_2026-05-13.md`, including
  remote-only warnings, gate commands, local non-heavy verifiers, and
  size/SHA256 records for JSON/log artifacts.
- A strict-NV mechanism case audit is present at
  `docs/rebuttal/musique/k23_nv_mechanism_case_audit_2026-05-13.md`: the pilot
  sampled 12 Amygdala wins and 6 H2 boundary wins; 12/12 Amygdala wins are
  interpretable, mostly as earlier-hit cases. Use this as qualitative mechanism
  support, not as an additional significance claim.
- A fixed-generator downstream answer audit is now present at
  `docs/rebuttal/longmemeval/downstream_answer_audit_n100_sanitized_2026-05-13.md`.
  With frozen top-4 contexts and sanitized scoring, Amygdala reaches EM/F1
  `0.130/0.208` versus PPR `0.030/0.060` and H2-proxy `0.060/0.093`, while
  reducing insufficient answers to `0.540` from `0.770/0.730`. This should be
  reported as scoped transfer evidence, not as a benchmark-native generation
  leaderboard claim.
- V22 stable-95 readiness:
  `reviews/mock_reviews/mock_round_18_2026_05_17_stable95_multidim_review.md`
  estimates the package at `4.70--4.80/5` (`95--96/100` internally for manuscript
  dimensions) after TikZ Figure 1 replacement, content-boundary repair, cached
  theory-prediction audit integration, and conservative scoping of mixed
  temporal/path diagnostics. The remaining checks are human portal logistics.
- Official portal / formatting check on 2026-05-16:
  EMNLP 2026 CFP confirms ARR deadline 2026-05-25 AoE, all-author reviewer
  registration deadline 2026-05-27 AoE, and EMNLP commitment deadline
  2026-08-02 AoE. For ARR May 2026, EMNLP must be selected at submission time if
  the paper is intended for EMNLP. ARR submission form confirms the PDF field is a
  single PDF containing paper, references, and appendices; software/data are
  separate optional archives capped at 200MB each. ACLPUB confirms limitations
  placement after conclusion and before references, appendices after references,
  and no style-file modifications.
- The directory is now navigable, but legacy raw artifacts still remain in
  `data/` and `docs/` by design to preserve reproduction paths.
- `reviews/mock_reviews/mock_round_9_v12_boundary_baseline.md` estimates
  Overall 3.94/5 after the MemoryOS boundary baseline and V12 figure strategy
  update. V16 supersedes that state with a completed strict-NV full trio,
  fixed-generator answer transfer, mechanism-case audit, and score-9 readiness
  review.

## Final Verdict

The paper is now a substantially stronger EMNLP working package with clean
LaTeX build hygiene, repaired bibliography metadata, explicit K23/K50/K52/K12
scope control, documented K13 robustness, RAR-style LongMemEval evidence
hardening, answerability support plus fixed-generator answer transfer evidence,
completed bge-m3 trio evidence, a completed strict-NV trio gate pass, strict-NV
secondary/mechanism audits, command-level strict-NV reproduction assets,
V11/V13/V21 page-image QA, a scoped MemoryOS boundary baseline, a V13
evidence-boundary table, V16 thesis compression, V18 theory/method
formalization, Figure 1 insertion, and a V21 theory-prediction audit with clean
10-page review-only and 21-page full builds. It is now a stable accept-leaning
package around the 9/10 band. The next judgement hinge is final Figure 1
typography/caption inspection and upload-format packaging, not new heavy
experiments.
