# K23 Writer Packet — Single-Entry Overview v1 (2026-04-24 09:00)

> **Owner**: 工程师1号 / #4-EB(实验员 + baseline 工程师双身份)
> **Upstream**: 科学家 (D-2026-04-23-23 cold-start reality check + 2026-04-24 handoff §P0/P1) + 用户 2026-04-24 08:30 "完成定义 = 交出 writer 可直接吸收的 K23 packet"
> **Downstream**: 工程师2号 → #2a-PW (writer-1) → writer-2 PASS → #5-RR cold-start 复审
> **Scope**: 本文件是 **K23 三件套的 single-entry overview**,让 writer 3 分钟扫完即可拿到所有 paste-ready 文案 + 落稿位置 + 证据锚。**不** 改 main.tex,**不** 发明数字,**不** 替代已有三件套;本文件是"目录 + 决策树",其他三份是"细节 + 证据"。
> **Source of truth (三件套)**:
> 1. `docs/rebuttal/musique/baseline_parity_matrix_v1.md` — 7 行 parity matrix + anchor 12/12 1:1 verified + §4 W4.3 3-layer 防守
> 2. `docs/rebuttal/musique/k23_nv_trio_gate_2026-05-13.md` — strict `NV-Embed-v2` full-trio gate result
> 3. `docs/rebuttal/musique/protocol_reference_note_v1.md` — postgt/loose-GT 口径统一 + §3 §4 paste-ready 保守/进取版
> **Audit pin**: `docs/rebuttal/musique/k23_nv_trio_secondary_audit_2026-05-13.md` — paired bootstrap + win/tie/loss support; old blocker wording is superseded.

---

## 0. 3 分钟 TL;DR(writer 扫这段就够)

**K23 核心主张**: **"HDMM 的相对 Δ R@k 不依赖弱 embedder：bge-m3 trio 与 strict `NV-Embed-v2` full-trio same-runner retest 均通过；published HippoRAG2 cells 仍作为 external anchors, 不作逐 cell 复现声明。"**

**K23 当前状态**: **EVIDENCE-CLOSED + WORDING-SCOPE RISK**。strict `NV-Embed-v2` MuSiQue / 2Wiki / Hotpot 三数据集已完成并 gate-passed；writer 的任务不是写承诺，而是准确表达 same-runner strong-embedder closure 与 external-anchor 边界。

**K23 4-落点交付清单**(详细文案见 §2):

| # | main.tex 落点 | 推荐抄入文案 | 来源文件 |
|---|---|---|---|
| L1 | §4.2 LongMemEval 段 "postgt protocol" 之后 | `protocol_reference_note_v1.md` §3 保守版 | 上行 |
| L2 | §5 Limitations 新 bullet(在 bullet 7 之后) | `protocol_reference_note_v1.md` §4 保守版 | 上行 |
| L3 | §A.1.1 / strict-NV evidence 段 | `k23_nv_trio_gate_2026-05-13.md` + secondary audit | 上行 |
| L4 | §4.2 line 107–115 重写 "reproduction of HippoRAG2..." | 改写建议见 §3 本 packet | 本 packet |

**writer 动作边界**: (i) 语法微调可以,3 条核心主张不得稀释(postgt=reference / loose-GT=diagnostic / precision-first design trade-off);(ii) 数字 1:1 对齐证据锚(§4 本 packet),不发明;(iii) writer-2 PASS 时 grep `postgt|loose|external anchor|NV-Embed|bge-m3` 交叉验证。

---

## 1. K23 攻击的原文 + 三份文档如何分工回答

**cold-start reviewer (Gemini-3-Pro) 原话(D-2026-04-23-23)**:
> *"W4.3: 你们的 HippoRAG2-style proxy 是 strawman baseline —— 用 MiniLM-L6-v2 (22M) 代替 NV-Embed-v2 (7.85B),等于给自己留了 embedder-维度的巨大优势;所谓 HippoRAG 2 复现其实没跑真正的 NV-Embed-v2 stack。"*
> *"W4.5: 你们大量使用 'postgt' 这一非标准协议,并承认 'loose GT' 下你们的表现不如原始 PPR(附录 B.2)。这非常危险 —— 暗示你们可能过拟合了特定的 Ground Truth 匹配模式,损失了检索召回覆盖。'挑好数据写' 会被严厉质疑实验的诚实性。"*

