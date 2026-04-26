# Figure 1 Prompt V23 — Top-Conference Banana 4K

Target figure: Figure 1 for the Amygdala EMNLP 2026 submission.

This version incorporates the user's preferred top-conference scientific figure
style and fixes the weaknesses of the first Banana 4K candidates:

- keep the successful three-panel narrative;
- reduce text density;
- avoid poster-like AI aesthetics;
- preserve only the essential formulas;
- make the figure look manually designed in Illustrator / draw.io / TikZ.

## English Prompt

You are an experienced scientific figure designer for top-tier computer science
papers at NeurIPS, EMNLP, ACL, and CVPR. Carefully understand the research
content and create one publication-ready Figure 1 for a research paper.

The figure must look like a professional academic architecture diagram manually
drawn in Adobe Illustrator, draw.io, or TikZ: clean flat vector style, precise
alignment, clear system-module logic, minimal but rigorous scientific colors,
and no generic AI-infographic look.

Paper context:
The paper proposes **Amygdala**, a value-governed geodesic memory retrieval
framework for long-term LLM agents. Each memory is a dynamic state:

`z_i = (x_i, e_i, t_i, c_i, m_i, v_i, r_i(tau))`

The method uses user principles and query embeddings to score value, update
time-aware retention, build a retention-weighted memory graph, run PPR-style
graph diffusion, and rank memories using dense similarity, graph score, and
Poincare geodesic distance. Evidence-triggered revision is optional and
secondary.

Create a wide 16:9 landscape figure suitable for a two-column EMNLP paper.
Use three connected panels with consistent geometry and whitespace.

Panel A — Retrieval Failure Case

Goal: make the problem concrete, not decorative.

Draw a compact query card:
`Query: What should the agent recall now?`

Draw five small memory cards:

- `Similar but outdated`
- `Recent correction`
- `Stable preference`
- `High-value rare fact`
- `Contradictory old fact`

Show ordinary semantic retrieval with a blue arrow that incorrectly selects the
`Similar but outdated` card. Mark this failure with a small red cross.

Use only 2-3 short labels in this panel. Avoid paragraphs.

Panel B — Amygdala Memory Architecture

This is the visual core and should occupy the largest central area.

Draw a bounded Poincare-style disk or curved coordinate field. It should look
like a mathematical retrieval space, not a logo and not a 3D surface.

Inside the disk, draw 10-12 memory nodes as small rounded cards connected by
sparse blue graph edges. Each memory node has two tiny badges:

- amber badge: `m_i`
- teal badge: `r_i`

Add faint radial guide lines and one or two smooth teal geodesic curves through
the disk. Label one curve only:
`d_geom(q,i)`

Place a clean amber rounded-rectangle module at the top-center of the disk:
`Amygdala salience gate`
small sublabel:
`value + retention`

This module is a salience gate, not a biological organ. It should look like a
system block in a neural architecture diagram.

Show one enlarged memory-state card near the bottom-left of the disk:
`z_i = (x_i, e_i, t_i, c_i, m_i, v_i, r_i(tau))`

Keep this card small and readable. Do not add explanations under every symbol.

Panel C — Retrieval Computation and Output

Draw a clean vertical computation stack with three boxes:

1. `Dense seed`
   `p_q from s_i(q)`

2. `Retention-weighted diffusion`
   `T^r_ij ∝ w_ij(1-r_i)`

3. `Geodesic ranking`
   `S(q,i)=λ_s s_i + λ_g π_i - λ_d d_geom`

Then draw `Top-k memories` as three selected cards:

- `Recent correction`
- `Stable preference`
- `High-value rare fact`

Add a thin dashed rose-gray feedback arrow from `Top-k memories` back to the
memory graph:
`optional conflict revision`

Make this dashed arrow visibly secondary.

Overall style:

- white or very light gray background;
- panel backgrounds in pale gray-blue `#F4F7FA`;
- deep navy `#17233C` for titles, outlines, and main arrows;
- muted blue `#4C78A8` for graph edges;
- teal `#72B7B2` for retention badges and geodesic paths;
- amber `#F2C14E` for value badges and the salience gate;
- rose-gray dashed line only for optional revision.

Typography:

- professional academic sans-serif;
- small but readable labels;
- consistent font sizes;
- no giant title;
- if a title is needed, use only a small top label:
  `Amygdala Retrieval Architecture`
- do not include `Figure 1:` inside the image.

Strict quality constraints:

- The image must be a clean research method diagram, not an advertisement.
- The layout must be balanced and readable at paper width.
- Use vector-like crisp lines, no painterly texture.
- Avoid excessive text; prefer labels and modules.
- Avoid duplicated modules or duplicated equations.
- Avoid malformed equations as much as possible.
- No experimental numbers.

Strict negative constraints:

- No eye, iris, pupil, lens, eyeball, or eye-like almond symbol.
- No biological amygdala, brain, neuron, synapse, or medical anatomy.
- No black holes, planets, gravity wells, orbit metaphors, or 3D hyperbolic
  surfaces.
- No decorative network poster.
- No generic AI infographic style.
- No cluttered document stacks.

Final target:
A rigorous top-conference Figure 1: left = concrete retrieval failure, center =
Amygdala salience-gated geodesic memory architecture, right = retrieval
computation and selected memories. It should feel suitable for EMNLP / NeurIPS /
CVPR publication after minor manual cleanup.

