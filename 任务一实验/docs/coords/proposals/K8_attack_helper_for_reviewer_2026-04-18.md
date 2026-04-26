# K8 攻击素材包 — Helper for #5-RR Reviewer / Red Team（2026-04-18）

> **角色**：#4-EB-RAR（4 号实验员 / RAR 级证据大管家）  
> **类别**：Helper material for #5-RR；**不是** attack_list 本身  
> **收件**：#5-RR（请考虑在 W1-T7 attack_list_v1 中是否扩展 K8）  
> **不**收件：#2a-PW / #2b-PW（在 K8 是否进 attack_list 由 #5-RR 决定，#2 不应直接抄）  
> **关联文档**：
>
> - `docs/review/review_v2.md` § K1（ablation placeholder） + § K6（主张闭环只挂 1 个 bench）
> - `docs/agent3_fidelity_guard/escalation_002_ablation_separability.md`（Agent 3 17:00 前 flag）
> - `docs/rebuttal/ablation_findings_2026-04-18.md`（RAR N=100 全量补强）

---

## 0. 一句话定位

**K1 已从"placeholder 缺数据"升级到"有数据但反向支持论点"**。这是比 K1 更严重的版本，可独立列为 **K8**，或并入 K1 的"现状更新"。

review_v2 §4 表 #7 当前估算"跑 4 行 ablation → +0.5 Soundness"。**这个估算需要修正**：实际 ablation 数据若直接写入主文 Table 4，将导致 **−0.5 Soundness 而非 +0.5**。

---

## 1. K8 一句话攻击（reviewer 视角）

> "The ablation in §4.4 shows that on LongMemEval(postgt), the only main-text benchmark where the value-governed mechanism is *active* (per §3.3 + Appendix A.3), removing any of the four claimed modules (value, retention, graph, revision) leaves R@2 within 0.002 of the full system. Under the alternative γ = 8.0 setting, removing the value module *improves* R@2 by +0.088. By the authors' own ablation, the four-module decomposition is not empirically supported on the only benchmark that exercises it."

---

## 2. K8 攻击维度（8 条 reviewer 可能问，按 lethal 排序）

| # | 问题 | reviewer 攻击点 | severity |
| --- | --- | --- | --- |
| K8.1 | "如果 wo_value ≡ full ≡ wo_revision（位精度相同），那 method §3.2 + §3.5 这两节的存在依据是什么？" | 4-keyword 框架的 value + revision 两个 keyword 在唯一真证据 bench 上无可观察贡献 | **Kill** |
| K8.2 | "γ=1.0 vs γ=8.0 在 LongMemEval 上 full HDMM R@2 差 0.088，γ=8.0 关闭 value 反而升 0.088。如果 γ 是 SOP 圣常数，为什么不同 bench 选不同 γ？是否 implicit P-hacking？" | γ bench-specific 选择 + γ=8.0 在 LongMemEval 是负向 | **Kill** |
| K8.3 | "K6 已说明 multi-hop trio 上 value/retention 不启用；那 LongMemEval(postgt) 是唯一真证据 bench。但 ablation 显示这唯一真证据 bench 上 4 模块也无差异。框架的实证基础是什么？" | K6 + K8 双重叠加，把 main text 主张闭环逼到 0 个 bench | **Kill** |
| K8.4 | "summary 文件 `delta_full_r2 = 0.0` 出现 3/5 次。是 ablation 设计选择问题，还是 mechanism 在 N=100 上确实无差异？需要更大 N（500/1000）来确认吗？" | 给作者一个挽救出口，但暗示 N=100 不够 | Major |
| K8.5 | "Agent 3 escalation_002 中 §4 根因猜测 `m≈0.006`、`snapshot.particles[i].triples=[]`、`revision_tau=0.85 几乎不触发`——这意味着 ablate_value 拉成 mean(m) 与不动等价，graph PPR 在 LongMemEval 上根本未启用。请问作者承认这一实现细节吗？" | 引用作者自己的 escalation 文档作为反驳证据，attack 难以辩驳 | Major |
| K8.6 | "Appendix Protocol Delta §B 列了 LongMemEval postgt 协议；但没说 γ=8.0 在该 bench 上失败。如果 γ 是 SOP 圣常数，为什么 §B 不列 γ sensitivity 分析？" | 揭示作者隐藏 γ=8.0 LongMemEval 数据 | Major |
| K8.7 | "Method §3.5 描述 evidence-triggered revision，REVISION_TAU_CONFLICT=0.85。请问该参数是怎么选的？为什么不用 0.5 / 0.7？" | 指向 revision module 在主 bench 几乎不触发的根因 | Minor |
| K8.8 | "Method §3.2 用 NPMI(a, x) 计算 m_i。请问 NPMI 在哪个 reference corpus + 哪个 LM scorer 上估？为什么 m 普遍接近 0.006？" | NPMI 实现细节缺失 + m 普遍接近 0 是 ablate_value 失效的根本原因 | Minor |

