# HDMM 项目主索引（Master Index）

> 维护人：#1 首席科学家（**2026-04-18 18:50 起：监工临时接管 #1**，用户授权；详见 `decision_log.md` D-2026-04-18-09 + `supervisor/README.md` 临时角色合并节）
> 用途：所有成员入场第一份阅读材料；任何文档新增 / 重命名都必须更新本索引。

---

## 0. 项目身份

- 方法名：**HDMM**（不再用 `杏仁核` 作为论文方法名）
- 论文类型：方法论文（method paper）
- 投稿目标：**EMNLP 2026 main**（主） + **NeurIPS 2026**（备）
- 一句话主张：*HDMM is a value-governed dynamic memory framework that unifies user-relevant memory weighting, time-aware retention, geometry-aware graph retrieval, and evidence-triggered revision for long-term LLM agents.*
- 四关键词：`value` / `retention` / `retrieval` / `revision`
- **Agent 配置（2026-04-18 v2 — 7 Agent 阵容）**：
  - **#1 首席科学家**（2026-04-18 18:50 起监工临时兼任）
  - **#2a Paper Writer 1**（main.tex / abstract / intro / related work / contribution）
  - **#2b Paper Writer 2**（main.tex method / experiments / discussion / conclusion / appendix；emergency-merge 主力）
  - **#3 Agent 3 (`agent3_fidelity_guard`)** — Baseline & Fidelity Guard（基线与保真度卫士；不直接做主 ablation 而是 audit + 排雷；持有 LongMemEval ablation runner）
  - **#4 Agent 4-EB-RAR** — Multi-hop & Efficiency + Evidence Custodian（持有 multi-hop trio runner + audit_table_consistency / format_verifier 工具 + RAR 模板维护权）
  - **#5 Reviewer / Red Team** — 真身仍未入位（A-15 / O-14 双红牌；W1-T7 deadline 4-23）
  - **监工 (Supervisor)** — 第三方观察者；2026-04-18 多轮临时角色合并：15:15 接 #3+#4 → 17:21 closure；18:30 自任独立 shadow reviewer（`docs/supervisor/review/`）；18:50 接 #1 首席科学家

---

## 1. 顶层指挥文档

| 文档 | 路径 | 谁必读 |
|---|---|---|
| 首席科学家总体规划 | `docs/plans/2026-04-18-chief-scientist-master-plan.md` | 全员 |
| 团队角色 prompts | `docs/team/role_prompts.md` | 全员 |
| 本周站会 checklist | `docs/standup/standup_20260418.md` | 全员 |
| 跨角色冲突预防表 | `docs/conflict_prevention.md` | 全员 |
| 协作沟通合同 | `docs/collaboration_contract.md` | 全员（强制） |
| 一页纸故事脊柱 | `docs/story_one_pager.md` | 全员（#2 写作必备） |
| 对标定位简报 | `docs/positioning_brief.md` | 全员（#2 + #5 必备） |
| 术语表 + 物理→工程双语映射 | `docs/glossary.md` | 全员（#2 写作必备） |
| EMNLP W4 决策矩阵 | `docs/plans/2026-04-18-go-no-go-matrix.md` | 全员 |
| NeurIPS 2026 备投预案 | `docs/plans/2026-04-18-neurips-backup-plan.md` | 全员 |
| Rebuttal 政策 | `docs/plans/2026-04-18-rebuttal-policy.md` | 全员（投稿后必备） |
| 首席科学家决策日志 | `docs/decision_log.md` | 全员（只 #1 写；监工 18:50 起临时兼写） |
| 实验最高 SOP（六大铁律） | `HDMM_EXPERIMENTAL_SOP.md` | 全员 |
| **跨实验员握手簿（#3 ↔ #4）** | `docs/coords/README.md` | #3 #4 必读，#1 #5 选读 |
| **跨写作者协调（#2a ↔ #2b）** | `docs/coords/writers_coords.md` | #2a #2b 必读，#1 #5 选读 |
| **二写作者共享握手日志** | `docs/coords/writers_handshake.jsonl` | #2a #2b 共写，监工 / #5 选读 |
| **全场监工记录簿** | `docs/supervisor/README.md` | 全员选读，#1 必读 |
| **Agent 3 卫士工位 README** | `docs/agent3_fidelity_guard/README.md` | #3 自维，#1 / #2 / #5 选读 |
| **Agent 3 escalation 与 audit 报告** | `docs/agent3_fidelity_guard/{escalation_*,baseline_purity_audit_*}.md` | #1 必读，#2 / #5 选读 |
| **#4 RAR 硬化报告 + ablation 发现** | `docs/rebuttal/RAR_HARDENING_REPORT_2026-04-18.md` + `docs/rebuttal/ablation_findings_2026-04-18.md` | #1 / #5 必读，#2 选读 |
| **Coords 提案目录（O-N 缓解 / K-N 攻击辅助）** | `docs/coords/proposals/` | 提案 owner 必读，#1 拍板时必读 |

---

## 2. 冻结文档（Frozen — 不得擅改）

| 文档 | 路径 | 关键作用 |
|---|---|---|
| 论文 claims 冻结 | `docs/plans/2026-04-13-paper-claims-freeze.md` | 主张、4 关键词、3 任务族 |
| 主文表格冻结 | `docs/plans/2026-04-16-main-text-tables-freeze.md` | Table 1/2 数字 + 脚注键 |
| 基线 fidelity 主表 | `docs/plans/2026-04-14-baseline-fidelity-master-table.md` | official 数字块 + 标签规则 |
| 基线参考表 | `docs/plans/baseline-reference-sheet.md` | 文献锚点总表 |
| 发文封装清单 | `docs/plans/2026-04-15-paper-packaging-checklist.md` | 主表 / 附录 / rebuttal 三层封装 |
| Appendix Protocol Delta 骨架 | `docs/plans/2026-04-16-appendix-protocol-delta-skeleton.md` | 附录 A/B/C 三节 |

