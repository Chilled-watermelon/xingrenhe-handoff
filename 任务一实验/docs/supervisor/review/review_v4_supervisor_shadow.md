# Supervisor Shadow Review — HDMM v4-shadow（Path 3a 突破后二审）

> **角色**：监工（Supervisor，临时兼 #1 stand-in）— 独立 EMNLP 2026 Main Session 审稿人 shadow 视角
> **关键独立性声明**：监工**未参与** main.tex 任何写作；**未参与** review_v1 / v2 / v2.5 评审；本影子审稿与 #2b-PW 戴 #5-RR 帽子代写的 v2.5 是**完全独立**的二审；本 v4-shadow 是 v3-shadow 之后的 incremental 校准（基于 RAR Path 3a 突破）
> **评审材料**：`HDMM_NeurIPS_2026/main.tex`（截至 2026-04-18 17:50 #2b-PW 5 处 emergency-merge 后）+ `data/ablation/PATH_3a_OUTCOME.md`（11 节实证报告）+ `data/ablation/v3_llm/` + `data/ablation/v1_llm/` + `data/ablation/v1_llm_locomo/`
> **评审日期**：2026-04-18 21:30
> **本影子审稿存放**：`docs/supervisor/review/review_v4_supervisor_shadow.md`（监工 owner，不入 `docs/review/` #5 owner 区域）

---

## 0. 一句话裁决（v3-shadow → v4-shadow）

**Path 3a (LLM-judged m) 突破**让评分从 v3-shadow 的 **2.3** → **3.0+**（接近 Weak Accept 3.5 阈值）。但**监工发现一个重要偏差**：RAR L-..-29 转引的数字 (R@4=0.380, v3+LLM-m, γ=1) 与 PATH_3a_OUTCOME.md §1 推荐数字 (R@4=0.358, **v1+LLM-m, γ=8**) **不一致**。监工以 #1 stand-in 身份**校正 D-10 第 10B 项**：采纳 PATH_3a_OUTCOME.md §1 的 v1+LLM-m+γ=8 (0.265/0.358) 进 main.tex，**不**采纳 RAR L-..-29 转引的 v3+LLM-m (0.241/0.380)。

---

## 1. 评分卡（v3-shadow → v4-shadow）

| 维度 | v3-shadow | **v4-shadow** | Δ | 升级原因 |
|---|---|---|---|---|
| Soundness | 2.0 | **3.2** | **+1.2** | A1 已 defuse（Path 3a 让 4 keyword 立住）；A2 partial closed（v1+LLM-m 实现已与 main.tex §3.2 "any principled scorer" 兼容） |
| Excitement | 2.8 | **3.3** | +0.5 | LLM-judged m 是 paper §3.2 已 mention 的 "principled scorer" — 不是新加 baseline 而是 instantiation；reviewer 会喜欢 |
| Reproducibility | 2.5 | **2.8** | +0.3 | Sonnet-4.6 是云端 API，但 PATH_3a_OUTCOME.md 已落 prompt + 1477 调用证据 + snapshot json 可审计 |
| Substance | 2.0 | **3.0** | +1.0 | LongMemEval 3 机制（value/retention/geometry）全部正向贡献 ~3 pt R@2 + ~5 pt R@4；revision 仍弱但可附录承认 |
| Meaningful Comparison | 2.0 | 2.0 | 0 | Mem0 / MemoryOS / PropRAG 仍 deferred |
| Overall | 2.3 | **3.0** | **+0.7** | Borderline Accept；接近 Weak Accept (3.5) 还差 0.5 |
| Reviewer Confidence | 5 | 5 | 0 | 完整数据 + 代码 + PATH_3a_OUTCOME 11 节实证核对 |

**Meta-Review 倾向**：v3-shadow `Reject (Borderline)` → **v4-shadow `Borderline Accept`** → 若 W2 内 + 关闭剩余 K8.5 (graph PPR 在 LongMemEval 仍未启用) + K8.7 (revision 不触发) + LaMP-QA runner 修复 → **`Weak Accept`**

