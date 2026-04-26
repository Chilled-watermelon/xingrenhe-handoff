# HDMM 首席科学家总体规划（Chief Scientist Master Plan）

> 版本：v1（2026-04-18）  
> 角色：首席科学家 + 1 号负责人  
> 适用范围：HDMM 论文从当前状态到 EMNLP 2026 / NeurIPS 2026 投稿与 rebuttal 全周期  
> 上位档：本文件居于所有 plan 文档之上；与既有冻结文件（claims-freeze、main-text-tables-freeze、baseline-fidelity-master-table 等）一致，遇冲突以本文件为最终决议。

---

## 0. TL;DR（指挥层结论）

1. **方法名 / 主张已冻结，不再扩散**：方法名 `HDMM`，主张为 *value-governed dynamic memory*；四关键词 `value / retention / retrieval / revision`。
2. **主表数据已具备 P0 闭环**：multi-hop trio（MuSiQue / 2Wiki / HotpotQA）+ memory family（LongMemEval postgt / LoCoMo / LaMP-QA）数字已封版（`2026-04-16-main-text-tables-freeze.md`）。
3. **当前最大风险（按命中率排序）**：
   - R1 `baseline fidelity`：MiniLM ≠ NV-Embed-v2；Hotpot/2Wiki 启发式 OpenIE ≠ 论文 GPT-OpenIE。
   - R2 `LongMemEval postgt 协议非原生`，需要在主文/附录用极清晰的脚注框定。
   - R3 `LoCoMo / LaMP-QA 为 extension-only`，只能讲相对增益，不能宣称击败 canonical aggregate。
   - R4 `claim 过宽 / 任务过散`：必须严格按 3 个任务族写作，不许 dynamic update 喧宾夺主。
   - R5 `物理叙事抢戏`：HDMM 物理隐喻（双曲、应力、灵魂节点）若放在主文 intro/method 显眼处，会立刻把 EMNLP 审稿人推开。
4. **投稿主战场**：EMNLP 2026 main（首选） + NeurIPS 2026（备投，已有 LaTeX 模板和数据）。
5. **执行节奏**：4 周内完成主文一版可投稿草稿；2 周做内部 reviewer 模拟攻击；再 1 周补强 + 提交。Rebuttal 资产需要在投稿前就搭好骨架。

---

## 1. 项目调研与定位（事实层）

### 1.1 已确定事实

- **方法名**：`HDMM`（不再用「杏仁核」做论文方法名）。
- **论文类型**：方法论文；不是 benchmark 论文，不是纯理论论文。
- **一句话主张**（来自 `2026-04-13-paper-claims-freeze.md`）：
  > HDMM is a value-governed dynamic memory framework that unifies user-relevant memory weighting, time-aware retention, geometry-aware graph retrieval, and evidence-triggered revision for long-term LLM agents.
- **主任务族（3 条，已冻结）**：
  1. Long-term interactive memory
  2. Personalized memory / user modeling
  3. Multi-hop retrieval and evidence discovery
