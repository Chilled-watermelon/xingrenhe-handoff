# Cold-start Fixpack — K23 + K49

> **Owner**: 工程师补实验负责人  
> **Date**: 2026-04-20  
> **Upstream**: `docs/review/simulated_reviewer_4_0_cold_2026-04-23.md` W4.3 + W4.5  
> **Downstream**: Writer (`HDMM_NeurIPS_2026/main.tex`)  
> **Scope**: 不新增数字; 只把已存在证据收束成 writer 可直接抄入正文的版本.

## 1. 先说结论

这两个攻击点不能靠“多讲一点故事”解决，必须同时承认两件事：

1. **K23 baseline strawman**: 当前多跳主表里的 `HippoRAG2-style proxy` 是 **same-runner MiniLM baseline**，不是 HippoRAG 2 论文里的 `NV-Embed-v2 + GPT-OpenIE` 全栈. 所以我们现在能合法声称的是 **same-runner relative gain**，不能声称和 full HippoRAG 2 做了 head-to-head fair comparison。
2. **K49 postgt cherry-pick**: `postgt` 不是“挑对自己有利的协议”，而是 LongMemEval 的 **reference setting**；但 reviewer 会继续攻击，因为正文现在没有把 “reference / diagnostic / precision-first trade-off” 说得足够直白。

## 2. 证据来源

- `docs/rebuttal/musique/baseline_parity_matrix_v1.md`
- `docs/rebuttal/musique/nv_embed_retest_execution_memo_v1.md`
- `docs/rebuttal/musique/protocol_reference_note_v1.md`
- `docs/rebuttal/baseline_truth_audit_2026-04-23.md`
- `docs/review/simulated_reviewer_4_0_cold_2026-04-23.md`

## 3. Writer 必须写进正文的硬信息

### 3.1 K23: 现在合法的说法

- 合法：
  - `HDMM` 相对 `PPR` 和 `HippoRAG2-style proxy` 的提升，是在 **同一 MiniLM + same OpenIE + same graph runner** 下成立的。
  - `bge-m3` audit 说明这种相对优势对强 embedder 替换是稳定的。
  - HippoRAG 2 论文里的 `NV-Embed-v2` 数字只能作为 **external anchor / upper-bound reference**。

- 不合法：
  - 不能写 “HDMM 战胜 HippoRAG 2”。
  - 不能写 “本文已经与 NV-Embed-v2-equipped HippoRAG 2 公平对齐”。
  - 不能让 reviewer 误以为 `m=0, v=1` 的 multi-hop 结果证明了 value-governed 核心本身。

### 3.2 K49: 现在必须说清楚的口径

- `postgt` = LongMemEval reference setting.
- `loose-GT` = appendix diagnostic, because it measures a different retrieval preference (`coverage-first`)。
- HDMM 在 LongMemEval 上的机制是 **precision-first**；在 `loose-GT` 这种 coverage-dominant 口径下落后于 PPR，不是“偷偷挑协议”，而是设计 trade-off。

## 4. paste-ready 文案

### 4.1 给正文实验段的文案

> *On the multi-hop trio, our comparisons are same-runner only: HDMM is compared against PPR and a HippoRAG2-style proxy under the same MiniLM-L6-v2 plus disclosed OpenIE pipeline. We therefore interpret these gains as within-runner retrieval improvements, not as a head-to-head claim against a NV-Embed-v2-equipped HippoRAG 2. Moreover, under the static `m=0, v=1` setting used on the trio, the value and retention mechanisms are inactive by design; this block evaluates graph-retrieval fidelity rather than the full value-governed mechanism.*

### 4.2 给 limitations 的文案

> *Our multi-hop comparisons are fair only within the disclosed MiniLM/OpenIE runner. The HippoRAG 2 numbers cited from the original paper remain external anchors under a stronger NV-Embed-v2 stack; we do not claim parity with that full configuration in this submission. A NV-Embed-v2 fair retest is reserved for camera-ready once cloud GPU access is available.*

### 4.3 给 LongMemEval 协议说明的文案

> *We report LongMemEval headline numbers under the postgt protocol because it is the benchmark's reference setting for reasoning-aligned retrieval evaluation. The loose-GT variant is reported in the appendix as a diagnostic protocol delta: it emphasizes coverage over precision, whereas HDMM is intentionally precision-first through value weighting and retention. We therefore treat loose-GT as a transparent diagnostic, not as the headline setting.*

## 5. writer 必须诚实写出的不利点

下面这两句不能回避，否则下一轮 cold-start 还会继续打同一个点：

1. **“我们没有在本投稿版本里完成 NV-Embed-v2 的 fair retest。”**
2. **“在 `m=0, v=1` 的 multi-hop 设置里，主表结果不构成 value-governed 核心机制的直接证据。”**

## 6. 推荐 writer 落点

- `§4.2 / multi-hop experiments`: 用 `4.1` 那段。
- `§4.1 or protocol scope`: 用 `4.3` 那段。
- `§5 Limitations`: 用 `4.2` 那段，并保留 camera-ready commitment。

## 7. 一句话给 writer

这份 fixpack 的核心不是“把稿子说得更强”，而是把 **当前比较到底合法到什么程度** 说清楚，防止 reviewer 继续把你们当作在用阉割版 baseline 垫自己的方法。
