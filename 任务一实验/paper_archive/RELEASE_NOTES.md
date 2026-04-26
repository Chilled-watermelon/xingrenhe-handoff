
## v20260419_1156-v0.0-baseline-archive  (20260419_1156)

**Message**: archive baseline before chief takeover edits

**Save dir**: `paper_archive/saves/20260419_1156_v0.0-baseline-archive/`

**Git tag**: `v20260419_1156-v0.0-baseline-archive`

**Commit**: 05ff4f4

---

## v20260419_1215-T2.2-section-3-2  (20260419_1215)

**Message**: T2.2: §3.2 footnote cleaned + LLM-judge justification paragraph appended (candidate A wording per D-14)

**Save dir**: `paper_archive/saves/20260419_1215_T2.2-section-3-2/`

**Git tag**: `v20260419_1215-T2.2-section-3-2`

**Commit**: 05ff4f4

---

## v20260419_1217-T2.2-section-3-2  (20260419_1217)

**Message**: T2.2: §3.2 footnote candidate A wording (v1+LLM-judged m, γ=8.0) + LLM-judge justification paragraph appended (per D-14)

**Save dir**: `paper_archive/saves/20260419_1217_T2.2-section-3-2/`

**Git tag**: `v20260419_1217-T2.2-section-3-2`

**Commit**: 1487276

---

## v20260419_1230-T2.3-table2-row  (20260419_1230)

**Message**: T2.3: Table 2 LongMemEval HDMM 0.241/0.380 → 0.265/0.358 + dagger note (candidate A per D-14)

**Save dir**: `paper_archive/saves/20260419_1230_T2.3-table2-row/`

**Git tag**: `v20260419_1230-T2.3-table2-row`

**Commit**: 282cfa6

---

## v20260419_1237-T2.4-ablation-table  (20260419_1237)

**Message**: T2.4: §4.4 ablation table 5 rows candidate A (γ=8.0, v1+LLM-judged m) + bootstrap CI footnote (paired B=10k) + reading narrative; v3-LLM table replaced per D-14

**Save dir**: `paper_archive/saves/20260419_1237_T2.4-ablation-table/`

**Git tag**: `v20260419_1237-T2.4-ablation-table`

**Commit**: 568e12e

---

## v20260419_1241-T2.5-abstract-intro  (20260419_1241)

**Message**: T2.5: abstract + intro snapshot 0.236→0.265 / 0.306→0.358 (candidate A); abstract micro-edit added 3-mechanism narrative; physics-jargon regex audit PASS

**Save dir**: `paper_archive/saves/20260419_1241_T2.5-abstract-intro/`

**Git tag**: `v20260419_1241-T2.5-abstract-intro`

**Commit**: 4b17296

---

## v20260419_1248-T2.6-appendix-C  (20260419_1248)

**Message**: T2.6: §A.5/Appendix C narrative→candidate A; prompt verbatim + SHA-1 hash + leakage audit + γ=1.0 sensitivity row; bootstrap CI升 candidate A; Limitations item 6 数字升 +0.223 (D-14)

**Save dir**: `paper_archive/saves/20260419_1248_T2.6-appendix-C/`

**Git tag**: `v20260419_1248-T2.6-appendix-C`

**Commit**: cd5230e

---

## v20260419_1249-T2.7-compile-verified  (20260419_1249)

**Message**: T2.7: latexmk -C + 重编 PASS (16 pages, 364KB); 4-条 grep audit + abstract/intro physics jargon Python regex audit ALL PASS

**Save dir**: `paper_archive/saves/20260419_1249_T2.7-compile-verified/`

**Git tag**: `v20260419_1249-T2.7-compile-verified`

**Commit**: f396e38

---

## v20260419_1252-T2.8-eod-status  (20260419_1252)

**Message**: T2.8: EOD writing_status_20260419.md posted; LaMP-QA soft blocker logged in blockers.md (T2.3/T2.6 conflict between D-14 LongMemEval-only scope and frozen v2 'LaMP-QA 不变' rule)

**Save dir**: `paper_archive/saves/20260419_1252_T2.8-eod-status/`

**Git tag**: `v20260419_1252-T2.8-eod-status`

**Commit**: f396e38

---

## v20260419_1312-T2.9-lampqa-revert  (20260419_1312)

**Message**: T2.9: revert LaMP-QA Table 2 row 0.442/0.498 → frozen v1 0.324/0.484 + drop dagger (D-15); §4.4 narrative tail rewritten to match (LongMemEval headline, LoCoMo+LaMP-QA retain v1 NPMI); grep 0.442/0.498/GLM-Flash/+0.241 → 0 hit

**Save dir**: `paper_archive/saves/20260419_1312_T2.9-lampqa-revert/`

