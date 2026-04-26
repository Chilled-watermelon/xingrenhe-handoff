# Figure 1 Prompt V28 — Hybrid Iteration from V26 Winner + V27 Best Alternative

Purpose: iterate after V27. The active V26 figure remains stronger overall, while
V27 candidate 1 has cleaner spacing. V28 should combine V26's large typography
and strong panel hierarchy with V27 candidate 1's clean layout. It must not make
the needed-memory card look disconnected.

## English Prompt

You are an experienced scientific figure designer creating a publication-quality
method figure for an EMNLP / ACL paper, visually calibrated to NeurIPS, CVPR, and
ACM MM scientific figures. Carefully reflect on the paper context before drawing:
Amygdala / HDMM is a value-governed dynamic memory retrieval framework for
long-horizon LLM agents. It fixes value-decoupled retrieval failures where
similarity-only retrieval finds semantically nearby but low-value or stale
distractors, while the useful memory is rare, temporally distant, corrected, or
lower in dense similarity. Amygdala ranks memories through value-gated retention,
retained graph diffusion, and a bounded geodesic availability penalty. Optional
conflict revision is secondary.

Create exactly one 4K landscape flat-vector academic architecture figure. It
must look like a polished Adobe Illustrator / draw.io / TikZ diagram, not a
poster. It must remain readable as a single-column figure in a two-column NLP
paper.

Small centered title: `Amygdala Retrieval Architecture`

Use three horizontal panels with bold readable panel titles:

1. `Similarity fails`
2. `Dynamic memory state`
3. `Amygdala ranks`

Visual style:

- off-white / pale gray background;
- deep navy outlines and text;
- muted blue graph edges;
- teal geodesic paths;
- amber badges for value;
- teal badges for retention;
- one small red cross for failed similarity retrieval.

### Panel 1: Similarity fails

This panel must clearly show the causal failure and the correct alternative:

- top card: `query q`;
- middle card: `dense seed p_q`;
- red-outlined distractor card: `similar but low-value / stale`;
- separate support card: `needed memory: rare / corrected`;
- arrow from `query q` to `dense seed p_q`;
- arrow from `dense seed p_q` to the wrong distractor;
- a visibly different, lightly dashed or faint alternative arrow from `query q`
  toward `needed memory: rare / corrected`, showing that it is the desired
  support memory even though similarity missed it;
- small red cross beside the distractor, never covering text.

Keep labels large. Do not let this panel become tiny or disconnected.

Tiny side label:

`semantic match ≠ useful memory`

### Panel 2: Dynamic memory state

Draw a bounded geometric memory map / Poincare-style disk, flat and schematic:

- 9 to 12 memory nodes;
- sparse graph edges;
- two teal curved geodesic paths;
- faint radial/concentric guides;
- clear central state card:
  `z_i=(x_i,e_i,t_i,c_i)`
  `m_i, v_i, r_i`
- two small but readable callouts:
  `value preserves`
  `retention bounds drift`

The center panel should be mathematically clean, not biological, not physics
art, not an abstract galaxy.

### Panel 3: Amygdala ranks

Draw a bold vertical computation stack with large readable boxes:

1. `value gate m_i`
2. `retention r_i(τ)`
3. `graph diffusion T^(r)`
4. `geodesic rank d_geom`

Output card:

`top-k memories`

`corrected + stable`

Add a thin dashed return arrow labelled `optional conflict revision`. It must be
secondary, small, and not confused with the main ranking flow.

## Hard Constraints

- No biological amygdala, brain, eye, iris, neuron, synapse, anatomy, or animal.
- No black hole, planet, orbit, gravity well, 3D manifold, or space/physics
  imagery.
- No experimental numbers, no bar charts, no tables.
- No fake citations, author names, logos, venue badges, or screenshots.
- No paragraphs inside the figure.
- No malformed formulas. Use only the exact labels above.
- No duplicated cards.
- No arrow or badge may cover text.
- All labels must be readable after single-column downscaling.
- The final figure should feel like a rigorous top-conference method figure,
  not an AI-generated decorative infographic.

Final target: beat the current V26 figure by combining stronger readability,
cleaner spacing, clear left-panel causal story, faithful Amygdala mechanisms,
and zero visual hallucination.

## Negative Prompt

Avoid: AI poster, cyberpunk, neon glow, dark cinematic style, 3D render,
photorealism, biological amygdala, brain, eye, iris, neuron, synapse, black hole,
orbit, planet, gravity well, fake equation, tiny text, fake citation, fake logo,
duplicate cards, cluttered infographic, cartoon, hand-drawn style.

