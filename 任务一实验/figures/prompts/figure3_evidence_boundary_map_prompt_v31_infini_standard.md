# Figure 3 Prompt V31 — Evidence Boundary Map, Infini-gram Standard

## Purpose

Redraw Figure 3 for the next image-generation round. This version follows the
EMNLP 2025 Best Paper figure discipline: compact, auditable, no poster title, no
quote, no paragraph text. It should be strong enough to either remain a polished
appendix figure or be promoted to the main text if page budget allows.

## English Prompt

You are a senior scientific figure designer for a top-tier NLP conference paper
(EMNLP / ACL / NeurIPS). Create a compact, publication-grade flat vector diagram
that maps the evidence boundary of a long-term memory retrieval paper.

The diagram must look like a rigorous paper figure, similar to a polished
Illustrator/TikZ systems diagram. It must not look like a marketing slide,
dashboard, poster, or conceptual art.

Paper context:
Amygdala is a value-governed geodesic memory retriever for long-term LLM agents.
The paper makes a narrow claim: value changes retention, retention changes
availability, and geodesic ranking recovers high-value support memories under a
scoped LongMemEval setting. Other benchmarks are diagnostics or boundaries, not
extra leaderboard claims.

Figure goal:
Make reviewers immediately see what is claimed, what supports the claim, and
what is outside the claim.

Required layout:
A clean three-tier evidence map on a white background. No global title outside
the diagram.

Tier 1, top or center, strongest visual weight:
- Label: "Core claim"
- One compact card: "LongMemEval postgt"
- Three micro-tags inside or under the card:
  "R@2 / R@4", "ablations", "PPR-miss traces"

Tier 2, middle ring or row, medium visual weight:
- Label: "Diagnostics"
- Three compact cards:
  "LaMP-QA slice"
  "multi-hop fidelity"
  "LoCoMo check"

Tier 3, bottom or outer boundary, muted visual weight:
- Label: "Boundary"
- Three compact cards:
  "Mem0: tied overall"
  "KU slice: Mem0 stronger"
  "not a broad leaderboard claim"

Connect the tiers with thin arrows or braces:
Core claim -> Diagnostics -> Boundary.
The arrows should imply scope control, not causal flow.

Style requirements:
- Flat vector, clean academic style, white background.
- Restrained colors: dark navy for core, teal for diagnostics, muted amber/gray
  for boundary.
- Very little text. No paragraphs. No bottom quotation sentence.
- Do not include any large global title such as "Evidence Boundary Map".
- Do not invent numbers beyond the labels listed above.
- No fake citations, no fake benchmark names, no icons of brains, eyes, robots,
  planets, black holes, or biological amygdala.
- Avoid decorative 3D, gradients, glow effects, or infographic stock-art style.
- Labels must be readable when inserted as a single-column ACL/EMNLP figure.

Hard constraints:
- Visible text should stay under 24 words excluding benchmark names.
- Each card should have at most one short phrase plus optional micro-tags.
- Use consistent line weights and spacing.
- Make the "Boundary" tier visually humble but clear.

Output:
One high-resolution scientific diagram, 16:9 or 4:3, crisp typography, no
watermark, no external title.
