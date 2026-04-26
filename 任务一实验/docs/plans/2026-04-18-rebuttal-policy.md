# HDMM Author Response / Rebuttal 政策（Rebuttal Policy）

> 维护人：#1 首席科学家  
> 适用阶段：投稿后审稿意见返回至 author response deadline 之间。  
> 守门：rebuttal 文本最终签字人为 #1；草稿主笔人为 #5（红队），#2 协助文字打磨，#3/#4 提供任何"我们能在 24h 内复现以反驳"证据。  
> 关联：`docs/positioning_brief.md`、`docs/glossary.md`、`docs/rebuttal/README.md`、`docs/plans/2026-04-13-paper-claims-freeze.md`

---

## 1. Rebuttal 总策略

1. **不撤退**：每一条质疑必须给出"接受 + 修订承诺"或"反驳 + 证据"，不许装作没看见。
2. **数字优先**：能用 same-runner 数字回应就用数字，不用形容词。
3. **守门一致**：rebuttal 中所有 claim 必须与 frozen 主张一致；不许临时扩 claim。
4. **限度透明**：能 acknowledge 的 limitation 一定 acknowledge；reviewer 看到诚实回应会更愿意 accept。
5. **少即是多**：每条 reviewer 意见的回应控制在 1 段（≤120 词）；过长会稀释关键论点。

---

## 2. 4 类标准回应模板

> 模板已与 `positioning_brief.md` §3 共用核心句；rebuttal 时复制 + 微调。

### Type A — 对方法新颖性的质疑

```
We thank R# for raising this point. HDMM is differentiated from {baseline-family}
along {value / retention / retrieval / revision} dimension: while {baseline} models
{their angle}, HDMM explicitly couples {our angle}. This is supported by Table {N}
under same-runner protocol with consistent gains of {x.x} pp over PPR / proxy.
```

### Type B — 对 baseline fidelity 的质疑（MiniLM / OpenIE）

```
We thank R# for the careful read. As disclosed in footnote {fn_embed} and
Appendix §A, our trio uses MiniLM-L6-v2 in a same-runner protocol; we report
relative gains under this shared protocol rather than absolute parity with the
HippoRAG 2 paper, which uses NV-Embed-v2. We will further clarify this in the
final version.
```

### Type C — 对 LongMemEval postgt 的质疑

```
postgt is a strict tightening of the original gold support set, applied uniformly
to PPR / H2-proxy / HDMM. We disclose this in footnote {fn_longmem_postgt_main}
and Appendix §B; the loose-GT comparison is preserved in the appendix table for
protocol-delta transparency. The relative gain pattern is consistent across both
gold settings.
```

### Type D — 对 extension-only benchmark 的质疑（LoCoMo / LaMP-QA）

```
We do not claim canonical SOTA on {LoCoMo / LaMP-QA}; Table 2 is labeled
"extension-only" and reports same-runner relative gains over PPR / H2-proxy under
our retrieval adaptation. The adaptation rules are documented in Appendix §C and
in docs/rebuttal/{bench}/evidence.md.
```

---

## 3. 24h 反驳证据准备清单

> 投稿后立即由 #5 维护：每个潜在质疑都对应一条"24h 内可复现"的证据脚本。

| 质疑类型 | 证据脚本 | 预计执行时间 | Owner |
|---|---|---|---|
| baseline 复现质疑 | `experiments/calibrate_baselines.py` | < 6h | #4 |
| official trio 数字质疑 | `experiments/summarize_official_bench.py --gate-deltas` | < 1h | #4 |
| LongMemEval postgt 质疑 | postgt vs loose 一行复现 | < 4h | #3 |
| LoCoMo / LaMP-QA 质疑 | 100k 改编一行复现 | < 4h | #3 |
| ablation 质疑 | 4 条 ablation 任意一条 rerun | < 6h | #3 / #4 |
| 第二 backbone 质疑 | Llama-3.1-8B 一行 | < 6h | #4 |

---

## 4. 评分维度回应优先级（EMNLP 6 维度 / NeurIPS 通用）

| 维度 | 优先级 | 主要负责人 |
|---|---|---|
| Soundness | P0 | #5 + #4 |
| Excitement / Significance | P0 | #2 + #1 |
| Reproducibility | P0 | #4 + #3 |
| Substance / Novelty | P1 | #2 + #5 |
| Meaningful Comparison | P1 | #5 + #4 |
| Clarity | P2 | #2 |

P0 维度任一被打 ≤2/5：72h 内必须给出实质性反驳 + 数字证据；不许只放修订承诺。

---

## 5. 文体守门

- 不使用"obviously"、"clearly"、"of course"等容易激怒 reviewer 的词。
- 不与 reviewer 在情绪上对抗；只在数字与协议上对抗。
- 每段开头先 thank，再回应；结尾给出修订承诺（行号或附录小节号）。
- 全部 rebuttal 篇幅按会议 limit 严格执行；如超出，#1 决定割舍哪条质疑（按 P0/P1/P2 倒序）。

---

## 6. 时间窗

| 阶段 | 时长 | 行动 |
|---|---|---|
| 收到评审 ~ +24h | 24h | #5 拆解所有 reviewer 意见，分到模板 A/B/C/D；标 P0/P1/P2 |
| +24h ~ +72h | 48h | #3 / #4 跑必要的 24h 反驳证据；#2 起草 rebuttal 第一稿 |
| +72h ~ deadline-24h | 视会议而定 | #5 主笔润色；#1 第一次审稿 |
| deadline-24h ~ deadline | 24h | #1 终审签字；提交 |

---

## 7. 失败应对

- 如收到 desk reject 或被指数据造假：触发 D-级危机；#1 召集全员 24h 内做完整 fidelity audit；视情况转 NeurIPS 备投或撤稿。
- 如 P0 维度全部 ≤2/5：#1 评估是否 withdraw + 转 NeurIPS。

---

## 8. 版本

- 2026-04-18 v1：初版 rebuttal 政策；覆盖 4 类标准回应、24h 证据清单、6 维度优先级、时间窗、失败应对。
