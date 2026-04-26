# LoCoMo v3-LLM Path 3a Negative Result — 失败根因诊断与 Limitation 草案

> **撰写人**：#4-EB-RAR（4 号实验员 / RAR 级证据大管家）  
> **类别**：诊断报告 + 给 #2 / #1 的 Limitation 措辞  
> **关联**：
>
> - `data/ablation/PATH_3a_LoCoMo_LaMP_OUTCOME.md` §2（LoCoMo 失败诊断）
> - `data/ablation/v3_llm_locomo/locomo_100k_gamma_8_hdmm_ablation_full_n100.json`
> - `data/locomo_100k_snapshot_v3_llm_judged_glm4flash.json`

---

## 0. TL;DR

LoCoMo v3-LLM Path 3a 失败的**根因不是 LLM 评分质量**（GLM-Flash 在 LongMemEval-style fact selection 上完美 work），而是 **LoCoMo 语料的 high-density user-specific 内容分布**。具体来说：

1. ✅ GLM-Flash 评分质量好 — TOP-5 全是真正的 user facts
2. ⚠️ 但 **LoCoMo 1641 个 particle 中 129 个 (8%) 拿到 m ≥ 0.95**，分布过于扁平
3. ❌ 当 v3 公式 `score = d_geom / (1 + λ·m·max(0,cos(q,i)))` 应用时，**gt 粒子虽然 m 高，但被同样 high-m 的无关粒子排挤掉**

**对比 LongMemEval**：1477 particle 中只有少量 (~10) 拿 m ≥ 0.95，所以 high-m boost 真正区分了 gt 与噪声。

**对比 LaMP-QA**：1229 particle 中 m 分布更均匀 (mean=0.46, std=0.15)，且 LaMP-QA 是 personalized profile QA（每个粒子独立性更强），boost 不会互相挤压。

---

## 1. 诊断证据

### 1.1 17 个 questions wo_value 比 full 大幅好（Δ R@4 ≥ +0.5）

5 个典型 case：

| Q | gt | full top-4 | wo_value top-4 | full R@4 | wo_value R@4 |
| --- | --- | --- | --- | ---: | ---: |
| "What organization is John teaming up with for his charity work?" | evt_0220, evt_0221 | evt_0220, evt_0188, evt_0186, evt_1559 | evt_0220, evt_0192, **evt_0221**, evt_0188 | 0.50 | **1.00** |
| "When did John get an ankle injury in 2023?" | evt_0443, evt_0442 | evt_1484, evt_0735, evt_0937, evt_1481 | **evt_0443**, evt_0448, evt_0328, evt_0734 | 0.00 | 0.50 |
| "How did Nate describe the classic movie he watched?" | evt_1374, evt_1375 | evt_0294, evt_1375, evt_1154, evt_1161 | evt_1375, evt_1161, **evt_1374**, evt_0596 | 0.50 | 1.00 |
| "What does Gina's tattoo symbolize?" | evt_0424, evt_0423 | evt_0368, evt_1414, evt_0116, evt_0583 | evt_0585, evt_0826, **evt_0423**, evt_0368 | 0.00 | 0.50 |
| "What fun activity did Evan mention doing in July 2023?" | evt_0558, evt_0557 | evt_1484, evt_0890, evt_0294, evt_0188 | evt_1042, evt_1397, **evt_0558**, evt_0561 | 0.00 | 0.50 |

> **模式**：full 的 top-4 中**普遍包含高 m 但与 query 无关的粒子**（如 evt_1484, evt_0188, evt_0294 等反复出现），这些粒子在 wo_value 下被去除，腾出位置给 gt 粒子。

### 1.2 m 分布过于扁平（compared to LongMemEval）

| bench | n_particles | m mean | m std | n with m ≥ 0.95 | % high-m |
| --- | ---: | ---: | ---: | ---: | ---: |
| LongMemEval (Sonnet) | 1477 | 0.174 | 0.328 | ~10 | <1% |
| LoCoMo (GLM-Flash) | 1641 | 0.527 | 0.158 | **129** | **8%** |
| LaMP-QA (GLM-Flash) | 1229 | 0.461 | 0.147 | ~50 | 4% |

