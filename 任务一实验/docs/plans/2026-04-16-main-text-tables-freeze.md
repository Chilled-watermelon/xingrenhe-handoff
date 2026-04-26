# 主文表格冻结（HDMM 发文执行）

**用途**：在不改 `.cursor/plans/...plan.md` 的前提下，冻结主文 **Table 1**（public multi-hop trio）与 **Table 2**（memory-family block）的列定义、行粒度、文献锚点、数值来源与脚注键。**禁止发明数字**；无 canonical 处仅写规定短语。

**文献锚点（multi-hop 强基线）**：`Gutiérrez et al., arXiv:2502.14802v2`（HippoRAG 2）。对标其报告检索数字时，**主文引用位置统一为论文内 Table 3 与 Appendix Table 9**（非 HippoRAG 2 文内 Table 1——该表为 dataset statistics）。

**R@4 / R@10（对标 HippoRAG 2 同设定文献行）**：一律写 **`无 canonical aggregate（该 k）`**；**禁止补写 reported value**。

**索引**：展开锚点见 `baseline-reference-sheet.md`；fidelity 与 official 数值块见 `2026-04-14-baseline-fidelity-master-table.md`。

---

## Table 1 — Public multi-hop trio

### 列名（冻结）

| 列 | 含义 |
| --- | --- |
| **Benchmark** | `MuSiQue` / `2WikiMultihopQA` / `HotpotQA` |
| **Baseline — PPR** | 同 runner 下 PPR 基线（本仓库 official reproduce；数值来自 `value_source`） |
| **Baseline — H2-proxy** | 同 runner 下 HippoRAG2-style proxy 基线（**标签**：`HippoRAG2 proxy`，非「官方完美复现」） |
| **HDMM** | 同 runner 下 HDMM |
| **Δ vs PPR** / **Δ vs H2-proxy** | 可选列：相对增益（仅当正文表格设计需要；数值仍只来自已跑 json） |
| **reported_reference** | 文献可对标的 **HippoRAG 2** 报告行（见下行） |
| **value_source** | 本表 **ours** 数值唯一产物路径（一行一 json） |
| **footnote key** | 见 §「脚注键总表」 |

### reported_reference（冻结表述，三集相同结构）

- **来源**：`Gutiérrez et al., arXiv:2502.14802v2` — **Table 3**（主文 passage Recall@5）；**Appendix Table 9**（Recall@2 / Recall@5 并列）。
- **逐集已证实数字**（仅 R@2 / R@5；百分比标度与仓库 json 0–1 换算由正文说明）：见 `baseline-reference-sheet.md` §1.1 各集表格（MuSiQue / 2Wiki / Hotpot 分列）。
- **无文献行（该 k）**：**R@4 / R@10** → **`无 canonical aggregate（该 k）`**；不得填写任何 HippoRAG 2 报告值。

### 行级冻结（每行 = 一个 benchmark）

| Benchmark | Baseline（表内两列） | HDMM | reported_reference（对标 HippoRAG 2） | value_source | footnote key |
| --- | --- | --- | --- | --- | --- |
| **MuSiQue** | 列 **PPR**；列 **H2-proxy**（均为 ours，非文献逐格） | 列 **HDMM**（ours） | **Table 3**：NV-Embed-v2 R@5=69.7；HippoRAG 2 R@5=74.7。**Appendix Table 9**：NV-Embed-v2 R@2=52.7/R@5=69.7；HippoRAG 2 R@2=56.1/R@5=74.7。**R@4/R@10**：`无 canonical aggregate（该 k）` | `data/official_bench/musique/eval_gamma1.0_sq0.6_n1000.remote.json` | `fn_embed`；`fn_gamma_sq_official`；`fn_r4r10_absent` |
| **2WikiMultihopQA** | 同上 | 同上 | **Table 3**：NV-Embed-v2 R@5=76.5；HippoRAG 2 R@5=90.4。**Appendix Table 9**：NV-Embed-v2 R@2=67.1/R@5=76.5；HippoRAG 2 R@2=76.2/R@5=90.4。**R@4/R@10**：`无 canonical aggregate（该 k）` | `data/official_bench/2wikimultihopqa/eval_gamma1.0_sq0.6_n1000.remote.json` | `fn_embed`；`fn_openie_heuristic`；`fn_gamma_sq_official`；`fn_r4r10_absent` |
| **HotpotQA** | 同上 | 同上 | **Table 3**：NV-Embed-v2 R@5=94.5；HippoRAG 2 R@5=96.3。**Appendix Table 9**：NV-Embed-v2 R@2=84.1/R@5=94.5；HippoRAG 2 R@2=83.5/R@5=96.3。**R@4/R@10**：`无 canonical aggregate（该 k）` | `data/official_bench/hotpotqa/eval_gamma1.0_sq0.6_n1000.remote.json` | `fn_embed`；`fn_openie_heuristic`；`fn_gamma_sq_official`；`fn_r4r10_absent` |