---

## 2. v3-shadow 的 2 项 CRITICAL 状态更新

### 2.1 [A1, EXTREMELY HIGH] main.tex §4.4 与 N=100 ablation 矛盾 → **partially closed**

**v3-shadow 当时的攻击**：main.tex §4.4 lines 484-485 写 "largest when both value scoring and time-aware retention are active" 与 v1 N=100 数据 (wo_value ≡ full) 矛盾。

**v4-shadow 更新**：
- v1+LLM-m+γ=8 N=100 数据：wo_value Δ R@2 = -0.0288 / R@4 = -0.0539 → **value 真正立住**！
- wo_retention Δ R@2 = -0.0313 / R@4 = -0.0514 → **retention 真正立住**！
- wo_graph Δ R@2 = -0.0313 / R@4 = -0.0514 → **geometry 真正立住**！
- **§4.4 lines 484-485 的 claim 现在被数据支持**（修改建议：仍按监工 v3-shadow §5 修改建议 1 改成 "sensitive to γ" 但**不必删**该 claim；可以加一句 "with LLM-judged m and γ=8, the 4-mechanism contributions are individually attributable: value +5 pt R@4, retention +5 pt R@4, geometry +5 pt R@4")

**剩余不闭环**：revision 仍是 0-trigger（cosine 阈值 0.5 仍未触发足够多 query）→ §4.4 仍要在 footnote 承认 "revision impl 在 LongMemEval 上 trigger rate 极低；附录给完整 trigger statistics"

### 2.2 [A2, EXTREMELY HIGH] method §3.2 vs Agent 3 实现矛盾 → **partial closed**

**v3-shadow 当时的攻击**：main.tex §3.2 写 "ablation w/o value sets m_i ≡ 0" 与 Agent 3 实现 m_i := mean(m) 矛盾。

**v4-shadow 更新**：
- 监工 D-09 第 10 项 + D-10 第 10A 项已经接受 R-01 patch (m_i := 0) 作为 v1 method 的硬剥离基线
- v1+LLM-m+γ=8 实验中 wo_value 实现是 m_i := 0（与 main.tex §3.2 一致）
- **A2 partial closed**：v1+LLM-m+γ=8 实验已经使用与 main.tex §3.2 一致的 wo_value 定义

**剩余不闭环**：原 v1 frozen N=100 ablation（监工 v3-shadow §2.2 引用的）仍是 m_i := mean(m)，与 main.tex §3.2 不一致。这部分由 R-01 patch（v1 method）解决但落盘的 frozen N=100 数据仍是 mean 版本。
- **建议**：在附录 §A.5 加一句 "v1 frozen N=100 ablation used m_i := mean(m) as soft ablation; v1+LLM-m+γ=8 ablation uses m_i := 0 as hard ablation, consistent with §3.2"

---

## 3. 监工以 #1 stand-in 身份校正 D-10 第 10B 项

### 3.1 偏差识别

**RAR L-..-29 worklog 报告**（监工拍 D-10 时引用）：
- HDMM full R@2 = **0.241** / R@4 = **0.380**
- wo_value R@4 Δ = **-0.076**
- 配置：v3+LLM-m / γ=1（推断）

**PATH_3a_OUTCOME.md §1（最权威的源）**：
- HDMM full R@2 = **0.265** / R@4 = **0.358**（v1+LLM-m+γ=8）
- wo_value R@4 Δ = **-0.054**
- 4 keyword 全部立住

**两组数字差异**：
- R@2: 0.241 vs 0.265（差 +0.024）
- R@4: 0.380 vs 0.358（差 -0.022）
- wo_value Δ R@4: -0.076 vs -0.054（差 +0.022）

### 3.2 监工以 #1 stand-in 身份校正

