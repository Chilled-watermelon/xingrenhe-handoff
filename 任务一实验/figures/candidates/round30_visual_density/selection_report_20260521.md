# Round 30 Banana 4K Figure Selection Report

Generation route:
- Provider gateway: Xiaoyun API
- Model: `gemini-3-pro-image-preview` (Nano Banana Pro route)
- Endpoint family: Gemini-native `generateContent`
- Requested image config: `aspectRatio=16:9`, `imageSize=4K`
- API key: not stored in this report or in generation logs

Important correction after model probing:
- `gemini-3-pro-image-preview` is the documented Nano Banana Pro model name.
- Xiaoyun `/v1/models` does not list alias names such as `nano-banana-pro-4k`,
  `nano-banana-pro`, `nano-banana-2-4k`, or `nano-banana-2`.
- Although the generation payload requested `imageSize=4K`, the selected Round 30
  images are not 4K pixel outputs. The selected landscape candidates are
  `1376x768`; square alternatives are `2048x2048`.
- Therefore these figures should be described as Nano Banana Pro-generated
  candidates, not verified 4K-resolution figures.

Selected figures:
- Figure 2: `figure2_failure_regime_mechanism_candidate_1_gemini-3-pro-image-preview_20260521_182835.jpg`
  - Chosen because it has the clearest three-panel mechanism story, readable labels, and the least decorative clutter.
  - Actual dimensions: `1376x768`.
  - Integrated as `paper/figures/figure2_failure_regime_mechanism_banana4k.jpg`.
- Figure 3: `figure3_evidence_boundary_map_candidate_3_gemini-3-pro-image-preview_20260521_182835.jpg`
  - Chosen because its wide layout best matches a paper figure and clearly separates core evidence, diagnostic support, and boundary limitations.
  - Actual dimensions: `1376x768`.
  - Integrated as `paper/figures/figure3_evidence_boundary_map_banana4k.jpg`.
- Figure 4: `figure4_value_scorer_safety_candidate_1_gemini-3-pro-image-preview_20260521_182835.jpg`
  - Chosen because the allowed/blocked split is clean, label density is low, and the no-leakage message is immediately legible.
  - Actual dimensions: `1376x768`.
  - Integrated as `paper/figures/figure4_value_scorer_safety_banana4k.jpg`.

Round 30 scoring:

| Figure | Candidate | Actual size | Paper fit | Label readability | Claim safety | Resolution pass | Decision |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| Fig. 2 | C1 | 1376x768 | 9 | 8 | 9 | 3 | Current best composition, not 4K |
| Fig. 2 | C2 | 2048x2048 | 7 | 9 | 8 | 5 | Too square/dense for main text |
| Fig. 2 | C3 | 1376x768 | 8 | 8 | 8 | 3 | Usable but less polished |
| Fig. 3 | C1 | 1376x768 | 7 | 7 | 8 | 3 | Crowded circular layout |
| Fig. 3 | C2 | 2048x2048 | 6 | 8 | 8 | 5 | Too square and visually busy |
| Fig. 3 | C3 | 1376x768 | 9 | 8 | 9 | 3 | Current best composition, not 4K |
| Fig. 4 | C1 | 1376x768 | 9 | 9 | 9 | 3 | Cleanest safety audit, not 4K |
| Fig. 4 | C2 | 2048x2048 | 6 | 9 | 8 | 5 | Stop-sign styling is too heavy |
| Fig. 4 | C3 | 1376x768 | 8 | 8 | 8 | 3 | Usable but more decorative |

Iteration gate for the next round:
- Keep the same conceptual winners only as composition references.
- Do not call a figure "4K" unless the saved image has a long edge >= 3000 px
  or the gateway returns a verifiable 4K-resolution file.
- Score every new round on: paper fit, label readability, claim safety,
  resolution pass, and caption compatibility before integration.

Rejected candidates:
- Figure 2 candidates 2/3 were visually usable but either too square/dense or less polished in the final ranking panel.
- Figure 3 candidates 1/2 were more crowded or less suitable for a two-column academic PDF.
- Figure 4 candidates 2/3 were readable but used heavier stop-sign styling and stronger visual ornamentation.

Final PDF QA:
- Desktop copy: `/Users/ginger/Desktop/Amygdala_EMNLP2026_submission_latest.pdf`
- Total pages: 25
- Main-text page check: `Conclusion` appears on page 8.
- Required anonymity text: `Anonymous EMNLP submission` appears once; `Anonymous ACL submission` appears zero times.
- Figure labels present in final PDF: Figure 1, Figure 2, Figure 3, Figure 4.
