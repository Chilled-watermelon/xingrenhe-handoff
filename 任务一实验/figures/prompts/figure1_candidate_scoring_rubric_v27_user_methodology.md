# Figure 1 Candidate Scoring Rubric V27

Use this rubric after V27 multi-round AI figure generation. The user explicitly
prefers multiple AI-drawn candidates and iteration for conceptual research
figures, not a quick code-generated drawing.

## Scoring

| Criterion | Points | What to check |
|---|---:|---|
| Single-column readability | 25 | Text remains readable at EMNLP/ACL single-column width; arrows do not cover labels. |
| Amygdala mechanism fidelity | 25 | Shows similarity failure, dynamic memory state, value/retention, graph diffusion, geodesic ranking, and top-k output. |
| Top-conference scientific taste | 20 | Looks like a polished NeurIPS/CVPR/ACM MM/EMNLP method figure, not decorative AI art. |
| Hallucination control | 15 | No biology, eye, brain, black hole, fake citations, invented metrics, fake logos, malformed equations, or duplicate cards. |
| Project/venue adaptation | 10 | Clearly fits this Amygdala paper and a two-column NLP submission, not a generic architecture diagram. |
| Page-fit safety | 5 | Likely fits in the existing Figure 1 slot without pushing main text beyond page 8. |

## Decision Rules

- `>=95`: can challenge the active V26 figure after visual QA and compile.
- `90--94`: keep as a serious alternative or manual-cleanup base.
- `80--89`: useful reference only; do not insert.
- `<80`: reject.

The active V26 candidate remains the baseline to beat. Do not replace it unless a
V27 candidate is visibly better under the full rubric and passes page-fit checks.

