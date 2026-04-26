# EMNLP 2026 Submission Checklist

Status legend: `[ ]` pending, `[~]` in progress, `[x]` done.

## Venue And Format

- [ ] ARR May cycle selected.
- [ ] EMNLP 2026 declared as intended venue.
- [x] Official ACL/EMNLP style files present in `paper/acl_latex/`.
- [x] `paper/main.tex` compiles under ACL/EMNLP style.
- [x] `paper/main.log` is clean of overfull hbox warnings, undefined citations,
  and undefined references; only benign float-placement warnings remain.
- [x] Anonymous submission contains no author-identifying metadata in the
  manuscript metadata; previously inherited `Anonymous` bibliography
  placeholders for MemoryOS / PropRAG / ReGraphRAG were replaced with public
  ACL Anthology metadata.
- [x] Page limit and supplementary-material rules checked against ARR
  current guidance: long papers allow up to 8 pages of content, unlimited
  limitations / optional ethics after the conclusion, unlimited references, and
  appendices after references that do not count toward the page limit. Reviewers
  are not required to consider appendices. `paper/main_review.tex` builds a
  10-page main-text+references inspection view; `paper/main.tex` is currently a
  22-page full PDF with appendices. After the V28 figure update, Conclusion
  begins and ends on page 8; page 9 starts with Limitations and later References.
- [x] Submission workspace has clear entry points:
  `README_EMNLP_WORKSPACE.md`, `submission/README.md`, `evidence/README.md`,
  `reviews/README.md`, and `figures/README.md`.

## Scientific Claims

- [x] K23 baseline scope is materially strengthened: bge-m3 trio retest and the
  strict NV-Embed-v2 full MuSiQue / 2Wiki / Hotpot trio are complete and
  gate-checked; secondary paired-bootstrap CIs are positive in all 24 checked
  dataset/baseline/cutoff cells. Published HippoRAG2 cells remain external
  anchors, not directly interchangeable reproduction cells.
- [x] K50 geometry framing distinguishes retention, embedding, and ranking.
- [x] K52 estimator choice follows annotation availability.
- [x] K12 revision is provisional, not a headline contributor; the method now
  matches the experimental cosine-conflict default and labels NLI as a
  diagnostic replacement.
- [x] K13 sample-size / stability robustness is addressed for the overall
  LongMemEval Amygdala-vs-PPR lift via N=500, 5-seed, task-split, and MRR/nDCG
  audits; N=500 mechanism ablations remain scoped as a coarse-snapshot caveat,
  not a main-table replacement.
- [x] Latest recorded cold review is
  `mock_round_25_2026_05_18_final_cold_review`, estimating 4.82--4.90/5 after
  Mem0 qualitative positioning, score-margin instantiation audit, human-readable
  casebook, first-two-page polish, and final QA.
- [x] Meaningful Comparison is no longer the main blocker: strict NV-Embed-v2,
  bge-m3, PropRAG boundary, Mem0, and MemoryOS are all scoped and traceable.

## Evidence

- [x] Main-text numbers have traceability entries for the main tables and the
  new RAR evidence block.
- [x] Raw result pointers are complete for bge-m3, PropRAG, strict NV-Embed-v2,
  Mem0, MemoryOS, and downstream answer transfer. Strict NV reproduction commands
  and checksums are documented in
  `docs/rebuttal/musique/k23_nv_reproduction_commands_2026-05-13.md`.
- [x] Citation audit complete: all `main.tex` citation keys resolve in
  `references.bib`, no `Anonymous` / placeholder entries remain, and
  bibliography compiles cleanly.
- [x] No `Anonymous` placeholder remains in `paper/references.bib` for
  MemoryOS / PropRAG / ReGraphRAG.
- [x] N=500 LongMemEval follow-up is documented without cherry-picking:
  overall Amygdala-vs-PPR lift is robust, while N=500 mechanism rows are scoped as
  coarse-snapshot caveats.
- [x] RAR-style LongMemEval evidence hardening is documented:
  `longmemeval_multiseed_2026-05-12.md`,
  `longmemeval_ndcg_mrr_2026-05-12.md`, and
  `longmemeval_5task_split_2026-05-12.md`.
- [x] Table/image QA is complete through V13:
  `reviews/page_by_page_visual_review_v11.md` records delayed-float repair, and
  `reviews/page_by_page_visual_review_v13.md` records the evidence-boundary table
  image review plus the strict NV status wording that V14 updates.
- [x] MemoryOS boundary evidence is traceable and scoped to the appendix:
  `data/ablation/memoryos/longmemeval_n100.json`,
  `data/ablation/memoryos/_bootstrap_hdmm_vs_memoryos.json`, and
  `docs/rebuttal/longmemeval/memoryos_baseline_audit_2026-04-22.md`.
- [x] Appendix evidence-boundary table added as Table `tab:evidence-boundary`,
  so the paper has a non-figure matrix of positive, scoped, and boundary/negative
  evidence rows.

## Figures

- [x] Figure prompt package updated through V28, including multi-candidate
  AI-drawn Figure 1 prompts, completed strict-NV stress test, and
  generated-answer transfer row in the evidence-boundary matrix.
- [x] Standalone Figure 1 architecture prompt prepared at
  `figures/prompts/figure1_architecture_prompt_v22_hipporag_style.md` for manual
  drawing / high-quality image generation.
- [x] Each planned figure has source data, claim, caption, and "do not draw"
  constraints.
- [x] Figure 1 is inserted as
  `paper/figures/figure1_v28_candidate_3_score10.png` in `paper/main.tex`;
  it was selected after V26/V27/V28 AI-drawn multi-candidate screening and
  page-fit QA. The build remains page-compliant.

## Final Package

- [x] PDF compiled from `paper/main.tex` (full appendix build after bge-m3 trio,
  completed strict-NV trio, fixed-generator answer transfer, V11 table fixes,
  MemoryOS boundary baseline, V13 evidence-boundary table, and V16
  thesis-compression updates).
- [x] Bibliography compiles without missing citations.
- [x] Supplement/checklist files split at build level:
  `paper/main_review.pdf` is a clean main-text+references inspection build;
  `paper/main.pdf` carries appendices after references in double-column format.
  ARR guidance says appendices should come after references in the submitted PDF
  and do not count toward page limit, but reviewers need not consider them.
- [x] Desktop user-facing Round-25 PDFs copied to
  `/Users/ginger/Desktop/Amygdala_EMNLP2026_Round25_FinalQA_Review_V28_2026-05-18.pdf`
  and
  `/Users/ginger/Desktop/Amygdala_EMNLP2026_Round25_FinalQA_Full_V28_2026-05-18.pdf`.
