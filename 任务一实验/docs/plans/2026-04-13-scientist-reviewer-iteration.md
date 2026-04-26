# Scientist vs Reviewer Iteration

## Goal

Compress the current `HDMM` story into one theory that:

- a scientist can defend mechanistically
- a reviewer can understand in one read
- predicts why gains should appear across memory, retrieval, and update tasks

## Current Problem

Right now the method story is directionally right but still too spread out:

- `value importance`
- `time-aware retention`
- `curvature-guided retrieval`
- `conflict-triggered revision`

These are individually plausible, but a reviewer can still say:

`This looks like four good ideas, not one unified principle.`

## Reviewer-Side Attack

### Attack 1: "This is just a better engineered GraphRAG."

Why it is dangerous:

- Current retrieval gains are real.
- But if the story is not unified, reviewers can reframe the whole paper as:
  `graph tuning + S_Q calibration + some memory heuristics`

What we need to answer:

- Why does the same governing variable explain both memory retention and graph retrieval priority?

### Attack 2: "Value is just rarity or surprise in disguise."

Why it is dangerous:

- If value is not sharply separated from semantic novelty or rarity, the core contribution collapses into an embedding or surprisal proxy.

What we need to answer:

- Why can a memory be low-frequency but still low-value?
- Why can a memory be common but still high-value for the user?

### Attack 3: "Curvature is decorative math."

Why it is dangerous:

- Reviewers often punish geometric framing if it feels like post-hoc reparameterization.

What we need to answer:

- Why does the geometry follow from the memory dynamics rather than being pasted on top of them?
- What exact ranking failure of flat retrieval does curvature fix?

### Attack 4: "Update is a separate module, not part of the same theory."

Why it is dangerous:

- If update is narratively disconnected, the paper becomes two papers glued together:
  retrieval + revision.

What we need to answer:

- Why is revision the natural consequence of the same value-governed memory state, rather than a separate engineering add-on?

## Scientist-Side Reconstruction

The theory should be compressed into one sentence:

`Long-term agent memory should prioritize information by user-relevant value, preserve it according to value-aware temporal dynamics, retrieve it through geometry induced by those dynamics, and revise it when new evidence changes the value-consistent state of memory.`

This gives a single causal chain:

1. memories are not equal
2. unequal value changes retention dynamics
3. retention dynamics induce retrieval geometry
4. retrieval and revision should therefore follow the same state model

That is the unified principle.

## Frozen Core Principle

Use this as the theory backbone:

`HDMM is a value-governed memory state model, not merely a retrieval model.`

Everything else becomes a consequence:

- `value importance` defines which memory matters
- `time-aware retention` defines how its state evolves
- `curvature-guided retrieval` defines how state differences shape search
- `conflict-triggered revision` defines how state is updated under contradictory evidence

## What This Principle Predicts

If the theory is right, then:

1. On personalized memory tasks, HDMM should preserve user-critical information better than semantic-only systems.
2. On multi-hop retrieval, HDMM should prioritize better evidence paths than flat graph walks.
3. On update tasks, HDMM should reduce stale-memory errors because revision is state-consistent, not append-only.
4. On ablations, removing value or flattening retrieval should reduce gains in a pattern consistent with the theory.

These are clean, falsifiable predictions.

## What Must Be De-Emphasized

To improve acceptance probability, avoid making the main story sound like physics theater.

Main text should avoid over-indexing on:

- exotic physical metaphor
- overloaded symbol language
- claims that sound broader than the experiments actually show

Main text should instead foreground:

- user-relevant value
- time-aware memory state
- geometry-aware retrieval
- evidence-consistent revision

The physics mapping can stay in method detail or appendix.

## Revised Reviewer-Facing Claims

### Claim 1

Existing memory and GraphRAG systems mostly prioritize by semantic similarity or connectivity, but they do not explicitly model which memories matter more to the user.

### Claim 2

Once value is modeled as part of memory state, retention, retrieval, and revision should not be treated as separate heuristics.

### Claim 3

HDMM unifies these three operations under one value-governed state model, which leads to gains across personalized memory, multi-hop retrieval, and dynamic update tasks.

## Immediate Experimental Consequence

This theory means the next experiments should not be framed as:

- `Does our fancy graph beat their graph?`

They should be framed as:

- `Does a value-governed memory state outperform similarity-only and topology-only memory systems across the three task families predicted by the theory?`

That framing is much stronger for EMNLP review.

## Decision

The project should move forward with:

- one unified theory sentence
- three task families
- one common failure mode of prior work
- one common explanatory mechanism for the gains

That is the version most likely to raise acceptance probability.
