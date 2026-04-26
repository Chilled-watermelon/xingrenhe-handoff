# Mock Round 14 — Chief Reviewer Global Readiness Review

Date: 2026-05-16

Reviewer stance: strict EMNLP senior area-chair / chief-reviewer perspective,
looking at the whole project rather than one subsystem.

## Overall Score

Estimated overall: **4.30--4.50 / 5**.

Decision tendency: **accept-leaning weak accept / low accept**, not yet a clean
strong accept. The paper is now scientifically defensible, evidence-heavy, and
much less vulnerable to obvious comparison attacks than earlier versions. The
remaining weakness is not another large experiment; it is first-impression
communication, especially Figure 1 and final visual packaging.

## What Is Now Strong

### 1. Meaningful comparison is no longer the main blocker

The manuscript now has a much stronger comparison story than a typical borderline
memory/RAG paper: MiniLM/OpenIE same-runner rows, bge-m3 trio, strict NV-Embed-v2
same-runner trio, PropRAG boundary, Mem0, MemoryOS, and fixed-generator transfer.
The strict NV result is especially important because it closes the weak-embedder
attack without falsely treating published HippoRAG2 cells as locally reproduced
cells.

### 2. The method now has a coherent spine

The paper defines a memory state
`z_i = (x_i, e_i, t_i, c_i, m_i, v_i, r_i(tau))`, then gives value scoring,
time-aware retention, retention-weighted transition construction, PPR diffusion,
geodesic ranking, a conservative PPR reduction, and Algorithm 1. This is now a
recognizable method paper rather than a loose stack of heuristics.

### 3. The strongest claim is scoped correctly

The central claim is no longer "universal graph-RAG SOTA." It is: value-governed
long-term memory retrieval has strong mechanism evidence on LongMemEval
postgt, remains robust under same-runner multi-hop stress tests, and transfers
under a fixed answer model. That scope is defensible.

### 4. Negative and boundary evidence improves trust

PropRAG's MuSiQue advantage is retained, MemoryOS is framed as an
architecture-boundary check, revision is demoted, loose-GT is reported as a
diagnostic protocol delta, and same-runner caveats are repeated. This is the
right posture for EMNLP reviewers.

## Remaining Acceptance Risks

### 1. Figure 1 is the largest unresolved first-impression risk

The current PDF is text-heavy on page 1 and has no final architecture figure
inserted. Generated drafts so far either looked too AI-generated or introduced
bad visual semantics such as an eye-like salience gate. A weak figure would hurt
more than no figure. The correct path is to wait for a stronger image model or
manual redraw, using the V22 HippoRAG-style prompt.

### 2. The theory is coherent but not deeply predictive

The mathematical treatment is now clean, but it does not prove downstream answer
correctness or multi-hop reasoning guarantees. That is acceptable if the paper is
read as an empirical method paper. It becomes a liability only if the prose
overstates the theory.

### 3. Same-runner wording must remain conservative

The strict NV-Embed-v2 run is a strong same-runner stress test. It is not a
cell-by-cell reproduction of every HippoRAG2 implementation detail. The paper
currently handles this correctly; any future caption, figure, or abstract edit
must preserve that distinction.

### 4. Upload logistics are not yet checked

The build is clean and page boundaries are acceptable, but actual ARR / EMNLP
portal settings, intended venue, supplementary packaging, and final anonymity
checks still require human confirmation before submission.

## Today’s Required Work

1. Keep Figure 1 paused unless a visually strong candidate appears.
2. Maintain conservative wording after any figure/caption change.
3. If a figure is inserted, immediately re-render page images and verify page 8
   still contains Conclusion.
4. Prepare upload logistics and final human-check checklist.
5. Do not run heavy local experiments or add new claims.

## Score Interpretation

The paper is already above the "interesting but under-supported" zone. A reviewer
who values careful evidence and scope control can justify acceptance. A reviewer
who demands either a stronger theory guarantee or a cleaner first-page system
figure may still hold it to weak accept / borderline. The fastest remaining lift
is visual communication, not additional experiments.

