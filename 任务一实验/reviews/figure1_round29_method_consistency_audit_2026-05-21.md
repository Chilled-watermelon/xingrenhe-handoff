# Figure 1 Round 29 Method-consistency Audit

Date: 2026-05-21

## Decision

Keep the current Figure 1 for this refinement round, but update the caption and prepare a V29 redraw prompt.

## Findings

- The image uses the current paper name: `Amygdala Retrieval Architecture`; no visible `HDMM` remains.
- The left and middle panels still match the current narrative: similarity-only failure, dynamic memory state, value preservation, and bounded retention.
- The main visual risk is the right panel: `graph diffusion T^(r)` appears as a core step before `geodesic rank d_geom`. Since the paper now states that the headline LongMemEval result uses the single `S_LME=-d_geom` rule and keeps the retained-graph composite as an appendix diagnostic, this could invite a formula/implementation mismatch objection.
- Caption was updated to state that the diffusion block is the retained-state graph substrate used for baseline/audit reporting, while the headline result uses the final geodesic rank block as the single scoring rule.

## Recommendation

Do not regenerate immediately before compile. If a visual update is requested, use the V29 prompt in `figures/prompts/figure1_architecture_prompt_v29_round29_method_consistency.md` and specifically demote graph diffusion to a side substrate/audit lane rather than a required final-score component.
