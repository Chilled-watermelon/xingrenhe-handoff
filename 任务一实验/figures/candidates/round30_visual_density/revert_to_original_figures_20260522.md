# Revert To Previous Figure Set

Reason:
- The deterministic vector redraws were method-faithful but visually weaker in
  the compiled paper, especially Figure 1 after single-column scaling.
- The user requested restoring the previous stronger visual versions before any
  further figure iteration.

Restored figure includes:
- Figure 1: `paper/figures/figure1_v28_candidate_3_score10.png`
- Figure 2: `paper/figures/figure2_failure_regime_mechanism_banana4k.jpg`
- Figure 3: `paper/figures/figure3_evidence_boundary_map_banana4k.jpg`
- Figure 4: `paper/figures/figure4_value_scorer_safety_banana4k.jpg`

Compile QA:
- `paper/main.pdf`: 25 pages
- Desktop PDF: `/Users/ginger/Desktop/Amygdala_EMNLP2026_submission_latest.pdf`
- `Conclusion`: page 8
- `Limitations`: page 10
- `References`: page 10
- `Anonymous EMNLP submission`: present
- `Anonymous ACL submission`: absent
- Figure labels present: Figure 1, Figure 2, Figure 3, Figure 4

Next iteration rule:
- Do not replace all figures at once.
- For each figure, first confirm the exact Banana route, then generate one
  candidate, visually inspect it, show/describe the result, and wait for user
  confirmation before moving to the next figure.
