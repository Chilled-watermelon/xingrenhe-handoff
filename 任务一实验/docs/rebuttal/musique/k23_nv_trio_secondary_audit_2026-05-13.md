# Strict NV-Embed-v2 Trio Secondary Audit

## Purpose

Reviewer-facing pilot audit after the full strict-NV trio passed gate checks. This audit uses only completed per-question JSONs, with no model/API calls, to test whether the gains are stable under paired bootstrap and whether HDMM wins more questions than it loses.

## Bootstrap CI

Paired bootstrap: 10000 resamples, 95% percentile CI. `p_boot` is the fraction of bootstrap means with delta <= 0.

| Dataset | Comparison | Metric | Base | HDMM | Delta | CI | p_boot | W/T/L |
|---|---|---|---:|---:|---:|---|---:|---:|
| MuSiQue | HDMM-PPR | R@2 | 0.1095 | 0.4108 | 0.3013 | [0.2827, 0.3202] | 0.0000 | 647/334/19 |
| MuSiQue | HDMM-PPR | R@4 | 0.1805 | 0.4843 | 0.3038 | [0.2845, 0.3232] | 0.0000 | 627/347/26 |
| MuSiQue | HDMM-PPR | R@5 | 0.2115 | 0.5052 | 0.2937 | [0.2734, 0.3137] | 0.0000 | 599/373/28 |
| MuSiQue | HDMM-PPR | R@10 | 0.3707 | 0.5607 | 0.1901 | [0.1708, 0.2097] | 0.0000 | 440/499/61 |
| MuSiQue | HDMM-H2 | R@2 | 0.3039 | 0.4108 | 0.1069 | [0.0894, 0.1243] | 0.0000 | 335/559/106 |
| MuSiQue | HDMM-H2 | R@4 | 0.3745 | 0.4843 | 0.1098 | [0.0903, 0.1292] | 0.0000 | 352/518/130 |
| MuSiQue | HDMM-H2 | R@5 | 0.3944 | 0.5052 | 0.1107 | [0.0906, 0.1311] | 0.0000 | 352/510/138 |
| MuSiQue | HDMM-H2 | R@10 | 0.4493 | 0.5607 | 0.1114 | [0.0912, 0.1321] | 0.0000 | 343/516/141 |
| 2WikiMultihopQA | HDMM-PPR | R@2 | 0.2725 | 0.6280 | 0.3555 | [0.3370, 0.3740] | 0.0000 | 717/262/21 |
| 2WikiMultihopQA | HDMM-PPR | R@4 | 0.3920 | 0.7055 | 0.3135 | [0.2935, 0.3335] | 0.0000 | 626/347/27 |
| 2WikiMultihopQA | HDMM-PPR | R@5 | 0.4450 | 0.7258 | 0.2807 | [0.2612, 0.3008] | 0.0000 | 570/404/26 |
| 2WikiMultihopQA | HDMM-PPR | R@10 | 0.5948 | 0.7645 | 0.1698 | [0.1510, 0.1888] | 0.0000 | 388/563/49 |
| 2WikiMultihopQA | HDMM-H2 | R@2 | 0.5270 | 0.6280 | 0.1010 | [0.0833, 0.1182] | 0.0000 | 336/577/87 |
| 2WikiMultihopQA | HDMM-H2 | R@4 | 0.6560 | 0.7055 | 0.0495 | [0.0318, 0.0668] | 0.0000 | 268/580/152 |
| 2WikiMultihopQA | HDMM-H2 | R@5 | 0.6830 | 0.7258 | 0.0428 | [0.0255, 0.0595] | 0.0000 | 257/592/151 |
| 2WikiMultihopQA | HDMM-H2 | R@10 | 0.7378 | 0.7645 | 0.0267 | [0.0092, 0.0445] | 0.0020 | 238/596/166 |
| HotpotQA | HDMM-PPR | R@2 | 0.2775 | 0.8005 | 0.5230 | [0.5000, 0.5455] | 0.0000 | 768/220/12 |
| HotpotQA | HDMM-PPR | R@4 | 0.4470 | 0.9095 | 0.4625 | [0.4400, 0.4855] | 0.0000 | 703/287/10 |
| HotpotQA | HDMM-PPR | R@5 | 0.5145 | 0.9270 | 0.4125 | [0.3900, 0.4345] | 0.0000 | 647/341/12 |
| HotpotQA | HDMM-PPR | R@10 | 0.7130 | 0.9675 | 0.2545 | [0.2350, 0.2750] | 0.0000 | 440/551/9 |
| HotpotQA | HDMM-H2 | R@2 | 0.4770 | 0.8005 | 0.3235 | [0.3025, 0.3460] | 0.0000 | 572/399/29 |
| HotpotQA | HDMM-H2 | R@4 | 0.5980 | 0.9095 | 0.3115 | [0.2905, 0.3325] | 0.0000 | 570/401/29 |
| HotpotQA | HDMM-H2 | R@5 | 0.6300 | 0.9270 | 0.2970 | [0.2765, 0.3180] | 0.0000 | 551/422/27 |
| HotpotQA | HDMM-H2 | R@10 | 0.7165 | 0.9675 | 0.2510 | [0.2320, 0.2700] | 0.0000 | 485/494/21 |

## Reading

- All checked deltas should have CIs above zero before promotion into the main evidence narrative.
- Win/tie/loss is not a significance test; it helps reviewers see whether gains come from broad per-question improvements rather than a tiny number of outliers.
- Published HippoRAG2 numbers remain external anchors; this audit supports the project same-runner strict-NV robustness claim.

## Verification

The table values used by the V15 manuscript are checked against the JSON
aggregates with:

```bash
python experiments/audit/strict_nv_table_verifier.py
```

Result: `PASS`.
