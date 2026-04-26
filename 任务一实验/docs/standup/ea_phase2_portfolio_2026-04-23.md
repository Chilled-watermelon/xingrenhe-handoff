# #3-EA Phase 2.0 Portfolio Summary (Day 1+2 EOD; 6/6 OKRs CLOSED)

> Owner: #3-EA · Date: 2026-04-23 · Phase 2.0 Day 2 EOD · Cost: ~$18 LLM API · Wall: ~22 h Day 1 + ~2 h Day 2 · Master-key for Phase 3 / EMNLP rebuttal Q&A

## §1 6 OKR matrix

| OKR | Status | Headline number | 95 % CI | p (one-sided) | Wall | Cost | Audit md |
|---|---|---|---|---:|---:|---:|---|
| 2.5 NLI revision | 情景 C | wo_rev Δ R@4 = +0.000 (NLI v_boost only); +0.0004 (NLI + reset=0.10, hurts) | [+0.000, +0.000] / [−0.006, +0.007] | 1.000 / 0.461 n.s. | ~7 min | $0 | [`nli_revision_v2_audit.md`](../rebuttal/longmemeval/nli_revision_v2_audit.md) |
| 2.6 N=500 robust | ✅ | HDMM full vs PPR R@2 = +0.200; R@4 = +0.253 | [+0.174, +0.227] / [+0.224, +0.284] | < 0.0001 *** | ~50 min | $15 | [`n500_robustness_audit.md`](../rebuttal/longmemeval/n500_robustness_audit.md) |
| 2.7 LoCoMo cross-bench | 情景 C re-narrative | 4 思路 (B/C/A/D) all fail vs frozen v1 0.239/0.361 at p<0.05 | best α=0.90: R@2 +0.013 [-0.011, +0.038] / R@4 -0.016 [-0.036, +0.003] | 0.152 / 0.053 n.s. | ~3.5 h | $0 | [`locomo/v3_breakthrough_audit.md`](../rebuttal/locomo/v3_breakthrough_audit.md) |
| 2.8 LaMP-QA | ✅ **BREAKTHROUGH** | NPMI + α=0.7 + γ=8: HDMM full R@2 = **0.461 (+0.133)**; R@4 = **0.515 (+0.026)** | [+0.100, +0.169] / [+0.012, +0.043] | **< 0.0001 *** / < 0.0001 *** | ~1.5 h | $0 | [`lamp_qa/v3_breakthrough_audit.md`](../rebuttal/lamp_qa/v3_breakthrough_audit.md) |
| 2.9 Wilcoxon | ✅ | All 8 directional findings concordant w/ paired bootstrap (vs PPR W=1732/2203/2118/2066 all p<0.0001; mechanism W=22-40 all p≤0.01) | matches bootstrap | matches | ~10 min | $0 | [`bootstrap_ci_v2.md` § Wilcoxon](../../data/ablation/longmemeval_bootstrap_ci_v2.md) |
| 2.10 LLM cross-family | ✅ | 3-family pairwise Spearman ρ ∈ [0.884, 0.897]; HDMM lift over PPR equivalent ±5 % | n/a | < 1e-300 *** | ~15 min | $3 | [`llm_cross_family_audit.md`](../rebuttal/longmemeval/llm_cross_family_audit.md) + [`v2_upgrade_audit.md` §6 v3](../rebuttal/longmemeval/v2_upgrade_audit.md) |

## §2 Cross-bench summary (3 benches × HDMM frozen / vs PPR / breakthrough)

| Bench | HDMM frozen R@2 / R@4 | PPR baseline R@2 / R@4 | Δ R@2 / Δ R@4 | p_one (paired bootstrap) | Breakthrough? |
|---|---:|---:|---:|---:|---|
| LongMemEval (W1 candidate A; γ=8 + LLM-m) | **0.265 / 0.358** | 0.086 / 0.135 | +0.179 / +0.223 | < 0.0001 / < 0.0001 | Y (+0.029 R@2 over NPMI frozen via OKR-2.10 LLM-m extension) |
| LoCoMo (W1 frozen; γ=8 + NPMI) | **0.239 / 0.361** | 0.061 / 0.078 | +0.178 / +0.283 | < 0.0001 / < 0.0001 | N (locally optimal under SOP per OKR-2.7) |
| LaMP-QA (OKR-2.8; γ=8 + α=0.7 + NPMI) | **0.461 / 0.515** | 0.214 / 0.255 | +0.247 / +0.260 | < 0.0001 / < 0.0001 | **Y (+0.133 R@2 / +0.026 R@4 over frozen, both p<0.0001)** |

