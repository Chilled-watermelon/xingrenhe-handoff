# User Banana Figure Selection 2026-05-22

Source folder:
`/Users/ginger/Desktop/杏仁核画图`

## First-pass integrated selection

| Paper figure | Selected source | Integrated file | Rationale |
| --- | --- | --- | --- |
| Figure 1 | `图1_3.png` | `paper/figures/figure1_architecture_user_banana_r1.png` | Best architecture candidate: strong visual hierarchy, no global title, clearer value/retention/geodesic path than `图1_1`; avoids the apparent text artifact in `图1_2`. |
| Figure 2 | `图2_3.png` | `paper/figures/figure2_failure_regime_user_banana_r1.png` | Cleanest and most readable failure-regime panel; stronger single-column fit than `图2_1`; less cluttered than `图2_2`. |
| Figure 3 | `图3_1.png` | `paper/figures/figure3_evidence_boundary_user_banana_r1.png` | Only Figure 3 candidate; visually much stronger than the deterministic vector rewrite and captures claim boundary clearly. |
| Figure 4 | `图4_1.png` | `paper/figures/figure4_value_scorer_safety_user_banana_r1.png` | Only Figure 4 candidate; allowed/blocked audit is visually direct and more polished than the deterministic vector rewrite. |

## PDF QA

Compiled PDF:
- `paper/main.pdf`
- desktop copy: `/Users/ginger/Desktop/Amygdala_EMNLP2026_submission_latest.pdf`

Page checks:
- Total pages: 25
- `Anonymous EMNLP submission`: present
- `Anonymous ACL submission`: absent
- Figure 1: page 2
- Figure 2: page 5
- `Conclusion`: page 8
- `Limitations`: page 10
- `References`: page 10
- Figure 3: page 12
- Figure 4: page 21

## Visual assessment from rendered PDF pages

Figure 1:
- Current best among user candidates.
- In the PDF it is readable, but still somewhat dense.
- Next prompt edit: remove bracket-like top guides; reduce tiny sublabels under `x_i/e_i/t_i/m_i/r_i(t)`; keep no external title.

Figure 2:
- Current best among user candidates.
- In the PDF it is compact and readable.
- Next prompt edit: no need for major changes; optionally ask for slightly larger panel text and less internal border thickness.

Figure 3:
- Stronger than the previous vector rewrite, but still has too much title-like text.
- Next prompt edit: remove the global top title and quotation-style bottom sentence; make the core/support/boundary tiers more like a polished ACL/NeurIPS evidence diagram; keep the boundary boxes but reduce paragraph text.

Figure 4:
- Strong visual split and clear no-leakage story.
- Next prompt edit: remove oversized `Allowed`/`Blocked` if it wastes vertical space; make bottom guarantees slightly shorter; keep the two-column audit structure.

## Recommendation

This is a good first integrated version. For the next drawing round, do not redraw
all figures blindly. Iterate only the weakest two:
1. Figure 3: simplify title/bottom quote and reduce dense boundary text.
2. Figure 4: tighten vertical space and make it more paper-diagram-like.

Figure 1 and Figure 2 can remain unless the user wants one more focused polish pass.
