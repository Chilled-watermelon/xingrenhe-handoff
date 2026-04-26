# Mock Round 13 — Theory And Writing Upgrade Review

Date: 2026-05-15

Reviewer stance: strict EMNLP area-chair style review focused on Method formalization, theoretical claim boundaries, and writing maturity after the Amygdala theory upgrade.

## Overall Score

Estimated overall: **4.25--4.40 / 5**, approximately **8.5--8.8 / 10** under a theory-focused reading.

Decision tendency: **accept-leaning weak accept**. The paper is now much more defensible as a method paper: the Method section has a single memory-state object, a matrix-form graph retrieval rule, a conservative PPR-style reduction proposition, and an explicit retrieval algorithm. The remaining gap to a confident strong accept is no longer basic theory coherence; it is presentation polish, figure quality, and whether reviewers accept the same-runner experimental framing.

## What Improved

### 1. Method now has a real mathematical object

The old setup treated memory as loosely organized triples. The revised setup defines each memory as
`z_i = (x_i, e_i, t_i, c_i, m_i, v_i, r_i(tau))`, which makes Amygdala look like a stateful memory retriever rather than a collection of modules.

### 2. Retrieval is now a formal graph method

The geometry-aware retrieval section now defines dense scores, a seed distribution, a retention-weighted transition matrix, a PPR fixed point, and a final ranking score. This is closer to the HippoRAG/HippoRAG2 style of formal method writing and should reduce reviewer concern that Amygdala is only a heuristic patch over PPR.

### 3. Relationship to PPR is conservative and defensible

The new proposition does not overclaim that HippoRAG2 is a subset of Amygdala. It states a narrow reduction: when retention is constant, geometry is disabled, and ranking uses graph mass, Amygdala reduces to a dense-seeded PPR retriever over the same graph. This is the right level of theoretical comparison.

### 4. Revision is correctly demoted

Algorithm 1 is retrieval-only. Evidence-triggered revision is now explicitly outside the headline retrieval algorithm and framed as an optional safety hook. This aligns the paper with the actual ablation evidence, where revision is not a major source of gain.

### 5. Appendix language is less risky

The old appendix wording invited reviewer attacks around physical metaphor and math-washing. The updated appendix now frames the Poincare disk as bounded-retention motivation, replaces gravitational language, and keeps the defensible theorem about high-value retention.

## Remaining Weaknesses

1. **The theory is now coherent, but still not deeply predictive.** The theorem supports bounded retention, not a stronger guarantee about downstream answer correctness or multi-hop reasoning.
2. **The algorithm is reproducible, but the page layout may be tight.** A final visual pass is still needed because Algorithm 1 adds density to the Method section.
3. **Figure 1 must match the new formalization.** The architecture figure should show memory states, retention-weighted transition construction, PPR diffusion, geometry-aware ranking, and the optional revision hook.
4. **The same-runner caveat remains central.** The paper should continue to avoid saying strict NV reproduces every published HippoRAG2 implementation detail.

## Theory/Writing Score

Before this upgrade: **7.3--7.6 / 10**.

After this upgrade: **8.5--8.8 / 10**.

Main reason: the paper now has a defensible method spine. It is not yet a theory-heavy paper in the sense of proving performance guarantees, but it no longer reads like an AI-generated collection of mechanisms.

## Actionable Next Checks

1. Redraw Figure 1 around the new Algorithm 1 and Eq. set, not around the old pipeline wording.
2. Review the final PDF visually for algorithm placement, equation wrapping, and page density.
3. Keep the revision language conservative everywhere: safety hook, not headline gain.
4. Do not add new heavy experiments unless a reviewer-facing claim expands beyond the current evidence boundary.