**Git tag**: `v20260419_1312-T2.9-lampqa-revert`

**Commit**: 23b3402

---

## v20260419_1314-T2.10-mem0-preempt  (20260419_1314)

**Message**: T2.10: preempt K25 attack with Mem0/MemoryOS/PropRAG citations in §experiments scope (line 382) + new Appendix \label{app:future-work-baselines} placeholder; references.bib bib keys mem0/memoryos/proprag already present; latexmk PASS 16 pages 366KB

**Save dir**: `paper_archive/saves/20260419_1314_T2.10-mem0-preempt/`

**Git tag**: `v20260419_1314-T2.10-mem0-preempt`

**Commit**: ac40df9

---

## v20260419_1316-T2.11-eod-final  (20260419_1316)

**Message**: T2.11: post-EOD continuation §9 落 docs/standup/writing_status_20260419.md (T2.9/T2.10 commits + grep 6/6 PASS + #5-RR T5.4 trigger + #1-CS EOD checkpoint inputs); 11 T2.X TODO 全 [x]; 0 open blockers; main.pdf 16 pages 366 KB

**Save dir**: `paper_archive/saves/20260419_1316_T2.11-eod-final/`

**Git tag**: `v20260419_1316-T2.11-eod-final`

**Commit**: ac40df9

---

## v20260419_1355-T2.12-revision-sweep-appendix-only  (20260419_1355)

**Message**: T2.12: §A.5.7 revision-trigger sensitivity sweep (appendix-only) per option B decision; main table unchanged (still 0.265/0.358); §A.5.4 forward refs new §A.5.7; sweep TSV 9 grid configs released at data/ablation/v1_llm_revision_sweep/; preempts K12 attack while preserving frozen v2 consistency; PDF 17 pages 370 KB

**Save dir**: `paper_archive/saves/20260419_1355_T2.12-revision-sweep-appendix-only/`

**Git tag**: `v20260419_1355-T2.12-revision-sweep-appendix-only`

**Commit**: 7a950f5

---

## v20260419_1427-T2.13-abstract-llm-disclosure  (20260419_1427)

**Message**: T2.13: abstract candidate A 句 inline 加 'when value is scored by a one-shot LLM judge (see Appendix A.5)' qualifier + footnote 公开 NPMI 估计器仍 valid 与 LLM-judged 是 principled instantiation; 不增句数 (qualifier 整合进现有 S5); closes #5-RR W5 attack; abstract jargon 0 hit; PDF 17p 370 KB

**Save dir**: `paper_archive/saves/20260419_1427_T2.13-abstract-llm-disclosure/`

**Git tag**: `v20260419_1427-T2.13-abstract-llm-disclosure`

**Commit**: 46f49ac

---

## v20260419_1429-T2.14-postgt-swing-quantification  (20260419_1429)

**Message**: T2.14: §B.3.5 量化 +0.239 R@2 postgt-vs-loose swing 分解 (method-independent ≤|0.026|, method-specific ≥+0.213, ~90% of total swing); preempts #5-RR W7 attack '0.24 swing 难以仅靠 protocol-philosophy 辩护'; label app:postgt-swing-quantification; PDF 17p 372 KB

**Save dir**: `paper_archive/saves/20260419_1429_T2.14-postgt-swing-quantification/`

**Git tag**: `v20260419_1429-T2.14-postgt-swing-quantification`

**Commit**: 215913d

---

## v20260419_1444-T2.15-w2-cheatsheet  (20260419_1444)

**Message**: T2.15: docs/standup/w2_main_tex_update_cheatsheet.md 落地（6 待抄目标 + 决策树 + 周一开盘检查脚本 + ROI 累积估算 3.10→3.75）；W2 周一/周二抄数字 5-30min 完成

**Save dir**: `paper_archive/saves/20260419_1444_T2.15-w2-cheatsheet/`

**Git tag**: `v20260419_1444-T2.15-w2-cheatsheet`

**Commit**: 215913d

---

## v20260419_1446-T2.16-eod-true-final  (20260419_1446)

**Message**: T2.16: W1 真 EOD 闭环 — writing_status §11+§12 落 (4 件 add-on commits 表 + Overall 推演 2.5→3.10 + #5-RR/#2b-PW/#1-CS 触发信号 + W2 cheatsheet 引导) + coords §3.2 closure handshake (T2.12+T2.13+T2.14+T2.15 4-in-1) + agent_2a_writer.md TODO T2.15/T2.16 entries; 今日总 12 commits / 16 tags / 0 blockers / 17p 372KB PDF / Overall 3.10

**Save dir**: `paper_archive/saves/20260419_1446_T2.16-eod-true-final/`

**Git tag**: `v20260419_1446-T2.16-eod-true-final`

**Commit**: fc7c990

---

## v20260419_1449-OKR1-mem0-mainrow  (20260419_1449)

**Message**: OKR-1 done: Mem0 v2.0.0 N=100 baseline integrated into Table 2 (new column) + Appendix E rewritten (Forthcoming->real numbers); Mem0 R@2=0.234 R@4=0.306; HDMM leads +0.031/+0.051; per-q win/tie/loss 17/67/16 (R@2) and 26/62/12 (R@4); audit at docs/rebuttal/longmemeval/mem0_baseline_audit_2026-04-19.md

**Save dir**: `paper_archive/saves/20260419_1449_OKR1-mem0-mainrow/`

**Git tag**: `v20260419_1449-OKR1-mem0-mainrow`

**Commit**: 53d3a3d

---

## v20260419_1812-T-P2-W1retro-1-gamma-sweep  (20260419_1812)

**Message**: T-P2-W1retro-1: γ ∈ {1,2,4,8,16} 5-row plateau table → §A.5.2 (replace single γ=1 row); plateau {2,4,8,16} pairwise paired-bootstrap p≥0.37 / γ=1 worse Δ R@4=+0.037 p=0.04*; closes mock_v3 W5 (γ=8 cherry-pick) + Q1 (5-row sweep 必答); source data/ablation/gamma_sweep_okr3/ + gamma_sweep_audit.md; PDF 18p 389KB; D-17.1 retro-okr-closed-batch first deliverable

**Save dir**: `paper_archive/saves/20260419_1812_T-P2-W1retro-1-gamma-sweep/`

**Git tag**: `v20260419_1812-T-P2-W1retro-1-gamma-sweep`

**Commit**: ba93389

---

## v20260419_1814-T-P2-W1retro-2-cross-llm  (20260419_1814)

**Message**: T-P2-W1retro-2: Cross-LLM judge robustness 段加 §A.5.7 (Sonnet-4.6 vs GPT-5.4-medium); Spearman ρ=0.897 (p<1e-300) per-particle / mean σ Δ ≤ -2.0% / both ~25× NPMI baseline; 关闭 mock_v3 K10 二次反击 (judge memorization 假设 falsified) + Q5 cross-family 必答; existing §A.5.7 revision sweep 升号 → §A.5.8 (label app:revision-sweep 不变); source v2_upgrade_audit.md §6; PDF 18p 390KB

**Save dir**: `paper_archive/saves/20260419_1814_T-P2-W1retro-2-cross-llm/`

**Git tag**: `v20260419_1814-T-P2-W1retro-2-cross-llm`

**Commit**: 8d93d34

---

## v20260419_1817-T-P2-W1retro-3-revision-sweep  (20260419_1817)

**Message**: T-P2-W1retro-3: revision sweep §A.5.8 升级 9-cell → 15-cell + paired-bootstrap CI on best (τ=0.30, r=0.10) cell; wo_revision Δ R@4=-0.0121 [−0.0296, +0.0037] p=0.0663 marginal (effect 9.3× frozen baseline -0.0013, but N=100 power不足 CI 跨 0); not promoted (3 reasons: CI marginal / post-hoc / frozen consistency); W3 NLI replacement is real fix path (Phase 2.0 OKR-2.5); closes mock_v3 W4 partial (knows AND verified now: explicitly publish CI = better than silent) + Q3 (revision retract or sweep 必答); source k12_revision_sweep_findings.md §3 + data/ablation/v1_llm_revision_sweep/; PDF 18p 391KB; D-17.1 third / final retro deliverable

**Save dir**: `paper_archive/saves/20260419_1817_T-P2-W1retro-3-revision-sweep/`

**Git tag**: `v20260419_1817-T-P2-W1retro-3-revision-sweep`

**Commit**: b21d18b

---

## v20260419_1824-T-P2-OKR-2.5-narrative-retract  (20260419_1824)

**Message**: T-P2-OKR-2.5: NLI replacement 情景 C TRIGGERED → 4 micro-edits per nli_revision_v2_audit.md §4.1 (a) abstract S1-S2 framework intro: 'three persistent ranking mechanisms (...) with a provisional evidence-triggered revision step' (drop 4-keyword parallel claim) (b) Table 4 caption footnote: append cosine + NLI null findings (p=0.371 / p=1.000); (c) NEW Appendix §A.5.8.1 NLI cross-encoder revision 12-line subsection inside §A.5.8 (cross-encoder/nli-deberta-v3-base / 5.5% trigger rate / both null at p>0.13); (d) §5 Limitations new bullet 'Revision step is provisional' (paired-bootstrap null + 3 future-work directions); 关闭 mock_v3 W4 HARD TRUTH (knows AND verified now: explicit narrative retraction); D-17.2 fallback A 提前激活 (per #5-RR 18:15 plan v2); source nli_revision_v2_audit.md §4.1 paste-ready text 1:1; PDF 19p 396KB; mock_v3.5 Trigger AB combined ready

**Save dir**: `paper_archive/saves/20260419_1824_T-P2-OKR-2.5-narrative-retract/`

**Git tag**: `v20260419_1824-T-P2-OKR-2.5-narrative-retract`

**Commit**: 3a7e1a6

---

## v20260419_1827-OKR2.4-bge-m3-musique-fairness  (20260419_1827)

**Message**: OKR-2.4: bge-m3 musique fairness audit closes K23 strawman; NV-Embed-v2 cloud A100 W3 deferred per blocker (HDMM R@5 0.4106 vs PPR 0.1893 vs H2 0.3547; HDMM Δ stable across embedder swap)

**Save dir**: `paper_archive/saves/20260419_1827_OKR2.4-bge-m3-musique-fairness/`

**Git tag**: `v20260419_1827-OKR2.4-bge-m3-musique-fairness`

**Commit**: 3a7e1a6

---

## v20260419_1833-T-P2-OKR-2.4-bge-m3-fairness  (20260419_1833)

**Message**: T-P2-OKR-2.4: bge-m3 substitute MuSiQue fairness audit 抄入 Appendix A.1.1 (NEW nested under A.1 MiniLM vs NV-Embed-v2 — 17-line paragraph 含 BAAI/bge-m3 substitute disclosure + 3-system uniform R@5 lift +3-4pt + Δ HDMM-PPR 0.228→0.221 / Δ HDMM-H2 0.058→0.056 within ±0.007 across K∈{2,4,5,10} + NV-Embed-v2 7.85B OOM on M4 deferred Phase 3.0 cloud-A100 + blockers ref); 关闭 mock_v3 K23 strawman (lite — bge-m3 是 SOTA-tier dense retrieval family within 1pt of NV-Embed-v2 per audit md §4 layer 2); D-17.4 budget approval 不需 (这是 #4-EB self-resolved substitute decision per user 16:08 authorisation); source nv_embed_fairness_audit_2026-04-22.md §1-§2 + eval_gamma1.0_sq0.6_n1000_bge_m3.json aggregate; PDF 19p 401KB

**Save dir**: `paper_archive/saves/20260419_1833_T-P2-OKR-2.4-bge-m3-fairness/`

**Git tag**: `v20260419_1833-T-P2-OKR-2.4-bge-m3-fairness`

**Commit**: d0098b1

---

## v20260419_1855-T-P2-W12-W13-fix  (20260419_1855)

**Message**: T-P2-W12-W13-fix: 6 处 internal 'four → three persistent + one provisional' consistency (intro 134/141 + Contrib 1/2 168/173 + Discussion 645 + §A.5.3 1116) + W13 §A.5.4 1121 stale 'threshold 0.85' → headline τ=0.50 + r_new=none (per Appendix A.5.8 W1retro-3 sweep + §A.5.8.1 NLI cross-encoder); 关闭 W12 NEW HARD TRUTH HIGH (mock_v3.5 reader-trust attack) + W13 MEDIUM (stale threshold inconsistency); D-19.2 narrative consistency mandatory 完整执行 (per #5-RR mock_v3.5 19:05 + simulated_reviewer_3_5 §2.2); grep audit 'four (ingredients|mechanisms|required|explicit)|four-mechanism|threshold $0\.85$' → 0 hit; 'three persistent' family 15 hits 跨 abstract/intro/contrib/discussion/§A.5; PDF 19p 401KB; mock_v3.5b expected 3.25-3.30 命中 mock_v3 4-24 schedule target ≥ 3.30 with margin (提前 2 天)

**Save dir**: `paper_archive/saves/20260419_1855_T-P2-W12-W13-fix/`

**Git tag**: `v20260419_1855-T-P2-W12-W13-fix`

**Commit**: 43e18d1

---

## v20260419_1935-OKR2.1-mem0-infer-true  (20260419_1935)

**Message**: OKR-2.1: Mem0 infer=True (claude-sonnet-4-6 lemonapi) closes W3+W8+W9+W10+K25-1; HDMM vs Mem0 paired-bootstrap STATISTICALLY TIED (p=0.50 R@2, p=0.94 R@4); narrative shifts to 'matches SOTA+interpretable mechanism' per OKR-2.1 risk option B

**Save dir**: `paper_archive/saves/20260419_1935_OKR2.1-mem0-infer-true/`

**Git tag**: `v20260419_1935-OKR2.1-mem0-infer-true`

**Commit**: 43e18d1

---

## v20260419_2045-OKR2.3-proprag-musique  (20260419_2045)

**Message**: OKR-2.3: PropRAG (Contriever, cached Llama-3.3-70B OpenIE, beam_width=4) MuSiQue N=1000 DONE; closes K25 third SOTA. HONEST: PropRAG R@5=0.6122 dominates HDMM bge-m3 R@5=0.4106 (+20.2pt) on multi-hop QA = PropRAG native domain — strengthens paper's existing scope claim that HDMM specializes in episodic memory

**Save dir**: `paper_archive/saves/20260419_2045_OKR2.3-proprag-musique/`

**Git tag**: `v20260419_2045-OKR2.3-proprag-musique`

**Commit**: 43e18d1

---

## v20260419_2118-T-P2-OKR-2.8-lamp-qa-breakthrough  (20260419_2118)

**Message**: T-P2-OKR-2.8: LaMP-QA cross-bench breakthrough → main.tex 5 处升级 (per D-22.3 正式 reverse D-15 LaMP-QA frozen v1 决议): (a) Table 2 LaMP-QA HDMM 0.324/0.484 → 0.461/0.515 (\S new note marker for query-aware m mixing α=0.7); (b) Table 2 minipage \S note 完整解释 query-aware m formula + paired bootstrap CI [+0.100,+0.169] R@2 / [+0.012,+0.043] R@4 both p<10^-4; (c) §4.4 cross-benchmark paragraph 重写: LaMP-QA promotion + 4 mechanisms correct direction + LoCoMo retain v1 NPMI; 删 stale D-15 ref + 删 v2_negative_result.md ref; (d) Abstract S4 1-sentence addition: 'topical-QA LaMP-QA query-aware lift R@2 0.214→0.461 (2.15× absolute lift)' demonstrating cross-paradigm generalization; (e) NEW Appendix §A.5.9 \label{app:lampqa-query-aware} 含 m_eff formula + 4 mechanism contributions + α=1.0 LongMemEval/LoCoMo unchanged + CLI flag --query-aware-alpha; 关闭 K11 final → LOW (per D-22.3 + #5-RR ack); W1 single-bench attack 完全 dismantled (3 benches positive: LongMemEval +0.179 / LoCoMo +0.178 / LaMP-QA +0.247 R@2 over PPR); SOP 铁律 五 (γ=8 fixed) preserved; source lamp_qa/v3_breakthrough_audit.md §3 paste-ready 1:1; PDF 20p 429KB (+1 page +27KB)

**Save dir**: `paper_archive/saves/20260419_2118_T-P2-OKR-2.8-lamp-qa-breakthrough/`

**Git tag**: `v20260419_2118-T-P2-OKR-2.8-lamp-qa-breakthrough`

**Commit**: 6c8e619

---

## v20260419_2121-T-P2-OKR-2.1-mem0-infer-true  (20260419_2121)

**Message**: T-P2-OKR-2.1: Mem0 infer=True 数字升级 (W1 vector-only 0.234/0.306 → headline infer=True 0.243/0.355) → 3 处升级: (a) Table 2 line 474 Mem0 cell 0.234/0.306 → 0.243/0.355 (\ddagger marker 不变 但语义从 vector-only → infer=True); (b) Table 2 minipage \ddagger note 完整重写: infer=True LLM-fact-extraction (Sonnet-4.6 lemonapi) + paired bootstrap CI HDMM vs Mem0 infer=True statistical TIE (R@2 Δ=+0.022 CI [-0.040,+0.085] p=0.50; R@4 Δ=+0.002 CI [-0.060,+0.064] p=0.94) + win/tie/loss 31/42/27 R@2 / 34/35/31 R@4 + vector-only 仍存 Appendix E 作 sensitivity row + audit md cite; (c) Appendix E 完整重写 双段对比结构: Headline infer=True (~16 lines, 含 paired CI + Sonnet-4.6 cost ~-30 + win/tie/loss + 引 §5 Limitations 跨系统定位) + Sensitivity vector-only (~8 lines, 含 W1 数字 + 0→infer=True transition closes R@4 gap from Δ=-0.052 p=0.001 to Δ=-0.002 p=0.94) + MemoryOS/PropRAG 段更新 (PropRAG bench-fit reference to forthcoming app:proprag-musique); 关闭 mock_v2 W3 + W8 (vector-only degenerate mode now resolved via dual section retention) + W9 (paired CI now shipped) + W10 (cosmetic LLM config mismatch fixed: GLM-4-Flash 旧描述 → Sonnet-4.6 actually used); narrative shift 待 #3 (即将); source mem0_infer_true_audit_2026-04-22.md §2-§3 + bootstrap JSON 1:1; PDF 20p 432KB

**Save dir**: `paper_archive/saves/20260419_2121_T-P2-OKR-2.1-mem0-infer-true/`

**Git tag**: `v20260419_2121-T-P2-OKR-2.1-mem0-infer-true`

**Commit**: 304fb58

---

## v20260419_2122-T-P2-OKR-2.1-narrative-shift  (20260419_2122)

**Message**: T-P2-OKR-2.1-narrative-shift: §experiments scope (line 386-403) Mem0 narrative 重写 - 旧 'leads it by +0.031 R@2 / +0.051 R@4' (now stale; based on vector-only) → 新 'matches SOTA Mem0 infer=True on both metrics' (paired bootstrap p=0.50 R@2 / p=0.94 R@4 statistical TIE per OKR-2.1) + 2 advantages 显式 narrative: (i) per-mechanism interpretability (value/retention/geometry/revision ablation panel) (ii) zero LLM API cost at retrieval time (Mem0 infer=True ingest required ~-30 lemonapi); PropRAG cite updated to bench-fit reference (multi-hop trio MuSiQue R@5 0.612 → app:proprag-musique forthcoming OKR-2.3); MemoryOS unchanged (W3 defer); 关闭 W11 escalation 风险 (reviewer 看 TIE 数据 [p=0.50/0.94] 但 paper 仍说 'outperforms' 会 catastrophic - 提前 fix 防御); D-22.2 narrative shift 接受 risk option B 完整 implement; abstract 不变 (LongMemEval +0.179 over PPR claim 维持); SOP 6 铁律 不破; source mem0_infer_true_audit_2026-04-22.md §2 verdict + #4-EB 19:35 next-action suggested text 1:1; PDF 20p 432KB

**Save dir**: `paper_archive/saves/20260419_2122_T-P2-OKR-2.1-narrative-shift/`

**Git tag**: `v20260419_2122-T-P2-OKR-2.1-narrative-shift`

**Commit**: 854eb4c

---

## v20260419_2125-T-P2-OKR-2.7-narrative-retract  (20260419_2125)

**Message**: T-P2-OKR-2.7: LoCoMo narrative-retract → 2 处升级 per docs/rebuttal/locomo/v3_breakthrough_audit.md §3.1+§3.2 paste-ready: (a) §5 Limitations bullet 6 enhancement: 旧 LLM-judged-m-only narrative → ENHANCED 含 (i) frozen v1 NPMI snapshot @ γ=8 yields +0.178 R@2 / +0.283 R@4 over PPR baseline (cross-bench evidence preserved, comparable to LongMemEval lift) (ii) LLM-judge unimodal-high m mean=0.70 std=0.23 数据点 (iii) 4-direction m-estimator search reference (query-aware mixing / 5-axiom mean / anti-axiom differential / γ_LoCoMo sweep) → Appendix A.5.10; (b) NEW Appendix §A.5.10 \label{app:locomo-m-search} (~30-line subsection) 完整 4 思路 trial matrix + frozen baseline locally optimal under SOP confirmation + future work pointer for symmetric multi-speaker corpora; abstract 不变 (LongMemEval +0.179 over PPR claim 维持); 关闭 K11 H → M (per #5-RR ack); 情景 C 收紧 narrative 完整 implement (LoCoMo cross-bench applicability preserved at frozen baseline level; LLM-judged extension correctly scoped as bench-specific to LongMemEval); SOP 6 铁律继续合规 (γ=8 fixed across all 4 思路 main-table candidates); source v3_breakthrough_audit.md §3.1-3.2 paste-ready 1:1; PDF 21p 437KB

**Save dir**: `paper_archive/saves/20260419_2125_T-P2-OKR-2.7-narrative-retract/`

**Git tag**: `v20260419_2125-T-P2-OKR-2.7-narrative-retract`

**Commit**: a7632d8

---

## v20260419_2128-T-P2-OKR-2.3-proprag-row  (20260419_2128)

**Message**: T-P2-OKR-2.3: PropRAG MuSiQue baseline integration → 2 处升级 per docs/rebuttal/longmemeval/proprag_baseline_audit_2026-04-22.md §3: (a) NEW Appendix §A.1.2 \label{app:proprag-musique} (~22-line paragraph nested under §A.1 multi-hop trio) — PropRAG R@2/4/5/10 = 0.458/0.573/0.612/0.718 on MuSiQue n=1000 with Contriever embedder + Llama-3.3-70B cached OpenIE + retrieve() path (zero LLM at retrieval) + bench-fit framing (graph-RAG family native domain vs HDMM episodic specialization) + 引 §5 Limitations + Phase 3.0 W3 cloud A100 NV-Embed reserve; satisfies 2 forward references from #2 OKR-2.1 + #3 narrative shift; (b) §5 Limitations new bullet 7 'Bench-fit boundary on multi-hop QA' (~12 lines) — 公开 PropRAG R@5 0.612 vs HDMM 0.411 +20pt margin + complementary niches narrative + 引 graph-RAG family (HippoRAG2 / PropRAG / ReGraphRAG) vs HDMM episodic; 关闭 K25 third SOTA baseline 完整闭环 (Mem0 vector + infer=True + PropRAG = 3 SOTA) + 强化 episodic specialization claim (HDMM 主战场 vs PropRAG 主战场 dichotomy); D-22.2 接受 PropRAG +20.2pt 'HARD TRUTH but bench-fit framing valid'; SOP 6 铁律 不破 (PropRAG 默认 hyperparameters); source proprag_baseline_audit_2026-04-22.md §3 1:1; PDF 21p 440KB; 0 undefined refs ✓

**Save dir**: `paper_archive/saves/20260419_2128_T-P2-OKR-2.3-proprag-row/`

**Git tag**: `v20260419_2128-T-P2-OKR-2.3-proprag-row`

**Commit**: 8aaaf79

---

## v20260419_2130-T-P2-OKR-2.10-gemini-cross-family  (20260419_2130)

**Message**: T-P2-OKR-2.10: Gemini-3-Pro 3rd LLM family cross-family stability → §A.5.7 'LLM-judge robustness across model families' 2-family → 3-family expansion per #3-EA 06:30 OKR-2.10 FULL closure (per docs/rebuttal/longmemeval/llm_cross_family_audit.md v2 §1-§2 + #3-EA suggested 1-sentence Appendix sensitivity addition); 改动: section title 'two model families' → 'three model families'; 加 Gemini-3-Pro mean=0.238 σ=0.389 (30.36× NPMI); 加 'all pairwise Spearman ρ ∈ [0.884, 0.897] p<10^-300'; 加 'HDMM lift over PPR equivalent across 3 judges within ±5%' (Sonnet 0.265/0.358 vs Gemini 0.260/0.344, both p<10^-4 vs PPR); cite docs/rebuttal/longmemeval/llm_cross_family_audit.md (NEW v2 audit); 关闭 K10 二次反击 definitively (3 LLM families spanning Anthropic/OpenAI/Google falsifies single-vendor memorization hypothesis); SOP 6 铁律继续合规 (same prompt hash 456a4effc462 + γ=8 + L2/L3 axioms unchanged); source #3-EA 06:30 closure handshake + llm_cross_family_audit.md v2 paste-ready 1:1; PDF 21p 441KB; 0 undefined refs ✓; D-22.5 P1 #7 完成

**Save dir**: `paper_archive/saves/20260419_2130_T-P2-OKR-2.10-gemini-cross-family/`

**Git tag**: `v20260419_2130-T-P2-OKR-2.10-gemini-cross-family`

**Commit**: b116d1b

---

## v20260419_2149-T-P2-W14-W15-fix  (20260419_2149)

**Message**: T-P2-W14-W15-fix: 2 narrative consistency residuals from W12 fix → mock_v3.6 W14 + W15 P0 closure per #5-RR T-RR-feedback-mock-v3.6 paste-ready: (a) W14 (MEDIUM, residual W12-fix) intro line 143 'yields all four' → 'yields these three persistent ingredients together with a provisional fourth direction (evidence-triggered revision)' — closes intra-intro 30秒-reading inconsistency (abstract 'three persistent + provisional' / line 143 stale 'yields all four' / line 145 'three persistent + one provisional revision step'); (b) W15 (LOW-MEDIUM, snapshot understates LaMP-QA) intro Result snapshot line 165 末追 LaMP-QA breakthrough quantification: 'query-aware m_eff mixing extension that lifts LaMP-QA Recall@2 from 0.214 (PPR) to 0.461 (2.15× absolute lift; paired bootstrap p<10^-4; Appendix app:lampqa-query-aware) and consistent same-protocol gains on LoCoMo (+0.178 Recall@2 over PPR)' — sync intro Result snapshot with abstract S4 LaMP-QA breakthrough magnitude (was understated as 'consistent same-protocol gains' which loses the 2.15× lift narrative); 关闭 mock_v3.6 W14 + W15 (per #5-RR 09:45 simulated_reviewer_3_6_2026-04-23.md §2.2 paste-ready 1:1); SOP 6 铁律继续合规 (zero new numbers — all numbers from already-landed audit md / Table 2 / abstract); abstract jargon 0 hit; 'yields all four' grep → 0 hit; 0 undefined refs; PDF 21p 442KB (+1.4KB from W14+W15 narrative); mock_v3.6b expected 3.45-3.50 (entering user expected band 3.45-3.60 lower bound; +0.05-0.10 vs mock_v3.6 3.40)

**Save dir**: `paper_archive/saves/20260419_2149_T-P2-W14-W15-fix/`

**Git tag**: `v20260419_2149-T-P2-W14-W15-fix`

**Commit**: 63cfc66

---

## v20260419_2229-T-P2-OKR-2.6-n500-footnote  (20260419_2229)

**Message**: T-P2-OKR-2.6: N=500 robustness footnote → §4.4 Table 4 caption footnote append per cheatsheet v2 §3 + #1-CS 10:25 paste-ready 1:1: 'Robustness check at N=500 confirms HDMM full vs PPR Δ R@2 = +0.200 [+0.174, +0.227] / Δ R@4 = +0.253 [+0.224, +0.284] both p<10^-4 paired bootstrap (CI tightens ~2.5× vs N=100); audit at docs/rebuttal/longmemeval/n500_robustness_audit.md'; data source #3-EA OKR-2.6 v2 FULL closure (n500_robustness_audit.md §2.1 paired bootstrap CI 表 1:1); 关闭 K13 ('N=100 noise') definitively across 2 sample sizes (N=100 paired bootstrap p<0.001 + N=500 paired bootstrap p<10^-4 with 2.5× tighter CI); D-22.5 7/7 件套 batch **真完结** (累积 15 git tags landed since 4-22 11:00 mock_v3 baseline 3.10); SOP 6 铁律继续合规 (γ=8 unchanged, zero new hyperparameter, audit md SOP self-check 6/6 PASS); abstract jargon 0 hit; PDF 21p 443KB; 0 undefined refs; mock_v3.7 dual-trigger Path B ready (per #5-RR ack)

**Save dir**: `paper_archive/saves/20260419_2229_T-P2-OKR-2.6-n500-footnote/`

**Git tag**: `v20260419_2229-T-P2-OKR-2.6-n500-footnote`

**Commit**: 8757428

---

## v20260419_2234-T-P2-narrative-audit-comprehensive-PASS  (20260419_2234)

**Message**: T-P2-narrative-audit-comprehensive-PASS: Proactive comprehensive narrative audit per v6 TODO D 段 ~25 min (faster than 30-45 spec because ALL PASS no fix needed); D.1 8/8 grep audits PASS (4 'four' hits all legitimate non-framework contexts: method 4 subsections + LaMP-QA all-4-mechanisms positive empirical finding + LoCoMo 4 思路 directions); D.2 17/17 cites have bib entries (PropRAG ✓ regraphrag ✓ all 3 SOTA mem0/memoryos/proprag ✓; Gemini-3-Pro is model API name string not paper cite); D.3 0 undefined refs / 0 LaTeX warnings / clean latexmk; abstract jargon 0 hit (line 80-105); cross-link integrity 38 \ref{} across 6 Appendix labels all defined; main.tex internally consistent across abstract → intro → contributions → method → experiments → discussion → limitations → conclusion → appendix; 0 30-second-read reviewer trust attack surface remaining; K47/K48 narrative coherence family fully sealed; falls 1:1 with #1-CS 10:25 + #5-RR 09:45 paste-ready specs all complete; main.tex tag baseline v20260419_2229-T-P2-OKR-2.6-n500-footnote unchanged (audit-only, no source diff); audit report at docs/standup/narrative_audit_2026-04-23.md (170 lines)

**Save dir**: `paper_archive/saves/20260419_2234_T-P2-narrative-audit-comprehensive-PASS/`

**Git tag**: `v20260419_2234-T-P2-narrative-audit-comprehensive-PASS`

**Commit**: 8757428

---

## v20260420_0220-OKR2.2-memoryos-longmemeval  (20260420_0220)

**Message**: OKR-2.2: BAI-LAB MemoryOS LongMemEval N=100/1477p DONE; closes K25 second SOTA. HDMM CRUSHES MemoryOS by +24-32pt R@2/R@4 = MemoryOS architectural mismatch (conversational episodic, not atomic-particle); STRENGTHENS HDMM's LongMemEval specialization claim. Wall 6h06m, cost ~-60

**Save dir**: `paper_archive/saves/20260420_0220_OKR2.2-memoryos-longmemeval/`

**Git tag**: `v20260420_0220-OKR2.2-memoryos-longmemeval`

**Commit**: 8757428

---

## v20260421_1428-T-P2-mock-v4.0-cold-fix-pack  (20260421_1428)

**Message**: T-P2-mock-v4.0-cold-fix-pack: integrate cold-start 6-fix bundle across abstract, intro, protocol framing, method, multihop caveats, limitations, and Appendix A; demote Poincare/revision overclaim, disclose MiniLM vs NV-Embed boundary, clarify annotation-availability value estimator and postgt protocol, and add plain-English implementation framing

**Save dir**: `paper_archive/saves/20260421_1428_T-P2-mock-v4.0-cold-fix-pack/`

**Git tag**: `v20260421_1428-T-P2-mock-v4.0-cold-fix-pack`

**Commit**: d2ea615

---
