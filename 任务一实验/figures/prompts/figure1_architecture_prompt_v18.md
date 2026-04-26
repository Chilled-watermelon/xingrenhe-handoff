# Figure 1 Architecture Prompt V18

Target figure: Figure 1 for Amygdala EMNLP 2026 submission

Use this as the standalone prompt when drawing or generating the architecture
figure manually in Figma, draw.io, PPT, TikZ, Gemini, or another image model.

## Prompt

Create a publication-quality academic model architecture diagram for an EMNLP
paper titled "Amygdala: Value-Governed Geodesic Memory for Long-Term LLM Agents". Use a clean flat
vector block-diagram style similar to Adobe Illustrator, draw.io, or TikZ, with
white background, muted blue/gray palette, thin lines, and no decorative icons.

Layout:
1. Left input block: "Query q at time tau_q" with "standard encoder -> e_q".
2. Large central memory-state panel titled "Dynamic memory states Z_u". Inside,
   show several small memory cards or nodes labelled:
   "z_i = (x_i, e_i, t_i, c_i, m_i, v_i, r_i(tau))".
   Use tiny annotations:
   "x_i: content", "e_i: embedding", "m_i: value", "v_i: drift",
   "r_i(tau): retention".
3. Upper middle module: "Value + retention update" with equations:
   "m_i = max_a |NPMI(a; x_i)|",
   "A_i = max(eps, v_i - gamma m_i)",
   "r_i(tau) = sqrt(A_i tau / (A_i tau + 2))".
4. Lower middle graph module: "Retention-weighted memory graph". Show nodes
   connected by edges. Label the edge-weight transform:
   "w~_ij = w_ij (1 - r_i(tau_q))" and
   "T^r_ij = w~_ij / sum_j w~_ij".
5. Right middle diffusion module: "PPR-style graph diffusion" with:
   "pi_q = alpha p_q + (1-alpha) (T^r)^T pi_q".
   Show dense seed distribution "p_q from top dense scores s_i(q)" feeding into
   this module.
6. Right output module: "Final ranking and top-k memories" with:
   "S(q,i) = lambda_s s_i(q) + lambda_g pi_i(q) - lambda_d d_geom(q,i)".
   Show top-k memory cards leaving the diagram.
7. Add a small inset next to the final ranking module titled
   "Poincare geodesic ranking". Draw a simple 2D Poincare disk, not a 3D space:
   place a query point at radius "r_q = 1 - c" and several memory points at
   radii "r_i(tau)". Label one curved path "d_geom(q,i)". Add a tiny note:
   "closed-form ranking distance; no hyperbolic encoder training".
8. Add a small dashed side hook from "top-k memories" back to the memory-state
   panel labelled:
   "Optional evidence-triggered revision: conflict safety hook, not headline
   ranking contributor".

Visual hierarchy:
- Make the memory-state panel the visual center.
- Make graph diffusion and final ranking look like the core retrieval path.
- Make revision visibly smaller and dashed.
- Include no experimental numbers.
- Make the geometric part visually important but bounded: Poincare geometry
  should appear as the ranking-space inset and as retention radii, while standard
  dense embeddings remain Euclidean.
- Avoid any implication that Amygdala trains a hyperbolic encoder; the Poincare
  geodesic is a closed-form ranking term.

## Caption Draft

Amygdala stores each memory as a dynamic state and performs retrieval by combining
dense seeding, retention-weighted graph diffusion, and geometry-aware final
ranking. Evidence-triggered revision is an optional conflict-safety hook outside
the main ranking algorithm.

## Do Not Draw

- Do not draw neurons, brains, gravitational fields, or black holes.
- Do not imply hyperbolic embedding training.
- Do not show revision as a fourth equal core mechanism.
- Do not make the figure a simple five-step pipeline; it should read as a model
  architecture centered on memory states and graph diffusion.
- Do not make the Poincare disk look like a physical gravity simulation.

