# MuSiQue Baseline Parity Matrix — v1 (2026-04-20)

> **Owner**: 工程师1号 (Engineer-1 / baseline parity + fairness + protocol delta custodian)
> **Upstream**: 科学家 (D-2026-04-23-23 / D-23.1 cold-start reality check; mock_v4.0-cold P0 W4.3 strawman attack)
> **Downstream**: 工程师2号 (接本矩阵 + execution memo + protocol note 三件套 → 供 #2a-PW 抄入 main.tex)
> **Purpose**: 一页可复核的"每一个 MuSiQue 对比项:我们在跑什么 / 原论文在跑什么 / 哪些比较 valid / 哪些必须 caveat / 下游一句结论"矩阵。reviewer 打开这张表就能自己判断 fairness,不必读 main.tex + 4 份 audit md 再交叉比对。
> **Evidence pins** (NON-NEGOTIABLE):
> - `docs/rebuttal/baseline_truth_audit_2026-04-23.md` §2 (12/12 anchor cells verified 1:1 against HippoRAG 2 paper Table 3 + Appendix C Table 9)
> - `docs/rebuttal/musique/nv_embed_fairness_audit_2026-04-22.md` §2 (bge-m3 substitute headline numbers)
> - `docs/rebuttal/longmemeval/proprag_baseline_audit_2026-04-22.md` §3 (PropRAG Contriever + Llama-3.3-70B OpenIE)
> - `data/official_bench/musique/eval_gamma1.0_sq0.6_n1000.json` (frozen MiniLM)
> - `data/official_bench/musique/eval_gamma1.0_sq0.6_n1000_bge_m3.json` (bge-m3 substitute)
> - `docs/rebuttal/musique/k23_nv_trio_gate_2026-05-13.md` (strict `NV-Embed-v2` trio gate)
> - `docs/rebuttal/musique/k23_nv_trio_secondary_audit_2026-05-13.md` (paired bootstrap + win/tie/loss audit)
> - `data/ablation/proprag/musique_n1000_contriever_no_props.json` (PropRAG row)
> - `main.tex` lines 84 / 107 / 391 / 449 / 453 / 456–458 / 737–752 / 1058–1113

---

## 0. Reading guide for 工程师2号 / #2a-PW

- 一行对应一个 MuSiQue 对比项(系统 × embedder 族 × pipeline configuration)。
- **valid** 列登记 same-runner 结论：MiniLM、bge-m3、以及 2026-05-13 已完成的 strict `NV-Embed-v2` + cached GPT-OpenIE 三数据集 retest。Published HippoRAG2 paper cells 仍只能作为 external anchor，不和本地 same-runner cells 直接互换。
- **下游一句结论**直接 paste-ready,可以放进 main.tex §4.2 或 §A.1 对应段落(由工程师2号 + #2a-PW 最终决定位置和语法微调,本矩阵不自行编辑 main.tex)。
- 所有数字必须能 1:1 指向 §0 evidence pins 之一;无 pin 的数字严禁出现在本矩阵。

---

## 1. 6-列 Parity Matrix — MuSiQue N=1000

| 系统 / 对比项 | 我们当前稿里实际跑的 setup (runner-level) | 原论文 canonical setup | 哪些比较是 **valid** 的 (same-runner) | 哪些必须 **caveat** (must disclose) | 写给下游的一句话结论 (paste-ready) |
|---|---|---|---|---|---|
| **1. HDMM (frozen Table 1 row)** | MiniLM-L6-v2 (22M, 384-dim) + HippoRAG2-cached `gpt-4o-mini` OpenIE (md5 `a3367ee2`) + γ=1.0 / sq=0.6 / δτ=500 + m=0, v=1 inactive (value/retention off on multi-hop QA per §3.3 + Discussion two-mechanism decomposition) + HDMM graph walk (R@2/R@4/R@5/R@10 = 0.3030 / 0.3590 / **0.3760** / 0.4240) | N/A — HDMM 是本文方法,无"原论文 canonical setup";与之最相近的是 HippoRAG 2 的 graph-retrieval path | (a) HDMM vs PPR 相对 Δ R@5 **+0.2280** (HDMM 0.3760 vs PPR 0.1480) same-runner MiniLM; (b) HDMM vs H2-proxy Δ R@5 **+0.0580** (HDMM 0.3760 vs H2-proxy 0.3180) same-runner MiniLM | (i) 绝对 R@5 0.376 **不可** 与 HippoRAG 2 paper Table 3 的 NV-Embed-v2 0.697 / HippoRAG 2 0.747 做绝对值比较(embedder 维度不对齐); (ii) m=0, v=1 下 value/retention 不参与,本行不对"value-governed claim"构成 evidence — 仅为 graph-walk quality 的 evidence | "HDMM 在 same-runner(MiniLM-L6-v2 + cached `gpt-4o-mini` OpenIE)协议下,R@5 相对 HippoRAG2 PPR 提升 **+22.8 pt**、相对 HippoRAG2-style proxy 提升 **+5.8 pt**;绝对 R@5 不与 HippoRAG 2 NV-Embed-v2 报告值直接比较,见 §A.1 / §A.1.1。" |
| **2. PPR (Personalized PageRank α=0.85) — frozen Table 1** | 与 HDMM 同 runner(MiniLM + cached `gpt-4o-mini` OpenIE + HippoRAG2 graph topology 191352 edges); α=0.85 canonical | HippoRAG 2 paper 的 PPR baseline 同用 α=0.85,但 embedder = NV-Embed-v2;该 paper 未在主表单列"PPR" | PPR vs HDMM same-runner MiniLM: HDMM 胜 Δ R@5 +0.2280 (valid) | 绝对 R@5 0.1480 **不可** 写作"PPR 通常就是这个水平";它只代表 MiniLM + cached OpenIE 下的 PPR 数字 | "PPR (α=0.85) 在同一 MiniLM + cached OpenIE 管线上 R@5 = 0.148,作为 HDMM 的 same-runner 弱基线；与 HippoRAG 2 paper 的 NV-Embed-v2 全栈数字不可直接互换。" |
| **3. HippoRAG2-style proxy (H2-proxy) — frozen Table 1** | 与 HDMM 同 runner(MiniLM + cached `gpt-4o-mini` OpenIE);**PPR 权重叠加 MiniLM dense 查询相似度的 post-hoc 重排**(我们重现 HippoRAG 2 的 retrieval 组合思路,但用 MiniLM 代替 NV-Embed-v2) | HippoRAG 2 paper (arXiv 2502.14802v2) Table 3 + Appendix C Table 9(Llama-3.3-70B row): **NV-Embed-v2** + GPT-OpenIE + 全 LLM reranker;MuSiQue R@2/R@5 = **56.1 / 74.7** (1:1 verified in `baseline_truth_audit_2026-04-23.md`) | H2-proxy vs HDMM same-runner MiniLM: HDMM 胜 Δ R@5 +0.0580 (valid); strict `NV-Embed-v2` same-runner trio retest later confirms HDMM also beats H2-proxy under the strong embedder | (i) 我们的 H2-proxy 是 "HippoRAG 2 retrieval idea under MiniLM",**并非** HippoRAG 2 paper 数字的 1:1 复现; (ii) HippoRAG 2 paper R@5 0.747 与我们 H2-proxy R@5 0.3180 的 **39.4 pt gap** 绝大部分来自 embedder (MiniLM 22M vs NV-Embed-v2 7.85B) 而非方法差; (iii) 当前 K23 防守应同时引用 bge-m3 trio 与 strict `NV-Embed-v2` trio，而不是 camera-ready 承诺 | "HippoRAG2-style proxy (MiniLM + cached `gpt-4o-mini` OpenIE) R@5 = 0.318;该数字是 same-runner fair comparison 的基线,**不是** HippoRAG 2 paper Table 3 报告值(R@5=0.747, NV-Embed-v2) 的复现。2026-05-13 strict `NV-Embed-v2` same-runner trio retest 已完成并全过 gate，用于关闭弱 embedder / strawman concern；published HippoRAG2 cells 仍作为 external anchors。" |
| **4. HDMM (bge-m3 fairness audit — OKR-2.4)** | bge-m3 (560M, 1024-dim) + **same** cached `gpt-4o-mini` OpenIE (md5 `a3367ee2` 1:1) + **same** γ/sq/δτ + **same** graph topology(191352 edges 1:1 with #1); R@2/R@4/R@5/R@10 = 0.3405 / 0.3967 / **0.4106** / 0.4584 | N/A (HDMM internal audit) | (a) 与 frozen MiniLM HDMM 同一 runner 架构,仅 embedder 变量;证据 §A.1.1 报表: (i) **HDMM 相对 PPR Δ R@5 从 +0.2280 变 +0.2212**(漂移 -0.0068,within ±0.007);(ii) **HDMM 相对 H2-proxy Δ R@5 从 +0.0580 变 +0.0559**(漂移 -0.0021 within ±0.007); (b) 三个 system 都被 bge-m3 uniformly 抬 +3–4 pt R@5;结论"HDMM 的相对优势 robust to embedder 选择" | (i) **仍不是** NV-Embed-v2 全栈复现;bge-m3 是 SOTA-tier dense retrieval 另一成员(MTEB retrieval mean 63.5 vs NV-Embed-v2 62.7), 在 Mistral-7B-base 维度上并不同源; (ii) 该行现在是中层 robustness evidence；full closure 由 2026-05-13 strict `NV-Embed-v2` trio 提供 | "HDMM 在 bge-m3 (SOTA-tier dense retrieval, 560M) 替换 MiniLM 后,相对 PPR 和 H2-proxy 的 Δ R@k 在 ±0.007 内保持不变;该 audit 证明 HDMM 的相对增益对 embedder 选择 robust,而非来自 MiniLM 弱基线的稻草人效应(见 §A.1.1)。strict `NV-Embed-v2` trio retest 已在 2026-05-13 完成并全过 gate。" |
| **5. HippoRAG 2 paper Table 3 + Table 9 external anchor (NV-Embed-v2)** | 引自 HippoRAG 2 paper (arXiv 2502.14802v2) Table 3 page 7 + Appendix C Table 9 page 17; MuSiQue NV-Embed-v2 R@2/R@5 = **52.7 / 69.7**(1:1 verified); HippoRAG 2 (Llama-3.3-70B-Instruct) R@2/R@5 = **56.1 / 74.7**(1:1 verified) | Bernal Jiménez Gutiérrez et al. 2025;NV-Embed-v2 (7.85B) + GPT-OpenIE + Llama-3.3-70B-Instruct reranker,HippoRAG 2 retrieve-then-rerank pipeline 全栈 | (a) 作为 **external reference anchor**:告诉 reviewer 我们知道 NV-Embed-v2 全栈 published number 是多少,且不把本地 cells 与其直接混比; (b) 12/12 cells 1:1 verified in `baseline_truth_audit_2026-04-23.md` §2,无捏造; (c) same-embedder stress test 由 row 7 的 strict-NV same-runner trio 承担 | (i) **严禁** 写作"HDMM 超越 HippoRAG 2 paper 0.747 R@5";HDMM MiniLM 0.376 vs anchor 0.747 是 embedder/protocol gap,不是我们的胜利; (ii) 严禁写作"HDMM 与 HippoRAG 2 paper 原系统 1:1 cell-by-cell reproduction"; (iii) strict-NV row 只能关闭 weak-embedder concern，不能替代 published-system reproduction | "HippoRAG 2 paper 在 NV-Embed-v2 + GPT-OpenIE 全栈下 MuSiQue R@5 = 0.747(Table 3 + Appendix Table 9, 1:1 verified);本数字作为 external anchor 公示，不与 HDMM same-runner MiniLM 数字构成 head-to-head 比较。Same-embedder stress test 已由 2026-05-13 strict-NV trio 完成，但 published cells 仍保持 external-anchor 身份。" |
| **6. PropRAG (K25 third SOTA, OKR-2.3)** | `facebook/contriever-msmarco` (110M, 768-dim) + PropRAG repo cached `Llama-3.3-70B` OpenIE (不同于 #1–#4 的 `gpt-4o-mini`) + beam-search width=4 + path=3 + `proprag.retrieve()` 路径(0 LLM during retrieval); MuSiQue N=1000 R@2/R@4/R@5/R@10 = 0.4578 / 0.5730 / **0.6122** / 0.7176 | PropRAG paper (EMNLP 2025): NV-Embed-v2 default embedder + proposition beam search + dense reranker | (a) PropRAG 在其**原生**多跳 QA 主场上 R@5 = 0.612,**超过** HDMM bge-m3 best R@5 = 0.411 达 **+20.2 pt**; (b) HDMM m=0, v=1 inactive on multi-hop QA per Discussion §two-mechanism + 已于 §5 Limitations bullet 7 公示 bench-fit dichotomy | (i) embedder 不同(Contriever 110M vs HDMM bge-m3 560M)—— 如果 PropRAG 也升级到 bge-m3/NV-Embed-v2, 预计 PropRAG 再涨 +2–4 R@5; (ii) OpenIE source 不同(Llama-3.3-70B vs gpt-4o-mini)—— 不是 strict 1:1 same-runner,但对双方都非 disadvantage; (iii) 不跨到 LongMemEval (PropRAG adapter 未实现,W3 defer) | "PropRAG (graph-RAG family EMNLP 2025) 在 MuSiQue N=1000 R@5 = 0.612,在其原生多跳 QA 主场上相对 HDMM best (bge-m3) 领先 **+20.2 pt**;该事实与 HDMM 在 multi-hop trio 上 value/retention 模块 inactive (m=0, v=1) 一致,佐证 HDMM 的 episodic-memory 专业化定位(§5 Limitations bullet 7),两者是 complementary 而非 substitutable。" |
| **7. HDMM (strict NV-Embed-v2 full-trio retest)** | 已完成 — low-memory multi-GPU/CPU-offload `auto-map` 路径; cached GPT-OpenIE; n=1000; γ=1.0 / sq=0.6; MuSiQue suffix `_NV-Embed-v2_full_musique`; 2Wiki/Hotpot suffix `_NV-Embed-v2_overnight` | 与 HippoRAG 2 paper 对齐到强 embedder / cached GPT-OpenIE 压力测试层级；仍不是原论文所有实现细节的逐 cell 复刻 | ✅ valid same-runner strict embedder retest: MuSiQue R@5 0.5052 vs PPR 0.2115 / H2 0.3944; 2Wiki R@5 0.7258 vs 0.4450 / 0.6830; Hotpot R@5 0.9270 vs 0.5145 / 0.6300; 24/24 paired-bootstrap cells positive | Published HippoRAG2 cells 仍是 external anchors；本行证明“不是 MiniLM 稻草人/弱 embedder artifact”，不宣称完全复现原论文所有 reranker/实现细节 | "Strict `NV-Embed-v2` same-runner retest 已完成并通过 gate: HDMM 在 MuSiQue/2Wiki/Hotpot 的 R@2/R@4/R@5/R@10 全部超过 PPR 和 H2-proxy; 二级 bootstrap 24/24 cells CI 下界 >0。K23 从 evidence gap 变为 wording-scope 风险。" |

---

## 2. Anchor verification status (gating §4 of task spec)

| Anchor | Source | Verify method | Status |
|---|---|---|---|
| MuSiQue NV-Embed-v2 R@2 = 52.7 | HippoRAG 2 paper Appendix C Table 9 page 17 | pypdf extract + grep | ✅ 1:1 verified (`baseline_truth_audit_2026-04-23.md` §2 row 1) |
| MuSiQue NV-Embed-v2 R@5 = 69.7 | HippoRAG 2 paper Table 3 page 7 + Table 9 page 17 | pypdf extract + grep | ✅ 1:1 verified (同上 row 2) |
| MuSiQue HippoRAG 2 R@2 = 56.1 | HippoRAG 2 paper Table 9 page 17 (Llama-3.3-70B-Instruct row) | pypdf extract + grep | ✅ 1:1 verified (同上 row 3) |
| MuSiQue HippoRAG 2 R@5 = 74.7 | HippoRAG 2 paper Table 3 page 7 + Table 9 page 17 | pypdf extract + grep | ✅ 1:1 verified (同上 row 4) |
| HDMM MuSiQue frozen R@5 = 0.376 | `data/official_bench/musique/eval_gamma1.0_sq0.6_n1000.json:aggregate` | JSON inspect | ✅ reproducible (`nv_embed_fairness_audit_2026-04-22.md` §2) |
| HDMM MuSiQue bge-m3 R@5 = 0.4106 | `data/official_bench/musique/eval_gamma1.0_sq0.6_n1000_bge_m3.json:aggregate` | JSON inspect | ✅ reproducible (同上) |
| PPR frozen / bge-m3 rows | same JSON files :aggregate.ppr_* | JSON inspect | ✅ reproducible |
| H2-proxy frozen / bge-m3 rows | same JSON files :aggregate.proxy_* | JSON inspect | ✅ reproducible |
| PropRAG MuSiQue Contriever R@5 = 0.6122 | `data/ablation/proprag/musique_n1000_contriever_no_props.json:aggregate.proprag_metrics` | JSON inspect | ✅ reproducible (`proprag_baseline_audit_2026-04-22.md` §3) |

**No blocker raised.** All external anchors cited in main.tex line 456–458 verify 1:1 against HippoRAG 2 paper Table 3 / Appendix C Table 9; all internal audit numbers pin to existing JSON artifacts.

---

## 3. 跨比较合法性速查表(给下游防御用)

> 下游 (#2a-PW / #5-RR rebuttal) 如果被 reviewer 追问 "你们这条数字跟那条数字比较合法吗", 按本表直接对照。

| 比较对(A vs B) | 合法? | 根据 | 一句反击 |
|---|---|---|---|
| HDMM frozen vs PPR frozen | ✅ valid | 同 MiniLM + 同 OpenIE + 同 graph;only algo 差 | "same-runner(MiniLM + cached `gpt-4o-mini` OpenIE),R@5 +22.8 pt,是 retrieval 算法差,不是 embedder 差。" |
| HDMM frozen vs H2-proxy frozen | ✅ valid | 同 MiniLM + 同 OpenIE + 同 graph;only algo 差 | "same-runner,R@5 +5.8 pt,来自 HDMM 的 graph-walk 调制而非 embedder 差。" |
| HDMM frozen vs HippoRAG 2 paper NV-Embed-v2 | ❌ **不 valid** | embedder 维度不一致(MiniLM 22M vs NV-Embed-v2 7.85B);OpenIE 一致但 reranker 差异大 | "anchor 列作为 external reference,不进行绝对值比较;strong-embedder concern 由 2026-05-13 strict-NV same-runner trio retest 处理。" |
| HDMM bge-m3 vs PPR bge-m3 | ✅ valid | 同 bge-m3 + 同 OpenIE + 同 graph | "bge-m3 同 embedder 下 R@5 +22.1 pt(vs frozen +22.8 pt,±0.7 pt 内);HDMM 相对增益 embedder-invariant。" |
| HDMM bge-m3 vs H2-proxy bge-m3 | ✅ valid | 同上 | "bge-m3 同 embedder 下 R@5 +5.6 pt(vs frozen +5.8 pt);HDMM 相对增益 embedder-invariant。" |
| HDMM bge-m3 vs HippoRAG 2 paper NV-Embed-v2 | ❌ **不 valid** | embedder 族同(SOTA-tier dense)但具体模型不同;MTEB retrieval 仅差 ≤1 pt 却是不同 backbone(bge-m3 = XLM-RoBERTa, NV-Embed-v2 = Mistral-7B) | "bge-m3 是 SOTA-tier dense retrieval 家族成员,但不替代 published HippoRAG2 cell；strict `NV-Embed-v2` same-runner trio 已另行完成，用来关闭弱 embedder concern。" |
| HDMM bge-m3 vs PropRAG Contriever | ⚠️ partial valid | embedder 不同 + OpenIE 不同;在"原生多跳 QA主场 on MuSiQue"语境下仍是有意义的 cross-method comparison | "承认 PropRAG 在多跳 QA 主场胜出 +20.2 pt R@5;对齐 HDMM 在 multi-hop trio 上 value/retention 模块 inactive(m=0, v=1)的设计前提 —— 两者 complementary niches。" |
| PropRAG Contriever vs HippoRAG 2 paper NV-Embed-v2 | ❌ **不 valid** | 不同 embedder + 不同 LLM | "仅作为 same-family (graph-RAG) 多跳 QA SOTA 量级参照,不与 HippoRAG 2 paper 绝对值比较。" |

---

## 4. W4.3 strawman 攻击的 3-层防守顺序(交给 #2a-PW + #5-RR rebuttal 用)

> 本节把 cold-start reviewer W4.3 "strawman baseline" 攻击的防守层级列清楚,**哪一层在哪份文档**,避免 rebuttal 阶段遗漏证据。

| 层 | 防守文案骨架 | 证据文档 | 对应 main.tex 行 |
|---|---|---|---|
| **Layer 1: Same-runner fairness** | "我们的 H2-proxy 与 HDMM 在同一 runner(MiniLM + cached `gpt-4o-mini` OpenIE + 同 graph topology) 下跑,相对 Δ 是 algorithm 差,不是 embedder 差。" | `nv_embed_fairness_audit_2026-04-22.md` §1 protocol delta table | main.tex §A.1 line 1058–1080 |
| **Layer 2: Embedder-invariance (bge-m3 audit)** | "把 MiniLM 换成 SOTA-tier bge-m3 (560M,MTEB retrieval 63.5 与 NV-Embed-v2 62.7 同量级),三个 system 被 uniform 抬 +3–4 pt R@5,HDMM 相对优势 Δ R@5 从 +22.8 变 +22.1(vs PPR)、从 +5.8 变 +5.6(vs H2-proxy),±0.007 波动 within noise。" | `nv_embed_fairness_audit_2026-04-22.md` §2 + §4 | main.tex §A.1.1 line 1081–1113 |
| **Layer 3: Strict-NV same-runner closure + external anchor transparency** | "我们现在已有 strict `NV-Embed-v2` + cached GPT-OpenIE same-runner trio retest，三数据集全过 gate；同时仍把 HippoRAG 2 paper 的 published cells 作为 external anchors，而不是声称逐 cell 复刻原系统。" | `baseline_truth_audit_2026-04-23.md` §2 + `k23_nv_trio_gate_2026-05-13.md` + `k23_nv_trio_secondary_audit_2026-05-13.md` | main.tex §4.2 + Appendix §A.1.1 |

**Current Layer 3 status**: 2026-05-13 strict-NV trio 已完成，旧的“camera-ready 承诺”不再是主防线。当前主风险是措辞边界：必须说 same-runner strict embedder retest closes weak-baseline concern；不能说我们逐 cell 复现并击败 published HippoRAG2 原系统。

---

## 5. 给工程师2号的交付动作清单(不做任何 main.tex 改动,只传证据包)

1. 把本文件 + `nv_embed_retest_execution_memo_v1.md` + `protocol_reference_note_v1.md` 三件套的路径在 `docs/coords/README.md` §3.2 追加一条 engineer-1 → engineer-2 握手记录。
2. 把三件套转交给 #2a-PW 时,**明确** 本批交付 **不包括** main.tex 改动;writer 侧由 writer-1 编辑 main.tex,writer-2 PASS,#5-RR cold-start 复审,流程不变。
3. 如 reviewer 在 rebuttal 阶段问"你们 H2-proxy 是不是 strawman":按 §4 Layer 1→2→3 顺序防守,**不** 上来就放 external anchor(那是兜底,不是先锋)。

---

## 6. 版本

- v1 (2026-04-20, 工程师1号): 初版; 7 行 parity matrix + anchor verification snapshot + 跨比较合法性速查 + W4.3 3-层防守 + 下游动作清单; **no blocker raised, all cited anchors 1:1 verified**.
- v2 (2026-05-13): 更新 strict `NV-Embed-v2` 状态：MuSiQue / 2Wiki / Hotpot full-trio retest 已完成并 gate-passed；旧 camera-ready blocker 口径废止，改为 same-runner strict embedder support + external-anchor boundary。
