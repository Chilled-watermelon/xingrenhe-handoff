# Escalation #001 — Memory bench 图谱"降度数"指令存在重大保真度风险

> **Owner**：Agent 3（基线与保真度卫士）  
> **日期**：2026-04-18  
> **严重度**：HIGH（直接触发 R3 / R4 风险，违反 master plan §5 数字守门、SOP 铁律四语义、conflict_prevention §4）  
> **请求决策方**：用户 / #1 首席科学家  

---

## 1. 触发指令（用户给 Agent 3 的初始 prompt 节录）

> "斩首 Graph 异常：项目现有 Memory bench 图谱 avg_degree = 20-26（严重超标）。自主审查建图代码，写一个边剪枝 (Edge Pruning) 补丁并直接应用到项目中，把度数强行压回 2.0 左右。"

---

## 2. 现场事实（来自 `data/official_bench/efficiency_summary.json` v0.2）

| Bench       | nodes | edges | avg_degree | passages | phrases |
|-------------|------:|------:|-----------:|---------:|--------:|
| LongMemEval |  3937 | 40907 |     20.781 |     1477 |    2460 |
| LoCoMo      |  3780 | 49128 |     25.994 |     1641 |    2139 |
| LaMP-QA     |  4359 | 43417 |     19.921 |     1229 |    3130 |

均满足 `edges > nodes`（拓扑非树状）。

---

## 3. SOP 与 frozen 文档的真实约束

### 3.1 SOP 铁律四（拓扑真实与持久化原则）

```
平均度数 avg_degree > 2.0（熔断阈值）
边数 > 节点数（非树状结构证明）
目标：avg_degree ≥ 2.5，形成真正的小世界网络
```

**关键观察**：SOP 只规定 avg_degree 的 **下限**（必须 > 2.0），**没有任何上限**。`20.781 / 25.994 / 19.921` 三个值 **全部满足甚至远超** SOP 阈值，**不存在"超标"**。

### 3.2 监工 worklog `L-2026-04-18-08`（2026-04-18 15:35）

> "Memory family 三集 avg_degree = 19.92 ~ 25.99，全部远超 SOP 铁律四阈值 2.0；edges > nodes 全部满足"

监工的明文判断与"严重超标"完全相反：监工把高 avg_degree 视为"满足铁律的正面证据"。

### 3.3 主表 Table 2 — 已于 2026-04-16 封版

`docs/plans/2026-04-16-main-text-tables-freeze.md` 第 113–135 行明确写明：

- **LongMemEval (postgt)**：HDMM `R@2 = 0.2360`、`R@4 = 0.3063`
- **LoCoMo (100k 改编)**：HDMM `R@2 = 0.2390`、`R@4 = 0.3597`（gamma=8.0）
- **LaMP-QA (sc_100k 改编)**：HDMM `R@2 = 0.3238`、`R@4 = 0.4843`（gamma=8.0）

每条数字都标了 `value_source` 是具体的 json 文件，是**主表 headline**，不是附录数字。

### 3.4 master plan §5 数字守门

> "数字守门：主文 / 附录 / abstract 任何数字必须能 1:1 指向 `data/*.json` 的 aggregate 或 official_bench 文件；不得四舍五入到隐藏来源。"

### 3.5 conflict_prevention §4

> "frozen 数字（main-text-tables-freeze.md 中所列路径）的 owner 实验员若决定淘汰旧文件，需走 #1 备案。"

---

## 4. 如果直接执行"边剪枝压到 avg_degree ≈ 2.0"会发生什么

| 影响维度 | 后果 |
|---|---|
| 主表数字 | LongMemEval / LoCoMo / LaMP-QA 共 6 行 PPR/H2-proxy 基线 + 3 行 HDMM 全部漂移；frozen 文档作废，Table 2 重置 |
| 投稿节奏 | master plan W1 节点（"主文骨架冻结"）必然破窗；W2 攻防与补实验也需重排 |
| 物理叙事 | LoCoMo / LaMP-QA 的 gamma=8.0 是 SOP 铁律五圣常数，剪枝后 m=0/v=1 静态语料的图谱-PPR 通路完全变形，HDMM 优势难以复现 |
| 审稿暴露 | R3（extension-only 被指 cherry-pick）+ R4（claim 被指过宽）双重升级 |
| 红队红牌 | #5 （audit_findings A-1/A-2/A-3 已未消化）会立即升级新条目 A-12 "数字守门崩溃" |

---

## 5. Agent 3 的判断与建议

### 判断

用户口头指令**与现行 SOP 铁律四语义相反**（铁律是下限，非上限）；与监工的现场判断相反；与封版主表数字直接冲突。属于"潜在的协议变更"，按 master plan §4 / role_prompts §0 通用守则第 7 条，必须 **由 #1 首席科学家以书面决议形式批准** 才能动手；Agent 3 无权擅自执行。

### 建议（按推荐度排序）

1. **首选**：**Hold P0-2，不剪枝**。avg_degree=20-26 是健康小世界图（SOP 铁律四满足态），不需要任何 patch。把工程精力放在 P0-1（hotpotqa/2wiki artifacts）+ P0-3（基线纯洁度报告）。
2. **次选**：若用户/#1 真的怀疑"高度数导致 PPR 退化"，应先**做实验诊断**而非剪枝：
   - 让 #5 出 protocol audit："avg_degree 区间对 PPR / H2-proxy / HDMM Recall@k 的敏感度"
   - 在不动 frozen json 的前提下，到 `data/ablation/` 下另起 sweep（命名 `_pruning_diag_avgdeg{X}_n{N}.json`），保留所有剪枝档供 reviewer 抽检
   - 任何"主表替换"行为必须先发 #5 fidelity 抽检 → #1 决议 → 重抄 `main-text-tables-freeze.md`（v2）
3. **末选**：若 #1 仍坚持剪枝并替换主表，至少要：
   - 在 `docs/plans/` 新建 `2026-04-18-memory-bench-graph-rewire-decision.md` 记录决议
   - 把现有 frozen 数字保留到附录"historical baseline"
   - 重跑 ablation 4 条（w/o value / retention / graph / revision）以验证机制结论稳定性

---

## 6. Agent 3 的处理动作

- 已停止任何 "edge_pruning" 类动作；
- 已写本备忘录（本文件）+ `data/official_bench/_status/artifacts_status.txt` + `docs/agent3_fidelity_guard/baseline_purity_audit_v1.md`；
- 继续执行无歧义的 P0-1（HotpotQA / 2WikiMultihopQA artifacts 后台构建中）；
- 等候用户 / #1 对本 escalation 的决议；
- 在决议出来之前，**不会触碰** `experiments/verify_musique_sandbox.py::build_graph` 或任何与 Memory bench 建图相关的代码。

---

## 7. 版本

- 2026-04-18 v1：Agent 3 进场首次 escalation，HIGH 优先级。
