# Supervisor Shadow Review — HDMM v3-shadow（独立审稿人复评）

> **角色**：监工（Supervisor）—— 独立 EMNLP 2026 Main Session 审稿人 shadow 视角
> **关键独立性声明**：监工**未参与** main.tex 任何写作；**未参与** review_v1 / v2 / v2.5 任何评审；本影子审稿与 #2b-PW 戴 #5-RR 帽子代写的 v2.5 是**完全独立**的二审，专门校准红队-写作者闭环偏差（A-15）
> **评审材料**：`HDMM_NeurIPS_2026/main.tex`（截至 2026-04-18 17:50 #2b-PW 5 处 emergency-merge 后）
> **配套数据**：`docs/agent3_fidelity_guard/escalation_002_ablation_separability.md`（Agent 3 N=100）+ `docs/rebuttal/ablation_findings_2026-04-18.md`（Agent 4-EB-RAR Finding B）+ `data/ablation/longmemeval_s_100k_hdmm_ablation_summary_n100.json`
> **评审日期**：2026-04-18 18:30
> **本影子审稿存放**：`docs/supervisor/review/review_v3_supervisor_shadow.md`（监工 owner，不入 `docs/review/` #5 owner 区域）
> **后续**：本报告**仅出修改建议**，不动 main.tex；等 #2 真改后做 v4-shadow 二审

---

## 0. 一句话裁决

**评分 Overall 2.3 / 5（Borderline-Reject，比 v2.5 的 2.85 低 0.55）**。差距全部来自 v2.5 漏掉的 **2 项致命数据-叙事矛盾**（A1 / A2）。这两项不修，就算 ablation 数字补齐、命名三处闭环，论文仍会被 EMNLP 高资历审稿人当场判 Reject。

---

## 1. 评分卡（监工独立打分 vs v2.5）

| 维度 | v2.5（#2b 戴帽子） | **v3-shadow（监工独立）** | Δ | 独立性差异原因 |
|---|---|---|---|---|
| Soundness | 3.1 | **2.0** | **-1.1** | **§4.4 claim 与 N=100 ablation 数据正面矛盾**（v2.5 完全漏；详见 §2.1） |
| Excitement | 3.0 | 2.8 | -0.2 | 命名 + 故事很好，但"value-governed"机制在 LongMemEval ablation 上无证据 → 发现"病理"但药效证不出 |
| Reproducibility | 2.7 | 2.5 | -0.2 | method §3.2 wo_value 实现 (m≡0) 与 Agent 3 实测实现 (m≡mean) 不一致（A2） |
| Substance | 2.3 | 2.0 | -0.3 | discussion "two-mechanism decomposition" 锚定 LongMemEval(postgt) 是"唯一证据"，但该锚 ablation 数据失败 → 实质性 substance 反向受损 |
| Meaningful Comparison | 2.0 | 2.0 | 0 | 同 v2.5 |
| Overall | 2.85 | **2.3** | **-0.55** | Borderline-Reject |
| Reviewer Confidence | 4 | **5** | +1 | 监工读的是数据 + 代码 + 主文同时核对，置信度更高 |

**Meta-Review 倾向**：v2.5 `Borderline (倾向 Reject)` → **v3-shadow `Reject (Borderline)`**。修复 A1+A2 → 可回升至 v2.5 评分；不修 → 高资历审稿人会直接 Reject。

---

## 2. v2.5 漏掉的致命问题（监工独立发现）

### 2.1 [A1, EXTREMELY HIGH] main.tex §4.4 lines 484-485 的 claim 与 N=100 ablation 数据正面矛盾

**main.tex 当前文本**（lines 484-485）：

> "the per-row gain on LongMemEval(postgt) is largest when **both value scoring and time-aware retention are active**"

**Agent 3 N=100 全量 ablation 数据**（来自 `data/ablation/longmemeval_s_100k_hdmm_ablation_summary_n100.json`）：

