# HDMM NPMI / m Distribution Audit

> 服务于 review_v2 Tier C #19（NPMI estimator 选择）+ K8.8（m 普遍接近 0 的根因）。

## Summary table

| bench | n | γ | m_min | m_max | m_mean | m_median | soul | triples=[] | no_op_risk |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: |
| longmemeval | 1477 | 1.0 | 0 | 0.08894 | 0.01479 | 0.01151 | 0 | 380 (25.7%) | **HIGH** |
| locomo | 1641 | 8.0 | 0 | 0.05473 | 0.01622 | 0.01587 | 0 | 61 (3.7%) | **HIGH** |
| lamp_qa | 1229 | 8.0 | 0 | 0.09581 | 0.014 | 0.01166 | 0 | 168 (13.7%) | **HIGH** |

## longmemeval

- snapshot: `/Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验/data/longmemeval_s_100k_snapshot.json`
- particles: **1477**
- γ assumed: **1.0**

### m distribution
- min/max: [0, 0.08894]
- mean / median / std: 0.01479 / 0.01151 / 0.01283
- percentiles: p05=0.001089, p25=0.005626, p50=0.01151, p75=0.02029, p95=0.04183

### Histogram (10 bins)

| bin lo | bin hi | count | bar |
| ---: | ---: | ---: | --- |
| 0 | 0.008894 | 590 | ███████████████ |
| 0.008894 | 0.01779 | 436 | ███████████ |
| 0.01779 | 0.02668 | 239 | ██████ |
| 0.02668 | 0.03558 | 100 | ██ |
| 0.03558 | 0.04447 | 52 | █ |
| 0.04447 | 0.05337 | 33 |  |
| 0.05337 | 0.06226 | 17 |  |
| 0.06226 | 0.07115 | 4 |  |
| 0.07115 | 0.08005 | 4 |  |
| 0.08005 | 0.08894 | 2 |  |

### K8 root cause signals

- `max_m_below_soul_threshold`: **True**
- `no_soul_candidate`: **True**
- `median_m_near_zero`: **True**
- `triples_empty_pct`: **25.727826675693976**

### ablate_value diagnosis

- |mean(m) - median(m)| = **0.003286**
- no_op_risk: **HIGH**
- ablate_value 把 m_i 拉到 mean(m); 若 |mean(m) - median(m)| < 0.005，则 ablate_value ≈ no-op

## locomo

- snapshot: `/Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验/data/locomo_100k_snapshot.json`
- particles: **1641**
- γ assumed: **8.0**

### m distribution
- min/max: [0, 0.05473]
- mean / median / std: 0.01622 / 0.01587 / 0.008798
- percentiles: p05=0.00275, p25=0.009751, p50=0.01587, p75=0.02209, p95=0.03121

### Histogram (10 bins)

| bin lo | bin hi | count | bar |
| ---: | ---: | ---: | --- |
| 0 | 0.005473 | 200 | ████ |
| 0.005473 | 0.01095 | 289 | ███████ |
| 0.01095 | 0.01642 | 371 | █████████ |
| 0.01642 | 0.02189 | 360 | ████████ |
| 0.02189 | 0.02736 | 249 | ██████ |
| 0.02736 | 0.03284 | 114 | ██ |
| 0.03284 | 0.03831 | 39 |  |
| 0.03831 | 0.04378 | 11 |  |
| 0.04378 | 0.04925 | 6 |  |
| 0.04925 | 0.05473 | 2 |  |

### K8 root cause signals

- `max_m_below_soul_threshold`: **True**
- `no_soul_candidate`: **True**
- `median_m_near_zero`: **True**
- `triples_empty_pct`: **3.717245581962218**

### ablate_value diagnosis

- |mean(m) - median(m)| = **0.0003434**
- no_op_risk: **HIGH**
- ablate_value 把 m_i 拉到 mean(m); 若 |mean(m) - median(m)| < 0.005，则 ablate_value ≈ no-op

## lamp_qa

- snapshot: `/Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验/data/lamp_qa_sc_100k_snapshot.json`
- particles: **1229**
- γ assumed: **8.0**

### m distribution
- min/max: [0, 0.09581]
- mean / median / std: 0.014 / 0.01166 / 0.0111
- percentiles: p05=0.001088, p25=0.005671, p50=0.01166, p75=0.01923, p95=0.03538

### Histogram (10 bins)

| bin lo | bin hi | count | bar |
| ---: | ---: | ---: | --- |
| 0 | 0.009581 | 514 | ████████████████ |
| 0.009581 | 0.01916 | 406 | █████████████ |
| 0.01916 | 0.02874 | 191 | ██████ |
| 0.02874 | 0.03832 | 76 | ██ |
| 0.03832 | 0.0479 | 22 |  |
| 0.0479 | 0.05749 | 16 |  |
| 0.05749 | 0.06707 | 3 |  |
| 0.06707 | 0.07665 | 0 |  |
| 0.07665 | 0.08623 | 0 |  |
| 0.08623 | 0.09581 | 1 |  |

### K8 root cause signals

- `max_m_below_soul_threshold`: **True**
- `no_soul_candidate`: **True**
- `median_m_near_zero`: **True**
- `triples_empty_pct`: **13.669650122050447**

### ablate_value diagnosis

- |mean(m) - median(m)| = **0.002333**
- no_op_risk: **HIGH**
- ablate_value 把 m_i 拉到 mean(m); 若 |mean(m) - median(m)| < 0.005，则 ablate_value ≈ no-op
