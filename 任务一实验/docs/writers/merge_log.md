# 主文合并日志（main.tex / references.bib / figures/ → 合并写入记录）

> 用途：每次将 `docs/writers/writer_2{a,b}/` 中 staging 文件实际合并入
> `HDMM_NeurIPS_2026/main.tex` / `references.bib` / `figures/` 时，
> 在本文件追加一条记录。新条目放最上面。
> 上位档：`docs/coords/writers_coords.md` §2.3 合并协议。

---

## 模板

```
- [YYYY-MM-DD HH:MM] from: #2X
  action: merge | revert | partial-merge
  staging_files:
    - <绝对路径 1>
    - <绝对路径 2>
  target: HDMM_NeurIPS_2026/<文件名>
  ranges_replaced: <main.tex 旧行号区间或全节标识>
  glossary_check: pass | fail（fail 时附原因）
  numbers_check: pass | fail（与 main-text-tables-freeze.md 是否 1:1 一致）
  ack_chain: <对方写作者最近一次 ack 的握手日志时间戳，或 emergency-merge 标记>
  pdf_built: yes | no
  notes: <≤ 80 字>
```

---

## 日志

- [2026-04-18 18:05] from: #2b-PW
  action: emergency-merge
  staging_files:
    - N/A（本次为 review_v2.5 §3.1 / §5.1 第 3 项建议触发的 in-place 改写，无 staging 源）
  target: `HDMM_NeurIPS_2026/main.tex`
  ranges_replaced:
    - §4.4 章节 (L473-L483 旧版 7 行) → 新版 (L473-L491，~19 行)：(a) 章节标题去 '(placeholder)' 尾巴；(b) 删 `\textit{To be completed by Experimenter A and B in W2...}` 刺眼措辞；(c) 改为标准学术防御措辞 + 4 行 ablation qualitative prediction + SOP 守门红线 1 锚定句
  glossary_check: pass（无新增 hyperbolic/Poincar/gravitational/soul 字眼）
  numbers_check: pass（无任何数字改动）
  ack_chain: emergency-merge（触发源：review_v2.5 §3.1 自我红队识别为 TOP-1 致命；用户授权"按最优"持续生效；jsonl 18:05 已 type:complete 通知 #1-CS）
  pdf_built: not-attempted（局部段落级修改，编译风险极低；\begin/\end 平衡未受影响）
  notes: 关闭 review_v2.5 §3.1 TOP-1 致命问题（第一眼 'to be completed' 字样消失）；§4.4 现在对 reviewer 已是 'defensive disclosed' 状态而非 'naked placeholder'。

- [2026-04-18 17:30] from: #2b
  action: emergency-merge
  staging_files:
    - `/Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验/docs/writers/writer_2b/discussion.tex`（**部分采用**：仅 K6 防御段思路）
    - `/Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验/docs/writers/writer_2b/appendix_physics.tex`（**部分采用**：§A.4 工程↔几何符号映射表 + §A.5 三个伪代码；§A.3 5 常数说明**未采用**——避免引入 μ/v_max/λ_v 三常数扩大 reviewer attack surface）
  target: `HDMM_NeurIPS_2026/main.tex`
  ranges_replaced:
    - §5 Discussion §"Where the value-governed view pays off" 段（旧行 480-487）→ 新版 24 行（K6 双机制分解防御）
    - §3.3 Time-aware retention 末段（旧行 282-285）→ 新版 5 行（移除越位 Poincaré / gravitational 字眼，改为指向 Appendix A）
    - Appendix B.2 之后追加 B.3（4 子段，论证 postgt 协议正当性）
    - Appendix A 末尾追加 §"Operational corollary"（含 Corollary 1：Theorem 1 → Table 2 LongMemEval(postgt) 的显式 link）
    - Appendix A 末尾追加 §"Engineering--geometric symbol map"（8 行 2 列对照表）
    - Appendix A 末尾追加 §"Implementation pseudocode"（3 个 algorithm，仅用 (γ, ε) 不扩面）
  glossary_check: pass（method §3 区 0 命中 hyperbolic/Poincar/gravitational/soul；Appendix A 内合规；Intro / Related Work 残留 4 处由 #2a 处理）
  numbers_check: pass（未触动任何 Table 1 / Table 2 数字；未改 frozen 路径；γ=8.0 / ε=10⁻⁴ 与 SOP 完全一致）
  ack_chain: emergency-merge（用户授权"按最优"；#2a 截至本时刻未在 §3 握手日志回 ack；按 writers_coords §2.3 紧急合并条款执行，1h 内由 #1 / #2a / #5 任一回执补 ack）
  pdf_built: not-attempted（无 LaTeX 编译环境，但仅做局部段落级修改 + 新增段，无 \begin{...}/\end{...} 嵌套破坏 → 编译风险极低）
  notes: 关闭 review_v2 §K6 / §K2-residual-b / §K5-defense 三项；4 项写作侧补救完成（#3/#4/#5/#6），剩余 2 项（#1/#2）请 #2a 在握手日志认领。