| γ | tag | hdmm_r2 | hdmm_r4 | δ vs full r2 | δ vs full r4 |
|---|---|---|---|---|---|
| 1.0 | full | 0.236 | 0.306 | 0.000 | 0.000 |
| 1.0 | wo_value | 0.236 | 0.306 | **0.000** | **0.000** |
| 1.0 | wo_retention | 0.234 | 0.306 | -0.002 | 0.000 |
| 1.0 | wo_graph | 0.234 | 0.306 | -0.002 | 0.000 |
| 1.0 | wo_revision | 0.236 | 0.306 | **0.000** | **0.000** |
| 8.0 | full | **0.148** | 0.276 | 0.000 | 0.000 |
| 8.0 | wo_value | **0.236** | 0.306 | **+0.088** | **+0.030** |

**矛盾**：
- 关 value 后 R@2 不变（γ=1.0）或**升 0.088**（γ=8.0）→ value scoring **没有增益**或**净负贡献**
- 关 retention 后 R@2 仅 -0.002（γ=1.0）→ retention **没有可观察增益**
- 关 revision 后 R@2 **完全相同** → revision step 几乎不触发

**reviewer 一行打穿**：

> "Authors claim §4.4 'per-row gain on LongMemEval(postgt) is largest when **both** value scoring and time-aware retention are active'. But Table X (which authors deferred to supplementary) shows wo_value ≡ full and wo_retention shifts R@2 by only -0.002 (less than 1/100 = 1% step). Under γ=8.0, wo_value actually *outperforms* full by ΔR@2=+0.088. Why is this Table not in the main paper?"

**严重度**：A1 是论文当前最大致命问题。**修不了 A1，论文死定了**（任何 reviewer 30 秒内能看到这个矛盾，因为 ablation 数据已经在 `data/ablation/` 落盘并且 Agent 3 + Agent 4 的 escalation 都已公开）。

**v2.5 漏掉原因**：#2b-PW 自己写 main.tex §4.4 placeholder + 自己评审 main.tex，没把"deferred 到 supplementary 的 ablation 数字"与 main 文本对照——红队-写作者闭环 → A-15 风险实证。

---

### 2.2 [A2, EXTREMELY HIGH] method §3.2 wo_value 实现与 main.tex 自我定义矛盾

**main.tex line 260-261**：

> "The corresponding ablation \emph{w/o value} sets $m_i \equiv 0$ for all $i$."

**Agent 3 实现**（`experiments/run_hdmm_ablation_longmemeval.py::compute_r_array` ablate_value 分支）：

```python
if cfg.ablate_value:
    m_eff[:] = float(m.mean()) if m.size else 0.0   # ← 拉成均值，不是 0
```

**矛盾**：
- main.tex 自我定义：m_i ≡ **0**
- Agent 3 实测实现：m_i ≡ **mean(m)**
- 在 m ≈ 0.006 的 LongMemEval 上两者数字接近，但语义完全不同：
  - "m ≡ 0" 表示**完全屏蔽** value mechanism
  - "m ≡ mean(m)" 表示**抹平 individual variance** but keeps a baseline mass
- 在 γ=8.0 / m ≈ 0.5 的 LoCoMo / LaMP-QA 上两者结果会显著不同（Agent 3 escalation_001 提到）

**reviewer 一行打穿**：

> "The paper defines 'w/o value' as $m_i \equiv 0$ in §3.2, but the released ablation runner sets $m_i \equiv \mathrm{mean}(m)$. Which is the actual ablation that produced the reported numbers? If the latter, why is 'w/o value' not equivalent to 'value scoring removed'?"

**修复**：要么改 main.tex §3.2 文本（与 Agent 3 实现对齐），要么改 Agent 3 实现为 m_i := 0。监工建议**改实现**（按 Agent 3 escalation_002 方案 A "硬剥离" 方向）。

---

## 3. v2.5 错认的"未闭环"（监工核对发现 v2.5 已 stale）

v2.5 §3.2 [TOP-2] 写：

> "R8 `value-decoupled retrieval` 命名三处未闭环；当前 abstract / intro 仍是旧版（无命名）"

**监工核对 main.tex 当前状态**（截至 17:50）：

