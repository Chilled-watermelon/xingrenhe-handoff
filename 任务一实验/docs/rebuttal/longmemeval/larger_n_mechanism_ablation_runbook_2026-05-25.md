# Larger-N LongMemEval Mechanism Ablation Runbook

Purpose: produce the one experiment that would most objectively raise the EMNLP
submission score beyond text-only fixes: a larger-sample mechanism ablation whose
snapshot construction matches the main `n=100` mechanism panel.

## What Not To Promote

Do not promote the existing coarse `N=500` mechanism rows as mechanism evidence.
They are useful only for overall Amygdala-vs-PPR lift robustness, because the
coarse snapshot uses a different builder, regex triples, and different particle
granularity. In that setting, `wo_value`, `wo_retention`, and `wo_graph` can
outperform full, which makes it unsuitable as a clean mechanism panel.

## Preferred Experiment

Run a same-snapshot-family larger-N ablation:

- `N=200` or `N=300` is acceptable if `N=500` is too slow.
- The snapshot builder should match the main W1 `n=100` pipeline as closely as
  possible: same particle construction, same OpenIE-style triples, same Sonnet
  value prompt hash `456a4effc462`, same `gamma=8.0`, same `score-version v1`.
- Required variants: `full,wo_value,wo_retention,wo_graph,wo_revision`.
- Required baselines: PPR and H2-style proxy, same MiniLM embedder unless the
  whole panel is re-run with a stronger embedder.

## Current Blocker

The current `experiments/` directory does not contain a W1-compatible larger-N
snapshot builder. It contains:

- `experiments/build_longmemeval_base_snapshot.py`: usable for overall N=500
  robustness only, not clean mechanism attribution.
- `experiments/build_longmemeval_snapshot_v2.py`: recomputes value scores on an
  existing snapshot but does not build a larger W1-compatible particle/triple
  snapshot.
- `experiments/build_longmemeval_snapshot_v3_llm_judged.py`: annotates an
  existing snapshot with frozen LLM value scores.

Therefore, the only paper-promotable larger-N mechanism experiment requires
restoring or implementing the W1-equivalent particle/triple snapshot builder
first. Without that, rerunning the existing coarse N=500 panel will not improve
the paper's mechanism evidence.

## Command Template After W1-Compatible Snapshot Exists

Run from `任务一实验/` with your real API key already exported in the shell:

```bash
export OPENAI_API_KEY="$YOUR_LLM_API_KEY"

# 1. Build the larger LongMemEval arena / QA split.
# Replace this with the W1-equivalent builder if you have it restored.
.venv_eval/bin/python experiments/build_longmemeval_coverage.py \
  --num-questions 300 \
  --target-tokens 300000 \
  --seed 42 \
  --out-corpus data/longmemeval_s_300k_arena.txt \
  --out-qa data/longmemeval_s_300k_qa.json \
  --out-manifest data/longmemeval_s_300k_manifest.json

# 2. Build a W1-equivalent snapshot.
# This is the critical step. Use the restored W1-compatible builder here.
# Do not use experiments/build_longmemeval_base_snapshot.py if the goal is
# mechanism attribution.
<W1_COMPATIBLE_SNAPSHOT_BUILDER_COMMAND> \
  --arena data/longmemeval_s_300k_arena.txt \
  --output data/longmemeval_s_300k_snapshot_w1_compatible.json

# 3. Apply the same frozen one-time memory value annotation.
.venv_eval/bin/python experiments/build_longmemeval_snapshot_v3_llm_judged.py \
  --snapshot-v1 data/longmemeval_s_300k_snapshot_w1_compatible.json \
  --output data/longmemeval_s_300k_snapshot_v3_llm_judged_sonnet46.json \
  --model "[L]claude-sonnet-4-6" \
  --base-url "https://new.lemonapi.site/v1" \
  --workers 16 \
  --prompt-template longmemeval

# 4. Run the full same-runner mechanism panel.
.venv_eval/bin/python experiments/run_hdmm_ablation_longmemeval.py \
  --qa data/longmemeval_s_300k_qa.json \
  --snapshot data/longmemeval_s_300k_snapshot_v3_llm_judged_sonnet46.json \
  --bench longmemeval_s_300k \
  --gamma 8.0 \
  --n-questions 300 \
  --variants full,wo_value,wo_retention,wo_graph,wo_revision \
  --baseline-mode ppr \
  --score-version v1 \
  --out-dir data/ablation/v1_llm_n300_w1compatible

# 5. Run the H2-style proxy panel for the full row.
.venv_eval/bin/python experiments/run_hdmm_ablation_longmemeval.py \
  --qa data/longmemeval_s_300k_qa.json \
  --snapshot data/longmemeval_s_300k_snapshot_v3_llm_judged_sonnet46.json \
  --bench longmemeval_s_300k \
  --gamma 8.0 \
  --n-questions 300 \
  --variants full \
  --baseline-mode hipporag2_proxy \
  --score-version v1 \
  --out-dir data/ablation/v1_llm_n300_w1compatible_proxy
```

## Acceptance Criteria

The result is paper-promotable only if:

- Full Amygdala remains above PPR on R@2 and R@4 with paired-bootstrap
  `p<0.001`.
- `wo_value`, `wo_retention`, and `wo_graph` are each below full on R@4, ideally
  with paired-bootstrap `p<0.05`; `wo_revision` may remain null.
- The snapshot construction is documented as W1-compatible, not the existing
  coarse `N=500` minimal builder.
- Per-question result JSONs contain `per_question`, `gt_particle_ids`,
  `baseline_top4`, `hdmm_top4`, `hdmm_recall2`, and `hdmm_recall4`.

## What To Send Back

Send me these files or their paths:

- `data/longmemeval_s_300k_manifest.json`
- `data/longmemeval_s_300k_snapshot_v3_llm_judged_sonnet46.json`
- all five PPR ablation JSONs under `data/ablation/v1_llm_n300_w1compatible/`
- the H2-proxy full JSON under `data/ablation/v1_llm_n300_w1compatible_proxy/`

I will then compute paired bootstrap CIs, update the main table if justified,
rewrite the claim boundary, recompile the PDF, and upload the replacement.

## Existing Coarse N=500 Reproduction Only

If you only need to reproduce the already documented coarse N=500 robustness
row, use the commands in
`docs/rebuttal/longmemeval/n500_robustness_audit.md`. Those results should stay
as overall-lift robustness evidence and should not replace the main mechanism
ablation table.
