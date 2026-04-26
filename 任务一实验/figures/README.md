# Figures Directory

Figure generation is intentionally downstream of experiment and manuscript
claim freeze. Do not generate final figures before the main tables and claims
are stable.

## Layout

| Directory | Purpose |
|---|---|
| `prompts/` | Prompt packages for Gemini / GPT image generation. |
| `source_data/` | Small, final source-data snippets for figure panels. |
| `generated/` | Generated figure candidates after visual QA. |
| `candidates/` | Iterative Figure 1 drafts saved from chat / image tools. |

## Figure Readiness Checklist

Each final figure should have:

- A paper claim it supports.
- Source data or a provenance note.
- A caption draft.
- A "do not draw" list for visual hallucination prevention.
- A visual QA note before inclusion in `paper/`.

## Current Status

Figure generation is now unblocked through the Xiaoyun Banana API. The latest
prompt files are:

- `prompts/figure1_architecture_prompt_v23_topconf_banana.md`
- `prompts/figure1_architecture_prompt_v24_pro_fix.md`

The current best raster candidate is:

- `candidates/figure1_v24_profix_nano-banana-pro-4k_2026-05-16.png`

It is also copied to the Desktop as
`figure1_v24_profix_nano-banana-pro-4k_2026-05-16.png`. The review note is
`candidates/figure1_banana_generation_review_2026-05-16.md`.

This candidate was the best raster base:

- `../paper/figures/figure1_amygdala_architecture.png`

For V21 stable-95 QA, the active manuscript now uses an in-source one-column
TikZ/vector version of Figure 1 in `../paper/main.tex`. This avoids small raster
formula artifacts and preserves the page boundary.

For Round 23, the active TikZ figure was polished with a three-panel hierarchy:
`Similarity fails` / `Dynamic state` / `Amygdala ranks`.

For Round 24, the V26 score-10 prompt generated three successful candidates. The
selected candidate is:

- `candidates/v26_score10/figure1_v26_candidate_3_nano-banana-pro-4k_2026-05-17.png`

It is copied into the paper asset directory as:

- `../paper/figures/figure1_v26_candidate_3_score10.png`

and is now the active Figure 1 in `../paper/main.tex`. The review note is:

- `candidates/v26_score10/figure1_v26_candidate_review_2026-05-17.md`

The build remains page-compliant: `main.pdf` is 22 pages, `main_review.pdf` is 10
pages, and page 9 starts with Limitations.

For a score-10 visual push, use:

- `prompts/figure1_architecture_prompt_v26_score10_multicandidate.md`
- `prompts/figure1_candidate_scoring_rubric_v26.md`
- `prompts/research_figure_methodology_user_standard.md`
- `prompts/figure1_architecture_prompt_v27_user_methodology_multiround.md`
- `prompts/figure1_candidate_scoring_rubric_v27_user_methodology.md`

Future replacements should still follow the same rule: do not replace the active
figure unless a generated candidate scores at least `90/100` by the V26 rubric
and passes the page-fit compile.

Round 24 follow-up: the V27 user-methodology prompt generated four additional
AI-drawn candidates in `candidates/v27_user_methodology/`. The strongest V27
candidate scored `94/100`, but did not clearly beat the active V26 candidate, so
the manuscript was not changed. The V27 review note is:

- `candidates/v27_user_methodology/figure1_v27_candidate_review_2026-05-17.md`

Round 24 second follow-up: the V28 hybrid prompt generated three additional
AI-drawn candidates by combining the V26 winner's typography/hierarchy with the
best V27 candidate's cleaner spacing. V28 candidate 3 scored `97/100`, passed
page-fit QA, and is now the active manuscript figure:

- `../paper/figures/figure1_v28_candidate_3_score10.png`
- `candidates/v28_v26_v27_hybrid/figure1_v28_candidate_review_2026-05-17.md`

Important preference: for conceptual / architecture / mechanism figures, use
multi-candidate AI-drawn iteration with project- and venue-specific English
prompts. Do not default to one-off code-generated diagrams unless the figure is
an exact numeric plot.
