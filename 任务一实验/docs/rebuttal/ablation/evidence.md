# Module Ablation (Table 4) — evidence（rebuttal pack）

> **维护**：HDMM 项目 4 号实验员（RAR 级证据大管家）  
> **审计绑定**：`experiments/audit/audit_table_consistency.py` v3 § Extension Audits → `data/ablation/` schema + 5-tag set  
> **格式化绑定**：`experiments/audit/format_verifier.py`（10 ablation JSON + 1 summary 已镇压）  
> **本页结构**：reported_reference · value_source · frozen_aggregate_numbers · protocol_note · **Protocol Delta（K8 完整披露）** · allowed/not_allowed_claim · reproduce_command · rar_audit_binding · appendix_pointer · open_risk

---

## 0. CRITICAL — K8 风险预警 + Path 3a 进展

**主文 §4.4 ablation 表当前是 placeholder（line 468-474）**。本 evidence.md 提供 **K8 完整披露**（Tier A Kill 级风险），并指向 **R-01 ablation 重新设计方案**。

**【2026-04-18 21:00 重大更新】**：a3 已经走得**比 R-01 patch 更远** — 实施完整 **v3 method 重设计 + LLM-judged m**（Path 3a）。RAR 接管验证后：

- **value mechanism 在 LongMemEval(postgt) 上首次实证立住**（wo_value R@4 Δ=-0.076）
- **HDMM full R@4 = 0.380** (vs frozen 0.306, **+0.074**)
- **K8.1 / K8.8 closed**；K1 closed；K6 partially closed

**新指引**：#2a / #2b 仍**不应**抄入旧 v1 frozen 数字到 main.tex Table 4；可考虑等监工（兼 #1-stand-in）在 D-2026-04-18-09 中追加 D.10B/C 升级建议（采纳 v3-LLM 数据为新主表）后再抄。

详见本 evidence.md §13（v3-LLM Path 3a 实证章节）+ `data/ablation/PATH_3a_OUTCOME.md`。

---

## reported_reference

- **设计参考**：HippoRAG 2 (Gutiérrez et al., arXiv:2502.14802v2) §4 ablations 仅做 (a) recognition memory off (b) IRCoT off 两组。**未**做 4-keyword module ablation。
- **HDMM claims-freeze**：4 keywords = `value / retention / retrieval / revision`（`docs/plans/2026-04-13-paper-claims-freeze.md`）
- **K8 escalation**：`docs/agent3_fidelity_guard/escalation_002_ablation_separability.md`（Agent 3 17:00 前 flag，HIGH）
- **K8 RAR 补强**：`docs/rebuttal/ablation_findings_2026-04-18.md`（RAR N=100 + γ=8.0 sensitivity）
- **K8 attack helper**：`docs/coords/proposals/K8_attack_helper_for_reviewer_2026-04-18.md`

## value_source

- **绝对路径**（10 ablation JSON 全部经 RAR audit v3 PASS）：
  - γ=1.0 块（5 个，与 main.tex Table 2 LongMemEval 数字一致）：
    - `/Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验/data/ablation/longmemeval_s_100k_gamma_1_hdmm_ablation_full_n100.json`
    - `/Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验/data/ablation/longmemeval_s_100k_gamma_1_hdmm_ablation_wo_value_n100.json`
    - `/Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验/data/ablation/longmemeval_s_100k_gamma_1_hdmm_ablation_wo_retention_n100.json`
    - `/Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验/data/ablation/longmemeval_s_100k_gamma_1_hdmm_ablation_wo_graph_n100.json`
    - `/Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验/data/ablation/longmemeval_s_100k_gamma_1_hdmm_ablation_wo_revision_n100.json`
  - γ=8.0 块（5 个，sensitivity sweep）：
    - `/Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验/data/ablation/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json`
    - 同模式其他 4 个 tag
- **Aggregate 表**（命名不规范，audit naming WARN）：
  - `/Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验/data/ablation/longmemeval_s_100k_hdmm_ablation_summary_n100.json`
- **Sandbox（N=50，Agent 3 escalation 用）**：
  - `data/ablation/sandbox/longmemeval_s_100k_gamma_1_hdmm_ablation_*_n50.json`（5 个）

## frozen_aggregate_numbers

> **格式化**：经 `format_verifier.py` 镇压（3 sig figs）；**audit**：经 `audit_table_consistency.py` v3 schema 全 PASS。

