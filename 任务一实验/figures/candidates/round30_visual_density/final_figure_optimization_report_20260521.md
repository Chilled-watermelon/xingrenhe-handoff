# Final Figure Optimization Report

Goal: optimize all four paper figures into a consistent, publication-ready,
high-resolution visual system without random multi-candidate spending.

## Final Integrated Figures

| Figure | Final file | Output type | Preview size | Final score | Decision |
| --- | --- | --- | ---: | ---: | --- |
| Figure 1 | `paper/figures/figure1_architecture_v33_vector.pdf` | vector PDF | `5504x3072` PNG | 8.6/10 | Integrated |
| Figure 2 | `paper/figures/figure2_failure_regime_mechanism_v34_vector.pdf` | vector PDF | `5504x3072` PNG | 8.3/10 | Integrated |
| Figure 3 | `paper/figures/figure3_evidence_boundary_map_v34_vector.pdf` | vector PDF | `5504x3072` PNG | 8.4/10 | Integrated |
| Figure 4 | `paper/figures/figure4_value_scorer_safety_v34_vector.pdf` | vector PDF | `5504x3072` PNG | 8.7/10 | Integrated |

## Iteration Notes

Figure 1:
- Started from a Nano Banana Pro composition candidate.
- The paid route repeatedly returned `1376x768`, so the final version was
  reconstructed deterministically as a high-resolution vector architecture
  diagram.
- Main improvement: PPR / graph diffusion is now a secondary baseline/audit lane,
  not the hidden final ranking path.

Figure 2:
- Replaced the low-resolution stochastic figure with a cleaner three-panel vector
  diagram.
- Iterated to remove text collisions and small noisy annotations.
- Final version emphasizes: failure regime -> memory state update -> geodesic
  recovery.

Figure 3:
- Replaced a crowded ring diagram with a clearer three-tier boundary map.
- Final layout separates core evidence, diagnostic support, and boundary /
  limitation rows.
- Main improvement: claim scope is more explicit and less visually crowded.

Figure 4:
- Rebuilt as a deterministic allowed/blocked safety audit.
- Final version has cleaner alignment, larger bottom audit conclusion, and no
  decorative stop-sign clutter.

## Final PDF QA

- Final compiled PDF: `paper/main.pdf`
- Desktop copy: `/Users/ginger/Desktop/Amygdala_EMNLP2026_submission_latest.pdf`
- Total pages: 25
- `Conclusion`: page 8
- `Limitations`: page 10
- `References`: page 10
- `Anonymous EMNLP submission`: present
- `Anonymous ACL submission`: absent
- Figure labels present: Figure 1, Figure 2, Figure 3, Figure 4

## Residual Risk

- The figures are now deterministic vector reconstructions, not pure Banana 4K
  pixel outputs. This is intentional: the Xiaoyun route did not reliably return
  verified 4K pixels.
- The final visual system is more reproducible and more method-faithful than the
  low-resolution generated candidates.
