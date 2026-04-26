# 基线纯洁度审计 v1（PPR / HippoRAG2 proxy ↔ HDMM 物理参数渗漏 diff）

> **Owner**：Agent 3（基线与保真度卫士）  
> **日期**：2026-04-18  
> **目的**：核查 PPR、HippoRAG2 proxy 两条基线的运行链路中是否有 HDMM 私有"魔法参数"（γ=8.0 / μ=1.0 / v_max=1.0 / λ_v=0.3 / ε=1e-4 / 公理 m / 速度 v / Poincaré 半径 r 等）泄漏。  
> **结论**：**PASS**（v1 静态扫描层面）。三套 PPR/H2-proxy 实现常数完全一致，未见 HDMM 物理参数侵入；附 1 项软风险待 Agent 3 后续在 LongMemEval ablation 端做动态 diff。

---

## 1. 审计范围

| 文件 | 角色 | Memory family 用 | Multi-hop trio 用 |
|---|---|---|---|
| `experiments/verify_musique_sandbox.py` | LongMemEval / LoCoMo / LaMP-QA 实际 runner（被 `run_hdmm_ablation_longmemeval.py` 复用） | ✅ | ✗ |
| `experiments/run_hdmm_on_hipporag2_bench.py` | official multi-hop trio runner（被 `instrument_efficiency_bench.py` 复用） | ✗ | ✅ |
| `experiments/calibrate_baselines.py` | Task 1 时期的旧基线对照（128k Paul Graham） | ✗ | ✗ |

---

## 2. 关键常数三方对照（PPR / H2-proxy）

| 常数 | verify_musique_sandbox.py | run_hdmm_on_hipporag2_bench.py | calibrate_baselines.py | 一致？ |
|---|---|---|---|---|
| `PPR alpha` | `0.85` (默认参) | `PPR_ALPHA = 0.85` | `PPR_ALPHA = 0.85` | ✅ |
| `seed_topk` (PPR) | `seed_topk=8` | `seed_topk=8` (函数签名默认) | — | ✅ |
| `HIPPO_TRIPLE_SEED_K` | `5` | `5` | `TRIPLE_SEED_K = 5` | ✅ |
| `HIPPO_PHRASE_SEED_K` | `5` | `5` | `PHRASE_SEED_K = 5` | ✅ |
| `HIPPO_PASSAGE_WEIGHT` | `0.05` | `0.05` | `PASSAGE_WEIGHT = 0.05` | ✅ |
| `HIPPO_SYNONYM_THRESH` | `0.85` | (未启用 synonym) | `SYNONYM_THRESH = 0.85` | ✅ |
| 嵌入维度 | 384 (MiniLM-L6-v2) | 384 (MiniLM-L6-v2) | 384 (MiniLM-L6-v2) | ✅ |

**结论 1**：三套 PPR/H2-proxy 用的是同一组超参，与 HippoRAG 2 论文 §6.2 的 default 设定吻合。

---

## 3. HDMM 物理参数侵入扫描

对每个文件 grep 以下 token，统计仅在 `hdmm_*` 函数体内的命中数（不能出现在 `hipporag_ppr` / `hipporag2_proxy` 中）：

| Token | run_hdmm_on_hipporag2_bench.py | verify_musique_sandbox.py | calibrate_baselines.py |
|---|---|---|---|
| `gamma` | 仅 `hdmm_rank` (γ=1.0 默认) | 仅 `hdmm_rank` (γ=8.0) + 主驱 | 0 |
| `delta_tau` / `tau` | 仅 `hdmm_rank` | 仅 `hdmm_rank` | 0 |
| `eps_smooth` / `eps_s` | 仅 `hdmm_rank` | 仅 `hdmm_rank` | 0 |
| `s_q` / `r_q` (Poincaré) | 仅 `hdmm_rank` | 仅 `hdmm_rank` | 0 |
| `arccosh` | 仅 `hdmm_rank` | 仅 `hdmm_rank` | 0 |
| `m_axiom` / `0.7\s*\*` / `0.3\s*\*` | 0 | 0 | 0 |

**结论 2**：HDMM 物理参数严格隔离在 `hdmm_rank` 函数体内，**未见任何渗漏**到 PPR / H2-proxy。SOP 铁律五（公式纯洁原则）满足。

---

## 4. γ 在两套 runner 中差异说明

| Runner | γ | 解释 |
|---|---|---|
| `run_hdmm_on_hipporag2_bench.py` (multi-hop trio) | **1.0** | 静态语料 `m=0, v=1` ⇒ `A = max(ε, v - γ·m) = 1`，γ 仅引起 ranking-equivalence；frozen 文档脚注 `fn_gamma_sq_official` 已说明 |
| `verify_musique_sandbox.py` (Memory bench) | **8.0**（LoCoMo / LaMP-QA） / **1.0**（LongMemEval） | 公理共振 `m≠0`，γ=8.0 是 SOP 铁律五圣常数；LongMemEval γ=1.0 已在 `2026-04-13-paper-claims-freeze.md` & `2026-04-15-longmemeval-postgt-protocol.md` 中以脚注形式封定 |

**结论 3**：γ 差异不是污染，而是协议设计；frozen 文档已经把 γ=1.0 vs γ=8.0 的来源写清；不需 patch。

---

## 5. 软风险（待动态 diff 验证）

`run_hdmm_ablation_longmemeval.py` 复用的是 `verify_musique_sandbox.py::build_graph`，但**该 build_graph 用的是 snapshot 文件而不是 OpenIE 缓存**——它直接读 `particles[i].triples` 字段中的 `(sub, rel, obj)` 三元组。这与 `build_bench_artifacts.py` 走的"corpus + OpenIE → graph"路径**不同源**，但都满足 SOP 铁律四 (avg_degree > 2.0)。

| 路径 | 输入 | 三元组来源 | 适用 bench |
|---|---|---|---|
| A | corpus + OpenIE 缓存 | extracted_triples (file) | official multi-hop trio (musique/hotpot/2wiki) |
| B | snapshot.json | particles[i].triples (per-particle) | Memory bench (LongMemEval/LoCoMo/LaMP-QA) |

两者**不冲突**；但若审稿质疑"为什么 Memory bench 不用 OpenIE 缓存而 multi-hop 用了"，需要在 protocol delta 附录里加一节解释（见 R1 风险）。

---

## 6. 行动结论

- ✅ **基线纯洁度 v1 通过**：PPR / H2-proxy 实现链路无 HDMM 渗漏，SOP 铁律五满足。
- ⚠️ **不建议**任何"剪枝/降度数"动作（详见 `escalation_001_avg_degree_pruning.md`）。
- 🔧 **下一步（v2）**：等 hotpotqa / 2wiki artifacts 完成后，再做一次"在三个 multi-hop bench 上 PPR Recall@5 与 H2-proxy Recall@5 的复跑一致性"动态核查（容差 < 0.5%），把 v1 的静态结论变成动态结论。

---

## 7. 版本

- 2026-04-18 v1：Agent 3 静态 diff，结论 PASS。