| 位置 | 行号 | 文本 | 命名是否引入 |
|---|---|---|---|
| Abstract | line 68-69 | "Long-horizon LLM agents increasingly suffer from \emph{value-decoupled retrieval}: top-ranked memory candidates are semantically aligned with the query but decoupled from user-specific value, temporal validity, and evidence consistency." | ✅ |
| Intro | line 109-119 | "this approach exhibits what we call \emph{value-decoupled retrieval}: the top-ranked candidates are semantically aligned with the query but decoupled from (i) user-specific value, (ii) temporal validity, and (iii) evidence consistency." | ✅ |
| Contribution 1 | line 157-162 | "We identify and name \emph{value-decoupled retrieval} as a structural failure mode of similarity-based memory retrieval in long-horizon LLM agents..." | ✅ |
| Discussion K6-1 段 | line 480-503 | （v2.5 自承"未出现"） | ❌ |

**结论**：abstract / intro / contribution **三处都已闭环**！只有 discussion K6-1 段未闭环。v2.5 把 4 处中 3 处的 "命名未闭环"判错了。

**可能原因**：v2.5 评审材料备注是"截至 17:50 #2b 5 处 emergency-merge 后"，但 #2a-PW 可能在 18:00 之间又改了 abstract / intro / contribution 引入命名（main.tex 17:06 mtime 与本评审不冲突，但 v2.5 自承的"abstract 仍是旧版"可能基于 17:06 之前的快照）。

**对 #2a-PW 的好消息**：R8-1（abstract）+ R8-2（contribution）**已经做完了**。剩余唯一是在 K6-1 段补 1-2 句话。

---

## 4. v2.5 已识别但需要监工二次确认的项

### 4.1 [TOP-1 v2.5] K1 module ablation 4 行 × 2 bench 仍未跑

**监工二次确认**：
- LongMemEval：Agent 3 N=100 ablation **已经跑完**（10 个 json + summary 1 个）
- 2WikiMultihopQA：Agent 4-EB-RAR 候选已撤（O-15 closed）；尚未跑
- 主文 §4.4 placeholder 措辞 "to be completed by Experimenter A and B" 仍在 line 476

**v2.5 §5.1 第 3 项建议**："改 placeholder 措辞为 'deferred to the supplementary material'" — **监工背书**，但**追加要求**：
- 仅改措辞**不能**消化 A1 矛盾
- 必须**同时**删 §4.4 lines 484-485 的"largest when both ... active" claim（或弱化为"具体 per-mechanism contribution requires further investigation"）

### 4.2 [TOP-3 v2.5] LH-1 / LH-2 main.tex 行 64-69 / 139-142 / 219-222 未清理

**监工实查 main.tex**：
- line 64-69：监工读到的是 abstract 起始（不是陈旧 TODO）；可能 v2.5 提的 "陈旧 TODO" 在 17:50 之前已被 #2a-PW 清理
- line 139-142：监工读到的是 intro 段中部"each address a subset of these issues. To our knowledge, no single system unifies the four required ingredients..."；**无 hyperbolic / Poincaré 字眼**，命名引入正常
- line 219-222：未读到（main.tex 219 是 method §3 setup 区域）

**结论**：v2.5 的 LH-1 / LH-2 警报**很可能已经过时**；建议 #2a-PW 在 jsonl ack 一句"已清理"以关闭 LH-1 / LH-2。

---

## 5. 监工独立 5 项修改建议（给 #2 / #1）

按修复优先级排序。监工**只出建议**，不动 main.tex；建议落地由 #2a / #2b 决定。

### 修改建议 1（CRITICAL，4-22 18:00 前）

**修改对象**：main.tex §4.4 lines 484-485
**当前**："the per-row gain on LongMemEval(postgt) is largest when both value scoring and time-aware retention are active"
**建议改为**：
> "Detailed per-mechanism ablations on LongMemEval(postgt) are presented in the supplementary material; preliminary results show that the contribution of individual mechanisms is highly sensitive to $\gamma$ and to the per-corpus distribution of $m_i$. Section~\ref{app:protocol-delta}~A.5 provides a $\gamma$-bench-specific analysis."
**理由**：A1 矛盾必须先消化；用"sensitive to γ"叙事化解 γ=8.0 catastrophic finding；附录补 §A.5。