### Table 1 — 封版数字（`aggregate`，0–1）

**标度**：下列 **ours** 数值均逐字段抄自对应 `value_source` 的 **`aggregate`**；为 **0–1**，正文若写百分数请自行换算。**文献侧** HippoRAG 2 对 **R@4 / R@10** 仍仅为 **`无 canonical aggregate（该 k）`**（见上表 `reported_reference`）；**下表 R@4/R@10 列为本仓库 PPR / H2-proxy / HDMM**，可与文献混排时加脚注 `fn_r4r10_absent` 区分。

**字段名**：PPR → `ppr_recall{k}`；H2-proxy → `proxy_recall{k}`；HDMM → `hdmm_recall{k}`；Δ vs PPR → `delta_ppr_{k}`；Δ vs H2-proxy → `delta_proxy_{k}`（均为 `aggregate` 内键，`k`∈{2,4,5,10}）。

#### MuSiQue — `data/official_bench/musique/eval_gamma1.0_sq0.6_n1000.remote.json`

| 行 | R@2 | R@4 | R@5 | R@10 |
| --- | --- | --- | --- | --- |
| PPR | 0.0715 | 0.1208 | 0.1484 | 0.2776 |
| H2-proxy | 0.2307 | 0.3004 | 0.318 | 0.368 |
| HDMM | 0.3032 | 0.3593 | 0.3757 | 0.4245 |
| Δ vs PPR | 0.2317 | 0.2385 | 0.2272 | 0.1469 |
| Δ vs H2-proxy | 0.0724 | 0.0589 | 0.0577 | 0.0565 |

#### 2WikiMultihopQA — `data/official_bench/2wikimultihopqa/eval_gamma1.0_sq0.6_n1000.remote.json`

| 行 | R@2 | R@4 | R@5 | R@10 |
| --- | --- | --- | --- | --- |
| PPR | 0.2245 | 0.3113 | 0.354 | 0.5315 |
| H2-proxy | 0.4265 | 0.531 | 0.5543 | 0.616 |
| HDMM | 0.5128 | 0.597 | 0.618 | 0.6623 |
| Δ vs PPR | 0.2883 | 0.2857 | 0.264 | 0.1308 |
| Δ vs H2-proxy | 0.0863 | 0.066 | 0.0637 | 0.0463 |

#### HotpotQA — `data/official_bench/hotpotqa/eval_gamma1.0_sq0.6_n1000.remote.json`

| 行 | R@2 | R@4 | R@5 | R@10 |
| --- | --- | --- | --- | --- |
| PPR | 0.1915 | 0.3005 | 0.359 | 0.5485 |
| H2-proxy | 0.3665 | 0.4755 | 0.5055 | 0.59 |
| HDMM | 0.58 | 0.704 | 0.74 | 0.8055 |
| Δ vs PPR | 0.3885 | 0.4035 | 0.381 | 0.257 |
| Δ vs H2-proxy | 0.2135 | 0.2285 | 0.2345 | 0.2155 |

### 脚注键（Table 1）

