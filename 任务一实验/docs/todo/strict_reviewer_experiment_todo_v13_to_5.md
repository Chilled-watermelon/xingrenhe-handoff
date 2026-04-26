# Strict Reviewer Experiment TODO: V13 -> 5/5

Date: 2026-05-12

Current strict score: about 3.9--4.0/5, not 5/5. The paper needs stronger experiments, not only claim hygiene. Heavy jobs must run remotely; local Cursor machine must not run embedding/model-heavy experiments.

## P0: Strict HippoRAG2-stack fairness

- [~] Run `nvidia/NV-Embed-v2` + cached GPT-OpenIE same-runner trio on MuSiQue, 2WikiMultihopQA, HotpotQA.
- Acceptance: HDMM positive vs PPR and H2-proxy at R@2/R@5/R@10 on all three, or a scientifically meaningful failure that changes claims.
- Current status: multi-GPU/CPU-offload path is viable. MuSiQue strict
  `nvidia/NV-Embed-v2` full-corpus run completed and passed `gate-deltas`:
  HDMM beats PPR/H2-proxy at R@2/R@4/R@5/R@10, with R@5
  `0.5052` vs `0.2115`/`0.3944`. The watchdog then released the next rows
  exactly as intended; `2wikimultihopqa` is currently building under
  `_NV-Embed-v2_overnight`, while `hotpotqa` remains queued behind it.

## P1: Downstream answer-quality transfer

- [~] Run full LongMemEval downstream answer audit: fixed answer model, compare PPR vs H2-proxy vs HDMM contexts.
- Acceptance: HDMM improves F1/EM or reduces insufficient rate; if not, report as boundary and revise claims.
- Current status: fixed LLM answer generation is blocked by API quota, and the failed 0-score cache/output was removed. An API-free answer-bearing context audit is complete: HDMM top4 contains the gold answer string in 0.290 of questions vs PPR 0.180 and H2-proxy 0.190 (`docs/rebuttal/longmemeval/answerability_audit_v13_n100.md`). Use this as supporting answerability evidence, not as a generated-answer metric.

## P2: Dynamic revision benchmark

- [x] Build or reuse contradiction/update slice where revision should fire.
- [x] Evaluate no-revision vs cosine revision vs NLI revision.
- Acceptance: revision improves update-sensitive questions; otherwise keep revision as future work and remove visual prominence.
- Current status: closed as honest negative/boundary evidence. The 15-cell cosine
  sweep does not pass p<0.05 (best cell p=0.066), and the NLI cross-encoder
  replacement is also null. The manuscript already demotes revision as a
  provisional safety mechanism rather than a headline contributor.

## P3: Memory-family baseline breadth

- [x] Add at least one more fair memory-system baseline or stronger Mem0/MemoryOS protocol where applicable.
- [x] Do not promote unfair architecture-mismatch wins to main table.
- Acceptance: HDMM ties/beats strong memory baseline under fair protocol, or clearly maps boundary.
- Current status: closed. Mem0 infer=True is included as the fair memory-family
  row and is essentially tied at R@4; HDMM significantly beats Mem0 vector-only.
  MemoryOS is included only as an architecture-boundary appendix check because
  its hierarchical summarization loses atomic particle IDs under LongMemEval.

## P4: Scale/seed robustness

- [x] Extend LongMemEval from N=100/N=500 robustness to either larger/fresh split or more seeds for the exact headline setting.
- Acceptance: CIs remain positive and main mechanism conclusions remain stable.
- Current status: closed for the overall lift. N=500 confirms HDMM-vs-PPR
  robustness with tight positive CIs, and the exact headline setting has a
  five-seed rerun at n=80 with mean delta R@4 +0.224 and 95% CI
  [+0.207,+0.237]. N=500 mechanism rows remain scoped as a coarse-snapshot
  caveat rather than replacing the main N=100 mechanism table.