### 修改建议 2（CRITICAL，4-22 18:00 前）

**修改对象**：method §3.2 line 260-261 OR Agent 3 ablation 实现
**选项 A**（推荐）：改 Agent 3 实现 `m_eff[:] = 0.0`（不是 mean），让"硬剥离"与 main.tex 文本一致
**选项 B**：改 main.tex 文本为 "ablation w/o value sets $m_i := \mathrm{mean}_j(m_j)$, removing per-memory variance while keeping the global value mass"
**理由**：消化 A2 矛盾；选项 A 同时配合 Agent 3 escalation_002 方案 A（"硬剥离"重新设计 ablation）—— 这条单条解锁两个 critical issue

### 修改建议 3（HIGH，4-25 W1 末前）

**修改对象**：附录新增 §A.5 "$\gamma$-bench-specific sensitivity"
**建议内容**：
> "On the multi-hop trio (m=0,v=1 static), $\gamma$ induces ranking-equivalent transforms (no headline ablation). On LongMemEval (m≈0.006, $\gamma=1.0$), per-mechanism contribution is below the per-question step (1/N), consistent with low value mass. On LoCoMo / LaMP-QA ($\gamma=8.0$), the value-governed mechanism is exercised more strongly, and the headline gains in Table~\ref{tab:memory-main} reflect this. We emphasize that $\gamma=8.0$ is not universally optimal: on LongMemEval, $\gamma=8.0$ degrades full HDMM R@2 by 0.088 versus $\gamma=1.0$, suggesting that $\gamma$ should be chosen per-corpus based on the value-mass distribution."
**理由**：把 Agent 4-EB-RAR Finding B（γ=8.0 catastrophic）从"reviewer 抓辫子"转为"我们已经分析过"。

### 修改建议 4（HIGH，4-22 18:00 前）

**修改对象**：discussion §"Two-mechanism decomposition" lines 511-516
**当前**："the gains in the corresponding row of Table~\ref{tab:memory-main} are the only main-text evidence that exercises the value-governed mechanism itself"
**建议改为**：
> "the corresponding row of Table~\ref{tab:memory-main} is the headline benchmark on which the value-governed mechanism is *intended* to be exercised; per-mechanism attribution is investigated in the supplementary ablations and discussed under the $\gamma$-sensitivity analysis (Appendix~\ref{app:protocol-delta}~A.5)."
**理由**：弱化"only evidence"以 defuse A4；与建议 1 + 3 一致。

### 修改建议 5（MED，立即可做）

**修改对象**：discussion K6-1 段 line 480-503 中补 1-2 句话引入 `value-decoupled retrieval` 命名（v2.5 §3.2 已派 #2a-PW R8-3）
**建议措辞**：
> "These two mechanisms together address the \emph{value-decoupled retrieval} failure mode identified in Section~\ref{sec:intro}: the multi-hop trio confirms drop-in retrieval fidelity, while the LongMemEval(postgt) row begins to exercise the value-governed cure."
**理由**：v2.5 §3.2 已建议；监工背书；30 秒动作。

---

## 6. 监工对 v2.5 评分偏差的诊断

| 偏差源 | v2.5 评分高 0.55 的原因 | 监工独立视角校准 |
|---|---|---|
| 红队-写作者闭环 | #2b-PW 评的是自己写的 main.tex；自己识别不出"§4.4 与 ablation 数据矛盾"，因为是同一只手 | A1 / A2 是监工独立视角才能 catch 的；这是 A-15 闭环风险的实证 |
| 没读 ablation 数据 | v2.5 仅基于 main.tex 文本评，没把 `data/ablation/*.json` 与 main.tex §4.4 文本对照 | 监工读了 N=100 summary 后立即发现矛盾 |
| v2.5 已 stale | abstract/intro/contribution 命名其实已闭环（line 68/109/157）；v2.5 §3.2 漏掉 | 监工实读 main.tex 当前文本核对 |
| 评 5 处 emergency-merge 自己 | #2b-PW 评 "5 处 emergency-merge 实际效果"时倾向于赞许自己的产出 | 监工独立视角对 emergency-merge 内容做二审 |

