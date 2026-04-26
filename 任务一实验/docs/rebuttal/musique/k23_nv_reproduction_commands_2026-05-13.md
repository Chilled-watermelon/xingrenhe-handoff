# K23 Strict NV Reproduction Commands

Date: 2026-05-13

Purpose: make the strict `NV-Embed-v2` same-runner trio reproducible and auditable without requiring reviewers or writers to infer commands from logs.

## Safety Boundary

Do not run strict `NV-Embed-v2` locally on the Cursor workstation. The completed run used the remote GPU/CPU-offload path with `DEVICE=auto-map`, `CUDA_VISIBLE_DEVICES=1,4,6,7`, and memory caps. Local validation should use the non-heavy verifier commands below.

## Remote Execution Protocol

The successful run followed a gated sequence:

1. Launch / complete MuSiQue strict NV first.
2. Gate-check MuSiQue.
3. Only if MuSiQue passes, release `2wikimultihopqa` and `hotpotqa`.
4. Sync JSON/log artifacts locally.
5. Run local table verifier, paired-bootstrap secondary audit, and mechanism case audit.

The breakpoint-friendly watchdog is:

```bash
cd /home/jiangh/杏仁核/任务一实验
VENV=/media/data4/jiangh/conda/envs/hdmm_nvembed_cu117 \
CUDA_VISIBLE_DEVICES=1,4,6,7 \
HF_HOME=/home/jiangh/hf_cache_nv_embed_v2 \
HF_ENDPOINT=https://hf-mirror.com \
PYTORCH_CUDA_ALLOC_CONF=max_split_size_mb:128 \
NV_MAX_MEMORY_CUDA=20GiB \
NV_MAX_MEMORY_CPU=160GiB \
NV_MAX_LENGTH=256 \
MUSIQUE_SUFFIX=_NV-Embed-v2_full_musique \
NEXT_SUFFIX=_NV-Embed-v2_overnight \
NEXT_ART_SUFFIX=NV-Embed-v2_overnight \
NEXT_DATASETS="2wikimultihopqa hotpotqa" \
scripts/overnight_nv_watchdog.sh
```

## Gate Commands

MuSiQue:

```bash
python experiments/summarize_official_bench.py \
  --gate-deltas \
  --datasets musique \
  --eval-suffix _NV-Embed-v2_full_musique \
  --require-embedder nvidia/NV-Embed-v2 \
  --no-prefer-remote
```

2Wiki + Hotpot:

```bash
python experiments/summarize_official_bench.py \
  --gate-deltas \
  --datasets 2wikimultihopqa,hotpotqa \
  --eval-suffix _NV-Embed-v2_overnight \
  --require-embedder nvidia/NV-Embed-v2 \
  --no-prefer-remote
```

Local non-heavy verification:

```bash
python experiments/audit/strict_nv_table_verifier.py
python experiments/audit/strict_nv_trio_secondary_audit.py
python experiments/audit/strict_nv_mechanism_case_audit.py
python experiments/audit/strong_baseline_table_verifier.py
```

## Artifact Paths

| Artifact | Size bytes | SHA256 |
|---|---:|---|
| `data/official_bench/musique/eval_gamma1.0_sq0.6_n1000_NV-Embed-v2_full_musique.json` | 496473 | `8d8580986f9014aafc3e6a4e99084cd6cb8c2d6c5da69120202f34e9982f9498` |
| `data/official_bench/2wikimultihopqa/eval_gamma1.0_sq0.6_n1000_NV-Embed-v2_overnight.json` | 424584 | `79638f58ae657d0ded6fc9d1bdea5b8e4a805c4881d634b52d55ddaf7a727e42` |
| `data/official_bench/hotpotqa/eval_gamma1.0_sq0.6_n1000_NV-Embed-v2_overnight.json` | 450274 | `633159154d2b905a8206396116acfec30898ce0411b6a76caa77695025892663` |
| `data/official_bench/logs/eval_musique_n1000_NV-Embed-v2_full_musique.log` | 4856 | `ea16b707daade9b51a15ff7533dffb0e329fc5463a6d9510e0cda95fd5bcc950` |
| `data/official_bench/logs/eval_2wikimultihopqa_n1000_NV-Embed-v2_overnight.log` | 4854 | `8e06b3155e58b3cc48520fc8740b02f6e50809968d2e3cd4d9ca27c4d153cc39` |
| `data/official_bench/logs/eval_hotpotqa_n1000_NV-Embed-v2_overnight.log` | 4850 | `15d874a6a8ba0777c8f02e4748433d6aa6c4936afce406f281636f71b3dbbf06` |
| `data/official_bench/logs/overnight_nv_watchdog_20260512_230409.log` | 345078 | `dbefa9de7a2613d602d6524d9e23d608cac61f50daf3865a10875a9e7d03208b` |
| `data/official_bench/strict_nv_trio_secondary_audit_2026-05-13.json` | 12680 | `464cc1d49622f9254bb4f2768271d948c4744456cc0b15f0ad30be8a6077aa49` |
| `data/official_bench/strict_nv_mechanism_case_audit_2026-05-13.json` | 11706 | `30cd722fa32714c5226512313d34970a2e23225ec665e49d7e0c7c91f17bd411` |

## Current Allowed Claim

Allowed: under a same-runner strict `NV-Embed-v2` + cached GPT-OpenIE retest, HDMM beats both PPR and H2-proxy on MuSiQue, 2WikiMultihopQA, and HotpotQA at R@2/R@4/R@5/R@10. The paired-bootstrap audit has positive confidence intervals in all 24 cells, and the mechanism case audit passes its pilot gate.

Still scoped: published HippoRAG2 paper cells remain external anchors. This package does not claim a cell-by-cell reproduction of every original-system implementation detail or reranker setting.

