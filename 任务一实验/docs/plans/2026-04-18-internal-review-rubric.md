# #5 内部红队评分评审 Rubric（Internal Review Rubric）

> 维护人：#1 首席科学家  
> 使用人：#5 Reviewer / Red Team  
> 用途：给 #5 一把统一标尺，保证每轮 review 可对比；对接 go-no-go-matrix 的 D7 维度。  
> 关联：`docs/plans/2026-04-18-go-no-go-matrix.md`、`docs/plans/2026-04-18-rebuttal-policy.md`、`docs/story_one_pager.md`、`docs/positioning_brief.md`

---

## 1. 6 个评分维度（EMNLP 标准 + NeurIPS 兼容）

| 维度 | 定义 | 主要看什么 |
|---|---|---|
| Soundness | 方法、实验、分析的技术可靠程度 | SOP 铁律是否遵守；基线是否 fidelity；数字是否 1:1 |
| Excitement / Significance | 是否让 reviewer 觉得"有意思、值得记住" | 故事线、4 关键词是否传达；contribution 是否明确 |
| Reproducibility | 复现难度与成本 | json 路径是否唯一；协议是否公开；脚本是否可跑 |
| Substance / Novelty | 相对现有工作的真正贡献 | positioning_brief 中的区分度是否在主文体现 |
| Meaningful Comparison | baseline 是否充分且公平 | 7 类 baseline family 是否覆盖；same-runner 是否披露 |
| Clarity | 写作与呈现 | 术语是否一致；图表是否自明；段落是否服务 narrative |

---

## 2. 5 级评分（每维度）

| 分数 | 含义 | 判据示例 |
|---|---|---|
| 5 | outstanding | 全维度无瑕疵，超越典型同会论文上四分位 |
| 4 | strong accept | 有 1–2 个小瑕疵，不影响 claim |
| 3 | borderline accept | 存在可接受的 limitation，但 claim 能站住 |
| 2 | borderline reject | 存在实质性 limitation 或 claim 过宽 |
| 1 | strong reject | 存在明显错误、造数、或无法复现 |

---

## 3. 每维度的加减分项（#5 打分时必须对照）

### 3.1 Soundness

- +：数字 1:1 能追到 `data/*.json` 的 `aggregate`（抽检 ≥4 行均一致）
- +：SOP 六大铁律逐条合规（见 `HDMM_EXPERIMENTAL_SOP.md`）
- +：fidelity 披露完整（MiniLM / 启发式 OpenIE / postgt / extension-only 都有脚注）
- −：任一主表数字不一致 → 打 1
- −：基线 strawman（Core Memory 限 500 tokens、archival 搜索被关闭等）→ 打 1
- −：公式出现无来源加权（如 0.7×m + 0.3×ppr）→ 打 1

### 3.2 Excitement / Significance

- +：5 行故事 narrative 清晰可复述
- +：4 关键词 value/retention/retrieval/revision 在 abstract 与 intro 都出现
- +：contribution 3 条明确
- −：dynamic update 喧宾夺主（被写成主 claim）→ 扣 1
- −：物理隐喻出现在 abstract / intro → 扣 1

### 3.3 Reproducibility

- +：每张表能指到 **单一 json** 或 remote 副本
- +：`run_all_bench.sh` 可一键复现
- +：evidence.md 6 份齐全，每份包含 aggregate / 命令 / 锚点 / protocol_note
- −：主表数字需要跑 > 30 分钟才能复现 → 扣 1
- −：任一 json 缺失 → 打 ≤2

### 3.4 Substance / Novelty

- +：positioning_brief 中的区分度在 related work 段落末体现（每段都有"和 HDMM 不同是"一句）
- +：ablation 至少 4 行，覆盖 4 关键词
- +：第二 backbone 至少一行，证明非 backbone-bound
- −：方法节没有 dynamic vs static 的清晰对比 → 扣 1
- −：没有任何机制分析 → 扣 1

### 3.5 Meaningful Comparison

- +：7 类 baseline family 在主表 + 附录合计都有代表
- +：same-runner 协议明确披露
- +：memory family 覆盖 summary / production / graph / OS-style 全部
- −：缺 Mem0 / MemoryOS 或 HippoRAG2 → 扣 1
- −：baseline 全部只在单一 benchmark 上比 → 扣 1

### 3.6 Clarity

- +：术语使用与 glossary 一致
- +：Figure 1 / Figure 2 自明（见 narrative-figure-spec）
- +：每节首段给出"本节要说的 1 句话"
- −：术语在文内不一致（如 value / importance / weight 混用）→ 扣 1
- −：图表无 caption 或 caption 未指向数字来源 → 扣 1

---

## 4. 总分与决策对接

| 6 维度算术均值 | 决策建议（对接 go-no-go D7） |
|---|---|
| ≥ 4.0 | PASS；建议 GO |
| 3.5–3.9 | PASS；建议 GO |
| 3.0–3.4 | WARN；建议 HOLD sprint |
| 2.5–2.9 | FAIL；建议 TURN 转 NeurIPS |
| < 2.5 | FAIL；建议 withdraw 重做 |

> 特殊规则：任一维度 ≤ 2，即使均值 > 3，D7 一律标 WARN 或 FAIL（取较严）。

---

## 5. 评审输出模板（`docs/review/review_v{N}.md` 必含）

```
# HDMM 内部模拟评审 v{N}
- 评审人：#5
- 评审时间：YYYY-MM-DD HH:MM
- 评审对象：main.pdf @ commit/快照 {标识}

## 分维度评分
| 维度 | 分数 | 依据摘要 |
|---|---|---|
| Soundness | x/5 | ... |
| Excitement | x/5 | ... |
| Reproducibility | x/5 | ... |
| Substance | x/5 | ... |
| Meaningful Comparison | x/5 | ... |
| Clarity | x/5 | ... |

## 总分与对接 D7
- 均值：x.x
- D7 建议：PASS/WARN/FAIL
- 整体建议：GO / HOLD / TURN

## Top-10 具体修改建议
1. ...
2. ...
...

## 建议 rebuttal 储备条目（如已在投稿后）
- ...
```

---

## 6. 反利益冲突条款

- #5 不得事先阅读 #2 的自我评估；必须独立打分。
- #5 不得在评审中修改 main.tex；只写建议。
- #5 不得为了"让 D7 好看"放水；与 D1–D6 比对若出现矛盾，#1 重新审。

---

## 7. 版本

- 2026-04-18 v1：初版 rubric；与 go-no-go-matrix 同步。
