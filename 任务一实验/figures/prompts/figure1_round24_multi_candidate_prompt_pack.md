# Figure 1 Round 24 Multi-Candidate Prompt Pack

Date: 2026-05-17

Purpose: generate multiple high-ceiling Figure 1 candidates for the Amygdala
EMNLP paper, then select the strongest candidate against the current in-source
TikZ figure. The current TikZ figure is submission-safe; this prompt pack is for
raising perceived polish toward a 10/10 first impression.

Recommended model order:

1. `nano-banana-pro-4k` for final candidates.
2. `nano-banana-2-4k` for cheaper style exploration.
3. `nano-banana-hd` only as a fallback style probe.

Recommended batch:

- Generate 4 candidates total:
  - 2 with Prompt A
  - 1 with Prompt B
  - 1 with Prompt C
- If none beat the current TikZ figure in readability, keep TikZ.
- Do not insert a raster candidate unless all formulas and labels are readable
  at single-column EMNLP size.

## Selection Rubric

Score each candidate from 1 to 5 on each item:

1. Single-column readability after downscaling.
2. Clear three-stage story: similarity fails -> dynamic memory state -> Amygdala
   ranks.
3. Correct mechanism: value, retention, graph diffusion, geodesic availability.
4. No hallucinated biology: no brain, amygdala anatomy, eye, neuron, black hole,
   orbit, or 3D hyperbolic surface.
5. Formula correctness and label alignment.
6. Top-conference visual maturity: clean vector hierarchy, whitespace, muted
   palette, no AI-poster texture.

Accept only if total score >= 27/30 and no formula/readability failure.

## Prompt A — Camera-Ready Method Figure

Create one 4K landscape academic method figure for an EMNLP / NeurIPS research
paper. It must look like a polished vector figure drawn in Adobe Illustrator,
draw.io, or TikZ, not like an AI poster.

Title: `Amygdala Retrieval Architecture`

Overall layout: exactly three horizontal panels in one row, designed for a
single-column paper figure. Use clean panel backgrounds, generous whitespace,
deep navy outlines, pale blue memory graph edges, amber salience/value modules,
and teal geodesic curves. Use short readable labels only.

Panel 1 title: `Similarity fails`

- Draw a query card at the top: `query q`.
- Draw a dense seed card: `dense seed p_q from s_i(q)`.
- Draw a selected distractor card: `similar but low-value / stale`.
- Draw a needed memory card: `needed memory: rare / corrected`.
- Draw a red cross beside the distractor, not covering any text.
- Add tiny note: `semantic match ≠ useful memory`.

Panel 2 title: `Dynamic memory state`

- Draw a clean bounded Poincare-style disk, not a 3D surface.
- Inside the disk draw 8 to 10 memory nodes with sparse graph edges.
- Add small badges on only a few nodes: `m_i` for value and `r_i` for retention.
- Draw one memory-state card inside the disk:
  `z_i = (x_i, e_i, t_i, c_i, m_i, v_i, r_i)`
- Draw two smooth teal curves labelled `geodesic availability`.
- Do not crowd the center; formulas must remain readable.

Panel 3 title: `Amygdala ranks`

Draw four stacked modules:

1. `value gate m_i`
2. `retention r_i(τ)`
3. `graph diffusion T^(r)`
4. `geodesic rank d_geom`

Below them draw `top-k memories` with three selected cards:

- `recent correction`
- `stable preference`
- `high-value rare fact`

Caption-like footer inside the image, very small:
`value decides what survives · time decides what remains salient · geometry decides what is reachable`

Hard constraints:

- No biological amygdala, brain, neurons, synapses, eye, iris, lens, black hole,
  planet, orbit, gravity well, or 3D hyperbolic surface.
- No experimental numbers.
- No long paragraphs.
- No duplicate cards.
- No malformed equations.
- No tiny unreadable text.
- Keep all labels aligned and short.

Final target: a rigorous, minimalist, top-conference architecture figure that
visually proves the paper's thesis in one glance.

## Prompt B — Stronger Geodesic Visual Hierarchy

Create one 4K landscape vector method figure for a computational linguistics
paper. The figure explains a retrieval framework named `Amygdala`.

Use a refined three-panel layout:

Left panel: `PPR miss`
- Query card.
- Four retrieved memory cards.
- Top retrieved card is visually similar but stale.
- One needed memory is outside the dense top-k path.
- Use a red miss marker and a dashed gray path showing the failure.

Center panel: `Retained memory geometry`
- Large clean Poincare disk.
- Memory nodes are arranged radially.
- High-value nodes are amber, stale distractors are pale red, neutral nodes are
  blue-gray.
- Two retained graph paths should be visible.
- One teal geodesic path connects query-side seed to high-value support.
- Add compact formula labels only:
  `m_i`, `r_i(τ)`, `T^(r)`, `d_geom`.

Right panel: `Score margin`
- Show a simple score comparison:
  `support s` above `distractor c`.
- Show three margin contributors as bars:
  `+ value`, `+ retained path`, `- stale penalty`.
- Final output: `support enters top-k`.

Style constraints:

- Flat vector, matte colors, no gradients except very subtle panel shadows.
- Text must be readable at single-column size.
- No decorative science-fiction elements.
- No biological or astronomy imagery.
- No fake tables or numbers.

Final target: emphasize why Amygdala can recover a PPR miss without changing the
encoder.

## Prompt C — Casebook-Inspired Mechanism Figure

Create one 4K landscape vector figure for an EMNLP paper showing three concrete
failure/recovery patterns for long-term memory retrieval.

Layout: three vertical mini-cases from left to right, connected to a shared
Amygdala ranking module.

Mini-case 1 title: `Value`
- Query: `What size was my TV?`
- PPR retrieves generic TV advice.
- Amygdala retrieves `55-inch TV`.

Mini-case 2 title: `Temporal order`
- Query: `Which task came first?`
- PPR retrieves unrelated animal-care advice.
- Amygdala retrieves ordered farm memories.

Mini-case 3 title: `Knowledge update`
- Query: `Did the ratio change?`
- PPR retrieves old/generic recipe context.
- Amygdala retrieves updated personal fact.

Shared module on the right:
- `value gate`
- `retention`
- `graph diffusion`
- `geodesic rank`
- output: `correct top-k support`

Use toy labels only, no exact benchmark IDs. Keep the figure readable,
minimalist, and faithful. This is a conceptual mechanism illustration, not a
results chart.

Hard constraints:

- No exact private memory text.
- No numerical benchmark values.
- No biological amygdala.
- No dense paragraphs.
- Use only short labels and clean arrows.

Final target: make reviewers instantly understand that the mechanism is not a
generic reranker; it recovers different types of PPR misses.