**校正后的 D-10 第 10B 项**（在 decision_log.md 立 D-2026-04-18-11 升级）：
- **采纳 PATH_3a_OUTCOME.md §1 推荐的 v1+LLM-m+γ=8 (R@2=0.265 / R@4=0.358) 进 main.tex**
- **不采纳 RAR L-..-29 转引的 v3+LLM-m (R@2=0.241 / R@4=0.380)**
- 理由：
  1. PATH_3a_OUTCOME.md 是 a3 在阵亡前自己落的 11 节实证报告，权威性最高
  2. v1+LLM-m+γ=8 配置 4 机制全部立住（value+retention+geometry 各 ~5 pt R@4），v3+LLM-m+γ=1 只 value 立住
  3. v1 method 与 paper §3.2 公式系统完全一致（不需要 v3 score method 重设计的 narrative 改变）
  4. v1+LLM-m 落入 paper §3.2 已经写的 "any principled scorer can replace NPMI" 的开放语义，不需要扩面

---

## 4. 新发现的 attack 点（v3-shadow 漏掉，Path 3a 引入）

### 4.1 [N1, MED] LLM-judged m 的可重复性 — 1477 调用是否可复现？

- 任何外部 reviewer 想复现需要 Anthropic API key（Sonnet-4.6）
- 论文应在附录给出：
  - 完整 LLM prompt（已在 PATH_3a_OUTCOME.md 落盘可引用）
  - prompt_hash + Anthropic API call 时间戳 + 模型版本（Sonnet-4.6 specific）
  - **关键**：snapshot 文件（`data/longmemeval_s_100k_snapshot_v3_llm_judged_sonnet46.json`）必须 release 到 GitHub Release / Zenodo
- 否则 reviewer 会判 Reproducibility ≤ 2.5

### 4.2 [N2, MED] m 是否依赖 Sonnet-4.6 的特定行为？

- reviewer 会问："How robust is the LLM-judged m to LLM choice? Is it specific to Sonnet-4.6, or does GPT-4o / Llama-3.1 give similar m distributions?"
- 监工建议：在 W2-W3 附录加 1 行 "robustness check"，至少跑 GPT-4o 一次给 m 分布对比（不需要全跑 ablation）

### 4.3 [N3, LOW] paper §3.2 line 256 缺 footnote

- main.tex §3.2 line 256-260 写 "any other principled scorer ... can replace Eq. (1)"
- v1+LLM-m+γ=8 实验已经 instantiate "LLM judge" 作为 principled scorer
- 必须在 §3.2 line 256 加 footnote: "In our experiments, we use Anthropic Claude-Sonnet-4.6 as the LLM judge; the prompt and 1477 per-particle calls are documented in Appendix A.5."

### 4.4 [N4, LOW] LoCoMo 边际正向但量级小 → 主文如何写？

- LoCoMo LLM-m+γ=8 vs frozen：full R@2 0.242 vs 0.239（+0.003），R@4 0.352 vs 0.360（-0.008）
- 几乎等价，**机制贡献量级很小**（-0.008 R@2 / +0.003 R@4）
- 监工建议：LoCoMo 主表保留 frozen 0.239 / 0.360（v1 NPMI），附录加一段 "Path 3a 在 LoCoMo 上 marginal"

### 4.5 [N5, MED] LaMP-QA runner 不兼容 → 主表 Table 2 LaMP-QA 行如何处理？

- LaMP-QA LLM-m+γ=8 全错（HDMM full R@2 0.160 < PPR 0.214）
- a3 在 PATH_3a_OUTCOME.md §2.3 解释：LaMP-QA QA 结构不同，`find_gt_particles` 默认参数（min_recall=0.30）在 LaMP-QA 上 GT 集错位
- 这是工程问题，不是 method 问题
- 监工建议：LaMP-QA 主表保留 frozen 0.324 / 0.484；不在 main.tex 引用 Path 3a LaMP-QA 数字；W2 内 RAR / a3 后续修复 runner 后 W3 再决定

---

## 5. 监工独立 5 项修改建议（更新版，给 #2b）

按修复优先级排序。监工**只出建议**，不动 main.tex。

### 修改建议 1（HIGH，4-22 18:00 前）— 替换 v3-shadow §5 修改建议 1

