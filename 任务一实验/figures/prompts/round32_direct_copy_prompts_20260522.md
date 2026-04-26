# Round32 Direct-Copy Figure Prompts

Date: 2026-05-22

Use these prompts directly in the image model. Save all outputs with the visible
figure number and candidate index, for example:

- `图1_A.png`, `图1_B.png`, `图1_C.png`, `图1_D.png`
- `图2_A.png`, `图2_B.png`, `图2_C.png`
- `图3_A.png`, `图3_B.png`, `图3_C.png`, `图3_D.png`
- `图4_A.png`, `图4_B.png`, `图4_C.png`

Recommended draw count:

- Figure 1: 4 candidates
- Figure 2: 3 candidates
- Figure 3: 4 candidates
- Figure 4: 3 candidates

Do not assume later candidates are better. Every candidate must be judged by
paper-size readability and claim fit.

---

## Figure 1 Prompt: Architecture

Copy from here:

```text
Create one candidate version of Figure 1 for an EMNLP/ACL-style NLP research paper.

Act as a professional scientific illustrator and senior paper-figure designer for top-tier NLP conferences. Draw a rigorous method architecture diagram, not a marketing infographic. The visual style should be like a polished Illustrator/TikZ/draw.io figure in a top NLP conference paper: white background, flat vector, restrained colors, crisp typography, thin consistent lines, no decorative 3D effects.

Paper context:
Amygdala is a value-governed geodesic memory retriever for long-term LLM agents. The core idea is that similarity-only retrieval may pick a stale or low-value distractor, while the needed support memory is high-value, temporally displaced, or not the nearest dense neighbor. Amygdala gives each memory a dynamic state z_i = (x_i, e_i, t_i, m_i, r_i(t)); value m_i controls retention r_i(t), retention controls availability, and the final ranking uses only geodesic distance.

Required layout:
One horizontal 4-stage architecture figure, suitable for a two-column EMNLP paper.

Stage 1 title: "Query & seeds"
- Draw a query card q.
- Draw a small candidate pool with two cards:
  "stale distractor" in muted orange/gray
  "needed support" in teal/blue

Stage 2 title: "Memory state"
- Draw one clean state block labeled z_i.
- Inside show only: x_i, e_i, t_i, m_i, r_i(t).
- Do not add tiny explanatory text under every symbol.

Stage 3 title: "Value-gated retention"
- Draw a simple chain: m_i -> r_i(t) -> availability.
- Add only two micro-labels:
  "value slows drift"
  "state changes reachability"

Stage 4 title: "Geodesic rank"
- Draw a clean 2D bounded disk or curved map, not a 3D surface.
- Place q, support i, distractor j.
- Show a short blue path from q to i and a longer muted orange path from q to j.
- Add the only final formula:
  S_LME(q,i) = -d_geom(i,q)

Secondary lane:
- Add a very thin gray bottom lane:
  "PPR / graph diffusion: baseline + audit"
- The gray lane must be visually secondary and must not look like the headline method.
- Add a tiny dashed amber hook:
  "optional conflict revision"

Hard constraints:
- No global title outside the figure.
- No duplicated stage titles.
- No large footer band.
- No fake numbers or fake citations.
- No composite score formula.
- No brain, biological amygdala, eye, robot, planet, black hole, 3D hyperbolic surface, or stock-art icons.
- Keep visible text sparse and readable at paper size.

Output:
One high-resolution flat vector diagram. No watermark.
```

---

## Figure 2 Prompt: Failure Regime

Copy from here:

```text
Create one candidate version of Figure 2 for an EMNLP/ACL-style NLP research paper.

Act as a professional scientific illustrator and senior paper-figure designer for top-tier NLP conferences. Draw a compact scientific mechanism figure, not a poster. Use white background, flat vector style, restrained navy/teal/slate/muted-orange palette, thin consistent lines, and readable typography.

Paper context:
Amygdala fixes a value-decoupled retrieval failure. Similarity or PPR can retrieve a stale semantically similar distractor while missing the needed high-value support. Amygdala first updates memory state through value, retention, and availability, then ranks memories by geodesic reachability.

Required layout:
A horizontal 3-panel figure, readable in a two-column EMNLP paper.

Panel A title: "Similarity can miss value"
- Query q on the left.
- Two candidate memories on the right:
  "stale distractor" close to q, muted orange/gray.
  "needed support" slightly farther, teal/blue.
- Show a wrong dashed orange arrow from q to stale distractor labeled "nearest match".
- Show a faint missed blue arrow to needed support labeled "missed support".

Panel B title: "State update"
- Draw three simple stacked gates or a left-to-right mini-chain:
  m_i -> r_i(t) -> availability
- Add two micro-labels only:
  "valuable facts stay reachable"
  "stale facts drift"
- Make clear that value changes state before ranking; it is not an additive final score.

Panel C title: "Geodesic recovery"
- Draw a clean bounded disk or curved 2D map.
- Place q, support i, distractor j.
- Short blue geodesic path to support, longer orange path to distractor.
- Add a tiny rank list:
  #1 support
  #2 distractor

Hard constraints:
- No fake numeric values.
- No equations except labels already listed.
- No paragraphs.
- No 3D art, no biological amygdala, no brain, no eye, no robot, no black hole.
- Increase label font size; avoid tiny text.
- Keep panel borders light and unobtrusive.

Output:
One high-resolution flat vector diagram. No watermark.
```

