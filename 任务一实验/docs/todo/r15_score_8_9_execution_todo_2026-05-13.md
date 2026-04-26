# R15 Score 8-9 Execution TODO

Date: 2026-05-13
Goal: move from "strong 4+ candidate" to an internal 8-9/10 paper by converting overnight strict-NV evidence into reviewer-hard claims, then adding only experiments that pass a pilot gate.

## Lessons From Last Night

- Do not treat a hardware issue as a scientific blocker until the low-memory / offload / remote path has been exhausted.
- Do not launch all heavy rows blindly. Use a gate: smoke -> one representative full row -> gate-deltas -> release remaining rows.
- Do not write running experiments as results. Use dataset-level statuses until JSON exists.
- Do not let failed API/model outputs contaminate evidence. A failed answer-generation cache must be deleted or explicitly quarantined.
- Do not overclaim even when results are strong. Strict-NV same-runner success closes weak-embedder concerns, but published HippoRAG2 cells remain external anchors.

## Reviewer TODO For 8-9/10

### P0: K23 Fair Comparison Hardening

Reviewer question: "Is the improvement real under a strong HippoRAG2-class embedder?"

Status:

- [x] strict `NV-Embed-v2` full trio completed.
- [x] `gate-deltas` passed on MuSiQue, 2WikiMultihopQA, HotpotQA.
- [x] secondary paired-bootstrap audit passed: 24/24 cells have positive 95% CI.

Next engineering:

- [ ] Add a local table-verification script that checks paper strict-NV table values against the three JSONs.
- [x] Add a local table-verification script that checks paper strict-NV table values against the three JSONs.
- [ ] Add file-size/checksum records for the three strict-NV JSONs and logs.

Next science writing:

- [ ] Add a compact strict-NV appendix table with R@2/R@5/R@10 for PPR/H2/HDMM.
- [~] Add a compact strict-NV appendix table with R@2/R@5/R@10 for PPR/H2/HDMM.
- [ ] Add one sentence in the main experiment text: the weakest strict-NV bootstrap cell is still positive.
- [ ] Keep published HippoRAG2 cells as external anchors.

Gate for promotion:

- Promote to main narrative only if table-verifier passes and LaTeX stays within page budget.

### P1: Downstream Answer Quality

Reviewer question: "Retrieval improves, but does answer generation improve?"

Pilot first:

- [x] Use only 20 LongMemEval questions first.
- [x] Freeze retrieved contexts from PPR/H2/HDMM.
- [x] Use one fixed answer model and deterministic decoding.
- [x] Add parser guard: missing/invalid response is `insufficient`, not zero-score silently.
- [x] Acceptance to full run passed: pilot20 gives HDMM F1 `0.121` vs PPR `0.039` and H2 `0.038`; EM remains `0.000`, so this is scoped F1 evidence.

Full run only if pilot passes:

- [x] Run N=100 with the same prompt/model/parser.
- [x] Save raw generations, parsed answers, score JSON, and markdown summary.
- [x] Add sanitized scoring after removing model-emitted `<think>` blocks while preserving raw generations.
- [x] N=100 result is positive but scoped: sanitized EM/F1 is HDMM `0.130/0.208` vs PPR `0.030/0.060` and H2 `0.060/0.093`; insufficient rate drops to `0.540` vs `0.770/0.730`.
- [x] Write it as transfer evidence, not as a benchmark-native generation leaderboard claim.

### P2: Mechanism Case Audit

Reviewer question: "Why does HDMM work rather than just winning numerically?"

Pilot first:

- [x] Sample 10 strict-NV questions where HDMM beats H2 and 5 where H2 beats HDMM.
- [x] For each, extract question, answer, gold count, PPR/H2/HDMM recall@5, and whether the gain comes from earlier hit or additional hit.
- [x] Acceptance to full case audit passed: `k23_nv_mechanism_case_audit_2026-05-13.md` samples 12 HDMM wins and 6 H2 boundary cases, with 12/12 sampled HDMM wins interpretable.

Full run only if pilot passes:

