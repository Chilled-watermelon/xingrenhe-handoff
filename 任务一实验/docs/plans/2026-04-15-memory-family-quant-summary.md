# Memory-Family Quant Summary

## Purpose

Compress the current memory-family evidence block into reviewer-usable quantitative bullets.

This file is not a protocol source of truth.

Its role is:

1. give one-line headline numbers for writing
2. surface question-level win/tie/loss patterns
3. keep the `LongMemEval` loose-vs-postgt shift explicit

---

## LongMemEval

### Strict `100q / 100k`, loose GT, vs `HippoRAG2 PPR`

Source: `data/longmemeval_s_100k_gamma_1_ppr_fixed06.json`

- `R@2 0.2926 -> 0.2326` (`-0.0600`)
- `R@4 0.4247 -> 0.3060` (`-0.1187`)
- question-level win/tie/loss:
- `R@2 = 21 / 42 / 37`
- `R@4 = 17 / 38 / 45`

Interpretation:

- under the original loose support mapping, the larger strict run is a real negative row
- this row must remain visible in appendix / protocol-delta discussion

### Strict `100q / 100k`, postgt, vs `HippoRAG2 PPR`

Source: `data/longmemeval_s_100k_gamma_1_ppr_fixed06_postgt.json`

- `R@2 0.0861 -> 0.2361` (`+0.1500`)
- `R@4 0.1352 -> 0.3063` (`+0.1710`)
- question-level win/tie/loss:
- `R@2 = 48 / 45 / 7`
- `R@4 = 57 / 33 / 10`

### Strict `100q / 100k`, postgt, vs `HippoRAG2 proxy`

Source: `data/longmemeval_s_100k_gamma_1_hipporag2proxy_fixed06_postgt.json`

- `R@2 0.1129 -> 0.2361` (`+0.1231`)
- `R@4 0.1753 -> 0.3063` (`+0.1310`)
- question-level win/tie/loss:
- `R@2 = 49 / 36 / 15`
- `R@4 = 52 / 31 / 17`

### Protocol shift: loose GT -> postgt

Source: `data/longmemeval_postgt_analysis.md`

- on the same 100 questions, `(HDMM - baseline)` becomes more positive on:
- `57` questions at `R@2`
- `70` questions at `R@4`

Writing implication:

- the paper can use postgt as the main `LongMemEval` row
- but must explicitly expose loose GT in appendix and explain the support-set contamination issue

---

## LoCoMo

### vs `HippoRAG2 PPR`

Source: `data/locomo_100k_report_ppr_fixed06.json`

- `R@2 0.0606 -> 0.2390` (`+0.1784`)
- `R@4 0.0776 -> 0.3597` (`+0.2821`)
- question-level win/tie/loss:
- `R@2 = 38 / 60 / 2`
- `R@4 = 58 / 37 / 5`

### vs `HippoRAG2 proxy`

Source: `data/locomo_100k_report_hipporag2proxy_fixed06.json`

- `R@2 0.0795 -> 0.2390` (`+0.1595`)
- `R@4 0.1049 -> 0.3597` (`+0.2548`)
- question-level win/tie/loss:
- `R@2 = 35 / 59 / 6`
- `R@4 = 54 / 40 / 6`

Writing implication:

- this is currently the cleanest memory-style extension row

---

## LaMP-QA

### vs `HippoRAG2 PPR`

Source: `data/lamp_qa_sc_100k_report_ppr_fixed06.json`

- `R@2 0.2118 -> 0.3238` (`+0.1120`)
- `R@4 0.2521 -> 0.4843` (`+0.2322`)
- question-level win/tie/loss:
- `R@2 = 37 / 52 / 11`
- `R@4 = 57 / 38 / 5`

### vs `HippoRAG2 proxy`

Source: `data/lamp_qa_sc_100k_report_hipporag2proxy_fixed06.json`

- `R@2 0.2504 -> 0.3238` (`+0.0734`)
- `R@4 0.2570 -> 0.4843` (`+0.2273`)
- question-level win/tie/loss:
- `R@2 = 33 / 52 / 15`
- `R@4 = 56 / 38 / 6`

Writing implication:

- strong extension row
- still label as public personalization extension, not benchmark-native final proof
