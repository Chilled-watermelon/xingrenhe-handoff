# Submission Directory

This directory holds the ARR / EMNLP-facing package state.

## Files

| File / Directory | Purpose |
|---|---|
| `checklist.md` | Current submission readiness checklist. |
| `arr_metadata.md` | Draft venue, route, keywords, and final system checks. |
| `upload_checklist_2026-05-16.md` | Last-mile ARR / EMNLP portal upload checklist. |
| `final_pdf/` | Staging area for the final PDF only after final QA. |

## Current Package Status

- Active source: `../paper/main.tex`
- Active full PDF: `../paper/main.pdf`
- Active review-only PDF: `../paper/main_review.pdf`
- Build status: passing.
  - Review-only packet: 10 pages, main text + references, no appendix.
- Full evidence packet: current 22-page full appendix build, including the V28
  AI-drawn Figure 1, theory-prediction audit, evidence-boundary table,
  strict-NV full-trio support, fixed-generator answer transfer, and
  thesis-compression updates.
  - Content page boundary: Conclusion begins and ends on page 8; page 9 starts
    with the required Limitations section and later References.
- Bibliography status: compiled without `Anonymous` placeholder entries.
- Packaging status: active PDFs are built in `paper/`. Fresh Round-25 user-facing
  copies are on the Desktop:
  `Amygdala_EMNLP2026_Round25_FinalQA_Review_V28_2026-05-18.pdf` and
  `Amygdala_EMNLP2026_Round25_FinalQA_Full_V28_2026-05-18.pdf`.
  Official ARR / ACLPUB guidance says long review papers allow 8 pages of
  content plus unlimited references; Limitations / optional ethics / references /
  appendices do not count toward content pages. ARR's submission form asks for a
  single PDF containing the paper, references, and any appendices; software and
  data are separate optional `.zip` / `.tgz` uploads.

## Current PDFs

- Active review-only candidate: `../paper/main_review.pdf`
- Active full-with-appendix evidence packet: `../paper/main.pdf`

## Current Readiness

- Latest recorded cold review:
  `../reviews/mock_reviews/mock_round_25_2026_05_18_final_cold_review.md`.
- Estimated state: 4.82--4.90/5, about 9.55--9.75/10 across the three strict
  reviewer personas. The central theory prediction is backed by a cached
  LongMemEval audit; temporal/path probes are conservatively scoped as mixed
  diagnostics.
- Issue-resolution status: `../docs/todo/2026-05-16_issue_resolution_matrix.md`
  maps each chief-reviewer problem to a scientist solution and execution state.
  The main-text patches now explicitly bound the value scorer, revision hook,
  fixed-answer transfer audit, and theory-prediction pilot.
- Remaining non-experimental checks: Mem0 qualitative positioning,
  score-margin instantiation audit, Round 25 cold review, final PDF QA, and
  upload-specific portal packaging, especially the ARR May 2026 requirement to
  select EMNLP 2026 as intended venue if this paper is to be committed to EMNLP.

## Finalization Rule

Only copy a PDF into `final_pdf/` after:

1. `../evidence/audits/final_submission_qa.md` says the build is clean.
2. `checklist.md` has page-limit and supplement rules resolved or explicitly
   marks the remaining official-call check.
3. The latest mock review no longer flags a blocker that changes main tables or
   headline claims.
