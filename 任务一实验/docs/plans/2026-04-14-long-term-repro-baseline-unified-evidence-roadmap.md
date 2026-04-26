# 长期执行路线图：基线论文对齐 → 共识任务面板 → 主表 → HDMM 全量增益 → 理论叙事

## 文献锚点一页表

- **Baseline reference sheet（reported / split / metric / citation）**：`docs/plans/baseline-reference-sheet.md`

## 0. 北极星与诚实约束（避免自我欺骗）

**目标形态（你说的「像 RAR 一样清晰」——操作化定义，而非口号）：**

1. **表 A（Reference Alignment）**：每个 benchmark 上，**他人论文 / 官方 README 中明确写出的数字**，与我们在**同一指标、同一数据划分、同一任务定义**下的复现值对齐到可辩护的容差内。
2. **表 B（Method Comparison）**：在**冻结的协议与代码版本**上，HDMM 相对已通过表 A 的强基线，在**冻结的 benchmark 面板**上给出一致方向的增益；增益旁附 **config hash、随机种子、数据快照 id**。
3. **附录 C（Protocol Delta）**：凡因长上下文 arena、记忆式改编、GT 收紧等与「官方 track」不一致之处，**单列一节**：改了什么、为什么合理、对 baseline 与 HDMM 是否同等施加。

**必须写进团队纪律的句子：**

- 「所有 benchmark 大涨」是**方向性追求**；审稿可接受的是：**在预先注册的面板上无矛盾、无隐藏负例、无弱基线**，而不是数学上每一段都最大涨幅。
- 当前仓库大量行仍是 `proxy`（见 `2026-04-14-baseline-fidelity-master-table.md`）。在升级为 `official` / `native` 之前，主文**不得**使用「完全复现官方 HippoRAG2」类表述（与 `2026-04-13-paper-claims-freeze.md` 一致）。

---

## 1. 阶段划分总览

| 阶段 | 名称 | 产出物 | 通过门槛（Gate） |
| --- | --- | --- | --- |
| A | 强基线「论文级」复现 | 每 benchmark 的 reference 表 + 复现日志 | 表 A 关键行进入 `official` 或带引用号的 `native` |
| B | 共识任务面板终局 | 冻结面板 + 每个任务的「主数字定义」 | 与 `2026-04-14-benchmark-panel-freeze.md` 一致且无新增「主文偷偷加 bench」 |
| C | 他人 baseline 完美大表 | 可投稿版 Table：Reported vs Ours (baseline only) | 每个单元格有文献或官方来源；超出容差的行标红并闭环原因 |
| D | HDMM 主实验矩阵 | 全面板 HDMM vs 已通过 C 的基线 | 固定 `gamma/sq/...` 的 config sheet；LongMemEval 等含 **GT 定义** 脚注 |
| E | 消融与机制 | 与理论关键词一一对应的消融表 | 每个 claim 至少一条支持/限定证据 |
| F | 理论—实验对齐稿 | 可投主文结构 + rebuttal 材料包 | 每张主表在正文中有一句「协议指针」指向附录 |

建议**串行主路径**：A → C 的部分行必须先绿，再大规模 D；B 在 A 前可并行做「任务定义文档」，但**数值冻结**在 C 之后。

---

## 2. 阶段 A：完美复现 baseline（优先于再跑 HDMM）

### 2.1 统一「复现单元」模板（每个 benchmark 一份 checklist）

对以下**每个**目标 benchmark 建子页（可用同一 Markdown 模板复制）：

- **文献锚点**：主论文 PDF + 官方代码仓库 commit +（若有）leaderboard 截图日期。
- **任务定义**：train/dev/test 哪一 split 上表；是否 dev 调参；是否 oracle paragraph。
- **指标**：Exact Match / F1 / R@k / 官方脚本名；是否多文档、是否截断到多少 token。
- **模型与超参**：checkpoint 名、检索 top-k、图构建开关、温度、API 版本（若适用）。
- **我们的复现**：命令行（或脚本入口）、输出 json 路径、`git rev-parse HEAD`、环境 lockfile。
- **对齐判定**：Reported vs Reproduced，容差（建议先写死：检索类 R@k **±0.01** 或官方声明的 std 内；生成类 EM **±1.0 pt** 需单独论证）。

### 2.2 按当前面板的优先级队列（建议顺序）

**第一梯队（多跳公设，主文锚点）**

1. **MuSiQue**  
   - 目标：至少一条 **HippoRAG2（或你们选定的主竞争对手）** 与官方或论文报告同设定数字对齐。  
   - 入口：`experiments/verify_musique_sandbox.py`（及 claimfreeze 相关 data 路径）。  
   - 动作：拉出 HippoRAG2 官方 repo 的 eval 脚本，同一 corpus 子集上跑到数；与当前 `task2_musique_100k_claimfreeze_report_*.json` 对照差异来源（split、粒度、是否 passage-level）。

