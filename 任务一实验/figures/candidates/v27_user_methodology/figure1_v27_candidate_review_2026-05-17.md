# Figure 1 V27 Candidate Review

Date: 2026-05-17

Purpose: respond to the user's correction that top-conference conceptual figures
should be generated as multiple AI-drawn candidates and iterated with
project/venue-specific prompts, not accepted as one-off code drawings or generic
prompts.

Prompt:

- `figures/prompts/figure1_architecture_prompt_v27_user_methodology_multiround.md`

Rubric:

- `figures/prompts/figure1_candidate_scoring_rubric_v27_user_methodology.md`

## Generation Result

| Candidate | Model | Status | Judgment |
|---|---|---|---|
| 1 | `nano-banana-pro-4k` | success | Best V27 candidate; clean and faithful, but still slightly weaker than active V26 in single-column punch. |
| 2 | `nano-banana-pro-4k` | success | Minimal and readable; weaker left-panel causal story because the needed-memory card feels disconnected. |
| 3 | `nano-banana-2-4k` | success | Very readable but too poster-like; title is oversized and center/right balance is weaker. |
| 4 | `nano-banana-pro-4k` | success | Mechanistically rich but crowded; center disk and right stack compete for space. |

## Rubric Scores

| Candidate | Readability | Fidelity | Taste | Hallucination control | Project/venue fit | Page risk | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 22/25 | 24/25 | 19/20 | 15/15 | 9/10 | 5/5 | 94 |
| 2 | 23/25 | 22/25 | 18/20 | 15/15 | 8/10 | 5/5 | 91 |
| 3 | 20/25 | 21/25 | 17/20 | 15/15 | 8/10 | 4/5 | 85 |
| 4 | 19/25 | 23/25 | 17/20 | 14/15 | 8/10 | 4/5 | 85 |

## Active Baseline Comparison

The active V26 figure remains:

- `paper/figures/figure1_v26_candidate_3_score10.png`

V26 remains stronger because:

- its labels are larger and more readable after single-column downscaling;
- the three-panel story has stronger visual hierarchy;
- the left panel more clearly separates wrong similar memory from needed rare /
  corrected memory;
- the right computation stack is bolder and easier to parse.

## Decision

Do not replace the active V26 figure with any V27 candidate.

V27 candidate 1 should be kept as the strongest alternative / manual-cleanup base:

- `figures/candidates/v27_user_methodology/figure1_v27_candidate_1_nano-banana-pro-4k_2026-05-17.png`

For the next iteration, V28 should combine:

- V27 candidate 1's cleaner spacing;
- V26 candidate 3's larger typography and stronger panel hierarchy;
- a stricter instruction that the left-panel needed-memory card must be visibly
  the correct alternative, not a disconnected card.

