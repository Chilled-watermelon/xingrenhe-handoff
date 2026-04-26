# Figure 1 Prompt V27 — User-Methodology Multi-Round AI Figure Pack

Purpose: continue the Figure 1 visual push using the user's explicit
publication-figure methodology: read the project context, write a venue-adapted
English prompt, generate multiple AI-drawn candidates, score them strictly, and
iterate instead of accepting one or two images.

Current paper context:

- Paper: Amygdala / HDMM, a value-governed dynamic memory retrieval framework
  for long-horizon LLM agents.
- Target style: EMNLP/ACL submission, with visual quality calibrated against
  NeurIPS, CVPR, and ACM MM method figures.
- Core thesis: value decides what survives; time decides what remains salient;
  geometry decides what is reachable.
- Required story: similarity-only retrieval fails; Amygdala uses dynamic memory
  state with value, retention, graph diffusion, and geodesic ranking to recover
  useful long-horizon memories.
- Visual constraint: single-column readability in a two-column paper.

## Candidate Strategy

Generate at least four additional AI-drawn candidates for this round:

1. Two compact single-column candidates for direct manuscript replacement.
2. One cleaner minimalist candidate with fewer labels and stronger typography.
3. One polished Illustrator-style candidate that may be useful for manual cleanup
   even if not inserted directly.

Do not replace the active V26 candidate unless the new candidate is clearly
better in readability, mechanism fidelity, and scientific taste.

## English Prompt

You are an experienced scientific figure designer. Carefully read and reflect on
the following research content, then create exactly one publication-quality
scientific method figure for a top computer-science venue such as EMNLP, ACL,
NeurIPS, ACM MM, or CVPR.

Research content: the paper proposes Amygdala / HDMM, a value-governed dynamic
memory retrieval framework for long-horizon LLM agents. The method addresses
value-decoupled retrieval failures: similarity-only retrieval can return
semantically nearby but low-value or stale memories, while the needed memory may
be rare, temporally distant, corrected, or low in dense similarity. Amygdala
ranks memories using value-gated retention, retained graph diffusion, and a
bounded geodesic availability penalty. The optional conflict-revision hook is
secondary and should not dominate the figure.

Design goal: create a clean, flat-vector academic architecture diagram that
looks like it was made in Adobe Illustrator, draw.io, or carefully polished
TikZ. The figure must be rigorous, minimal, logically clear, and readable as a
single-column figure in a two-column EMNLP/ACL paper. Use the visual taste of
high-quality NeurIPS/CVPR/ACM MM system figures: restrained colors, precise
spacing, crisp typography, and no decorative clutter.

Small title: `Amygdala Retrieval Architecture`

Overall layout: three clear horizontal panels from left to right:

1. `Similarity fails`
2. `Dynamic memory state`
3. `Amygdala ranks`

Use a restrained scientific color palette:

- off-white or very pale gray background;
- deep navy or charcoal outlines;
- muted blue graph edges;
- teal geodesic paths;
- amber/orange value and retention badges;
- one small red cross only for the failed similarity retrieval.

### Panel 1: Similarity fails

Show a compact retrieval failure:

- a small card labelled `query q`;
- a card labelled `dense seed`;
- a red-outlined distractor card labelled `similar but stale`;
- a separate support card labelled `needed memory`;
- a thin arrow from query to dense seed;
- a thin arrow to the wrong distractor;
- a small red cross beside the distractor, not covering text.

Add one tiny explanatory label:

`semantic match ≠ useful memory`

### Panel 2: Dynamic memory state

Draw a flat mathematical memory-state diagram, not a biological or physics
image. Use a bounded Poincare-style disk or clean geometric memory map:

- 9 to 12 memory nodes;
- sparse graph edges;
- two teal curved geodesic paths;
- faint radial guides or concentric guides;
- only a few readable badges, not too many labels.

Include one compact state card:

`z_i=(x_i,e_i,t_i,c_i)`

and a second short line:

`m_i, v_i, r_i`

Add two small labels near the disk:

`value preserves`

`retention limits drift`

### Panel 3: Amygdala ranks

Draw a clean vertical computation stack with four boxes:

1. `value gate m_i`
2. `retention r_i(τ)`
3. `graph diffusion T^(r)`
4. `geodesic rank d_geom`

At the bottom, draw an output card:

`top-k memories`

`corrected + stable`

Add one very thin dashed return arrow labelled:

`optional conflict revision`

This dashed revision arrow must be visually secondary.

## Hard Constraints

- No biological amygdala, brain, eye, iris, neuron, synapse, anatomy, animal, or
  medical imagery.
- No black hole, planet, orbit, gravity well, 3D manifold, or physics poster
  imagery.
- No experimental numbers, no bar charts, no tables.
- No fake citations, logos, author names, venue badges, or paper screenshots.
- No long paragraphs inside the figure.
- No malformed equations. Prefer short labels over complex math.
- Do not duplicate memory cards.
- Do not let arrows, icons, crosses, or badges cover text.
- Keep all labels readable after single-column downscaling.

Final target: a rigorous top-conference scientific architecture figure for the
Amygdala paper. It should communicate the method in five seconds: similarity
fails, dynamic memory state preserves useful memories, and Amygdala ranks by
value, retention, graph diffusion, and geodesic availability.

## Negative Prompt

Avoid: AI poster, cyberpunk, neon glow, dark cinematic style, photorealistic
rendering, decorative 3D scene, biological amygdala, brain diagram, eye, iris,
neuron, synapse, black hole, orbit, planet, gravity well, fake equations, tiny
unreadable text, fake citation, fake legend, duplicated cards, random icons,
cartoon style, hand-drawn doodle style, crowded infographic.

