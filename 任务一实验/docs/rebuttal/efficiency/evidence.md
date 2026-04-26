# Efficiency (E4) — evidence（rebuttal pack）

> **维护**：HDMM 项目 4 号实验员（RAR 级证据大管家）  
> **审计绑定**：`experiments/audit/audit_table_consistency.py` v3 § Extension Audits → efficiency_summary.json schema  
> **格式化绑定**：`experiments/audit/format_verifier.py`（efficiency JSON 已镇压）  
> **本页结构**：reported_reference · value_source · frozen_aggregate_numbers · protocol_note · **Protocol Delta** · allowed/not_allowed_claim · reproduce_command · rar_audit_binding · appendix_pointer · open_risk

---

## reported_reference

- **强基线锚点**：HippoRAG 2 (Gutiérrez et al., arXiv:2502.14802v2) 报告 retrieval cost 仅在 §6 中以 "indexing time" 描述；**未**给出 per-query latency / context tokens / memory size 三列联合表，因此**无 canonical efficiency table** 与本工作 1:1 对齐。
- **协议设计参考**：review_v2 Tier B #9 ("E4 缺失") + main.tex 行 458-460 的 efficiency table placeholder。

## value_source

- 主审计路径（**绝对路径**）：
  - `/Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验/data/official_bench/efficiency_summary.json`
- **schema_version**：v0.3（监工 L-..-22 落地；含 18 行 = multi-hop trio × 3 system + memory family 3 bench × 3 system）
- **图谱统计行**（已填，6 行）：
  - LongMemEval：`graph_nodes=3937`, `graph_edges=40907`, `graph_avg_degree=20.78`（满足 SOP 铁律四 > 2.0）
  - LoCoMo：`graph_nodes=3780`, `graph_edges=49128`, `graph_avg_degree=25.99`
  - LaMP-QA：`graph_nodes=4359`, `graph_edges=43417`, `graph_avg_degree=19.92`
- **磁盘 artifact size**（已填，3 行）：
  - musique：`memory_size_mb=250.0`（pass_emb.npy + phrase_emb.npy + triple_emb.npy + edges.json 等总和）

## frozen_aggregate_numbers

> **当前 v0.3 不含**完整 latency / context_tokens 数字；以下表展示**已填 + 待填**字段的 RAR audit 状态（每行格式: 字段 → 现值 → 状态）。

| 字段 | 类型 | 现值（v0.3） | RAR 状态 |
| --- | --- | --- | --- |
| `schema_version` | string | "v0.3" | ✅ audit PASS |
| `rows[]` 数量 | int | 18 | ✅ audit PASS（n > 0） |
| `gamma`（每行） | float | {1.0, 8.0} | ✅ audit PASS（VALID_GAMMA） |
| `graph_avg_degree` | float | 19.92 / 20.78 / 25.99 | ✅ 全部 > 2.0（SOP 铁律四） |
| `baseline_label` | string | {PPR, H2-proxy, HDMM, HippoRAG2 PPR, HippoRAG2 proxy} | ✅ audit PASS（VALID_BASELINE_LABEL） |
| `memory_size_mb` | float | 250.0（musique）/ null（其他 5 bench） | ⚠️ **5 bench null** — 需要回拉 artifacts |
| `context_tokens_avg` | float | null（全部 18 行） | ⚠️ **全 null** — 需要 instrumented runner |
| `context_tokens_p95` | float | null（全部 18 行） | ⚠️ 同上 |
| `retrieval_latency_ms_avg` | float | null（全部 18 行） | ⚠️ **全 null** — 需要 instrumented runner |
| `retrieval_latency_ms_p95` | float | null（全部 18 行） | ⚠️ 同上 |
| `git_rev` | string | null | ⚠️ no git repo 在 task root（监工 L-..-22 已记录） |

## protocol_note

- **schema 设计**：每行 = (benchmark, system, k 系列指标)；不变量见 `audit_table_consistency.py` v3 `audit_efficiency_invariants()`
- **当前 v0.3 状态**：监工 L-..-22 在 17:25 落地的 v0；**latency / context_tokens 字段需要 instrumented runner 才能填**。
- **Roadmap**：RAR-aligned `R-04 / R-06` 不直接生 latency；W2 内 `Q-W2-05`（priority queue）由 #4 + #3 协作补 latency。
- **资源 fairness**：HDMM vs PPR vs H2-proxy 三个 system 共享同一 graph + 同一 embedding，所以 `memory_size_mb` 在三 system 间相同（仅 retrieval 阶段不同）。

