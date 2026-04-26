# 发文封装清单：主表 × Appendix Protocol Delta × Rebuttal 证据包

**用途**：把「可投稿资产」从散落 json/脚本收束为写作与审稿可交付结构；与 HDMM 长期计划阶段 4 对齐。

---

## 1. 主文 Table 1 — Public multi-hop trio

| 写作项 | 内容 | 证据 / 指针 |
| --- | --- | --- |
| 列定义 | Dataset；PPR；H2-proxy；HDMM；Δ（相对 PPR / proxy） | `2026-04-14-baseline-fidelity-master-table.md` Official Benchmark 块 |
| 脚注 1 | MiniLM vs 论文 NV-Embed | `2026-04-15-cloud-bench-deployment.md` 脚注模板 |
| 脚注 2 | Hotpot/2Wiki 启发式 OpenIE | 同上 §1b |
| 数值来源 | `eval_gamma1.0_sq0.6_n1000.remote.json` 三路径 | `data/official_bench/{musique,2wikimultihopqa,hotpotqa}/` |
| 门禁 | `summarize_official_bench.py --gate-deltas` | 脚本已记录 |

---

## 2. 主文 Table 2 — Memory-family block

| 写作项 | 内容 | 证据 / 指针 |
| --- | --- | --- |
| 必含 | LongMemEval **postgt**；LoCoMo；LaMP-QA（至少一行 headline） | `2026-04-15-memory-family-quant-summary.md` |
| LongMemEval 脚注 | loose vs postgt；主文只报 postgt | `2026-04-15-longmemeval-postgt-protocol.md` |
| 基线标签 | PPR / H2-proxy，禁用「官方完美复现」除非 audit 绿 | `2026-04-13-paper-claims-freeze.md` |

---

## 3. Appendix：Protocol Delta（建议三节）

| 小节 | 必须交代 | 文档 |
| --- | --- | --- |
| A | Official bench：OpenIE 来源、嵌入、静态 `m=0,v=1` 与 γ/sq 扫描非消融 | `2026-04-15-robustness-notes.md`，`cloud-bench-deployment` |
| B | LongMemEval：GT 收紧、postgt 定义、loose 行保留 | `2026-04-15-longmemeval-postgt-protocol.md` |
| C | LaMP / LoCoMo：改编设定与「非 canonical aggregate」声明 | `baseline-reference-sheet.md` §2 |

---

## 4. Rebuttal 证据包（目录建议）

在仓库中预留结构（**按需创建空目录并 README**）：

```
任务一实验/docs/rebuttal/
├── README.md                 # 本包索引与引用键
├── musique/
│   └── evidence.md           # json 路径、命令、reported vs ours 一行表
├── 2wikimultihopqa/
├── hotpotqa/
├── longmemeval/
├── locomo/
└── lamp_qa/
```

**每个 benchmark 目录最小内容**：

1. 最终 `aggregate` 数值（或指向 `data/...json`）
2. 复现命令一行（或 `run_all_bench.sh` 变体）
3. `reported_reference` 文献锚点（来自 `baseline-reference-sheet.md`）
4. 与主文声明一致的 `protocol_note` 一句

---

## 5. 完成标准（自检）

- [ ] 每张主表数字能指到 **单一 json** 或 remote 副本  
- [ ] 敏感结论（LongMemEval、启发式 OpenIE、MiniLM）均有 **脚注或附录**  
- [ ] rebuttal 目录可从 `docs/rebuttal/README.md` 导航到各 bench  

---

## 6. 相关冻结文档

- `2026-04-14-benchmark-panel-freeze.md` — 面板  
- `2026-04-14-long-term-repro-baseline-unified-evidence-roadmap.md` — 表 A/B/C  
- `baseline-reference-sheet.md` — 文献锚点总表  