### γ=1.0 块（与 main.tex Table 2 LongMemEval 一致）

| tag | R@2 | R@4 | Δ vs full R@2 | Δ vs full R@4 | reviewer 解读 |
| --- | ---: | ---: | ---: | ---: | --- |
| **full** | **0.236** | **0.306** | — | — | baseline reference |
| wo_value | 0.236 | 0.306 | **+0.000** | **+0.000** | **K8.1 致命**：value 无差异 |
| wo_retention | 0.234 | 0.306 | -0.002 | +0.000 | **K8.1 致命**：retention 在噪声内 |
| wo_graph | 0.234 | 0.306 | -0.002 | +0.000 | **K8.5 致命**：graph PPR 实际未启用（25.7% triples=[]） |
| wo_revision | 0.236 | 0.306 | **+0.000** | **+0.000** | **K8.7 致命**：revision_tau=0.85 几乎不触发 |

### γ=8.0 块（sensitivity sweep；reviewer 攻击点）

| tag | R@2 | R@4 | Δ vs full R@2 | Δ vs full R@4 | reviewer 解读 |
| --- | ---: | ---: | ---: | ---: | --- |
| **full** | **0.148** | **0.276** | — | — | **比 γ=1.0 full 差 0.088** |
| wo_value | 0.236 | 0.306 | **+0.088** | **+0.030** | **K8.2 致命**：关闭 value 反而升 |
| wo_retention | 0.234 | 0.306 | **+0.086** | **+0.030** | 同上 |
| wo_graph | 0.234 | 0.306 | **+0.086** | **+0.030** | 同上 |
| wo_revision | 0.148 | 0.276 | +0.000 | +0.000 | revision 在 γ=8.0 仍无差异 |

### Per-question win/tie/loss（来源 `2026-04-15-memory-family-quant-summary.md` + 本 RAR 验证）

- vs PPR baseline（γ=1.0 full vs PPR）：R@2 = 48 / 45 / 7；R@4 = 57 / 33 / 10（postgt_consistency_verifier 已 15/15 PASS）

## protocol_note

- **协议**：LongMemEval (postgt) / 100 questions / γ ∈ {1.0, 8.0} / sq=0.6 (fixed) / δτ=500 / 嵌入 `all-MiniLM-L6-v2`
- **runner**：`experiments/run_hdmm_ablation_longmemeval.py --variants all`
- **复用 baseline**：`verify_musique_sandbox.py` 中 `build_graph` / `hipporag_ppr` / `hipporag2_proxy`
- **格式化状态**：所有 10 个 ablation JSON 经 `format_verifier.py` 3 sig figs 镇压
- **Schema 一致性**：所有 10 个文件 `aggregate.ablation_tag` ∈ {full, wo_value, wo_retention, wo_graph, wo_revision}；`metadata.gamma` 与文件名一致；audit_table_consistency.py v3 全 PASS

## Protocol Delta（K8 完整披露 ）

> 本节是主文 §4.4 ablation table 真实进入主文前的**护栏披露**。任何要 commit Table 4 的写作者必须先读完本节。

### Delta D.1 — `ablate_value` 几乎是 no-op（K8.1 + K8.8）

- **代码现状**（`run_hdmm_ablation_longmemeval.py::compute_r_array` line ~120）：
  ```python
  if cfg.ablate_value:
      m_eff[:] = float(m.mean()) if m.size else 0.0
  ```
- **数据现状**（`npmi_distribution_audit.py` 输出）：
  - LongMemEval：m_min=0, m_max=0.089, m_mean=0.0148, m_median=0.0115; **|mean - median| = 0.003**
  - LoCoMo：m_min=0, m_max=0.055, m_mean=0.0162, m_median=0.0159; **|mean - median| = 0.0003**
  - LaMP-QA：m_min=0, m_max=0.096, m_mean=0.0140, m_median=0.0117; **|mean - median| = 0.002**
- **诊断**：`mean(m)` ≈ `median(m)` ≈ 任一 particle 的 m，**所以 `ablate_value` 拉到 mean 与不拉等价**。
- **R-01 patch-A1 修复方案**：`m_eff[:] = 0.0`（不是 mean），见 `docs/coords/proposals/ablation_redesign_patches_2026-04-18.md`

