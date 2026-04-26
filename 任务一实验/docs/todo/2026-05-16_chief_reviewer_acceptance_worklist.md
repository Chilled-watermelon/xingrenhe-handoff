# 2026-05-16 Chief-Reviewer Acceptance Worklist

## Current Global Judgment

Reviewer-facing status: **accept-leaning weak accept to low accept**.

The paper is no longer primarily blocked by missing experiments. The evidence
chain is unusually broad for this stage: strict same-runner NV-Embed-v2 trio,
bge-m3 trio, PropRAG boundary, Mem0, MemoryOS, LongMemEval robustness, mechanism
ablations, answerability audit, and fixed-generator transfer are all documented.
The Method section also now has a real mathematical spine: dynamic memory state,
retention-weighted transition matrix, PPR fixed point, geodesic ranking, PPR
reduction proposition, and Algorithm 1.

The remaining acceptance-sensitive risks are packaging and first-impression
risks:

1. **Figure 1 is still not final.** This is the largest visible weakness. The
   current PDF is scientifically defensible but lacks a first-page visual anchor.
2. **Same-runner comparison wording must stay conservative.** The paper is safe
   only if published HippoRAG2 numbers remain external anchors and strict NV is
   described as a same-runner retest, not a full implementation reproduction.
3. **Theory is coherent but not predictive.** This is acceptable for a method
   paper, but the text should avoid implying theorem-level guarantees for answer
   quality or multi-hop reasoning.
4. **Upload logistics remain outside the manuscript.** ARR/EMNLP target, PDF
   packaging, anonymity, and final portal checks still need human confirmation.

## Today’s Long-Range Work Plan

### Phase 1 — Non-Figure Stabilization (complete / maintain)

Goal: make the paper safe even while Figure 1 is paused.

- [x] Freeze Figure 1 status as paused rather than pretending a generated draft
  passed visual QA.
- [x] Archive usable and rejected Figure 1 drafts under `figures/candidates/`.
- [x] Update `figures/README.md`, `submission/checklist.md`, and
  `evidence/audits/final_submission_qa.md` so they all say Figure 1 is not yet
  inserted.
- [x] Remove or soften high-risk wording in the main text:
  `to our knowledge`, `single principle`, `SOTA-tier`, `matches SOTA`, and
  ambiguous `absolute lift` phrasing.
- [x] Recompile both PDFs and verify page boundaries and LaTeX hygiene.

Exit criteria:

- `paper/main_review.pdf` remains 10 pages.
- Conclusion remains on page 8.
- Limitations / References begin on page 9.
- No overfull hbox, undefined references, or missing citations.

### Phase 2 — Figure 1 Recovery (blocked on better image model or manual redraw)

Goal: create a first-page visual anchor comparable in function, not necessarily
style, to strong RAG/memory papers such as HippoRAG.

Current best prompt:

- `figures/prompts/figure1_architecture_prompt_v22_hipporag_style.md`

Current candidate:

- `figures/candidates/figure1_hipporag_style_three_panel_v06_2026-05-15.png`

Rejected examples:

- `figures/candidates/rejected/figure1_rejected_ai_style_v04_2026-05-15.png`
- `figures/candidates/rejected/figure1_rejected_eye_gate_v05_2026-05-15.png`

Action when image tool becomes available:

- [ ] Use V22 prompt with a high-quality image model or manual redraw.
- [ ] Do not include full paper title or `Figure 1:` inside the image.
- [ ] Do not draw an eye, biological amygdala, brain, neuron, black hole, orbit,
  or decorative poster graph.
- [ ] Use a three-panel narrative: value-decoupled retrieval problem -> Amygdala
  memory architecture -> retrieval computation/output.
- [ ] After a candidate passes visual QA, insert into `paper/main.tex` only if it
  does not push Conclusion past page 8.

Exit criteria:

- Figure 1 is readable at two-column width.
- It explains the method in five seconds.
- It makes the first page less text-heavy.
- It does not introduce a biological or hyperbolic-encoder overclaim.

### Phase 3 — Final Reviewer Sweep (today after any figure decision)

Goal: ensure the final PDF gives reviewers no easy low-effort rejection handle.

- [ ] Re-render `main_review.pdf` page images after any figure insertion.
- [ ] Check page 1 visual balance against the EMNLP 2025 Best Paper reference.
- [ ] Confirm Tables 1--3 still appear in the intended pages and remain legible.
- [ ] Confirm Figure 1 caption says revision is optional and geometry is a ranking
  term, not hyperbolic encoder training.
- [ ] Grep for high-risk strings:
  `SOTA`, `state-of-the-art`, `to our knowledge`, `faithful reproduction`,
  `biological`, `gravity`, `black hole`, `eye`, `amygdala-inspired`.
- [ ] Rerun final LaTeX build and page-boundary check.

Exit criteria:

- No figure-induced page-limit regression.
- No new overclaim in text/caption.
- Final desktop PDFs are refreshed.

### Phase 4 — Submission / Journal Bridge

Goal: keep EMNLP and later journal paths aligned.

- [ ] Confirm ARR May / EMNLP intended-venue settings before upload.
- [x] Prepare a short upload checklist: main PDF, appendix position, anonymity,
  supplementary assets, code/data availability statement. See
  `submission/upload_checklist_2026-05-16.md`.
- [ ] If EMNLP review is negative, reuse the current package for a journal version:
  expand related work taxonomy, system design, efficiency analysis, failure cases,
  and appendix evidence into a journal-style evaluation section.

## What Not To Do Today

- Do not run heavy local experiments.
- Do not add new claims requiring new evidence.
- Do not promote revision as a headline mechanism.
- Do not claim cell-by-cell HippoRAG2 reproduction.
- Do not insert a weak Figure 1 just to have a figure.

## Current Score Estimate

- Without final Figure 1: **4.25--4.45 / 5** depending on reviewer tolerance for
  same-runner evidence and dense presentation.
- With a strong Figure 1 and clean final visual pass: **4.4--4.6 / 5** is a
  realistic accept-range target.
- A true strong-accept ceiling still depends on reviewer taste: the theory is
  coherent and useful, but not deeply predictive.

