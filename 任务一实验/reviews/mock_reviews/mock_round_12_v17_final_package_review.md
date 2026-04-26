# Mock Round 12 — V17 Final Package Review

Date: 2026-05-13

Reviewer stance: cold EMNLP reviewer plus meta-reviewer sanity check, reading the V16 staged package and updated workspace indexes.

## Overall Score

Estimated overall: **4.70 / 5**, approximately **9.0 / 10** internal readiness.

Decision tendency: **accept / strong accept boundary**. The paper now has a coherent evidence chain, strong-baseline coverage, scoped downstream transfer, and reproducibility assets. The remaining risks are presentation and upload logistics rather than missing science.

## Why This Reaches The 9-Point Bar

### 1. The Thesis Is Memorable

The paper now repeats one simple mechanism sentence across the abstract, introduction, and conclusion: value decides what survives, time decides what remains salient, and geometry decides what is reachable. This makes the method readable as a unified memory principle rather than a collection of knobs.

### 2. The Baselines Are No Longer Strawmen

The comparison story now includes MiniLM same-runner rows, bge-m3 stronger-embedder rows, strict `NV-Embed-v2` full-trio stress test rows, PropRAG's MuSiQue advantage, Mem0, and MemoryOS. This makes the claim boundary credible: HDMM is not advertised as universal graph-RAG SOTA; it is strongest for value-governed long-term memory retrieval and remains robust under strong same-runner multi-hop stress tests.

### 3. Retrieval Gains Transfer Downstream

The fixed-generator `LongMemEval` audit addresses the reviewer concern that recall gains may not matter for answers. Under frozen top-4 contexts and sanitized scoring, HDMM improves EM/F1 and reduces insufficient answers. The paper scopes this correctly as transfer evidence, not a generation leaderboard claim.

### 4. Negative Results Improve Trust

Revision is demoted to a provisional safety extension. PropRAG's MuSiQue advantage and LoCoMo value-estimator negative transfer are preserved as boundaries. This makes the evidence package feel audited rather than cherry-picked.

### 5. Reproducibility Is Above Submission Norm

The package includes command-level strict-NV reproduction instructions, checksums, table verifiers, mechanism-case audit, answer sanitizer, traceability map, and clean build logs. A reviewer does not need to trust narrative alone.

## Remaining Non-Scientific Risks

1. **Figure insertion is still pending.** The prompt package is V16-ready, but generated figures should still receive visual QA before inclusion.
2. **Portal packaging must be checked at upload time.** The review-only PDF is 10 pages; the full appendix PDF is 21 pages with content ending on page 8.
3. **Do not overstate strict NV.** Keep the language as same-runner stress test with published HippoRAG2 cells as external anchors.

## Final Verdict

For internal gating, this package can now be treated as **9.0/10-ready before human visual QA**. The next step is not another heavy experiment; it is final figure generation/inspection, then one upload-format check.