| Key | 粘贴级内容（底稿） |
| --- | --- |
| `fn_embed` | 嵌入为 `sentence-transformers/all-MiniLM-L6-v2`，非 HippoRAG 2 主表 **NV-Embed-v2**；绝对值不与论文表逐字对齐，仅报告同 runner 内相对增益。 |
| `fn_openie_heuristic` | **2Wiki / Hotpot**：OpenIE 为仓库 **heuristic**（`heuristic_openie_from_corpus.py`），与 **MuSiQue** 的预缓存 GPT OpenIE **非同质**；不得将三集绝对值混读为「同一 OpenIE 管线」。 |
| `fn_gamma_sq_official` | Official trio 语料上 HDMM 静态 **`m=0,v=1`**，且单 query 下 **`sq` 为常数**；此设定下 **γ / `sq` 仅引起排序等价变换**（ranking-equivalence），**不作**主文超参消融证据；消融应引用 **`m≠0` 设定**（如 LongMemEval / arena）。 |
| `fn_r4r10_absent` | 对标 HippoRAG 2 **Table 3 / Appendix Table 9** 的文献行**不包含**同设定 **R@4 / R@10**；写作时写 **`无 canonical aggregate（该 k）`**，**禁止**补写文献 reported 值。 |

---

## Table 2 — Memory-family block

### 列名（冻结）

| 列 | 含义 |
| --- | --- |
| **Benchmark** | `LongMemEval`（**主文只报 postgt**）/ `LoCoMo` / `LaMP-QA` |
| **Baseline — PPR** | 同协议下 `HippoRAG2 PPR` |
| **Baseline — H2-proxy** | 同协议下 `HippoRAG2 proxy` |
| **HDMM** | 同协议下 HDMM |
| **reported_reference** | 各 benchmark 文献侧 **无与本工作 R@2/R@4 可逐格对齐的 canonical 汇总** |
| **value_source** | 各行情形见下表（postgt / 改编 json） |
| **footnote key** | 见 §「脚注键总表」 |

### 行级冻结

| Benchmark | Baseline（表内两列） | HDMM | reported_reference | value_source | footnote key |
| --- | --- | --- | --- | --- | --- |
| **LongMemEval**（主文） | PPR；H2-proxy | HDMM | **`无 canonical aggregate（extension-only）`**（Wu et al., arXiv:2410.10813：**禁止**补写与本工作 postgt R@2/R@4 可逐格对齐的 benchmark-native 汇总） | **postgt（v2 2026-04-18）**：基线两文件如左；HDMM 唯一来源 `data/ablation/v1_llm/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json`（v1 score + LLM-judged m + γ=8） | `fn_longmem_postgt_main`；`fn_longmem_loose_appendix`；`fn_extension_only`；`fn_longmem_llm_judged_m_v2` |
| **LoCoMo** | PPR；H2-proxy | HDMM | **`无 canonical aggregate（extension-only）`**（Maharana et al., ACL 2024：无与本工作 100k 改编检索 R@2/R@4 可逐格对齐的单一汇总） | `data/locomo_100k_report_ppr_fixed06.json`；`data/locomo_100k_report_hipporag2proxy_fixed06.json` | `fn_extension_only`；`fn_locomo_adapt` |
| **LaMP-QA** | PPR；H2-proxy | HDMM | **`无 canonical aggregate（extension-only）`**（Salemi & Zamani, arXiv:2506.00137 / EMNLP 2025：无与本工作检索 R@2/R@4 可逐格对齐的单一汇总） | `data/lamp_qa_sc_100k_report_ppr_fixed06.json`；`data/lamp_qa_sc_100k_report_hipporag2proxy_fixed06.json` | `fn_extension_only`；`fn_lamp_adapt` |

**附录（非主文 headline）**：LongMemEval **loose GT** 诊断行 — `data/longmemeval_s_100k_gamma_1_ppr_fixed06.json`（及 proxy 对应文件若需）；主文**不**以 loose 作为 headline。详见 `2026-04-16-appendix-protocol-delta-skeleton.md`。

### Table 2 — 封版数字（headline R@2 / R@4，`aggregate`，0–1）