- [ ] Expand to 30 wins / 15 losses across the trio.
- [ ] Write a qualitative mechanism table: "value retention", "graph bridge", "temporal salience", "failure mode".
- [ ] Use this as scientific explanation, not as statistical evidence.

### P3: Baseline Boundary Table

Reviewer question: "Did you cherry-pick baselines?"

Engineering:

- [x] Create a baseline-protocol table with columns: baseline, native task, input allowed, main/appendix/boundary role, reason.
- [x] Include PPR, H2-proxy, Mem0, MemoryOS, PropRAG, bge-m3, strict NV.
- [x] Add `docs/rebuttal/musique/strong_baseline_protocol_matrix_2026-05-13.md`.
- [x] Add `experiments/audit/strong_baseline_table_verifier.py`.
- [x] Verify MiniLM, bge-m3, strict-NV, PropRAG, Mem0, and MemoryOS numbers against local JSON artifacts.

Science writing:

- [ ] Frame HDMM as strongest for value-governed long-term memory and robust under strict same-runner multi-hop retrieval, not universal SOTA.

### P4: Reproducibility Pack

Reviewer question: "Can I trust these numbers?"

Engineering:

- [x] Write `docs/rebuttal/musique/k23_nv_reproduction_commands_2026-05-13.md`.
- [x] Include exact commands for MuSiQue, 2Wiki, Hotpot build/eval/gate.
- [x] Include JSON paths, suffixes, environment variables, and remote-only warning.
- [x] Add local non-heavy verification command.
- [x] Add size/SHA256 records for strict-NV JSON/log/secondary-audit/mechanism-audit artifacts.

### P5: Theory Upgrade

Reviewer question: "What is the paper's actual thesis?"

Science writing:

- [x] Tighten core thesis: value decides what survives, time decides what remains salient, geometry decides which retained evidence is reachable.
- [x] Make negative revision result a strength: conflict revision is a safety extension, not the performance mechanism.
- [x] Align abstract, introduction, conclusion, and limitations with this thesis.
- [x] Add `reviews/mock_reviews/mock_round_11_v16_score9_readiness.md` and
  `reviews/mock_reviews/mock_round_12_v17_final_package_review.md`; latest
  internal estimate is about `9.0/10`, with remaining work limited to human
  visual QA and upload-format checks rather than missing core experiments.

## Immediate 10-Minute Actions Completed

- [x] Inspected strict-NV per-question JSON schema.
- [x] Added `experiments/audit/strict_nv_trio_secondary_audit.py`.
- [x] Ran lightweight pilot audit with no model/API/GPU calls.
- [x] Confirmed 24/24 strict-NV bootstrap cells have positive 95% CI.
- [x] Wrote `docs/rebuttal/musique/k23_nv_trio_secondary_audit_2026-05-13.md`.
- [x] Updated `paper/main.tex` to mention positive strict-NV bootstrap support.
- [x] Added `experiments/audit/strict_nv_table_verifier.py`.
- [x] Verified strict-NV table values match JSON aggregates.
- [x] Updated stale K23 writer/parity packets from "camera-ready NV commitment" to "strict-NV trio completed; published cells remain external anchors".
- [x] Wrote strong baseline protocol matrix to prevent strawman/cherry-pick attacks.
- [x] Added and ran a strong-baseline verifier: MiniLM, bge-m3, strict NV, PropRAG, Mem0, and MemoryOS all match local JSON artifacts.
- [x] Added `experiments/audit/strict_nv_mechanism_case_audit.py` and wrote `docs/rebuttal/musique/k23_nv_mechanism_case_audit_2026-05-13.md`.
- [x] Wrote `docs/rebuttal/musique/k23_nv_reproduction_commands_2026-05-13.md` with remote-only warning, gate commands, local verifiers, and checksums.
- [x] Added `experiments/audit/longmemeval_downstream_answer_sanitizer.py`.
- [x] Ran fixed-generator downstream answer audit at N=100 and added scoped result to `paper/main.tex`.

## Next Decision

Next, verify build/lints after the P5 manuscript updates. If clean, the remaining 9-point work is final presentation quality: figures, captions, and one last cold scope-drift pass rather than more heavy experiments.