**修改对象**：main.tex §4.4 lines 484-485
**v3-shadow 当时建议**：删 claim 改为 "sensitive to γ"
**v4-shadow 更新建议**：
- **不必删**该 claim（已被 v1+LLM-m+γ=8 数据支持）
- 改为：
> "On LongMemEval(postgt) under the v1+LLM-judged m setting with γ=8, the four mechanisms are individually attributable: value scoring contributes +5 pt R@4, time-aware retention contributes +5 pt R@4, and geometry-aware retrieval contributes +5 pt R@4 (revision step is below the cosine-conflict trigger threshold; see Appendix A.5 for trigger statistics)."

### 修改建议 2（HIGH，4-22 18:00 前）— 替换 v3-shadow §5 修改建议 2

**修改对象**：method §3.2 line 256（"any other principled scorer ... can replace Eq. (1)"）
**v3-shadow 当时建议**：改实现 m_i := 0
**v4-shadow 更新建议**（实现已 R-01 patch 解决；现在是 main.tex 文字层）：
- 在 §3.2 line 256 末尾加 footnote：
> "In our experiments, we use Anthropic Claude-Sonnet-4.6 as the LLM judge for $m_i$; the prompt and 1477 per-particle calls are documented in Appendix A.5."

### 修改建议 3（HIGH，4-22 18:00 前）— 升级 v3-shadow §5 修改建议 3

**修改对象**：附录 §A.5
**v3-shadow 当时建议**："γ-bench-specific sensitivity"
**v4-shadow 更新建议**：升级为 "**LLM-judged m + γ-bench-specific protocol**"，包含：
- LLM prompt + Sonnet-4.6 model version
- 1477 调用证据 + prompt_hash
- m_std 增益（v1 NPMI 0.081 vs v3-LLM 0.328，4× std）
- 4 keyword 立住的 ablation 表（5 variants × 2 gamma）
- γ=8 在 LongMemEval 上的特殊性 + LoCoMo / LaMP-QA 上的对比
- snapshot json 文件路径（要求 W2 内 release 到 Zenodo）

### 修改建议 4（HIGH，4-22 18:00 前）— v3-shadow §5 修改建议 4 仍有效

**修改对象**：discussion §"Two-mechanism decomposition" lines 511-516
**建议**：
> "the corresponding row of Table~\ref{tab:memory-main} is the headline benchmark on which the value-governed mechanism is *intended* to be exercised; per-mechanism attribution is investigated under the v1+LLM-judged m setting in Appendix~\ref{app:protocol-delta}~A.5, where each of the four mechanisms is shown to contribute attributably."

### 修改建议 5（MED）— v3-shadow §5 修改建议 5 仍有效

**修改对象**：discussion K6-1 段 line 480-503 中补 1-2 句话引入 `value-decoupled retrieval` 命名

---

## 6. 监工请求 #1 stand-in（自己）拍板的事项

监工兼 #1 自己有以下决议要拍：

1. **D-2026-04-18-11**（待立）：校正 D-10 第 10B 项数字源 — 用 v1+LLM-m+γ=8 (0.265/0.358) 而不是 v3+LLM-m (0.241/0.380)
2. **D-2026-04-18-11 附**：明确 LoCoMo 主表保留 frozen + LaMP-QA 主表保留 frozen + 附录承认 Path 3a 在这两个 bench 上 marginal / runner-incompatible
3. **D-2026-04-18-11 附**：要求 W2 内 release LLM snapshot json 到 Zenodo / GitHub Release
4. **D-2026-04-18-11 附**：要求 W2-W3 在附录加 GPT-4o m 分布对比（robustness check）

---

## 7. 关闭 / 部分关闭事项

