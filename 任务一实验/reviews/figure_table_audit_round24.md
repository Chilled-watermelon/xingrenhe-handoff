# Figure / Table Audit Round 24

Date: 2026-05-17

Scope:

- `paper/main.tex`
- `paper/main_review.pdf`
- `paper/main.pdf`
- rendered contact sheets:
  - `reviews/page_contact_sheets_round24_figtable_audit/review_main_pages_1_8.png`
  - `reviews/page_contact_sheets_round24_figtable_audit/full_appendix_pages_11_22.png`

## Inventory

Main text:

- Figure 1: `fig:architecture`, V28 Banana-generated architecture figure
  selected after rubric scoring and page-fit QA.
- Algorithm 1: `alg:hdmm-retrieval`.
- Table 1: public multi-hop trio.
- Table 2: memory-family block.
- Table 3: LongMemEval module ablation.

Appendix / supplement in full PDF:

- Algorithms: value scoring, retention update, evidence-triggered revision.
- Tables: gamma sweep, evidence-boundary matrix, conditioned mechanism
  diagnostics, representative mechanism traces, theory-prediction status, Mem0
  positioning, plus supporting appendix evidence.

## Visual QA

- Main review pages 1--8 have no visible figure/table overflow or overlap.
- Figure 1 is readable, single-column, and now has a clear three-stage hierarchy:
  similarity failure, dynamic memory state, Amygdala ranking. The active version
  is `paper/figures/figure1_v28_candidate_3_score10.png`.
- Main tables are dense but readable and aligned.
- Appendix tables are dense but do not show visible layout failures in the full
  PDF contact sheet.
- Current compile state from Round 23: `main.pdf` and `main_review.pdf` have
  zero unresolved-reference and zero overfull-box markers.

## Judgment

All required figures/tables for submission are complete and safe. The current
active Figure 1 is the best screened figure after multiple rounds: initial Banana
raster candidates, TikZ replacement, Round 23 visual hierarchy polish, V26
multi-candidate generation/rubric scoring, V27 user-methodology generation, and
V28 hybrid iteration.

The selected V26 candidate scored `96/100` under
`figures/prompts/figure1_candidate_scoring_rubric_v26.md` and passed page-fit
compile. After the user's correction, a V27 prompt was written from the
project-specific top-conference research-figure methodology and four more
AI-drawn candidates were generated. The best V27 candidate scored `94/100`, but
did not clearly beat the active V26 figure. A second V28 hybrid iteration then
generated three more AI-drawn candidates; V28 candidate 3 scored `97/100`, was
inserted into `paper/main.tex`, and passed compile/page-fit QA.

Honest status: the figure/table package is submission-safe and visually strong,
but the right claim is not "all possible figures are finished forever." The
current active Figure 1 is the best screened candidate so far after multiple AI
rounds and one TikZ fallback round. Additional score-10 visual work should
continue only if it can beat the active V28 figure on single-column readability
and mechanism clarity, not merely produce more decorative variants.

