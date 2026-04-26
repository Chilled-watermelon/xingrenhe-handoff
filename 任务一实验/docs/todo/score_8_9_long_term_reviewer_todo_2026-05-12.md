# Score 8-9 Long-Term Reviewer TODO

Date: 2026-05-12
Target: move the HDMM EMNLP package from a defensible low-accept paper to a strong-accept paper.

## Current Verdict

Strict reviewer estimate after V14: about 4/5 on the 5-point mock scale, or roughly 7/10 on a 10-point internal scale. The paper is no longer weak, but it is not yet an 8-9/10 paper because the strongest reviewer can still attack fairness, downstream utility, and whether the central value-governed mechanism is proven beyond retrieval-only correlations.

Confirmed new evidence: the strict `nvidia/NV-Embed-v2` MuSiQue full-corpus run passed `gate-deltas`. HDMM beats both PPR and H2-proxy at R@2/R@4/R@5/R@10:

| Dataset | Embedder | N | PPR R@2/R@5 | H2-proxy R@2/R@5 | HDMM R@2/R@5 | Status |
|---|---|---:|---:|---:|---:|---|
| MuSiQue | `nvidia/NV-Embed-v2` | 1000 | 0.1095 / 0.2115 | 0.3039 / 0.3944 | 0.4108 / 0.5052 | passed gate |

The strict-NV trio is now complete and gate-checked. This closes the largest
remaining fairness-evidence gap, while published HippoRAG2 cells still remain
external anchors rather than directly interchangeable cells.

## What 8-9/10 Means

An 8/10 paper should leave a strict reviewer with only minor reservations: the core claim is clear, the strongest fair baselines are addressed, failures are honestly scoped, and the evidence chain is hard to dismiss.

A 9/10 paper needs one more layer: not only strong empirical wins, but a memorable theoretical reason why the method works, plus reproduction assets that make the result feel inevitable rather than lucky.

## P0: Fairness Closure Against HippoRAG2-Stack Attacks

Reviewer attack: "Your HippoRAG2 comparison is still not faithful; MiniLM and proxy choices make the win unconvincing."

Engineering tasks:

- [x] Complete strict `NV-Embed-v2` MuSiQue full-corpus run with cached GPT OpenIE and same runner.
- [x] Gate-check MuSiQue with `experiments/summarize_official_bench.py --gate-deltas`.
- [x] Complete strict `NV-Embed-v2` `2wikimultihopqa` run under `_NV-Embed-v2_overnight`.
- [x] Complete strict `NV-Embed-v2` `hotpotqa` run under `_NV-Embed-v2_overnight`.
- [x] Sync remote JSON/logs to local evidence paths after each dataset finishes.
- [x] Add a strict-NV table or appendix row only for completed datasets; never label running rows as results.
- [x] Run lightweight secondary audit before adding stronger claims: paired
  bootstrap CIs and win/tie/loss counts are positive for all strict-NV
  dataset/baseline/cutoff cells.

Scientist/writing tasks:

- [x] Replace "strict NV still absent" wording with exact dataset-level status.
- [x] If all three pass, promote strict-NV fairness from limitation to robustness evidence.
- [x] If only MuSiQue passes, claim "MuSiQue strict-NV closure" and keep trio extension scoped.
- [ ] If a dataset fails, preserve it as an evidence-boundary result and narrow the multi-hop claim.

Acceptance for 8/10:

- At least MuSiQue strict-NV is integrated cleanly, with no stale blocker language.
- 2Wiki/Hotpot are either completed or explicitly marked running/boundary.

Acceptance for 9/10:

- All three strict-NV rows pass or produce a theory-consistent boundary that strengthens the paper's honesty.

## P1: Downstream Utility Beyond Retrieval Metrics

Reviewer attack: "Recall gains do not necessarily improve answer quality."

Engineering tasks:

- [x] Complete API-free answer-bearing context audit on LongMemEval.
- [ ] Re-run fixed answer-generation audit when API quota/model access is available.
- [ ] Use one fixed answer model, one decoding setting, and frozen retrieved contexts.
- [ ] Report EM/F1/insufficient-rate for PPR, H2-proxy, and HDMM.
- [ ] Add a failure-safe parser so failed generations cannot silently become all-zero results.

Scientist/writing tasks:

- [ ] Keep the current answerability audit as support, not as generated-answer evidence.
- [ ] If generated-answer audit is positive, add one concise paragraph in Section 4.
- [ ] If mixed/negative, convert it into a boundary: HDMM exposes evidence better, but answer synthesis remains model-limited.

Acceptance for 8/10:

- The manuscript distinguishes retrieval, answer-bearing context, and generated-answer quality with no overclaim.

Acceptance for 9/10:

- Fixed answer-generation evaluation confirms that evidence exposure translates into answer quality.

## P2: Mechanism Proof, Not Just Performance

Reviewer attack: "HDMM wins, but the value/retention/geometry story may be post-hoc."

Engineering tasks:

- [x] Keep N=100 mechanism table as the clean controlled ablation.
- [x] Add N=500 robustness for overall lift without promoting contradictory mechanism rows.
- [x] Add five-seed stability for the exact headline setting.
- [ ] Add a "mechanism audit pack" that joins value score distributions, retained-memory age distributions, and retrieved-hop paths for representative wins/losses.
- [ ] Add per-question disagreement cases: PPR wins, H2-proxy wins, HDMM wins.
- [x] Add strict-NV per-question stability audit to show gains are broad rather
  than driven by a few outliers.