**标度**：下列数值均抄自各文件 **`aggregate`**，为 **0–1**。主文 headline 仅 **R@2、R@4**（与 `baseline-reference-sheet.md` memory-family 口径一致）。

**LongMemEval（postgt）**

- **PPR 基线**（唯一来源：`data/longmemeval_s_100k_gamma_1_ppr_fixed06_postgt.json`）：`baseline_mean_recall2` = `ppr_mean_recall2` = **0.0860674603174603**；`baseline_mean_recall4` = `ppr_mean_recall4` = **0.13523412698412698**。
- **H2-proxy 基线**（唯一来源：`data/longmemeval_s_100k_gamma_1_hipporag2proxy_fixed06_postgt.json`）：`baseline_mean_recall2` = **0.11291666666666667**；`baseline_mean_recall4` = **0.17530555555555555**。
- **HDMM**（**v2 升级 2026-04-18**：candidate A — v1 score + LLM-judged m + γ=8.0；唯一来源：`data/ablation/v1_llm/longmemeval_s_100k_gamma_8_hdmm_ablation_full_n100.json`）：`hdmm_mean_recall2` = **0.2649206349206349**；`hdmm_mean_recall4` = **0.3577063492063492**。Δ vs PPR：R@2 **+0.1789**，R@4 **+0.2225**；Δ vs H2-proxy：R@2 **+0.1520**，R@4 **+0.1824**。
- **历史值（v1 frozen 2026-04-16，留作 protocol-delta diagnostic）**：`hdmm_mean_recall2` = 0.23605；`hdmm_mean_recall4` = 0.30626（来源：单一公理 NPMI m + γ=1.0；落 `data/longmemeval_s_100k_gamma_1_ppr_fixed06_postgt.json`）。
- **完整 ablation 表**（**主文 §4.4 应用**；同源 v1 score + LLM-judged m + γ=8）：`data/ablation/v1_llm/longmemeval_s_100k_gamma_8_hdmm_ablation_{full,wo_value,wo_retention,wo_graph,wo_revision}_n100.json` 共 5 文件；4 keyword 中 value/retention/graph 的边际贡献分别为 −0.029/−0.031/−0.031 R@2 与 −0.054/−0.051/−0.051 R@4，三机制全部正向贡献。详见 `data/ablation/PATH_3a_OUTCOME.md`。

**LoCoMo（100k 改编）**

- **PPR**：`data/locomo_100k_report_ppr_fixed06.json` — `baseline_mean_recall2` = **0.06059523809523809**；`baseline_mean_recall4` = **0.07761904761904762**；`delta_r2` = **0.1784090909090909**；`delta_r4` = **0.282056277056277**。
- **H2-proxy**：`data/locomo_100k_report_hipporag2proxy_fixed06.json` — `baseline_mean_recall2` = **0.07952380952380952**；`baseline_mean_recall4` = **0.10488095238095237**；`delta_r2` = **0.15948051948051947**；`delta_r4` = **0.2547943722943723**。
- **HDMM**（两文件 `hdmm_mean_recall{2,4}` 一致）：`hdmm_mean_recall2` = **0.239004329004329**；`hdmm_mean_recall4` = **0.35967532467532465**（权威引用可取 PPR 侧 json）。
- **元数据**：上述两文件 `metadata.gamma` = **8.0**（与文件名并列时以 json 为准）。

**LaMP-QA（`lamp_qa_sc_100k` 改编）**

- **PPR**：`data/lamp_qa_sc_100k_report_ppr_fixed06.json` — `baseline_mean_recall2` = **0.21176190476190476**；`baseline_mean_recall4` = **0.25211904761904763**；`delta_r2` = **0.11199999999999999**；`delta_r4` = **0.2321666666666667**。
- **H2-proxy**：`data/lamp_qa_sc_100k_report_hipporag2proxy_fixed06.json` — `baseline_mean_recall2` = **0.25035714285714283**；`baseline_mean_recall4` = **0.25702380952380954**；`delta_r2` = **0.07340476190476192**；`delta_r4` = **0.22726190476190478**。
- **HDMM**（两文件一致）：`hdmm_mean_recall2` = **0.32376190476190475**；`hdmm_mean_recall4` = **0.4842857142857143**。
- **元数据**：两文件 `metadata.gamma` = **8.0**。

