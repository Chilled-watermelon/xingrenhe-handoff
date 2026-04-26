# LongMemEval Exact Score Trace Audit

## Purpose

This audit instantiates exact score components for the casebook queries used in the mechanism narrative. It traces the implemented LongMemEval v1 path rather than reconstructing missing numbers.

Important scope note: this is a candidate-level exact component trace for the gold / PPR-top4 / HDMM-top4 rows used in the casebook. `ppr_mass_pi_i` is left null because the current LongMemEval v1 HDMM implementation does not add PPR mass into `final_score`; global top-4 ranks are taken from the completed full-run artifact. This prevents the margin table from overstating what the code actually does.

## Summary

- Cases traced: `3`
- Support-vs-confounder margin rows: `6`
- Positive support margins: `6`
- Artifact JSON: `data/ablation/longmemeval_score_trace_casebook_2026-05-18.json`

## What size is my new Samsung TV?

- Type: `single-session-user`
- Gold: `['evt_1233', 'evt_1469']`
- PPR top4: `['evt_0226', 'evt_0229', 'evt_0915', 'evt_0168']`; R@4=`0.000`
- HDMM top4: `['evt_1233', 'evt_1469', 'evt_0914', 'evt_0143']`; R@4=`1.000`

### Support-vs-Confounder Margins

| support | confounder | score margin | support m | confounder m | support cos | confounder cos |
|---|---:|---:|---:|---:|---:|---:|
| evt_1233 | evt_0914 | 0.057358 | 1.000 | 0.700 | 0.380 | 0.205 |
| evt_1469 | evt_0143 | 0.023670 | 1.000 | 0.700 | 0.267 | 0.192 |

### Candidate Components

| id | gold | HDMM top4 rank | PPR top4 rank | local score | m | v | r | cos |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| evt_1233 | True | 1 | None | 0.772530 | 1.000 | 0.727 | 0.156 | 0.380 |
| evt_1469 | True | 2 | None | 0.810301 | 1.000 | 0.732 | 0.156 | 0.267 |
| evt_0914 | False | 3 | None | 0.829888 | 0.700 | 0.755 | 0.156 | 0.205 |
| evt_0143 | False | 4 | None | 0.833972 | 0.700 | 0.694 | 0.156 | 0.192 |
| evt_0915 | False | None | 3 | 2.680314 | 0.000 | 0.765 | 0.997 | 0.287 |
| evt_0226 | False | None | 1 | 2.725217 | 0.000 | 0.841 | 0.998 | 0.235 |
| evt_0168 | False | None | 4 | 2.742291 | 0.000 | 0.790 | 0.997 | 0.214 |
| evt_0229 | False | None | 2 | 2.831773 | 0.000 | 0.808 | 0.998 | 0.101 |

## Which task did I complete first, fixing the fence or trimming the goats' hooves?

- Type: `temporal-reasoning`
- Gold: `['evt_1236', 'evt_1474', 'evt_0733']`
- PPR top4: `['evt_0528', 'evt_0508', 'evt_0505', 'evt_0316']`; R@4=`0.000`
- HDMM top4: `['evt_0733', 'evt_1474', 'evt_1236', 'evt_0736']`; R@4=`1.000`

### Support-vs-Confounder Margins

| support | confounder | score margin | support m | confounder m | support cos | confounder cos |
|---|---:|---:|---:|---:|---:|---:|
| evt_0733 | evt_0736 | 0.121204 | 1.000 | 0.900 | 0.606 | 0.263 |
| evt_1474 | evt_0505 | 1.842835 | 0.900 | 0.000 | 0.358 | 0.351 |

### Candidate Components

| id | gold | HDMM top4 rank | PPR top4 rank | local score | m | v | r | cos |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| evt_0733 | True | 1 | None | 0.690351 | 1.000 | 0.726 | 0.156 | 0.606 |
| evt_1474 | True | 2 | None | 0.779895 | 0.900 | 0.750 | 0.156 | 0.358 |
| evt_1236 | True | 3 | None | 0.790033 | 1.000 | 0.757 | 0.156 | 0.328 |
| evt_0736 | False | 4 | None | 0.811555 | 0.900 | 0.727 | 0.156 | 0.263 |
| evt_0505 | False | None | 3 | 2.622730 | 0.000 | 0.753 | 0.997 | 0.351 |
| evt_0508 | False | None | 2 | 2.637563 | 0.000 | 0.774 | 0.997 | 0.335 |
| evt_0528 | False | None | 1 | 2.721238 | 0.000 | 0.803 | 0.998 | 0.239 |
| evt_0316 | False | None | 4 | 2.817835 | 0.000 | 0.750 | 0.997 | 0.118 |

## For the coffee-to-water ratio in my French press, did I switch to more water per tablespoon of coffee, or less?

- Type: `knowledge-update`
- Gold: `['evt_0718', 'evt_0680', 'evt_0165']`
- PPR top4: `['evt_0147', 'evt_0005', 'evt_0997', 'evt_1015']`; R@4=`0.000`
- HDMM top4: `['evt_0718', 'evt_0805', 'evt_0680', 'evt_0996']`; R@4=`0.667`

### Support-vs-Confounder Margins

| support | confounder | score margin | support m | confounder m | support cos | confounder cos |
|---|---:|---:|---:|---:|---:|---:|
| evt_0718 | evt_0805 | 0.128188 | 0.900 | 0.700 | 0.647 | 0.291 |
| evt_0680 | evt_0996 | 0.012783 | 0.850 | 0.300 | 0.288 | 0.249 |

### Candidate Components

| id | gold | HDMM top4 rank | PPR top4 rank | local score | m | v | r | cos |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| evt_0718 | True | 1 | None | 0.674137 | 0.900 | 0.757 | 0.156 | 0.647 |
| evt_0805 | False | 2 | None | 0.802325 | 0.700 | 0.719 | 0.156 | 0.291 |
| evt_0680 | True | 3 | None | 0.803315 | 0.850 | 0.724 | 0.156 | 0.288 |
| evt_0996 | False | 4 | None | 0.816099 | 0.300 | 0.683 | 0.156 | 0.249 |
| evt_0005 | False | None | 2 | 0.816490 | 0.900 | 0.753 | 0.156 | 0.247 |
| evt_0165 | True | None | None | 0.872200 | 0.300 | 0.800 | 0.156 | 0.068 |
| evt_0147 | False | None | 1 | 2.748524 | 0.000 | 0.799 | 0.998 | 0.206 |
| evt_0997 | False | None | 3 | 2.799514 | 0.000 | 0.775 | 0.997 | 0.142 |
| evt_1015 | False | None | 4 | 2.808054 | 0.000 | 0.815 | 0.998 | 0.132 |