- **主表已封版数字**（来源：`docs/plans/2026-04-16-main-text-tables-freeze.md`，全部抄自 `data/...json` 的 `aggregate`，0–1 标度）：

  **Table 1 — Public multi-hop trio**

  | Bench | 行 | R@2 | R@4 | R@5 | R@10 |
  |---|---|---|---|---|---|
  | MuSiQue | PPR | 0.0715 | 0.1208 | 0.1484 | 0.2776 |
  |  | H2-proxy | 0.2307 | 0.3004 | 0.318 | 0.368 |
  |  | **HDMM** | **0.3032** | **0.3593** | **0.3757** | **0.4245** |
  | 2Wiki | PPR | 0.2245 | 0.3113 | 0.354 | 0.5315 |
  |  | H2-proxy | 0.4265 | 0.531 | 0.5543 | 0.616 |
  |  | **HDMM** | **0.5128** | **0.597** | **0.618** | **0.6623** |
  | HotpotQA | PPR | 0.1915 | 0.3005 | 0.359 | 0.5485 |
  |  | H2-proxy | 0.3665 | 0.4755 | 0.5055 | 0.59 |
  |  | **HDMM** | **0.58** | **0.704** | **0.74** | **0.8055** |

  **Table 2 — Memory family（headline R@2 / R@4，0–1）**

  | Bench | PPR R@2 / R@4 | H2-proxy R@2 / R@4 | HDMM R@2 / R@4 |
  |---|---|---|---|
  | LongMemEval (postgt) | 0.0861 / 0.1352 | 0.1129 / 0.1753 | **0.2361 / 0.3063** |
  | LoCoMo (100k 改编) | 0.0606 / 0.0776 | 0.0795 / 0.1049 | **0.2390 / 0.3597** |
  | LaMP-QA (sc_100k 改编) | 0.2118 / 0.2521 | 0.2504 / 0.2570 | **0.3238 / 0.4843** |

- **已具备的工程资产**：
  - 完整的 SOP（`HDMM_EXPERIMENTAL_SOP.md` 六大铁律）
  - NeurIPS 2026 LaTeX 工程（`HDMM_NeurIPS_2026/`，已可编出 `main.pdf`）
  - rebuttal 证据目录骨架已在 `docs/rebuttal/` 下分 6 个 benchmark
  - 数据与脚本：`experiments/` ≈60+ 脚本，`data/` 多个 100k 报告 + official_bench 三集 json

### 1.2 待补的关键空缺

- 主文 LaTeX 文本与 `main-text-tables-freeze.md` 数字未做最终对齐（需要把封版数字抄入 tex）。
- **效率 / 鲁棒性表（E4）**未冻结：context tokens / retrieval latency / memory size 三列还没有汇总 json。
- **模块 ablation 表（E5）**只有部分（gamma sensitivity 已有 csv），still 缺：
  - `w/o value`
  - `w/o time-aware retention`
  - `flat retrieval`
  - `w/o revision`
- **第二 backbone 泛化（E7）**仅作为投稿后增强，不进 P0。
- **rebuttal 证据包的 6 个子目录**仅有 README 占位，需要按封装清单补齐每个 bench 的 evidence.md。
- 中文 docx 草稿（0305/0311/0312/Task1 终极报告）与英文方法论尚未做形式上的对齐归并。

### 1.3 与对标论文的差距判断

- 对标 `终极对标论文.pdf` 的核心强点是**实验骨架完整 + claim 收敛**，而非「方法新」。
- 我们当前在「方法新」上没有问题，最大短板是：
  - 主文 narrative 还没有把数字-脚注-protocol delta 一次性钉死；
  - ablation 不完整；
  - 物理叙事比例需要压到方法节末段或附录。

---

## 2. 中保（中稿）概率提升路线（战略层）

### 2.1 中稿率最大杠杆

按预期影响排序：

1. **完全锁死主文 6 张表**（Table 1/2/3/4 + 2 个补充图）→ +命中率最大。
2. **写好「protocol delta」附录**：把 MiniLM、启发式 OpenIE、postgt、extension-only 4 件事用一节解释清楚 → 抵消 R1/R2/R3 的杀伤。
3. **内部红队（self-review）至少 3 轮**：模拟 EMNLP / NeurIPS reviewer 提问，把每一条潜在质疑都写进 rebuttal 证据包前置 → 抵消 R5。
4. **方法节重写：物理→工程双语版**：保持物理直觉，但用工程术语（weight / decay / walk / revise）作为主线，物理符号作为附录 derivation。
5. **第二 backbone 泛化（哪怕只做 E1 一行）**：成本可控但说服力极大。

### 2.2 投稿目标与时间表

