# EMNLP 2026 Internal Chief Reviewer Report — HDMM v2

> 角色：EMNLP 2026 Main Session 首席主审稿人（Internal Red Team / Role #5）
> 立场：刻薄、不讨好、按 ACL Rolling Review 评分口径打分
> 评审材料：`HDMM_NeurIPS_2026/main.tex`（行 1–675，2026-04-18 版）+
>   `docs/writers/writer_2b/{method,discussion,conclusion,appendix_physics,notes}.{tex,md}` +
>   `docs/writers/merge_log.md` +
>   `docs/coords/writers_coords.md` +
>   `docs/review/review_v1.md` +
>   `docs/plans/2026-04-18-chief-scientist-master-plan.md`
> 评审日期：2026-04-18（晚于 v1 同日；只对**当前状态**重新打分，不复读 v1）
> 上一轮评分：Soundness 1.5 / Overall 1.5 / **Strong Reject**

---

## 0. 一句话裁决（v1 → v2）

**论文已从「人格分裂稿」升级为「叙事自洽但主张闭环只挂 1 个 bench 的稿」。** Strong Reject 风险已实质性下降，但**距离 weak accept 仍差 1 个核心实验（K1 ablation）+ 1 段写作澄清（K6 增益来源）+ 1 段附录补强（K5 协议捍卫）**。当前若立刻送审，最可能的判决是 `Borderline / Reject`（不再是 v1 的 Strong Reject）。

---

## 1. 评分（ACL Rolling Review 量规，1–5；括号为 v1）

| 维度 | v1 | **v2** | 变化原因 |
|---|---|---|---|
| Soundness | 1.5 | **2.8** | abstract/intro/related/discussion/conclusion 已对齐 claims-freeze；但 §3.4 自承 multi-hop 上 value/retention 退化为 rank-equivalent transform，主张闭环范围被自我缩小 |
| Excitement | 2.5 | **3.0** | value-governed 这个 framing 现在主文真的在卖了 |
| Reproducibility | 2.5 | **2.5** | 未变；MiniLM/heuristic OpenIE 两条诚实暴露在 Appendix A.1/A.2，但 NV-Embed-v2 fairness row 仍为 future work |
| Substance | 2.0 | **2.2** | 主表 6 行数字坚实；但 §4.4 ablation 仍是 placeholder（line 468-474 明白写 "to be completed by Experimenter A and B in W2"）——审稿人 30 秒就会看到 |
| Meaningful Comparison | 1.5 | **2.0** | 仍只与 PPR / H2-proxy 比；Mem0 / MemoryOS / PropRAG 在 Discussion line 56-64 + Limitations 1 显式声明 deferred |
| Overall | **1.5** | **2.5** | 从 Strong Reject 升至 Reject / Borderline |
| Reviewer Confidence | 4 | **4** | 我已读完 staging + main.tex + merge_log + coords + v1 |

**Meta-Review 推荐**：`Borderline Reject`（current draft）；`Weak Accept`（如 W2 完成 K1 4 行 ablation + K6 增益来源澄清 + K5 B.2 论证补强 + R5 5 常数 sensitivity 表，4 项缺一不可）。

---

## 2. 致命问题状态（K1–K5 + 新发现 K6 / K7）

### K1. 主文「人格分裂」 → **大部分已关闭** ✅
v1 证据：abstract 讲 Sotopia/VVR/Letta/Zep/11.6%，experiments 讲 multi-hop / memory。
v2 状态：main.tex 行 70-98 abstract 已重写为 value-governed + 6 bench；intro 行 101-170、related 行 173-222、discussion 行 477-516、conclusion 行 519-533 全部对齐。**人格分裂结构问题已实质性消失。**
残留风险：仅 line 64-69 一条 `% TODO_WRITER_2A:` 注释指向"PRE-FREEZE draft"是**陈旧错误注释**，下方实际是新版——会让外部审 PDF 的人误以为还没改。**最低成本动作**：删除该注释。

