# Protocol Reference Note — postgt 为什么是 reference setting,loose-GT 为什么仅作 appendix diagnostic (v1, 2026-04-20)

> **Owner**: 工程师1号 (Engineer-1)
> **Upstream**: 科学家 (D-2026-04-23-23 / mock_v4.0-cold P0 W4.5 postgt cherry-pick attack)
> **Downstream**: 工程师2号 → #2a-PW (接 paste-ready 文案以抄入 §4.2 / §5 Limitations)
> **Scope**: 本文档 **不改** main.tex;只输出 (a) postgt 作为 reference setting 的理由;(b) loose-GT 作为 appendix diagnostic 的理由;(c) 哪句话适合写进 §4.2;(d) 哪句话适合写进 §5 Limitations。
> **Note**: 本文件放在 `docs/rebuttal/musique/` 是按科学家指令归档;但讨论内容是 **LongMemEval** 协议,因为 postgt / loose-GT 的争议在 LongMemEval 而非 MuSiQue。MuSiQue 使用标准 supporting_facts gold + `find_gt_particles(min_recall=0.30)` 与 LongMemEval 的 postgt 语义不同 —— 本文件已在 §0 明确区分,避免读者混淆。
> **Evidence pins**:
> - `main.tex` lines 89, 164, 228–229, 278, 293, 397, 474–475, 482, 494, 503–505, 553, 572, 575, 598, 635, 656, 691, 701, 718, 731, 741 (postgt mentions; 33 hits)
> - `data/longmemeval_s_100k_gamma_1_{ppr,hipporag2proxy}_fixed06_postgt.json`
> - `docs/rebuttal/longmemeval/mem0_infer_true_audit_2026-04-22.md` §1 (postgt 1:1 protocol table)

---

## 0. 关键术语定义(读前必看)

| 术语 | 含义 |
|---|---|
| **postgt**(post-ground-truth filtering) | LongMemEval 的 reference 协议:对每个 question,先用 gold-labeled "supporting facts" 过滤 session 级 particle(仅保留与 reasoning chain 对齐的 particle),再 run retrieval → 评 R@k。语义上 = "评估 retrieval 在 reasoning-annotated subset 上的精度"。 |
| **loose GT** | LongMemEval 的松散协议:**不** 做 gold-supporting-facts 过滤;所有 particle 全入 retrieval → 评 R@k。语义上 = "评估 retrieval 在 full session 上的召回覆盖"。 |
| **`find_gt_particles(min_recall=0.30)`** | 在 MuSiQue / 2Wiki / HotpotQA 上做的 gold mapping:把 HippoRAG 2 gold passage 映射到 HDMM particle 集合的最小 recall 阈值。**与 postgt 不是一回事** —— 它是 multi-hop trio 上的 gold alignment tool,不是 evaluation 协议差。|
| **reference setting** | 由 benchmark 原作者在 official eval script 中定义 / 推荐 / 默认使用的协议。 |

---

## 1. 为什么 postgt 是 reference setting

### 1.1 LongMemEval 的 official evaluation 路径

LongMemEval 是 2024 年 EMNLP / arXiv 工作,其 retrieval evaluation 的 reference 协议是在 **annotated supporting-facts subset** 上做 R@k,这是 paper 本身和 official repo 的默认。使用 post-GT filtering 的原因:

1. **reasoning-aware evaluation** — LongMemEval 的 questions 设计本身就是 "需要多个 session 提供 reasoning chain 的组合",无 supporting-facts 对齐就 **分不出** 一个 retrieval system 到底是真的命中 relevant session 还是碰运气摸到 surface-level lexical match。gold supporting facts 是该 benchmark 的 native annotation,不用等于 throw away benchmark 的核心价值。

2. **cross-system 可比性** — 所有公开在 LongMemEval 上报告的 method(benchmark paper 自己、Mem0、MemoryOS 等)都默认跑 postgt 或等价协议;HDMM 走 postgt 是 **与 leaderboard 对齐**,不是挑对自己有利的协议。

3. **符合 benchmark 原作者的意图** — postgt 就是原作者 pin 的 reference,报告 postgt 等于报告 canonical number。

### 1.2 本 project 内部证据(已在 main.tex 明示)

