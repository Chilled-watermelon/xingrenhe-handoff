# Figure 2 Prompt — Failure Regime and Mechanism Flow

## Purpose

Create a compact EMNLP/NeurIPS-style scientific figure for the main paper. This
figure should explain the core failure regime and the Amygdala mechanism in one
glance, not decorate the paper.

## English Prompt

You are a senior scientific figure designer for a top-tier NLP conference paper
(EMNLP / NeurIPS / ACL style). Create a clean, publication-ready flat vector
diagram in the style of Adobe Illustrator, draw.io, or polished TikZ.

Paper context:
The method is Amygdala, a value-governed geodesic memory retriever for long-term
LLM agents. The key claim is narrow: similarity-only or raw graph retrieval can
miss a high-value memory because a semantically nearby distractor is stale,
low-value, or disconnected from the user's current memory state. Amygdala fixes
this by separating three roles: value controls what survives, time controls what
remains salient, and geometry controls what is reachable.

Figure goal:
Show the failure regime and mechanism flow, not the whole architecture.

Layout:
Horizontal 3-panel figure, single-column readable.

Panel A title: "Similarity / PPR can miss value"
- Draw a query card on the left.
- Show two candidate memory cards on the right:
  1. "stale similar distractor" close to the query, colored gray/orange, marked with a small warning icon.
  2. "needed high-value support" slightly farther away, colored blue/teal, marked as missed by dense/PPR.
- Use a thin red dashed arrow from query to the wrong distractor labeled "semantic match".
- Use a faint dashed missed arrow toward the needed support labeled "missed support".

Panel B title: "Memory state update"
- Show three stacked gates or sliders:
  "value m" -> "retention r(t)" -> "availability state".
- Use short labels only:
  "valuable facts survive"
  "stale facts drift"
  "state changes reachability"
- Make it clear value is not a final additive feature; it changes the memory state before ranking.

Panel C title: "Geodesic rank recovers support"
- Show a simple bounded disk or clean curved space, not a black hole or 3D surface.
- Place query, distractor, and support points.
- Support should have a short blue geodesic path to query; distractor should have a longer orange path.
- Add a final rank list with "#1 high-value support" and "#2 stale distractor".

Style requirements:
- Clean white background.
- Flat vector style, no photorealism, no 3D rendering.
- Use a restrained academic palette: deep blue, teal, slate gray, muted orange, light red for warnings.
- Use consistent line weights and rounded rectangles.
- Text must be minimal and large enough for a two-column paper.
- No tiny paragraphs, no fake citations, no fake formulas, no fake numeric results.
- No biological amygdala, no brain, no eye, no neuron, no black hole, no planet, no anatomy.
- Avoid generic AI poster aesthetics.

Output:
One high-resolution 16:9 scientific diagram suitable for cropping into a paper
figure. No title outside the diagram. No watermark.
