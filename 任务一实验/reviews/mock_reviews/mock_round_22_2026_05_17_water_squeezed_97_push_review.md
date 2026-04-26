# Mock Round 22 — Water-Squeezed 9.7 Push Review

Date: 2026-05-17

Material reviewed:

- `paper/main.tex`
- `paper/main.pdf`
- `paper/main_review.pdf`
- `data/ablation/longmemeval_conditioned_mechanism_casebook_2026-05-17.json`
- `docs/todo/2026-05-17_round22_97_target_workplan.md`

Reviewer role: fresh strict EMNLP 2026 reviewer, with no obligation to reward
effort. The review asks whether a cold reader sees a strong, clean contribution
or a patched defensive paper.

## Overall Score

**Score: 4.75--4.85 / 5**  
Internal 10-point equivalent: **9.5--9.7 / 10**.

This round is a real improvement over Round 21. The paper now surfaces the
conditioned mechanism evidence in the main text instead of burying it in the
appendix, and the abstract/introduction no longer spend scarce attention on
defensive implementation disclaimers. The result is closer to an inevitable
scientific story: value-decoupled retrieval is the failure mode; Amygdala changes
the ranking state; the recovered PPR-miss slice is where the effect concentrates.

## What Now Looks Strong

1. **The main story is sharper.** The abstract now ends on mechanism-localized
   audit evidence rather than caveats about what is not reproduced. This improves
   first-pass reviewer perception.

2. **The theory is visible before the appendix.** The Method now points to a
   score-margin certificate that explains when retained value/graph evidence can
   overcome a dense/PPR disadvantage. This directly answers the "weighted
   reranker" attack.

3. **The experiment is less watery.** The main text now reports the most
   diagnostic conditioned slice: recovered PPR-miss cases (`n=21`) gain `+0.651`
   R@4 on average, while value-decoupled temporal/update cases (`n=41`) have
   stronger module deltas. This is more convincing than the previous coarse
   "mixed diagnostics" framing.

4. **Build and audit quality are high.** Evidence values were machine-checked
   against the JSON artifact; both PDFs compile cleanly; page 9 starts with
   Limitations; logs have zero unresolved references and zero overfull boxes.

## Remaining Deductions

1. **Figure 1 still caps perceived polish.** It is clean and functional, but not
   yet a top-tier architecture figure. This is now the largest remaining
   perception gap.

2. **Mem0 tie is still a ceiling for leaderboard-minded reviewers.** The paper
   handles the tie honestly and gives a stronger scientific reason to care, but a
   reviewer who values production performance above mechanism interpretability
   may score below 9.7.

3. **The appendix is evidence-rich but dense.** A reviewer who reads the appendix
   will be convinced; a reviewer who only skims may miss some of the strongest
   casebook evidence.

## Verdict

The current manuscript is no longer just "accept-leaning"; it is a strong accept
candidate for reviewers who value mechanistic memory systems and careful
auditing. A cold fair score is now approximately **9.5--9.7/10**.

I would not yet declare a stable 9.7 across all reviewer types because the visual
anchor and Mem0 tie still create plausible score variance. The next loop should
be a focused perception loop: polish Figure 1's visual hierarchy and make the
first two pages feel less like a benchmark report and more like a top-conference
mechanism paper.

