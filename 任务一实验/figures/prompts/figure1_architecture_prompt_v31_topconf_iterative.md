# Figure 1 Prompt V31: Top-Conference Architecture Iteration

## Purpose

Redraw the main Amygdala architecture figure. The current architecture figure is
not strong enough: it is visually polished but does not make the method pipeline,
claim boundary, and single final ranking rule obvious enough for EMNLP / NeurIPS
reviewers.

## English Prompt

You are an experienced scientific figure designer for computer science papers.
Carefully read the research information below, understand the method, and create
an English image-generation prompt for a publication-quality figure suitable for
top-tier CS venues such as EMNLP, NeurIPS, CVPR, ACL, and ICLR.

Style: high-quality academic architecture diagram commonly seen in top computer
science conference papers. Use a clean flat vector style, clear system block
diagram structure, neural architecture / retrieval pipeline aesthetics, and
subtle isometric tensor-style accents only where useful. The figure should look
as if it was designed in Adobe Illustrator, draw.io, Figma, or TikZ: logically
clear, minimal, rigorous, and technical. Use a restrained scientific color
palette: deep navy, slate gray, teal, muted amber, light blue, and a single
restrained red for failure/distractor elements. Avoid generic AI poster style.

Paper context:
The method is Amygdala, a value-governed dynamic memory retrieval framework for
long-horizon LLM agents. It targets value-decoupled retrieval: a query may match
a semantically close but stale or low-value distractor, while the correct support
memory is rare, user-specific, temporally displaced, or not the dense nearest
neighbor.

Core mechanism:
1. Query `q` retrieves dense seed candidates.
2. Each memory item is represented as a dynamic memory state:
   `z_i = (x_i, e_i, t_i, c_i, m_i, v_i, r_i)`.
3. `m_i` is a pre-retrieval value annotation channel. It is not allowed to see
   the test question, answer, gold support IDs, retrieved candidates, or metric
   feedback.
4. Value controls retention: high-value memories remain available; stale or
   low-value memories drift outward.
5. Retention defines availability radius `r_i(t)`.
6. The final headline rule is a single geodesic ranking rule:
   `S_LME(q,i) = -d_geom(i,q)`.
7. PPR / graph diffusion is a baseline and audit substrate. It must be shown as
   a side lane, not as a hidden final composite score.
8. Optional conflict revision is only a dashed safety hook, not the main method.

Required figure:
Create one landscape 16:9 architecture diagram for a two-column NLP paper.
Use a left-to-right pipeline with four clear stages:

Stage 1: "Query & Dense Seeds"
- A compact query card labeled `query q`.
- A small candidate pool with two example memory cards:
  "stale similar distractor" and "needed high-value support".
- Show the distractor as semantically close but low value.

Stage 2: "Dynamic Memory State"
- Show a memory-state block labeled `z_i`.
- Inside it, show only the essential fields:
  `x_i`, `e_i`, `t_i`, `m_i`, `r_i(t)`.
- Use small tensor/card motifs, not biological imagery.

Stage 3: "Value -> Retention -> Availability"
- Show a clean vertical or horizontal causal chain:
  `value m_i` -> `retention r_i(t)` -> `available state`.
- Add two short annotations:
  "valuable facts stay reachable"
  "stale facts drift outward"

Stage 4: "Geodesic Rank"
- Show an abstract bounded disk or curved map with query, support, and
  distractor points.
- The support should have a shorter blue path than the distractor.
- End with a small top-k list:
  `#1 needed support`, `#2 stale distractor`.
- Include the formula `S_LME(q,i) = -d_geom(i,q)` as the only final ranking
  formula.

Side lanes:
- Add a thin gray side lane labeled `PPR / graph diffusion: baseline + audit`.
  It may connect to diagnostics, but must not feed into the final formula.
- Add a small dashed amber safety hook labeled `optional conflict revision`.

Hard constraints:
- No brain, no amygdala anatomy, no neuron icon, no eye, no black hole, no
  planet, no photorealism.
- No fake citations, no fake numbers, no fake leaderboard results.
- No dense paragraphs inside the figure.
- No composite formula such as `z(cos)+z(PPR)-z(d_geom)`.
- Text must be large enough to read after being inserted as a single-column
  figure in an EMNLP-style PDF.
- Keep visible text under 45 words excluding the formula.
- Prioritize method clarity over decoration.

Output:
One high-resolution clean vector-like scientific architecture diagram, white
background, no watermark, no external title outside the figure.
