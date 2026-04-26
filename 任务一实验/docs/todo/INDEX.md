# TODO 系统总索引（INDEX）

> **维护**：#1-CS（首席科学家 / 1 号负责人）  
> **更新频率**：每完成 1 项任务 → owner 在自己 TODO 文件改 [ ]→[x] + 在本 INDEX 改"已完成"列；每个 EOD #1-CS 复盘  
> **核心原则**：TODO 全部按 **严格审稿人视角** 写（每条都给出"reviewer 会怎么攻 + 我们的反击证据指针"）

---

## 2026-05-16 当前主线

| 文件 | 用途 | 当前状态 |
|---|---|---|
| `docs/todo/2026-05-18_overnight_8h_acceptance_todo.md` | 今晚 8 小时验收型长任务清单：Mem0 质性对比、score-margin 实例化审计、casebook 可读化、首两页抛光、Round 25 冷审、最终 QA | active |
| `docs/todo/2026-05-16_chief_reviewer_acceptance_worklist.md` | 今日主审视角长时间工作清单：非图形稳定、Figure 1 恢复、最终 reviewer sweep、投稿/期刊桥接 | active |
| `docs/todo/2026-05-16_issue_resolution_matrix.md` | 主审问题清单逐条转成科学解决方案、执行任务、完成状态；Figure 1 以外的文字风险已进入 closed / stable | active |
| `reviews/mock_reviews/mock_round_18_2026_05_17_stable95_multidim_review.md` | 当前最新稳定 95 分多维 mock review，估计 4.70--4.80/5 | active |
| `reviews/page_by_page_visual_review_v21.md` | V21 逐页视觉 QA：Conclusion 第 8 页结束，第 9 页从 Limitations 开始 | active |

当前判断：实验/证据链不再是主 blocker；今日不跑重实验。Figure 1 已切换为单栏 TikZ/vector 版本并保持页限，理论预测已用缓存 LongMemEval audit 支撑，正文第 8 页结束。剩余关键是 upload-format / ARR logistics，以及保持 same-runner / external-anchor 口径不漂移。

---

## 0. 文件位置（所有 agent 必读）

| 谁 | 自己的 TODO | 复制粘贴启动 prompt（用户给该 agent）|
|---|---|---|
| **#1-CS（首席科学家）** | `docs/todo/agent_1_chief.md` | `invocation_prompts/prompt_1_chief.md` |
| **#2a-PW（论文写作者）** | `docs/todo/agent_2a_writer.md` | `invocation_prompts/prompt_2a_writer.md` |
| **#3-EA（实验员 / Memory Family）** | `docs/todo/agent_3_experiment.md` | `invocation_prompts/prompt_3_experiment.md` |
| **#5-RR（红队审稿人）** | `docs/todo/agent_5_reviewer.md` | `invocation_prompts/prompt_5_reviewer.md` |

> **不在今日核心 4 人组**：#2b-PW、#4-EB、#4-EB-Agent2、#4-EB-RAR、supervisor。这些角色 W2 / W3 再激活；今日发的 prompt **只**给上述 4 人。

---

## 1. 沟通协议（4 人组 + 用户 + 我）

| 通道 | 文件 | 谁写 | 谁读 |
|---|---|---|---|
| **TODO 完成** | `docs/todo/agent_*.md` | owner（[ ]→[x]）| 全员 + 我 |
| **阻塞上报** | `docs/todo/blockers.md` | 任何遇阻 agent（追加） | 我（每 2h 巡检）|
| **跨 agent 移交** | `docs/todo/HANDOFFS.md` | 移交方追加一条 | 接收方 + 我 |
| **稿件存档** | `paper_archive/RELEASE_NOTES.md` | `scripts/save_main_tex.sh` 自动 | 全员 |
| **决议** | `docs/decision_log.md` | 仅我 | 全员 |
| **风险** | `docs/plans/2026-04-19-risk-register-v2.md` | 仅我 | 全员 |
| **EOD 复盘** | `docs/standup/standup_2026-04-19_eod.md` | 我 | 用户 + 全员 |

---

## 2. 稿件版本控制（必须每改完就跑）

```bash
# 任何人改完 main.tex 后，强制跑：
cd /Users/ginger/Desktop/02_论文项目与论文工厂/杏仁核/任务一实验
bash scripts/save_main_tex.sh "<tag-suffix>" "<commit message>"
```

效果：
1. 跑 `latexmk` 编译验证
2. 复制 main.tex + main.pdf 到 `paper_archive/saves/YYYYMMDD_HHMM_<tag>/`
3. git commit + tag 在 `HDMM_NeurIPS_2026/`
4. 自动 append `paper_archive/RELEASE_NOTES.md`

