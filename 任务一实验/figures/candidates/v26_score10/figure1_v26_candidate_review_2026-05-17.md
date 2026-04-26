# Figure 1 V26 Candidate Review

Date: 2026-05-17

Prompt:

- `figures/prompts/figure1_architecture_prompt_v26_score10_multicandidate.md`

Rubric:

- `figures/prompts/figure1_candidate_scoring_rubric_v26.md`

## Generation Result

| Candidate | Model | Status | Judgment |
|---|---|---|---|
| 1 | `nano-banana-pro-4k` | success | Good and readable, but visually less balanced than candidate 3. |
| 2 | `nano-banana-pro-4k` | timeout | No image returned in the local script; billing uncertain. |
| 3 | `nano-banana-pro-4k` | success | Best candidate; selected for page-fit test and active insertion. |
| 4 | `nano-banana-2-4k` | success | Clean but title/layout hierarchy weaker than candidate 3. |

Estimated successful-call cost from prior pricing notes:

- 2 successful `nano-banana-pro-4k` calls: about `0.8` RMB.
- 1 successful `nano-banana-2-4k` call: about `0.2` RMB.
- Estimated successful total: about `1.0` RMB.
- Candidate 2 timeout: cost uncertain; check provider usage log if needed.

## Rubric Scores

| Candidate | Readability | Fidelity | Taste | Hallucination control | Hierarchy | Page risk | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 22/25 | 24/25 | 17/20 | 14/15 | 9/10 | 5/5 | 91 |
| 3 | 24/25 | 24/25 | 19/20 | 14/15 | 10/10 | 5/5 | 96 |
| 4 | 21/25 | 23/25 | 17/20 | 14/15 | 8/10 | 5/5 | 88 |

## Selected Candidate

Selected:

- `figures/candidates/v26_score10/figure1_v26_candidate_3_nano-banana-pro-4k_2026-05-17.png`

Copied into paper assets as:

- `paper/figures/figure1_v26_candidate_3_score10.png`

Why selected:

- Clean three-panel story: similarity fails -> dynamic memory state -> Amygdala
  ranks.
- No biological amygdala / eye / black-hole imagery.
- No duplicate memory cards.
- No visible malformed equations.
- Better top-conference first impression than the safe TikZ baseline.

## Page-Fit QA

After insertion into `paper/main.tex`:

- `main.pdf`: 22 pages.
- `main_review.pdf`: 10 pages.
- Page 9 starts with `Limitations`.
- `main.log`: zero unresolved-reference and zero overfull markers.
- `main_review.log`: zero unresolved-reference and zero overfull markers.

Rendered pages:

- `reviews/page_images_round24_v26fig_review/page_01.png`
- `reviews/page_images_round24_v26fig_review/page_02.png`

## Decision

Candidate 3 now replaces the active TikZ figure. Keep the TikZ concept as a safe
fallback, but the V26 raster candidate is the higher-scoring visual for the
current manuscript.

