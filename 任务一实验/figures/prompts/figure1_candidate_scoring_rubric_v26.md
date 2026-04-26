# Figure 1 Candidate Scoring Rubric V26

Use this rubric after generating multiple candidates. Score each candidate out of
100. Do not select a candidate just because it is visually fancy; the winner must
survive single-column EMNLP downscaling and reviewer scrutiny.

## Scoring

| Criterion | Points | What to check |
|---|---:|---|
| Single-column readability | 25 | All text readable at paper size; no tiny formulas; arrows do not overlap labels. |
| Mechanism fidelity | 25 | Shows similarity failure, dynamic state, value/retention, graph diffusion, geodesic ranking, and top-k output. |
| Scientific taste | 20 | Looks like EMNLP/NeurIPS method figure, not AI poster or decorative art. |
| Hallucination control | 15 | No biology, eye, brain, black hole, fake citations, fake equations, duplicate cards. |
| Visual hierarchy | 10 | Three-panel story is obvious in 5 seconds. |
| Page-fit risk | 5 | Can replace the TikZ figure without likely pushing content past page 8. |

## Decision Rules

- `>=90`: candidate can be considered for insertion after page-fit test.
- `80--89`: keep as manual-cleanup base, do not insert directly.
- `70--79`: useful inspiration only.
- `<70`: reject.

## Current Baseline

The active TikZ/vector figure in `paper/main.tex` is the safe baseline:

- Strengths: clean, page-compliant, no hallucinated text, vector readable.
- Weakness: not Illustrator-level polish.

A generated candidate must beat the TikZ baseline on visual hierarchy and
scientific polish without losing readability or introducing hallucinated labels.

