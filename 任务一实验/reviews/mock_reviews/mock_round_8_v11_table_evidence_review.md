# Mock Review Round 8: V11 Table Evidence And Experiment Closure

Date: 2026-05-12
Manuscript: `paper/main.tex`
Review build: `paper/main_review.pdf`
Full build: `paper/main.pdf`

## Summary Verdict

This round reviews the manuscript after converting the current PDFs to page
images, visually inspecting the table pages, compressing overlong Table 2 notes,
and re-running lightweight evidence gates. The biggest practical improvement is
not a new scientific claim but evidence readability: Tables 1--3 now appear on
page 7 of both review-only and full builds, the memory-family table is readable,
and both LaTeX logs are clean of overfull boxes, undefined references, and
citation warnings.

The four high-impact experimental blocks are now in one of two acceptable
states: completed with artifacts and gates, or documented as a hard hardware
blocker. The paper has a much stronger evidence chain than the earlier draft,
especially on LongMemEval and the bge-m3 multi-hop trio. However, a strict
reviewer would still not call the current package a secure 4+ accept because
strict NV-Embed-v2 same-runner reproduction remains absent and the core novelty
is strongest on memory-family benchmarks rather than across all public
multi-hop QA settings.

## Four Experimental Tasks

| Task | Status | Evidence | Reviewer Impact |
|---|---|---|---|
| LongMemEval mechanism + robustness | Complete | main ablation, N=500 robustness, 5-seed audit, task split, MRR/nDCG | Strongest evidence block; supports the value-governed memory claim. |
| Multi-hop trio stronger embedder | Complete | bge-m3 MuSiQue / 2Wiki / Hotpot JSONs and `gate-deltas` pass | Defuses the weak-embedder artifact attack, but not strict HippoRAG2 reproduction. |
| Strict NV-Embed-v2 same-runner | Hard blocked | remote 24GB RTX 3090 smoke OOM after checkpoint download/loading | Honest blocker; must remain a limitation, not a claimed result. |
| Memory-family extensions | Complete but scoped | LoCoMo and LaMP-QA rows, LaMP-QA query-aware value mixing, Mem0 infer=True audit | Supports cross-benchmark applicability when framed as extension evidence, not leaderboard claims. |

## Gate Results

The following lightweight checks were rerun from existing artifacts and passed:

- `summarize_official_bench.py --gate-deltas --datasets musique,2wikimultihopqa,hotpotqa --eval-suffix _bge_m3 --require-embedder BAAI/bge-m3 --no-prefer-remote --markdown`
- `longmemeval_ndcg_mrr_audit.py --markdown`
- `longmemeval_task_split_audit.py --markdown`
- `audit_table_consistency.py`
- `postgt_consistency_verifier.py`

The ablation naming audit passes for all ten main ablation files and reports two
non-table smoke/summary files as naming exceptions; these are not sources for
paper tables.

## Scores

| Criterion | Round 7 | Round 8 | Reason |
|---|---:|---:|---|
| Soundness | 3.72 | 3.82 | Table readability and clean logs reduce presentation risk; claim boundaries remain disciplined. |
| Meaningful Comparison | 3.45 | 3.50 | bge-m3 trio is fully gate-checked, but strict NV-Embed-v2 remains absent. |
| Reproducibility | 3.98 | 4.05 | The artifact gates, table-image QA, and clean two-build packaging are now very strong. |
| Substance | 3.70 | 3.78 | RAR-style LongMemEval evidence is visible and multi-dataset bge-m3 evidence is integrated. |
| Overall | 3.72 | 3.86 | Strong weak-accept / borderline accept. A defensible 4+ would likely require either strict NV hardware, a stronger memory-family baseline, or a sharper narrative figure package. |

## Remaining Reviewer Attacks

- **Strict NV-Embed-v2 absence.** The blocker is honest, but a reviewer may still
  penalize the comparison because the official HippoRAG2 stack is not reproduced.
- **Task-fit boundary.** PropRAG remains stronger on MuSiQue, so the paper must
  keep the memory-family claim as the headline.
- **Value estimator taste risk.** The annotation-availability rule is defensible,
  but the reviewer must understand it quickly; Figure 3 should make this visual.
- **Revision remains provisional.** This is now disclosed cleanly and should not
  be drawn as a core positive mechanism.

## Decision

Do not claim that the paper has already crossed a reliable 4.0 bar. The V11
package is much closer and is publishable-looking in build quality, table
readability, and evidence hygiene, but the scientific ceiling is still limited by
the strict NV reproduction gap. The next score-improving step is a figure package
that makes the claim boundary and value-estimator rule instantly legible, unless
a larger GPU becomes available for the strict NV-Embed-v2 row.
