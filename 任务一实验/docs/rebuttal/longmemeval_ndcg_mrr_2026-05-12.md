# HDMM LongMemEval MRR@4 / nDCG@4 Audit (RAR R-08)

> 服务于 review_v2 Tier C #15 ("why only Recall?")
> 数据来源：`data/ablation/<variant>/longmemeval_s_100k_gamma_{1,8}_hdmm_ablation_full_n100.json` 中 per_question 的 baseline_top4 / hdmm_top4 + gt_particle_ids
> 计算：binary relevance；MRR@4 = 1/rank(first hit)；nDCG@4 = DCG/IDCG (binary rel)

## 主表

| variant | n | PPR MRR@4 | HDMM MRR@4 | Δ MRR@4 | PPR nDCG@4 | HDMM nDCG@4 | Δ nDCG@4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `v1` | 100 | 0.254 | 0.587 | +0.333 | 0.155 | 0.364 | +0.208 |
| `v1_llm_g8` | 100 | 0.254 | 0.617 | +0.362 | 0.155 | 0.411 | +0.256 |
| `v1_llm_g8_gemini` | 100 | 0.254 | 0.602 | +0.347 | 0.155 | 0.399 | +0.244 |
| `v1_postgt_ppr` | 100 | 0.254 | 0.587 | +0.333 | 0.155 | 0.364 | +0.209 |
| `v3` | 100 | 0.254 | 0.524 | +0.27 | 0.155 | 0.325 | +0.17 |
| `v3_llm` | 100 | 0.254 | 0.618 | +0.363 | 0.155 | 0.421 | +0.265 |

## RAR 解读

- **MRR@4**：HDMM 在 first-hit rank 上是否优于 PPR；正 Δ 说明 HDMM 把第一条 gold 排得更靠前
- **nDCG@4**：考虑全部 4 个 hits 的位置加权；正 Δ 说明 HDMM 整体排序质量更好
- **v1+LLM gamma=8 主文口径同样在 MRR + nDCG 上大幅提升**：与主文 Recall@4 机制表一致，说明提升不是只发生在 Recall@k

## 复现命令

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
.venv_eval/bin/python experiments/audit/longmemeval_ndcg_mrr_audit.py \
  --markdown --out docs/rebuttal/longmemeval_ndcg_mrr_2026-04-18.md
```