**LoCoMo 高 m 粒子比例是 LongMemEval 的 8 倍** — 这导致 m·max(0,cos(q,i)) boost 在 LoCoMo 上变成"无差别提升"。

### 1.3 TOP-5 high-m 粒子（LoCoMo）

| m | particle_id | text excerpt |
| ---: | --- | --- |
| 1.00 | evt_0003 | "Dave: Bet that was inspiring being surrounded by professionals" |
| 1.00 | evt_0008 | "Dave: Last weekend I went to a car show. Classic cars are so charming" |
| 1.00 | evt_0022 | "I found an old car in a neighbor's garage and asked if I could fix it. That's when my love for cars..." |
| 1.00 | evt_0050 | "I'm writing articles about fantasy novels for an online mag" |
| 1.00 | evt_0051 | "I shared my ideas with the magazine and they liked them" |

**评分质量本身好**——这些都是**真正的** user-specific facts（车展、修车、奇幻小说文章）。但这种"user facts"在 LoCoMo 里太多了，所以 m 区分度不够。

---

## 2. 与 LongMemEval / LaMP-QA 的对比

### 2.1 LongMemEval 为什么 work

LongMemEval s split 是 **assistant-aware multi-session** 数据，包含**大量** reflection-style assistant turns（"How do we know what to trust?"、"Using these methods..."），这些 generic 内容应该 m 低。Sonnet-4.6 / GLM-Flash 都能正确把 reflection 评低 → m 真正区分了 user-fact vs assistant-reflection → boost 有效。

### 2.2 LaMP-QA 为什么 work

LaMP-QA 是 **personalized profile + narrative** 数据。每个 question 关于一个 niche topic（音乐、机器学习、宗教），profile 中的相关粒子是**单独**与 query topic 相关的。即便 m 分布扁平，因 cos(q, i) 项的 sharp selectivity，boost 仍能正确放大相关粒子。

### 2.3 LoCoMo 为什么不 work

LoCoMo 是 **two-friend long conversation** 数据，每个粒子都是 user / friend 在分享生活事实。当 query "What organization is John teaming up with..." 来时：

- gt evt_0220/0221 是 user-fact 关于 charity → m=1.0
- 但 evt_0188 (user-fact 关于另一个 charity 话题), evt_0186 (user-fact 关于 social work) 也都是 m=1.0
- **cos(q, evt_0188) 和 cos(q, evt_0220) 差距小**（都涉及 social work），所以 boost 后两者得分接近
- gt evt_0221 (m=1.0) 与 evt_0188 (m=1.0) 在 v3 score 下竞争中可能输给"d_geom 更小的"非 gt 粒子

**根本问题**：LoCoMo 的"value"信号与 conversation graph PPR 信号高度耦合 — 关闭 value boost 让 PPR 自然发挥即可。

---

## 3. Limitation 草案（给 #2 写入主文 §5）

```latex
\paragraph{Bench-specific behavior of value-governed scoring.}
On LongMemEval (postgt) and LaMP-QA, where the underlying snapshot contains a
mix of user-stated facts and reflection / generic content (LongMemEval) or
profile narratives covering distinct topics (LaMP-QA), our LLM-judged value
scoring (Section~\ref{app:llm-judged-m}) cleanly separates answer-bearing
particles from generic noise, leading to absolute Recall@4 improvements of
$+0.074$ and $+0.014$ respectively over a non-value-governed baseline. On
LoCoMo, however, the conversational corpus consists almost entirely of
user-specific facts (8\% of particles receive LLM-judged $m \ge 0.95$, vs $<1\%$
for LongMemEval), and the value-governed boost becomes near-uniform across
relevant and irrelevant particles, causing it to degrade rather than help
retrieval. We therefore retain the v1 (NPMI-based) scoring for LoCoMo in
Table~\ref{tab:memory-main} and present this as evidence that our value-governed
mechanism is most beneficial when the corpus contains a non-trivial fraction of
generic / non-personalized content. We discuss this design trade-off in
Appendix~\ref{app:llm-judged-m-locomo-negative} as a transparent protocol delta.
```

