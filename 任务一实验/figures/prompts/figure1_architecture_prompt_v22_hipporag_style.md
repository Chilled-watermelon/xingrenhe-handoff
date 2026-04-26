# Figure 1 Prompt V22 — HippoRAG-Style Narrative Architecture

Target figure: Figure 1 for the Amygdala EMNLP 2026 submission.

This version resets the visual strategy after V05. It follows the lesson from
HippoRAG's main figure: a strong top-conference figure should not be a decorative
icon poster. It should first make the retrieval problem concrete, then show why
the proposed memory architecture solves it.

## English Prompt

You are an experienced scientific figure designer for top-tier computer science
papers. Carefully understand the research idea and generate a publication-ready
Figure 1 prompt.

Research context:
The paper proposes Amygdala, a value-governed geodesic memory retrieval framework
for long-term LLM agents. Each memory is represented as a dynamic state
z_i = (x_i, e_i, t_i, c_i, m_i, v_i, r_i(tau)). The method uses user principles
and query embeddings to score value, update time-aware retention, build a
retention-weighted memory graph, perform PPR-style graph diffusion, and rank
candidate memories with dense similarity, graph score, and Poincare geodesic
distance. Evidence-triggered revision is optional and secondary.

Design goal:
Create a high-quality academic architecture figure in the style of top CS
conference papers such as CVPR, NeurIPS, ACL, and EMNLP. Use clean flat vector
style, clear system-module logic, restrained mathematical visualization, and
rigorous technical colors, similar to a professional figure manually drawn in
Adobe Illustrator, draw.io, or TikZ.

Important visual lesson:
Do not make the figure an abstract poster. Do not make the figure a decorative
network diagram. Like strong RAG architecture figures, the figure should show a
concrete retrieval problem and then show the mechanism that solves it.

Overall layout:
Use a wide two-column paper-friendly figure with three connected panels:

Panel A — Problem: value-decoupled retrieval
Show a compact long-term-agent query on the left:
"What should the agent recall now?"

Below it, show 5 small memory cards:
- semantically similar but low-value / outdated memory
- recent correction
- stable user preference
- high-value rare fact
- contradictory old fact

Use small colored tags on the cards:
"similar", "old", "important", "recent", "conflict"

Show that ordinary semantic retrieval over-emphasizes the similar/old card and
misses the high-value or recent memory. Keep this panel simple and concrete.

Panel B — Amygdala memory architecture
This is the main visual core.

Draw a structured dynamic memory graph inside a subtle bounded Poincare-style
disk or curved coordinate field. It should look like a mathematical retrieval
space, not a logo.

Inside the memory graph, show 10--14 memory nodes/cards with sparse edges.
Use visual encodings:
- amber badge = value m_i
- teal badge = retention r_i(tau)
- blue edge = memory graph connection w_ij
- faint radial guide lines = bounded / geodesic geometry

Show one enlarged memory-state card:
"z_i = (x_i, e_i, t_i, c_i, m_i, v_i, r_i(tau))"

Represent "Amygdala" as a salience-gating module, not as a literal organ and not
as an eye. Place a small amber rounded-rectangle module above or inside the memory
graph labelled:
"Amygdala salience gate"
subtext:
"value + retention"

Very important:
Do NOT draw an almond eye shape.
Do NOT draw an iris, pupil, lens, eyeball, or eye-like icon.
Do NOT draw a biological amygdala, brain, neurons, synapses, or medical anatomy.
The Amygdala identity should be conveyed by the labelled salience-gating module
and amber value tags, not by anatomy or eye symbolism.

Panel C — Retrieval computation and output
On the right, draw a clean compact computation stack:

1. Dense seed
   "p_q from s_i(q)"

2. Retention-weighted graph diffusion
   "T^r_ij ∝ w_ij(1 - r_i(tau_q))"
   "pi_q = alpha p_q + (1-alpha)(T^r)^T pi_q"

3. Geodesic ranking
   "S(q,i) = lambda_s s_i(q) + lambda_g pi_i(q) - lambda_d d_geom(q,i)"

Then show "Top-k memories" as three selected memory cards.

Use one or two clean teal geodesic curves from the query side through the memory
graph to selected memories. Label one curve:
"d_geom(q,i)"

Optional revision:
Add a small dashed feedback arrow from Top-k memories back to the memory graph:
"optional conflict revision"
subtext:
"safety hook, not main ranking path"
Make it visually secondary.

Visual style:
- white or very light gray background
- deep navy #17233C for titles, outlines, and main arrows
- muted blue #4C78A8 for graph edges and retrieval flow
- teal #72B7B2 for geodesic paths and retention
- amber #F2C14E for value and salience gate
- pale gray-blue #F4F7FA for panels
- rose-gray dashed line only for optional revision

Typography and layout:
- Use precise alignment, generous whitespace, and consistent academic typography.
- The figure should be readable at two-column paper width.
- Keep formulas short and clean.
- Avoid giant titles. If a figure title is needed, use only:
  "Amygdala Retrieval Architecture"
- Do not include "Figure 1:" inside the image.

Strict negative constraints:
- No eye.
- No iris.
- No pupil.
- No lens.
- No biological amygdala.
- No brain.
- No neurons or synapses.
- No black holes.
- No gravity wells.
- No planets or orbit metaphors.
- No 3D hyperbolic surface.
- No decorative network poster.
- No generic AI infographic style.
- No duplicated modules.
- No duplicated equations.
- No cluttered document-stack icons.
- No experimental numbers.

The final figure should feel like a rigorous top-conference method figure: a
concrete retrieval failure case on the left, the Amygdala salience-gated memory
architecture in the center, and the retrieval computation/output on the right.