**三份文档 + blocker 四路回答**:

| 攻击 | 主防守文档 | 辅助文档 | 防守层级 |
|---|---|---|---|
| W4.3 strawman | `baseline_parity_matrix_v1.md`(§1 7-row matrix + §3 合法性速查 + §4 3-layer) | `k23_nv_trio_gate_2026-05-13.md` + `k23_nv_trio_secondary_audit_2026-05-13.md` + `strong_baseline_protocol_matrix_2026-05-13.md` | L1 same-runner / L2 embedder-invariance / L3 strict-NV same-runner closure |
| W4.5 postgt cherry-pick | `protocol_reference_note_v1.md`(§1 postgt=reference / §2 loose-GT=diagnostic / §3 §4 paste-ready) | `baseline_parity_matrix_v1.md` §1 row 1 已声明 value/retention inactive on multi-hop QA | L1 benchmark protocol canonical / L2 design trade-off precision-first / L3 §B.2 transparency 已在位 |

---

## 2. 4 个落点的 paste-ready 文案(writer-1 可直接 copy)

### L1 — §4.2 LongMemEval 段,postgt 声明之后新增一段(3–4 句)

> *"The postgt support-set protocol is the reference evaluation setting used by LongMemEval's official release and by all comparable baselines reported on this benchmark. We report headline numbers under postgt for three reasons: (i) postgt is the canonical LongMemEval protocol aligned with the benchmark authors' intent of reasoning-annotated retrieval evaluation, (ii) all baselines (PPR, HippoRAG2-style proxy, Mem0) are compared under the same gold-mapping rule (line 503–505), making the comparison same-runner fair, and (iii) HDMM's value-governed scoring is precision-oriented by design (§3.2–§3.3); under loose-GT where coverage dominates, HDMM's mechanism is inactive by construction, which is a reported design trade-off rather than a cherry-pick. The loose-GT comparison is therefore provided as a transparent protocol-delta diagnostic in Appendix B.2, not suppressed."*

**落点确认**: main.tex §4.2 / line ~474–482(现有 postgt 声明段落之后插入一段);来源 = `protocol_reference_note_v1.md` §3 保守版(逐字);进取版见原文 §3 结尾,本 packet 推荐保守版以最小改动原则。

### L2 — §5 Limitations 新 bullet(插入在现有 bullet 7 "PropRAG multi-hop QA specialization" 之后)

> *"**Protocol scope.** HDMM's LongMemEval numbers are reported under the postgt reference protocol. Under a coverage-first loose-GT protocol (Appendix B.2), HDMM trails PPR on R@k; this is not a retrieval regression but a direct consequence of the value-governed, precision-first mechanism design (§3.2–§3.3). Extending HDMM to coverage-oriented protocols would require re-weighting the value scoring toward recall and is left to future work."*

**落点确认**: main.tex §5 Limitations 段,bullet 7 之后;来源 = `protocol_reference_note_v1.md` §4 保守版(逐字);进取版见原文 §4 结尾。

### L3 — §A.1.1 / strict-NV evidence 段(bge-m3 audit 段之后衔接)

> *"To rule out a weak-embedder artifact, we additionally ran a strict same-runner `NV-Embed-v2` + cached GPT-OpenIE retest on MuSiQue, 2WikiMultihopQA, and HotpotQA. HDMM improves over both PPR and the HippoRAG2-style proxy at R@2/R@4/R@5/R@10 on all three datasets; a paired-bootstrap secondary audit over per-question rows gives positive 95% confidence intervals for all 24 dataset/baseline/cutoff comparisons. We still treat the published HippoRAG2 paper cells as external anchors rather than claiming a cell-by-cell reproduction of the original system."*

**落点确认**: main.tex §A.1.1 / strict-NV 段;来源 = `k23_nv_trio_gate_2026-05-13.md` + `k23_nv_trio_secondary_audit_2026-05-13.md`。旧 camera-ready commitment 文案已废止。

### L4 — §4.2 line 107–115 重写 "reproduction of HippoRAG2..."

**当前原文(line 107 现用词模糊)**:
> "*...reproduction of HippoRAG2's NV-Embed-v2 + GPT-OpenIE end-to-end stack...*"

**W4.3 攻击点**: cold-start reviewer 读此行会误以为我们已跑 NV-Embed-v2 复现(实际用 MiniLM-L6-v2 + cached OpenIE)。

