# K23 Strict Retest Execution Pack

Date: 2026-05-12
Purpose: turn the remaining HippoRAG2 comparison gap into a concrete,
auditable execution plan rather than an informal caveat.

## Current State

The manuscript does **not** claim a strict reproduction of the published
HippoRAG2 `NV-Embed-v2` stack. Current same-runner MiniLM results are framed as
a disclosed runner comparison. The `BAAI/bge-m3` stronger-embedder audit has now
been completed for the full public multi-hop trio.

Existing artifacts:

- `data/official_bench/musique/eval_gamma1.0_sq0.6_n1000_bge_m3.json`
- `data/official_bench/musique/build_info_bge_m3.json`
- `data/official_bench/2wikimultihopqa/eval_gamma1.0_sq0.6_n1000_bge_m3.json`
- `data/official_bench/2wikimultihopqa/build_info_bge_m3.json`
- `data/official_bench/hotpotqa/eval_gamma1.0_sq0.6_n1000_bge_m3.json`
- `data/official_bench/hotpotqa/build_info_bge_m3.json`
- `docs/rebuttal/musique/k23_bge_m3_trio_audit_2026-05-12.md`

Observed bge-m3 outcome from the completed trio: HDMM improves over both PPR and
H2-proxy at R@2, R@4, R@5, and R@10 on `MuSiQue`, `2WikiMultihopQA`, and
`HotpotQA`. The remaining gap is strict `NV-Embed-v2`, not bge-m3.

## Missing Strict Rows

The remaining strict same-runner rows are:

- `MuSiQue` + `NV-Embed-v2`
- `2WikiMultihopQA` + `NV-Embed-v2`
- `HotpotQA` + `NV-Embed-v2`

Local artifact inventory confirms that GPT-OpenIE caches are present for all
three datasets:

- `third_party/HippoRAG/outputs/musique/openie_results_ner_gpt-4o-mini.json`
- `third_party/HippoRAG/outputs/2wikimultihopqa/openie_results_ner_gpt-4o-mini.json`
- `third_party/HippoRAG/outputs/hotpotqa/openie_results_ner_gpt-4o-mini.json`

All three datasets now have bge-m3 build artifacts and evaluation JSONs.

## Reproduction Commands

Run bge-m3 rows first because they are lighter and already validated on
`MuSiQue`. Do **not** run these rows directly on the local Cursor machine: the
local guard in `run_all_bench.sh` now refuses heavy `bge-m3`/`NV-Embed-v2`
embedding jobs unless explicitly overridden for a smoke test.

Preferred cloud launcher:

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/01_当前论文项目/杏仁核/任务一实验
MODE=bge_m3_trio BUILD_BATCH=16 scripts/launch_k23_remote_retest.sh
```

If a GPU with sufficient memory is available, run the stricter NV-Embed-v2
variant. The preferred current path is low-memory multi-GPU/offload rather than
plain `DEVICE=cuda`, because the initial single-24GB placement OOM is
superseded but still a useful warning.

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/01_当前论文项目/杏仁核/任务一实验
MODE=nv_embed_v2_trio \
DATASETS=musique \
BUILD_BATCH=4 \
REMOTE_DEVICE=auto-map \
REMOTE_CUDA_VISIBLE_DEVICES=1,4,6,7 \
NV_MAX_MEMORY_CUDA=20GiB \
scripts/launch_k23_remote_retest.sh
```

Expected remaining NV output files:

- `data/official_bench/{dataset}/eval_gamma1.0_sq0.6_n1000_NV-Embed-v2.json`

## Acceptance Gate

For each completed row, require:

- `experiments/summarize_official_bench.py --gate-deltas --datasets musique,2wikimultihopqa,hotpotqa --eval-suffix _bge_m3 --require-embedder BAAI/bge-m3 --no-prefer-remote` passes for the bge-m3 trio.
- `experiments/summarize_official_bench.py --gate-deltas --eval-suffix _NV-Embed-v2 --require-embedder nvidia/NV-Embed-v2 --no-prefer-remote` passes for the NV-Embed-v2 rows.
- HDMM keeps positive deltas over PPR and H2-proxy at R@2/R@5.
- Manuscript wording continues to distinguish:
  - same-runner local comparison;
  - stronger-embedder invariance audit;
  - published HippoRAG2 numbers as external anchors.

## 2026-05-12 Safety / Infrastructure Update

- `run_all_bench.sh` now passes `--out-suffix` during artifact construction and
  `--art-suffix` during evaluation, so `_bge_m3` and `_NV-Embed-v2` result files
  are tied to the matching embedding artifacts rather than accidentally reading
  legacy MiniLM arrays.
- `run_all_bench.sh` now refuses heavy local `bge-m3` / `NV-Embed-v2` runs on the
  Cursor workstation unless `ALLOW_HEAVY_LOCAL=1` is explicitly set.
- `scripts/launch_k23_remote_retest.sh` performs SSH check, minimal script
  sync, remote dry-run, and remote `nohup` launch. It is the preferred entry
  point once `jiangh@10.103.16.22` is reachable.
- 2026-05-12 update: after SSH recovered, the bge-m3 trio was launched remotely
  with `REMOTE_VENV=/media/data4/jiangh/conda/envs/hdmm_nvembed_cu117`,
  `REMOTE_CUDA_VISIBLE_DEVICES=6`, `REMOTE_DEVICE=cuda`, and `BUILD_BATCH=16`.
  The run completed and passed `gate-deltas`.
- 2026-05-12 later update: strict `nvidia/NV-Embed-v2` no longer sits at the
  first OOM. The code path now supports `DEVICE=auto-map` via
  `transformers.AutoModel` + `device_map="auto"`, a MuSiQue limit300/n20
  engineering smoke completed, and the full-corpus MuSiQue strict-NV run is
  active remotely. Current gate target after completion:
  `experiments/summarize_official_bench.py --gate-deltas --datasets musique
  --eval-suffix _NV-Embed-v2 --require-embedder nvidia/NV-Embed-v2
  --no-prefer-remote`.

## Current Manuscript Action

The paper may now say that the full multi-hop trio has been retested under
bge-m3 and passes same-runner gate checks. It still must not imply that the
published HippoRAG2 `NV-Embed-v2` stack has been faithfully reproduced until
the active strict-NV JSON is available and gate-checked.