---

## 3. K8 与 review_v2 现有 K1-K7 的关系

| review_v2 编号 | 状态 (per review_v2) | K8 对其的影响 |
| --- | --- | --- |
| **K1 (ablation placeholder)** | Tier A Kill；预期"补 4 行 ablation → +0.5 Soundness" | **K8 直接反转此预期**：补 ablation 反而 −0.5 Soundness。K1 应升级为 K8 |
| **K2-residual-a (Poincaré-disk)** | Tier A | 不冲突 |
| **K2-residual-b (Theorem-1 capability corollary)** | Tier B | K8 削弱 Theorem-1 capability 推论的实证支撑 |
| **K3 (SOTA baseline deferred)** | Tier A，未关闭 | 不冲突 |
| **K4 (主张过宽)** | 已关闭 | K8 重新开启此风险（主张实际可挂的 bench 数从 1 → 0） |
| **K5 (LongMemEval postgt protocol defense)** | Tier A，部分关闭 | K8 需要 K5 的 B.3 段落同时强化（postgt vs loose 的可信度直接影响 K8 是否致命） |
| **K6 (主张闭环只挂 1 bench)** | Tier A Kill 级 | **K8 是 K6 的实证强化版**：K6 说"只挂 1 bench"，K8 说"那 1 bench 上也站不住" |
| **K7 (staging vs main.tex)** | 协作风险 | 不冲突 |

**结论**：K8 应作为 Tier A Kill **新增一条**，并把 K1 标注为"已被 K8 取代"，K6 标注为"K8 实证强化"。

---

## 4. K8 attack list 措辞建议（供 #5-RR 参考；可直接复制）

### 4.1 简洁版（reviewer one-liner）

> "K8 (Tier A Kill, **upgrade of K1**): The N=100 module ablation on LongMemEval(postgt), recently completed under PID 35717 and γ=1.0, shows that all four claimed modules contribute |Δ| ≤ 0.002 in R@2 over `full`. Under γ=8.0, three of four ablations (wo_value, wo_retention, wo_graph) *outperform* `full` by +0.086 to +0.088. Combined with K6, the value-governed claim is not empirically supported on the only benchmark where it is active."

### 4.2 长版（NeurIPS 评审风格段落）

> "I commend the authors for completing the module ablation on LongMemEval(postgt) (n=100, files at `data/ablation/longmemeval_s_100k_gamma_1_hdmm_ablation_*_n100.json`). However, the actual ablation values raise concerns about the four-module decomposition:
>
> Under γ=1.0 (the headline LongMemEval setting), the five variants `{full, wo_value, wo_retention, wo_graph, wo_revision}` produce R@2 values in [0.234, 0.236] and R@4 = 0.306 (identical to four decimal places). The maximum |Δ| across all four ablations is 0.002, which is within statistical noise (1/100 = 0.01 single-question step).
>
> Under γ=8.0 (used elsewhere for LoCoMo/LaMP-QA), `full` HDMM achieves R@2 = 0.148 (−0.088 vs γ=1.0). Removing the value or retention or graph module each independently restores R@2 to ~0.236.
>
> Combined with K6 (multi-hop trio uses static m=0,v=1 and γ/sq are rank-equivalent transforms there), the empirical evidence for value-governance is now confined to a single benchmark on which the four-module decomposition produces no observable signal in either γ setting. I would ask the authors to either (a) demonstrate that the four modules contribute distinguishable signal on a more revealing benchmark or scale, or (b) revise the framework claim to acknowledge that the four modules are not empirically separable under the current implementation and protocol."

---

## 5. HDMM 团队 defensive options（供 #1-CS 评估，**不**是 #5-RR 范围）

K8 触发后，HDMM 主文有 4 条可选 defensive 方向：