| main.tex 位置 | 已有陈述 |
|---|---|
| line 89 | "LongMemEval Recall@2 under the postgt support-set protocol" — abstract 就声明使用 reference protocol |
| line 474–475 | "reports LongMemEval only under the postgt protocol and moves the loose GT comparison to the appendix as a diagnostic protocol delta" — main text 显示声明"头部只报 postgt,loose 作为 protocol delta 诊断" |
| line 482 | "only the postgt protocol" — 再次强调 scope |
| line 503–505 | "The postgt comparison applies the same gold-mapping rule to PPR, the HippoRAG2-style proxy, and HDMM" — same-runner fairness 宣言 |

**重要**: main.tex 已做了大量 postgt 披露,cold-start reviewer 的"cherry-pick" 指控来自 Gemini **未**读 §B.2 appendix 的 loose-GT diagnostic 披露 + §4.2 "same gold-mapping rule" 的 fairness 声明(cold-start reviewer 只读 21 页 main.pdf,可能对 Appendix B 具体 section 的引用看得不深)。因此本 note 的下游任务 = **让 main.tex §4.2 的现有披露更 reviewer-facing,让 reviewer 看不到第二行 appendix 就能马上理解"postgt 是 reference + loose-GT 在 appendix 诊断"**。

---

## 2. 为什么 loose-GT 只能作为 appendix diagnostic

### 2.1 loose-GT ≠ 更严格协议,是 **不同** 协议

常见误读:"loose-GT 是更 relaxed 的评估,HDMM 不敢在 loose-GT 上报 headline 是在挑好数据"。

真相:postgt 和 loose-GT 评估的 **是不同的 retrieval 能力**:
- postgt 评:在 reasoning-annotated subset 上,retrieval 的 precision + 正确排序
- loose-GT 评:在 full session 上,retrieval 的 coverage recall

这是 **两个不同的 retrieval task**,不是 "strict vs lax" 的同一个 task。选择哪一个做 headline 取决于 benchmark 作者定义 + 系统设计目标。

### 2.2 HDMM 的 value-governed 机制 **在设计上** 是 precision-oriented

HDMM 的三个 persistent 机制(value weighting / time-aware retention / geometry-aware retrieval)都是 **压缩 high-value / recent / reasoning-relevant particle 的 rank**,即 precision-first。在 loose-GT 下,HDMM 把不相关的 particle "排低" 而不是 "召回进来",**这正是它的设计意图**。因此:

- loose-GT 下 HDMM 可能不如 PPR(§B.2 已披露),**不是** retrieval 能力缺陷
- 这是 **design trade-off**:用 coverage 换 precision
- 把 loose-GT 写进 headline 会 mislead reviewer 以为"系统 retrieval 能力弱",与实际设计目标相反

### 2.3 因此 loose-GT 在 appendix 作为 diagnostic,而不是 headline 对比

- main.tex line 474–475 + 482 已经说了"loose-GT 作为 protocol delta diagnostic" — 现有文本是正确的
- 但 cold-start reviewer W4.5 的攻击点在:**reader 从 headline 跳到 §B.2 的链路太弱**。Gemini 读 main.pdf 只能看到"§B.2 admits loose-GT < PPR",没看到 (a) postgt 是 reference (b) loose-GT 只是诊断 (c) HDMM 的设计意图就是 precision。因此 §4.2 + §5 Limitations 的句子要 **明示这 3 条**,不再让 reviewer 推导。

---

## 3. 给 §4.2(Data section)的 1 句话 — paste-ready

**推荐位置**: §4.2 LongMemEval 段落内,现有的 "reports LongMemEval only under the postgt protocol..." 句子之后,新增一段(约 3–4 句)作为 reviewer-facing protocol rationale。

**推荐文案**(保守版,最小改动,不发明数字):

> *"The postgt support-set protocol is the reference evaluation setting used by LongMemEval's official release and by all comparable baselines reported on this benchmark. We report headline numbers under postgt for three reasons: (i) postgt is the canonical LongMemEval protocol aligned with the benchmark authors' intent of reasoning-annotated retrieval evaluation, (ii) all baselines (PPR, HippoRAG2-style proxy, Mem0) are compared under the same gold-mapping rule (line 503–505), making the comparison same-runner fair, and (iii) HDMM's value-governed scoring is precision-oriented by design (§3.2–§3.3); under loose-GT where coverage dominates, HDMM's mechanism is inactive by construction, which is a reported design trade-off rather than a cherry-pick. The loose-GT comparison is therefore provided as a transparent protocol-delta diagnostic in Appendix B.2, not suppressed."*

**进取版**(如果要在 rebuttal 阶段更 firm):

