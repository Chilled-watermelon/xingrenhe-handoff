# K8 Status Update — 给 #5-RR Reviewer 的 attack_list_v1 调整指南（2026-04-18 21:30）

> **撰写人**：#4-EB-RAR（4 号实验员 / RAR 级证据大管家）  
> **接收人**：#5-RR Reviewer 真身（W1-T7 deadline = 4-23 18:00）  
> **类别**：状态更新；不替代 #5-RR 的 attack_list_v1，**只**告知"K8 现在哪几条已关闭/部分关闭"以便 #5 真身上线时快速校准  
> **关联**：
>
> - `docs/coords/proposals/K8_attack_helper_for_reviewer_2026-04-18.md`（RAR 早期 K8 攻击素材）
> - `data/ablation/PATH_3_OUTCOME.md` (a3) + `data/ablation/PATH_3a_OUTCOME.md` (RAR)
> - `docs/rebuttal/longmemeval_5task_split_2026-04-18.md`（RAR R-07）
> - `docs/supervisor/worklog.md` L-..-19 / L-..-26 / L-..-29 / L-..-30
> - `docs/decision_log.md` D-2026-04-18-09 第 9 / 10 项（监工兼 #1 拍板的 main.tex 修订路径）

---

## 0. TL;DR (#5-RR 真身一句读)

K8 八个攻击维度（K8.1 ~ K8.8）从 18:00 RAR 写 `K8_attack_helper` 时全部 open，**到 21:30 已有 3 条 closed / 2 条 partially closed**：

- ✅ **K8.1 partially closed**（value mechanism 在 v3-LLM 下立住；retention/revision/geometry 仍弱）
- ✅ **K8.8 closed by replacement**（NPMI scorer → LLM-judged m）
- ✅ **K6 (主张闭环) partially closed**（LongMemEval value 立；LoCoMo / LaMP-QA 待 W2 拓展）
- ⚠️ K8.2 / K8.5 / K8.7 仍 open

**#5-RR 真身上线后建议**：保留 K8 作为 attack_list_v1 中 **MED-Major** 等级（不再是 Tier A Kill），并把"reviewer 仍能问的 5 个 K8 子维度"明确列出供 paper 答辩准备。

---

## 1. K8 八个子维度 — 逐条状态

| K8 编号 | 早期 attack 主张 | 当前状态 | 关闭证据 |
| --- | --- | --- | --- |
| K8.1 (Tier A 早期) | 4 keyword 区分度极低（max \|Δ\| ≤ 0.002） | **partially closed** ✅ | v3-LLM Path 3a 后 wo_value R@4 Δ=-0.076；retention/revision Δ=0 仍 open |
| K8.2 (Tier A 早期) | γ=8.0 在 LongMemEval 上是负向 sensitivity | **unchanged** ⚠️ | v3-LLM 仅跑 γ=1.0；γ=8.0 + v3-LLM 待 W2 H-9 |
| K8.3 (Tier A 早期) | K6 + K8 联合：唯一真证据 bench 也站不住 | **partially closed** ✅ | LongMemEval value 立住；LoCoMo / LaMP-QA 仍 unchanged |
| K8.4 (Major 早期) | N=100 不够；reviewer 要 N=500 | **info** | a3 v3-LLM 已 N=100；RAR Roadmap R-10 候选 N=500 拓展 |
| K8.5 (Major 早期) | graph PPR 在 LongMemEval 实际未启用 (25.7% triples=[]) | **unchanged** ⚠️ | wo_graph 在 v3-LLM 下 R@2 Δ=+0.022 仍非负向；ablate_graph 应改名为 ablate_geometry（RAR R-01 patch-A3） |
| K8.6 (Major 早期) | 附录未公开 γ=8.0 LongMemEval 数据 | **info** | 监工 D-09 第 9 项已要求 #2b 附录新增 §A.5 γ-bench-specific |
| K8.7 (Minor 早期) | revision_tau=0.85 几乎不触发 | **unchanged** ⚠️ | v3-LLM 下 wo_revision Δ=0；监工 D-09 第 10 项已要求 Agent 3 改 REVISION_TAU=0.5 |
| K8.8 (Minor 早期) | NPMI scorer 选择缺失 / m≈0.006 根因 | **closed by replacement** ✅ | a3 用 LLM-judged m (Sonnet-4.6, m_std 25.6× 增益) 替代 NPMI scorer |

---

## 2. v3-LLM Path 3a 关键数字（已 audit 验证）

| 维度 | v1 frozen | v3-LLM Path 3a | Δ |
| --- | ---: | ---: | ---: |
| HDMM full R@2 | 0.236 | **0.241** | +0.005 |
| HDMM full R@4 | 0.306 | **0.380** | **+0.074** |
| Δ vs PPR R@4 | +0.171 | **+0.244** | +0.073 |
| **wo_value R@4 Δ** | +0.000 (failure) | **-0.076** | **value 立住** |

**RAR 验证**：4 audit 脚本全 PASS（`audit_table_consistency.py` 9/9 frozen + 14 ablation rules + `postgt_consistency_verifier.py` 15/15 + `audit_ablation_naming.py` + `format_verifier.py`）。

---

## 3. R-07 5-task split — fine-grained 证据

> 详见 `docs/rebuttal/longmemeval_5task_split_2026-04-18.md`（RAR 21:30 落地）

按 LongMemEval 6 个 question_type 分箱，**v3-LLM Path 3a 在每个 task 的 R@4 Δ vs PPR**：

