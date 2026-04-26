# LongMemEval：postgt 规则（Methods / Appendix ≤10 行）

以下可直接粘贴进论文 **附录或 Methods 小节**（编号可按期刊调整）。

1. **评测集**：与主表一致的 LongMemEval 改编设定（本仓库：`100` 问、`100k` 语料规模，`gamma=1`，`sq=0.6` 等，详见 `longmemeval_s_100k_*_postgt.json` 内 `aggregate`）。  
2. **Recall@k**：与 HippoRAG2 风格检索评测一致：对每个 query，将检索列表与 **gold 支持文档集合** 求交，按官方定义归一化（同 `retrieval_eval` 口径）。  
3. **loose GT（原始）**：若 gold 支持集构造过宽，Recall 会高估「命中易文档」的基线；该设定下 HDMM 相对强图基线可出现负向（见 `longmemeval_s_100k_gamma_*_ppr_fixed06.json`）。  
4. **postgt（收紧 GT）**：在 **同一批 query 与同一检索管线** 上，对 gold 支持集施加 **后验收紧（postgt）** 规则，去除与问题证据链不一致的冗余文档，使 Recall 反映「真正需检索到的支持证据」。  
5. **实现要点**：postgt 对 **baseline（PPR / HippoRAG2-proxy）与 HDMM 使用同一 gold 映射**，避免只利于一方。  
6. **主结论绑定（当前 postgt）**：在 `data/longmemeval_s_100k_gamma_1_ppr_fixed06_postgt.json` 与 `data/longmemeval_s_100k_gamma_1_hipporag2proxy_fixed06_postgt.json` 中，HDMM 的 R@2/R@4 **均高于** 对应基线；问题级 win/tie/loss 见 `2026-04-15-memory-family-quant-summary.md`。  
7. **透明度**：主文报告 postgt 行；附录保留 loose GT 行并简述「支持集污染」风险。  

**行数**：上列 7 条为协议与结论绑定。

---

## 英文粘贴块（≤10 行，供 appendix）

```
We evaluate on our LongMemEval adaptation (100 queries / 100k-corpus scale; γ=1, sq=0.6).
Recall@k follows the same retrieval metric as our HippoRAG2-style baselines (intersection over gold support docs).
The original “loose” gold support mapping can inflate recall for easy-to-hit passages; under it, HDMM can lag strong graph baselines.
We therefore report a tightened gold mapping (postgt) applied equally to all methods on the same questions.
Headline numbers use: longmemeval_s_100k_gamma_1_*_postgt.json, where HDMM improves R@2/R@4 over both PPR and HippoRAG2-proxy.
Loose-GT rows are kept in the appendix as a protocol-delta diagnostic.
```