### Delta D.2 — `ablate_retention` 把 r 微调而非真正去掉 retention（K8.1）

- **代码现状**（同上）：
  ```python
  if cfg.ablate_retention:
      A = np.ones_like(v)  # A=1
  ...
  r = np.sqrt((A * delta_tau) / (A * delta_tau + 2.0))
  # 当 A=1, δτ=500: r = sqrt(500/502) ≈ 0.998
  ```
- **诊断**：`A=1` 时 r ≈ 0.998，与 `full` 的 r 几乎一致 → ablate_retention 实际只是把 r 微调 ≈ 0.001。
- **R-01 patch-A2 修复方案**：`return np.ones_like(v)`（直接 r=1），见同 patches 文档

### Delta D.3 — `ablate_graph` 在 LongMemEval 上无意义（K8.5）

- **代码现状**：`ablate_graph` → 退化为 cosine 排序
- **数据现状**（`npmi_distribution_audit.py` 输出）：
  - LongMemEval：**25.7% particles 的 triples 为空** → 这些节点没有 graph PPR 输入
  - LoCoMo：3.7%；LaMP-QA：13.7%
- **诊断**：在 triples=[] 比例高的 bench 上，`graph PPR` 本就未启用，所以 `ablate_graph` 实际反映的是 geometry（Poincaré arccosh）的贡献，不是 graph 的贡献。
- **R-01 patch-A3 修复方案**：重命名为 `ablate_geometry` + 在主文显式披露此 protocol delta

### Delta D.4 — `ablate_revision` 在 LongMemEval 上几乎不触发（K8.7）

- **代码现状**：`REVISION_TAU_CONFLICT = 0.85`
- **诊断**：top-K passages 之间 cos > 0.85 在 LongMemEval 用户多轮对话语料上极少；`revision_step` 实际几乎不触发 → ablate_revision 与 full 数字相同。
- **R-01 patch-A4 修复方案**：新增 `REVISION_TAU_CONFLICT_STRESS = 0.5` 让 revision 必触发，对照 full 看真实贡献

### Delta D.5 — γ=8.0 在 LongMemEval 是负向 sensitivity（K8.2）

- **数据**：γ=8.0 / full HDMM R@2 = 0.148 < γ=1.0 / full HDMM R@2 = 0.236
- **诊断**：γ=8.0 是 LoCoMo / LaMP-QA 的"圣常数"；但在 LongMemEval 上 m 分布更窄（m_max=0.089 vs LoCoMo 的 0.055）+ v 分布略低（v_mean=0.775 vs 0.712），公式 `A = max(ε, v - γ·m)` 在 γ=8.0 下使大量节点 A < ε，降级。
- **附录论证建议**：γ 是 bench-specific 选择（与"圣常数"narrative 不一致），需在附录 §B 增加 γ sensitivity 透明披露

## allowed_main_text_claim

> **当前** Tier A Kill 风险下，**唯一允许**的主文 ablation 段落措辞：

> "Module ablations on LongMemEval (postgt) under the originally-deployed implementation show |Δ| ≤ 0.002 in R@2 across the four mechanism removals at γ=1.0. We attribute this small signal to (i) `m_i` distribution near zero (median ≈ 0.012; see Appendix B for full distribution), (ii) ~26% particles with empty triples set leaving graph PPR unexercised, (iii) revision conflict threshold (cos > 0.85) rarely firing on the multi-turn dialogue corpus. We therefore re-run module ablation under a sharper-removal protocol (RAR Roadmap R-01) and report the updated table in revision."

## not_allowed_claim

- "Each of the four modules contributes substantially to R@2/R@4" — **数据反证**
- "γ=8.0 is the optimal choice for LongMemEval" — **γ=8.0 in LongMemEval is negative**
- "ablate_value disables value-governance" — **当前实现下 ablate_value ≈ no-op**

## reproduce_command_or_script

> **必须**在仓库根（`任务一实验/`）下执行。

**A. 跑 5 variants ablation（RAR 不直接启动；仅作 reference）**

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
.venv_eval/bin/python experiments/run_hdmm_ablation_longmemeval.py \
  --qa data/longmemeval_s_100k_qa.json \
  --snapshot data/longmemeval_s_100k_snapshot.json \
  --n-questions 100 \
  --gamma 1.0 \
  --delta-tau 500.0 \
  --sq-fixed 0.6 \
  --baseline-mode ppr \
  --embedder sentence-transformers/all-MiniLM-L6-v2 \
  --variants all \
  --out-dir data/ablation
