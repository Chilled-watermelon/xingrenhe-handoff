# LaMP-QA — evidence（rebuttal pack）

> **维护**：HDMM 项目 4 号实验员(RAR 级证据大管家)  
> **审计绑定**：`experiments/audit/audit_table_consistency.py`（容差 1e-3）  
> **格式化绑定**：`experiments/audit/format_verifier.py`（aggregate / per_question 浮点 3 位有效数字）  
> **本页结构**：reported_reference · value_source · frozen_aggregate_numbers · protocol_note · **Protocol Delta（独立小节）** · allowed/not_allowed_claim · reproduce_command · rar_audit_binding · appendix_pointer · open_risk

---

## reported_reference

- **Benchmark**：Salemi & Zamani, *LaMP-QA: A Benchmark for Personalized Long-form Question Answering*, **arXiv:2506.00137**（EMNLP 2025 主会；ACL Anthology `2025.emnlp-main.60`）。系列前置：Salemi et al., *LaMP*, arXiv:2304.11406。
- **文献侧汇总**：**无 canonical aggregate（extension-only）** — Salemi & Zamani (2025) **未提供**与本工作 **检索 R@2/R@4**（`lamp_qa_sc_100k` 改编设定）可逐格对齐的单一汇总；**禁止**补写 reported 值。

## value_source

- 主文 **headline** 唯一审计路径（**绝对路径**）：
  - **PPR 行**：`/Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验/data/lamp_qa_sc_100k_report_ppr_fixed06.json`
  - **H2-proxy 行**：`/Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验/data/lamp_qa_sc_100k_report_hipporag2proxy_fixed06.json`
- **HDMM 行**：两文件中 `aggregate.hdmm_mean_recall*` 字段**逐值相等**（HDMM 是 system-side），权威引用以 **PPR 报告**为准。
- **数据 artifacts**：
  - QA：`data/lamp_qa_sc_100k_qa.json`（100 questions）
  - Snapshot（图谱 + particles）：`data/lamp_qa_sc_100k_snapshot.json`
  - Manifest：`data/lamp_qa_sc_100k_manifest.json`
  - Particles：`data/lamp_qa_sc_100k_particles.json`
- **图谱统计**（来自 `data/official_bench/efficiency_summary.json` LaMP-QA 行）：`graph_nodes=4359`, `graph_edges=43417`, `graph_avg_degree≈19.92`, `passages=1229`, `phrases=3130` → SOP 铁律四 (avg_degree > 2.0) 满足。

## frozen_aggregate_numbers

> 来源：`docs/plans/2026-04-16-main-text-tables-freeze.md` §Table 2 LaMP-QA 行；**经 `format_verifier.py` 镇压后**（3 位有效数字）的本仓库 `aggregate` 现值与 frozen 之差均 < `1e-3`（`audit_table_consistency.py` 验证通过）。

| 行 | source json | R@2 | R@4 | Δ R@2 | Δ R@4 |
| --- | --- | ---: | ---: | ---: | ---: |
| **PPR baseline** | `lamp_qa_sc_100k_report_ppr_fixed06.json` | 0.212 | 0.252 | — | — |
| **H2-proxy baseline** | `lamp_qa_sc_100k_report_hipporag2proxy_fixed06.json` | 0.250 | 0.257 | — | — |
| **HDMM (sc_100k extension)** | 上述任一报告 | **0.324** | **0.484** | +0.112 / +0.0734 | +0.232 / +0.227 |

附：`per_question` win/tie/loss（来源 `2026-04-15-memory-family-quant-summary.md`）：

- vs PPR：R@2 = 37 / 52 / 11；R@4 = 57 / 38 / 5
- vs H2-proxy：R@2 = 33 / 52 / 15；R@4 = 56 / 38 / 6

> R@4 增益（+0.227 ~ +0.232）在 memory family 三集中位居中游；个性化 reasoning 受益。

## protocol_note

- **协议**：`lamp_qa_sc_100k` 改编 / 100 questions / 100k token-scale；γ = **8.0**（fixed）；δτ = 500；sq = 0.6（fixed）；嵌入 `all-MiniLM-L6-v2`。
- **Public 公理**：与 LongMemEval 同（"Connecting multiple pieces of evidence is essential to answer complex questions."）。
- **数据来源**：HuggingFace `alireza7/LaMP-QA`（`Society_and_Culture` config，`train` split）；改编脚本 `experiments/build_lamp_qa_coverage.py`。
- **非** LaMP 主赛道非个性化 canonical 设置；主文 role = **extension-only**。
- 与 LoCoMo 同样使用 γ=8.0（公理共振 m≠0 设定，见 `docs/agent3_fidelity_guard/baseline_purity_audit_v1.md` §4）。

## Protocol Delta

> 与 LaMP / LaMP-QA 原生评测之间的偏离点；与附录 `2026-04-16-appendix-protocol-delta-skeleton.md` §C.2 一一对应。

| # | Delta 项 | 原版 LaMP-QA (Salemi & Zamani 2025) | 本工作 | 影响 | 缓解 / 应对 |
| --- | --- | --- | --- | --- | --- |
| C.2.1 | 任务范围 | 个性化长表 QA（generation + retrieval） | **仅 retrieval 子集** | 不可与 generation leaderboard 对标 | 主文脚注 `fn_lamp_adapt`；附录§C.2 |
| C.2.2 | 数据切片 | 全 LaMP-QA（多 config） | **仅 `Society_and_Culture` config，train split，sc_100k 改编** | 范围收窄 | 附录§C.2 列具体 config + split + seed=42 |
| C.2.3 | 评测口径 | 个性化生成 metric（含 ROUGE / personalization scores） | 仅 **R@2 / R@4 retrieval recall**（同 PPR / H2-proxy） | 不报告 generation metric | 附录§C.2 |
| C.2.4 | 个性化策略 | profile + history aware | **profile + narrative chunk** retrieval（passage-level） | 简化为 retrieval-only | 附录§C.2 列改编脚本路径与 token budget |
| C.2.5 | γ 值 | — | **8.0**（与 LongMemEval γ=1.0 不同；与 LoCoMo 同） | 公理共振强度差异 | 附录§C.2 / 主文脚注 `fn_extension_only` |