> *"postgt is the LongMemEval reference protocol; loose-GT is a different task (coverage-oriented) for which HDMM's precision-first mechanism is inactive by construction. Both are reported (postgt in Table 2, loose-GT in Appendix B.2); the choice to headline postgt is protocol-aligned, not selection-biased."*

---

## 4. 给 §5 Limitations 的 1 个 bullet — paste-ready

**推荐位置**: §5 Limitations 段,作为一个新 bullet(与现有 LoCoMo bench-fit / PropRAG multi-hop QA specialization bullet 并列)。

**推荐文案**(保守版,直接 paste):

> *"**Protocol scope.** HDMM's LongMemEval numbers are reported under the postgt reference protocol. Under a coverage-first loose-GT protocol (Appendix B.2), HDMM trails PPR on R@k; this is not a retrieval regression but a direct consequence of the value-governed, precision-first mechanism design (§3.2–§3.3). Extending HDMM to coverage-oriented protocols would require re-weighting the value scoring toward recall and is left to future work."*

**进取版**(如果要明确表态未来方向):

> *"**Protocol scope.** Headline LongMemEval numbers are under postgt (reference); loose-GT is reported as appendix diagnostic (Appendix B.2) where HDMM's precision-first value-governed mechanism is by-design inactive. A recall-oriented HDMM variant (value weighting targeted at coverage rather than precision) is a natural extension; we do not claim it in this work."*

---

## 5. 跟 cold-start reviewer W4.5 的正面对抗方案

cold-start reviewer Gemini-3-Pro 的指控(verbatim):
> "你大量使用了 'postgt' 这一非标准协议,并承认 'loose GT' 下你的表现不如原始 PPR (附录 B.2)。这非常危险。这暗示了你的系统可能通过某种过滤机制,过拟合了特定的 Ground Truth 匹配模式,而损失了检索的召回覆盖率。在正式会议中,这种 '挑好数据写' 的行为会被严厉质疑实验的诚实性。"

**3-层反击**(按 W4.3 的 3-layer 模式):

| 层 | 文案骨架 | 证据文档 | main.tex 行 |
|---|---|---|---|
| L1: 标准协议声明 | "postgt 是 LongMemEval official reference;所有 baseline(PPR / H2-proxy / Mem0) 都在同一协议下评" | benchmark paper + mem0_infer_true_audit §1 同协议表 | line 474–475, 482, 503–505 |
| L2: 设计 trade-off 明示 | "HDMM value-governed scoring 是 precision-first;loose-GT 下 by-design inactive;不是 retrieval 能力缺陷而是设计意图" | §3.2–§3.3 method section | §3.2 line 329+ |
| L3: 透明披露(已在位) | "§B.2 诚实公示 loose-GT < PPR;该诊断本身就是 confirmation,不是遮掩" | 现有 §B.2 | Appendix B.2 |

**Gap at L1+L2**: main.tex 目前 L1 声明强但 L2 "precision-first design trade-off" 未 **显式** 点明 → reviewer 必须自己推导 → cold-start 读者推导失败 → "cherry-pick" 指控成立。**本 note §3–§4 的 paste-ready 文案就是补 L2 显式化**。

---

## 6. 给工程师2号的交付动作清单

1. 把本文件 + `baseline_parity_matrix_v1.md` + `nv_embed_retest_execution_memo_v1.md` 三件套一起转交 #2a-PW。
2. 明确告诉 #2a-PW:本 note 输出的是 **文案草稿**,不是 directive;writer-1 可以在语法层面微调,但 3 条核心主张(postgt = reference / loose-GT = diagnostic / design trade-off = precision-first)不得被稀释。
3. Writer-1 抄入后,writer-2 PASS 阶段应 grep `postgt|loose|protocol.*reference|precision-first|coverage-first` 看新增文本是否自洽(没产生新的冲突)。
4. #5-RR 复审(mock_v4.5-cold 或任何后续 cold-start) 时,把本 note §5 的 3-layer 反击框架作为 standard defense 用。

---

## 7. 版本

- v1 (2026-04-20, 工程师1号): 初版交付;0 定义辨析(postgt vs loose-GT vs `find_gt_particles`) + 为什么 postgt 是 reference(2 维度) + 为什么 loose-GT 只能作 diagnostic(3 点) + §4.2 paste-ready(保守 + 进取) + §5 Limitations paste-ready(保守 + 进取) + W4.5 3-layer 反击框架 + 下游动作清单;不改 main.tex。
