# Page-by-Page Visual Review Round 1

Date: 2026-05-11
Input: `paper/main.pdf`, rendered to `reviews/page_images_round1/`.
Reviewer stance: EMNLP external reviewer, visual + persuasion pass.

## Executive Verdict

The current PDF is technically compilable but not visually submission-ready. The strongest scientific fixes are in place, but the paper still reads as defensive and overloaded. The main-text tables overflow, the abstract and footnotes are too dense, and the appendix looks like an internal audit dump rather than a polished supplement.

## Page Notes

| Page | Reviewer Impression | Required Fix |
|---:|---|---|
| 1 | Abstract is overlong and crammed; two footnotes on page 1 look defensive. Title says ACL submission, which is acceptable only because ACL style is reused, but this should be neutralized in file naming and dashboard. | Shorten abstract by 25-35%; move detailed protocol caveat out of abstract footnote into table notes/limitations. |
| 2 | Introduction makes the problem clear but too many caveats appear before the reader buys the contribution. Anonymous citations in Related Work are visible. | Replace unsafe references or remove them; shorten result snapshot. |
| 3 | Contributions are better, but Related Work still includes `Anonymous` citations that hurt trust. | Citation cleanup before final. |
| 4 | Method is readable; K52 decision rule is now visible. Good fix. | Add decision tree figure later; shorten prose. |
| 5 | Geometry formula is visible and useful. Transition into experiments is cramped. | Keep formula but move some algorithm prose to appendix. |
| 6 | Table 1 visibly overflows into the right margin/column. This is a hard presentation failure. | Redesign Table 1 as two smaller tables or landscape/supplement; main text should show only R@2/R@5 and anchor caveat. |
| 7 | Ablation table and reading paragraph are dense but important. | Convert ablation table into cleaner compact table/figure. |
| 8 | Discussion is too much defensive caveat; the good positioning is buried. | Compress discussion to 3 short paragraphs: where works, where not, what next. |
| 9 | Conclusion and references start too early while appendix begins same page; main/supplement boundary unclear. | Move appendix to separate supplement in final package. |
| 10-12 | Geometry appendix is mathematically dense; acceptable as supplement, not main PDF if page-limited. | Keep in supplement; ensure main paper only has minimal formula. |
| 13-18 | Protocol delta and ablation appendix look like internal logs. | Convert to polished supplement with fewer raw paths and less internal terminology. |
| 19-20 | Baseline appendix includes many raw path strings and operational notes. | Replace local paths with artifact IDs or anonymized repository references. |
| 21 | Tables are cramped and appendix ends abruptly. | Move large diagnostic tables to supplement; keep main text clean. |

## Top 5 Visual Blockers

1. Table 1 overflow on page 6.
2. Table 3/appendix tables are too wide and create overfull boxes.
3. Abstract is too long and footnote-heavy.
4. Unsafe bibliography metadata (`Anonymous`, local PDF notes) is visible.
5. Appendix contains too many raw file paths and internal process terms.

## Reviewer-Score Impact

- Soundness: improved by K50/K52/K12 patches.
- Meaningful Comparison: still capped by K23 unless a strict fair retest is added.
- Presentation: currently weak; would likely lose 0.3-0.5 overall score.
- Reproducibility: mixed; many artifacts are named, but raw local paths look unpolished.

## Next Actions

1. Run or locate the strongest available K23 fair-retetest data.
2. Redesign overflowing tables after data is final.
3. Compress abstract and introduction after experiment claims are locked.
