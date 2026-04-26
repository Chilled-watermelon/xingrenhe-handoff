# Figure 1 Prompt V24 — Pro 4K Fix Pass

Purpose: one focused `nano-banana-pro-4k` pass after V23.

Observed V23 problems:

- `nano-banana-2-4k`: good central structure, but Panel A duplicated cards.
- `nano-banana-pro-4k`: cleaner layout, but the red cross covered text and the
  central memory architecture was slightly too simple.

This prompt is deliberately shorter and more concrete to avoid wasting calls.

## English Prompt

Create exactly one 4K landscape academic architecture figure for an EMNLP /
NeurIPS / CVPR research paper. It must look like a clean professional vector
figure drawn in Adobe Illustrator, draw.io, or TikZ. No AI poster style.

Small title: `Amygdala Retrieval Architecture`

Use a balanced three-panel layout with pale gray-blue panel backgrounds, deep
navy outlines, muted blue graph edges, teal geodesic curves, amber value/salience
modules, and generous whitespace.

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
- Put a small red cross BESIDE the selected card, not over the text.
- Add a tiny label: `semantic match ≠ useful memory`

Panel B: `Amygdala Memory Architecture`

- This is the largest panel.
- Draw a bounded Poincare-style disk, not a 3D surface.
- Inside the disk, draw 12 memory nodes arranged around the disk and inner area.
- Connect nodes with sparse thin blue graph edges.
- Add faint radial guide lines and two smooth teal geodesic curves.
- Every memory node has two tiny badges: amber `m_i`, teal `r_i`.
- Put an amber rounded system block near the upper center of the disk:
  `Amygdala salience gate`
  sublabel: `value + retention`
- Show one compact memory-state card inside the disk:
  `z_i=(x_i,e_i,t_i,c_i,m_i,v_i,r_i(τ))`
- Label one teal curve:
  `d_geom(q,i)`

Panel C: `Retrieval Computation`

Draw three stacked boxes:

1. `Dense seed`
   `p_q from s_i(q)`

2. `Retention-weighted diffusion`
   `T^r_ij ∝ w_ij(1-r_i)`

3. `Geodesic ranking`
   `S(q,i)=λ_s s_i + λ_g π_i - λ_d d_geom`

Below them, draw `Top-k memories` as three selected cards:

- `Recent correction`
- `Stable preference`
- `High-value rare fact`

Add a thin dashed rose-gray arrow from `Top-k memories` back to Panel B labelled:
`optional conflict revision`

Hard constraints:

- No duplicate memory cards.
- No red cross covering text.
- No eye, iris, pupil, lens, biological amygdala, brain, neurons, synapses.
- No black hole, planet, orbit, gravity well, or 3D hyperbolic surface.
- No experimental numbers.
- No long paragraphs.
- No malformed extra equations.
- Keep all labels short, readable, aligned, and publication-ready.

Final target: a rigorous top-conference method figure with a concrete retrieval
failure on the left, salience-gated geodesic memory architecture in the center,
and retrieval computation/output on the right.

