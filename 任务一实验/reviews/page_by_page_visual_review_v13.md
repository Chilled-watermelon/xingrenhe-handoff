# V13 Page-Image And Table Review

Date: 2026-05-12

## Inputs

- Review-only PDF: `paper/main_review.pdf`
- Full PDF: `paper/main.pdf`
- Review contact sheet: `reviews/page_contact_sheets_v13/review_key_pages.png`
- Full contact sheet: `reviews/page_contact_sheets_v13/full_key_pages.png`
- Key rendered pages:
  - `reviews/page_images_v13_review/review_page_07.png`
  - `reviews/page_images_v13_full/full_page_20.png`

## Visual Findings

- Review page 7 keeps Tables 1--3 in the experiment section. The three tables are
  small but readable at page scale, and none of them drift to the appendix tail.
- The main content boundary still holds: discussion/conclusion/limitations remain
  within the review-only build before references.
- Full page 20 shows Appendix Table 5, the evidence-boundary matrix. The table is
  readable and successfully separates positive, scoped, negative, and blocked
  evidence rows.
- LaTeX critical gates are clean for both builds: no overfull hbox, undefined
  citation/reference, or multiply-defined-label warnings were found in
  `paper/main.log` or `paper/main_review.log`.

## Strict Reviewer Judgment

The V13 table layout is reviewable and stronger than V11 because the appendix now
has a single evidence-boundary table. However, the `Strict NV retest` row is no
longer current: a low-memory multi-GPU/offload path has since loaded
`nvidia/NV-Embed-v2`, completed an engineering smoke build/eval on a small
MuSiQue subset, and launched the full MuSiQue strict NV run. V14 must replace
the old blocker wording with either completed full-corpus results or an
up-to-date execution-status row.
