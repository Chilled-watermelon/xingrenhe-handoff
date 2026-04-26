# LoCoMo — evidence（rebuttal pack）

> **维护**：HDMM 项目 4 号实验员（RAR 级证据大管家）  
> **审计绑定**：`experiments/audit/audit_table_consistency.py`（容差 1e-3）  
> **格式化绑定**：`experiments/audit/format_verifier.py`（aggregate / per_question 浮点 3 位有效数字）  
> **本页结构**：reported_reference · value_source · frozen_aggregate_numbers · protocol_note · **Protocol Delta（独立小节）** · allowed/not_allowed_claim · reproduce_command · rar_audit_binding · appendix_pointer · open_risk

---

## reported_reference

- **Benchmark**：Maharana et al., *Evaluating Very Long-Term Conversational Memory of LLM Agents*, **ACL 2024**（与 arXiv:2402.17753 一致）。
- **文献侧汇总**：**无 canonical aggregate（extension-only）** — Maharana et al. **未提供**与本工作 **100k 改编检索**协议下 **R@2/R@4** 可逐格对齐的单一 benchmark-native 汇总；**禁止**补写 reported 值。

## value_source

- 主文 **headline** 唯一审计路径（**绝对路径**）：
  - **PPR 行**：`/Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验/data/locomo_100k_report_ppr_fixed06.json`
  - **H2-proxy 行**：`/Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验/data/locomo_100k_report_hipporag2proxy_fixed06.json`
- **HDMM 行**：两文件中 `aggregate.hdmm_mean_recall*` 字段**逐值相等**（HDMM 是 system-side），权威引用以 **PPR 报告**为准。
- **数据 artifacts**：
  - QA：`data/locomo_100k_qa.json`（100 questions）
  - Snapshot（图谱 + particles）：`data/locomo_100k_snapshot.json`
  - Manifest：`data/locomo_100k_manifest.json`
  - 原始 LoCoMo10：`data/locomo10.json`
- **图谱统计**（来自 `data/official_bench/efficiency_summary.json` LoCoMo 行）：`graph_nodes=3780`, `graph_edges=49128`, `graph_avg_degree≈25.99`, `passages=1641`, `phrases=2139` → SOP 铁律四 (avg_degree > 2.0) 满足。

## frozen_aggregate_numbers

> 来源：`docs/plans/2026-04-16-main-text-tables-freeze.md` §Table 2 LoCoMo 行；**经 `format_verifier.py` 镇压后**（3 位有效数字）的本仓库 `aggregate` 现值与 frozen 之差均 < `1e-3`（`audit_table_consistency.py` 验证通过）。

| 行 | source json | R@2 | R@4 | Δ R@2 | Δ R@4 |
| --- | --- | ---: | ---: | ---: | ---: |
| **PPR baseline** | `locomo_100k_report_ppr_fixed06.json` | 0.0606 | 0.0776 | — | — |
| **H2-proxy baseline** | `locomo_100k_report_hipporag2proxy_fixed06.json` | 0.0795 | 0.105 | — | — |
| **HDMM (100k extension)** | 上述任一报告 | **0.239** | **0.360** | +0.178 / +0.159 | +0.282 / +0.255 |

附：`per_question` win/tie/loss（来源 `2026-04-15-memory-family-quant-summary.md`）：

- vs PPR：R@2 = 38 / 60 / 2；R@4 = 58 / 37 / 5
- vs H2-proxy：R@2 = 35 / 59 / 6；R@4 = 54 / 40 / 6

> Memory-family 三者中 **LoCoMo 是相对增益最大、负向最少**的一行（loss ≤ 6）。

## protocol_note

- **协议**：100 questions / 100k token-scale 改编检索；γ = **8.0**（fixed）；δτ = 500；sq = 0.6（fixed）；嵌入 `all-MiniLM-L6-v2`。
- **Public 公理**：与 LongMemEval 同（"Connecting multiple pieces of evidence is essential to answer complex questions."）。
- 与 LoCoMo 原生评测表 **不对齐**（原版评测覆盖多种 metric / 长对话 history，本工作仅取 retrieval 子集），主表角色为 **extension-only**，依赖同协议 **PPR / H2-proxy** 对照。
- γ = 8.0 在此 bench 是 SOP 铁律五圣常数（公理共振强度 m≠0 时的标准设定，见 `docs/agent3_fidelity_guard/baseline_purity_audit_v1.md` §4）。

## Protocol Delta

> 与 LoCoMo 原生评测之间的偏离点；与附录 `2026-04-16-appendix-protocol-delta-skeleton.md` §C.1 一一对应。

| # | Delta 项 | 原版 LoCoMo (Maharana et al., ACL 2024) | 本工作 | 影响 | 缓解 / 应对 |
| --- | --- | --- | --- | --- | --- |
| C.1.1 | 任务范围 | 多种 long-term memory 任务（QA / event prediction / dialogue 等） | **仅检索 retrieval 子集**（100 questions） | 不可与 leaderboard aggregate 对标 | 主文脚注 `fn_locomo_adapt`；附录§C.1 列具体子集 |
| C.1.2 | 语料尺度 | 与原版 conversation history 长度 | **100k token 改编**（`build_locomo_coverage.py`） | 改变 retrieval 难度分布 | 附录§C.1 列改编脚本 |
| C.1.3 | 评测口径 | 原版有 official metric（含 generation） | 仅 **R@2 / R@4 retrieval recall**（同 PPR / H2-proxy） | 不报告 generation metric | 附录§C.1 |
| C.1.4 | γ 值 | — | **8.0**（与 LongMemEval γ=1.0 不同） | 公理共振强度差异；不是 P-hacking（见 baseline_purity_audit_v1.md §4） | 附录§C.1 / 主文脚注 `fn_extension_only` |
| C.1.5 | Gold 支持映射 | LoCoMo 原版 evidence_id 集 | 同 evidence_id；映射到 100k 语料中的 particle | 同源映射，不收紧 | 与 LongMemEval postgt 不同（本 bench 无 postgt） |

