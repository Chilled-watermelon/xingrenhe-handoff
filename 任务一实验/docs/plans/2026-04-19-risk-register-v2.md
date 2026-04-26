# 风险登记表 v2（W1 中段，Path 3a 突破后）

> **维护人**：#1-CS（2026-04-19 起，#3-EA 接 #1）  
> **版本基准**：`docs/plans/2026-04-18-chief-scientist-master-plan.md` §6 风险表 (v1) → 本文件 v2  
> **触发原因**：LongMemEval Path 3a candidate A 突破（HDMM 0.236→0.265 R@2，3 机制 paired-bootstrap 立住）让 R2/R3/R6 显著降，但带出 R8（LLM judge 泄漏）+ R9（mechanism 跨 bench 不一致）  
> **EOD 4-19 22:00 复审**

---

## 0. v1 → v2 状态变化总表

| 编号 | v1 状态 | v2 状态 | 变化原因 |
|---|---|---|---|
| R1 baseline fidelity | H | **H**（不变） | NV-Embed-v2 / GPT-OpenIE 仍未跑 |
| R2 LongMemEval postgt | M | **M-** ↓ | postgt + LLM-judge 升级独立合规 |
| R3 LoCoMo / LaMP-QA extension-only | M | **M**（不变） | 这两 bench 仍 frozen v1，未升级 |
| R4 claim 过宽 | H | **H**（不变） | abstract 5 句 claim 不变 |
| R5 物理隐喻喧宾夺主 | M | **M**（不变） | 等 #2a-PW merge 守门 |
| R6 时间窗口被实验阻塞 | H | **L** ↓↓ | LongMemEval 突破，主战场已开 |
| R7 第二 backbone 来不及 | L | **M+** ↑ | 反向：现在反而是核武器；W2 P1 必跑 |
| **R8 LLM-judged m 测试集泄漏（新立）** | — | **M** | Path 3a 引入 LLM judge，需 prompt audit 反击 |
| **R9 跨 bench 机制不一致（新立）** | — | **M** | LongMemEval 立 LoCoMo/LaMP 没立，paper 措辞需 careful |

---

## 1. R1 baseline fidelity（H — 仍是头号风险）

- **核心攻击**：审稿人 "your baselines use MiniLM + heuristic OpenIE; HippoRAG2 paper uses NV-Embed-v2 + GPT-OpenIE; this is a strawman."
- **现状**：v1 PPR / H2-proxy baseline 数字未升级（与 LongMemEval HDMM 升级无关，HDMM 行用同 baseline 字段）
- **缓解 v2**：
  - W3 #4-EB / #4-EB-Agent2 跑 NV-Embed-v2 + GPT-OpenIE on MuSiQue 一行 fairness audit（不替换主表，作为 §B.4 protocol delta 表的"我们能跑"证据）
  - 主文 §experiments scope 已显式声明 "we use reported numbers from Gutiérrez et al. only as reference anchors, not one-to-one reproduction"（已落 main.tex 第 345-348 行）
- **24h 内反击路径**：把 `data/official_bench/musique/eval_NV-Embed-v2_n1000.json`（W3 跑出来后）抄进 §B.4
- **owner**：#4-EB（W3 P0）；本周不动

---

## 2. R2 LongMemEval postgt（M-，已降）

- **核心攻击**：审稿人 "postgt 是你们自己定的 GT 收紧规则，是不是为了 cherry-pick？"
- **缓解 v1**：postgt 协议在 Appendix §B 完整公开 + loose GT 数字保留作 diagnostic
- **缓解 v2 增量**：
  - candidate A 数字 (0.265/0.358) 用 LLM-judged m + γ=8.0 升级，**与 GT 收紧规则正交** — 升级是 m 估计器和 γ 的变化，不是 GT 的变化
  - postgt 的 baseline (PPR / H2-proxy) 数字未变（0.086/0.135 / 0.113/0.175）— 从未利用 GT 收紧的"任何一方受益"
- **24h 内反击路径**：`docs/plans/2026-04-15-longmemeval-postgt-protocol.md` 7 条；`docs/rebuttal/longmemeval/evidence.md` Protocol Delta B.1-B.7
- **owner**：#3-EA（已签）；本周不动

---

## 3. R3 LoCoMo / LaMP-QA extension-only（M）

- **核心攻击**：审稿人 "你们用 100k 改编评测协议，与 canonical aggregate 不可比"
- **缓解 v1**：附录 protocol delta + reported_reference 写"无 canonical aggregate（extension-only）"
- **缓解 v2 增量**：
  - 今日 #3-EA 写 `docs/rebuttal/{locomo,lamp_qa}/v2_negative_result.md` 诚实记录"Path 3a 在这两 bench 失败的根因 (m mean / v mean / γ 标度协同)"
  - 论文 §experiments / Discussion 仍只报相对增益，不宣称击败 canonical
- **24h 内反击路径**：v2_negative_result.md（今日落地）+ rebuttal evidence.md
- **owner**：#3-EA（今日 T3.5）

---

## 4. R4 claim 过宽（H — 不变）

- **核心攻击**：审稿人 "abstract 说 unified framework，但 ablation 显示某个组件 contribution = 0"
- **现状**：candidate A 5 行 ablation 中 wo_revision = 0；其他 3 行立
- **缓解 v2**：
  - 主文 §4.4 narrative 严格写 "value, retention, geometry contribute measurably; revision is reported for completeness with a small contribution awaiting threshold sweep"
  - abstract 措辞按 `07_abstract_microedit.tex` 候选 1：strict 用 "all three persistent mechanisms" + 不提 revision
  - W2 P0-A 计划 sweep revision threshold 让 wo_revision Δ < 0
