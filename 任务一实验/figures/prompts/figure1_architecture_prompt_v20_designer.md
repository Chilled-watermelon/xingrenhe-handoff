# Figure 1 Architecture Prompt V20 Designer Version

Target figure: Figure 1 for the Amygdala EMNLP 2026 submission.

This version follows the user's preferred prompt style: act as an experienced
scientific figure designer, understand the paper, and generate a publication-ready
academic architecture figure. It intentionally avoids the "AI-generated diagram"
look seen in V04.

## English Prompt

You are an experienced scientific figure designer for top-tier computer science
papers. Carefully understand the research idea and create a publication-ready
Figure 1 for an EMNLP paper.

Paper title:
"Amygdala: Value-Governed Geodesic Memory for Long-Term LLM Agents"

Desired style:
High-quality academic architecture figure commonly seen in CVPR, NeurIPS, ACL,
and EMNLP papers. Use a clean flat vector style, precise block-diagram logic,
subtle mathematical visualization, and a rigorous technical color palette, as if
the figure were manually drawn in Adobe Illustrator, draw.io, or TikZ. Prioritize
logic, hierarchy, typography, whitespace, and restrained professional aesthetics.

Do not make the figure look like an AI-generated infographic. Avoid oversized
generic titles, repeated boxes, decorative network spaghetti, stock document
icons, random curves, and formula clutter.

Core message:
Amygdala is a salience-gated long-term memory retriever. It represents memories
as dynamic states, uses value and retention to shape memory availability, performs
graph diffusion over retained memory connections, and uses geodesic ranking to
select top-k memories.

Recommended composition:

Use a balanced two-column academic figure suitable for a paper page. The central
visual should be a clean "memory field" rather than a generic process pipeline.

Left side: compact input and encoding
- A small, elegant input panel:
  "Query q at time tau_q"
  "User principles A = {a_1, ..., a_K}"
  "standard encoder -> e_q"
- Use one arrow from this panel into the memory field.
- Do not duplicate the input or user-principles panel.

Center: dynamic memory state field
- Draw a large, clean 2D Poincare disk or bounded memory field as the main visual
  object.
- Inside the disk, place a structured memory graph with about 10--14 memory
  nodes, not dozens.
- Nodes should be arranged radially: central nodes are high-value / highly
  retained; peripheral nodes are weaker or drifting.
- Use sparse, readable curved graph edges. Avoid tangled decorative curves.
- Show one enlarged memory-state card:
  "z_i = (x_i, e_i, t_i, c_i, m_i, v_i, r_i(tau))"
- Use small badges:
  amber = value m_i
  teal = retention r_i(tau)
  navy edge = graph connection w_ij

Amygdala visual identity:
- At the center of the memory field, draw a very subtle abstract almond-shaped
  salience gate.
- This should look like a minimal mathematical gate or lens, not a biological
  organ.
- Label:
  "Salience gate"
  small sublabel: "value m_i + retention r_i(tau)"
- The almond shape should be elegant, small, and integrated into the memory field.
  It should not dominate the whole diagram.

Geometry / hyperbolic space:
- Make the Poincare disk visually meaningful but not decorative.
- Show a query entering from the left boundary and following one or two clean
  curved geodesic paths toward selected memory nodes.
- Label one path:
  "d_geom(q,i)"
- Add a tiny note near the disk boundary:
  "closed-form geodesic ranking; no hyperbolic encoder training"
- Do not draw a 3D manifold.
- Do not draw planets, orbits, black holes, gravity wells, or physical forces.

Mechanism callouts:
Use three compact callouts around the memory field, not large formula boxes.
Each callout should be visually secondary to the central memory field:

1. "Value decides what survives"
   "m_i = value(x_i, A)"

2. "Time decides what remains salient"
   "r_i(tau) = sqrt(A_i tau / (A_i tau + 2))"

3. "Geometry decides what is reachable"
   "S(q,i) = lambda_s s_i(q) + lambda_g pi_i(q) - lambda_d d_geom(q,i)"

Do not repeat callouts. Do not duplicate the time equation. Do not number two
boxes as "2".

Right side: output
- Show "Top-k memories" as three selected memory cards.
- These cards should visually inherit the badges from the memory field.
- Add a clean arrow from the memory field to the selected cards.

Optional revision:
- Add one small dashed feedback arrow from the output cards back to the memory
  field.
- Label:
  "Optional conflict revision"
  sublabel: "safety hook, not main ranking path"
- This should be small, secondary, and must not cross the central disk.

Color palette:
- Deep navy #17233C for text and major outlines.
- Muted blue #4C78A8 for graph edges and retrieval flow.
- Teal #72B7B2 for geodesic geometry.
- Amber #F2C14E for value / salience.
- Pale gray-blue #F4F7FA for subtle panels.
- Rose-gray dashed line only for optional revision.

Typography and layout:
- Use consistent academic typography.
- Use fewer words than V04.
- No giant title inside the figure; if a title is needed, use the small title
  "Amygdala Retrieval Architecture".
- Do not include "Figure 1:" inside the image.
- Leave enough whitespace.
- Align panels precisely.
- Make the central memory field clean and readable at two-column paper width.

Strict negative constraints:
- No brain, amygdala organ, neurons, synapses, or biological anatomy.
- No black holes, gravity wells, planets, orbit lines, or physical force
  metaphors.
- No 3D hyperbolic manifold.
- No hyperbolic encoder training.
- No generic AI infographic style.
- No cluttered document-stack clipart.
- No duplicated input panels.
- No duplicated time equation.
- No repeated formula boxes.
- No layer labels.
- No experimental numbers.
- No decorative network spaghetti.

The final figure should look like a carefully designed top-conference method
figure: a clean mathematical memory architecture with a subtle Amygdala identity,
clear hyperbolic/geodesic retrieval, and rigorous visual restraint.

## Short Manual Drawing Brief

Best current direction: do not over-generate. Draw manually in Figma/draw.io/PPT
from this structure:

`Input panel -> central Poincare memory field with salience gate -> Top-k output`

Use three tiny callouts around the central disk. Keep equations small. The figure
must be more like a polished method schematic than an image-model poster.

