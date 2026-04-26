# Score-Margin Certificate Instantiation Audit

Date: 2026-05-18

Purpose: determine whether the appendix score-margin certificate can be
numerically instantiated from existing cached artifacts without inventing hidden
ranking components.

## Certificate To Instantiate

The appendix proposition states that a support memory `s` outranks a confounder
`c` when the margin

```text
M(s,c;q) =
  lambda_s * (s_s(q) - s_c(q))
  + lambda_g * (pi_s(q) - pi_c(q))
  - lambda_d * (d_geom(s,q) - d_geom(c,q))
> 0
```

is positive.

To instantiate this exactly for a case, we need per-query, per-candidate values
for:

- dense similarity `s_i(q)`;
- graph/PPR mass `pi_i(q)`;
- geodesic distance `d_geom(i,q)`;
- the exact coefficients used in the reported run.

## Artifacts Checked

- `paper/main.tex`
- `data/ablation/v1_llm/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json`
- `data/ablation/longmemeval_mechanism_case_candidates_2026-05-17.json`
- `data/ablation/longmemeval_conditioned_mechanism_casebook_2026-05-17.json`
- `experiments/run_hdmm_ablation_longmemeval.py`
- `experiments/hdmm_score_v3.py`

## What Is Available

The current released/cached LongMemEval artifacts contain:

- gold IDs;
- PPR top-4 IDs;
- Amygdala top-4 IDs;
- per-query Recall@2 / Recall@4;
- module-ablation top-4 IDs for selected mechanism cases;
- support and distractor value summaries such as `support_mean_m`,
  `ppr_top4_mean_m`, and `value_gap`;
- preview snippets with `m` and `v`/`r_or_v` for selected particles.

The execution script `experiments/run_hdmm_ablation_longmemeval.py` confirms that
the stored per-question records only write `baseline_top4`, `ppr_top4`, and
`hdmm_top4`, not raw score-component traces.

## Missing For Exact Numeric Instantiation

The existing artifacts do **not** store exact per-candidate:

- dense score `s_i(q)` for the support/confounder pair;
- PPR / graph-diffusion mass `pi_i(q)`;
- geodesic distance `d_geom(i,q)`;
- final score decomposition for the selected support and confounder.

Because these components are not stored in the current released artifacts, an
exact numeric margin table would require re-running or instrumenting the ranking
pipeline to emit score components. It would be scientifically unsafe to
reconstruct or approximate the certificate numbers from top-4 IDs, values, or
preview snippets alone.

## Decision

Do **not** add a numerical score-margin table to the manuscript today.

Keep the score-margin certificate as a theoretical certificate and pair it with
the empirical casebook / conditioned diagnostics:

- value-decoupled PPR-miss slice: `n=60`, mean gain vs PPR `+0.333` R@4;
- value-decoupled + temporal/update slice: `n=41`, mean gain `+0.316` R@4;
- PPR miss with Amygdala R@4 >= 0.5: `n=21`, mean gain `+0.651` R@4;
- three representative cases show value, temporal-order, and knowledge-update
recoveries with module-ablation drops.

## Future Exact Artifact

If this becomes reviewer-critical, the right follow-up is a small instrumentation
run that logs, for each casebook query and each support/confounder pair:

- particle ID;
- dense score;
- retained graph/PPR mass;
- geodesic distance;
- final score;
- rank.

This is a low-cost trace run, not a broad new experiment sweep, but it should not
be faked from the current cached JSON files.

