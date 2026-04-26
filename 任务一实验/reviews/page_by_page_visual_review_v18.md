# V18 Page-by-Page Visual Review

Date: 2026-05-15

Reviewed files:

- `paper/main_review.pdf`
- `paper/main.pdf`

Rendered page images:

- `reviews/page_images_v18_review/`
- `reviews/page_images_v18_full/`
- `reviews/page_contact_sheets_v18_review/`
- `reviews/page_contact_sheets_v18_full/`

Reference paper for visual comparison:

- EMNLP 2025 Best Paper: Xu et al., "Infini-gram mini: Exact n-gram Search at the Internet Scale with FM-Index"
- Rendered reference images: `reviews/best_paper_reference_v18/`

## Build And Boundary

- `main_review.pdf`: 10 pages.
- `main.pdf`: 21 pages.
- Conclusion begins on page 8.
- Limitations and References begin on page 9.
- Full appendix continues through page 21.
- No overfull hbox, undefined citations, or undefined references were found in the latest LaTeX logs.

## Review-Only PDF

| Page | Visual QA |
|---:|---|
| 1 | Title, abstract, and introduction are readable. No author-identifying metadata visible. The page is text-heavy compared with the EMNLP 2025 Best Paper, which uses a first-page architecture/interface figure. Figure 1 insertion would help immediately. |
| 2 | Contributions, motivation, and related work are readable. No float issue. |
| 3 | Related work and Method start cleanly. Section transition is acceptable. |
| 4 | Formal Method page is now strong: equations for value, retention, seed distribution, transition matrix, and PPR fixed point are visible. Equation density is high but defensible for a method paper. |
| 5 | Algorithm 1 appears near the top-left and is readable. The PPR reduction proposition is visible and not too long after moving the proof sketch to the appendix. Revision is clearly separated as safety mechanism. |
| 6 | Experiment setup and Table 1 lead-in are readable. No table drift. |
| 7 | Tables 1 and 2 both appear in the experiment section. Table 1 note is dense, but this density is preferable to hiding baseline caveats. Table 2 is readable. |
| 8 | Table 3, Discussion, and Conclusion all fit. This is the tightest page. Table 3 is small but readable; Discussion is compressed and no longer pushes Conclusion to page 9. |
| 9 | Limitations and References begin here. This is acceptable under ARR-style long-paper guidance where limitations/references are outside the 8-page content body. |
| 10 | References continue cleanly. No obvious broken bibliography or placeholder metadata. |

## Full PDF Appendix

| Page Range | Visual QA |
|---|---|
| 1--10 | Matches the review-only PDF plus the transition into appendices. No main-text float is misplaced into appendix. |
| 11--12 | Geometric motivation, PPR reduction proof sketch, and appendix algorithms are readable. Algorithm blocks are compact but acceptable. |
| 13--18 | Protocol delta and strict comparison appendices are dense but consistent with supplement material. No obvious visual corruption. |
| 19--20 | Value-estimator and evidence-boundary appendix pages are readable. Table 5 evidence-boundary matrix is compact but legible. |
| 21 | Final appendix text occupies only the top portion of the page. This is not a scientific problem, but if final polish is desired, appendix material could be reflowed; not necessary before figure drawing. |

## EMNLP 2025 Best Paper Comparison

The EMNLP 2025 Best Paper, "Infini-gram mini", has three presentation advantages that Amygdala should emulate visually:

1. **First-page visual anchor.** Infini-gram mini places a concrete system/interface figure on page 1. Amygdala currently has no inserted Figure 1, so the first-page reader must parse the contribution from text alone.
2. **Large, high-signal visuals.** Its key figures/tables use large panels and clear color or structure, especially the benchmark-contamination heatmap. Amygdala's current Tables 1--3 are evidence-rich but visually dense.
3. **System claim compression.** The best-paper abstract and introduction repeatedly state crisp system numbers and released artifacts. Amygdala has a similar evidence chain, but its strongest reader-facing compression should come from Figure 1 and the evidence-boundary visual.

Amygdala's current advantage over a typical borderline paper is that the claim boundary is unusually explicit: strict NV is scoped as same-runner support, PropRAG's MuSiQue advantage is retained, revision is demoted, and downstream answer transfer is not oversold. This is reviewer-trust positive, but visually it still needs Figure 1 to become quickly legible.

## Verdict Before Figure Drawing

No new heavy experiment is recommended. Lightweight gates pass for strong baselines, strict NV values, and postgt consistency. The remaining acceptance-sensitive work is visual communication:

- Draw Figure 1 as a model architecture centered on dynamic memory states and retention-weighted graph diffusion.
- Keep revision dashed and secondary.
- Do not imply hyperbolic embedding training.
- Consider a second visual later for the evidence-boundary matrix if space allows.

