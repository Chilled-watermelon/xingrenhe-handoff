# K23 Strict NV MuSiQue Gate

Date: 2026-05-12

## Question

Does HDMM's MuSiQue same-runner advantage survive the stronger `nvidia/NV-Embed-v2` embedder under the cached GPT-OpenIE graph?

## Status

Yes for MuSiQue. This was initially a dataset-level strict-NV closure. It is
now superseded by the full strict-NV trio gate in
`docs/rebuttal/musique/k23_nv_trio_gate_2026-05-13.md`.

## Protocol

- Dataset: `musique`
- Questions: `1000`
- Embedder: `nvidia/NV-Embed-v2`
- Artifacts suffix: `NV-Embed-v2_full_musique`
- Eval suffix: `_NV-Embed-v2_full_musique`
- Gamma: `1.0`
- `sq`: `0.6`
- Device path: multi-GPU/CPU-offload `auto-map`
- Gate command:

```bash
experiments/summarize_official_bench.py \
  --gate-deltas \
  --datasets musique \
  --eval-suffix _NV-Embed-v2_full_musique \
  --require-embedder nvidia/NV-Embed-v2 \
  --no-prefer-remote
```

## Result

| Metric | PPR | H2-proxy | HDMM | HDMM-PPR | HDMM-H2 |
|---|---:|---:|---:|---:|---:|
| Recall@2 | 0.1095 | 0.3039 | 0.4108 | +0.3013 | +0.1069 |
| Recall@4 | 0.1805 | 0.3745 | 0.4843 | +0.3038 | +0.1098 |
| Recall@5 | 0.2115 | 0.3944 | 0.5052 | +0.2937 | +0.1108 |
| Recall@10 | 0.3707 | 0.4493 | 0.5607 | +0.1901 | +0.1114 |

Gate result: `[gate-deltas] OK datasets=musique`.

## Artifacts

- Local JSON: `data/official_bench/musique/eval_gamma1.0_sq0.6_n1000_NV-Embed-v2_full_musique.json`
- Local log: `data/official_bench/logs/eval_musique_n1000_NV-Embed-v2_full_musique.log`
- Watchdog stamp: remote `data/official_bench/watchdog_state/musique_gate_ok_NV-Embed-v2_full_musique.stamp`

## Allowed Claim

Allowed: HDMM's MuSiQue same-runner gain survives a strict `NV-Embed-v2` retest.

Superseded: the full MuSiQue/2Wiki/Hotpot strict-NV trio has since completed
and passed gate checks. Use `k23_nv_trio_gate_2026-05-13.md` as the current
evidence source.