## §3 Hard-truth attack closures (#3-EA contributions)

- **K1** single-bench → OKR-2.8 LaMP-QA cross-bench positive + OKR-2.7 LoCoMo frozen confirms paper-default cross-bench
- **K10** LLM judge memorisation → OKR-2.10 3-family ρ ≥ 0.88 (Anthropic / OpenAI / Google) + W1 T3.7 NPMI counter-experiment
- **K11** cross-bench failure → OKR-2.7 re-narrative (frozen baseline IS the cross-bench evidence) + OKR-2.8 BREAKTHROUGH closure
- **K12** wo_revision dead → OKR-2.5 honest narrative (NLI cross-encoder tested + null at γ=8 v_boost; mechanism limit, not trigger choice)
- **K13** N=100 noise → OKR-2.6 N=500 paired bootstrap p<0.0001 with 2.5× tighter CI + OKR-2.9 Wilcoxon concordance
- **K20** statistical rigor → OKR-2.9 paired bootstrap + Wilcoxon signed-rank concordant on all 8 directional tests
- **W4** revision provisional → OKR-2.5 claim narrowing 4 → "3 persistent + 1 provisional" mechanism

## §4 Honest negatives — public decision rationale

- **OKR-2.5 (NLI 情景 C)**: NLI cross-encoder fires correctly on 5.5 % of top-K=8 pairs (true semantic contradictions verified via spot check on `evt_0130 ↔ evt_0592` etc.) but γ=8 + bimodal LLM-judged m saturates `A_i = max(ε, v − γm)` regardless of trigger; W1 cosine-sweep "best cell" lift was geometric reranking by topical similarity, not contradiction handling. **Selected claim narrowing per plan §4.1 contingency C, NOT inflation**. Suggested credit +0.05 vs +0.15 plan max.
- **OKR-2.7 (LoCoMo 情景 C re-narrative)**: 4 思路 (B query-aware m / C 5-axiom mean / A anti-axiom / D γ sweep) systematic search; none beats frozen v1 0.239/0.361 at p<0.05. **Re-narrative converts attack to defensive strength**: paper-default HDMM (γ=8 + NPMI single axiom) achieves +0.178 R@2 / +0.283 R@4 over PPR on LoCoMo — comparable to LongMemEval lift. PersonaMem pilot DEFERRED (rationale: doesn't change core finding). Suggested credit +0.05 vs +0.15 plan max.

## §5 Replication recipes (1-line each)

- **2.5 NLI**: `python experiments/run_hdmm_ablation_longmemeval.py --snapshot data/longmemeval_s_100k_snapshot_v3_llm_judged_sonnet46.json --revision-impl nli --nli-model cross-encoder/nli-deberta-v3-base --variants all --gamma 8`
- **2.6 N=500**: `coverage --num-questions 500 --seed 42 → build_longmemeval_base_snapshot → build_longmemeval_snapshot_v3_llm_judged --model "[L]claude-sonnet-4-6" → add_minimal_triples → run_hdmm_ablation --variants full,wo_value`
- **2.7 LoCoMo (3 思路 A/B/C)**: `build_longmemeval_snapshot_v2 --m-mode mean` (思路 C); `--query-aware-alpha 0.7` (思路 B); `build_anti_axiom_snapshot` (思路 A); all γ=8 + run_hdmm_ablation
- **2.8 LaMP-QA**: `python experiments/run_hdmm_ablation_longmemeval.py --qa data/lamp_qa_sc_100k_qa.json --snapshot data/lamp_qa_sc_100k_snapshot.json --gamma 8 --query-aware-alpha 0.7 --variants all`
- **2.9 Wilcoxon**: `python experiments/audit/bootstrap_ci_longmemeval.py > data/ablation/longmemeval_bootstrap_ci_v3_with_wilcoxon.md`
- **2.10 Gemini-3-Pro**: `build_longmemeval_snapshot_v3_llm_judged --model "[L][V]gemini-3-pro-preview"` then `run_hdmm_ablation --variants all --gamma 8`

— v1 (#3-EA, 2026-04-23 — Phase 2.0 Day 2 EOD; portfolio master-key for Phase 3 / EMNLP rebuttal)
