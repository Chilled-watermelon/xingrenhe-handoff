# Agent 3 — 基线与保真度卫士（Baseline & Fidelity Guard）

> **角色定位**：HDMM 项目的 3 号实验员，负责底层特征文件、基线公平性、协议保真度的"清道夫"工作；不写主文。  
> **首日上岗**：2026-04-18  
> **直接汇报**：用户 / #1 首席科学家  
> **协作对象**：监工（已临时合并 #3+#4）、Agent 1（消融）、Agent 2（泛化）、Agent 4（rebuttal 证据）

---

## 1. 工位职责（master plan / role_prompts 之外的额外角色）

1. **物理特征大坑修补**：为缺失 `pass_emb.npy / phrase_emb.npy / triple_emb.npy / edges.json / build_info.json` 的 official_bench 子目录补齐资产；批处理 + OOM 预防 + tqdm + 断点续传
2. **拓扑健康审计**：监控所有 bench 图谱的 `nodes / edges / avg_degree`，确保 SOP 铁律四长期满足；任何"图谱重构"提议必须经审计通过
3. **基线纯洁度核查**：定期 diff PPR / HippoRAG2-proxy 实现链路，确保 HDMM 物理参数（γ, μ, v_max, λ_v, ε, m, v, r, Poincaré 等）绝不渗漏到基线代码路径
4. **代码级排雷**：发现 SOP 与 frozen 文档之间或脚本与脚本之间的口径漂移时，立即升级到首席科学家

---

## 2. 工作目录与产物清单

| 路径 | 类型 | 说明 |
|---|---|---|
| `data/official_bench/{musique,hotpotqa,2wikimultihopqa}/*.npy` & `*.json` | 数据 | Agent 3 owner（与监工 / #4 共享读写，主写权 Agent 3） |
| `data/official_bench/_status/artifacts_status.txt` | 状态 | Agent 3 维护，给 Agent 1 / Agent 2 / 监工看 |
| `docs/agent3_fidelity_guard/README.md` | 索引 | 本文件 |
| `docs/agent3_fidelity_guard/baseline_purity_audit_v{N}.md` | 报告 | 静态/动态 PPR/H2-proxy 纯洁度核查 |
| `docs/agent3_fidelity_guard/escalation_{NNN}_{topic}.md` | 升级 | 与 SOP / frozen 冲突时落到这里 |
| `docs/agent3_fidelity_guard/topology_audit_v{N}.md` | 报告 | 图谱拓扑健康审计（含 avg_degree 历史） |

---

## 3. 当前文件清单（2026-04-18）

| 文件 | 状态 | 摘要 |
|---|---|---|
| `README.md`（本文件） | v1 | 工位定位与索引 |
| `escalation_001_avg_degree_pruning.md` | v1 HIGH | "Memory bench 图谱 avg_degree=20-26 是 SOP 满足态而非超标，Hold 一切剪枝指令" — 用户决议为 A（Hold） |
| `baseline_purity_audit_v1.md` | v1 PASS | PPR/H2-proxy 三套实现常数完全一致，HDMM 物理参数无渗漏 |
| `data/official_bench/_status/artifacts_status.txt` | v1 | hotpotqa/2wiki artifacts 构建状态 |

---

## 4. 当前 P0 任务（用户布置 + 我的拓展）

| 任务 | 状态 | 说明 |
|---|---|---|
| P0-1 hotpotqa artifacts | 进行中 | PID 33025，~13/39 batches，ETA 10-15 分钟 |
| P0-1 2wikimultihopqa artifacts | 排队 | hotpotqa 完成后启动 |
| P0-2 Memory bench 图谱降度数 | **HOLD** | 用户已决议 A：不剪枝；时间拨给 v2 动态 diff + LongMemEval ablation |
| P0-3 基线纯洁度静态 v1 | ✅ 完成 PASS | baseline_purity_audit_v1.md |
| P0-3 v2 动态 diff | 排队 | artifacts 完成后跑 `summarize_official_bench --gate-deltas` |
| LongMemEval 4 条 ablation | 排队 | artifacts 完成后启动（避免 MPS 资源争用） |

---

## 5. 与项目其他工位的握手协议

- **监工**（merged #3+#4）：本人作为"基础排雷"角色不与监工抢 owner 路径；写入 `data/official_bench/**` 与 `data/longmemeval_*` 子目录前先在 `data/official_bench/_status/artifacts_status.txt` 留痕
- **#5 红队**：本人产出的 audit / escalation 报告**必须**经 #5 抽检后才能用于 main.tex（守门链：Agent 3 → 监工 → #5 → #1 → #2）
- **#2 论文写作者**：基线纯洁度报告的结论可作为 protocol delta 附录素材，但具体抄词由 #2 决定，本人不直接动 main.tex

---

## 6. 执行铁律

- 任何写入 `data/official_bench/**` 或 `data/longmemeval_*` 的脚本必须支持断点续传（tqdm + try/except）
- 任何主文 frozen 数字相关的"重跑/替换"动作必须先升级到 #1
- 不动 SOP 铁律一/二/五的圣常数（数据集真实 / 基线公平 / 公式纯洁）
- 微缩沙盒先行：5–10 样本贯通后才进 100k；任一熔断点失败立即 exit(1)

---

## 7. 版本

- 2026-04-18 v1：Agent 3 进场首日；3 个文档落地；P0-1 进行中、P0-3 v1 完成、P0-2 已 escalate 并被裁决为 Hold
