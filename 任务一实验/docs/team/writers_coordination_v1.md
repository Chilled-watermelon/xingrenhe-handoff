# Paper Writers 协作分工 v1（#1 ↔ #2）

> 维护人：#1 Paper Writer 1 号 + #2 Paper Writer 2 号  
> 上位档：`docs/team/role_prompts.md` §1（Paper Writer prompt）、`docs/conflict_prevention.md`、`docs/plans/2026-04-18-chief-scientist-master-plan.md`、`docs/plans/2026-04-13-paper-claims-freeze.md`、`docs/plans/2026-04-16-main-text-tables-freeze.md`  
> 守门人：#1 首席科学家  
> 适用范围：HDMM EMNLP 2026 主投稿写作冲刺（W1–W4）

---

## 0. 背景与必要性

`docs/conflict_prevention.md` §1 原本规定 `HDMM_NeurIPS_2026/main.tex` 的 Owner 仅为 `#2`（Paper Writer）。在 W1 启动后，#1 首席科学家增设 `#1 Paper Writer`（论文写作者 1 号）以并行加速主文重写，需要在两个写作者之间预先冻结一份**节级所有权与握手协议**，避免在 main.tex 上互相覆盖。

本文不修改 `conflict_prevention.md` 已有规则，而是在其上做一个细化补丁：仅在 `HDMM_NeurIPS_2026/` 写作工程范围内引入二人分工。其余字段（experiments、data、rebuttal、SOP 等）仍按 `conflict_prevention.md` 原表执行。

---

## 1. main.tex 节级所有权

| 节 / 区块 | 主写权 | 只读 | 备注 |
|---|---|---|---|
| Title / Author block | **#1** | #2 | 与 `claims-freeze` Title Direction 严格一致 |
| `\begin{abstract} ... \end{abstract}` | **#1** | #2 | 严格按 `claims-freeze` §"Abstract Skeleton" 5 句版 |
| `\section{Introduction}` (`sec:intro`) | **#1** | #2 | gap → claim → 4 keywords → result snapshot → contributions(3 条) |
| `\section{Related Work}` (`sec:related`) | **#1** | #2 | 必须覆盖 HippoRAG / HippoRAG2 / PropRAG / Mem0 / MemoryOS / MemoryBank / LongMemEval / LaMP-QA / LoCoMo / A-Mem / RMM / MemGPT |
| `\section{HDMM ...}` Method (`sec:method`) | **#1** | #2 | 5 子节工程语言（setup / value / retention / retrieval / revision），物理 derivation 必须降级到 Appendix |
| `\section{Experiments}` (`sec:experiments`) | **#2** | #1 | 主文 Table 1 / Table 2 / 数字精度归一 / Ablation 表 / Efficiency 表 |
| `\section{Discussion}` (`sec:discussion`) | **#1** | #2 | 三段：mechanism observations / cross-protocol consistency / 长程保留；不得出现 VVR/Letta/Zep |
| `\section{Conclusion}` (`sec:conclusion`) | **#1** | #2 | 3 句版收尾 |
| `\section{Limitations}` 或 Discussion 末段 | **#1** | #2 | 三条：MiniLM/OpenIE 协议差、postgt 协议、单一 backbone |
| Appendix `app:protocol-delta` (A/B/C) | **#2** | #1 | 已有骨架，#2 继续封装数字 |
| Appendix `app:physics`（新增） | **#1** | #2 | 从原 §3 Theory 降级而来的物理 derivation + Theorem 1 |
| Appendix `app:axioms`（新增） | **#1** | #2 | 公理设计与 mass-separation sanity check 简短说明 |
| `references.bib` | **#2 主写** | #1 增量追加 | #1 在新增 \cite{} 时可同步追加 bib 条目，但需在握手日志登记，避免与 #2 重复 |
| `figures/` | **#2** | #1 | 新方法总图与主表柱状图由 #2 在 W2 替换 4 张老 VVR 图 |

### 1.1 灰区与争议处理

