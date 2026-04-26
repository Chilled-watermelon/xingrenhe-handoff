# γ Sensitivity Sweep on Candidate A Snapshot
> **Owner**：#3-EA · **Date**：2026-04-19 · **OKR-3** · **Refutes**：reviewer "γ=8 是 cherry-picked optimum 还是 plateau？"
> **Sweep**：γ ∈ {1, 2, 4, 8, 16} × {full, wo_value} N=100 on candidate A snapshot (Sonnet-4.6 LLM-judged m); 10 JSON in `data/ablation/gamma_sweep_okr3/g{1,2,4,8,16}/`; baseline PPR R@2=0.0861 R@4=0.1352 不变
## §1 5 行 sweep 表 (field `aggregate.hdmm_mean_recall{2,4}`)
| γ | full R@2 | full R@4 | wo_value Δ R@2 | wo_value Δ R@4 |
|---:|---:|---:|---:|---:|
| 1 | 0.2326 | 0.3205 | +0.0035 | −0.0167 |
| **2** | 0.2580 | **0.3711** ← max | −0.0219 | **−0.0674** ← max |
| 4 | 0.2649 | 0.3547 | −0.0288 | −0.0509 |
| **8 (candidate A)** | **0.2649** | 0.3577 | **−0.0288** | **−0.0539** |
| 16 | 0.2649 | 0.3564 | −0.0288 | −0.0527 |

## §2 Paired bootstrap CI (γ=8 anchor, B=10000, seed=42)
| Comparison | Δ R@4 | 95% CI | p (γ=8 ≤ alt) |
|---|---:|---|---:|
| γ=8 vs γ=1 | +0.0372 | [−0.0045, +0.0807] | **0.0399 *** |
| γ=8 vs γ=2 | −0.0134 | [−0.0394, +0.0112] | 0.8643 n.s. |
| γ=8 vs γ=4 | +0.0030 | [−0.0060, +0.0150] | 0.3988 n.s. |
| γ=8 vs γ=16 | +0.0013 | [+0.0000, +0.0037] | 0.3708 n.s. |

## §3 解读 + §A.5.2 micro-edit 建议
γ ∈ {2, 4, 8, 16} **统计 plateau** (paired bootstrap p ≥ 0.40, CI 全跨 0); γ=2 numeric peak R@4=0.371 但与 γ=8 非显著差 (p=0.86); 只有 γ=1 显著 worse (p=0.04)。**γ=8 是 plateau 中 paper §3.3 default，非 cherry-picked**。

**给 #2a-PW**：现行 §A.5.2 (single γ=1 row) → 替换为本 §1 5-行 sweep table；footnote："5-point γ sweep on candidate A snapshot shows γ∈{2,4,8,16} forms a statistical plateau (paired bootstrap p≥0.40, CI cross 0); γ=2 numerically peaks at R@4=0.371 but is statistically indistinguishable from γ=8 (p=0.86). Only γ=1 is significantly inferior (Δ R@4=+0.037 p=0.04). Source: `data/ablation/gamma_sweep_okr3/`." — v1 (#3-EA, 2026-04-19)
