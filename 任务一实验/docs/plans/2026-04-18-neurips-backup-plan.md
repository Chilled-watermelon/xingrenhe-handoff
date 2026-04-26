# NeurIPS 2026 备投路径预案

> 维护人：#1 首席科学家  
> 用途：当 EMNLP 2026 触发 TURN 决策（见 `2026-04-18-go-no-go-matrix.md`）或 EMNLP 投稿被拒时，启动本预案。  
> 关联：`HDMM_NeurIPS_2026/main.tex`（已经是 NeurIPS 模板）。

---

## 1. 备投触发条件（任一满足）

1. EMNLP 2026 W4 决策为 TURN（go-no-go 总分 < 5.0 或任一 D = FAIL）
2. EMNLP 2026 投稿被拒
3. EMNLP 2026 deadline 因不可抗力错过

---

## 2. 时间窗（暂按 NeurIPS 2026 通常节奏）

| 节点 | 大致时间（待官方 CFP 确认后再锁） | 行动 |
|---|---|---|
| Abstract deadline | 2026 年 5 月中下旬 | 提交 abstract |
| Full paper deadline | 2026 年 5 月底 / 6 月初 | 提交 main + appendix |
| Author response | 2026 年 8 月 | 由 #5 主导，#1 签字 |
| 通知 | 2026 年 9 月 | — |

> 注：以官方 CFP 为准；本表仅作时间感参考。

---

## 3. 与 EMNLP 版本的差异

### 3.1 优势（NeurIPS 上有的）

- LaTeX 模板已就位（`HDMM_NeurIPS_2026/`）
- NeurIPS 篇幅 9 页（main）+ 不限附录，适合放更完整的 method derivation
- NeurIPS reviewer 对物理隐喻容忍度更高（机器学习社区基础数学背景较强）
- 更容易讲完整 dynamic memory 物理图景

### 3.2 需要补强（EMNLP 没要求但 NeurIPS 要求）

- **Theoretical / mechanism analysis** 必须更厚：
  - 至少补一条 convergence / stability 分析
  - 物理 derivation 在附录写完整，含 Poincaré ball Lemma + 关键 inequality
- **Reproducibility checklist** 必须填完整
- **Broader impact** 必须有
- **Code release commitment** 建议给

### 3.3 主文骨架变更（相对 EMNLP）

| 节 | EMNLP | NeurIPS |
|---|---|---|
| Abstract | 5 句精简 | 5 句精简（同款，可微调） |
| Intro | ≤1.5 页 | ≤1.5 页（更聚焦机器学习贡献） |
| Related work | ≤1 页 | ≤1 页（弱化 NLP-only baseline，强化 graph / memory) |
| Method | 物理→工程双语；物理在末段 | 物理→工程双语；附录大幅扩 derivation |
| Experiments | 同 EMNLP 主表 | 同 EMNLP 主表 + 增加 mechanism analysis |
| Discussion | 简短 | 含 limitations + broader impact |

---

## 4. NeurIPS 版主表与 EMNLP 一致

不重新跑实验。直接复用：

- Table 1：multi-hop trio
- Table 2：memory family
- Table 3：efficiency
- Table 4：ablation
- Appendix：protocol delta + Poincaré derivation + reproducibility checklist + broader impact

---

## 5. 启动后第一周必交付

| 编号 | 工位 | 交付物 |
|---|---|---|
| N1-T1 | #2 | 主文 EMNLP → NeurIPS 模板移植 + 新增 broader impact / limitations 节 |
| N1-T2 | #2 | 附录扩展 Poincaré derivation 完整版 + reproducibility checklist |
| N1-T3 | #5 | 按 NeurIPS reviewer 风格出 attack_list_neurips_v1.md |
| N1-T4 | #3 / #4 | 不动主表数据；只补 mechanism analysis 所需的 1–2 条 sanity 实验（如 mass separation 在 LongMemEval 上一行） |
| N1-T5 | #1 | 决策日志记入 TURN 触发原因；与 EMNLP rebuttal 经验同步 |

---

## 6. 与 EMNLP 投稿不冲突的并行策略

> 假设我们已 GO 投了 EMNLP，并不知道结果时（5-16 → 7 月）：

- 不主动改动主文资产
- #2 仅在 `HDMM_NeurIPS_2026/` 下保留 EMNLP 提交版的 git tag（如果有 git）
- #3 #4 在等待期可推进 mechanism / sanity 补强（投 NeurIPS 时直接用）
- #5 持续维护 attack_list（EMNLP rebuttal 与 NeurIPS submit 共用底稿）

---

## 7. 风险与缓解

| 风险 | 概率 | 影响 | 缓解 |
|---|---|---|---|
| EMNLP 被拒 + NeurIPS deadline 紧迫 | 中 | 高 | 本预案常备；W4 决议时即开始 NeurIPS 模板对齐工作 |
| EMNLP 提交后才发现重大数字问题 | 低 | 高 | D1 在 GO 前必须 PASS；提交后第一时间记入 decision_log |
| NeurIPS 评审更看重理论而我们只准备了工程版 | 中 | 中 | 附录 derivation 在 W3 就开始写（即使 EMNLP 不需要） |
| EMNLP 录用但 NeurIPS 需要差分版本 | 低 | 低 | NeurIPS 不与 EMNLP 同时投同一篇；如需，等 EMNLP 决议出来再决定 |

---

## 8. 版本

- 2026-04-18 v1：初版备投预案；与 go-no-go-matrix 与 master plan 时间线一致。
