# V11 Page-Image And Table Review

Date: 2026-05-12

## Inputs

- Review-only PDF: `paper/main_review.pdf`
- Full PDF: `paper/main.pdf`
- Review key-page sheet: `reviews/page_contact_sheets_v11/review_key_pages.png`
- Full key-page sheet: `reviews/page_contact_sheets_v11/full_key_pages.png`
- Key rendered pages:
  - `reviews/page_images_v11_review/review_page_07.png`
  - `reviews/page_images_v11_full/full_page_07.png`

## Findings Before Fix

- Table 2 was delayed to the end of the full PDF because its notes were too long.
- Table 2 and Table 3 were visually present but hard to read when squeezed beside
  each other.
- Full PDF page 20--21 carried table floats that should have appeared in the
  experiment section, weakening the evidence chain for reviewers.

## Fixes Applied

- Compressed Table 2 notes and moved detailed protocol explanations back to the
  cited appendices.
- Reworked Table 2 from a compressed wide row layout into a metric-stacked layout
  with short labels (`Bench.`, `k`, `H2`, `LME-pg`).
- Recompiled both builds and confirmed Table 1 and Table 2 appear on page 7 in
  both `main_review.pdf` and `main.pdf`.

## Current Visual State

- Review-only PDF: 10 pages.
- Full PDF: 20 pages.
- Main content boundary: conclusion and limitations remain within page 8.
- Tables 1--3 are visible in the experiment section, not delayed to the appendix
  tail.
- Both LaTeX logs have no overfull hbox warnings, undefined citations, undefined
  references, or multiply-defined labels.

## Reviewer Judgment

The V11 table presentation is acceptable for review. Table 1 still carries a
long honesty note, but that note is necessary because it prevents the most
dangerous K23 misreading: treating published NV-Embed-v2 HippoRAG2 anchors as
directly comparable cells. Table 2 is now readable enough to support the
memory-family evidence block, and Table 3 makes the revision-null caveat visible
rather than hidden.
