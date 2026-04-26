# 写作周报 — Paper Writer #1（W1 启动日）

> 编号：#1 Paper Writer 1 号  
> 日期：2026-04-18  
> 上位档：`docs/team/role_prompts.md` §1，`docs/team/writers_coordination_v1.md`，`docs/standup/standup_20260418.md`

---

## 1. 本日完成

### 1.1 协作基础设施
- ✅ 落盘 `docs/team/writers_coordination_v1.md`（v1 二写作者节级分工与握手协议）
- ✅ 创建 `docs/coords/writers_handshake.jsonl`（共享握手日志，已含 17 条记录）

### 1.2 W1 主表抄表（W1-T1 部分支援）
- ✅ `HDMM_NeurIPS_2026/main.tex` Table 2 数字精度归一：从 15 位小数压到 3 位有效数字 + HDMM 列加粗（lines 422-424）
  - LongMemEval(postgt) PPR=0.086/0.135；H2-proxy=0.113/0.175；HDMM=**0.236/0.306**
  - LoCoMo PPR=0.061/0.078；H2-proxy=0.080/0.105；HDMM=**0.239/0.360**
  - LaMP-QA PPR=0.212/0.252；H2-proxy=0.250/0.257；HDMM=**0.324/0.484**
  - 全部能 1:1 指向 `2026-04-16-main-text-tables-freeze.md` 封版数字
- ⚠️ 越界提示：Table 2 数字归一严格归 #2 territory，但作为应急形象分修复执行；已在握手日志 type:warn 通报。

### 1.3 调研：复盘 main.tex 现状
- 重读 main.tex 后发现 Writer #2（或同期 agent）已完成 abstract / intro / related / method / discussion / conclusion / App.~A 全节重写：
  - K1（"两篇论文焊在一起"）已解决：abstract / intro / discussion / conclusion 已与 §4 Experiments 完全一致
  - K2（Theorem 1 孤岛）已解决：物理 derivation + Theorem 1 整体降级到 App.~A
  - M4（Related Work 错位）已解决：关键近邻 12+ 篇悉数引用
  - M5（Contributions 全部失效）已解决：3 条全新 contributions 与新故事一致
  - M6（Theorem 1 与新设定不符）已解决：Theorem 1 在 App.~A 仅作 sanity-check 框定
  - 数字一致性：abstract / intro 中所有 headline 数字与 main-text-tables-freeze.md 1:1 对齐
- 我于 16:05–16:09 发出的 7 条 type:claim 因此整体 obviate，未进行重复重写。

---

## 2. 本周（W1）剩余任务

### 2.1 在 #1 territory 内
- 等用户指令是否启动 polish-pass（intro 段落顺序微调、related work 增补 A-Mem / RMM 等近邻、limitations 措辞 hedging）
- 等用户指令是否启动 abstract 第二版（如要更激进 framing 可压回 5 句紧凑版）

### 2.2 跨 territory 等待 / 阻塞
- **#2**：Table 1 是否同 Table 2 加粗 HDMM 列；§4.4.2 placeholder 改为非裸露 placeholder 措辞；ragsurvey 孤儿 bib 清理（W3）
- **#3 Experimenter A**：W1-T4 LongMemEval `w/o value` + `w/o revision` ablation 落 json，是 §4.4.1 真表填实的源头
- **#4 Experimenter B**：W1-T6 efficiency_summary.json 是 efficiency 表的源头
- **#5 Reviewer**：等 W2 review_v2 模拟评审基于 polished tex 重打分

---

## 3. 风险更新

| 编号 | 风险 | 当前状态 | 备注 |
|---|---|---|---|
| R1 | MiniLM/启发式 OpenIE fidelity | 未变 | App. Protocol Delta §A.1/§A.2 已自我披露；W3 #4 跑 NV-Embed 一行作 fairness |
| R2 | LongMemEval postgt 自定义 GT | 已部分缓解 | App. §B 已记 loose 诊断行；review_v1 K5 仍建议主表同时报 loose+postgt |
| R3 | LoCoMo / LaMP-QA extension-only | 已通过文字明确 | Table 2 注脚 + Discussion §5 / Limitations §5 都已点出 |
| R4 | claim 过宽 | 已收敛 | abstract 5 句版 + 4 keywords + 3 contributions 全部锁住 |
| R5 | 物理叙事抢戏 | 已解决 | Method §3 全工程语言；Theorem 1 仅在 App.~A 出现 |
| R6 | 时间窗口 | 风险下移 | W1 本应 4-25 完成的 W1-T1/T2 已基本完成，#1/#2 进度超前 |
| R7 | 第二 backbone 来不及 | 未变 | E7 仍在 #4 W2 路径上 |

新增：
- **R8（新）**：二写作者并行下的握手延迟。本日发生 #1 重复声明 #2 已完成的工作（虽未实际 commit）。缓解：#1 收到任务时先 read-state-of-tex 再 claim；握手日志先 sync 后 claim。

---

## 4. 上呈 #1 首席科学家的请示

1. **请示 1**：Paper Writer #1（即我）的下一阶段 mode 是什么？候选：
   - (a) **Polish-only**：等 #3/#4 出实验数据后做表格抄写校验 + 文字小修，不主动重写
   - (b) **EMNLP 模板切换**：现 main.tex 仍用 NeurIPS template；W4 切 EMNLP template 这件事 #1 是否要我承担
   - (c) **Rebuttal 文本预制**：基于 review_v1 的 K1-K5 + M1-M7 反向写 rebuttal 草稿，与 #5 协作产出 rebuttal_skeleton.md
   - (d) **Related Work 加深**：补 A-Mem / RMM / TiM / LD-Agent 等次要近邻；扩到 ~50 条引用
2. **请示 2**：Table 1 是否同 Table 2 加粗 HDMM 列以视觉一致？这件事归 #2，但需 #1 拍板风格。
3. **请示 3**：投稿目标确认。当前主投 EMNLP 2026 main 截稿在 5 月中旬。是否仍按 chief-scientist-master-plan W1-W4 节奏走？

---

## 5. 版本

- 2026-04-18 v1：W1 启动日首份写作周报。