| 时间 | 节点 | 目标 |
|---|---|---|
| 4-18 → 4-25（W1） | 主文骨架冻结 | tex 数字落表完成；3 张主表 + 1 张 ablation 表初稿；intro / method / experiments 三节文字 v0 |
| 4-25 → 5-02（W2） | 攻防与补实验 | 内部 review v1；补 ablation 4 行；启动 E4 效率表；补 E7 第二 backbone 一行 |
| 5-02 → 5-09（W3） | 写作精修 | intro / related work 收紧；abstract 5 句版按 claims-freeze 写完；附录 protocol delta 完成 |
| 5-09 → 5-16（W4） | 终审 + 提交 | 第二轮内部 reviewer 模拟；rebuttal 证据包 6 个 evidence.md 全部补齐；主投 EMNLP 2026 |
| 5-16 → 6-30 | 备投 NeurIPS 2026 | NeurIPS 模板对齐；视审稿反馈调整 |

### 2.3 长期规划（投稿之后）

- **rebuttal 阶段**：使用 `docs/rebuttal/` 下 6 个 benchmark 的 evidence.md，能在 24h 内回应任何「数字来源 / 复现 / canonical 对齐」类质疑。
- **revision 阶段**：若审稿要求加 NV-Embed-v2 + GPT-OpenIE 全链路，预留 2 周 + 一台 GPU 节点；若不强求，仅做附录补充。
- **后续工作**：
  - HDMM v2：dynamic update 升级为主任务（拿 PersonaMem / EvoWiki 等 evolving 数据），冲下一年 ICLR / ACL。
  - 工程版：把 HDMM 包成可复用 memory backend，与 Mem0 / MemoryOS 同框对比。

---

## 3. 团队分工（5 人配置）

我（首席科学家）+ 4 位执行成员：

| 编号 | 角色 | 主要职责 | 关键 KPI |
|---|---|---|---|
| #1 | 首席科学家 / Project Lead（我） | 战略、claim 守门、跨角色协调、最终决策 | 投稿如期；每周 1 次全员对齐 |
| #2 | Paper Writer（论文写作者） | 主文 / 附录 / abstract / related work / rebuttal 文本撰写 | tex 数字一致；abstract 通过守门；附录 protocol delta 完成 |
| #3 | Experimenter A（主实验：Memory Family） | LongMemEval / LoCoMo / LaMP-QA 全链路实验、数据复现、postgt 协议、extension-only 改编 | Table 2 数字稳定；ablation 4 行；evidence.md ×3 |
| #4 | Experimenter B（主实验：Multi-hop & Efficiency） | MuSiQue / 2Wiki / HotpotQA + E4 效率表 + 第二 backbone | Table 1 数字稳定；Table 3 效率表完成；evidence.md ×3 |
| #5 | Reviewer / Red Team（审稿人 / 内部红队） | 模拟 EMNLP / NeurIPS reviewer，按 claim-by-claim 攻击；driven by 六大铁律 | 每周一次完整 review；rebuttal 预案 ≥ 30 条 |

**实验工位规则**：

- #3 与 #4 可并行执行实验（互不抢 GPU / 缓存）。
- 所有实验结果必须落到 `data/` 下，并由 #2 抄入 tex；#5 在抄入前抽查数字与 json。
- 每次主文数字变动必须经过 #5 一次「protocol fidelity」核查。

---

## 4. 角色 Prompts（直接发给对应工位的人或子 Agent）

> 完整 prompts 已落到 `docs/team/role_prompts.md`。  
> 本节给出每个 prompt 的核心摘录，便于全员一眼看到。

详见独立文件 `docs/team/role_prompts.md`：

- §1 Paper Writer（#2）prompt
- §2 Experimenter A — Memory Family（#3）prompt
- §3 Experimenter B — Multi-hop & Efficiency（#4）prompt
- §4 Reviewer / Red Team（#5）prompt

---

## 5. 守门规则（适用于全员）

