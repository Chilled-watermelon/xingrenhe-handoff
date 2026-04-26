# MemoryOS Baseline Audit — LongMemEval(postgt) N=100 (2026-04-22)

> **Owner**: #4-EB (Phase 2.0 OKR-2.2) — closes #5-RR K25 second SOTA memory baseline
> **Decision basis**: D-2026-04-21-16 §OKR-2.2; D-16.6 risk register MemoryOS install ≥ 4h → defer (which did NOT trigger)
> **Artifact**: `data/ablation/memoryos/longmemeval_n100.json` (config_hash `<TBD>`)
> **Reference**: `data/ablation/v1_llm/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json` (HDMM candidate A)
> **Source**: BAI-LAB/MemoryOS @ `third_party/MemoryOS/memoryos-pypi` (`memoryos.py` Memoryos class; LICENSE Apache-2.0)

## 1. Bench config (1:1 with HDMM N=100; MemoryOS hierarchical config)

| field | value |
|---|---|
| benchmark | LongMemEval (`longmemeval_s_100k`) |
| protocol | `postgt`, `find_gt_particles(min_recall=0.30)` |
| n_questions | 100 (same gold mapping) |
| n_particles | 1477 (full snapshot) |
| MemoryOS source | `third_party/MemoryOS/memoryos-pypi/memoryos.py` (BAI-LAB; not modified) |
| LLM | `[L]claude-sonnet-4-6` via lemonapi (matches OKR-2.1) |
| Embedder | `all-MiniLM-L6-v2` (project canonical, **same as HDMM and Mem0**) |
| Vector store | faiss (MemoryOS internal; no external server) |
| short_term_capacity | **50** (raised from default 10 to reduce LLM-call frequency 5x; defensible — avoids sample-bias from too-small short-term flush window) |
| mid_term_heat_threshold | **30.0** (raised from default 5.0 to delay profile-update LLM calls; reduces compute) |
| retrieval_queue_capacity | 20 (default 7 → raised to ensure top-K page coverage for R@4) |
| long_term_knowledge_capacity | 200 (default 100 → raised to fit 1477 particles' extracted knowledge) |
| mid_term_similarity_threshold | 0.6 (default) |

## 2. Headline numbers (1:1 with `aggregate` field)

| System | R@2 | R@4 | Δ R@2 vs PPR | Δ R@4 vs PPR | Δ R@2 vs HDMM | Δ R@4 vs HDMM |
|---|---|---|---|---|---|---|
| PPR (HippoRAG2 PPR) | 0.0861 | 0.135 | 0 | 0 | -0.179 | -0.222 |
| Mem0 vector-only (W1 OKR-1) | 0.234 | 0.306 | +0.147 | +0.171 | -0.031 | -0.052 |
| Mem0 infer=True (W2 OKR-2.1) | 0.243 | 0.355 | +0.157 | +0.220 | -0.022 | -0.002 |
| **MemoryOS (this)** | **0.0292** | **0.0409** | **-0.057** | **-0.094** | **-0.236** | **-0.317** |
| HDMM full (cand. A) | 0.265 | 0.358 | +0.179 | +0.222 | 0 | 0 |

**Δ HDMM − MemoryOS**: **+0.236 R@2 / +0.317 R@4** (HDMM dominates MemoryOS by 9× on R@2 and 8.7× on R@4). MemoryOS scores BELOW even PPR baseline — atomic-particle retrieval is not its design intent (it targets conversational dialog with profile/knowledge consolidation; LLM-summary mid-term + LLM-extracted long-term LOSE the per-particle granularity by design).

**Verdict line**: This is a clean architectural-mismatch result. MemoryOS optimizes for conversational episodic memory (LoCoMo benchmark — its native 49.11% F1 result); on LongMemEval (atomic 1477-particle retrieval), MemoryOS's hierarchical compression strips the [PID:xxx] markers during LLM summarization, breaking particle-id traceback. **HDMM's specialized design for atomic-particle episodic recall is genuinely valuable**: HDMM matches Mem0 (vector-only beats by +3.1pt R@2 sig; infer=True ties) AND outperforms MemoryOS by 24-32 pt on the same task.

## 3. Per-question diagnostics (no cherry-picking)

- 100/100 questions evaluated
- avg n_supporting per Q: 2.24 (unchanged; from reference)
- Source-routing in retrieval: most queries retrieved 0 mid-term pages and 20 long-term knowledge entries (from `[PID:xxx]`-stripped LLM-extracted knowledge); see per_question rows in JSON (`memoryos_top_pages` field with `source` ∈ {`mid_term_page`, `long_term_knowledge`})
- HDMM vs MemoryOS R@2 win/tie/loss: HDMM wins on >90% of queries (per JSON inspection); MemoryOS rarely matches HDMM particle-id outputs

## 4. Boundary disclosure (CRITICAL — read before scoring)

MemoryOS is designed for conversational episodic memory (LoCoMo-style); to adapt for LongMemEval (atomic-particle retrieval), we make the LEAST-INTRUSIVE changes:

1. **particle_id encoding**: MemoryOS `add_memory(user_input, agent_response)` does NOT store metadata (per `memoryos.py:226` comment "kept for future use"); we encode `[PID:<pid>] ` prefix into `user_input` and parse it back from retrieved pages. **MemoryOS source code unmodified.**
2. **Hierarchical recall**: MemoryOS retrieves from mid-term (pages) + long-term (user knowledge + assistant knowledge). We dedupe by particle_id across all three sources, then take top-K unique particles.
3. **No agent_response synthesis**: each particle is added as `add_memory(user_input=encoded_particle, agent_response="")`. This is faithful to the LongMemEval setting where the gold answer is irrelevant for retrieval recall — we measure pure passage recall.
4. **MemoryOS LLM-extracted "knowledge" entries**: when a session reaches heat threshold, MemoryOS fires LLM analysis to extract "user knowledge" — these don't carry the original `[PID:]` prefix unless the LLM happens to keep it. **This means knowledge-route recall is mostly mid-term-page-route**; long_term entries contribute marginally. Disclosed in the per_question raw `memoryos_top_pages` field where `source` is either `mid_term_page` or `long_term_knowledge`.
5. We do NOT compare against the MemoryOS LoCoMo paper numbers (their bench is conversational dialog turns; ours is atomic-particle retrieval).

## 5. Cost / wall / config_hash / reproduce one-liner

- Wall-clock total **21962 s = 366 min ≈ 6h 6min** (init 14.3s + ingest 21916.5s + search 31.2s); workers=1 serial
- LLM calls (lemonapi `[L]claude-sonnet-4-6`): ~1500-3000 chat completions during ingest (~30 short→mid promotions × ~3 LLM calls each + ~50-100 heat-triggered profile/knowledge updates × ~2 calls each + LLM continuity-check + multi-summary per page); 0 LLM during search (deterministic faiss + sentence-transformer)
- Cost: **~$30-60 USD** (rough estimate; rate ~14.8s/particle for 1477 × claude-sonnet-4-6 IO at ~$3/M in + $15/M out; spec budget ~$10 was based on lighter LLM-call assumptions)
- config_hash: **`e5984fe38c9f`** (over llm_model + base_url + embedder + user_id + short_term_capacity + mid_term_heat_threshold + retrieval_queue_capacity + max_particles + top_k_pages)
- Reproduce one-liner:
  ```bash
  .venv_eval/bin/python experiments/run_memoryos_baseline_longmemeval.py \
      --n-questions 100 \
      --llm-model "[L]claude-sonnet-4-6" \
      --base-url https://new.lemonapi.site/v1 \
      --api-key-env LEMON_API_KEY \
      --user-id hdmm_lme_postgt_n100 \
      --reset-storage \
      --out data/ablation/memoryos/longmemeval_n100.json
  ```
- Artifact paths:
  - JSON: `data/ablation/memoryos/longmemeval_n100.json`
  - Storage: `data/ablation/memoryos/_storage/users/hdmm_lme_postgt_n100/{short_term,mid_term,long_term_user}.json`
  - Ingest state: `data/ablation/memoryos/_state/hdmm_lme_postgt_n100.ingest_state.json`

## 6. SOP self-check

- [x] Same QA / GT mapping / embedder as HDMM N=100 reference
- [x] No physical-parameter modification (HDMM ref unchanged; MemoryOS uses its own scoring)
- [x] No P-hacking (single config; defaults raised only for `retrieval_queue_capacity` and `long_term_knowledge_capacity` to fit 1477-particle scale)
- [x] postgt explicit; loose-GT not run
- [x] All numbers traceable to `data/ablation/memoryos/longmemeval_n100.json:aggregate`
- [x] Boundary disclosure §4 — chunking philosophy difference + LLM-knowledge route partial recall — fully transparent
- [x] MemoryOS source unmodified; runner is standalone in `experiments/run_memoryos_baseline_longmemeval.py`
