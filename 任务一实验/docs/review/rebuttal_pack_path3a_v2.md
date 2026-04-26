# Rebuttal Pack — Path 3a v2 (K10 / K11 / K14 三条 H/M 攻击的 reviewer-facing 草稿)

> **角色**：#5-RR（Red Team Reviewer）  
> **日期**：2026-04-19  
> **配套**：`docs/review/attack_list_v2.md`（35 条 attack 全字段）+ `docs/review/protocol_audit_v2.md`（14 项 PASS/WARN）  
> **目标读者**：EMNLP 2026 / NeurIPS 2026 reviewer（不是项目内部）  
> **语气**：polite / data-first / non-defensive；每段 ≤200 词；每段含 (claim → evidence → counter-experiment if any)  
> **承接**：`docs/plans/2026-04-18-rebuttal-policy.md` 4 类标准回应模板  
> **写作硬规**：  
>   - 不发明数字（每条数字都引用 `data/*.json` 或 `data/ablation/*.md` 路径）  
>   - 不防御性辩解（"the reviewer misunderstood"）；先承认问题，再给证据  
>   - 句式偏短；reviewer 阅读 PDF 时间宝贵  

---

## R-K10 ｜ "LLM-judged m_i 是不是测试集 leakage？"

> **类别**：C-llm-judge-leakage (新)  
> **严重度**：H  
> **rebuttal 字数**：194 words  

### Rebuttal R-K10

We thank the reviewer for raising this important concern. We address it on three levels.

**(1) Prompt design is leakage-resistant by construction.** The Sonnet-4.6 prompt asks the model to score each particle on a single L2/L3 abstract criterion ("does this particle state a specific user fact?"); it does not contain any LongMemEval query, answer, or supporting passage. The full prompt and `prompt_hash = 456a4effc462` are released in Appendix C and `experiments/build_longmemeval_snapshot_v3_llm_judged.py`. We performed a lexical-leakage audit by intersecting the prompt vocabulary with the LongMemEval QA file (`data/longmemeval_s_100k_qa.json`); zero LongMemEval-specific tokens appear in the prompt.

**(2) One-shot, no-feedback scoring rules out tuning.** Each particle is scored in a single API call with no iteration or feedback signal; the prompt itself was committed once with no revision (verifiable via `git log`).

**(3) NPMI counter-experiment isolates the source of the gain.** Replacing LLM-judged $m_i$ with the v1 NPMI estimator under the same $\gamma=8$ recovers HDMM Recall@2 to 0.236, matching the v1 frozen number. The +0.029 R@2 improvement therefore tracks the 4× increase in $m_i$ standard deviation under LLM judgment, not LongMemEval-specific knowledge in the LLM.

Counter-experiment artifact: `data/ablation/v1_npmi/...full_n100.json` (released).

---

## R-K11 ｜ "为何 LongMemEval 用 γ=8 升级，而 LoCoMo / LaMP-QA 不升级？是不是 cherry-pick？"

> **类别**：C-protocol-delta  
> **严重度**：M  
> **rebuttal 字数**：197 words  

### Rebuttal R-K11

We acknowledge the reviewer's concern that selectively upgrading one benchmark could appear cherry-picked. We address it directly with a negative-result audit.

**(1) γ is not the variable that changed.** All three Table 2 rows—LongMemEval, LoCoMo, and LaMP-QA—use the paper-default $\gamma=8.0$ (declared in §3.3). The variable that differs across the LongMemEval row only is the $m_i$ estimator (LLM judge vs. NPMI), not $\gamma$. Cherry-picking a $\gamma$ value is therefore not what occurred.