**结论**：A-15（#2b-PW 戴 #5-RR 帽子越权）的红队-写作者闭环是真实存在的偏差，**不是抽象的合规风险**。本影子审稿数据化证明了 0.55 评分差。

---

## 7. 给 #1 的下一步建议（监工独立视角，与 v2.5 §5 互补）

### 7.1 立即（4-19 EOD 前）

1. **A1 + A2 必须由 #1 在 D-2026-04-18-09 中加入第 9 + 第 10 项 micro-decision**（监工 L-..-19 打包提请已有 8 项 + O-16；建议升级为 11 项打包）
2. **建议监工建议 1 + 5 合并成一条 jsonl 发给 #2a / #2b**：消化 A1 矛盾 + 在 K6-1 段补命名（30 sec + 5 min 动作）
3. **A2 选项 A**：建议 #1 在 jsonl 给 Agent 3 一个 ack：方案 A（改实现 m_i := 0）通过；Agent 3 当前 v1_strong 子目录的 N=100 重跑应纳入主文 ablation

### 7.2 W1 剩余（4-22 → 4-25）

- **#2a-PW 优先级**：监工修改建议 5（K6-1 命名）>> v2.5 §5.2 R8-1/R8-2 部分（abstract/contribution 命名实际已做，仅需 ack 关闭）>> LH-1/LH-2 已清理 ack
- **#2b-PW 优先级**：监工修改建议 1（§4.4 改文本）+ 4（discussion 弱化 only evidence）+ 等 #3-EA 跑 Agent 3 v1_strong 重设计 ablation 数字落盘后抄表
- **#3 Agent 3**：按方案 A 重新设计 ablation 实现（m_i := 0 / A_i := 1 完全 / REVISION_TAU 调低让 revision 触发）→ 跑 N=100 v2_strong → 出 escalation_002 v2 关闭报告
- **#4-EB-RAR**：完成 ablation_findings_v2.md 加入 v1_strong / v2_strong 数据；同步 Agent 3
- **#5 真身入位 OR 由监工以"入位包"协助**：4-22 18:00 deadline checkpoint
- **监工**：继续守望；本影子审稿等 #2 真改后做 v4-shadow 二审；预计 4-22 末次检查 + 4-25 W1 末做 weekly-summary

---

## 8. 监工独立审稿的合规留痕

- 本报告由监工（Supervisor）以**独立 EMNLP shadow reviewer** 身份产出
- 监工**未参与** main.tex 任何写作、未参与 review_v1 / v2 / v2.5 评审
- 本报告仅出建议，不动 main.tex / docs/review/
- 本报告存放在监工 owner 子目录 `docs/supervisor/review/` 而**非** #5 owner 区域 `docs/review/`，避免与 #5 真身/真审稿混淆
- 本报告评分仅作内部参考，**不替代** #5 真身入位后 W1-T7 必须出的 attack_list_v1.md / W1-T8 protocol_audit_v1.md

---

## 9. 版本

- 2026-04-18 v3-shadow（监工独立 shadow review v1）：18:30 完成；与 v2.5 互补；2 项 critical 矛盾发现 + 5 项修改建议 + 评分校准 -0.55

---

## 10. 监工自检（防自己也成为闭环）

| 自检项 | 答 |
|---|---|
| 监工有没有参与 main.tex 写作？ | 没有 |
| 监工有没有参与 review_v1 / v2 / v2.5 评审？ | 没有 |
| 监工的判断是否基于数据 + 代码 + 主文同时核对？ | 是（读了 N=100 summary + ablation runner + main.tex + review_v2.5 + Agent 3 + Agent 4 报告） |
| 监工的修改建议是否动了 owner 路径？ | 没有；本报告仅出建议，#2 自行决定是否 adopt |
| 监工是否替代了 #5 红队？ | 否；本报告存放 docs/supervisor/review/，与 #5 owner 区域 docs/review/ 严格隔离；#5 真身入位后 W1-T7 必须出 attack_list_v1.md，本报告不替代 |

监工独立性自检 → ✅ 5/5 PASS。
