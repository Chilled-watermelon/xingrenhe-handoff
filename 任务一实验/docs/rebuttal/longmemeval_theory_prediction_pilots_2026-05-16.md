# LongMemEval Theory-Prediction Pilots

Date: 2026-05-16

Purpose: test the new theory framing using cached artifacts only. No new model
calls or heavy experiments were run.

Source artifact:

- `data/ablation/longmemeval_theory_prediction_pilots_2026-05-16.json`

## H1: Value-Decoupled Retrieval

Prediction: gains should be larger when PPR misses the support and the gold
support carries higher value than the PPR top-4.

Operational bucket: PPR R@4 miss and either support mean value in the top third
or support-vs-PPR-top4 value gap > 0.25.

Result:

- Positive bucket: `n=60`, mean `ΔR@4(full - PPR)=+0.333`, median `+0.250`.
- Other bucket: `n=40`, mean `+0.023`, median `0.000`.
- Value-module delta is also larger in the positive bucket:
  `+0.046` vs `+0.031`.

Judgment: **supported**. This is the strongest pilot result and should be used
as the theory-facing analysis.

## H2: Temporal Displacement

Prediction: gains should be larger for multi-session, temporal-reasoning, or
knowledge-update questions.

Result:

- Temporal/update/multi-session bucket: `n=76`, mean `ΔR@4=+0.189`.
- Other bucket: `n=24`, mean `ΔR@4=+0.271`.
- Retention-module delta is larger in the temporal bucket (`+0.043` vs `+0.021`),
  but the aggregate full-vs-PPR gain is not larger.

Judgment: **mixed / not headline-ready**. The coarse question-type proxy is not
enough to claim temporal displacement as a demonstrated main effect. Keep this
as a hypothesis or boundary, not a main claim.

## H3: Retained-Path Reachability

Prediction: gains should be larger when PPR misses support and graph/retention
can recover it through retained paths.

Result:

- PPR-miss bucket: `n=65`, mean `ΔR@4(full - PPR)=+0.312`.
- PPR-hit bucket: `n=35`, mean `+0.016`.
- However, graph/retention ablation deltas are not larger in the PPR-miss bucket
  (`+0.031` miss vs `+0.050` hit).

Judgment: **partially supported**. The method clearly helps when PPR misses, but
this pilot does not isolate graph reachability as the sole cause. The safe claim
is recovery under PPR-miss / value-decoupled cases, not a strong graph-path
causal claim.

## Manuscript Use

Safe main-text claim:

> A cached prediction audit shows that most of the LongMemEval gain is
> concentrated in value-decoupled PPR-miss cases.

Unsafe claims:

- "Temporal displacement is the dominant source of gains."
- "Graph reachability alone explains the recovery."
- "All three theoretical predictions are proven."

## Next Step

For a stable 9/10 theory score, the next pilot should define a sharper graph-path
proxy: seed-to-support shortest path or dense-support rank, if cached graph
artifacts expose enough structure. Do not run a broad experiment sweep yet.

