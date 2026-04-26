# Reviews Directory

This directory holds reviewer-facing diagnostics: mock reviews, attack lists,
page-image QA, and rebuttal packets.

## Key Files

| File / Directory | Purpose |
|---|---|
| `reviewer_dashboard.md` | Current review status and score trajectory. |
| `attack_list.md` | Active attacks that can still reduce acceptance probability. |
| `mock_reviews/` | Mock review rounds. |
| `rebuttal_packs/` | Response packets and reviewer-facing explanations. |
| `page_by_page_visual_review_round1.md` | Visual pass over the compiled PDF. |
| `page_by_page_visual_review_v21.md` | Latest V21 page-image QA after Figure 1 and theory-prediction audit integration. |
| `page_images_round*/` | Rendered page images for visual QA. |
| `page_contact_sheets_round1/` | Contact sheets for quick visual scanning. |

## Review Discipline

- Findings should be tied to exact manuscript sections or evidence artifacts.
- Do not treat a clean build as scientific readiness.
- The latest stable-95 mock review is
  `mock_reviews/mock_round_18_2026_05_17_stable95_multidim_review.md`,
  estimating 4.70--4.80/5 after TikZ Figure 1 replacement, content-boundary
  repair, and cached theory-prediction audit integration.
- The next useful review should focus on final Figure 1 typography/caption
  clarity, upload-specific packaging, and scope drift, not new heavy experiments.
- V21 page-image QA confirms that `main_review.pdf` is 10 pages, Conclusion
  begins and ends on page 8, page 9 starts with Limitations, and no table drift
  is visible. The remaining visual gap is Figure 1 small-text polish, not absence
  of an architecture figure.