1. **HDMM SOP 六大铁律**为最高工程准则，任何脚本、任何阶段无例外。
2. **claims-freeze**：主张、四关键词、任务族不再扩散；任何「想加新模块到主文」的请求需向 #1 申请并书面记录。
3. **数字守门**：主文 / 附录 / abstract 任何数字必须能 1:1 指向 `data/*.json` 的 `aggregate` 或 official_bench 文件；不得四舍五入到隐藏来源。
4. **标签守门**：基线统一称 `HippoRAG2 PPR` / `HippoRAG2 proxy`，不得在主文写「official faithful reproduction」。
5. **时间守门**：W1–W4 节点必须按周 review；任一节点延期，#1 重新评估投稿目标（EMNLP → NeurIPS 备投）。

---

## 6. 风险登记表

| 编号 | 风险 | 概率 | 影响 | 缓解 |
|---|---|---|---|---|
| R1 | 审稿人质疑 MiniLM/启发式 OpenIE 不忠实于 HippoRAG2 | 高 | 高 | 主文 + 附录 protocol delta 公开声明；强调「same-runner 相对增益」 |
| R2 | LongMemEval postgt 被指责为「自定义 GT 收紧」 | 中 | 中 | 附录列 loose vs postgt 对比；脚注解释 postgt 收紧规则 |
| R3 | LoCoMo / LaMP-QA extension-only 被指 cherry-pick | 中 | 中 | 不写 canonical aggregate；只报相对 PPR / proxy |
| R4 | claim 扩散导致 abstract 被指过宽 | 中 | 高 | 严格按 claims-freeze 5 句写 abstract；#5 双盲核查 |
| R5 | 物理隐喻在 intro / method 抢戏 | 高 | 中 | 物理 derivation 全部移到附录；主文用 weight/decay/walk/revise |
| R6 | 时间窗口被实验阻塞 | 中 | 高 | 实验 #3 #4 并行；不允许新增 P1 任务 |
| R7 | 第二 backbone 来不及 | 中 | 低 | 至少 E1 一行；其余作 revision 补 |
| R8 | intro 缺"病理诊断 + 现象命名"，被 reviewer 视为"加了几个 trick 的 baseline" | 高 | 高 | 见 `2026-04-18-disease-narrative-v0.md` §2/§3：引入 `value-decoupled retrieval` 主词 + 病灶分箱图 |
| R9 | 实验矩阵窄于 RAR 范式（1 backbone, 6 bench）被指 narrow scope | 中 | 中 | 见 `2026-04-18-disease-narrative-v0.md` §6：本周新增 dense-only baseline 一行 + W2 启动第二 backbone |

---

## 7. 立即行动项（本周内）

1. **#1（我）**：
   - 把本文件 + role_prompts.md 落盘并通知全员；
   - 起草本周一次性「站会 checklist」（5 条以内）。
2. **#2 Paper Writer**：
   - 把 `2026-04-16-main-text-tables-freeze.md` 数字抄入 `HDMM_NeurIPS_2026/main.tex` Table 1 / Table 2；
   - 写 abstract v0（按 claims-freeze 5 句）。
3. **#3 Experimenter A**：
   - 复跑 LongMemEval postgt 一次校验；
   - 在 LongMemEval 上启动 `w/o value` 与 `w/o revision` 两条 ablation。
4. **#4 Experimenter B**：
   - 用现有 `data/official_bench/` 输出生成 E4 效率表 v0（latency / tokens / memory size）；
   - 启动第二 backbone（Llama-3.1-8B-Instruct）在 MuSiQue 上的一行验证。
5. **#5 Reviewer**：
   - 按 claim A/B/C/D/E 出第一轮 30 条质疑列表；
   - 对照 SOP 六大铁律对当前主表数字做 fidelity 核查报告。

---

## 8. 版本

- 2026-04-18 v1：首席科学家初版总体规划，与所有冻结文档对齐；与 `role_prompts.md` 配套使用。
