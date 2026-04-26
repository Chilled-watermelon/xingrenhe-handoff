# Revision Provisional Pack — v1

> **Owner**: 工程师补实验负责人  
> **Date**: 2026-04-20  
> **Upstream**: `K12`, cold-start W4.2  
> **Downstream**: Writer (`HDMM_NeurIPS_2026/main.tex`)  
> **Scope**: 不再抢救 revision; 只输出 writer 可直接用的“诚实负结果 + 降级文案”.

## 1. 结论先行

当前版本最安全、也最诚实的写法只有一句：

> **Revision is a provisional safety mechanism, not a confirmed headline contributor.**

原因不是 reviewer 太苛刻，而是现有证据就是这样：

- `wo_revision` 在 headline ablation 里几乎不掉点。
- cosine trigger 和 NLI trigger 都没有把它推到 conventional significance。
- 最好的 sweep cell 也只是 marginal，不足以继续把 revision 卖成“第四大支柱”。

## 2. 证据来源

- `docs/rebuttal/longmemeval/nli_revision_v2_audit.md`
- `docs/rebuttal/longmemeval/k12_revision_sweep_findings.md`
- `data/ablation/v1_llm_revision_v2/`
- `data/ablation/v1_llm_revision_sweep/`

## 3. 必须保留的核心数字

### 3.1 headline 结论

- `w/o revision` 在主表设定下基本不掉点:
  - `R@2`: `0.265 -> 0.265`
  - `R@4`: `0.358 -> 0.356`
- paired bootstrap:
  - cosine trigger: `p = 0.371`
  - NLI trigger: `p = 1.000`

### 3.2 对 writer 最重要的解释

1. **revision 不是完全没触发，而是触发太少且太弱**  
   真正的 contradiction pair 在 top-K 里很少，NLI 触发率约 `5.5%`。

2. **当前 score path 被 `gamma=8` 的 value saturation 主导**  
   即使对旧粒子做 `v_boost`，多数 query 的排名也不会实质改变。

3. **此前看起来“最有希望”的 cosine sweep 更像 topical collision reranking，不像真正 contradiction handling**  
   所以不能把那组 marginal signal 当成 revision 成功。

## 4. writer 可直接抄的文案

### 4.1 给 abstract / contributions 的文案

> *We confirm three persistent mechanisms in the current submission: value scoring, time-aware retention, and geometry-aware retrieval. A fourth component, evidence-triggered revision, is reported as a provisional safety mechanism: under the default `gamma=8`, `top-K=8` configuration its marginal contribution is statistically null, and we therefore include it for transparency rather than as a confirmed source of headline gains.*

### 4.2 给方法节 revision 小节的文案

> *Revision is included as a conflict-handling safety layer rather than as a ranking optimizer. In the current LongMemEval(postgt) setting, contradiction pairs are sparse and the default revision update is too weak to produce a reliable headline-rank gain; we therefore report revision as a provisional mechanism and evaluate it mainly for transparency.*

### 4.3 给 limitations 的文案

> *Revision step is provisional. Under both cosine-based and NLI-based conflict triggers, the `wo_revision` drop remains statistically null at `N=100`. This suggests that the current multiplicative `v_boost` update is structurally too weak under the `gamma=8`, `top-K=8` setting. Stronger conflict-aware updates are left to future work.*

## 5. writer 必须诚实写出的不利点

下面这句必须留下来:

> *We do not claim that revision contributes to the headline R@k gains in the current submission.*

如果这句不写，cold-start reviewer 还会继续把 revision 读成 “凑数贡献”。

## 6. 不要再做的事

在下一轮 writer 改稿前，不建议再投入时间做下面这些事：

- 再扫一轮 revision threshold hoping for significance
- 再换一个“更聪明的” contradiction detector hoping miracle happens
- 继续在 abstract / intro 里并列卖四个 confirmed ingredients

这些动作的 ROI 都低于 **直接降级 revision 叙事**。

## 7. 一句话给 writer

不要再试图把 revision 写成“已经被证明有效的第四模块”；最优策略是把它写成 **诚实公开的负结果 + 下一步安全机制方向**，这样 reviewer 最多说你保守，不会说你在凑数。