---

## Figure 3 Prompt: Evidence Boundary Map

Copy from here:

```text
Create one candidate version of Figure 3 for an EMNLP/ACL-style NLP research paper.

Act as a professional scientific illustrator and senior paper-figure designer for top-tier NLP conferences. Draw a compact evidence-boundary map. The figure must look like a rigorous paper figure, not a marketing slide, not a dashboard, not a poster. Use white background, flat vector, crisp typography, restrained academic colors, and minimal text.

Paper context:
Amygdala is a value-governed geodesic memory retriever for long-term LLM agents. The paper deliberately scopes its claim. The core claim is supported by LongMemEval postgt. LaMP-QA, multi-hop, and LoCoMo are diagnostics. Mem0 and LoCoMo estimator behavior define boundaries. The paper does not claim broad leaderboard dominance.

Figure goal:
Make reviewers immediately see what is claimed, what is diagnostic support, and what is outside the claim.

Required layout:
A three-tier evidence map. No global title outside the figure.

Tier 1: strongest visual weight, dark navy.
Header: "Core claim"
Main card: "LongMemEval postgt"
Three micro-tags:
"R@2 / R@4"
"ablations"
"PPR-miss traces"

Tier 2: medium visual weight, teal.
Header: "Diagnostics"
Three cards:
"LaMP-QA slice"
"multi-hop fidelity"
"LoCoMo check"

Tier 3: muted visual weight, amber/gray.
Header: "Boundary"
Three cards:
"Mem0 tied overall"
"KU: Mem0 stronger"
"not broad leaderboard"

Connect tiers with thin braces or arrows:
Core claim -> Diagnostics -> Boundary.
The connection means scope control, not causal flow.

Hard constraints:
- No large top title like "Evidence Boundary Map".
- No bottom quote or slogan.
- No paragraphs.
- No fake numbers.
- No fake citations.
- No fake benchmarks.
- No decorative icons except simple dots, braces, arrows, or small tags.
- No brain, biological amygdala, eye, robot, planet, black hole, 3D shape, or stock art.
- Must be readable at single-column paper width.

Output:
One high-resolution flat vector diagram. No watermark.
```

---

## Figure 4 Prompt: No-Leakage Audit

Copy from here:

```text
Create one candidate version of Figure 4 for an EMNLP/ACL-style NLP research paper appendix.

Act as a professional scientific illustrator and senior paper-figure designer for top-tier NLP conferences. Draw a compact no-leakage audit schematic. It should look like a serious appendix figure in a research paper, not a product security graphic, not a marketing infographic, and not a poster.

Paper context:
Amygdala uses a one-time value snapshot. The value scorer sees only a bounded memory snippet and memory-only metadata. It never sees the test question, answer, gold support IDs, retrieved candidates, or metric feedback. The snapshot is reused by all retrieval runs. There is no retrieval-time LLM call after the snapshot is built.

Figure goal:
Make the allowed information path and blocked information path visually obvious at small appendix size.

Required layout:
Two-column audit schematic on a white background.

Left column header: "Allowed"
Allowed path:
memory snippet -> memory-only metadata -> one-time scorer -> value snapshot m_i -> reused for retrieval

Right column header: "Blocked"
Blocked cards:
test question
answer
gold IDs
retrieved candidates
metric feedback

Use thin red slashes or small stop marks on blocked cards. Do not use large warning icons.

Bottom micro-notes:
"No query/gold/metric access"
"No retrieval-time LLM call"

Style:
- Allowed side: navy/teal.
- Blocked side: muted red/gray.
- White background.
- Flat vector.
- Tight spacing.
- Small headers, not oversized.
- Readable labels.

Hard constraints:
- No shield icon, lock stock-art, brain, biological amygdala, eye, robot, or 3D art.
- No large bottom slogan.
- No fake numeric values except m_i.
- Do not make "Allowed" and "Blocked" huge.
- Keep it compact enough for appendix placement.

Output:
One high-resolution flat vector diagram. No watermark.
```