**建议重写(保守版,最小改动)**:
> *"...a HippoRAG2-style proxy under the same-runner protocol (MiniLM-L6-v2 embedder + cached GPT-OpenIE graph, identical γ/δτ/sq configuration). An external reference anchor citing HippoRAG 2's published NV-Embed-v2 full-stack numbers (Table 3 / Appendix C Table 9, 1:1 verified) is provided for transparency. We separately report a strict same-runner `NV-Embed-v2` retest over the full multi-hop trio; those results address the weak-embedder concern, while the published HippoRAG2 cells remain external anchors rather than local reproductions."*

**落点确认**: main.tex §4.2 / line 107–115(现"reproduction" 用词重写);来源 = 本 packet(首次定稿,参考 `baseline_parity_matrix_v1.md` §4 Layer 3 gap analysis)。

---

## 3. 数字与证据锚(writer 不改这些数字,只做查证用)

> **铁律**: 所有进入 main.tex 的数字必须能指回以下 **anchor pins**;writer 若需要增加新数字必须先咨询 #4-EB,本 packet 下游禁止数字漂移。

### 3.1 Frozen MuSiQue N=1000(Table 1 已在位)

| 指标 | 值 | 文件 |
|---|---|---|
| HDMM R@2 / R@4 / R@5 / R@10 | 0.3030 / 0.3590 / **0.3760** / 0.4240 | `data/official_bench/musique/eval_gamma1.0_sq0.6_n1000.json:aggregate.hdmm_*` |
| PPR R@5 (α=0.85) | 0.1480 | 同上 `aggregate.ppr_*` |
| H2-proxy R@5 | 0.3180 | 同上 `aggregate.proxy_*` |
| Δ R@5 HDMM vs PPR | +0.2280 | parity matrix §1 row 1 |
| Δ R@5 HDMM vs H2-proxy | +0.0580 | parity matrix §1 row 1 |

### 3.2 bge-m3 fairness audit(§A.1.1 已在位)

| 指标 | 值 | 文件 |
|---|---|---|
| HDMM bge-m3 R@2 / R@4 / R@5 / R@10 | 0.3405 / 0.3967 / **0.4106** / 0.4584 | `data/official_bench/musique/eval_gamma1.0_sq0.6_n1000_bge_m3.json:aggregate.hdmm_*` |
| Δ R@5 HDMM vs PPR (bge-m3) | +0.2212 (frozen: +0.2280;漂移 -0.0068) | `nv_embed_fairness_audit_2026-04-22.md` §2 |
| Δ R@5 HDMM vs H2-proxy (bge-m3) | +0.0559 (frozen: +0.0580;漂移 -0.0021) | 同上 |
| 漂移窗 | 全部 ≤ ±0.007 | 同上 §4 |

### 3.3 HippoRAG 2 paper external anchor(12/12 1:1 verified)

| 指标 | 值(paper 报告) | 位置 |
|---|---|---|
| MuSiQue NV-Embed-v2 R@2 / R@5 | 52.7 / 69.7 | arXiv 2502.14802v2 Appendix C Table 9 page 17 |
| MuSiQue HippoRAG 2(Llama-3.3-70B)R@2 / R@5 | 56.1 / 74.7 | Table 3 page 7 + Table 9 page 17 |
| 验证 | 12/12 cells 1:1 verified | `docs/rebuttal/baseline_truth_audit_2026-04-23.md` §2 |

### 3.4 PropRAG K25(MuSiQue 多跳 QA 主场)

| 指标 | 值 | 文件 |
|---|---|---|
| PropRAG Contriever R@5 (no propositions 退化版) | 0.6122 | `data/ablation/proprag/musique_n1000_contriever_no_props.json:aggregate.proprag_metrics` |
| 相对 HDMM bge-m3 R@5(0.411) | +20.2 pt | parity matrix §1 row 6 |
| 设计前提 | HDMM m=0, v=1 inactive on multi-hop QA | main.tex §3.3 + Discussion 二机制分解 |

---

## 4. writer-2 PASS 检查清单(grep 规则)

writer-1 抄完 L1–L4 后,writer-2 用以下 grep 规则交叉验证:

