# Strong Baseline Protocol Matrix

Date: 2026-05-13

Purpose: prevent the "strawman baseline" attack by making each baseline's strength, protocol role, and allowed claim explicit.

## Reviewer Principle

A baseline is strong enough only if one of the following is true:

1. It is run in the exact same runner as HDMM, so the comparison isolates the retrieval policy.
2. It is a stronger-embedder stress test that removes weak-embedder concerns.
3. It is a native-domain SOTA/boundary baseline that may beat HDMM and therefore prevents cherry-picking.
4. It is an external reported anchor whose numbers are not mixed into same-runner claims.

## Matrix

| Baseline / anchor | Strength role | Protocol | Current status | Allowed claim | Not allowed |
|---|---|---|---|---|---|
| PPR | canonical graph retrieval baseline | same graph, same embedder, same OpenIE, same questions | complete across MiniLM, bge-m3, strict NV | HDMM beats PPR under same-runner conditions | calling PPR a SOTA memory system |
| H2-proxy | HippoRAG2-style retrieval-policy proxy | PPR + dense query similarity in same runner | complete across MiniLM, bge-m3, strict NV | HDMM beats a HippoRAG2-style proxy under same runner | calling this a full HippoRAG2 reproduction |
| bge-m3 trio | stronger dense-retriever stress test | `BAAI/bge-m3`, cached GPT-OpenIE, same runner | complete; gate passed on MuSiQue/2Wiki/Hotpot | gains are not MiniLM weak-embedder artifacts | replacing strict NV with bge-m3 as if identical |
| strict NV trio | strongest same-runner embedder stress test | `nvidia/NV-Embed-v2`, cached GPT-OpenIE, low-memory offload, same runner | complete; gate passed on all three; bootstrap 24/24 cells positive | closes weak-embedder/strawman concern for same-runner retrieval | claiming exact published HippoRAG2 system reproduction |
| published HippoRAG2 cells | external reference anchor | reported from HippoRAG2 paper Table 3 / Appendix Table 9 | audited against original paper | transparent upper/reference anchor | direct head-to-head with local cells |
| PropRAG | native graph-RAG boundary | PropRAG retrieval path on MuSiQue | complete; PropRAG R@5 exceeds HDMM bge-m3 on MuSiQue | graph-RAG systems remain stronger in native multi-hop QA settings | hiding this result or claiming universal HDMM SOTA |
| Mem0 infer=True | memory-family strong baseline | identical LongMemEval postgt snapshot, LLM fact extraction | complete; roughly tied with HDMM | HDMM matches strong memory baseline while being interpretable and cheaper at retrieval | claiming a large win over Mem0 infer=True |
| MemoryOS | architecture-boundary baseline | same LongMemEval atomic recall mapping | complete; boundary result | hierarchical OS-style memory is not optimized for particle-ID recall | general MemoryOS defeat claim |

## Strongest Current Defense Against Strawman Attack

- We do not rely on MiniLM-only numbers.
- We do not hide PropRAG's native-domain strength.
- We do not conflate H2-proxy with full HippoRAG2.
- We have bge-m3 and strict `NV-Embed-v2` same-runner retests.
- We keep published HippoRAG2 cells as external anchors.

## Next Most Valuable Work

### 1. Baseline Table Verifier

- Extend `experiments/audit/strict_nv_table_verifier.py` into a broader table verifier for MiniLM, bge-m3, strict NV, PropRAG, Mem0, and MemoryOS.
- Acceptance: every number in the main/appendix baseline tables maps to one JSON path and key.

### 2. Answer-Generation Pilot

- Run only 20 LongMemEval questions first.
- Freeze contexts from PPR / H2 / HDMM.
- Use one deterministic answer model and parser.
- Acceptance to full N=100: HDMM improves answer F1/EM or reduces insufficient answers; otherwise write a boundary.

### 3. Mechanism Case Audit

- Sample strict-NV per-question wins/losses.
- Label whether gains come from first-hit rank, additional gold hit, or broader top-k coverage.
- Acceptance to full qualitative table: at least 6/10 HDMM wins have interpretable mechanism labels.

### 4. Mock Round 11

- Re-score only after the baseline matrix, strict-NV bootstrap evidence, and current V15 wording are compiled.
- Expected score direction: K23 should no longer cap Meaningful Comparison; remaining caps are downstream answer quality and mechanism clarity.

