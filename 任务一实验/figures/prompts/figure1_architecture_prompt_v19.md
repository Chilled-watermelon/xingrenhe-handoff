# Figure 1 Architecture Prompt V19

Target figure: Figure 1 for the Amygdala EMNLP 2026 submission.

Use this prompt to regenerate or manually redraw the figure after V03. The goal is
to keep the stronger idea from V03 -- a salience-gated hyperbolic memory field --
but make the figure more publication-ready, less decorative, and more clearly
architectural.

## Prompt

You are an experienced scientific figure designer. Carefully understand the
research content and create an English prompt for a publication-ready figure.
Style: high-quality academic architecture diagram commonly used in top computer
science conferences such as CVPR, NeurIPS, and EMNLP. Use a clean flat vector
style, rigorous block-diagram logic, subtle isometric/tensor-like structure only
where helpful, and a professional color palette similar to figures drawn in Adobe
Illustrator, draw.io, or TikZ. Emphasize logical clarity, minimalism, and a
serious technical aesthetic.

Create Figure 1 for a paper titled:

"Amygdala: Value-Governed Geodesic Memory for Long-Term LLM Agents"

Do not draw a generic three-column flowchart. Do not use "Layer 1 / Layer 2 /
Layer 3" labels. Do not make the image look like a slide deck workflow diagram.

Core visual concept:

Draw Amygdala as a salience-gated hyperbolic memory field. The main object should
be a large 2D Poincare disk occupying the center of the figure. Inside the disk,
place memory nodes/cards connected as a structured memory graph. Nodes closer to
the center represent highly retained / high-value memories; nodes closer to the
boundary represent weaker or drifting memories. Use clean curved geodesic paths,
not random decorative curves.

Central symbolic gate:

At the center of the disk, draw a subtle abstract almond-shaped gate, not a
biological brain organ. Label it:

"Salience gate"

Small sublabel:

"value m_i + retention r_i(tau)"

The gate should be elegant and symbolic, using amber and teal highlights. It
should visually explain the name "Amygdala" without showing anatomy, neurons, or
brain tissue.

Left input area:

Use one compact input panel only:

- Query q at time tau_q
- User principles A = {a_1, ..., a_K}
- standard encoder -> e_q

The query should enter the Poincare disk from the left boundary and follow a
curved geodesic path toward candidate memory nodes. Do not duplicate the user
principles panel.

Inside the disk:

Show memory states as small nodes or cards:

z_i = (x_i, e_i, t_i, c_i, m_i, v_i, r_i(tau))

Use small badges on selected nodes:

- amber badge: value m_i
- teal badge: retention r_i(tau)
- navy line: graph edge w_ij

Make the graph legible: fewer nodes than V03, larger labels, fewer tangled
curves, and clearer radial structure. Use 12--18 memory nodes, not dozens.

Mechanism callouts around the disk:

Use exactly three compact callouts, each connected to the disk with a thin line:

1. Value decides what survives
   m_i = value(x_i, A)

2. Time decides what remains salient
   r_i(tau) = sqrt(A_i tau / (A_i tau + 2))

3. Geometry decides what is reachable
   S(q,i) = lambda_s s_i(q) + lambda_g pi_i(q) - lambda_d d_geom(q,i)

Do not repeat any callout. Do not number two different boxes as "2". Do not place
large formula boxes at the bottom that compete with the main disk.

Right output area:

Show:

"Top-k memories"

Use three highlighted memory cards pulled from the disk. Add a subtle arrow from
the disk to the cards. The selected cards should visually inherit the amber/teal
badges from the disk.

Optional revision hook:

Add one very small dashed arrow from "Top-k memories" back to the memory field.
Label:

"Optional conflict revision"

Subtext:

"safety hook, not main ranking path"

This hook must be visually secondary and should not cross the main disk.

Visual style:

- Use deep navy #17233C for main text and outer disk.
- Use muted blue #4C78A8 for graph edges and retrieval flow.
- Use teal #72B7B2 for geodesic geometry.
- Use amber #F2C14E for value / salience.
- Use pale gray-blue #F4F7FA for light background panels.
- Use rose-gray dashed lines only for optional revision.
- Use generous whitespace and strong alignment.
- Use consistent typography and larger labels than V03.
- Use no experimental numbers.

Strict negative constraints:

- No brain, amygdala organ, neurons, synapses, biological anatomy, or medical
  illustration.
- No black holes, gravity wells, planets, orbit lines, or physical force
  metaphors.
- No 3D hyperbolic manifold.
- No claim or visual implication that Amygdala trains a hyperbolic encoder.
- No generic document-stack clipart.
- No duplicated input panels.
- No duplicated time equation.
- No tangled decorative curves.
- No full paper title inside the figure if space is tight; use "Amygdala
  Retrieval Architecture" instead.

The final figure should look like a polished top-conference conceptual
architecture diagram: a mathematical memory field with clear retrieval logic, not
a decorative network poster and not a generic software workflow.

## Caption Draft

Amygdala retrieves long-term memories through a salience-gated hyperbolic memory
field. Value and retention shape which memory states remain central, graph
diffusion propagates query evidence, and geodesic ranking selects top-k memories;
conflict revision is a secondary safety hook outside the main ranking path.

