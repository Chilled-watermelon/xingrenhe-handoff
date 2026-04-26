# K23 bge-m3 Trio Retest Audit

Date: 2026-05-12

## Purpose

This audit closes the missing `BAAI/bge-m3` stronger-embedder rows for the
public multi-hop trio. It addresses the reviewer concern that the MiniLM
same-runner comparison may be a weak-embedder artifact. It does not claim a
strict `NV-Embed-v2` reproduction of HippoRAG 2.

## Execution

Remote execution was used to avoid freezing the local Cursor machine.

```bash
MODE=bge_m3_trio \
BUILD_BATCH=16 \
REMOTE_DEVICE=cuda \
REMOTE_CUDA_VISIBLE_DEVICES=6 \
REMOTE_VENV=/media/data4/jiangh/conda/envs/hdmm_nvembed_cu117 \
bash scripts/launch_k23_remote_retest.sh
```

Key engineering notes:

- The initial local build was stopped because it made the workstation
  unresponsive.
- The first remote attempt used the default `.venv_eval`, whose torch/CUDA stack
  was incompatible with the server driver and fell back to CPU.
- The final successful run used `hdmm_nvembed_cu117` with `torch 2.0.1+cu117`,
  `transformers 4.44.2`, `sentence-transformers 3.1.1`, `tokenizers 0.19.1`,
  and GPU 6 (RTX 3090).
- `BUILD_BATCH=64` OOMed on an occupied GPU; `BUILD_BATCH=16` on GPU 6 was
  stable.

## Artifacts

- `data/official_bench/musique/eval_gamma1.0_sq0.6_n1000_bge_m3.json`
- `data/official_bench/2wikimultihopqa/eval_gamma1.0_sq0.6_n1000_bge_m3.json`
- `data/official_bench/hotpotqa/eval_gamma1.0_sq0.6_n1000_bge_m3.json`
- `data/official_bench/{musique,2wikimultihopqa,hotpotqa}/build_info_bge_m3.json`

All three rows use:

- embedder: `BAAI/bge-m3`
- `gamma=1.0`, `sq=0.6`, `n_questions=1000`
- OpenIE source: `gpt-4o-mini (cached in HippoRAG2 official repo)`

## Results

| Dataset | PPR R@2/R@5 | H2-proxy R@2/R@5 | HDMM R@2/R@5 | Δ vs PPR R@5 | Δ vs H2 R@5 |
|---|---:|---:|---:|---:|---:|
| MuSiQue | 0.0777 / 0.1893 | 0.2662 / 0.3547 | 0.3405 / 0.4106 | +0.2212 | +0.0559 |
| 2WikiMultihopQA | 0.3690 / 0.5507 | 0.5423 / 0.6803 | 0.6492 / 0.7177 | +0.1670 | +0.0375 |
| HotpotQA | 0.2605 / 0.4630 | 0.4030 / 0.5495 | 0.7205 / 0.8540 | +0.3910 | +0.3045 |

R@10 remains positive on all three datasets:

- MuSiQue: HDMM 0.4584 vs PPR 0.2988 and H2-proxy 0.4128.
- 2WikiMultihopQA: HDMM 0.7465 vs PPR 0.6957 and H2-proxy 0.7392.
- HotpotQA: HDMM 0.9035 vs PPR 0.6435 and H2-proxy 0.6405.

## Gate

The local gate passed after copying the remote JSONs back:

```bash
./.venv_eval/bin/python experiments/summarize_official_bench.py \
  --gate-deltas \
  --datasets musique,2wikimultihopqa,hotpotqa \
  --eval-suffix _bge_m3 \
  --require-embedder BAAI/bge-m3 \
  --no-prefer-remote \
  --markdown
```

Outcome:

```text
[gate-deltas] OK  datasets=musique,2wikimultihopqa,hotpotqa
```

## Interpretation

The completed bge-m3 trio materially strengthens K23. HDMM keeps positive
deltas over both PPR and the HippoRAG2-style proxy at R@2, R@4, R@5, and R@10
on all three datasets under the same stronger embedder. The later strict
`NV-Embed-v2` MuSiQue retest has now passed gate checks
(`docs/rebuttal/musique/k23_nv_musique_gate_2026-05-12.md`), so the remaining
limitation was later closed by the full strict-NV trio gate on 2026-05-13:
MuSiQue, 2WikiMultihopQA, and HotpotQA all pass under `nvidia/NV-Embed-v2`.
Use `docs/rebuttal/musique/k23_nv_trio_gate_2026-05-13.md` and
`docs/rebuttal/musique/k23_nv_trio_secondary_audit_2026-05-13.md` as the
current evidence sources.
