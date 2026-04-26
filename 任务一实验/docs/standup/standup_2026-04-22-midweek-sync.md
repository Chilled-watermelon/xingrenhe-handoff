# HDMM 周中同步 Checklist — 2026-04-22（W1 mid-week）

> 主持：#1-CS（首席科学家）
> 形式：异步对齐（每位 Agent 在 4-22 18:00 前回执，回执写在 `docs/coords/writers_handshake.jsonl` 或 `docs/coords/README.md` §3.2）
> 时长：本会议本身阅读 ≤ 8 分钟
> 上位档：`docs/standup/standup_20260418.md`（W1 启动版）、`docs/coords/agents_alignment_2026-04-18.md`（7-Agent 协同卡）、`docs/plans/2026-04-18-disease-narrative-v0.md` v1（病理叙事）、`docs/review/review_v2.md`（K1-K7 + ROI 清单）

---

## 0. 本周已经发生的关键变化（4-18 → 4-22）

1. **7-Agent 协同卡 v0 落盘**：角色编号统一为 #1-CS / #2a-PW / #2b-PW / #3-EA / #4-EB / #5-RR；之前的 "#1 PW" / "#2 PW" 模糊编号作废。
2. **review_v2 揭出 K6 致命问题**：value-governed framework 主张实际只挂 LongMemEval(postgt) 一个 bench；已纳入本周必清单 §1。
3. **#1-CS 经用户授权临时兼职 #2a-PW，已完成 main.tex 6 项 polish**（4-18 17:55，详见 handshake.jsonl 17:55 type:complete）：abstract / intro / contributions §1 插入 `value-decoupled retrieval` 命名（出现 3 次），discussion §481 改名为 "Two-mechanism decomposition"，删 L64-69 陈旧 TODO + L139-142 + L218-222 两处 Poincaré 字眼；NF-1 新发现归 review_v3 备料。
4. **disease-narrative v0 → v1**：与 review_v2 ROI 对账完毕；新增 §10 K6 关联段。

---

## 1. 周中必须对齐的 5 件事（每件都有 owner + 状态字段）

| # | 项 | Owner | 截止 | 当前状态 | 阻塞 |
|---|---|---|---|---|---|
| **C-1** | discussion §481-507 K6-1 polish 已通过 #5-RR fidelity 抽检 | **#5-RR** | 4-22 18:00 | pending | 无（main.tex 已就绪） |
| **C-2** | LongMemEval 4 行 ablation（K6-2 LongMem 端）首批 json 落盘 | **#3-EA** | 4-23 18:00 | pending | postprocess_longmem_attach_type.py 未写（disease v1 §6 已派） |
| **C-3** | 2Wiki 4 行 ablation（K6-2 multi-hop 端）首批 json 落盘 | **#4-EB** | 4-23 18:00 | pending | run_official_hipporag2.py 需扩 4 个 ablate flag（disease v1 §6 已派） |
| **C-4** | partial-merge：staging method §3.5 / discussion 5 段 Limitations / appendix §A.3-A.5 合入 main.tex | **#2b-PW** | 4-23 18:00 | pending | main.tex 由 #1-CS 在 4-18 改过，需先 git diff 核对避免冲突 |
| **C-5** | dense-only baseline 三 bench json 落盘（R9 应对） | **#4-EB** | 4-25 18:00 | pending | run_official_dense_only.py 待派生（可由 run_official_hipporag2.py 派生） |

回执方式：每位 owner 在 4-22 18:00 前在 handshake.jsonl 或 coords/README.md 追一条 `type: progress`，summary 写当前完成度（0/25/50/75/100%）+ 阻塞。

---

## 2. K6 / R8 闭环验证清单（#5-RR W1 末必查）