```bash
# 1. 新文本自洽(必须全部 hit,且周围叙事无冲突)
rg -n 'postgt|loose.?GT|protocol' main.tex | head -80
rg -n 'bge.?m3|NV.?Embed.?v2|camera.?ready' main.tex | head -80
rg -n 'precision.?first|coverage.?first|same.?runner' main.tex | head -80
rg -n 'strict NV-Embed-v2.*retest.*deferred' main.tex

# 2. 数字 1:1 回指证据锚(每行必须能指回 §3 本 packet)
rg -n '0\.37(6|60)|0\.4106|0\.3180|0\.1480' main.tex
rg -n '\+22\.?8|\+5\.?8|\+22\.?1|\+5\.?6|\+20\.?2' main.tex
rg -n '52\.7|69\.7|56\.1|74\.7' main.tex

# 3. 不应该 hit 的 mislead 词(应清零)
rg -n 'we.*reproduce.*HippoRAG.*NV-Embed' main.tex  # 不应 hit
rg -n 'HDMM.*beat.*HippoRAG.*2.*paper' main.tex      # 不应 hit
```

**writer-2 PASS 决策**: 若 bash #1 全 hit、#2 全 hit 到正确 anchor、#3 全 0 hit,packet 吸收成功;任何一条 fail → 回滚并 ping #4-EB 仲裁。

---

## 5. 未来状态切换协议(工程师后续动作)

| 触发事件 | #4-EB 动作 | 时限 |
|---|---|---|
| cloud A100 go-signal 下达(方案 A/B/C 任一) | ① 更新 `nv_embed_retest_execution_memo_v1.md` §0 banner: HOLD → STARTED ② coords §3.2 落 `type: fair-retest-started` | ≤ 30 min |
| retest 成功完成 | ① 交出 `docs/rebuttal/musique/nv_embed_v2_fair_retest_audit_YYYY-MM-DD.md`(骨架 1:1 仿 `nv_embed_fairness_audit_2026-04-22.md`)② 更新 blockers.md §版本 II 文案里的 X.XXX / A.AAA / ΔΔ.Δ 占位符 ③ coords §3.2 落 `type: fair-retest-closed`(或 `fail`/`blocker`)④ ping #2a-PW 换 §A.1.1 commit → deliver 段落 | T+4h wall(按 Plan C 预估;Plan A 快 1h,Plan B 慢 1-2h) |
| retest 失败 / 阻塞 > 30 min | ① blockers.md 新增 entry 写资源 + 已尝试 + 阻塞原因 + 申请协助 ② 回到 §版本 III blocker wording ③ coords §3.2 落 `type: blocker-nv-embed` | ≤ 30 min 后 |
| camera-ready 前 2 weeks 仍无 go-signal | ① 主动 ping 用户 / #1-CS:是否仍 camera-ready 上 cloud retest ② 若 no → 版本 I 保持不动为 final | camera-ready deadline T-14 |

**默认状态**: HOLD(见 execution memo §0 banner);任何上述触发事件都将通过 coords §3.2 广播。

---

## 6. 给工程师2号(单一接收者)的交付动作清单

**本 packet 交付范围**(writer-1 动作):
1. 读本 packet §0 TL;DR + §2 L1/L2/L3/L4 四段 paste-ready 文案 + §4 grep 规则。
2. 不需要读三件套原文即可完成 main.tex 改动(三件套是备查,非必读)。
3. 抄完后交 writer-2 PASS(按 §4 grep 规则);writer-2 用同样 §4 规则即可判断。
4. 改动完成后在 coords §3.2 回一条 `type: k23-writer-absorbed`,cc #4-EB 与 #5-RR。

**本 packet 交付范围外**(writer-1 不要做):
- ❌ 不要手动重算 Δ R@5(已在 §3 数字表固化)
- ❌ 不要修改 §B.2 loose-GT 数字(protocol reference note §2.3 已说明 "§B.2 已在位")
- ❌ 不要触发 cloud retest(那是 #4-EB 在 go-signal 后的 job)
- ❌ 不要改 main.tex line 456–458 external anchor 区(已 12/12 1:1 verified)
- ❌ 不要把 "Δ ±0.007" 改成其他数(已 audit md 数字固化)

---

## 7. 版本

- **v1 (2026-04-24 09:00, 工程师1号 / #4-EB)**: 初版 — K23 三件套 + blocker commitment 四路文档的 single-entry overview;4 落点 paste-ready;3 数字证据锚 + 1 grep 规则;1 未来状态切换协议。**不改 main.tex。三件套原文为准,本 packet 是扫描目录。**
