# HDMM Bootstrap 95% CI Audit (RAR R-03 single-file mode)

> 服务于 review_v2 Tier C #16 ("主表 6 行无 CI") + #17 ("single-seed?")
> 1000 次 bootstrap resample, percentile method, seed=42
> Δ significant = 95% bootstrap CI excludes 0

## `data/ablation/v3_llm/longmemeval_s_100k_gamma_1_hdmm_ablation_full_n100.json`

| metric | n | PPR mean | PPR CI | HDMM mean | HDMM CI | Δ mean | Δ CI | sig |
| --- | ---: | ---: | --- | ---: | --- | ---: | --- | :---: |
| `baseline_recall2->hdmm_recall2 (R@2)` | 100 | 0.0861 | [0.055,0.12] | 0.241 | [0.196,0.288] | +0.155 | [+0.0993,+0.207] | **✓** |
| `baseline_recall4->hdmm_recall4 (R@4)` | 100 | 0.135 | [0.0922,0.183] | 0.38 | [0.325,0.432] | +0.245 | [+0.177,+0.309] | **✓** |

## `data/ablation/v3_llm_lamp_qa/lamp_qa_sc_100k_gamma_8_hdmm_ablation_full_n100.json`

| metric | n | PPR mean | PPR CI | HDMM mean | HDMM CI | Δ mean | Δ CI | sig |
| --- | ---: | ---: | --- | ---: | --- | ---: | --- | :---: |
| `baseline_recall2->hdmm_recall2 (R@2)` | 100 | 0.212 | [0.156,0.268] | 0.437 | [0.385,0.491] | +0.225 | [+0.17,+0.283] | **✓** |
| `baseline_recall4->hdmm_recall4 (R@4)` | 100 | 0.252 | [0.201,0.306] | 0.493 | [0.435,0.541] | +0.241 | [+0.196,+0.296] | **✓** |

## `data/ablation/v3_llm_locomo/locomo_100k_gamma_8_hdmm_ablation_full_n100.json`

| metric | n | PPR mean | PPR CI | HDMM mean | HDMM CI | Δ mean | Δ CI | sig |
| --- | ---: | ---: | --- | ---: | --- | ---: | --- | :---: |
| `baseline_recall2->hdmm_recall2 (R@2)` | 100 | 0.0606 | [0.0314,0.09] | 0.16 | [0.115,0.205] | +0.0992 | [+0.0533,+0.153] | **✓** |
| `baseline_recall4->hdmm_recall4 (R@4)` | 100 | 0.0776 | [0.0436,0.115] | 0.24 | [0.187,0.297] | +0.162 | [+0.103,+0.221] | **✓** |

## `data/lamp_qa_sc_100k_report_ppr_fixed06.json`

| metric | n | PPR mean | PPR CI | HDMM mean | HDMM CI | Δ mean | Δ CI | sig |
| --- | ---: | ---: | --- | ---: | --- | ---: | --- | :---: |
| `baseline_recall2->hdmm_recall2 (R@2)` | 100 | 0.212 | [0.156,0.268] | 0.324 | [0.278,0.372] | +0.112 | [+0.0615,+0.163] | **✓** |
| `baseline_recall4->hdmm_recall4 (R@4)` | 100 | 0.252 | [0.201,0.306] | 0.484 | [0.425,0.54] | +0.232 | [+0.181,+0.292] | **✓** |

## `data/locomo_100k_report_ppr_fixed06.json`

| metric | n | PPR mean | PPR CI | HDMM mean | HDMM CI | Δ mean | Δ CI | sig |
| --- | ---: | ---: | --- | ---: | --- | ---: | --- | :---: |
| `baseline_recall2->hdmm_recall2 (R@2)` | 100 | 0.0606 | [0.0314,0.09] | 0.239 | [0.182,0.293] | +0.178 | [+0.123,+0.236] | **✓** |
| `baseline_recall4->hdmm_recall4 (R@4)` | 100 | 0.0776 | [0.0436,0.115] | 0.36 | [0.302,0.421] | +0.282 | [+0.219,+0.346] | **✓** |

## `data/longmemeval_s_100k_gamma_1_ppr_fixed06_postgt.json`

| metric | n | PPR mean | PPR CI | HDMM mean | HDMM CI | Δ mean | Δ CI | sig |
| --- | ---: | ---: | --- | ---: | --- | ---: | --- | :---: |
| `baseline_recall2->hdmm_recall2 (R@2)` | 100 | 0.0861 | [0.055,0.12] | 0.236 | [0.192,0.28] | +0.15 | [+0.101,+0.197] | **✓** |
| `baseline_recall4->hdmm_recall4 (R@4)` | 100 | 0.135 | [0.0922,0.183] | 0.306 | [0.26,0.356] | +0.171 | [+0.11,+0.228] | **✓** |
