# Figure 3 Prompt — Evidence Boundary Map

## Purpose

Create a compact main-paper figure that makes the evidence chain auditable:
which result is the core claim, which results are diagnostics, and which results
define the boundary of the method.

## English Prompt

You are a senior scientific figure designer for a top-tier NLP conference paper
(EMNLP / ACL / NeurIPS style). Create a polished flat vector evidence map for a
research paper. The figure must look like a rigorous scientific summary, not a
marketing poster.

Paper context:
Amygdala is a value-governed geodesic memory retriever for long-term LLM agents.
The paper deliberately scopes its main claim. The core evidence is LongMemEval
(postgt), where value, time-aware retention, and geodesic retrieval are ablated.
LaMP-QA is a second-source slice diagnostic. Public multi-hop and LoCoMo are
transfer or retrieval-fidelity checks. Mem0 is a boundary comparison: Amygdala is
statistically tied overall, stronger on multi-session / temporal slices, while
Mem0 is stronger on knowledge updates.

Figure goal:
Show that the paper is not overclaiming. Make reviewers immediately understand:
"core claim", "supporting diagnostics", "boundary evidence", and "not claimed".

Layout:
One central vertical claim spine with three rings or tiers around it.

Center:
- A compact node labeled "Amygdala claim"
- Under it: "value -> retention -> geodesic reachability"

Tier 1, strongest evidence, colored dark blue:
- "LongMemEval (postgt)"
- "R@2 / R@4 gains"
- "module ablations"
- "PPR-miss recovery traces"

Tier 2, supporting diagnostics, colored teal:
- "LaMP-QA slice audit"
- "scorer robustness"
- "multi-hop retrieval fidelity"
- "LoCoMo extension check"

Tier 3, boundary evidence, colored muted orange/gray:
- "Mem0 boundary"
- "not a replacement claim"
- "revision = safety hook"
- "not a broad leaderboard claim"

Add a small legend:
- Core claim
- Diagnostic support
- Boundary / limitation

Style requirements:
- Clean white background, flat vector, publication-grade.
- Use concise labels only, no full paragraphs.
- Use arrows and grouping boxes, but avoid clutter.
- Do not invent numeric values.
- Do not include fake citations or fake benchmarks.
- No biological imagery, no brain, no eye, no black hole, no 3D hyperbolic surface.
- Should fit in a single-column or 0.8-column width in an ACL-style paper.

Output:
One high-resolution scientific diagram, 16:9 or 4:3, with crisp typography and
no watermark.
