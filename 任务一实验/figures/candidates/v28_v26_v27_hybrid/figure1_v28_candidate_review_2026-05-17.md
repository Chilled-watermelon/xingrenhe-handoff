# Figure 1 V28 Candidate Review

Date: 2026-05-17

Purpose: second-round iteration after the user's correction. V28 explicitly
combines the active V26 figure's stronger typography and hierarchy with V27
candidate 1's cleaner spacing, while fixing the left-panel needed-memory
disconnect.

Prompt:

- `figures/prompts/figure1_architecture_prompt_v28_v26_v27_hybrid.md`

## Generation Result

| Candidate | Model | Status | Judgment |
|---|---|---|---|
| 1 | `nano-banana-pro-4k` | success | Strong, but left-side side label is awkward and center labels compete with graph nodes. |
| 2 | `nano-banana-pro-4k` | success | Good readability, but badge-like icons look too decorative and slightly poster-like. |
| 3 | `nano-banana-2-4k` | success | Best V28 candidate; strongest single-column readability and clearer left-panel causal story. |

## Rubric Scores

| Candidate | Readability | Fidelity | Taste | Hallucination control | Project/venue fit | Page risk | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 24/25 | 24/25 | 18/20 | 14/15 | 10/10 | 5/5 | 95 |
| 2 | 23/25 | 24/25 | 17/20 | 13/15 | 10/10 | 5/5 | 92 |
| 3 | 25/25 | 24/25 | 18/20 | 15/15 | 10/10 | 5/5 | 97 |

## Selected Candidate

Selected:

- `figures/candidates/v28_v26_v27_hybrid/figure1_v28_candidate_3_nano-banana-2-4k_2026-05-17.png`

Copied into paper assets as:

- `paper/figures/figure1_v28_candidate_3_score10.png`

Why selected:

- Better single-column readability than V26 and V27.
- Clearer left-panel failure path: query -> dense seed -> wrong similar stale
  distractor, with needed memory shown as the missed correct alternative.
- No biological amygdala / eye / black-hole imagery.
- No fake citations, fake metrics, or visible malformed equations.
- Stronger page-level first impression in the review PDF.

## Page-Fit QA

After insertion into `paper/main.tex`:

- `main.pdf`: 22 pages.
- `main_review.pdf`: 10 pages.
- `main_review.pdf` page 9 starts with `Limitations`.
- `main.log` / `main_review.log`: no undefined-reference or overfull-box matches.

Rendered QA pages:

- `reviews/page_images_round24_v28fig_review/main_review_page_01.png`
- `reviews/page_images_round24_v28fig_review/main_review_page_02.png`
- `reviews/page_images_round24_v28fig_review/main_review_page_09.png`

## Decision

V28 candidate 3 replaces the active V26 figure. Keep V26 candidate 3 as the
fallback if a human visual pass prefers a slightly more restrained center panel,
but V28 is the stronger current submission figure under the user's
multi-candidate AI-drawn figure methodology.

