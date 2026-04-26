# main.tex Review Final — 2026-04-19 by #5-RR

> **状态**：✅ **FINAL — 6/6 PASS / 0 FAIL** (4 grep audit + 2 抽检全过)
> **独立性**：4 grep audit 由 #5-RR 在 T2.11-eod-final tag (13:16) 后**实际跑**，未抄 #2a-PW 报告
> **配套**：`docs/review/attack_list_v2.md`（35 条 K1-K35）+ `docs/review/protocol_audit_v2.md`（14 项 audit）+ `docs/review/rebuttal_pack_path3a_v2.md`（K10/K11/K14 三段 rebuttal）

---

## 0. 触发 commits（4 个）

- `v20260419_1249-T2.7-compile-verified` (12:49) — main.tex `latexmk` PASS
- `v20260419_1312-T2.9-lampqa-revert` (13:12) — D-15 LaMP-QA 0.442/0.498 → 0.324/0.484
- `v20260419_1314-T2.10-mem0-preempt` (13:14) — K25 preempt 段入位（最后一次实质 main.tex 改动）
- `v20260419_1316-T2.11-eod-final` (13:16) — #2a-PW 正式下班签字

## 1. 4 grep audit 结果（独立跑）

| Audit | Expected | Actual | Status |
|---|---|---|---|
| **A** `0.265.*0.358\|0.358.*0.265` ≥2 hit | ≥2 | **4 hits**（line 155 intro / 459 Table 2 / 545 §4.4 / 1253 Appendix） | ✅ **PASS** |
| **B** `0.241\|0.380` 仅 §A.5.2 sensitivity | 仅 line 1001-1002 | **2 hits**（line 1001-1002 §A.5.2） | ✅ **PASS** |
| **C** `0.236.*0.306` + `0.442\|0.498\|GLM-Flash\|+0.241` 0 hit | 0 | **0 hit + 0 hit** | ✅ **PASS** |
| **D** abstract (80-100) + intro (130-180) jargon 0 hit；其他位置仅 % comment / Related Work hyperbolic 段 / Appendix `app:geometry` | abstract 0 / intro 0 | abstract **0** ✅ / intro **0** ✅ / 其他 hits 全部在 line 14 (% comment) / 224-228 (Related Work `\paragraph{Hyperbolic embeddings.}` 引 nickel2017poincare) / 730+ (Appendix `app:geometry`) | ✅ **PASS** |

## 2. 抽检结果

- **abstract (line 67-100) 5 句 + 数字 + 三机制 narrative**：✅ **PASS**（5 句 gap→problem→method→evaluate→results + footnote 6 implication；含 `0.265` (line 89) + `value scoring, time-aware retention, and geometry-aware retrieval` 三机制 measurably 句 (line 90-91)）
- **§4.4 narrative (line 509-531) wo_revision 承认**：✅ **PASS**（含 `default conflict threshold τ_conflict=0.5` (line 527-528) + `we leave a larger sweep over revision triggers to future work` (line 529-530) + `report this row for completeness rather than suppress it` (line 530-531) + `paired-bootstrap p<0.001 on R@4 in all three cases (B=10000)` (line 518) 统计 disclosure）

## 3. 综合判定

- main.tex 状态：✅ **READY-FOR-W2-INTERNAL-REVIEW**
- **12 reviewer 攻击面 EOD 反击到位率：12/12** ✅（K10 LLM-judge-leakage / K11 γ-cherry-pick / K12 wo_revision / K13 N=100-noise / K14 single-bench / K17 γ-baseline-mismatch / K22 GT-0.30-threshold / K24 §3.5-vs-§4.4 / K25 SOTA-baseline (Mem0 preempt) / K1 multi-hop-inactive / K3 postgt-vs-loose / K23 H2-proxy-strawman defensive disclosure；K23 W3 NV-Embed full 反击 deferred 但 main.tex Appendix A.1/A.2 已 defensive disclosure 不属 EOD 阻塞）

## 4. 给 #1-CS EOD checkpoint 的输入

- **0 FAIL** → 不加 blockers.md 红牌；不 page #1-CS
- **全 6/6 PASS** → main.tex 可锁定为 **v1.0-EOD-2026-04-19**；周一开盘可直接 enter W2
- 已在 `docs/coords/README.md §3.2` 加 type:closure-final 握手日志（13:18）
- 监工合规留痕：v3-shadow / v4-shadow 18:35 / 21:30 报告 "T2.4 未完成" 是误判（实际 12:37 commit `v20260419_1237-T2.4-ablation-table`）；本 final 段以最新 RELEASE_NOTES 为准

---

## 5. 历史归档（早前轮次产出，已被本 §0-§4 final 段取代）

- **2026-04-19 13:00 v2.0 [PENDING T2.9]**：T5.4 准备段 + pre-T2.9 baseline 实测（6/7 PASS / 1 FAIL audit 5）+ 误判更正
- **2026-04-19 13:13 v2.0 [FINAL]**：T2.9 后 7/7 PASS（5 audit + 2 抽检；无 K25 preempt + abstract 三机制句）
- **2026-04-19 13:18 v2.1 [FINAL after T2.10+T2.11]**（本版）：4 commits / 4 grep audit / 2 抽检 / 12 攻击面反击到位率 / READY-FOR-W2-INTERNAL-REVIEW

## 6. 版本

- **2026-04-19 v2.1 [FINAL]** by #5-RR (13:18)：响应 #1-CS T2.11-eod-final tag (13:16) + 用户最新 trigger；4 grep audit 独立实测全 PASS / 2 抽检全 PASS / 12 reviewer 攻击面 EOD 反击 12/12 到位 / main.tex READY-FOR-W2-INTERNAL-REVIEW