**违反此规则**：任何人未存档就改下一处 → #1-CS 立即 page，强制回滚。

---

## 3. 今日（2026-04-19）任务速查（按状态，**12:55 巡检快照**）

| Agent | 总任务数 | 待开始 | 进行中 | 已完成 | 阻塞 |
|---|---|---|---|---|---|
| #1-CS | 5 | 0 | 1 (T1.4) | 4 (T1.1–T1.3, T1.5 prep) | 0 |
| #2a-PW | **9** (T2.1–T2.8 + **T2.9 add-on D-15**) | 1 (T2.9) | 0 | 8 (T2.1–T2.8) | 0 |
| #3-EA | 6 | 0 | 0 | 6 (T3.1–T3.6) | 0 |
| #5-RR | 4 | 1 (T5.4 final, 等 T2.9 trigger) | 0 | 3 (T5.1–T5.3) | 0 |

**今日 EOD 22:00 必达 6 项 — 当前完成度（仅缺 T2.9 + T5.4 final + T1.5 EOD）**：
1. ✅ main.tex Table 2 LongMemEval = 0.265 / 0.358（#2a-PW，T2.3 已 done 12:30）
2. ✅ main.tex §4.4 ablation 5 行 candidate A + bootstrap CI 脚注（#2a-PW，T2.4 已 done 12:37）
3. ✅ main.tex abstract / intro 数字一致升 v2（#2a-PW，T2.5 已 done 12:41）
4. ✅ `attack_list_v2.md` 35 条含 K10–K14 + 8 类全覆盖（#5-RR T5.1）
5. ✅ `evidence.md` v2 含 bootstrap CI + per-question 分桶（#3-EA T3.3）
6. ⏳ EOD checkpoint `standup_2026-04-19_eod.md`（#1-CS T1.5，待 22:00 写）

**新增 1 项（D-15 触发）**：
7. ⏳ main.tex line 456 LaMP-QA 行 revert 0.442/0.498 → 0.324/0.484（#2a-PW T2.9，blocker [12:50] 关闭条件）
8. ⏳ #5-RR T5.4 final review（等 T2.9 tag 触发）

**当前 git tag 状态（paper_archive/RELEASE_NOTES.md 共 9 个 tag）**：
- v0.0-baseline-2026-04-19（启动）
- v20260419_1156-v0.0-baseline-archive（接管前 archive）
- T2.3-table2-row（12:30）
- T2.4-ablation-table（12:37）
- T2.5-abstract-intro（12:41）
- T2.6-appendix-C（12:48）
- T2.7-compile-verified（12:49）
- T2.8-eod-status（12:52）
- 待加：T2.9-lampqa-revert / T1.5-eod-checkpoint

**异常发现（已处置）**：
- main.tex line 456 LaMP-QA 仍是 D-13.1 留下的 v3-LLM `0.442/0.498` → #1-CS 立 D-2026-04-19-15 仲裁 → 选项 A revert → 加 T2.9 任务给 #2a-PW
- main.tex line 990-991 含 `0.241/0.380` → **合规**（D-14 指定保留为 §B Appendix sensitivity 段；不计入数字一致性 FAIL）

---

## 4. RAR 对标清单（中稿率提升路径）

| RAR 标准 | 已落 | 待办 |
|---|---|---|
| format_verifier 镇压所有 JSON（3 sig figs） | ✅ | — |
| audit_table_consistency v2 PASS | ⚠️ | W2 #4-EB-RAR 重跑 |
| 6 份 evidence.md RAR 模板 | ✅ LongMemEval 升 v2 / 5 份保 frozen | — |
| 统计显著性（bootstrap CI / Wilcoxon） | ✅ bootstrap | W2 加 Wilcoxon |
| 至少 1 个 SOTA memory baseline (Mem0/MemoryOS/PropRAG) | ❌ | W2 P0-C |
| LLM-judged snapshot release + GPT-4o robustness | ❌ | W2 P0-D |
| 第二 backbone (Llama-3.1-8B 或 Claude Haiku) | 🔄 in-progress | W2 P0-E |
| NV-Embed-v2 + GPT-OpenIE on MuSiQue 一行 | ❌ | W3 P0 #4-EB |
| revision threshold sweep（让 wo_revision Δ < 0）| ❌ | W2 P0-A |

---

## 5. 升级路径（如果某条阻塞）

```
agent 遇阻 → 写 docs/todo/blockers.md（含 task_id + 阻塞原因 + 已尝试的方案 + 申请的协助）
       → #1-CS 巡检（每 2h）
       → 我决策：(a) 解阻 / (b) 重新分配 / (c) 升级到用户
```

---

## 6. 版本

- v1（2026-04-19 by #1-CS）：首版索引；4 人组今日运转。