### K2. Theory 与 Experiments 没有共同变量 → **大部分已关闭** ✅
v1 证据：§3 用 m_axiom / r(τ) / Poincaré；§4 用 Recall@k；Theorem 1 与 Tables 无连接。
v2 状态：main.tex §3 已重写为工程语言（m_i ∈ [0,1]、A_i、r_i ∈ [0,1) 全部用工程符号），仅在 §3.3 line 282-285 一句说"Eqs. arise as Poincaré-disk collapse"指向 Appendix A。Appendix A line 596-605 §"Connection to main-text retrieval rule"显式把 Theorem 1 的 r_i < δ 与 §3.3 的 (1-r_i) 边权挂钩。
残留风险：
- 残留 (a)：Intro 行 139-142 仍出现 "Poincaré-disk" 字眼。claims-freeze 的硬禁词约束限定在 abstract，但 reviewer 看到 intro 出现这个词会感觉"物理换包装"。**最低成本动作**：把 line 139-142 的 "as a Poincaré-disk collapse for high-value memories" 改为 "with a clean geometric interpretation deferred to Appendix~\ref{app:geometry}"。
- 残留 (b)：Theorem 1 的 "so what" 弱。Appendix A line 596-605 只说"high-value memories retain near-full edge mass"，没说"所以 LLM 答案变好"。审稿人会问："This is a property of the retention dynamics, not a capability statement." **建议**：在 Appendix A 末尾加一句 corollary："In particular, on LongMemEval(postgt), Theorem 1 implies that all memories with NPMI alignment ≥ γ⁻¹ v retain Recall@k contribution at every τ ≤ 200 days; this is the mechanism behind the Table 2 row."（即把 Theorem 1 显式 link 到 Table 2 的某一行数字）。

### K3. 缺 SOTA baseline (Mem0 / MemoryOS / PropRAG) → **未关闭** ⚠️
v2 状态：main.tex Discussion 行 487 + Limitations 行 502-505 + 行 514-516 已**显式声明 deferred**——这从写作上是诚实的"defensive disclosure"，但审稿人仍会扣 1 分（"why not include even a partial Mem0 row?"）。
**评估**：W1 内无解；接受这个扣分，依赖 rebuttal 阶段补 Mem0 一行（master plan 已排）。

### K4. 主张过宽 → **已关闭** ✅
v2 状态：abstract 行 90-93 + conclusion 行 522-533 都用 "consistently improves Recall ... under a same-runner reproduction protocol" 这种谨慎措辞；不再出现"value-governed solves long-term memory"这种过宽 claim。

### K5. LongMemEval loose vs postgt → **大部分已关闭，但论证薄弱** ⚠️
v2 状态：main.tex Appendix B.1 / B.2 行 644-659 **已存在**（与我之前的猜测错误相反）。B.2 行 653-657 **诚实暴露 HDMM 在 loose S 上 ΔR@2 = -0.060 / ΔR@4 = -0.119 vs PPR**。这是一个相当大胆的诚实暴露——比藏起来更安全。
残留风险：B.2 仅描述了"loose can inflate recall"，**没论证"postgt 是更公平的协议"**。reviewer 典型攻击：「你为什么用 postgt 不用 loose？是不是因为 loose 上输了？」B.2 当前措辞回应不了这一问。
**最低成本动作**：在 B.2 之后插一段 B.3，明确论证：(i) postgt gold-mapping rule 的定义；(ii) 该 rule 对 PPR / proxy / HDMM 应用**完全相同的字符串匹配 + entity-set 交集逻辑**（即不依赖 method 的内部状态）；(iii) loose GT 之所以 inflates recall，是因为它把 distractor passages 计入 gold（举一个具体例子）；(iv) 因此 postgt 反映 retrieval 的**判别性**，loose GT 反映 retrieval 的**广度** —— 两者**测量不同能力**而非"哪个更有利"。**有了这段，B.2 的 -0.060 暴露反而成为加分项**。

### K6（**新发现，v1 没有**）. 主张-证据闭环实际只挂在 1 个 bench → **未关闭** 🔥
**这是 v2 最严重的问题。**

证据链：
1. main.tex §3.3 行 307-312 自承："Setting r_i ≡ 0 recovers ordinary PPR ... on the multi-hop trio we additionally report a static m_i=0, v_i=1 setting"——即 multi-hop 三 bench 上 value/retention **不被启用**。
2. Appendix A.3 行 629-635 进一步自承：在 multi-hop 上 γ 与 sq 是 rank-equivalent transforms，"the official trio is not used as the headline γ/sq ablation"。
3. discussion 行 480-487 hand-wave 地说"largest where (a) memories carry differential value AND (b) retrieval must traverse multi-hop chains. LongMemEval(postgt) and the multi-hop trio jointly satisfy both conditions"——**逻辑反转**：multi-hop 上 (a) 由 §3.3 自承不存在，所以"satisfies both conditions"是错的。

