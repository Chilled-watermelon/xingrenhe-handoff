# Mock Round 21 — Conditioned Theory + Casebook Review

Date: 2026-05-17

Material reviewed:

- `paper/main.tex`
- `paper/main.pdf`
- `paper/main_review.pdf`
- `data/ablation/longmemeval_conditioned_mechanism_casebook_2026-05-17.json`
- `data/ablation/longmemeval_mechanism_case_candidates_2026-05-17.json`
- `reviews/mock_reviews/mock_round_20_2026_05_17_six_issue_scientist_review.md`

Reviewer role: fresh strict EMNLP 2026 reviewer, evaluating whether the paper now
reads like a principled memory-mechanism paper rather than a tuned reranker.

## Overall Score

**Score: 4.65--4.75 / 5**  
Internal 10-point equivalent: **9.3--9.5 / 10**.

This is a stronger score than Round 20, but I would not honestly call it 9.7/10
yet. The latest iteration materially improves the theory/evidence chain: the
paper now has (i) a score-margin certificate explaining when a PPR miss can be
recovered, (ii) a conditioned mechanism diagnostic showing that the predicted
failure regime concentrates the gains, and (iii) a three-case trace gallery
covering value, temporal order, and knowledge update failures.

## What Improved

1. **Theory is less slogan-like.** The new score-margin certificate makes the
   value/retention/graph interaction inspectable in the actual ranking function.
   It still avoids claiming answer correctness or optimality.

2. **H2/H3 are no longer merely "mixed".** The old coarse temporal/path probes
   were honestly mixed. The new conditioned audit shows that inside
   value-decoupled temporal/update failures (`n=41`), value, retention, and graph
   deltas are all larger than in the non-temporal subset; inside recovered PPR
   misses (`n=21`), average recovery is `+0.651` R@4.

3. **The mechanism evidence is now plural.** The appendix now gives three
   representative traces: Samsung TV size, fence-vs-goat-hooves temporal order,
   and French-press ratio update. This is much harder to dismiss than a single
   anecdote.

4. **Reproducibility and packaging remain clean.** Both PDFs compile; page 9
   starts with Limitations; logs have zero unresolved references and zero
   overfull hboxes.

## Remaining Gap To 9.7/10

The paper is now scientifically much stronger, but the remaining gap is mostly
perception and final packaging:

- **Figure 1 is still functionally clear rather than visually excellent.** This
  caps first-impression score.
- **The main text is dense.** A fresh reviewer can follow the evidence, but the
  paper feels like it has fought many reviewer attacks. A final prose pass could
  make the story feel inevitable rather than defensive.
- **Mem0 tie remains a practical ceiling.** The tie is now positioned honestly,
  but a reviewer seeking pure leaderboard dominance can still prefer Mem0's
  production baseline unless they value mechanism interpretability.

## Acceptance Judgment

I would now recommend **Accept**, with a plausible **Strong Accept from a reviewer
who values mechanism auditability**. A fair cold reviewer should land around
**9.3--9.5/10**, not yet a fully stable 9.7. The next highest-yield loop is not a
new large experiment; it is a final "narrative compression + Figure 1 polish"
loop that makes the same evidence feel less defensive and more inevitable.