2. **2WikiMultihopQA**  
   - 同上；artifact：`data/task2_2wiki_100k_coverage_report_*_clean.json`。

3. **HotpotQA**  
   - 同上；artifact：`data/task2_hotpot_100k_coverage_report_*_clean.json`。

**第二梯队（记忆族，主文第二表）**

4. **LoCoMo**  
   - 目标：论文中报告的 memory QA 指标定义 + 一条 reference 数。  
   - 入口：`experiments/build_locomo_coverage.py`，已有 `data/locomo_100k_report_*`。

5. **LongMemEval**  
   - 目标：官方或清洗版数据上的任务定义与 **support / recall** 定义写清；**postgt** 与 loose GT 两行并存时，表 A 只对齐**官方定义**那一列，改编列放附录。  
   - Artifact：`data/longmemeval_s_100k_gamma_1_*_postgt.json` 等。

6. **LaMP-QA**  
   - 目标：canonical 任务上至少一个「非个性化」强基线数字可对齐；个性化 track 单独成表。  
   - 入口：`experiments/build_lamp_qa_coverage.py`。

**第三梯队（附录强基线 / 对照）**

- 各 benchmark 的 **BM25 / DPR / 纯 embedding** 等同设定弱-中基线，用于证明「不是只赢 PPR」。

### 2.3 阶段 A 的完成定义（DoD）

- `baseline-fidelity-master-table.md` 中，主文计划出现的每一行，均有 **`reported_reference` 列**（论文表 X 或 README 行）。  
- 凡当前 tag 为 `proxy` 且拟进主表的，**要么**升级为 `native`/`official`，**要么**从主表移除，仅保留附录。

---

## 3. 阶段 B：像「高共识任务」一样锁定面板（与 RAR 类比）

**RAR 式清晰的核心**：读者一眼看到「这些是社区认的题」「指标没换皮」。

**执行动作：**

1. 以 `2026-04-14-benchmark-panel-freeze.md` 为唯一主面板；任何新增 bench 走「书面变更说明 + 为什么不影响主 claim」。  
2. 为六大 bench 各写 **「主数字一句」**（例如：主表只报 dev 上 R@4 还是 test？LongMemEval 报 postgt R@2/4 等），写入 `paper-claims-freeze.md` 的「证据句」小节（可后续补 PR）。  
3. **预先注册**：主实验 HDMM 超参搜索范围（例如 `gamma` 只允许 {0.5, 1, 8} 中预先声明的子集），避免事后挑 best。

**Gate：** 主文不出现面板外 bench；附录 bench 不得用来「救」主结论。

---

## 4. 阶段 C：「别人的完美大表」（Baseline-only）

### 4.1 表格结构（建议 LaTeX / 单 CSV 源）

列示例：

`Benchmark | Task/Split | Metric | Reported (Ref) | Citation | Our Repro (Baseline name) | Abs Δ | Match? | Notes`

- **Baseline name** 必须与阶段 A 官方配置一致（例如 `HippoRAG2 official config #k`）。  
- **Match?**：Y / N；N 必须 Notes 里写「split 不同」或「我们无官方 dev」等，**禁止静默忽略**。

### 4.2 与现有仓库的衔接

- 从 `2026-04-14-baseline-fidelity-master-table.md` 复制骨架，删掉 HDMM 列，只保留 baseline 复现列，即得表 C 初稿。  
- 所有数字从 **json aggregate** 自动生成（建议后续写一个小脚本 `experiments/export_baseline_table.py`，减少手抄误差）。

### 4.3 Gate

- 主文引用的每一个 competitor 数字，在表 C 中 **Match?=Y**，或明确降级为「我们无法对齐官方定义，故主表不引用该数字」。

---

## 5. 阶段 D：HDMM 全面板主实验（在 C 通过之后）

### 5.1 实验矩阵（行 × 列）

- **行**：MuSiQue, 2Wiki, Hotpot, LoCoMo, LongMemEval(postgt 定义), LaMP-QA（及附录可选）。  
- **列**：已通过表 C 的强基线（至少 PPR + 一条「尽可能 official」的图检索基线）+ HDMM（**单一主配置** + 附录 sensitivity）。  
- **固定**：`sq` 来源、图构建、`delta_tau`、API 版本、数据快照路径。

### 5.2 必须保留的「负面与限定」纪律

- LongMemEval：**同时**报告 loose GT 与 postgt 的**定义差异**，主表采用预先在阶段 B 注册的那一列；另一列附录，避免审稿人指控 hiding。  
- 若某 bench 上 HDMM 为平或负：**必须进文**（limitations 或条件句），否则整体可信度反噬。

### 5.3 Gate