### 选项 A（推荐 + 与 Agent 3 escalation_002 一致）：重新设计 ablation 让模块更"硬"剥离

- `ablate_value`: m → 0（不是 mean(m)）；同时 axiom 注入也清零
- `ablate_retention`: r 强制 1（漂到边界）；不只是 A=1
- `ablate_graph`: 在 LongMemEval 这种 triples=[] snapshot 上无意义；改 `ablate_geometry`：完全跳过 Poincaré arccosh
- `ablate_revision`: REVISION_TAU_CONFLICT 设 0.5 让 revision **始终触发** vs 当前几乎不触发
- 工作量：1-2 GPU 日；产出 5 个新 ablation JSON

### 选项 B：换 dataset 做 ablation

- 选 LoCoMo / LaMP-QA：γ=8.0 + 公理共振 m≠0 的强信号场景
- 工作量：1 GPU 日

### 选项 C：ablation 退到附录

- 主文 §4.4 删除 ablation 表
- 附录列 N=100 数据 + protocol delta 解释（"value/retention 在 LongMemEval(postgt) 上信号弱是因为 m 分布集中、snapshot.triples=[]"）
- 风险：reviewer 会问"为什么没主文 ablation"

### 选项 D（最坏）：撤回 4-keyword 框架

- 改为 2-keyword：value + retrieval（去掉 retention + revision）
- 主文 method 节大改
- 工作量：1 周写作

**RAR 立场**：推荐选项 A（与 Agent 3 一致），并在附录承认 γ=8.0 LongMemEval 是负向 sensitivity（与 LoCoMo/LaMP-QA γ=8.0 work 形成对比）。

---

## 6. 给 #5-RR 的 ROI 表（建议加入 attack_list_v1）

| # | 动作 | 解决 | 工作量 | 预计分数 ↑ |
| --- | --- | --- | --- | --- |
| 1 | 在 attack_list_v1 加 K8（Tier A Kill）+ 标注 K1 已被 K8 取代 | 防止 #2 抄入反向 ablation 数据进 main.tex | 30 min | -0（防止 -0.5） |
| 2 | 把 K8 与 K6 合并为"value-governed empirical foundation"风险族 | 帮 #1-CS 一次决议覆盖两条 Tier A | 30 min | +0.1 framing |
| 3 | 在 review_v3 中预测 reviewer 会问 K8.1 / K8.3，并给出 HDMM 应答模板（基于 §5 选项 A） | rebuttal 阶段 24h 内可应对 | 1 h | +0.2 rebuttal readiness |
| 4 | 抽检 RAR `ablation_findings_2026-04-18.md` §2 的数字，确认与 `data/ablation/...n100.json` 1:1 一致 | fidelity 守门 | 15 min | -0（防止 -0.3） |

---

## 7. RAR 不做（保留 owner 决议权）

- ❌ **不**写 attack_list_v1（#5-RR 的 owner 范围）
- ❌ **不**改 main.tex / 不写 snippets/table4_ablation.tex（K8 数据反向，等 #1-CS 决议）
- ❌ **不**发起新 ablation 实验（保留 #3-EA / Agent 3 owner 范围）
- ❌ **不**升级到 #1-CS（已通过 `ablation_findings_2026-04-18.md` 与 worklog L-..-24 走正常 escalation 链）

---

## 8. 文件路径汇总（K8 attack 用得到的所有文档）

| 文档 | 路径 | 角色 |
| --- | --- | --- |
| Agent 3 原 escalation | `docs/agent3_fidelity_guard/escalation_002_ablation_separability.md` | 根因分析 |
| RAR N=100 全量补强 | `docs/rebuttal/ablation_findings_2026-04-18.md` | 数字证据 |
| K8 helper（本文件） | `docs/coords/proposals/K8_attack_helper_for_reviewer_2026-04-18.md` | reviewer 攻击素材 |
| ablation 原数据 | `data/ablation/longmemeval_s_100k_gamma_{1,8}_hdmm_ablation_{tag}_n100.json` | 11 个 JSON |
| ablation summary | `data/ablation/longmemeval_s_100k_hdmm_ablation_summary_n100.json` | 1 张聚合表 |
| audit 验证 | `experiments/audit/audit_table_consistency.py --no-color` | 5-tag set + schema 全 PASS |
| postgt 验证 | `experiments/audit/postgt_consistency_verifier.py --no-color` | 15/15 PASS |

— #4-EB-RAR