## Protocol Delta

> 与 HippoRAG 2 论文 efficiency 报告口径之间的偏离点。

| # | Delta 项 | HippoRAG 2 | 本工作 | 影响 | 缓解 / 应对 |
| --- | --- | --- | --- | --- | --- |
| E.1 | per-query latency 报告 | 论文 §6 仅报 indexing time | v0.3 全 null；待 instrumented runner | reviewer 会问"HDMM 是否堆 latency 换 R@k？" | 主文 + 附录脚注 `fn_efficiency_pending`；W2-Q-W2-05 补一行 |
| E.2 | context tokens 报告 | 论文未明示 | v0.3 全 null | 同上 | 同上 |
| E.3 | memory size（disk） | 论文未明示 | v0.3 musique 250 MB；其他 5 bench null（artifact 缺） | 跨 bench 比较受限 | O-11（监工 overlap_register）已记录；W2 回拉 artifacts |
| E.4 | git_rev 可追溯 | 论文用 GitHub release tag | v0.3 null（task root 非 git repo） | 复现身份不明 | 在 RAR_HARDENING_REPORT §7 / git 不可用，记录 `commit hash` from external sync |

## allowed_main_text_claim

- 仅报告**已 audited 的字段**（schema_version / row count / graph_avg_degree / baseline_label）。
- 不报 latency / tokens / memory_size 数字直到 instrumented runner 落地。

## not_allowed_claim

- "HDMM efficiency on par with PPR" — **数据不足**，禁止此 claim。
- "Memory family 与 multi-hop trio 同等 efficiency" — **未测**，禁止。
- "HDMM 不增加显著 cost" — 没有 latency 数字，无法验证。

## reproduce_command_or_script

> **必须**在仓库根（`任务一实验/`）下执行。

**A. 验证 efficiency_summary.json schema 与图谱不变量**

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
python3 experiments/audit/audit_table_consistency.py --no-color
```

预期：`[efficiency_summary.json]  rules=2 pass=2 fail=0`

**B. 重新生成 efficiency_summary.json v0.x（监工 / RAR 共写权）**

```bash
# 当前 v0.3 由监工 L-..-22 手工落地（基于 data/*.json metadata）
# 待 instrumented runner 就位后改用：
# .venv_eval/bin/python experiments/instrument_efficiency_bench.py \
#   --datasets musique,2wikimultihopqa,hotpotqa,longmemeval,locomo,lamp_qa \
#   --out data/official_bench/efficiency_summary.json
```

> 注：`instrument_efficiency_bench.py` 现为 stub；W2-Q-W2-05 #4 + #3 协作补完。

**C. RAR 镇压新生 efficiency_summary.json**

```bash
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
python3 experiments/audit/format_verifier.py
```

## rar_audit_binding

- **format_verifier.py**：efficiency_summary.json 已镇压（21 + 27 floats over v0.2 → v0.3）
- **audit_table_consistency.py v3**：`audit_efficiency_invariants()` 检查 schema_version / rows count / gamma / graph_avg_degree / baseline_label
- **本 evidence**：当 instrumented runner 落地后，新增 `efficiency_consistency_verifier.py`（待实现）做 latency / tokens 字段的合理性检查（如 latency_p95 < 10×latency_avg、tokens_p95 < 1.5×tokens_avg 等）

## appendix_pointer

- `docs/coords/proposals/RAR_aligned_experiment_roadmap_2026-04-18.md` §1 - efficiency 候选实验
- `docs/plans/2026-04-18-experiment-priority-queue.md` Q-W2-05 - efficiency latency W2 任务
- `docs/supervisor/overlap_register.md` O-11 - HotpotQA/2Wiki artifact 缺失（影响 memory_size 字段）

## open_risk

- **R-eff-01（HIGH）**：reviewer 看到 main.tex §4.4 的 "efficiency comparison" placeholder + v0.3 全 null 的 efficiency_summary.json，会立即怀疑 "HDMM 是否堆开销换 R@k"。**Mitigation**：W1 末 / W2 初优先 instrument latency on LongMemEval (postgt) + MuSiQue 各 1 行（最小可披露）。
- **R-eff-02（MED）**：efficiency table 必须 reviewer 可一键复现；当前 schema 无 `git_rev`，audit 给 WARN（不 fail）。
- **R-eff-03（LOW）**：监工 L-..-20 提议 owner 转归 #4-EB-RAR；正式确认前任何 efficiency_summary.json 写入需在 task_radar.md 登记。