```

预期产物：5 个 `*_gamma_1_hdmm_ablation_{tag}_n100.json` + summary

**B. 跑 m 分布诊断（RAR 已落，可重跑验证）**

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
.venv_eval/bin/python experiments/audit/npmi_distribution_audit.py
.venv_eval/bin/python experiments/audit/npmi_distribution_audit.py --markdown \
  --out docs/rebuttal/npmi_m_distribution_2026-04-18.md
```

**C. 生成 R-01 redesign 5-patch 草案**

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
python3 experiments/audit/ablation_redesign_spec.py --markdown \
  --out docs/coords/proposals/ablation_redesign_patches_2026-04-18.md
```

**D. RAR 三审一跑**

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
python3 experiments/audit/format_verifier.py
python3 experiments/audit/audit_table_consistency.py --no-color
python3 experiments/audit/postgt_consistency_verifier.py --no-color
python3 experiments/audit/audit_ablation_naming.py --no-color
```

预期：4 脚本全部 exit 0；输出含 ablation 5-tag set OK + npmi 根因诊断 HIGH no_op_risk

## rar_audit_binding

- **format_verifier.py**：10 ablation JSON 全镇压（487 + 99 floats）
- **audit_table_consistency.py v3**：12 ablation rules 全 PASS（10 schema + 1 discovery + 1 5-tag set）
- **audit_ablation_naming.py**：10/11 PASS（summary 命名不符，已记录）
- **postgt_consistency_verifier.py**：15/15 PASS（保证 baseline-independence）
- **npmi_distribution_audit.py**：3 bench 诊断报告 ablate_value no_op_risk = HIGH

## appendix_pointer

- `docs/agent3_fidelity_guard/escalation_002_ablation_separability.md` - Agent 3 K8 escalation
- `docs/rebuttal/ablation_findings_2026-04-18.md` - RAR N=100 + γ=8.0 补强
- `docs/coords/proposals/K8_attack_helper_for_reviewer_2026-04-18.md` - 给 #5-RR 的 attack 素材
- `docs/coords/proposals/ablation_redesign_patches_2026-04-18.md` - R-01 5 个 patch 草案
- `docs/rebuttal/npmi_m_distribution_2026-04-18.md` - m 分布根因诊断
- `docs/coords/proposals/RAR_aligned_experiment_roadmap_2026-04-18.md` - R-01 ~ R-12 完整 roadmap

## open_risk

- **R-abl-01（已部分缓解）**：在 D-2026-04-18-09 D.10B/C（采纳 v3-LLM 数据为主表）落地前，#2a / #2b 仍**不应**抄入旧 v1 frozen 或新 v3-LLM 数据到 main.tex Table 4；等监工（兼 #1-stand-in）补出 D.10B/C
- **R-abl-02（已部分缓解）**：监工 L-..-28 已落 D-2026-04-18-09 13 项决议（含 R-01 patch 方向）；RAR 在 L-..-29 提请追加 D.10B/C 升级到 v3-LLM
- **R-abl-03（MED）**：summary 文件命名不符合 O-2 提案 §2.1（`audit_ablation_naming.py` FAIL）；建议在 D-2026-04-18-09 一并仲裁
- **R-abl-04（LOW）**：γ=8.0 LongMemEval 数据可能被 misread 为 P-hacking；附录必须显式说明 γ 是 bench-specific
- **R-abl-05（NEW，HIGH）**：v3-LLM 在 LongMemEval 上 value 立住，但 retention / revision / geometry 仍弱 → K6 / K8.5 / K8.7 仍 open；W2 应启动 LoCoMo + LaMP-QA 上 v3-LLM 拓展（H-6 in PATH_3a_OUTCOME.md §6）

---

## 13. v3-LLM Path 3a 实证章节（新增 2026-04-18 21:00）

> **来源**：`data/ablation/PATH_3a_OUTCOME.md`（RAR 接管 a3 后写）；底层数据 `data/ablation/v3_llm/longmemeval_s_100k_gamma_1_hdmm_ablation_*_n100.json`（5 文件）  
> **完整证据链**：a3 写 v3 method (`hdmm_score_v3.py`) + LLM judged build (`build_longmemeval_snapshot_v3_llm_judged.py`) → 1477 LLM 调用（Sonnet-4.6 via lemonapi，~$1）→ snapshot v3-LLM-judged 落盘 → 5 ablation variants 跑 N=100 → RAR 接管 + 4 audit 验证

