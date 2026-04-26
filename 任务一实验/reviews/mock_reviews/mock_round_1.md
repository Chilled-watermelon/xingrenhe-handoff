# Mock Review Round 1

Date: 2026-05-11
Input: `paper/main.tex` after ACL template migration and K23/K50/K52/K12 patch.
Mode: internal cold-start red-team simulation from the PDF/source state.

## Summary

The revised manuscript is more honest and substantially less reject-deterministic than `mock_v4.5-cold`. It now avoids claiming a faithful HippoRAG2 reproduction, separates scalar retention from runtime Poincare geodesic ranking, and gives a clear estimator decision rule. However, a senior EMNLP reviewer would still see the paper as long, overburdened, and not yet cleanly positioned: the main evidence remains same-runner rather than benchmark-native, the ACL version is 21 pages including appendices, and several bibliography entries are inherited with weak/anonymous metadata.

## Strengths

- The comparison scope is now much more transparent: MiniLM/OpenIE same-runner gains are separated from published NV-Embed-v2 HippoRAG2 anchors.
- K50 is materially improved because the paper no longer says all runtime arithmetic is scalar; it identifies `d_geom` as the inference-time hyperbolic component.
- K52 is materially improved because the estimator rule is now based on annotation availability and query structure.
- K12 is safer because revision is described as provisional and not a headline ranking contributor.

## Weaknesses

1. **Meaningful Comparison remains borderline.** The paper is honest about not reproducing HippoRAG2's official stack, but honesty does not fully replace the missing strong-head-to-head. A reviewer may still ask for at least one NV-Embed-v2 fair retest.
2. **The manuscript is too long for main-paper persuasion.** In ACL review style it compiles to 21 pages including appendix, and the main text itself is dense. The core story needs compression before final submission.
3. **Bibliography trust is not clean.** Several references still contain `Anonymous` or local-PDF notes. Even if acceptable for internal notes, this is unsafe for EMNLP submission.
4. **Runtime geometry is clearer but still complex.** The paper now states the correct separation, but the relation among PPR graph walk, cosine relevance, and `d_geom` needs a simple figure.
5. **Revision is defensible but weak.** Demotion solves overclaiming, but the module may still look like unnecessary baggage unless framed as a small optional safety hook.

## Scores

| Dimension | Score | Rationale |
|---|---:|---|
| Soundness | 3.0/5 | Core mechanisms are better bounded; revision remains weak |
| Excitement | 3.0/5 | Value-governed memory is interesting, but presentation is heavy |
| Reproducibility | 3.0/5 | Same-runner disclosure and scripts help; citation/baseline gaps remain |
| Substance | 3.0/5 | Six-benchmark scope is broad but uneven |
| Meaningful Comparison | 2.5/5 | Improved honesty but still lacks official-stack fair retest |
| Overall | 3.0/5 | Borderline / weak reject to borderline |
| Confidence | 4/5 | Based on direct source and prior cold-start findings |

## Required Next Moves

- Compress the main argument and move verbose caveats to appendix while keeping honesty.
- Produce figure prompts for: method pipeline, protocol-delta honesty, estimator decision tree, and ablation summary.
- Finish citation audit before adding any new external related-work claims.
- Keep K23 at the top of the risk register until a real fair retest or final limitation wording is locked.
