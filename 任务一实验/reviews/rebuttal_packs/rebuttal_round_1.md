# Rebuttal Pack Round 1

Date: 2026-05-11

## K23: HippoRAG2 Proxy Is Not Official-Stack Reproduction

We agree that our local HippoRAG2-style proxy should not be read as a cell-by-cell reproduction of the published NV-Embed-v2 + GPT-OpenIE stack. We therefore revised the paper to state this explicitly in the multi-hop table notes, limitations, and conclusion. The reported multi-hop gains are same-runner comparisons under the disclosed MiniLM/OpenIE setup; published HippoRAG2 numbers are included only as external reference anchors. To test whether the gains are merely an artifact of weak embeddings, we report a bge-m3 substitution on MuSiQue where the relative HDMM-vs-baseline deltas remain within +/-0.007 R@5. A strict NV-Embed-v2 retest is documented as camera-ready follow-through rather than claimed as completed evidence.

## K50: Geometry Is Not Pure Decoration

The revision separates two claims that were previously easy to conflate. The retention update `r_i(tau)` is scalar, and the Poincare derivation is an intuition for its closed form. In contrast, the ranking distance `d_geom` is an inference-time Poincare-disk geodesic computed with an arccosh formula. The paper now states this distinction in the method and appendix and removes the unsafe claim that all runtime arithmetic is Euclidean/scalar. We also connect the geometry to the ablation: disabling the geodesic term and falling back to flat cosine-style retrieval reduces LongMemEval recall, so the geometric term is not merely a notational overlay.

## K52: Estimator Choice Is Rule-Based

The estimator choice is now stated as a pre-result decision rule: use a one-shot LLM judge only when session-level, user-stated episodic-fact annotations align with the value concept; otherwise use corpus-level NPMI, optionally mixed with query relevance for topical QA. This predicts the observed LongMemEval/LoCoMo/LaMP-QA split rather than explaining it after the fact. The appendix further records prompt-level entity-free design, NPMI as an entity-frequency null, and cross-family agreement across three LLM families with Spearman correlations in [0.884, 0.897].

## K12: Revision Is Provisional

We no longer present revision as one of the empirically confirmed headline mechanisms. The main contribution is restricted to three persistent ranking mechanisms: value scoring, time-aware retention, and geometry-aware retrieval. Revision is described as a provisional conflict-handling extension whose current ablation is statistically null under both cosine and NLI triggers. This preserves the safety motivation without overstating its measured contribution.
