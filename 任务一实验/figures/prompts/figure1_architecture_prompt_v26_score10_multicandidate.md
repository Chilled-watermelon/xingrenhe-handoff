# Figure 1 Prompt V26 — Score-10 Multi-Candidate Pack

Purpose: generate 4--6 high-ceiling Figure 1 candidates for the current
Amygdala paper, then select the best one by reviewer-facing criteria. This prompt
is stricter than V24/V25: it optimizes for single-column EMNLP readability,
mechanism clarity, and zero visual hallucination.

## Candidate Strategy

Generate candidates in two styles:

1. **Main-paper candidate**: one-column, compact, readable after downscaling.
2. **Polish candidate**: same content but more Illustrator-like, for possible
   manual cleanup or future full-width/slide use.

Use `nano-banana-pro-4k` first. If it repeatedly produces malformed math, try
`nano-banana-2-4k` for a cleaner diagrammatic variant.

## English Prompt

Create exactly one 4K landscape academic method figure for an EMNLP / NeurIPS /
CVPR research paper. The figure must look like a clean professional vector
diagram drawn in Adobe Illustrator, draw.io, or TikZ. It must remain readable
when placed as a **single-column figure** in a two-column ACL/EMNLP paper.

Small title: `Amygdala Retrieval Architecture`

Overall layout: three horizontal panels with clear visual hierarchy:

- Left panel: `Similarity fails`
- Center panel: `Dynamic memory state`
- Right panel: `Amygdala ranks`

Use a restrained top-conference palette:

- off-white or very pale gray background;
- deep navy outlines;
- muted blue graph edges;
- teal geodesic curves;
- amber/orange value and retention modules;
- one small red cross for the failed similarity-only retrieval.

No dark poster style, no photorealistic rendering, no gradients that hurt print
readability, no 3D scene.

### Left Panel: Similarity fails

Draw a compact failure example:

- top card: `query q`
- second card: `dense seed p_q from s_i(q)`
- third card, outlined red: `similar but low-value / stale`
- fourth card: `needed memory: rare / corrected`
- arrow from query to dense seed;
- arrow from dense seed to the wrong similar memory;
- a small red cross beside the wrong memory, never covering text.

Tiny side label: `semantic match ≠ useful memory`

### Center Panel: Dynamic memory state

Draw a bounded Poincare-style disk, but keep it flat and schematic. It should
look like a mathematical memory state diagram, not a physics or biology image.

Inside the disk:

- 9 to 12 memory nodes;
- sparse graph edges;
- two teal curved geodesic paths;
- faint concentric rings or radial guides;
- only a few node badges, not every node.

Central state card:

`z_i=(x_i,e_i,t_i,c_i)`  
`m_i, v_i, r_i`

Use badges:

- amber `m_i` for value;
- teal `r_i` for retention.

Add small text near the disk:

`value preserves`

and

`retention bounds drift`

### Right Panel: Amygdala ranks

Draw a vertical computation stack with four readable boxes:

1. `value gate m_i`
2. `retention r_i(τ)`
3. `graph diffusion T^(r)`
4. `geodesic rank d_geom`

At the bottom, draw a clean output card:

`top-k memories`  
`corrected + stable`

Add one thin dashed return arrow labelled:

`optional conflict revision`

The dashed arrow must be visually secondary.

## Hard Constraints

- No biological amygdala, brain, eye, iris, neurons, synapses, anatomy, or animal
  imagery.
- No black hole, orbit, planet, gravity well, or 3D hyperbolic surface.
- No experimental numbers, no tables, no bar charts.
- No fake citations, no author names, no conference logos.
- No paragraphs inside the figure.
- No malformed equations. Prefer short labels over complex formulas.
- Do not duplicate memory cards.
- Do not cover text with arrows, crosses, icons, or badges.
- All labels must remain readable after single-column downscaling.

## Success Criteria

A strong candidate must satisfy all of these:

1. A reviewer can understand the method in 5 seconds:
   similarity fails -> dynamic state -> Amygdala ranks.
2. The center panel looks like a memory-state / geodesic retrieval mechanism, not
   generic neural-network art.
3. The right panel makes value, retention, graph diffusion, and geodesic ranking
   visibly separate.
4. The figure has top-conference polish but still feels scientific and minimal.
5. It improves over the current TikZ figure without risking formula or text
   hallucination.

## Negative Prompt

Avoid: AI poster, cyberpunk, glowing neon, 3D render, photorealism, biological
amygdala, brain diagram, eye, iris, neuron, synapse, black hole, planet, orbit,
gravity well, 3D manifold, dense unreadable formulas, tiny text, fake legend,
fake citation, duplicate cards, random icons, decorative clutter, screenshots,
hand-drawn style, cartoon style.

