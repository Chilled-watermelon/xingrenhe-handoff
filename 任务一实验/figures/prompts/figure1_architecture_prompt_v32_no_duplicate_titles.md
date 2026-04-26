# Figure 1 Prompt V32: No Duplicate Titles, Cleaner Architecture

## Purpose

Linear iteration after V31. Keep the successful four-stage architecture concept,
but fix the observed problems:
- no duplicated stage titles;
- thinner PPR/audit side lane;
- more technical geodesic rank panel;
- less infographic/cartoon feeling;
- maintain top-conference academic architecture style.

## English Prompt

You are an experienced scientific figure designer for computer science papers.
Carefully read the research information below and create a publication-quality
architecture figure suitable for EMNLP, NeurIPS, CVPR, ACL, and ICLR.

Style: professional top-conference scientific diagram style. Use a clean flat
vector system-block diagram, similar to Adobe Illustrator, draw.io, Figma, or
TikZ. The figure must look like a rigorous method architecture diagram in a
computer science paper, not a marketing infographic. Use white background,
consistent line weights, rounded rectangles, subtle tensor/card motifs, and a
restrained palette: deep navy, slate gray, teal, muted amber, light blue, and
one restrained red for the distractor/failure element.

Paper context:
Amygdala is a value-governed dynamic memory retrieval framework for long-horizon
LLM agents. It addresses value-decoupled retrieval: semantic retrieval can pick
a stale or low-value distractor while the correct support is high-value,
user-specific, temporally displaced, or not the nearest dense neighbor.

Core pipeline:
1. Query `q` produces dense seed candidates.
2. Each memory is a dynamic state `z_i = (x_i, e_i, t_i, m_i, r_i)`.
3. A pre-retrieval value channel `m_i` changes retention `r_i(t)`.
4. Retention changes availability.
5. The final headline rule is only `S_LME(q,i) = -d_geom(i,q)`.
6. PPR / graph diffusion is only a baseline and audit substrate.
7. Optional conflict revision is a small dashed safety hook.

Required layout:
Create exactly four left-to-right stages in one horizontal 16:9 canvas.
Use only one title per stage, placed at the top. Do not repeat stage titles at
the bottom. Do not add duplicate labels.

Stage 1 title: "Query & Dense Seeds"
- Draw a query card `q`.
- Draw two candidate memory cards:
  "stale similar distractor" in muted red/amber;
  "needed high-value support" in teal/blue.
- Use one arrow from query to candidate pool.

Stage 2 title: "Dynamic Memory State"
- Draw one clean state block labeled `z_i`.
- Inside it, show compact fields only:
  `x_i`, `e_i`, `t_i`, `m_i`, `r_i(t)`.
- Do not add extra repeated subtitles.

Stage 3 title: "Value -> Retention -> Availability"
- Draw a simple causal chain:
  `m_i` -> `r_i(t)` -> `available state`.
- Add two tiny annotations:
  "valuable facts stay reachable"
  "stale facts drift outward"

Stage 4 title: "Geodesic Rank"
- Draw a flat bounded disk or clean 2D geometric map, not a 3D landscape.
- Place three points: query `q`, support `i`, distractor `j`.
- Show a short blue path from query to support and a longer muted red path from
  query to distractor.
- Add a compact rank list:
  `#1 needed support`
  `#2 stale distractor`
- Add the formula `S_LME(q,i) = -d_geom(i,q)` as the only final ranking formula.

Side notes:
- Add a very thin gray side lane at the bottom, fully inside the canvas:
  `PPR / graph diffusion: baseline + audit`.
- The side lane must be visually secondary and must not connect into the final
  formula.
- Add a small dashed amber hook above Stage 3:
  `optional conflict revision`.

Hard constraints:
- No repeated stage titles.
- No duplicate bottom headings.
- No large footer band.
- No brain, amygdala anatomy, neuron icon, eye, black hole, planet, or
  photorealistic element.
- No fake citations, fake numbers, fake leaderboard results, or dense text.
- Do not write any composite score such as `z(cos)+z(PPR)-z(d_geom)`.
- Keep visible text under 42 words excluding the formula.
- All labels must remain readable when inserted as a single-column EMNLP figure.

Output:
One high-resolution 16:9 scientific architecture diagram, clean vector style,
white background, no watermark, no external title outside the figure.