Scientist/writing tasks:

- [ ] Write a short "why HDMM wins" paragraph grounded in observed memory retention and graph traversal behavior.
- [ ] Do not claim hyperbolic representation learning; keep geometry as closed-form retrieval scoring.
- [ ] Present revision as a safety extension, not part of the central performance mechanism.

Acceptance for 8/10:

- A reviewer can identify which component contributes which observed behavior.

Acceptance for 9/10:

- The method section and ablations feel causally linked: value decides what survives, retention decides temporal salience, graph geometry decides retrieval paths.

## P3: Baseline Breadth Without Unfair Overclaim

Reviewer attack: "You chose baselines that make you look good."

Engineering tasks:

- [x] Include Mem0 fair memory-family row.
- [x] Include MemoryOS as architecture-boundary appendix evidence.
- [x] Include PropRAG MuSiQue boundary where graph-RAG is native and stronger.
- [ ] Add a concise baseline-protocol table: what each baseline is designed for, what input it receives, and why it is main/appendix/boundary.
- [ ] Verify citation metadata and benchmark claims against original papers before final submission.

Scientist/writing tasks:

- [ ] Turn baseline breadth into honesty: "HDMM is not universal SOTA; it is strongest where value-governed long-term memory matters."
- [ ] Keep PropRAG as a reviewer-disarming boundary, not as a threat to hide.

Acceptance for 8/10:

- Baseline choice reads principled rather than defensive.

Acceptance for 9/10:

- Reviewers see the paper as unusually transparent about where HDMM is and is not the right tool.

## P4: Reproducibility and Artifact Trust

Reviewer attack: "The experimental package is complex and hard to verify."

Engineering tasks:

- [ ] Write one command-level reproduction README for every headline table.
- [ ] Freeze exact JSON paths, commands, suffixes, and seed settings.
- [ ] Add a local-light audit command that checks tables against JSON without running heavy models.
- [x] Keep all heavy embedding/model runs remote; never run them on the local Cursor machine.
- [~] Add checksum or file-size checks for strict-NV artifacts after sync.

Scientist/writing tasks:

- [~] Add a short reproducibility paragraph: same-runner protocol, fixed cached OpenIE, frozen query set, and transparent external anchors.
- [x] Make appendix evidence boundary table the canonical map from claim to artifact.

Acceptance for 8/10:

- A reviewer can trace every number in main tables to a JSON file and command.

Acceptance for 9/10:

- The package feels camera-ready, not just review-ready.

## P5: Writing and Theory Upgrade

Reviewer attack: "Interesting engineering, but the research contribution is not crisp enough."

Scientist tasks:

- [ ] Rewrite the core contribution in one sentence: HDMM is a value-governed dynamic memory policy that optimizes what to retain and how to retrieve it under long-term agent memory pressure.
- [ ] Make the three axes visually and textually parallel: value, time, geometry.
- [ ] State the negative revision result as intellectual honesty: conflict revision is promising but not yet statistically supported.
- [ ] Tighten the abstract and conclusion after strict-NV status is final.
- [ ] Ensure every limitation is paired with what evidence does and does not support.

Acceptance for 8/10:

- The paper is easy to summarize and hard to misread.

Acceptance for 9/10:

- The reviewer remembers the thesis after one read: "value-governed memory beats naive graph retrieval when long-term agent memory must preserve useful evidence over time."

## Execution Order

1. Keep watchdog running and monitor `2wikimultihopqa` and `hotpotqa` strict-NV rows.
2. After each strict-NV JSON appears, run `gate-deltas`, sync result, and update evidence docs.
3. Update `paper/main.tex` only with completed results, not active runs.
4. Recompile review/full PDFs after manuscript edits.
5. Write Mock Round 11 after strict-NV status is stable.
6. Start generated-answer audit only after API/model access is stable enough to avoid polluted outputs.

## Morning Acceptance Checklist

- [x] `data/official_bench/musique/eval_gamma1.0_sq0.6_n1000_NV-Embed-v2_full_musique.json` synced locally or logged with remote path.
- [x] `2wikimultihopqa` strict-NV build/eval status recorded.
- [x] `hotpotqa` strict-NV build/eval status recorded.
- [x] `reviewer_dashboard.md` updated from V14 to V15 status.
- [x] `attack_list.md` K23 updated with MuSiQue strict-NV closure.
- [x] `traceability_round_1.md` updated with exact MuSiQue result.
- [x] `paper/main.tex` no longer says strict NV is entirely absent.
- [x] `main_review.pdf` and `main.pdf` recompiled after edits.

## Current Overnight Handoff

- MuSiQue strict `NV-Embed-v2` is completed, synced locally, and integrated as dataset-level strict-NV closure.
- Watchdog released `2wikimultihopqa hotpotqa` only after MuSiQue passed `gate-deltas`.
- Last confirmed 2Wiki status: passage embedding completed; phrase embedding was running at about `9,500/25,834`, with no OOM or permission error.
- Last two SSH monitor attempts timed out at the connection layer. Treat this as a network/SSH monitoring issue unless the next successful login shows the watchdog or `run_all_bench.sh` stopped.
- HotpotQA should remain queued behind 2Wiki until the current `run_all_bench.sh` advances.

