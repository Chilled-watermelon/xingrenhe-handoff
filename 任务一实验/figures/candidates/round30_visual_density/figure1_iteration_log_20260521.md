# Figure 1 Linear Iteration Log

Rule: one candidate per iteration. Inspect, score, then make one targeted prompt
change before generating the next candidate.

## Iteration 1

Candidate:
`figure1_architecture_candidate_1_gemini-3-pro-image-preview_20260521_232742.jpg`

Model route:
- `gemini-3-pro-image-preview`
- logged alias: `Nano Banana Pro`

Actual output:
- requested: `imageSize=4K`, `aspectRatio=16:9`
- actual dimensions: `1376x768`
- resolution gate: fail (`long edge < 3000`)

Scores:
- Method correctness: 8/10
- Paper-layout fit: 7/10
- Label readability: 8/10
- Top-conference figure style: 7/10
- Resolution pass: 0/10
- Overall: 6.0/10

Good:
- Four-stage pipeline is understandable.
- Value -> retention -> availability -> geodesic rank is visible.
- PPR / graph diffusion is correctly shown as a side lane.

Problems:
- Not verified 4K; actual image is only `1376x768`.
- Stage titles are duplicated at the bottom for stages 2 and 3.
- Bottom PPR side lane is too heavy and visually competes with the main method.
- The geodesic panel is a bit cartoon-like and should look more like a clean
  technical diagram.

Targeted next prompt change:
- Do not repeat stage titles or duplicate labels.
- Keep the PPR/audit lane as a small thin gray side note inside the canvas.
- Make the geodesic rank panel flatter and more diagrammatic.
- Preserve the same four-stage structure; do not explore a different concept.

## Iteration 2

Candidate:
`figure1_architecture_candidate_1_gemini-3-pro-image-preview_20260521_233625.jpg`

Model route:
- `gemini-3-pro-image-preview`
- logged alias: `Nano Banana Pro`

Actual output:
- requested: `imageSize=4K`, `aspectRatio=16:9`
- actual dimensions: `1376x768`
- resolution gate: fail (`long edge < 3000`)

Scores:
- Method correctness: 9/10
- Paper-layout fit: 8.5/10
- Label readability: 9/10
- Top-conference figure style: 8/10
- Resolution pass: 0/10
- Overall: 7.0/10

Good:
- Fixes duplicate stage titles.
- PPR / graph diffusion lane is visually secondary and no longer dominates.
- Four-stage method pipeline is clear and suitable for a main architecture figure.

Remaining problems:
- Still not verified 4K; actual dimensions remain `1376x768`.
- Stage labels are accurate, but the figure is slightly plain; it could use
  finer vector polish if resolution is fixed.

Targeted next action:
- Do not generate a new unrelated concept.
- Use Iteration 2 as a reference composition.
- Ask the model to redraw the same layout with sharper vector detail and actual
  high-resolution output.

## Iteration 3

Candidate:
`figure1_architecture_reference_redraw_candidate_1_gemini-3-pro-image-preview_20260521_233843.jpg`

Actual output:
- requested: `imageSize=4K`, `aspectRatio=16:9`
- actual dimensions: `1376x768`
- resolution gate: fail

Assessment:
- The redraw is nearly identical to Iteration 2 and does not solve the
  resolution problem.
- Stop paid API iteration on this route unless the gateway can return larger
  pixel outputs.

## Iteration 4: Deterministic Vector Reconstruction

Candidate:
`paper/figures/figure1_architecture_v33_vector.pdf`

Companion preview:
`paper/figures/figure1_architecture_v33_vector.png`

Actual output:
- PNG dimensions: `5504x3072`
- PDF: vector output from Matplotlib
- resolution gate: pass

Scores:
- Method correctness: 9/10
- Paper-layout fit: 8/10
- Label readability: 8/10
- Top-conference figure style: 8/10
- Resolution pass: 10/10
- Overall: 8.6/10

Decision:
- Use the deterministic vector reconstruction as the main Figure 1 candidate.
- It is more method-faithful than the previous high-resolution Banana figure
  because PPR / graph diffusion is shown as a secondary baseline/audit lane, not
  as the hidden final scoring path.