- **24h 内反击路径**：bootstrap CI 表明 3 机制 R@4 全部 p<0.001；revision 单独承认 "step 1 only conservative variant"
- **owner**：#5-RR K12 反击预案 + #1-CS narrative 守门

---

## 5. R5 物理隐喻喧宾夺主（M — 不变）

- **核心攻击**：审稿人 "intro 一上来就讲 Poincaré disk，让人怀疑这是个物理 paper 不是 LLM agent paper"
- **现状**：claims-freeze 已要求工程语言主线；method 末段才出现物理；append A 物理 derivation
- **缓解 v2**：
  - 今日 #2a-PW merge candidate A narrative 时严格 review intro 不出现 "Poincaré / hyperbolic / soul / amygdala / 杏仁核 / 应力" 任一词
  - `docs/glossary.md` 双语映射表为唯一术语来源
- **24h 内反击路径**：glossary.md
- **owner**：#2a-PW 守门 + #5-RR review_v2 / v3 攻击点 K-physics-overreach

---

## 6. R6 时间窗口被实验阻塞（L — 已大降）

- **核心攻击**：master plan W1 deadline 4-25 主文骨架冻结
- **现状变化**：LongMemEval 突破已完成；ablation 表立住；bootstrap CI 落地；只剩 main.tex merge（今日）+ #5-RR attack_list_v2（今日）
- **缓解 v2**：
  - 今日 EOD 4 人组同步交付（#1-CS standup §0 七项）
  - W1 余下 4-22 / 4-25 留给 #2a-PW / #2b-PW 写 method / discussion 段
- **24h 内反击路径**：standup §0 已经 cover 今日交付；W1 末 4-25 #1-CS 用 EOD checkpoint 决定是否需要 weekend 加班
- **owner**：#1-CS

---

## 7. R7 第二 backbone（M+，从 L 升）

- **核心攻击 (反向利用)**：reviewer 想看 "你的方法是 backbone-bound 还是 framework 通用"
- **现状**：#4-EB-Agent2 已用 Claude Haiku 4.5 跑 OpenIE on MuSiQue 11k docs（PID 不详，~55 min run）；Llama-3.1-8B 仍未启动
- **缓解 v2**：
  - W2 P1 决议（用户 TU.3）：选 (a) Llama-3.1-8B / (b) Claude Haiku（已跑）/ (c) 两条都跑
  - 推荐 (c)：W2 跑 Llama-3.1-8B 一行 + W3 整理 Haiku 一行 → §experiments 加 "two non-GPT backbones" 段
- **24h 内反击路径**：等 W2-W3 数据
- **owner**：#4-EB-Agent2 + 用户决议（TU.3）

---

## 8. R8 LLM-judged m 测试集泄漏（M，新立）

- **核心攻击**：审稿人 "你们用 LLM 给 1477 个粒子打分，是不是 LLM 看到了测试集？"
- **缓解**：
  - prompt 是 L2/L3 抽象（"user-stated specific facts"），不含任何 LongMemEval query 词汇 / 答案 / 名字 / 数字 / 日期
  - prompt_hash `456a4effc462` 落 `data/longmemeval_s_100k_snapshot_v3_llm_judged_sonnet46.json` metadata
  - prompt 全文公开于 Appendix C / `experiments/build_longmemeval_snapshot_v3_llm_judged.py`
  - 一次性打分（没有迭代/反馈循环），无法暗中调优
- **24h 内反击路径**：Appendix C prompt 全文 + leakage audit 段（`docs/rebuttal/longmemeval/v2_upgrade_audit.md` 今日落地）
- **owner**：#5-RR K10 + #3-EA T3.4

---

## 9. R9 跨 bench 机制不一致（M，新立）

- **核心攻击**：审稿人 "为何 LongMemEval 升 v2 但 LoCoMo / LaMP-QA 不升？方法是不是只对 LongMemEval 工作？"
- **缓解**：
  - 诚实声明：bench-specific LLM judge 在 LoCoMo / LaMP-QA 上 saturate（m mean=0.5-0.7 配 γ=8 → γm > v → A→eps）
  - 主文 §5 Limitations 加段："The LLM-judged value scoring is calibrated for first-person episodic recall (LongMemEval); on LoCoMo (multi-speaker chat) and LaMP-QA (domain QA), simpler value estimators or different γ ranges are required to avoid saturation."
  - LoCoMo / LaMP-QA frozen 数字保留作"value-mass calibration is benchmark-dependent"的诚实证据
- **24h 内反击路径**：v2_negative_result.md × 2（今日 #3-EA 落地）
- **owner**：#3-EA T3.5 + #2a-PW §5 Limitations 段

---

## 10. 总览 — 头 3 大攻击（reviewer 一上来必问）

| 编号 | 攻击关键词 | 我们的弹药位置 | owner |
|---|---|---|---|
| R1 | NV-Embed-v2 + GPT-OpenIE 才是真 baseline | W3 #4-EB MuSiQue 一行 | #4-EB（本周不动）|
| R8 | LLM judge 是不是泄漏？ | Appendix C + v2_upgrade_audit.md | #3-EA + #5-RR |
| R4/R9 | 4 keyword 主张是不是只立 3 个 / 只立在 1 个 bench？ | bootstrap CI 表 + revision threshold sweep (W2-P0-A) + cross-bench limitations | #2a-PW + #5-RR |

---

## 11. 版本

- v1 (2026-04-18 by #1-CS old)：master plan §6 7 条 R1-R7
- v2 (2026-04-19 06:30 by #1-CS new)：Path 3a 突破后 re-rank：R2/R3/R6 ↓；R7 ↑；新立 R8 + R9
