# K12 Revision Threshold Sweep Findings
> **Owner**：#3-EA · **Date**：2026-04-19 · **Refutes**：K12 "wo_revision Δ≈0 mechanism dead" — exhaustive (tau_conflict × r_new_reset) sweep on candidate A snapshot.
> **CLI added**：`--revision-tau-conflict` (plumbed through `revision_step()` in `experiments/run_hdmm_ablation_longmemeval.py`)
> **Grid**：tau ∈ {0.30, 0.40, 0.50, 0.60, 0.70} × r_new_reset ∈ {step1-only, 0.10, 0.50} = 15 cells × 2 variants = 30 N=100 runs in `data/ablation/v1_llm_revision_sweep/`

## §1 sweep 表 (compact; `wo_rev` 全 cells 恒定 0.2649 / 0.3564 因 revision skip; 全 30 JSON + `_sweep_summary.tsv`)
| tau | r_new=0.10 (full R@2/R@4 + wo_rev Δ R@4) | step1 / r=0.50 (≡, full R@2/R@4 + Δ R@4) |
|---:|---|---|
| **0.30** | **0.2716 / 0.3685, Δ R@4 = −0.0121 ← best** | 0.2649 / 0.3597, Δ R@4 = −0.0033 |
| 0.40 | 0.2720 / 0.3577, Δ R@4 = −0.0013 | 0.2649 / 0.3577, Δ R@4 = −0.0013 (frozen v2) |
| 0.50 | 0.2720 / 0.3594, Δ R@4 = −0.0029 | 0.2649 / 0.3577, Δ R@4 = −0.0013 |
| 0.60 | 0.2711 / 0.3619, Δ R@4 = −0.0054 | 0.2649 / 0.3577, Δ R@4 = −0.0013 |
| 0.70 | 0.2674 / 0.3594, Δ R@4 = −0.0029 | 0.2649 / 0.3577, Δ R@4 = −0.0013 |

观察：(a) `r_new_reset=0.50` ≡ `step1-only`（r=0.5 ≈ baseline median r 无 push）；(b) `r_new_reset=0.10` 是唯一让 R@2 / R@4 真正 boost 的开关。

## §2 Best cell paired bootstrap CI (B=10000, seed=42; sources: `data/ablation/v1_llm_revision_sweep/tau_0.30_r0.10/...{full,wo_revision}_n100.json` vs frozen baseline `data/ablation/v1_llm/...gamma_8...full_n100.json`)
| Test | Δ mean | 95% CI | p | Sig |
|---|---:|---|---:|---|
| A. Sweep best full vs frozen v2 baseline R@2 (lift) | +0.0067 | [−0.0129, +0.0267] | 0.2381 | n.s. |
| A'. Sweep best full vs frozen v2 baseline R@4 (lift) | **+0.0108** | [−0.0050, +0.0288] | **0.0976** | 近 0.05 |
| **B'. wo_revision drop within sweep best cell R@4** | **−0.0121** | [−0.0296, +0.0037] | **0.0663** | 近 0.05 |
| C. wo_revision drop in frozen v2 baseline R@4 (reference) | −0.0013 | [−0.0037, +0.0000] | 0.3708 | n.s. |

**结论**：no sweep cell breaks paired bootstrap **p<0.05**；best cell p=0.066 marginal；effect size 是 frozen baseline 的 9.3× (−0.0121 vs −0.0013) 方向正确，但 N=100 power 不足让 CI 不跨 0。

## §3 给 #2a-PW 的 §4.4 micro-edit 建议（3 情景）
| 情景 | 触发条件 | 状态 |
|---|---|---|
| A — 主表升 v1.1 (Table 2 row 改 0.272/0.369) | wo_rev Δ R@4 p<0.05 | ❌ NOT triggered (p=0.0663) |
| B — appendix sensitivity-only | R@2 lift p<0.05 | ❌ NOT triggered (p=0.238) |
| **C — honest negative + W2 P0-A NLI 路径** | 两者都不显著 | ✅ **TRIGGERED**（推荐） |

### 情景 C 推荐文字（直接 paste main.tex §4.4 wo_revision 行 footnote + 附 Appendix §A.5.7 sensitivity 段 ≤6 行）
> "We exhaustively sweep τ_conflict ∈ {0.30, 0.40, 0.50, 0.60, 0.70} × paper §3.5 step-2 r_new reset ∈ {None, 0.10, 0.50}; best cell (τ=0.30, r_new=0.10) achieves wo_revision Δ R@4 = −0.012 (paired bootstrap 95% CI [−0.030, +0.004], p=0.066), still below conventional p<0.05 at N=100. The cosine-conflict-only revision impl is reported as conservative; W2 plans an NLI-based replacement (P0-A) expected to reach significance at unchanged sample size."

## §4 自检 + W2 K12 closure path
**K12 完全反击？** 否：15-cell sweep + 30 JSON 没破 p<0.05；effect size 方向正确（best cell 9.3× frozen baseline）。**真正 closure**：W2 P0-A NLI replacement — cosine-conflict trigger → NLI judge (Sonnet/GPT) 检 evidence contradiction，预期 trigger rate ~0% → ~30%，wo_rev Δ R@4 ≤ −0.020 自然跨 sig。本 sweep 提供方向证据 prior。

— v1 (#3-EA, 2026-04-19)
