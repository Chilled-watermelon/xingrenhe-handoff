# Theory-First Closed Loop Methodology

Date: 2026-05-16

Purpose: a reusable workflow for turning paper ideas into stronger conference
submissions through theory-first iteration, independent reviewer scoring, small
pilot falsification, and only then larger experiments.

## Core Belief

If the theory is weak, experiments will eventually look accidental. Strong
experiments should test a theory, not rescue an unclear one.

The working order is therefore:

1. theory clarity;
2. falsifiable prediction;
3. small pilot;
4. targeted experiment;
5. writing / figure / table integration;
6. fresh strict review;
7. repeat.

## Loop Definition

Each iteration must produce:

- a cold reviewer score that ignores previous effort;
- a theory attack list;
- a reconstructed theory or narrowed claim;
- falsifiable hypotheses;
- a smallest-useful pilot plan;
- manuscript patches only for claims that survive;
- a fresh compile / visual QA if the paper changed.

## Independent Scoring Rule

Every review round is a new reviewer. The score does not automatically rise
because work was done. The reviewer only sees the current paper package.

Forbidden scoring behavior:

- "we fixed something, therefore add points";
- "the assistant knows the hidden evidence";
- "the previous round already accepted this";
- "the experiment exists somewhere but is not visible";
- "the theory is good because the result improved."

Required scoring behavior:

- score from the visible PDF / package only;
- ask what a skeptical reviewer can still attack;
- separate theory strength from empirical strength;
- separate real claims from future-work aspirations;
- report when a module should be demoted or removed.

## Theory-First Review Questions

For each paper, ask:

1. What is the actual failure mode?
2. What is the smallest new state variable or mechanism needed to address it?
3. Is the mechanism inevitable under the claimed principle, or merely plausible?
4. What prediction would be false if the theory is wrong?
5. Which existing result directly tests that prediction?
6. Which small pilot could falsify it in under one hour?
7. Which module is aesthetically attractive but empirically unsupported?
8. Which analogy from nature/cognition is useful, and where does it become
   misleading?

## Using Human Insight

When the user has a conceptual intuition from nature, cognitive science, dynamic
vision, memory, or emotion, do not directly turn it into a claim. First translate
it into:

- an operational variable;
- an algorithmic mechanism;
- a falsifiable prediction;
- a boundary condition.

Example pattern:

- intuition: human attention is dynamic rather than static;
- variable: time-varying availability / salience;
- mechanism: value-regularized drift or dynamic gating;
- prediction: gains grow when useful evidence is delayed, rare, or semantically
  non-obvious;
- boundary: no claim of biological modeling.

## Pilot-First Experiment Policy

Do not run full experiments while theory is unclear. Use small pilots to test
whether the theory has a real empirical handle.

Good pilots:

- use cached artifacts;
- run on 20--100 examples;
- answer one theoretical question;
- produce a go/no-go decision;
- do not create new headline claims unless scaled and verified.

Bad pilots:

- broad sweeps without a theory;
- changing many variables at once;
- using a weak baseline to create artificial lift;
- testing a module that the current story no longer needs.

## Amygdala-Specific Current Theory Loop

Current theory principle to test:

> Long-term agent memory retrieval should rank memories by expected contextual
> utility under temporal drift and graph reachability, rather than semantic
> similarity alone.

Keep:

- value-decoupled retrieval as the failure mode;
- dynamic memory state;
- value-regularized retention;
- retention-weighted graph walk;
- bounded availability-distance ranking;
- revision only as a secondary state-maintenance hook.

Current falsifiable hypotheses:

- H1: gains are larger when dense semantic retrieval returns similar but low-value
  memories.
- H2: gains are larger when support is temporally displaced or corrected later.
- H3: the geodesic term helps most when support requires graph reachability
  beyond dense neighbors.
- H4: revision should only become a main claim if a dynamic-conflict subset shows
  future retrieval improvement.

Current no-heavy policy:

- use existing LongMemEval cached artifacts first;
- run bucketed pilots before any new large experiment;
- only promote a result into the paper if it directly tests a written theory
  prediction.

## Stop Condition

The loop is not complete when the author feels the paper improved. It is complete
only when multiple fresh strict reviews, run from the current visible paper
package, stably score around the target level and no obvious theory/claim/fairness
attack remains.