## allowed_main_text_claim

- **Extension-only**：100k 改编检索上相对 PPR / H2-proxy 的增益与同向叙事（不升格为官方榜逐格汇总）。
- 可强调 LoCoMo 是 memory-family 中**相对增益最大、负向最少**的一行。

## not_allowed_claim

- 官方 LoCoMo 评测表的 **canonical aggregate**。
- 与 Maharana et al. 本工作协议 **逐格对齐**的 reported 行。
- 「faithful / 官方完美复现」类表述。

## reproduce_command_or_script

> **必须**在仓库根（`任务一实验/`）下执行；**严禁**任何 `<your_*>` 占位符。  
> **重要**：当前 `*_report_*_fixed06.json` 是历史 driver 归档，**对应主入口已统一到 `verify_musique_sandbox.py`**；其产物可由 `audit_table_consistency.py` 与历史归档抽样对比验证（容差 `1e-3`）。

**A. 改编 100k 语料构建（一次性，artifacts 已就位时跳过）**

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
.venv_eval/bin/python experiments/build_locomo_coverage.py \
  --input data/locomo10.json \
  --num-questions 100 \
  --target-tokens 100000 \
  --seed 42
```

输出：`data/locomo_100k_qa.json`、`data/locomo_100k_snapshot.json`、`data/locomo_100k_segments.jsonl`、`data/locomo_100k_manifest.json`。

**B. PPR 基线 + HDMM 主结果（与 frozen `*_report_ppr_fixed06.json` 等价）**

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
.venv_eval/bin/python experiments/verify_musique_sandbox.py \
  --qa data/locomo_100k_qa.json \
  --snapshot data/locomo_100k_snapshot.json \
  --gamma 8.0 \
  --delta-tau 500.0 \
  --sq-source fixed \
  --sq-fixed 0.6 \
  --baseline-mode ppr \
  --report data/locomo_100k_report_ppr_fixed06_repro.json
```

**C. H2-proxy 基线 + HDMM（与 frozen `*_report_hipporag2proxy_fixed06.json` 等价）**

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
.venv_eval/bin/python experiments/verify_musique_sandbox.py \
  --qa data/locomo_100k_qa.json \
  --snapshot data/locomo_100k_snapshot.json \
  --gamma 8.0 \
  --delta-tau 500.0 \
  --sq-source fixed \
  --sq-fixed 0.6 \
  --baseline-mode hipporag2_proxy \
  --report data/locomo_100k_report_hipporag2proxy_fixed06_repro.json
```

**D. 单文件诊断与 win/tie/loss（不依赖重跑）**

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
python3 experiments/analyze_memory_bench_json.py \
  --json data/locomo_100k_report_ppr_fixed06.json
python3 experiments/analyze_memory_bench_json.py \
  --json data/locomo_100k_report_hipporag2proxy_fixed06.json
```

**E. 证据格式化与冻结表对齐审计（必跑）**

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
python3 experiments/audit/format_verifier.py
python3 experiments/audit/audit_table_consistency.py --no-color
```

## rar_audit_binding

- **格式化镇压**：`experiments/audit/format_verifier.py`。
- **冻结表对齐**：`experiments/audit/audit_table_consistency.py`（hardcoded LoCoMo PPR & H2-proxy 行；容差 `1e-3`）。
- **HDMM 归一性**：两个 fixed06 文件 `aggregate.hdmm_mean_recall{2,4}` 必须逐值相等：
  ```bash
  cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
  python3 -c "
  import json
  a = json.load(open('data/locomo_100k_report_ppr_fixed06.json'))['aggregate']
  b = json.load(open('data/locomo_100k_report_hipporag2proxy_fixed06.json'))['aggregate']
  for k in ['hdmm_mean_recall2','hdmm_mean_recall4']:
      assert abs(a[k]-b[k]) < 1e-6, f'{k}: ppr={a[k]} proxy={b[k]}'
  print('hdmm_mean_recall consistency  OK')
  "
  ```

## appendix_pointer

- `docs/plans/2026-04-16-appendix-protocol-delta-skeleton.md` — **§C.1**
- 脚注键：`fn_extension_only`、`fn_locomo_adapt`
- 改编脚本：`experiments/build_locomo_coverage.py`

## open_risk

- 「改编」与原生 metric 差异易被挑战；须与 Table 2 脚注 **fn_locomo_adapt** 一致，避免写成排行榜主结论。
- LoCoMo extension-only 设定下 100 question 抽样规模较小，置信区间可由 `analyze_memory_bench_json.py` 输出 win/tie/loss 块辅助判断；如审稿人要求 500+ question，需重做 `build_locomo_coverage.py --num-questions 500`，再走 B/C 重跑。