**审稿人会读出**：multi-hop 三 bench 的 +0.23 到 +0.39 R@2 增益**与 value-governed 框架无关**，而是来自 graph 改造（passage-triple seeding 与 PPR 的耦合方式）。所以 Table 1 不是 value-governed 主张的证据。Table 2 中：
- LongMemEval(postgt) ✓ 真证据
- LoCoMo / LaMP-QA：extension-only，明确不是 canonical claim 的证据

**结论**：整个 framework 的「value-governed」核心主张，**唯一真证据是 LongMemEval(postgt) 一个 bench**。而 LongMemEval(postgt) 又是 K5 协议风险所在。reviewer 这一刀下去，Soundness 立刻从 2.8 跌回 2.0。

**最低成本动作**：在 Discussion §"Where the value-governed view pays off" 段落（行 480-487）做以下重写：
> The improvements above decompose into two distinct mechanisms. **On the multi-hop trio, where the static setting m=0,v=1 is used, value scoring and retention are inactive (Section~\ref{sec:method-retrieval} and Appendix~\ref{app:protocol-delta} A.3); the gains over PPR there are attributable to the value-aware retrieval score's integration with proxy-style passage--triple seeding, not to the value or retention components of HDMM.** **On LongMemEval (postgt), value scoring is active (NPMI(a, x) is non-degenerate) and the retention factor (1-r_i) directly biases the graph walk; the gains there are the only main-text evidence for the value-governed mechanism itself.** LoCoMo and LaMP-QA, where the user-specific signal is more diffuse, still show positive gains under the same protocol but at smaller magnitudes.

这样写虽然进一步缩窄了主张范围，但**比让 reviewer 自己读出来再扣分要好**——这是 defensive disclosure 的正确用法。**这一段不写，K6 一刀致命**。

### K7（**新发现，v1 没有**）. staging 与 main.tex 的"双轨写作"未对账 → **协作风险，不是审稿风险** ⚠️
事实：merge_log.md 空白；main.tex 的新版内容是 #1 直接写在 main.tex 里的，没走 staging 路径；#2b staging 的 4 个文件**比 main.tex 现状更厚实**（method §3.5 显式 "Connection to derivation"、discussion + 5 段 Limitations、appendix §A.3 5 常数说明 + §A.4 映射表 + §A.5 三个伪代码），这些**还没合**。
**评估**：审稿人不知道 staging 的存在，所以这不直接扣分。但 #2b 的补强**确实能再涨 0.2-0.3 分 Substance**（特别是 5 常数说明 + 3 个伪代码会让 Reproducibility 升一档）。
**最低成本动作**：让 #2b 启动真正的 partial-merge，把 staging 的 3 个补强（method §3.5 / discussion 5 段 Limitations / appendix §A.3-A.5）合入 main.tex；保留 #2b discussion.tex 中"Scope of comparison"段落以增强 K6 的 defensive disclosure。

---

## 3. 30 条 Attack List（按 reviewer 视角，按严重度排序）

### Tier A — Kill 级（不解决 = Reject）

1. **[K6]** §3.3 line 307-312 + Appendix A.3 line 629-635 自承 multi-hop 上 value/retention 不启用 → 与 conclusion 行 522-533 的 framework 主张冲突。
2. **[K1-ablation]** §4.4 line 468-474 是 placeholder。无 4 行 module ablation = 无法验证主张。
3. **[K5-defense]** Appendix B.2 仅描述 -0.060 暴露，无论证 postgt 是更公平协议。
4. **[K2-residual-a]** Intro line 139-142 的 "Poincaré-disk" 字眼会触发 reviewer 反感。
5. **[K7]** main.tex 行 64-69 陈旧 `TODO_WRITER_2A` 注释会让外部审者以为 abstract 还没改。

### Tier B — Major（每条扣 0.3-0.5 分 Soundness）

