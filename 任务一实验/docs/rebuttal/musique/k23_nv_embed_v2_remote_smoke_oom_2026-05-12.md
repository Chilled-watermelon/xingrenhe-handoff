# K23 NV-Embed-v2 Remote Smoke OOM

Date: 2026-05-12

## Purpose

This note records the strict `nvidia/NV-Embed-v2` feasibility test after the
bge-m3 trio was completed. The goal was to determine whether the public
multi-hop trio could be rerun under the published HippoRAG 2 embedder in the
current remote environment.

## Remote Environment

- Host: `jiangh@10.103.16.22`
- Environment: `/media/data4/jiangh/conda/envs/hdmm_nvembed_cu117`
- Key packages after repair:
  - `torch 2.0.1+cu117`
  - `transformers 4.44.2`
  - `sentence-transformers 3.1.1`
  - `tokenizers 0.19.1`
  - `einops 0.8.2`
  - `datasets 2.19.2`
  - `pyarrow 15.0.2`
- Cache: `/home/jiangh/hf_cache_nv_embed_v2`
- Smoke log:
  `/home/jiangh/杏仁核/任务一实验/data/official_bench/logs/nv_embed_v2_smoke_20260512_1238.log`

## What Succeeded

- The server could reach HuggingFace.
- The model dynamic code and all four checkpoint shards downloaded.
- Missing dynamic-code dependencies were resolved without building Rust or
  `pyarrow` from source.
- The checkpoint shards were read successfully.

## Failure

The single-sentence smoke failed when moving the model to a 24GB RTX 3090:

```text
torch.cuda.OutOfMemoryError: CUDA out of memory. Tried to allocate 112.00 MiB
(GPU 0; 23.70 GiB total capacity; 5.76 GiB already allocated; 61.12 MiB free;
5.80 GiB reserved in total by PyTorch)
```

After the OOM, the available GPUs were still 24GB-class RTX 3090s or 11GB
RTX 2080 Ti cards. No larger-memory GPU was visible to this environment.

## Decision

Do not launch the full NV-Embed-v2 trio in the current environment. The full
artifact build would be strictly heavier than the single-sentence smoke and is
therefore expected to fail under the same hardware envelope.

The manuscript should keep its current claim boundary:

- bge-m3 trio: completed stronger-embedder robustness evidence.
- NV-Embed-v2: not completed; published HippoRAG 2 numbers remain external
  anchors, not reproduced cells.
