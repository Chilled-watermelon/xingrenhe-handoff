# Value Estimator Policy — v1

> **Owner**: 工程师补实验负责人  
> **Date**: 2026-04-20  
> **Upstream**: cold-start W4.4 / `K52`  
> **Downstream**: Writer (`HDMM_NeurIPS_2026/main.tex`)  
> **Scope**: 解释为什么不同 benchmark 当前使用不同 value estimator,并明确哪些是 principled choice,哪些是 applicability boundary.

## 1. 先说结论

当前稿子最危险的读法是：`LongMemEval` 用 `LLM-judged m`，`LoCoMo` 用 `NPMI`，`LaMP-QA` 又加了 query-aware mixing，所以整篇论文只是按榜单调参。

这份说明的目标不是把这个问题“洗掉”，而是把它改写成一个更诚实、更可 defended 的版本：

- **当前证据支持的最强说法**：value estimation 需要与任务结构对齐；在“显式 user-stated episodic facts”上，LLM judge 有清晰优势；在 multi-speaker chat 或 topical QA 上，同一 judge 不稳，必须保守退回更弱但更稳的 estimator。
- **当前不该说的话**：一个统一的 estimator 已经在所有 bench 上被验证。

## 2. 证据来源

- `docs/rebuttal/longmemeval/v2_upgrade_audit.md`
- `docs/rebuttal/longmemeval/llm_cross_family_audit.md`
- `docs/rebuttal/locomo/v2_negative_result.md`
- `docs/rebuttal/lamp_qa/v2_negative_result.md`
- `docs/review/simulated_reviewer_4_0_cold_2026-04-23.md`

## 3. 当前的 estimator policy

| Benchmark | Current estimator | Why this choice is defensible | Current weakness |
|---|---|---|---|
| `LongMemEval (postgt)` | `LLM-judged m` | 问题本身就是 user-stated episodic facts; supporting facts 标注与 LLM judge 的 “specific user-stated facts” 标准高度对齐; cross-family audit 也显示 Sonnet / GPT-5.4 / Gemini 的 m 排序高度一致 | 需要承认这是 episodic-memory-specialized choice,不是一把钥匙开所有门 |
| `LoCoMo` | `frozen NPMI m` | 多说话人聊天导致大多数粒子都“有一点 speaker-specific content”, LongMemEval-style judge 会产生 unimodal-high m 并在 `gamma=8` 下饱和 | 当前没有一个被验证过的 LoCoMo-aligned LLM judge |
| `LaMP-QA` | `NPMI snapshot + query-aware mixing` | 这是 topical QA,答案载体更像 factual claims 而非 user-specific episodic facts; LongMemEval-style judge 在这个任务上结构错位 | 当前仍然是 task-specific workaround,还不是统一 estimator |

## 4. 哪些是 principled,哪些不是

### 4.1 可以 defended 的部分

1. **LongMemEval 上的 LLM judge 不是单模型幻觉**  
   `llm_cross_family_audit.md` 已经给出跨 Anthropic / OpenAI / Google 的高一致性,所以至少在 LongMemEval 这个任务族里,`LLM-judged m` 不是 Sonnet-specific artifact。

2. **LoCoMo / LaMP-QA 的 negative result 是任务结构失配,不是单纯数值波动**  
   两份 negative-result 文档都指出了具体的 `m` 分布崩坏方式:
   - `LoCoMo`: `m` unimodal-high, `gamma m` 饱和
   - `LaMP-QA`: question type 是 domain factual QA,与 `user-stated facts` 判断目标错位

3. **因此“按 task property 选 estimator”在当前版本是合理的**  
   不是因为某个 benchmark 分数低就硬换 estimator，而是因为当前 estimator 依赖的 supervision signal 本来就不是同一种。

### 4.2 必须诚实承认的部分

1. **这仍然不是 fully unified estimator story。**
2. **LoCoMo / LaMP-QA 目前更像 applicability boundary,不是正证据。**
3. **query-aware mixing 在 LaMP-QA 上本质上是一个额外 adaptation,不是免费继承自 LongMemEval 的统一机制。**

## 5. writer 可直接抄的主文段落

### 5.1 给 value-scoring 小节的文案

> *We currently use two value estimators, chosen by task structure rather than leaderboard tuning. For benchmarks centered on explicit user-stated episodic facts, such as LongMemEval(postgt), we use a one-shot LLM judge because the target notion of value is precisely whether a snippet stores answer-bearing personal facts. For benchmarks where that supervision signal is absent or structurally mismatched, we retain lighter estimators: frozen NPMI on LoCoMo, and NPMI plus query-aware mixing on LaMP-QA. We therefore do not claim that a single estimator is already universal across all task families; instead, this submission establishes the value-governed mechanism most directly on episodic recall and reports cross-benchmark boundaries explicitly.*

### 5.2 给 limitations 的文案

> *Estimator scope. The current paper does not validate one universal value estimator across all benchmarks. The LLM-judged estimator is strongest on episodic recall benchmarks with explicit user-stated factual structure (LongMemEval), while LoCoMo and LaMP-QA currently require more conservative estimators due to multi-speaker saturation and topical-QA mismatch, respectively. We report these as applicability boundaries rather than hiding them behind a single cross-benchmark claim.*

## 6. writer 必须诚实写出的不利点

这一句必须留下来，不然 `K52` 不会消失：

> *The current submission validates the value-governed mechanism most directly on LongMemEval(postgt); LoCoMo and LaMP-QA are reported as boundary cases with task-mismatched value estimators, not as equally strong confirmations of a universal estimator.*

## 7. 一句话给 writer

这份 policy 的目标不是把“不同 bench 用不同 estimator”说成没问题，而是把它从 **尴尬的榜单调参** 改写成 **有边界条件的任务对齐选择**，同时主动承认统一性还没有完全建立。
