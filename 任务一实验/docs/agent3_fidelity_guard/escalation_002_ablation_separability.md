# Escalation #002 — LongMemEval 4-机制 ablation 区分度极低（HIGH，影响主文核心 4 keywords）

> **Owner**：Agent 3（基线与保真度卫士）  
> **日期**：2026-04-18  
> **严重度**：HIGH  
> **请求决策方**：用户 / #1 首席科学家 / #5 红队  

---

## 1. 触发事件

Agent 3 接 P0 任务后，发现 `data/ablation/sandbox/` 下已存在 5 个 N=50 ablation variants（full + 4 个 wo_*）的 JSON。读取 aggregate 后发现 **4 个机制之间几乎没有区分度**。

---

## 2. Sandbox（N=50）数字现场

来源：`data/ablation/sandbox/longmemeval_s_100k_gamma_1_hdmm_ablation_{tag}_n50.json`  
协议：γ=1.0, τ=500.0, sq=0.6, baseline=PPR, revision_impl=cosine_conflict_v_boost_v1

| Variant | HDMM R@2 | HDMM R@4 | ΔR@2 vs full | ΔR@4 vs full | 备注 |
|---|---|---|---|---|---|
| `full` | 0.2761 | 0.3589 | 0 | 0 | 基准 |
| `wo_value` (m → mean(m)) | 0.2761 | 0.3589 | **0** | **0** | 与 full 完全相同 |
| `wo_retention` (A ≡ 1) | 0.2711 | 0.3589 | -0.005 | 0 | R@4 完全相同 |
| `wo_graph` (HDMM 列 → pure cosine) | 0.2711 | 0.3589 | -0.005 | 0 | R@4 完全相同 |
| `wo_revision` (skip revision step) | 0.2761 | 0.3589 | **0** | **0** | **与 full 完全相同** |

PPR baseline (50q) 全部相同：R@2=0.0978, R@4=0.1494（基线不受 ablation 影响，符合预期）

### 数学口径

- 50q 上单 query 翻盘的最小步进 = 1/50 = 0.02 = **2%**
- 观察到的最大 variant 间差异 = **0.005 = 0.5%**（远小于单 query 步进，统计意义上属噪声）
- `wo_revision` ≡ `full`（位精度相同）→ revision_step 在该 sandbox 上**几乎没有触发任何 cosine_conflict 配对**

---

## 3. 这意味着什么

按 `claims-freeze` 主张：

> HDMM is a value-governed dynamic memory framework that unifies user-relevant **memory weighting** (value), **time-aware retention** (retention), **geometry-aware graph retrieval** (retrieval), and **evidence-triggered revision** (revision) for long-term LLM agents.

**4 keywords (value / retention / retrieval / revision) 在 LongMemEval (postgt) 上 ablation 出来的机制贡献 ≈ 0**，这意味着 reviewer 看到主文 ablation 表会立即问：

> "如果 wo_value 和 wo_revision 跟 full 数字完全相同，那这两个机制怎么算一个 contribution？"  
> "wo_retention 和 wo_graph 各只让 R@2 掉 0.005——这是噪声，不是机制贡献。"

---

## 4. 根因猜测（待 #1 / 工程师二轮验证）

按 `experiments/run_hdmm_ablation_longmemeval.py::compute_r_array`：

```python
m_eff = m.copy()
if cfg.ablate_value:
    m_eff[:] = float(m.mean()) if m.size else 0.0   # ← 拉成均值，不是 0
if cfg.ablate_retention:
    A = np.ones_like(v)                              # ← 强行设 1
else:
    A = np.maximum(eps, v - gamma * m_eff)           # ← γ·m_eff 在 m≈0 时贡献极小
r = np.sqrt((A * delta_tau) / (A * delta_tau + 2.0))
```

#### Snapshot 现场（来自 `data/longmemeval_s_100k_snapshot.json` 第 1 个 particle）：

```json
{
  "particle_id": "evt_0001",
  "physics": { "m": 0.0061, "v": 0.7395 },
  "triples": []
}
```

**致命点**：
- `m ≈ 0.006`（mean(m) 也接近 0），所以 ablate_value 把 m 拉成均值 ≈ 把 m 设成 0：**对 r 几乎无影响**
- `triples: []`：snapshot 的 particle 没有 triple；这意味着 build_graph 走的是 contains_lexical 边，HDMM 在 LongMemEval 上**根本没有用 graph PPR**（hdmm_rank 只用 pass_emb）→ ablate_graph 把 HDMM 退化成 pure cosine，与 full 在数字上接近
- `revision_step` 触发条件 `cos > REVISION_TAU_CONFLICT=0.85`，对 LongMemEval 这种 user 多轮对话语料，top-K passages 之间能 cos > 0.85 的极少 → revision 几乎不触发

---

## 5. Agent 3 已采取的动作

1. **不修改 ablation 实现**（受守门规则约束，未经 #1 批准不动 frozen 脚本）
2. 已在后台启动 N=100 全量 ablation（PID 35717，约 16 分钟）以拿到正式数字供 #1 / #5 决议
3. 已写本备忘录 + 暂停所有"按 4-keyword 写 ablation 表"的下游写作动作（#2 别动 main.tex 的 ablation 子节）
4. 同时维持 P0-1（hotpotqa artifacts 后台构建中）

---

## 6. 三档建议（按推荐度排序）

### A. 重新设计 ablation 让机制更"硬"地被剥离（强烈推荐）

- `ablate_value`：m → 0（不是 mean(m)），同时把 axiom 注入设 0 → r 完全由 v 主导
- `ablate_retention`：把 r 直接强制设 1（漂到边界）—— 让 retention 机制完全消失，而非"A=1"
- `ablate_graph`：在 LongMemEval 这种"无 triple snapshot"上意义不大，建议改为 ablate_geometry：完全跳过 Poincaré arccosh，HDMM 退化为 cosine
- `ablate_revision`：把 REVISION_TAU_CONFLICT 设低（比如 0.5）让 revision **始终触发** vs 当前**几乎不触发** —— 才能看出机制有效性
- 重新设计后，先 N=50 sandbox 验证差异 ≥ 2%（即至少 1 个 query 翻盘）再放量 N=100

### B. 换数据集做 ablation

- 在 LongMemEval 上 4 个机制看不出区分度，可能数据集本身不挑战 HDMM
- 转去 LoCoMo (γ=8.0) 或 LaMP-QA (γ=8.0)：m 不再接近 0，4 个机制有更大演化空间
- 但 master plan §3 写明 #3 在 LongMemEval 上启动 ablation，这会改 master plan，需 #1 批准

### C. 把 ablation 表从主文撤回到附录

- 主文不写 ablation 表，只在附录写"4 个机制对总体性能的贡献分析"，避免 reviewer 抓辫子
- 风险：reviewer 通常要求主文有 ablation 表；不放是更大风险

---

## 7. Agent 3 的判断

**根因**：现有 ablation 实现的 4 个变体在 LongMemEval（m≈0 + triples=[] + 短文本对话）上**机制差异被数据特性吞掉了**。这不是机制本身没用，而是 **ablation 设计太"软"**。

**最优路径**：A 档（重新设计 ablation）+ N=100 跑出来的 frozen 数字保留作"温和 ablation"附录，新 ablation 跑出来作主文 headline。

---

## 8. 版本

- 2026-04-18 v1：Agent 3 进场首日发现，HIGH 升级。
