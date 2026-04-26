# Figure 1 Prompt V25 — Formula Typography Polish

Purpose: one targeted `nano-banana-pro-4k` pass after V24. Do not change the
overall three-panel structure. Fix only the remaining paper-readiness issues:
formula typography, central-node crowding, and label alignment.

## What This Round Tries To Fix

- V24 is the current best visual base, but small formulas are not camera-ready.
- Panel B has a good architecture but the node badges are slightly crowded.
- Panel C needs cleaner math-like typography and more breathing room.
- We do not need a new visual metaphor, more decoration, or a different layout.

## English Prompt

Create exactly one 4K landscape academic architecture figure for an EMNLP /
NeurIPS / CVPR research paper. It must look like a clean professional vector
figure drawn in Adobe Illustrator, draw.io, or TikZ. No AI poster style.

Small title: `Amygdala Retrieval Architecture`

Use the same balanced three-panel layout as a top-conference method figure:
left narrow panel, large center panel, right narrow panel. Use pale gray-blue
panel backgrounds, deep navy outlines, muted blue graph edges, teal geodesic
curves, amber value/salience modules, and generous whitespace.

Panel A: `Retrieval Failure Case`

- Draw one query card at the top:
  `Query: What should the agent recall now?`
- Draw exactly five memory cards, no duplicates:
  1. `Similar but outdated`
  2. `Recent correction`
  3. `Stable preference`
  4. `High-value rare fact`
  5. `Contradictory old fact`
- Draw a blue arrow from the query to `Similar but outdated`.
- Put a small red cross BESIDE the selected card, never over text.
- Add a tiny label: `semantic match ≠ useful memory`

Panel B: `Amygdala Memory Architecture`

- This is the largest panel.
- Draw a bounded Poincare-style disk, not a 3D surface.
- Inside the disk, draw exactly 10 to 12 memory nodes with enough spacing.
- Connect nodes with sparse thin blue graph edges.
- Add faint radial guide lines and two smooth teal geodesic curves.
- Only some nodes need badges; avoid badge clutter.
- Use tiny amber `m_i` and teal `r_i` badges on representative nodes only.
- Put an amber rounded system block near the upper center:
  `Amygdala salience gate`
  sublabel: `value + retention`
- Show one compact memory-state card inside the disk:
  `state z_i = (x_i, e_i, t_i, c_i, m_i, v_i, r_i)`
- Label one teal curve:
  `geodesic distance d(q,i)`

Panel C: `Retrieval Computation`

Draw three clean stacked boxes with large readable math-like labels. Keep each
box spacious and do not compress symbols.

1. `Dense seed`
   `p_q from semantic score s_i(q)`

2. `Retention-weighted diffusion`
   `T_ij ∝ w_ij · (1 - r_i)`

3. `Geodesic ranking`
   `S(q,i) = λ_s s_i + λ_g π_i - λ_d d(q,i)`

Below them, draw `Top-k memories` as three selected cards:

- `Recent correction`
- `Stable preference`
- `High-value rare fact`

Add a thin dashed rose-gray arrow from `Top-k memories` back to Panel B labelled:
`optional conflict revision`

Hard constraints:

- Preserve the three-panel Figure 1 architecture.
- No duplicate memory cards.
- No red cross covering text.
- No tiny unreadable formulas.
- No malformed extra equations.
- No eye, iris, pupil, lens, biological amygdala, brain, neurons, synapses.
- No black hole, planet, orbit, gravity well, or 3D hyperbolic surface.
- No experimental numbers.
- No long paragraphs.
- Keep all labels short, readable, aligned, and publication-ready.

Final target: a rigorous top-conference method figure with a concrete retrieval
failure on the left, salience-gated geodesic memory architecture in the center,
and retrieval computation/output on the right. It should be better than V24
mainly in formula readability and layout polish, not in novelty.
