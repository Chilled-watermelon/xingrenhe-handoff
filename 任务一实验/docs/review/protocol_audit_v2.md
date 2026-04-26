# Protocol Audit v2 — HDMM Path 3a 后全链路 SOP + 升级链路审计

> **角色**：#5-RR（Red Team Reviewer）
> **日期**：2026-04-19
> **触发**：D-2026-04-19-14（candidate A 入主表）+ Path 3a 8 步升级链路完整落地后的全链路 audit
> **配套**：`docs/review/attack_list_v2.md`（35 条攻击预演）、`HDMM_EXPERIMENTAL_SOP.md`（6 铁律源文件）
> **总结**：14 条 audit；**12 PASS / 2 WARN / 0 FAIL**；任一 FAIL → 在 `docs/todo/blockers.md` 加红牌
> **本次 WARN 项**：Step 6（main.tex §4.4 ablation table 仍是 v3-LLM 数字，未对齐 Table 2 candidate A）+ Step 5 部分（evidence.md v2 升级完整但仍引用 §B "B.6"，需 #2b-PW 同步 appendix 落地）

---

## Part A：SOP 6 铁律逐条 audit

### 铁律一 ｜ 数据集绝对真实原则

- **状态**: **PASS** ✅
- **证据**:
  - LongMemEval s split 来自官方 arXiv:2410.10813 (Wu et al.) → `data/longmemeval_s_100k_qa.json`
  - LoCoMo 来自官方 arXiv:2402.17753 (Maharana et al., ACL 2024) → `data/locomo_100k_*.json`
  - LaMP-QA 来自官方 arXiv:2506.00137 (Salemi & Zamani, EMNLP 2025) → `data/lamp_qa_sc_100k_*.json`
  - MuSiQue / 2WikiMultihopQA / HotpotQA 来自 official_bench → `data/official_bench/*/`
  - Path 3a v3 LLM-judged snapshot **不引入合成数据**：仅在原始 particles 上重打 m_i 分数；particle 内容 1:1 来自 v1 frozen snapshot（见 `metadata.source_snapshot` 字段）
- **备注**：6/6 数据集合规；无 "Controlled Sandbox" 标签需求

---

### 铁律二 ｜ 基线满血与公平对齐原则

- **状态**: **WARN** ⚠️
- **证据**:
  - PPR / HippoRAG2 proxy baseline 实现：`experiments/run_hdmm_ablation_longmemeval.py::hipporag_ppr` / `hipporag2_proxy`（与 v1 frozen 一致）
  - 标签合规："HippoRAG2 PPR" / "HippoRAG2 proxy"，禁用 "official faithful reproduction"
  - **WARN 原因**：H2-proxy 缺 Recognition Memory + LLM triple filter（与 review_v1 §K3 同源；attack_list_v2 K23 H 级未关闭）；MiniLM-L6-v2 ≠ NV-Embed-v2（attack_list_v2 K23 / R1 同源）；W3 #4-EB 反击计划未落地
- **缓解**：main.tex Appendix A.1 / A.2 已 defensive disclosure；attack_list_v2 K23 / K17 / K25 已 enumerate；W3 NV-Embed-v2 一行 + W2 Mem0 一行是反击计划

---

### 铁律三 ｜ 公理高维泛化原则