6. **[R5-1]** appendix §"calibration of fixed constants"（main.tex 暂无；staging A.3 有列）但**5 个常数中只有 γ 有 sensitivity**（gamma_sensitivity.csv），μ / v_max / λ_v / ε 4 个常数无 sensitivity 验证。
7. **[K2-residual-b]** Theorem 1 缺 capability corollary——只说 retrieval routine returns it，没说 LLM answer 变好。
8. **[Theorem-1 τ_max=200 days]** Appendix A line 592-593 的 τ_max = 200 days **没物理依据**，是为了让 δ ≈ 0.099 反推出来的。reviewer 会问"why 200?"。
9. **[E4 缺失]** main.tex 行 458-460 提到 efficiency table，但 §4.4 整体是 placeholder。无 latency / tokens / memory MB → reviewer 会怀疑增益是堆开销换的。
10. **[E7 缺失]** 单 backbone。reviewer 会要求 Llama-3.1-8B 一行 sanity check（master plan W3 才做）。
11. **[K3 deferred]** Mem0 / MemoryOS / PropRAG 全部 deferred。reviewer 会扣 1 分 Meaningful Comparison。
12. **[Recognition Memory]** H2-proxy 缺 Recognition Memory step（v1 §K1 提过，v2 仍未补）。reviewer 会问"this is not really HippoRAG2"。
13. **[Discussion 行 480-487 hand-wave]** 当前措辞"jointly satisfy both conditions"在逻辑上自相矛盾（见 K6）。
14. **[Limitations 5 条覆盖度]** 只列 5 条；缺 (i) NLI judge 的 false-positive rate 影响 revision；(ii) NPMI scorer 的稳健性（不同 LM scorer 出来的 m_i 是否稳定）。

### Tier C — Minor（每条扣 0.1-0.2 分；写作层）

15. **[Recall metric 选择]** 全文只报 Recall@k，缺 nDCG@k / MRR@k —— reviewer 会问"why only Recall?"
16. **[Statistical significance]** main 表 6 行数字无置信区间 / bootstrap CI / paired test。
17. **[Random seed reporting]** 无 seed 声明，reviewer 会问"Is 0.74 single-seed or averaged?"
18. **[γ=8.0 选择依据]** §3.3 line 276 + Appendix 都说"γ=8.0 throughout"，但**为什么是 8.0 不是 4.0 或 16.0**？只在 staging appendix §A.3 line 107-110 给了一句"smallest integer for which mass-separation precondition holds"，但**没给 sensitivity 曲线**。
19. **[NPMI estimator]** §3.2 line 251 说"normalized pointwise mutual information ... in a reference corpus"——**没说哪个 corpus、哪个 LM scorer**。reviewer 会问"non-reproducible without these"。
20. **[Eq.~\eqref{eq:r} 形式选择]** sqrt(At/(At+2)) 这个 functional form **为什么是这个**？2 是哪来的？没解释。
21. **[Revision NLI judge]** §3.4 line 320-321 说"prompted LLM judge"——**哪个 LLM、什么 prompt、judge 准确率多少**？无附录。
22. **[query-side threshold sq=0.6]** §3.3 line 309 的 sq=0.6 没 sensitivity。
23. **[OpenIE heuristic 的 fidelity]** Appendix A.2 + footnote 说 HotpotQA / 2Wiki 用 heuristic OpenIE。**heuristic 与 GPT OpenIE 在 entity recall 上差多少**？无量化对比。
24. **[Fig.~\ref{...} 缺失]** 全文无方法示意图、无 retention 曲线图、无 Poincaré 几何图。reviewer 会感觉 method 抽象。
25. **[Related Work 行 218-222 Hyperbolic embeddings 段]** 只引 Nickel & Ganea，缺 Mathieu et al. (Poincaré VAE) / Chami et al. (HGCN) — reviewer 熟读 hyperbolic literature 会觉得引用不全。
26. **[LaMP-QA personalized eval]** main 表 LaMP-QA R@2 = 0.324，但 LaMP-QA 原 paper 是用 ROUGE / BERTScore 评 generation，不是 retrieval Recall。reviewer 会问"是否在做 task transfer？"
27. **[LongMemEval 5 task split]** 行 200-209 提到 "information extraction, multi-session reasoning, temporal reasoning, knowledge updates, abstention"，但 main 表只报一个聚合 R@2/R@4。**5 个 task 哪个最受益？**
28. **[Conclusion line 532-533 "released"]** 承诺 release code/data/pipelines。但 main.tex 暂无 anonymized URL / Zenodo DOI；reviewer 会问"link?"
29. **[Notation overload]** §3 用了 r_i / r(x,t) / ρ(x,t) / r_i(τ) 多种写法（staging 与 main.tex 不一致）。reviewer 会皱眉。
30. **[Title]** "Beyond Semantic Similarity: Value-Governed Dynamic Memory for Long-Term LLM Agents" —— "Beyond Semantic Similarity" 这种 framing 在 NeurIPS / EMNLP 已被滥用，reviewer 会感觉"again?"。备选：直接 "Value-Governed Dynamic Memory for Long-Term LLM Agents"。