| # | 验证项 | 数据源 | 通过标准 | 不通过怎么办 |
|---|---|---|---|---|
| V1 | abstract 中 `value-decoupled retrieval` 出现 ≥ 1 | main.tex L65 | grep 命中 | type:warn 给 #1-CS |
| V2 | intro 第 1 段中 `value-decoupled retrieval` 出现 ≥ 1 | main.tex L106 | grep 命中 | 同上 |
| V3 | contribution §1 含 `we identify and name *value-decoupled retrieval*` | main.tex L154 | grep 命中 | 同上 |
| V4 | discussion §481 段标题为 "Two-mechanism decomposition of the observed gains" | main.tex L481 | grep 命中 | 同上 |
| V5 | main.tex 中**不**出现 `jointly satisfy both conditions` | grep | grep 未命中 | 同上 |
| V6 | main.tex 中 `Poincaré` / `Poincare` 字眼仅出现在 L14 头部注释 + Appendix A | grep | grep 行号检查 | 同上 |
| V7 | LongMemEval 4 行 ablation 中至少 `w/o value` 与 `w/o retention` 在 LongMemEval 上 R@2 显著低于 full | C-2 落盘 json | aggregate.hdmm_mean_recall2 < 0.20 | type:warn 给 #3-EA + #1-CS |
| V8 | 2Wiki 4 行 ablation 中 `flat retrieval` 显著低于 full | C-3 落盘 json | aggregate.hdmm_recall5 < 0.50 | type:warn 给 #4-EB + #1-CS |

→ #5-RR 把 V1-V8 全部抽完，落 `docs/review/protocol_audit_v1.md` 或追加 `docs/review/midweek_audit_2026-04-22.md`。

---

## 3. 阻塞 / 风险升级通道（不变）

| 类型 | 找谁 |
|---|---|
| 数字与 frozen 不一致 / json 缺失 | #3-EA 或 #4-EB，必要时升 #1-CS |
| 协议口径（postgt / loose / extension-only） | #5-RR |
| 物理参数 / 公理设计 | #1-CS |
| GPU / API / 云 SSH 配额冲突 | #1-CS（仲裁） |
| claim 边界 / abstract 措辞 | #1-CS |
| 主文文字争议 | #5-RR → #1-CS |
| main.tex 节级所有权争议 | 按 writers_coordination_v1.md §5 升级路径 |

> **新增提示**：用户已交付云端 SSH 与 API 密钥（jiangh@10.103.16.22 + new.lemonapi.site）；所有跨工位的云端使用必须先在 handshake.jsonl 留 `type: claim`（含预计耗时 / 端点 / 模型），#1-CS 24h 内回 ack。**密钥不入任何 git / docs 工程文件**；建议各 Agent 用本地 ~/.config/hdmm/cloud.env 或环境变量管理。

---

## 4. 下半周（4-22 → 4-25）展望

| Owner | 4-22 → 4-25 主任务 |
|---|---|
| #1-CS | 4-25 18:00 验：C-1 ~ C-5 五件齐 → 出 standup_2026-04-25 W1 终验 + W2 启动 checklist |
| #2a-PW | 等 #5-RR 抽检反馈；polish §4.4.2 placeholder 段（review_v2 §M9）+ references.bib hygiene |
| #2b-PW | C-4 partial-merge + LH-3 (Appendix B.3 论证 postgt 公平性) + LH-4 (Theorem 1 capability corollary) |
| #3-EA | C-2 + question_type csv handoff to #2b-PW |
| #4-EB | C-3 + C-5 + multi-hop n_supporting csv handoff to #2b-PW |
| #5-RR | V1-V8 抽检 + 起 negative_pred_v1.md（disease v1 §6 已派）+ 把 NF-1 写进 attack_list_v1 |

---

## 5. 守门红线（重申，无例外）

1. 不得发明数字；任何主文 / abstract / 表格数字必须能 1:1 指向 `data/*.json` 的 `aggregate`。
2. 基线标签：`HippoRAG2 PPR` / `HippoRAG2 proxy`；禁用 `official faithful reproduction`。
3. 物理符号（双曲、应力、灵魂节点、杏仁核）只在 appendix:physics 出现；abstract / intro / related / discussion / conclusion / contributions 一律工程术语。
4. 不得擅自修改 SOP 物理常数（γ=8.0 / μ=1.0 / v_max=1.0 / λ_v=0.3 / ε=1e-4）。
5. 不得擅自加入主文新模块或新任务族；任何新增需向 #1-CS 申请。
6. **新规**：不得在 docs / git 中存放任何云端密钥 / SSH 凭证；违者由 #1-CS 立即 git rm + 通报。

---

## 6. 版本

- 2026-04-22 v0：W1 mid-week sync 首版；含 C-1 ~ C-5 五件 + V1-V8 验证清单 + 云端密钥红线。