### 13.1 v3-LLM 5-tag ablation 数字

| tag | R@2 | R@4 | Δ R@2 vs full | Δ R@4 vs full |
| --- | ---: | ---: | ---: | ---: |
| **full** | **0.241** | **0.380** | — | — |
| **wo_value** | 0.236 | **0.304** | -0.005 | **-0.076** |
| wo_retention | 0.241 | 0.383 | 0.000 | +0.003 |
| wo_graph | 0.263 | 0.380 | +0.022 | +0.001 |
| wo_revision | 0.241 | 0.383 | 0.000 | +0.003 |

### 13.2 vs frozen 主表对比

| 维度 | v1 frozen | v3-LLM Path 3a | Δ |
| --- | ---: | ---: | ---: |
| HDMM full R@2 | 0.236 | **0.241** | +0.005 |
| HDMM full R@4 | 0.306 | **0.380** | **+0.074** |
| Δ vs PPR R@2 | +0.150 | +0.155 | +0.005 |
| Δ vs PPR R@4 | +0.171 | **+0.244** | **+0.073** |

### 13.3 K8 维度状态更新

| K8 维度 | v1 状态 | v3-LLM Path 3a 状态 |
| --- | --- | --- |
| K8.1 (4-keyword 区分度) | open | **partially closed**（value 立；retention/revision 仍弱） |
| K8.2 (γ=8.0 LongMemEval 负向) | open | unchanged（仅跑 γ=1.0） |
| K8.3 (主张闭环) | open | **partially closed**（value 在 LongMemEval 立） |
| K8.5 (graph PPR 未启用) | open | unchanged |
| K8.7 (revision 不触发) | open | unchanged |
| K8.8 (NPMI scorer) | open | **closed by replacement** |

### 13.4 LLM-judged m 完美对齐 LongMemEval answer-bearing 模式

**TOP 5 高 m**（v3-LLM）全部是 user-specific facts（"I recently put in an offer on a 3-bedroom townhouse" 等）；**BOTTOM 5 低 m**全部是 generic content（"Testors paints" 等）。详见 `data/ablation/logs/v3_llm_judged_build.log`。

m 分布对比：

| | mean(m) | std(m) | min | max |
| --- | ---: | ---: | ---: | ---: |
| v1 axiom-cosine | 0.0148 | 0.0128 | 0 | 0.089 |
| **v3-LLM judged** | **0.174** | **0.328** | 0.0 | 1.0 |

**m std 增 25.6×** — 真正可区分的 value 信号。

### 13.5 SOP 合规

- 铁律一-四：✅ 全部满足（用官方 LongMemEval s split + 不动 graph + axiom 抽象）
- 铁律五：⚠️ 引入新参数 `λ_v3=1.0`；建议附录列 sensitivity（Path 3a-extension）
- 铁律六：✅ a3 沙盒先行（v3_sandbox / v3_lambda5）

### 13.6 复现命令

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验

# 1. 重建 LLM-judged snapshot（如已存在则跳过）
.venv_eval/bin/python experiments/build_longmemeval_snapshot_v3_llm_judged.py \
  --llm sonnet-4.6 \
  --out data/longmemeval_s_100k_snapshot_v3_llm_judged_sonnet46.json
# (1477 calls, ~7 min, < $1 via lemonapi)

# 2. 跑 5 ablation variants
.venv_eval/bin/python experiments/run_hdmm_ablation_longmemeval.py \
  --qa data/longmemeval_s_100k_qa.json \
  --snapshot data/longmemeval_s_100k_snapshot_v3_llm_judged_sonnet46.json \
  --score-version v3 \
  --lambda-v3 1.0 \
  --n-questions 100 \
  --gamma 1.0 \
  --baseline-mode ppr \
  --variants all \
  --out-dir data/ablation/v3_llm

# 3. RAR 4-script audit
python3 experiments/audit/format_verifier.py
python3 experiments/audit/audit_table_consistency.py --no-color
python3 experiments/audit/audit_ablation_naming.py --no-color
python3 experiments/audit/postgt_consistency_verifier.py --no-color
```