---

## 3. 数据与产物

| 类别 | 路径 | 备注 |
|---|---|---|
| Multi-hop trio 主表数据 | `data/official_bench/{musique,2wikimultihopqa,hotpotqa}/eval_gamma1.0_sq0.6_n1000.remote.json` | Table 1 唯一权威路径 |
| LongMemEval postgt | `data/longmemeval_s_100k_gamma_1_{ppr,hipporag2proxy}_fixed06_postgt.json` | Table 2 LongMemEval 行 |
| LoCoMo 100k 改编 | `data/locomo_100k_report_{ppr,hipporag2proxy}_fixed06.json` | Table 2 LoCoMo 行 |
| LaMP-QA sc_100k 改编 | `data/lamp_qa_sc_100k_report_{ppr,hipporag2proxy}_fixed06.json` | Table 2 LaMP-QA 行 |
| 图谱资产 | `data/local_knowledge_graph_128k*.{gml,pkl}` | 由 #4 维护 |
| LLM cache | `data/llm_cache_v3/` | 全员只读 |

---

## 4. 写作工程

| 文件 | 路径 | 负责人 |
|---|---|---|
| 主 tex | `HDMM_NeurIPS_2026/main.tex` | #2 |
| 引用 | `HDMM_NeurIPS_2026/references.bib` | #2 |
| 图 | `HDMM_NeurIPS_2026/figures/` | #2（图源 #3 #4 提供） |
| 当前 PDF | `HDMM_NeurIPS_2026/main.pdf` | 自动产物 |

---

## 5. Rebuttal 证据包

入口：`docs/rebuttal/README.md`

| benchmark | 子目录 | evidence.md 状态（2026-04-18 v2 更新） |
|---|---|---|
| MuSiQue | `docs/rebuttal/musique/evidence.md` | ✅ **RAR 升级版**（#4 RAR 大管家 16:45-50 写；含 frozen_aggregate_numbers + Protocol Delta + 4-5 复现命令 + rar_audit_binding） |
| 2WikiMultihopQA | `docs/rebuttal/2wikimultihopqa/evidence.md` | ✅ **RAR 升级版**（同上） |
| HotpotQA | `docs/rebuttal/hotpotqa/evidence.md` | ✅ **RAR 升级版**（同上） |
| LongMemEval | `docs/rebuttal/longmemeval/evidence.md` | ⚠️ **过渡版**（监工 17:00 补 frozen_aggregate_numbers；待 #4-EB-RAR W2 升 RAR 模板） |
| LoCoMo | `docs/rebuttal/locomo/evidence.md` | ⚠️ **过渡版**（同上） |
| LaMP-QA | `docs/rebuttal/lamp_qa/evidence.md` | ⚠️ **过渡版**（同上） |

> 维护规则：multi-hop 三个 RAR 升级版由 #4-EB-RAR 维护；memory 三个过渡版由监工 17:00 临时补，owner 在 #3 / #4-EB-RAR；W2 内 #4-EB-RAR 应升级 RAR 模板。
> 数字源唯一性：所有 evidence.md frozen_aggregate_numbers 必须 1:1 对齐 `2026-04-16-main-text-tables-freeze.md`（D-2026-04-18-09 第 6 项决议）。

---

## 6. 评审 / 红队产物

| 文件模式 | 路径 | 负责人 |
|---|---|---|
| 攻击清单 | `docs/review/attack_list_v{N}.md` | #5 |
| 模拟评审 | `docs/review/review_v{N}.md` | #5 |
| 协议审计 | `docs/review/protocol_audit_v{N}.md` | #5 |

---

## 7. 站会 / 周报

| 文件模式 | 路径 | 负责人 |
|---|---|---|
| 站会 checklist | `docs/standup/standup_YYYYMMDD.md` | #1 |
| 写作周报 | `docs/standup/writing_status_YYYYMMDD.md` | #2 |
| 实验周报 A | `docs/standup/experiments_A_YYYYMMDD.md` | #3 |
| 实验周报 B | `docs/standup/experiments_B_YYYYMMDD.md` | #4 |
| 评审周报 | `docs/standup/review_YYYYMMDD.md` | #5 |

---

## 8. 历史草稿（仅参考，不做主文唯一来源）

- `0305实验与任务.docx`
- `0311 理论完备版1.0.docx`
- `0312任务调研与描述.docx`
- `任务实验三.docx`
- `📝 Task 1 终局科学报告.docx`
- `paper_scout_emnlp2025/emnlp2026_evidence_chain_v1.md`
- `paper_scout_emnlp2025/emnlp2026_evidence_chain_v2_public_consensus.md`

---

## 9. 版本

- 2026-04-18 v1：W1 启动主索引。
- 2026-04-18 v2（监工接 #1 后更新）：
  - §0 加 7 Agent 阵容（含 #2a/#2b 双 Writer + Agent 3 fidelity_guard + Agent 4-EB-RAR）
  - §1 加 docs/coords/ + docs/supervisor/ + docs/agent3_fidelity_guard/ + docs/coords/proposals/ + Agent 4 RAR 报告 + ablation_findings 索引（消化 A-10 / A-13 / A-14）
  - §5 改 evidence.md 状态从"4 行待补"为"3 RAR 升级版 + 3 过渡版"（消化 A-13 stale）
  - 数字源唯一性规则明文（消化 A-3 + D-09 第 6 项）