---

## 4. 最小补救动作清单（按 ROI 排序）

| # | 动作 | 负责 | 工作量 | 解决 K/M | 预计分数 ↑ |
|---|---|---|---|---|---|
| 1 | 删 main.tex 行 64-69 陈旧 `TODO_WRITER_2A` 注释 | #2 | 5 min | K7 / K1-residual | +0.0（防止误判） |
| 2 | 改 main.tex 行 139-142 删 "Poincaré-disk collapse" 字眼 | #2 | 5 min | K2-residual-a | +0.1 |
| 3 | Discussion §"Where the value-governed view pays off" 重写为本报告 §K6 提供的"两机制分解"段 | #2 | 30 min | **K6** | **+0.4 Soundness** |
| 4 | Appendix B.2 后插入 B.3 论证 postgt 的公平性（4 个 sub-bullet） | #2 | 1 h | K5-defense | +0.2 |
| 5 | Appendix A 末尾加 1 段 Theorem-1 capability corollary 链到 Table 2 LongMemEval(postgt) 一行 | #2 | 30 min | K2-residual-b | +0.1 |
| 6 | partial-merge：把 staging 的 method §3.5 / discussion 5 段 Limitations / appendix §A.3-A.5 合入 main.tex | #2 + #2b | 2 h | K7 / Substance / Reproducibility | +0.2 |
| 7 | 跑 4 行 module ablation（w/o value, w/o retention, w/o revision, flat retrieval）on LongMemEval(postgt) | #3 + #4 | 1-2 GPU 工作单元 | **K1-ablation** | **+0.5 Soundness** |
| 8 | E4 效率表 v0：multi-hop trio + memory family 各取代表 bench，记 latency / tokens / memory MB | #3 + #4 | 0.5-1 工作单元 | E4 缺失 | +0.2 Reproducibility |
| 9 | 5 常数 sensitivity：除 γ 外补 μ / v_max / λ_v / ε ±10% / ±50% 扫描 on LongMemEval(postgt)，落 csv | #3 | 1 工作单元 | R5-1 | +0.2 Soundness |
| 10 | E7 第二 backbone：Llama-3.1-8B + MuSiQue 一行 | #3 | 1 工作单元 | E7 缺失 | +0.2 Excitement |
| 11 | rebuttal evidence 4 个空目录补齐（2wiki / hotpot / locomo / lamp_qa） | #2 | 1 工作单元 | rebuttal 兜底 | rebuttal 阶段救命 |

**4 周时间表上的关键路径**：动作 #1-6（W1 内可全部由写作端完成，无需 GPU）→ 动作 #7（W2，决定性）→ 动作 #9 / #10 / #8（W3 并行）→ 动作 #11（W4 兜底）。

---

## 5. v2 总评 + 一句话 meta

**当前实质**：HDMM 已经从「人格分裂稿」升级为「叙事自洽稿」。**真正还在张开的口袋只有两个**：
- **K6 主张闭环只挂 LongMemEval(postgt) 一个 bench** —— 必须由 Discussion 重写 + K1 4 行 ablation 共同关闭。
- **K1 ablation placeholder** —— 这是上述 K6 的实验侧 counterpart。

**meta-review 倾向**：
- 不补这两项 → `Borderline / Reject`
- 只补 K6 写作不补 K1 ablation → `Reject`（reviewer 会说"claim 缩到 1 个 bench 还没 ablation"）
- 只补 K1 ablation 不补 K6 写作 → `Borderline Accept`（reviewer 看到 ablation 4 行成立会原谅 K6 的潜在矛盾）
- **同时补两项 + B.3 + 5 常数 sensitivity → `Weak Accept`**

---

## 6. 我作为审稿人最后一个问题（如果是 NeurIPS rebuttal 阶段）

> "Authors claim a 'single principle---value-governed dynamic state---unifies retention, retrieval, revision'. Yet on the multi-hop trio (3/6 main-text benchmarks), the static m=0, v=1 setting is used, which means value scoring and retention are by-design inactive. Could authors clarify: if value-governance is inactive on half of the main-text benchmarks, on what basis is the unification claim supported?"

**这一问** = K6 的简洁版。**论文必须在 W2 内能在 1 段话内回答它**，否则 rebuttal 阶段会被 desk-rejected。

---

> 报告结束。下一步动作建议见 §4 表的 #1-#5（W1 内 4 小时全部可完成的写作侧补救），由 #2 / #2b 立即执行。
