# Figure 1 Prompt V29: Round 29 Method-consistency Redraw

You are an experienced scientific figure designer. Carefully read the research content below and generate an English prompt for a publication-quality figure suitable for NeurIPS / ACL / EMNLP / ACM-style computer science papers.

Style: high-quality academic architecture figure, clean flat vector style, clear system block diagram, minimal but rigorous visual language, Adobe Illustrator / draw.io / TikZ-like clarity, top-conference color palette, no biological amygdala icon, no marketing style, no 3D gimmicks, no decorative neural-brain metaphor.

## Research Content

The paper proposes **Amygdala**, a value-governed dynamic memory retrieval framework for long-horizon LLM agents. The core failure regime is **value-decoupled retrieval**: semantic retrieval may surface a memory that is similar to the query but low-value, stale, or inconsistent, while the needed memory is rare, user-specific, or temporally displaced.

Current method spine:

1. A query `q` first forms dense seed candidates.
2. Each stored memory is a dynamic state `z_i=(x_i,e_i,t_i,c_i,m_i,v_i,r_i)`.
3. The value field `m_i` is a pre-retrieval memory-state annotation channel.
4. Value changes retention: high-value memories stay available with low retention radius `r_i`; low-value or stale memories drift toward the boundary.
5. The headline LongMemEval rule is a **single final ranking rule**: `S_LME(q,i) = -d_geom(i,q)`.
6. Graph diffusion / PPR is a baseline and audit substrate, not a hidden final composite score.
7. Optional conflict revision is a small dashed safety hook, not a main contribution.

## Required Layout

Create a three-panel horizontal figure:

**Left panel: "Similarity can fail"**
- Show `query q`.
- Show dense seed candidates.
- Show one red distractor card: "similar but low-value / stale".
- Show one needed memory card, visually farther but marked "rare / corrected / user-specific".

**Middle panel: "Dynamic memory state"**
- Show a clean memory-state node `z_i`.
- Include compact fields: `m_i` (value), `r_i(τ)` (retention), `e_i` (embedding), `t_i` (time).
- Show value lowering retention radius / preserving availability.
- Use a bounded circular or radial availability metaphor, but make it abstract and mathematical, not biological.

**Right panel: "Single headline rank"**
- The main vertical path must be:
  `value channel m_i` -> `retention radius r_i(τ)` -> `geodesic availability distance d_geom` -> `top-k memories`.
- Add a small side lane labelled "PPR / graph diffusion: baseline + audit substrate", visually secondary and NOT feeding into a final composite-score equation.
- Do NOT write `z(cos)+z(PPR)-z(d_geom)` in the figure.
- Do NOT imply that graph diffusion is a required final scoring feature.
- Add a dashed small side hook labelled "optional conflict revision: safety hook".

## Visual Requirements

- Use calm academic colors: navy, slate gray, teal, muted amber, and one restrained red for failure.
- Text must be readable in a single-column ACL/EMNLP paper figure.
- Use no more than 35 visible words besides formulas.
- Make the final message visually clear: value decides what survives, time decides what remains salient, geometry decides what is reachable.
- The output should look like a polished computer-science conference architecture diagram, not an infographic.
