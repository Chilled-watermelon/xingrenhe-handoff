# Writer-2b 工作笔记

> 作者：#2b Writer-2（2026-04-18 入位）
> 工作位：`HDMM_NeurIPS_2026/main.tex` 的 Method（§3 重写）+ Experiments（§4.1–4.5 微调与扩展）+ Discussion / Limitations / Conclusion（§5–§7 重写）+ Appendix A（旧 Theory 下移与 derivation）+ body 引用（`mt_*` / `ex_*` / `ap_*` 命名空间）+ `figures/results/` 与 `figures/method/`（按需）。
> 协作记录簿：`docs/coords/writers_coords.md`
> 上位档：`docs/team/role_prompts.md` §1（Paper Writer）；`docs/plans/2026-04-18-chief-scientist-master-plan.md`；`docs/conflict_prevention.md`；`docs/glossary.md`；`docs/review/review_v1.md`。

---

## 0. 工作原则

1. **遵守 glossary.md**：method 节正文用工程列；物理列只在 method 末段引附录与 Appendix A 出现。
2. **遵守 main-text-tables-freeze.md**：Table 1 / Table 2 数字 1:1 对齐；本次重写不改数字，仅做精度降位（review_v1 §m8）。
3. **遵守 review_v1.md §6.2 W1**：清除 K1 / K2 / R5；不引入 K3 / K4 / K5 在 W1 暂时无法解的部分（这些 W2 由 #3 #4 跑实验解决，本周不在主文承诺新 baseline 数字）。
4. **不发明数字**：experiments 节仅引用 frozen json 路径下的 `aggregate`。Ablation / Efficiency 表先写"骨架行 + TBD 占位（与 #3 #4 跑出 json 后再回填）"，并在文字里只承诺 frozen 主表数字。
5. **不动 main.tex**：所有正文先落在本 staging 目录，按 `writers_coords.md` §2.3 合并协议合并。

---

## 1. 已完成
- 协作记录簿 `docs/coords/writers_coords.md` 初版（含分区提案）落盘
- staging 目录初始化
- method.tex 初稿（工程语言 5 小节，引附录 A）
- discussion.tex 初稿（删除 Sotopia / VVR / Letta / Zep / Qwen3-235B）
- conclusion.tex 初稿（claims-freeze 对齐）
- appendix_physics.tex 初稿（旧 §3 Theory + Theorem 1 + 工程 ↔ 物理符号映射表，下移到 Appendix A）

## 2. 待办（按优先级）
1. 等 #2a Writer-1 在握手日志确认分区或反提议（24h 窗口）
2. 等 #1 / #2a 对 K5（LongMemEval loose vs postgt 是否双行）给出最终裁决，再定稿 §4.3 Memory-family 写作策略
3. exp_scope.tex / exp_multihop.tex / exp_memory.tex 的微调（数字精度降位 + 文字与新 method 节呼应）
4. exp_ablation.tex / exp_efficiency.tex 的骨架行（等 #3 #4 跑出 json 再回填）
5. refs_body.bib 的 `mt_*` / `ex_*` / `ap_*` 引用（待与 #2a 协调命名空间后再批量加）

## 3. 已识别风险 / 阻塞
- **B1（高）**：K5 写作策略未裁决。当前我在 exp_memory.tex 草稿里**默认采用 review_v1 §6.2 W2 的"主表同时报 loose + postgt 两行"建议**，并在脚注解释 protocol delta；如 #1 决议保持"主表只报 postgt"，本节需要再改一轮。
- **B2（中）**：K3 缺 SOTA baseline（Mem0 / MemoryOS / PropRAG）在 W1 内无解；本次重写不在主文承诺这些 baseline，但在 Discussion / Limitations 节明确写"this paper compares against PPR and a HippoRAG2-style proxy under a same-runner protocol; native SOTA memory baselines are deferred to next-revision evidence"，避免被 reviewer 抓到"撒谎"。
- **B3（低）**：模板从 NeurIPS → EMNLP 切换 + `acl_natbib` 切换是 W4 任务，本次只做章节文字重写，不动 `\documentclass` 与 `\bibliographystyle`。

## 4. 与 #2a 的接口

- 我重写 method 节时不动 abstract / intro / related work。如果 #2a 的 abstract 5 句版与我 method 节的小节标题术语不一致，我会调整 method 小节标题（不动 #2a 的 abstract）。
- references.bib：method / experiments / appendix 中需要的引用（HippoRAG / HippoRAG2 / PropRAG / LoCoMo / LongMemEval / LaMP / 启发式 OpenIE 等）由我负责加 `mt_*` / `ex_*` / `ap_*`；intro / related 中独有的引用由 #2a 加 `fm_*`。共享的核心引用（如 HippoRAG2 = Gutiérrez et al. arXiv:2502.14802v2）按"先到先加，BibKey 共享"原则执行；命名空间冲突时优先保留先写入者的 BibKey 并在握手日志登记。

## 5. 版本

- v0.1（2026-04-18 by #2b）：staging 目录初版 + method / discussion / conclusion / appendix_physics 第一稿。
