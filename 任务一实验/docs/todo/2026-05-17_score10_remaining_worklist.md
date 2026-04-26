# Score-10 Remaining Worklist

Date: 2026-05-17

Current strict-review state: Round 23 estimates `9.6--9.75/10` for
mechanism-oriented reviewers. The paper can hit 9.7, but not yet a guaranteed
10/10 across reviewer tastes. Remaining work is no longer broad experiment
quantity; it is about removing the last perception and evidence-variance risks.

## A. Figure Work

### A1. Generate 4--6 Figure 1 candidates from V26 prompt

Priority: high for absolute score, medium cost.

Why it matters:

- Figure 1 is the first visual anchor.
- Current TikZ figure is safe and readable, but not Illustrator-level.
- A stronger figure can raise perceived maturity without changing claims.

Plan:

- Use `figures/prompts/figure1_architecture_prompt_v26_score10_multicandidate.md`.
- Generate 3 candidates with `nano-banana-pro-4k`.
- Generate 1--2 candidates with `nano-banana-2-4k` as a cleaner diagrammatic
  alternative.
- Score each using `figures/prompts/figure1_candidate_scoring_rubric_v26.md`.
- Only replace current TikZ if a candidate scores `>=90/100` and passes page-fit
  compile.

Acceptance:

- Candidate must beat current TikZ on visual hierarchy and scientific polish.
- No malformed equations, no biological imagery, no text overlap.
- `main_review.pdf` still has page 9 starting with `Limitations`.

Current blocker:

- `XIAOYUN_API_KEY` is not present in the shell environment.

## B. High-Cost Evidence Work

### B1. Mem0 qualitative failure-mode comparison

Priority: high for 10/10, medium cost.

Why it matters:

- Mem0 is statistically tied on R@4.
- The paper currently wins scientifically by interpretability and ablatability,
  not raw metric dominance.
- A small qualitative comparison can show *why* Amygdala is more auditable even
  when tied.

Plan:

- Use existing per-query Mem0 artifact if available.
- Identify 3 cases:
  - Amygdala win / Mem0 miss;
  - Mem0 win / Amygdala miss;
  - tie with different failure mode.
- Write appendix-only table: query, system outputs, failure interpretation.

Acceptance:

- No claim that Amygdala beats Mem0 overall.
- Shows mechanism transparency advantage.

### B2. Score-margin certificate instantiation

Priority: medium-high for theory reviewers, medium cost.

Why it matters:

- The score-margin certificate is now formal but not numerically instantiated.
- A table with a few certified margins would make theory/evidence unusually
  concrete.

Plan:

- For the three casebook examples, compute or approximate the score components
  available in cached outputs.
- If exact `s_i`, `pi_i`, `d_geom` are unavailable, do not fake it; report this
  as future artifact work.

Acceptance:

- Exact numbers only if directly recoverable from artifacts.
- Otherwise keep current certificate as theoretical and casebook as empirical.

### B3. Human-readable appendix casebook page

Priority: high, low-medium cost.

Why it matters:

- The JSON artifact is auditable but not reader-friendly.
- A clean appendix table already exists, but a short narrative page could make
  reviewers actually read it.

Plan:

- Add 3 short bullet traces in appendix:
  - Similarity retrieves distractor;
  - Amygdala retrieves support;
  - which module ablation breaks the recovery.

Acceptance:

- Under 180 words total.
- Does not bloat main text.

## C. Writing / Perception Work

### C1. First two pages final prose polish

Priority: very high, low cost.

Why it matters:

- Most reviewers form their first prior from abstract, intro, and Figure 1.
- The paper is now strong; final gains come from making it feel inevitable.

Plan:

- One pass over Abstract + Introduction + Figure caption.
- Remove any sentence that sounds defensive before the reviewer has asked a
  question.
- Preserve all scientific boundaries in Method / Discussion / Limitations.

Acceptance:

- Page 1 reads as a confident mechanism paper.
- No new overclaiming.

### C2. Final reviewer simulation with three personas

Priority: high, low cost.

Personas:

- Mechanism/theory reviewer.
- Benchmark/systems reviewer.
- LLM-as-judge skeptical reviewer.

Acceptance:

- Each persona gives score and top 3 remaining objections.
- If all three are `>=9.5` and mechanism reviewer is `>=9.7`, current package is
  submission-ready except portal tasks.

## Current Recommendation

Do next:

1. Re-enable Xiaoyun key and generate 4--6 V26 Figure 1 candidates.
2. Score them against the V26 rubric.
3. Only replace TikZ if a candidate is clearly better and page-safe.
4. Then do a final three-persona cold review.