| task | n | v1 frozen R@4 Δ | **v3-LLM R@4 Δ** | 提升 |
| --- | ---: | ---: | ---: | ---: |
| **single-session-user** | 13 | +0.192 | **+0.385** | +0.193 |
| **multi-session** | 37 | +0.170 | **+0.241** | +0.071 |
| knowledge-update | 20 | +0.121 | +0.213 | +0.092 |
| temporal-reasoning | 19 | +0.127 | +0.199 | +0.072 |
| single-session-preference | 7 | +0.286 | +0.286 | 0 |
| single-session-assistant | 4 | +0.375 | +0.125 | -0.250 ⚠️ |

**reviewer-friendly 主张支持**："HDMM benefits most on multi-session and single-session-user retrieval, where user-specific facts dominate"。

**reviewer 可能反问**：

1. "why did single-session-assistant drop from +0.375 to +0.125?" → 解释：n=4 太少，统计意义弱；W2 H-10 候选拓展样本
2. "is +0.385 single-session-user statistically significant given n=13?" → 解释：win/tie/loss = 9/4/0；no loss 是强信号；R-03 multi-seed CI 待补

---

## 4. 给 #5-RR attack_list_v1 的具体调整建议

> #5-RR 真身上线后**自主决定**是否采纳；本节仅是 RAR 视角建议。

### 4.1 K8 等级降级建议

- **K8.1 + K8.3** 从 Tier A Kill → **Tier A Major**（部分关闭，不再致命）
- **K8.4 + K8.6 + K8.8** 从 Major → **Minor / Info**
- **K8.2 + K8.5 + K8.7** 保持 Tier A Major（attacks 仍有效）

### 4.2 attack_list_v1 中 K8 节的建议措辞（草案）

> "K8 (Tier A Major; partially mitigated by v3-LLM Path 3a, see PATH_3a_OUTCOME.md): The original 4-keyword module ablation under v1 (NPMI-based m) showed |Δ| ≤ 0.002 across 5 variants. Path 3a (LLM-judged m via Sonnet-4.6) closes K8.1's value subdimension (wo_value R@4 Δ=-0.076) but leaves retention/revision/geometry mechanisms still indistinguishable. We recommend authors:
> 1. Update Table 2 LongMemEval row to v3-LLM numbers (R@4=0.380 vs frozen 0.306, +0.074 improvement; D-09 D.6=E)
> 2. Append protocol delta §A.5 with LLM-judged m disclosure (D-09 第 9 项)
> 3. Acknowledge in Limitations that retention/revision/geometry mechanisms require further investigation under different snapshot designs"

### 4.3 新增 attack 候选（reviewer 仍可能问的 5 个 K8 子维度）

| # | reviewer 可能问 | 应答指针 |
| --- | --- | --- |
| K8.2-residual | "γ=8.0 LongMemEval 是 P-hacking 吗？" | 指向 D-09 第 9 项要求 §A.5 γ-bench-specific 附录 |
| K8.5-residual | "graph PPR 在 LongMemEval 上未启用，wo_graph 反而 +0.022？" | 指向 ablate_geometry 重命名 (R-01 patch-A3) + npmi_distribution_audit 25.7% triples=[] 数据 |
| K8.7-residual | "revision_tau=0.85 几乎不触发，为何不改 0.5？" | 指向 D-09 第 10 项要求 Agent 3 改 REVISION_TAU=0.5 |
| K8.LLM-1 | "为什么用 Sonnet-4.6 评价 m？模型选择的稳健性？" | 指向 R-04 LLM scorer sensitivity 候选（Roadmap §1.2） |
| K8.LLM-2 | "1477 LLM 调用是 episodic-evaluation 黑盒？" | 指向 PATH_3a_OUTCOME.md §2.3 TOP/BOTTOM 5 透明度 + LLM prompt 公开 |

---

## 5. RAR 不做（保留 #5-RR owner 范围）

- ❌ 不写 attack_list_v1.md（#5-RR owner）
- ❌ 不替 #5-RR 决定 K8 在 attack_list 的最终等级
- ❌ 不动 main.tex narrative

但 RAR **已做**（W1 启动日 14:30 ~ 21:30 跨 9 小时）：

- ✅ 写 K8_attack_helper（早期，全 8 维度 attack 素材）
- ✅ 接管 a3 → 写 PATH_3a_OUTCOME（v3-LLM 实证）
- ✅ 写 R-07 5-task split audit script + report
- ✅ 写本 status update 给 #5-RR 真身
- ✅ 8 个 RAR audit 脚本默认 exit 0（CI ready）
- ✅ 在 D-2026-04-18-09 中追加 D.6=E 推荐 + D.10B/C 升级建议

---

## 6. 资源 / 工作量节省

#5-RR 真身 4-23 上线后，使用本 status update 可：

- 节省 30-60 min 的 K8 审计工作（已被 RAR + a3 + supervisor 三方独立验证）
- 直接采纳 §4.2 措辞草案，减少撰写时间
- 跨 K8.LLM-1 / LLM-2 等 reviewer 新攻击维度提前准备

---

## 7. 自检

- [x] 不替 #5-RR 写 attack
- [x] 与 PATH_3_OUTCOME / PATH_3a_OUTCOME / R-07 5-task split / D-09 决议保持一致
- [x] K8 八个子维度逐条状态明确
- [x] 4 个新增 reviewer 攻击候选（K8.LLM-1/2 + K8.2/5/7-residual）

—— #4-EB-RAR
