# EMNLP 4.0 Evidence Push Audit

Date: 2026-05-25

Goal: determine whether we can safely raise the submission toward a near-4.0
score by adding larger-N mechanism evidence, rather than only preserving the
already-submitted larger-N overall-lift claim.

## 1. Failure Autopsy

Fresh same-boundary W1-like N=200 Sonnet value annotation was completed before
this audit:

- snapshot: `data/longmemeval_s_200k_w1like_snapshot_v3_llm_judged_sonnet46_fresh.json`
- particles: 2519
- successful LLM scores: 2514 / 2519
- prompt hash: `456a4effc462`

The v1 scoring rule fails at larger N because `m` enters the retention radius as
`A_i=max(eps, v_i-gamma*m_i)`. At `gamma=8`, this saturates a large fraction of
particles:

| Group | Saturation rate |
|---|---:|
| all particles | 34.1% |
| gold-support particles | 93.2% |

The support-side saturation is the key mechanism failure: high-value support
particles are pushed into a narrow near-origin radius band, which weakens their
relative ranking. This explains why removing value/retention/graph can improve
R@4 on N=200.

## 2. Candidate A: Existing v3 Decoupled Scoring

Candidate A reuses the existing `score-version v3` path in
`experiments/hdmm_score_v3.py`, where retention no longer depends on `m` and
value enters as a query-aligned multiplicative score boost.

Artifacts:

- `data/ablation/v3_confirm_n100/`
- `data/ablation/v3_confirm_n200/`
- H2-style proxy full rows:
  - `data/ablation/v3_confirm_n100_h2proxy/`
  - `data/ablation/v3_confirm_n200_h2proxy/`

Outcome:

| Sample | Full R@4 | Full-PPR R@4 | `wo_value-full` | `wo_retention-full` | `wo_graph-full` |
|---|---:|---:|---:|---:|---:|
| N=100 | 0.3797 | +0.2445 | -0.0759 | +0.0033 | +0.0006 |
| N=200 | 0.3786 | +0.2651 | +0.0325 | -0.0025 | +0.0500 |

H2-style proxy check:

| Sample | Full R@4 | Full-H2-proxy R@4 |
|---|---:|---:|
| N=100 | 0.3797 | +0.2044 |
| N=200 | 0.3786 | +0.2413 |

Verdict: fails gate. It preserves a strong overall lift, but graph ablation
outperforms full on N=200 and retention is not a clean positive module on N=100.

## 3. Candidate B: Gamma Saturation Sweep

Candidate B keeps the submitted v1 scoring rule but tests whether a lower gamma
avoids value-retention saturation. We pre-registered `gamma in {1,2,4,8}`.

Artifacts:

- `data/ablation/gamma_confirm_n100_g1/`
- `data/ablation/gamma_confirm_n100_g2/`
- `data/ablation/gamma_confirm_n100_g4/`
- `data/ablation/v1_llm/` for N=100 gamma 8
- `data/ablation/gamma_confirm_n200_g1/`
- `data/ablation/gamma_confirm_n200_g2/`
- `data/ablation/gamma_confirm_n200_g4/`
- `data/ablation/v1_llm_n200_w1like_fresh/` for N=200 gamma 8
- H2-style proxy full rows for the best representative gamma-2 candidate:
  - `data/ablation/gamma_confirm_n100_g2_h2proxy/`
  - `data/ablation/gamma_confirm_n200_g2_h2proxy/`

Outcome:

| Sample | Gamma | Full R@4 | Full-PPR R@4 | `wo_value-full` | `wo_retention-full` | `wo_graph-full` |
|---|---:|---:|---:|---:|---:|---:|
| N=100 | 1 | 0.3205 | +0.1852 | -0.0167 | -0.0142 | -0.0142 |
| N=100 | 2 | 0.3711 | +0.2359 | -0.0674 | -0.0649 | -0.0649 |
| N=100 | 4 | 0.3547 | +0.2195 | -0.0509 | -0.0484 | -0.0484 |
| N=100 | 8 | 0.3580 | +0.2220 | -0.0540 | -0.0520 | -0.0520 |
| N=200 | 1 | 0.1912 | +0.0777 | +0.2199 | +0.2230 | +0.2230 |
| N=200 | 2 | 0.3625 | +0.2490 | +0.0486 | +0.0517 | +0.0517 |
| N=200 | 4 | 0.3867 | +0.2731 | +0.0244 | +0.0276 | +0.0276 |
| N=200 | 8 | 0.3867 | +0.2731 | +0.0244 | +0.0276 | +0.0276 |

H2-style proxy check for gamma 2:

| Sample | Gamma | Full R@4 | Full-H2-proxy R@4 |
|---|---:|---:|---:|
| N=100 | 2 | 0.3711 | +0.1958 |
| N=200 | 2 | 0.3625 | +0.2252 |

Verdict: fails gate. N=100 has the desired mechanism direction for gamma 2/4/8,
but N=200 does not. Lowering gamma does not rescue larger-N mechanism
attribution; gamma 1 severely weakens the N=200 full row.

## 4. Candidate C: Value Calibration / Clipping

Candidate C was allowed only if Phase 1 showed systematic saturation. It did.
However, Candidate B already shows the practical effect of reducing saturation:
smaller gamma does not recover the larger-N mechanism pattern. More aggressive
calibration would be a new scoring method and would require a new method section,
new baselines, and new reviewer-facing justification. That is not safe as a
last-minute EMNLP replacement.

## 5. Decision

Do not update the manuscript or OpenReview.

The current uploaded paper is correctly scoped:

- larger-N evidence supports the overall Amygdala-vs-PPR lift;
- same-snapshot N=100 remains the mechanism-ablation panel;
- larger-N mechanism attribution is not claimed.

Trying to push the paper toward 4.0 by adding these larger-N mechanism results
would backfire. The fresh N=200 experiments strengthen the overall retrieval
lift but weaken the decomposed mechanism claim. Therefore the rational
submission action is to keep the current OpenReview version unchanged.

## 6. Score Implication

Text-only and metadata fixes have likely moved the paper into the approximate
3.35--3.55 / 5 band. The experiments in this audit do not justify a jump toward
4.0. Reaching that band would require a genuine method revision that makes
value, retention, and graph contributions positive on both N=100 and larger-N
same-boundary snapshots, followed by a full table rebuild.