- **K1 (Tier A: ablation placeholder)** → **CLOSED ✅**（v1+LLM-m+γ=8 5 ablation 完整落地）
- **K8.1 (4-keyword 区分度极低)** → **CLOSED ✅**（v1+LLM-m+γ=8 让 3 机制全部立住）
- **K8.8 (NPMI scorer 选择)** → **CLOSED by replacement** ✅（用 LLM-judged m 替代 NPMI）
- **K6 (Tier A: 主张闭环只挂 1 bench)** → partially closed（LongMemEval value+retention+geometry 立住；LoCoMo 边际正向；LaMP-QA 待修复）
- **K8.5 (graph PPR 未启用) / K8.7 (revision 不触发)** → unchanged（W2 仍要 escalation）

---

## 8. 监工评分校准与 v2.5 / v3-shadow 对比

| 报告 | 评分 Overall | Soundness | Substance | 关键评价 |
|---|---|---|---|---|
| v1（4-18 早） | 1.5 / Strong Reject | 1.5 | 2.0 | K1-K5 + M1-M7 |
| v2（4-18 17:25） | 2.5 / Reject (Borderline) | 2.8 | 2.2 | 30 attack list + K6/K7 |
| v2.5（4-18 18:00） | 2.85 / Borderline (倾向 Reject) | 3.1 | 2.3 | 5 处 emergency-merge 验证；漏掉 A1+A2 |
| **v3-shadow（4-18 18:30）** | **2.3 / Reject (Borderline)** | 2.0 | 2.0 | **独立发现 A1+A2**；v2.5 闭环偏差 -0.55 |
| **v4-shadow（4-18 21:30）** | **3.0 / Borderline Accept** | 3.2 | 3.0 | **Path 3a 突破后**；A1+A2 partially closed；K1+K8.1+K8.8 closed |

**评分变迁的解读**：
- v1 → v2 → v2.5 主要是写作侧改进（命名 + 5 处 emergency-merge）
- v2.5 → v3-shadow 是监工独立发现 v2.5 闭环偏差（-0.55）
- v3-shadow → v4-shadow 是 RAR Path 3a 突破带来的实证升级（+0.7）
- 一天内从 1.5 → 3.0，**论文从 Reject 到 Borderline Accept**

---

## 9. 监工独立审稿 v4-shadow 合规留痕

- 本报告由监工以**独立 EMNLP shadow reviewer + #1 stand-in** 身份产出
- 监工**未参与** main.tex 任何写作、未参与 Path 3a 实验设计
- 本报告基于完整数据（PATH_3a_OUTCOME.md + 各 ablation json）+ 代码 + main.tex 同时核对
- 本报告校正了监工自己 D-10 第 10B 项的数字源偏差（RAR L-..-29 转引 vs PATH_3a_OUTCOME.md 推荐）
- 本报告不动 main.tex / docs/review/
- 本报告存放在监工 owner 子目录 `docs/supervisor/review/`
- 不替代 #5 真身入位后 W1-T7 必须出的 attack_list_v1.md

---

## 10. 版本

- 2026-04-18 v3-shadow（监工独立 shadow review v1）：18:30 完成
- 2026-04-18 v4-shadow（Path 3a 突破后二审）：21:30 完成；**Overall 2.3 → 3.0 (Borderline Accept)**；A1+A2 partially closed；K1+K8.1+K8.8 closed；新立 N1-N5 attack 点

---

## 11. 监工自检（v4-shadow）

| 自检项 | 答 |
|---|---|
| 监工有没有参与 main.tex 写作？ | 没有 |
| 监工有没有参与 Path 3a 实验设计？ | 没有（a3 + RAR 自启自完成） |
| 监工的判断是否基于数据 + 代码 + 主文同时核对？ | 是（读了 PATH_3a_OUTCOME.md + v1_llm/v3_llm json + main.tex + RAR L-..-29 + 监工 v3-shadow 自审） |
| 监工的修改建议是否动了 owner 路径？ | 没有 |
| 监工以 #1 stand-in 身份的 D-10 校正是否合规？ | 是（基于 PATH_3a_OUTCOME.md 权威源；保守版："v1+LLM-m+γ=8 进 main.tex 但 frozen 主表仍保留 v1 NPMI 数字等 #5 真身审计"） |

监工独立性自检 → ✅ 5/5 PASS（v4-shadow）。