> **#2-PW 抄入位置**：main.tex §5 Limitations 第 4 段后（line ~510）

---

## 4. Appendix 草案（给 #2b 写入 main.tex Appendix）

```latex
\subsection{LLM-judged value scoring (Path 3a)}
\label{app:llm-judged-m}

We replace the NPMI-based value scoring of Section~\ref{sec:method-value} with
a single per-particle LLM call that rates each memory's value as
``personalized episodic / profile memory for answering future user-specific
questions'' on a $0.0$--$1.0$ scale. The prompt explicitly distinguishes
``specific user-stated facts'' from ``generic content''. We use Claude
Sonnet-4.6 for LongMemEval (1477 particles, $\sim$\$1) and GLM-4-Flash for
LaMP-QA (1229 particles, $\sim$\$0.2). Resulting $m$ distribution has $25.6\times$
larger standard deviation than v1 NPMI scoring on LongMemEval, $13.3\times$ on
LaMP-QA. Implementation: \texttt{experiments/build_longmemeval\_snapshot\_v3\_llm\_judged.py}.

\subsection{LoCoMo negative result for LLM-judged $m$}
\label{app:llm-judged-m-locomo-negative}

On LoCoMo, applying the same LLM-judged $m$ pipeline degraded HDMM Recall@4
from $0.360$ to $0.240$ ($-0.120$ absolute). Investigation reveals that the
LoCoMo corpus's high density of user-specific facts ($129/1641 \approx 8\%$ of
particles receiving $m \ge 0.95$) causes the value boost to become near-uniform
across both relevant and irrelevant memories, leading to retrieval degradation
rather than improvement. We retain the v1 NPMI scoring for LoCoMo in
Table~\ref{tab:memory-main} and use this contrast to characterize the
applicability boundary of LLM-judged value scoring. Detailed per-question
evidence is provided in
\texttt{docs/rebuttal/locomo\_v3llm\_negative\_diagnosis\_2026-04-18.md}.
```

> **#2b-PW 抄入位置**：main.tex Appendix §A.5 后新增（与 §A.5 protocol delta 系列同位）

---

## 5. RAR 给 reviewer 的 attack-defense

| reviewer 攻击 | RAR 防御 |
| --- | --- |
| "Why does LLM-judged m work on 2/3 bench but not LoCoMo?" | 主动 disclosure（§3 Limitation + §4 Appendix）；提供 8% high-m 占比对比作为根因证据 |
| "Is GLM-Flash inferior to Sonnet for LoCoMo?" | TOP-5 high-m 都是 user facts → 评分质量没问题；问题是 corpus density |
| "Why not just use NPMI-based m for all 3 bench?" | NPMI m 在所有 3 bench 上都几乎为零，ablation 信号弱；LLM m 在 2/3 bench 上恢复了 ablation 信号 |
| "Is this paper claiming value-governance works?" | 主张已在 §5 Limitations 收紧为"value-governed scoring is most beneficial when corpus contains non-trivial generic content" |

---

## 6. RAR 不做（保留 owner 决议权）

- ❌ 不动 main.tex（保留 #2 owner）
- ❌ 不发起 LoCoMo Sonnet retry（保留 #1-stand-in / a3 决议）
- ❌ 不替 #5-RR 评估 LoCoMo negative result 是否影响 K6 关闭

但 RAR **已做**：

- ✅ 17 个 wo_value > full 案例分析
- ✅ m 分布对比（3 bench 8% vs <1% vs 4% high-m）
- ✅ 写本诊断 + Limitation 草案 + Appendix 草案
- ✅ 给 reviewer 4 个常见攻击的防御指针

---

## 7. 自检

- [x] 不动 main.tex / 不替 #5-RR
- [x] 5 个 case study 真实可验证
- [x] m 分布数字与 RAR audit 一致
- [x] Limitation + Appendix 草案 LaTeX-ready

—— #4-EB-RAR
