# HDMM 跨角色冲突预防表（Conflict Prevention）

> 维护人：#1 首席科学家  
> 用途：明确每个工位的"独占权 / 共享权 / 只读权"，防止 W1–W4 冲刺期间互相覆盖文件、抢占资源或重复劳动。

---

## 1. 文件 / 目录所有权矩阵

> 规则：**owner** 拥有写权限；**reader** 只读；**read+propose** 可读且可在自己目录里提议改动，但不得直接 commit 到 owner 路径。

| 路径 | Owner | Reader（必须读） | Read+Propose |
|---|---|---|---|
| `HDMM_NeurIPS_2026/main.tex` | #2 | 全员 | #5（在 review_v*.md 提议） |
| `HDMM_NeurIPS_2026/references.bib` | #2 | 全员 | #5 |
| `HDMM_NeurIPS_2026/figures/` | #2 | 全员 | #3 #4（图源） |
| `experiments/*.py` | 维护者按既有惯例 | 全员 | 改动需 #1 知会 |
| `data/official_bench/**` | #4 | 全员 | #3（不写） |
| `data/longmemeval_*` | #3 | 全员 | #4（不写） |
| `data/locomo_*` | #3 | 全员 | #4（不写） |
| `data/lamp_qa_*` | #3 | 全员 | #4（不写） |
| `data/local_knowledge_graph_128k*` | #4 | 全员 | #3（不写） |
| `data/llm_cache_v3/` | 共享只读 | 全员 | 任何人不直接修改文件名 |
| `docs/plans/*frozen*` / `*freeze*` | 冻结，#1 才能改 | 全员 | 提议进 review |
| `docs/plans/2026-04-18-chief-scientist-master-plan.md` | #1 | 全员 | — |
| `docs/team/role_prompts.md` | #1 | 全员 | — |
| `docs/standup/standup_*.md` | #1 | 全员 | — |
| `docs/standup/writing_status_*.md` | #2 | 全员 | — |
| `docs/standup/experiments_A_*.md` | #3 | 全员 | — |
| `docs/standup/experiments_B_*.md` | #4 | 全员 | — |
| `docs/standup/review_*.md` | #5 | 全员 | — |
| `docs/review/**` | #5 | 全员 | — |
| `docs/rebuttal/{musique,2wikimultihopqa,hotpotqa}/evidence.md` | #4 | 全员 | #5（抽检签字） |
| `docs/rebuttal/{longmemeval,locomo,lamp_qa}/evidence.md` | #3 | 全员 | #5（抽检签字） |
| `docs/rebuttal/README.md` | #1 | 全员 | — |
| `docs/MASTER_INDEX.md` | #1 | 全员 | — |
| `HDMM_EXPERIMENTAL_SOP.md` | 冻结，#1 才能改 | 全员 | 提议进 review |

---

## 2. 资源 / 工位冲突预防

| 资源 | 优先级规则 | 仲裁人 |
|---|---|---|
| GPU（本地） | #4 multi-hop 实验 > #3 memory family ablation > #4 第二 backbone > 任何 sweep | #1 |
| GPU（云端，如使用） | 提前 24h 在 standup 留言占用窗口 | #1 |
| 大模型 API quota（GLM-4-Plus / GPT 等） | #4 official trio > #3 memory ablation > #5 协议核查 | #1 |
| `data/llm_cache_v3/` 写入 | 所有写入必须经原始 caller key 命名；禁止覆盖他人 key | 自我守门 |
| 同名 json 输出冲突 | 命名规范：`{bench}_{size}_{config}_{tag}.json`；tag 必须包含工位 ID（如 `_a` / `_b`） | #1 |

---

## 3. 写作冲突预防

- **#2 唯一写权**：`HDMM_NeurIPS_2026/main.tex`、`references.bib`、`figures/`。
- **#5 提议方式**：在 `docs/review/review_v{N}.md` 中放"建议改为"段落；不得直接编辑主文 tex。
- **#3 #4 提供素材**：图源（PDF / png）、表格 csv 通过 `figures/` 子目录提交，但只放新增，不覆盖。
- **数字回填规则**：当 #3 / #4 实验产生新数字，先更新对应 evidence.md，#5 抽检签字后，#2 才能抄入 tex。

---

## 4. 数据冲突预防

- **不得覆盖他人 owner 路径下的 json**。
- **复跑产生的新数字必须落新文件**，命名带 `_rerun_YYYYMMDD` 后缀；旧文件保留。
- **frozen 数字（main-text-tables-freeze.md 中所列路径）的 owner 实验员**若决定淘汰旧文件，需走 #1 备案。

---

## 5. claim 冲突预防

- **任何"想给主文加新模块 / 新 baseline / 新 benchmark"的请求**，必须先在 standup 留言；#1 与 #5 共同评估，通过后才能动手。
- **abstract / intro / title** 任意一字改动必须经 #1 签字（claims-freeze 是硬约束）。
- **物理符号（双曲、应力、灵魂节点、杏仁核）** 在主文出现的位置只能是 method 最后一节或附录；任何例外需 #1 单独批准。

---

## 6. 升级路径

冲突如不能在 24h 内解决，按以下顺序升级：

1. 工位之间私下沟通（< 24h）
2. 在下一次 standup 中作为议题（< 1 周）
3. #1 仲裁并书面记入下一份 standup checklist
4. 若涉及 SOP 或 claims-freeze 变更，#1 起草新版冻结文档并标注 v 号

---

## 7. 版本

- 2026-04-18 v1：W1 启动版本，与 master_index 与 standup_20260418 同步。