### 脚注键（Table 2）

| Key | 粘贴级内容（底稿） |
| --- | --- |
| `fn_longmem_postgt_main` | **主文仅报告 postgt**（收紧 gold 支持集后之 Recall）；与原版 LongMemEval 任务**非同构**。 |
| `fn_longmem_loose_appendix` | **loose GT** 下列表见附录：支持集过宽可导致 Recall 膨胀与基线偏好；**不得**与 postgt 主数字混为一谈。 |
| `fn_extension_only` | **LongMemEval / LoCoMo / LaMP-QA** 行为 **`无 canonical aggregate（extension-only）`**：不作与公开榜单一键对齐的 canonical aggregate。 |
| `fn_locomo_adapt` | LoCoMo 为 **100k 改编检索协议**；非 benchmark 原生评测表的逐格复现。 |
| `fn_lamp_adapt` | LaMP-QA 为 **个性化 / 改编检索** 扩展；非 LaMP 主赛道非个性化 canonical 聚合。 |
| `fn_longmem_llm_judged_m_v2` | **2026-04-18 v2 升级**：HDMM 行的 m 由 single-axiom NPMI 升级为 LLM-judged value（Claude Sonnet 4.6 一次性打分；prompt 与脚本完整公开于 Appendix C）；γ 同步从 1.0 升到 paper 默认 8.0；HDMM Δ 主表 v1 frozen +0.029 R@2 / +0.052 R@4；ablation 4 keyword 中 value/retention/graph 三机制全部正向贡献。Paper §3.2 已明文 "any other principled scorer can replace Eq. (1)"，LLM judge 是其中一个 principled 选择。完整 audit trail：`data/ablation/PATH_3a_OUTCOME.md` + `experiments/build_longmemeval_snapshot_v3_llm_judged.py`（含 prompt + 复现命令）。 |

---

## 与脚本 / 门禁

- Official trio 增益门禁：`python experiments/summarize_official_bench.py --gate-deltas`（见 `2026-04-14-baseline-fidelity-master-table.md`）。
- 定量叙事辅助（非协议源）：`2026-04-15-memory-family-quant-summary.md`。

---

## 版本

- **2026-04-16**：初版冻结 Table 1 / Table 2 与脚注键；对齐 `baseline-reference-sheet.md` 与 packaging checklist。
- **2026-04-16（封版）**：自各 `data/...json` 的 `aggregate` 落表 Table 1 全 k 与 Table 2 headline（R@2/R@4）及 Δ；LongMemEval HDMM 双文件一致性声明；LoCoMo/LaMP-QA 补 `metadata.gamma`。
- **2026-04-18 v2 (Path 3a 升级)**：LongMemEval HDMM 行升级 — m 由单公理 NPMI 改为 Claude Sonnet 4.6 LLM judge（paper §3.2 允许）；γ 由 1.0 升到 paper 默认 8.0；HDMM 数字从 0.236/0.306 升到 **0.265/0.358** (+0.029/+0.052)；新增 `fn_longmem_llm_judged_m_v2` 脚注键；ablation 表（主文 §4.4）同源 `data/ablation/v1_llm/longmemeval_s_100k_gamma_8_hdmm_ablation_*_n100.json`，4 keyword 中 value/retention/graph 三机制全部正向贡献。LoCoMo / LaMP-QA / multi-hop trio 行 **不变**（属于不同评测协议，分别由 #4-EB-RAR 与 #3-EA W2 P1 单独评估）。决议来源：用户 2026-04-18 21:00 在 OPTION_A_OUTCOME → PATH_3_OUTCOME → PATH_3a_OUTCOME 链路上选 candidate A + 升级 frozen + §3.2 加一句 + Appendix C。