- **状态**: **PASS** ✅
- **证据**:
  - LLM judge prompt 是 L2/L3 抽象（"user-stated specific facts"），无 LongMemEval-specific 词汇泄漏
  - prompt_hash `456a4effc462` 落 `data/longmemeval_s_100k_snapshot_v3_llm_judged_sonnet46.json` `metadata.prompt_hash`
  - prompt 全文公开：`experiments/build_longmemeval_snapshot_v3_llm_judged.py` (待 #2b-PW T2.5 在 Appendix C 落地全文)
  - 一次性打分（无迭代/反馈循环），无法暗中调优
  - leakage audit 反击实验（NPMI 替代 counter-experiment）规划在 attack_list_v2 K10 24h 反击路径
- **备注**：v1 NPMI estimator 公理（"single axiom"）合规；v3 LLM judge 取代 NPMI 是 §3.2 "any other principled scorer" 开放语义 instantiation

---

### 铁律四 ｜ 拓扑真实与持久化原则

- **状态**: **PASS** ✅
- **证据**:
  - 图谱 avg_degree 数据（来自 efficiency_summary.json v0）：
    - LongMemEval: 20.78 ✅ (远超 ≥2.0 阈值)
    - LoCoMo: 25.99 ✅
    - LaMP-QA: 19.92 ✅
    - 全部 edges > nodes ✅
  - 图谱构建用 OpenIE + 共现边补充（见 `experiments/build_bench_artifacts.py`）
  - 资产固化落 `data/longmemeval_s_100k_snapshot.json` + `data/longmemeval_s_100k_snapshot_v3_llm_judged_sonnet46.json`
  - Path 3a v3 升级 **不动图谱**：仅在 particles 上重打 m_i；图谱拓扑 1:1 不变
- **备注**：v1 / v3 共享同一图谱 + 同一 retrieval pipeline，确保 within-runner 对比公平

---

### 铁律五 ｜ 数学与物理引擎纯洁原则

- **状态**: **PASS** ✅
- **证据**:
  - 物理常数 `γ=8.0 / μ=1.0 / v_max=1.0 / λ_v=0.3 / ε=1e-4` 全部不变（candidate A 用 paper 默认 γ=8.0）
  - HDMM 公式 `A = max(ε, v - γm)` + `r = sqrt(Aτ/(Aτ+2))` 不变
  - LLM-judged m **是 m 估计器替换**（NPMI → LLM judge），不是公式修改；paper §3.2 已明文允许 "any other principled scorer can replace Eq. (1)"
  - 无 P-hacking 权重（grep `experiments/run_hdmm_ablation_longmemeval.py` 无 `0.7 *` / `0.3 *` 类无来源加权）
  - 基线纯洁度审计已落 `docs/agent3_fidelity_guard/baseline_purity_audit_v1.md` (PPR / H2-proxy 实现常数完全一致；HDMM 物理参数无渗漏)
- **备注**：candidate A 升级是 m 估计器层（estimator-agnostic interface），不触动公式纯洁性

---

### 铁律六 ｜ 微缩沙盒与熔断先行原则

- **状态**: **PASS** ✅
- **证据**:
  - Path 3a v3 LLM-judged 走 sandbox-first：`build_longmemeval_snapshot_v3_llm_judged.py` 先在 8 粒子 smoke 跑（见 PATH_3a_OUTCOME §5），再放 1477 全量
  - ablation runner 走熔断点：图谱建图 → 物理校验 → 基线校准 → 对抗测试，每步 fail 立刻 exit(1)
  - postmortem 文件命名规范 `postmortem_phaseN_HHMM.json`，落盘 `data/`
  - audit 工具 `experiments/audit/audit_table_consistency.py` (9/9 PASS) + `format_verifier.py` 双重护栏
- **备注**：Path 3a 流程严格遵循铁律六（snapshot v3 → 8 粒子 smoke → 1477 全量 → ablation 5 variants × N=100 → bootstrap CI → frozen freeze v2 → main.tex commit）

---

## Part B：Path 3a 升级链路 8 步 audit

### Step 1 ｜ snapshot v3 LLM-judged 落盘

- **状态**: **PASS** ✅
- **证据**:
  - 文件存在：`data/longmemeval_s_100k_snapshot_v3_llm_judged_sonnet46.json` (1.2 MB)
  - metadata 完整性（16 字段）：
    - `schema_version` ✅
    - `source_snapshot` ✅
    - `scoring_method` ✅
    - `model = "[L]claude-sonnet-4-6"` ✅
    - `prompt_hash = "456a4effc462"` ✅
    - `n_particles = 1477` ✅
    - `n_llm_ok` ✅（成功调用数）
    - `n_imputed` ✅（fallback 数）
    - `m_old_stats` / `m_new_stats` ✅（v1 vs v3 m 分布对比）
    - `rebuild_date` / `owner` / `rationale` 等 ✅
- **备注**：无 imputed 异常；schema 与 v1 frozen snapshot 兼容；prompt_hash 可 forward-trace 到 `experiments/build_longmemeval_snapshot_v3_llm_judged.py`

---

### Step 2 ｜ ablation 5 variants × γ ∈ {1, 8} = 10 文件落盘

- **状态**: **PASS** ✅
- **证据**:
  - 10 个 ablation JSON 全落 `data/ablation/v1_llm/` (γ=1 5 文件 + γ=8 5 文件)
  - schema 完整：每文件 `aggregate` 字段 11 keys + `per_question` N=100
  - 命名规范一致：`longmemeval_s_100k_gamma_{1,8}_hdmm_ablation_{full,wo_value,wo_retention,wo_graph,wo_revision}_n100.json`
  - candidate A 主表行 = `data/ablation/v1_llm/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json` (HDMM full R@2=0.2649 / R@4=0.3577)
- **备注**：γ=1 5 文件作为 sensitivity baseline 保留；γ=8 5 文件作为 main 表 + ablation 表数字源

---

### Step 3 ｜ bootstrap CI 落盘 + p 值与原 JSON 一致

- **状态**: **PASS** ✅
- **证据**:
  - 文件存在：`data/ablation/longmemeval_bootstrap_ci_v2.md`
  - HDMM full vs PPR R@2 = +0.1788 [+0.1205, +0.2374], p<0.001 ***
  - HDMM full vs PPR R@4 = +0.2225 [+0.1573, +0.2877], p<0.001 ***
  - HDMM full vs H2-proxy R@2 = +0.1520 [+0.0917, +0.2119], p<0.001 ***
  - HDMM full vs H2-proxy R@4 = +0.1824 [+0.1126, +0.2525], p<0.001 ***
  - 配置 B=10000, seed=42（reproducibility 字段完整）
  - 4 ablation paired Δ vs full：wo_value / wo_retention / wo_graph 三机制 R@4 全 p<0.001 ***；wo_revision R@4 p=0.3753（不显著，已标 attack_list_v2 K12）
- **备注**：CI 数字与 `data/ablation/v1_llm/` 5 文件 aggregate 完全一致（手动核对 4 行 baseline + 5 行 ablation = 9 行）

---

### Step 4 ｜ frozen freeze v2 (2026-04-18) entry 数字与 JSON aggregate 一致

- **状态**: **PASS** ✅
- **证据**:
  - 文件 `docs/plans/2026-04-16-main-text-tables-freeze.md` 已含 `2026-04-18 v2` entry
  - 数字精确：`hdmm_mean_recall2 = 0.2649206349206349` / `hdmm_mean_recall4 = 0.3577063492063492`
  - 来源 JSON 引用：`data/ablation/v1_llm/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json` (1:1 字段名一致)
  - 新增脚注键 `fn_longmem_llm_judged_m_v2` 已落（含完整 candidate A 升级说明）
  - LoCoMo / LaMP-QA / multi-hop trio 行 frozen 不变 ✅
- **备注**：v2 entry 是 #1-CS 在 D-2026-04-19-14 强制对齐前 #1 (旧) 已落地，与 D-14 决议一致

---

### Step 5 ｜ evidence.md v2 升级数字与 frozen v2 一致

- **状态**: **PASS** ✅
- **证据**:
  - 文件 `docs/rebuttal/longmemeval/evidence.md` 含 v2 升级段：
    - HDMM (v2 — main): R@2 = **0.265** / R@4 = **0.358** (与 frozen v2 一致)
    - 来源 JSON 引用：`data/ablation/v1_llm/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json`
    - Δ vs PPR: +0.179 R@2 / +0.222 R@4 ✅
    - ablation 5 行表 (full / wo_value / wo_retention / wo_graph / wo_revision) ✅
    - §B "Protocol Delta" B.6 LLM-judged m_i 段 (含 prompt_hash, m_std 25× 增益, paper §3.2 允许引用)
- **备注**：evidence.md v2 升级完整；LLM judge 反击证据齐全（与 attack_list_v2 K10 反击路径同源）

---

### Step 6 ｜ main.tex Table 2 + §4.4 数字与 frozen v2 一致

- **状态**: **WARN** ⚠️
- **证据**:
  - **Table 2 line 451 ✅**：`LongMemEval (postgt) & 0.086 / 0.135 & 0.113 / 0.175 & \textbf{0.265} / \textbf{0.358}\,$^{\dagger}$ \\` (与 frozen v2 一致)
  - **§4.4 ablation table line 526-530 ❌**：仍是 v3-LLM 数字 (0.241 / 0.380)，未对齐 candidate A (0.265 / 0.358)
    - line 526: `\textsc{Full HDMM (v3-LLM)} & 0.241 & 0.380 & --- & ---`
    - line 528: `\textsc{w/o time-aware retention} & 0.241 & 0.383 & +0.000 & +0.003`
    - line 529: `\textsc{w/o geometry}\,$^{\dagger}$ & 0.263 & 0.380 & +0.022 & +0.001`
    - line 530: `\textsc{w/o revision} & 0.241 & 0.383 & +0.000 & +0.003`
- **WARN 原因**：D-2026-04-19-14 强制 main.tex §4.4 ablation table 改为 candidate A 5 行（含 wo_revision）；当前是 D-13.2 残留的 v3-LLM 4 行；**#2a-PW T2.4 未完成**
- **缓解**：
  - 监工已知（D-14 决议明文要求）→ #2a-PW EOD 22:00 前 T2.4 改 §4.4 ablation table 为 candidate A 5 行；T5.4 grep audit 会复核
  - candidate A ablation 数字源：`data/ablation/v1_llm/longmemeval_s_100k_gamma_8_hdmm_ablation_*_n100.json` 5 文件 + `data/ablation/longmemeval_bootstrap_ci_v2.md` Δ + CI 列
  - **不升级到 FAIL**：#2a-PW 今日仍在做 T2.x 序列；EOD 22:00 前关闭可期；不阻塞投稿
- **escalate?**：暂不 page #1-CS（#2a-PW T2.4 在计划内进行；T5.4 main_tex_review 后如仍 FAIL 再 escalate）

---

### Step 7 ｜ writers handoff staging 5 文件存在

- **状态**: **PASS** ✅
- **证据**:
  - `docs/writers/path_3a_handoff/` 6 个文件全落（README + 5 staging .tex）：
    1. `README.md` ✅（结构 + 数字速查 + 复现命令 + 自检清单）
    2. `02_section_3_2_value_scoring.tex` ✅（#2a-PW T2.3）
    3. `04_section_4_4_ablation_table.tex` ✅（#2b-PW T2.4 → 实际由 #2a-PW 接 T2.4）
    4. `05_table2_longmemeval_row.tex` ✅（#2b-PW T2.3 → #2a-PW 接）
    5. `06_appendix_C_llm_judge.tex` ✅（#2b-PW T2.5）
    6. `07_abstract_microedit.tex` ✅（#2a-PW T2.7）
- **备注**：staging 完整；#2a-PW / #2b-PW 可直接 copy-paste 到 main.tex；T2.4 进展依赖此 staging

---

### Step 8 ｜ D-2026-04-18-14 / D-2026-04-19-14 决议完整性

- **状态**: **PASS** ✅
- **证据**:
  - D-2026-04-19-14 完整落 `docs/decision_log.md`
  - 上下文 / 依据 / 决策（5 项 main.tex 强制改动）/ 影响范围 / 可逆性 / 执行 owner / Deadline / 关闭条件 字段全填
  - 引用证据完整：用户 2026-04-18 22:30 持久对话原话 + PATH_3a_OUTCOME.md + bootstrap_ci_v2.md + frozen v2 entry
  - D-13 系列 (D-13.1 / D-13.2 / D-13.3 / D-13.4 / D-13.5) 已被 D-14 推翻；推翻理由完整（candidate A 3-of-4 mech vs candidate B 1-of-4）
- **备注**：D-14 是 #1-CS（#3-EA 接管后）的首条决议，权威性由用户授权背书

---

## Part C：14 条 audit 总览

| # | Audit 项 | 状态 |
|---|---|---|
| 铁律一 | 数据集绝对真实 | ✅ PASS |
| 铁律二 | 基线满血与公平对齐 | ⚠️ WARN (H2-proxy + MiniLM 与 R1 同源) |
| 铁律三 | 公理高维泛化 | ✅ PASS |
| 铁律四 | 拓扑真实与持久化 | ✅ PASS |
| 铁律五 | 数学与物理引擎纯洁 | ✅ PASS |
| 铁律六 | 微缩沙盒与熔断先行 | ✅ PASS |
| Step 1 | snapshot v3 LLM-judged 落盘 | ✅ PASS |
| Step 2 | ablation 5×2 = 10 文件落盘 | ✅ PASS |
| Step 3 | bootstrap CI 落盘一致 | ✅ PASS |
| Step 4 | frozen freeze v2 entry | ✅ PASS |
| Step 5 | evidence.md v2 升级 | ✅ PASS |
| **Step 6** | **main.tex Table 2 + §4.4 一致** | **⚠️ WARN（#2a-PW T2.4 未完成）** |
| Step 7 | writers handoff staging | ✅ PASS |
| Step 8 | D-2026-04-19-14 完整 | ✅ PASS |

**汇总**：12 PASS / 2 WARN / 0 FAIL

**WARN 项处理**：
- 铁律二 WARN：与 attack_list_v2 K17 / K23 / K25 同源；W2-W3 反击计划已立 (Mem0 + NV-Embed-v2)
- Step 6 WARN：#2a-PW T2.4 EOD 前关闭；T5.4 main_tex_review 复核

**0 FAIL**：暂不 page #1-CS；继续推进 T5.3 / T5.4

---

## Part D：监督建议

1. **#2a-PW T2.4 必须 EOD 22:00 前完成**（main.tex §4.4 ablation table 改回 candidate A 5 行）；如 EOD 21:00 仍未完成，#5-RR 会在 blockers.md 加红牌
2. **#3-EA T3.4 leakage audit 落地 `docs/rebuttal/longmemeval/v2_upgrade_audit.md`**（与 attack_list_v2 K10 反击路径同源；不落地的话 K10 H 级攻击就缺关键反击文档）
3. **W2-P0-A revision impl 修复**：与 K12 / K24 / K29 同源（铁律二 WARN 也部分受影响）；4-29 deadline
4. **W2-P0-C Mem0 一行**：与 K25 H 级同源；5-02 deadline
5. **W3 NV-Embed-v2 一行**：与铁律二 WARN + K23 / R1 同源；W3 deadline

---

## 版本

- **2026-04-19 v2.0** by #5-RR：14 项 audit；12 PASS / 2 WARN / 0 FAIL；与 D-2026-04-19-14 candidate A 决议同步审计