## allowed_main_text_claim

- **Extension-only**：个性化 / 长表扩展证据；同协议下相对 PPR / H2-proxy 的稳定增益。
- 可强调 R@4 增益（HDMM 0.484 vs PPR 0.252、proxy 0.257）展示个性化 retrieval 的有效性。

## not_allowed_claim

- LaMP 主赛道非个性化表的 **canonical aggregate**。
- 与 Salemi & Zamani (2025) 检索 R@2/R@4 **逐格对齐**的 reported 汇总。
- 「faithful / 官方完美复现」类表述。
- 从 retrieval recall 直接推断 generation 质量。

## reproduce_command_or_script

> **必须**在仓库根（`任务一实验/`）下执行；**严禁**任何 `<your_*>` 占位符。  
> **重要**：当前 `*_report_*_fixed06.json` 是历史 driver 归档，**对应主入口已统一到 `verify_musique_sandbox.py`**；其产物可由 `audit_table_consistency.py` 与历史归档抽样对比验证（容差 `1e-3`）。

**A. 改编 100k 语料构建（一次性，artifacts 已就位时跳过）**

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
.venv_eval/bin/python experiments/build_lamp_qa_coverage.py \
  --dataset alireza7/LaMP-QA \
  --config Society_and_Culture \
  --split train \
  --num-questions 100 \
  --target-tokens 100000 \
  --seed 42
```

输出：`data/lamp_qa_sc_100k_qa.json`、`data/lamp_qa_sc_100k_snapshot.json`、`data/lamp_qa_sc_100k_segments.jsonl`、`data/lamp_qa_sc_100k_manifest.json`、`data/lamp_qa_sc_100k_particles.json`。

**B. PPR 基线 + HDMM 主结果（与 frozen `*_report_ppr_fixed06.json` 等价）**

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
.venv_eval/bin/python experiments/verify_musique_sandbox.py \
  --qa data/lamp_qa_sc_100k_qa.json \
  --snapshot data/lamp_qa_sc_100k_snapshot.json \
  --gamma 8.0 \
  --delta-tau 500.0 \
  --sq-source fixed \
  --sq-fixed 0.6 \
  --baseline-mode ppr \
  --report data/lamp_qa_sc_100k_report_ppr_fixed06_repro.json
```

**C. H2-proxy 基线 + HDMM（与 frozen `*_report_hipporag2proxy_fixed06.json` 等价）**

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
.venv_eval/bin/python experiments/verify_musique_sandbox.py \
  --qa data/lamp_qa_sc_100k_qa.json \
  --snapshot data/lamp_qa_sc_100k_snapshot.json \
  --gamma 8.0 \
  --delta-tau 500.0 \
  --sq-source fixed \
  --sq-fixed 0.6 \
  --baseline-mode hipporag2_proxy \
  --report data/lamp_qa_sc_100k_report_hipporag2proxy_fixed06_repro.json
```

**D. 单文件诊断与 win/tie/loss（不依赖重跑）**

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
python3 experiments/analyze_memory_bench_json.py \
  --json data/lamp_qa_sc_100k_report_ppr_fixed06.json
python3 experiments/analyze_memory_bench_json.py \
  --json data/lamp_qa_sc_100k_report_hipporag2proxy_fixed06.json
```

**E. 证据格式化与冻结表对齐审计（必跑）**

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
python3 experiments/audit/format_verifier.py
python3 experiments/audit/audit_table_consistency.py --no-color
```

## rar_audit_binding

- **格式化镇压**：`experiments/audit/format_verifier.py`。
- **冻结表对齐**：`experiments/audit/audit_table_consistency.py`（hardcoded LaMP-QA PPR & H2-proxy 行；容差 `1e-3`）。
- **HDMM 归一性**：两个 fixed06 文件 `aggregate.hdmm_mean_recall{2,4}` 必须逐值相等：
  ```bash
  cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
  python3 -c "
  import json
  a = json.load(open('data/lamp_qa_sc_100k_report_ppr_fixed06.json'))['aggregate']
  b = json.load(open('data/lamp_qa_sc_100k_report_hipporag2proxy_fixed06.json'))['aggregate']
  for k in ['hdmm_mean_recall2','hdmm_mean_recall4']:
      assert abs(a[k]-b[k]) < 1e-6, f'{k}: ppr={a[k]} proxy={b[k]}'
  print('hdmm_mean_recall consistency  OK')
  "
  ```

## appendix_pointer

- `docs/plans/2026-04-16-appendix-protocol-delta-skeleton.md` — **§C.2**
- 脚注键：`fn_extension_only`、`fn_lamp_adapt`
- 改编脚本：`experiments/build_lamp_qa_coverage.py`
- 历史诊断：`docs/plans/2026-04-13-lamp-benchmark-result.md`

## open_risk

- 个性化与检索改编边界易被审稿人追问；须明确 **extension-only**，不与非个性化 LaMP leaderboard 混谈。
- 仅取 `Society_and_Culture` 一个 config 可被指 cherry-pick；如审稿要求多 config，需对 `Health` / `Science` / `History` 等其他 config 各跑一遍 build + verify，建议在 P2 阶段处理。
- LaMP-QA 是 EMNLP 2025 论文，发表时间晚于本仓库部分实验；引用时确认 ACL Anthology 与 arXiv 版本号一致。