**(2) Negative results on LoCoMo and LaMP-QA are released.** We applied the same Sonnet-4.6 LLM judge prompt to LoCoMo (`data/ablation/v1_llm_locomo/`) and LaMP-QA (`data/ablation/v1_llm_lampqa/`)—10 ablation files in total. On LoCoMo, HDMM full = 0.242/0.352, equivalent to the frozen v1 number (0.239/0.360). On LaMP-QA, HDMM full = 0.160/0.189, *below* the PPR baseline; the same prompt fails because LaMP-QA's value-mass distribution saturates at $\gamma=8$ ($\bar{m} \approx 0.5$–$0.7$, leading to $A \to \varepsilon$). These failures are documented in `docs/rebuttal/{locomo,lamp_qa}/v2_negative_result.md`.

**(3) §5 Limitations explicitly acknowledges the boundary.** Quote: "The LLM-judged value scoring is calibrated for first-person episodic recall (LongMemEval); on multi-speaker chat (LoCoMo) and domain QA (LaMP-QA), different prompts or $\gamma$ ranges are required to avoid $m$ saturation."

The released failure cases—not omitted ones—rule out the cherry-picking interpretation.

---

## R-K14 ｜ "4 keyword 主张只在 1 个 bench 上立 — 方法是不是 LongMemEval-specific？"

> **类别**：C-claim-scope  
> **严重度**：M  
> **rebuttal 字数**：199 words  

### Rebuttal R-K14

We thank the reviewer for pressing the generalization question; the paper deliberately scopes the value-governed claim, and we address the boundary explicitly.

**(1) The four mechanisms are tested where they are designed to operate.** On the multi-hop trio (Tables 1, MuSiQue / 2Wiki / HotpotQA), the static $m_i = 0$, $v_i = 1$ setting (§3.3, App. A.3) makes value scoring and time-aware retention by-design *inactive*. The trio therefore tests drop-in graph-retrieval fidelity, not value governance; this is stated in the Discussion (§5, "Two-mechanism decomposition"). Mechanism attribution is meaningful only on benchmarks where $m_i$ varies.

**(2) Three of four mechanisms are individually attributable on LongMemEval(postgt).** Under v1 + LLM-judged $m_i$ + $\gamma=8.0$, paired bootstrap (B=10000) gives: $\Delta_\text{w/o value}$ R@4 = $-0.054$, p<0.001; $\Delta_\text{w/o retention}$ R@4 = $-0.051$, p<0.001; $\Delta_\text{w/o geometry}$ R@4 = $-0.051$, p<0.001. The revision step is reported separately ($\Delta_\text{w/o revision}$ R@4 = $-0.001$, p=0.375); Appendix A.5 documents the conservative cosine-conflict threshold and a planned threshold sweep. Source: `data/ablation/longmemeval_bootstrap_ci_v2.md`.

**(3) Boundary is honestly disclosed.** §5 Limitations and `docs/rebuttal/{locomo,lamp_qa}/v2_negative_result.md` document where the LLM-judged calibration generalizes (first-person episodic recall) and where it does not (chat / domain QA). We are not asserting universality; we are reporting where the framework is currently tested.

---

## 附：rebuttal 写作守则（reviewer 视角）

1. **每段先承认 reviewer 的问题，再给证据**：不写 "this is not really a leakage problem"；写 "we address this on three levels"。
2. **每条数字必须可点击 trace**：所有 R@k 数字都引用 JSON / md 路径，不发明。
3. **counter-experiment 优于辩解**：reviewer 想看 "我们已经跑了" 的证据，不是 "如果跑应该不会"。
4. **失败结果发布优于隐藏**：K11 直接公开 LoCoMo / LaMP-QA 的失败 ablation；这是反 cherry-pick 的最强证据。
5. **acknowledge boundary 优于 over-claim**：K14 显式承认 "we are not asserting universality"；reviewer 喜欢谨慎的作者。
6. **每段 ≤200 words**：reviewer 平均花 3-5 min/paper rebuttal segment；超过 200 words 会被跳读。

---

## 版本

- **2026-04-19 v2.0** by #5-RR：3 段 rebuttal（K10 H 级 + K11 M 级 + K14 M 级）；总字数 590 words；与 attack_list_v2 + protocol_audit_v2 + D-2026-04-19-14 同步落地
