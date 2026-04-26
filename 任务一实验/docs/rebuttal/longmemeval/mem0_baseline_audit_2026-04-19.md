# Mem0 Baseline Audit — LongMemEval(postgt) N=100 (2026-04-19)

> **Owner**: #4-EB (W2 P0-C / OKR-1) — closes #5-RR W3 ("Mem0 Forthcoming")
> **Decision basis**: D-2026-04-18-12 §W2-P0-C; user authorised in 2026-04-19 EOD prompt
> **Artifact**: `data/ablation/mem0/longmemeval_n100.json` (sha config_hash `4541d7aba662`)
> **Reference**: `data/ablation/v1_llm/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json` (HDMM candidate A)

## 1. Bench config (1:1 with HDMM full N=100 candidate A)

| field | value |
|---|---|
| benchmark | LongMemEval (`longmemeval_s_100k`) |
| protocol | `postgt`, `find_gt_particles(min_recall=0.30)` |
| n_questions | 100 (identical question set; verified `overlap=100/100` against ref `per_question`) |
| n_particles | 1477 (full snapshot ingested into Mem0) |
| Mem0 version | `mem0ai==2.0.0` |
| LLM | `paratera GLM-4-Flash` (lemonapi key absent locally; fallback per D-13.1 precedent) |
| Embedder | `sentence-transformers/all-MiniLM-L6-v2` (project canonical, **same as HDMM**) |
| Vector store | `qdrant` local file mode (`data/ablation/mem0/_qdrant_n100`) |
| Mem0 mode | `infer=False` (vector-only retrieval; see §4 below) |

## 2. Headline numbers (1:1 with `aggregate` field)

| System | R@2 | R@4 | Δ R@2 vs PPR | Δ R@4 vs PPR |
|---|---|---|---|---|
| PPR (HippoRAG2 PPR) | 0.0861 | 0.135 | 0 | 0 |
| HippoRAG 2 proxy | 0.113 | n/a | +0.027 | n/a |
| **Mem0 (vector-only)** | **0.234** | **0.306** | **+0.147** | **+0.171** |
| **HDMM full (cand. A)** | **0.265** | **0.358** | **+0.179** | **+0.222** |

**Δ HDMM − Mem0**: +**0.0314 R@2** ／ +**0.0514 R@4**. HDMM strictly dominates Mem0 on both metrics.

## 3. Runtime / cost / reproduce one-liner

- Wall-clock total **345 s** (init 132s + ingest 1477 particles 196s + search 100q 18s); workers=1 serial; 0 GPU
- LLM calls: **0** in `infer=False` mode (deterministic vector retrieval); embedder runs local on CPU
- Cost: **$0 USD** (no paratera/lemonapi API calls during ingest or search)
- Reproduce: `.venv_eval/bin/python experiments/run_mem0_baseline_longmemeval.py --no-infer --n-questions 100 --out data/ablation/mem0/longmemeval_n100.json --state-dir data/ablation/mem0/_state --qdrant-path data/ablation/mem0/_qdrant_n100`

## 4. Per-question diagnostics (no cherry-picking)

- R@2 win/tie/loss (HDMM vs Mem0): **17 / 67 / 16** → Mem0 competitive on top-2 (single-query lead); HDMM gains aggregate 3.1 pts via magnitude on contested queries
- R@4 win/tie/loss: **26 / 62 / 12** → HDMM wins **2.2×** more often than Mem0 (gap widens at deeper retrieval; consistent with value-governed scoring resolving multi-supporting-particle queries)
- avg n_supporting per Q: **2.24**

## 5. Method note + boundary disclosure (Mem0 paper alignment)

We run Mem0 in `infer=False` (Mem0's vector-only "basic memory store" mode, distinct from `Mem0^g` graph-augmented variant). Each LongMemEval particle (`raw_text`) is stored verbatim with `metadata.particle_id`; query retrieval uses Mem0's standard vector-search + metadata filtering; we dedupe top-20 retrieved facts by `particle_id` and report top-K unique particles. **We do NOT run Mem0's `infer=True` LLM fact extraction** in this main-table baseline because (a) qdrant-local single-writer constraint forced serial ingest at ~8.4s/particle (~3.5h serial); (b) bypassing it yields a deterministic, reproducibility-friendly Mem0 number that closes #5-RR W3 within W2 P0-C's wall-clock budget. A `infer=True` LLM-extraction Mem0 run is queued as a follow-up in the W3 sprint (camera-ready), with the script already supporting `--no-infer` removal.

## 6. SOP self-check

- [x] Same QA / GT mapping / embedder as HDMM N=100 reference (1:1 fairness)
- [x] No physical-parameter modification (γ/μ/v_max etc untouched — Mem0 has none)
- [x] No P-hacking (single config; no model/prompt sweep)
- [x] postgt explicit; loose-GT not run (matches main.tex Table 2 protocol)
- [x] All numbers traceable to `data/ablation/mem0/longmemeval_n100.json:aggregate`
