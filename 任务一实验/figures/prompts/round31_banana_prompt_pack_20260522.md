# Round31 Banana Prompt Pack

Date: 2026-05-22

Reference standard:
EMNLP 2025 Best Paper, Infini-gram mini. The visual standard is compact,
technical, claim-auditable, and low on decoration.

## Generation order

1. Generate Figure 3 first, using:
   `figures/prompts/figure3_evidence_boundary_map_prompt_v31_infini_standard.md`
2. Generate Figure 4 second, using:
   `figures/prompts/figure4_value_scorer_safety_prompt_v31_appendix_audit.md`
3. Optional: redraw Figure 1 with the refinement below.
4. Optional: redraw Figure 2 with the refinement below.

## Figure 3 draw instruction

Use the full V31 prompt. Generate 3 candidates:

- Candidate A: single-column 4:3 compact evidence tiers.
- Candidate B: 16:9 horizontal tier map.
- Candidate C: single-column vertical claim stack.

Pick the candidate that is most readable at small paper size. Do not pick the
most visually dramatic candidate.

## Figure 4 draw instruction

Use the full V31 prompt. Generate 3 candidates:

- Candidate A: two-column compact audit.
- Candidate B: left-to-right allowed path with blocked side rail.
- Candidate C: square appendix audit card.

Pick the candidate that wastes the least whitespace and has the clearest
blocked-input list.

## Optional Figure 1 refinement prompt

Redraw the current Amygdala architecture figure in a stricter EMNLP paper style.
Keep the same four-stage left-to-right architecture:

1. Query & Dense Seeds
2. Dynamic Memory State
3. Value -> Retention -> Availability
4. Geodesic Rank

Specific refinements:

- Remove any bracket-like top guides.
- No global title outside the figure.
- Do not repeat stage titles at the bottom.
- Make the `z_i` state block less dense: show only `x_i, e_i, t_i, m_i, r_i(t)`.
- Make sublabels under the state fields smaller and fewer, or remove them.
- Keep the final formula as the only ranking formula:
  `S_LME(q,i) = -d_geom(i,q)`.
- Keep PPR/graph diffusion as a thin gray side lane labeled only:
  `PPR / graph diffusion: baseline + audit`.
- Keep optional conflict revision as a tiny dashed amber hook.
- No biological amygdala, brain, eye, black hole, planet, or 3D surface.
- Use white background, flat vector, navy/teal/slate palette.

Generate 2 candidates only. The current Figure 1 is already usable; this is a
polish pass, not a redesign.

## Optional Figure 2 refinement prompt

Redraw the current failure-regime figure only for readability polish. Preserve
the 3-panel structure:

A. Similarity / PPR can miss value
B. Memory state update
C. Geodesic rank recovers support

Specific refinements:

- Increase label font size slightly.
- Reduce internal border thickness.
- Keep each panel sparse.
- Do not add extra explanatory paragraphs.
- Keep the wrong distractor and recovered support visually clear.
- Keep value as a state update, not an additive final score.
- No fake numeric values.
- No biological imagery, no 3D, no poster style.

Generate 2 candidates only. The current Figure 2 is already stable.

## Selection rule

For every figure, rank candidates by:

1. Readability at final PDF size.
2. Scientific auditability.
3. Low decoration.
4. Caption compatibility with current `paper/main.tex`.
5. Visual consistency with Figure 1/2 already in the PDF.

Do not select a candidate merely because it is more colorful or more dramatic.