- 主配置在面板内 **无未解释的结构性失败**（例如三跳全正、记忆族全塌，却无消融说明）。

---

## 6. 阶段 E：消融 ↔ 理论四关键词（`paper-claims-freeze.md`）

每个关键词至少一个 **on / off** 或 **替换成朴素变体** 的实验：

| 关键词 | 消融思路（示例） |
| --- | --- |
| value-governed memory | 固定价值权重 vs 学习/启发式价值 |
| time-aware retention | 关时间核 / 均匀衰减 |
| geometry-aware retrieval | 欧氏相似度 vs 当前几何项 |
| evidence-triggered revision | 关修订触发 |

Gate：主文四关键词各至少 **一张小表或一段合并表**，且不与主表矛盾。

---

## 7. 阶段 F：叙事与写作顺序（强文章流水线）

1. **先写 Method + Protocol appendix**（含表 C 的引用方式）。  
2. **再写 Experiments**（主表 = 表 C 的 baseline + HDMM 列；不先写「故事」再凑数）。  
3. **Related Work** 用表 C 的引用号「钉死」竞品强度。  
4. **Introduction** 最后压「贡献三 bullet」，每条对应一张表或一图。  
5. **Rebuttal 预包**：每个 benchmark 一个文件夹：`reference.pdf` snippet、`run_log`、`report.json`、`diff_notes.md`。

---

## 8. 时间粒度建议（可随截稿调整）

| 周期 | 聚焦 |
| --- | --- |
| 第 1–2 周 | 阶段 A 第一梯队：MuSiQue / 2Wiki / Hotpot 各至少 1 条 official 对齐行 |
| 第 3–4 周 | 阶段 A 第二梯队 + 表 C v1（baseline-only）冻结 |
| 第 5–6 周 | 阶段 D 主矩阵一次跑完 + 阶段 E 核心消融 |
| 第 7 周+ | 阶段 F 全文与 rebuttal 包 |

（若目标会议截稿更近，则砍掉附录 bench，**绝不砍**表 A 对齐与 GT 脚注。）

---

## 9. 风险清单（不逃避）

| 风险 | 缓解 |
| --- | --- |
| HippoRAG2 官方数与 100k arena 不可比 | 表 C 分开「官方 split」与「长上下文改编」两行，主文优先官方行 |
| LongMemEval GT 争议 | 主数字预先注册；双 GT 透明报告 |
| LaMP-QA 非 canonical | 主文定位为 extension；表 C 先对齐官方子任务再报改编 |
| 全正结果压力导致隐藏负例 | 内部 dashboard 必须含所有 bench；写作前 peer check |

---

## 10. 下一步 7 天可执行清单（从今天起）

1. 新建 `docs/plans/baseline-reference-sheet.md`（或 spreadsheet），按 **2.1 模板**填满 MuSiQue、2Wiki、Hotpot 三行「文献锚点 + reported 数字」。  
2. 为 HippoRAG2 指定 **单一官方 commit** 与 eval 命令，跑一次最小 dev 子集，填入 **Reported vs Reproduced**。  
3. 更新 `baseline-fidelity-master-table.md`：为每个目标行增加 **`reported_reference` 占位列**（可先空，但表头要有）。  
4. LongMemEval：把 **postgt 规则**写成 10 行以内的伪代码/ bullet，贴进附录大纲（不等全文）。  
5. LoCoMo / LaMP：各补 **1 条** 论文原文或官方 README 的 reported 数（找不到则明确写「无汇总数字，仅 per-session 图」并调整主表表述）。  
6. 禁止新增主文 benchmark，直至 B 阶段书面批准。  
7. **Official 三数据集**：`summarize_official_bench.py --gate-deltas` 与（可选）`sweep_official_bench_params.py` 做 **γ 一致性回归**（静态 m=0 下 HDMM 不随 γ 变，见部署文档）；勿误作 γ 消融主证据。  
8. 每周五固定：对照本路线图 **Gate** 打勾或标红，红项不进主文草稿。

---

## 11. 与现有文档的关系

- **官方 HippoRAG 2 复现 SOP（阶段一子闭环）**：`2026-04-15-official-hipporag2-reproduction.md`（含 commit 钉、补丁、`run_official_hipporag2.py`）
- **Claim 边界**：`2026-04-13-paper-claims-freeze.md`  
- **Benchmark 集合**：`2026-04-14-benchmark-panel-freeze.md`  
- **行级证据与 tag**：`2026-04-14-baseline-fidelity-master-table.md`  
- **memory-family 量化摘录**：`2026-04-15-memory-family-quant-summary.md`
- **当前诚实结论**：`2026-04-13-baseline-faithful-audit.md`  

本路线图是上述文件的**执行顺序与完成标准**；若冲突，以 **baseline fidelity gate**（主表须 official/native + 引用号）为优先。
