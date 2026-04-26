# Mock Round 15 — Fresh Theory-First Review

Date: 2026-05-16

Reviewer stance: new strict EMNLP reviewer, cold-started from the current
manuscript theory/method sections. This review ignores prior effort and scores
only what is visible in the current paper package.

## Score

Theory / method innovation score: **4.05 / 5**.

Overall paper score under a theory-first reviewer: **4.20--4.35 / 5**.

Internal 10-point interpretation: **8.1--8.4 / 10**, not yet a stable 9.

## Cold Judgment

The paper now has a recognizable formal method: dynamic memory state, value
scoring, retention dynamics, retention-weighted PPR, geodesic ranking, a
conservative PPR reduction, and an optional revision hook. This is enough for a
solid empirical method paper.

It is not yet a deeply convincing theory paper. The current theory explains why
high-value memories remain available under the chosen retention curve, but it
does not yet provide a strong organizing principle that makes all components feel
inevitable. A skeptical reviewer can still say: value, time, graph diffusion,
and geodesic distance are reasonable ingredients, but the paper has not fully
shown why this is the right coupling rather than a well-tuned engineering stack.

## Main Theoretical Weaknesses

### 1. The unifying principle is still verbal rather than mathematical

The phrase "value decides what survives, time decides what remains salient, and
geometry decides what is reachable" is memorable, but the method equations do
not yet make it a single optimization or invariance principle. The current
formalism defines components sequentially. It does not define a target functional
such as expected user-usefulness under temporal drift and graph reachability.

Reviewer attack: "This is a collection of plausible modules, not a theory."

### 2. Value is still estimator-dependent

The paper handles this honestly with a pre-specified scorer rule, prompt/parser
release, and entity-free checks. Still, the theory depends heavily on the
existence of a reliable `m_i`. If `m_i` is noisy, saturated, or benchmark-fit,
the theorem can hold while retrieval quality fails.

Reviewer attack: "Your theory proves retention for whatever the value estimator
calls valuable, not for genuinely useful memories."

### 3. The geodesic term is under-justified as retrieval geometry

The appendix carefully avoids overclaiming hyperbolic embedding learning. That
is good. But the remaining question is: why should the closed-form Poincare
distance be the right distance for this retrieval task, rather than a
post-hoc-shaped penalty term?

Reviewer attack: "The hyperbolic story is an elegant wrapper around a scalar
decay penalty."

### 4. The theorem is safe but weak

The high-value retention bound is mathematically valid and useful as a sanity
check. But it proves non-collapse of edge mass, not correctness, ranking
dominance, or superior retrieval. It is a local property of a chosen functional
form.

Reviewer attack: "This theorem does not explain the empirical gains."

### 5. Revision is conceptually interesting but empirically unsupported

Demoting revision is correct. But including it still creates cognitive overhead.
The paper must keep it clearly secondary unless a dedicated dynamic-conflict
pretest shows it is useful.

Reviewer attack: "Why include a module that does not move the main metric?"

## What Is Actually Valuable And Should Be Kept

1. **Value-decoupled retrieval as the failure mode.** This is the strongest
   theoretical framing. It distinguishes the paper from semantic retrieval and
   graph-RAG baselines.

2. **Dynamic memory state.** The tuple `z_i=(x_i,e_i,t_i,c_i,m_i,v_i,r_i(tau))`
   is a useful abstraction and supports clean ablations.

3. **Value-regularized retention.** The idea that value slows drift is the most
   natural scientific core. It has a plausible cognitive analogy but is still
   operational.

4. **Retention-weighted graph walk.** This is the concrete algorithmic mechanism
   that turns theory into retrieval behavior.

5. **Boundary honesty.** The paper's willingness to demote revision and scope
   multi-hop claims increases trust.

## Theory Reconstruction Proposal

Reframe the method around one central principle:

> Long-term agent memory retrieval should rank memories by **expected contextual
> utility under temporal drift and graph reachability**, rather than by semantic
> similarity alone.

Under this principle:

- `m_i` estimates user-conditioned utility.
- `v_i` estimates default drift / instability.
- `r_i(tau)` is value-regularized availability.
- `T^r` converts availability into graph reachability.
- `d_geom` is a bounded availability-distance penalty, not a claim about learned
  hyperbolic representations.
- revision is a state-maintenance hook for contradictory evidence, not part of
  the main ranking theory.

This gives the paper a cleaner theory:

1. **Failure mode:** semantic similarity is not enough when value and recency
   decouple.
2. **State variable:** memory should carry utility and availability, not only
   content embedding.
3. **Dynamic law:** high-value memories resist drift.
4. **Reachability law:** graph walks should preserve paths through still-available
   memories.
5. **Prediction:** gains should be largest when useful memories are semantically
   non-obvious, temporally delayed, or reachable through retained graph paths.

## Falsifiable Hypotheses For Fast Iteration

These should be tested before any heavy experiment:

### H1: Value-decoupling predicts gains

Queries where dense top-1/top-2 retrieval returns semantically similar but
low-value memories should show larger `Amygdala - PPR/H2` gains than ordinary
queries.

Fast pilot: sample 30--50 LongMemEval queries; bucket by whether dense retrieval
misses the gold/value memory; compare R@4 deltas.

### H2: Retention matters when support is temporally displaced

The method should help more when supporting evidence is older or when a recent
correction changes the useful memory.

Fast pilot: bucket LongMemEval by query-support time gap; report R@4 deltas per
bucket.

### H3: Geodesic term matters only when graph reachability is nontrivial

The flat retrieval ablation should be weakest on queries where dense similarity
already finds the support, and strongest when the answer requires graph path
expansion through retained nodes.

Fast pilot: bucket by dense-support rank or number of graph hops from seed to
support; compare flat vs full.

### H4: Revision should not be a main claim without a dynamic-conflict subset

If revision is retained as a future-state hook, it needs a small conflict-focused
diagnostic, not a main benchmark claim.

Fast pilot: construct or identify 20 contradiction/update cases; compare whether
future retrieval prefers new evidence after revision.

## First Actionable TODOs

1. Add a compact "design principle and testable predictions" paragraph to the
   Method section. It should not overclaim; it should make the theory coherent.
2. Tighten the geodesic explanation: call it an availability-distance penalty
   inside bounded retrieval geometry, not a learned hyperbolic representation.
3. Add a reviewer-facing note that the strongest prediction is not "always
   better", but "better under value-decoupled and temporally displaced support."
4. Create a lightweight pilot script plan for H1--H3 using existing cached
   LongMemEval artifacts only.
5. Do not run heavy experiments until the theory predictions are written clearly
   enough that the pilots have something to falsify.

## Current Verdict

The paper is acceptable-leaning, but not yet theory-stable at 9/10. The next
score lift should come from making the method feel less like four plausible
modules and more like one theory of value-conditioned memory availability.