- 当某段话同时引用 Method 与 Experiments（如 Discussion 第一段提到 Tab.~\ref{tab:multihop-main}），**节归属**仍归 §「Discussion」=#1；引用的 \ref 由 #1 负责保持 label 名稳定。
- 当 Experiments 节需要新增伪算法或方法侧细节，#2 须在握手日志声明并由 #1 在 Method 节侧确认。
- 任何 abstract / intro / title 字面改动需 #1 签字（`claims-freeze` 是硬约束；与 `conflict_prevention.md` §5 一致）。
- 任何主表数字改动需 #2 签字 + #5 fidelity 抽检（与 `conflict_prevention.md` §3 一致）。

---

## 2. 握手协议

### 2.1 共享握手日志

文件：`docs/coords/writers_handshake.jsonl`（追加式，每行一个 JSON 对象）

模板（与实验员侧 `docs/coords/README.md` §3.1 风格一致，但 JSON 化）：

```json
{
  "ts": "2026-04-18T16:00:00",
  "from": "#1",
  "to": "#2",
  "type": "handoff|claim|warn|sync|complete",
  "section": "abstract|intro|related|method|discussion|conclusion|appendix:physics|references.bib|...",
  "tex_lines": "L62-L86",
  "summary": "≤ 80 字",
  "next_action": "谁 / 什么时候 / 做什么"
}
```

### 2.2 必须留痕的事件

1. **claim**：开始写某节前，#1 或 #2 必须先 append 一条 `type: claim`，声明接管哪个区块、预计完成时间。
2. **complete**：写完一节落 main.tex 后，必须 append 一条 `type: complete`，给出 commit msg / 改动行号 / 下一步。
3. **warn**：当一方发现另一方的改动可能与自己的内容冲突（如新引入的 \ref / \cite），必须 append `type: warn`。
4. **sync**：每 24h 一次，双方各 append 一条 `type: sync`，列出 in-progress 的节，避免重叠。

### 2.3 文件锁定窗口

- 同一时间段内同一节归属唯一写权方；非归属方禁止编辑。
- 紧急修复（如 latex 编译失败）允许任一方在 main.tex 上做 ≤ 3 行修复，但事后必须 append `type: warn` 通知归属方。

---

## 3. 风格守则（与 claims-freeze + role_prompts §1 一致）

1. **物理学词汇禁区**：abstract / intro / related / discussion / conclusion / contributions 不出现 `hyperbolic`、`Poincaré`、`amygdala`、`杏仁核`、`soul node`、`stress`、`gravitational`。Method §3.6 末尾可以一句话承接 Appendix；其他物理 derivation 一律放 Appendix。
2. **基线标签固定**：`HippoRAG2 PPR` / `HippoRAG2 proxy` / `HDMM`；禁用 `official faithful reproduction`、`fully reproduced`、`faithful HippoRAG2`。
3. **数字守门**：任何主文 / abstract / 表格数字必须能 1:1 指向 `data/*.json` 的 `aggregate` 字段或 `2026-04-16-main-text-tables-freeze.md` 封版数字；不得发明数字。
4. **R@4 / R@10 文献侧**：写「无 canonical aggregate（该 k）」，禁止补 reported 值。
5. **claim 范围**：仅 4 关键词（value / retention / retrieval / revision）；3 任务族（长期记忆 / 个性化 / 多跳检索）。

---

## 4. 与既有冻结文档的关系

- 本文不取代 `conflict_prevention.md`；只在 `HDMM_NeurIPS_2026/` 内细化二写作者的节级分工。
- 本文不取代 `claims-freeze` / `main-text-tables-freeze`；任何与冻结文档冲突的写作以冻结文档为准。
- 本文一旦经 #1 首席科学家签字，自下次 standup 起对 #1 #2 强制生效。

---

## 5. 升级路径

冲突如不能在 24h 内通过握手日志解决，按以下顺序升级：

1. 双方在握手日志互发 `type: warn` 与拟议修订
2. 在下一次 standup 中作为议题
3. 由 #1 首席科学家仲裁并书面记入下一份 standup checklist
4. 若涉及节级所有权变更，本文出 v2 版本

---

## 6. 版本

- v1（2026-04-18）：初版二写作者协作分工；#1 接管 abstract / intro / related / method（工程语言）/ discussion / conclusion / limitations + 新增 appendix:physics & appendix:axioms；#2 保留 experiments / appendix:protocol-delta / references.bib 主写权 / figures。
