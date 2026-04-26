# Mock Review Round 10: V14 Active-NV And Answerability Update

Date: 2026-05-12
Manuscript: `paper/main.tex`

## Summary Verdict

V14 is a real improvement over V13 because it removes a reviewer-irritating
excuse: strict `NV-Embed-v2` is no longer described as simply blocked. The
paper now says what is true: a low-memory multi-GPU/offload path has passed an
engineering smoke, the full MuSiQue run is active, and no faithful HippoRAG2
claim is made before gate-checked JSON exists.

The new answer-bearing context audit also helps. It does not prove downstream
answer-generation quality, but it answers a stricter reviewer question than
Recall alone: do the retrieved snippets actually expose the gold answer string?
HDMM improves that rate from 0.180/0.190 for PPR/H2-proxy to 0.290.

## Scores

| Criterion | Round 9 | Round 10 | Reason |
|---|---:|---:|---|
| Soundness | 3.88 | 3.95 | Stale blocker language is removed; answerability is scoped carefully. |
| Meaningful Comparison | 3.58 | 3.70 | Strict NV is now actively running instead of excused; still no final JSON. |
| Reproducibility | 4.10 | 4.18 | New audit script/result and cleanup of polluted answer-eval output improve evidence hygiene. |
| Substance | 3.86 | 4.00 | LongMemEval evidence now includes stability, task split, ranking metrics, and answer-bearing context. |
| Overall | 3.94 | 4.04 | Low accept if the reviewer trusts the scoped comparison story; stronger 4+ needs strict NV result closure. |

## Remaining Reviewer Attacks

- Strict `NV-Embed-v2` final result is still pending. The active run improves
  credibility but cannot be counted as a completed fair reproduction.
- The answerability audit is string-presence based. It should be presented as
  support for answer-bearing context, not as generated-answer F1/EM.
- Revision remains a weak contribution and should stay demoted.

## Next Score Lever

Finish the full MuSiQue strict-NV run and immediately gate-check the JSON. If it
passes, extend to 2WikiMultihopQA and HotpotQA under the same low-memory path.
If it fails scientifically, update the claim boundary rather than hiding it.
