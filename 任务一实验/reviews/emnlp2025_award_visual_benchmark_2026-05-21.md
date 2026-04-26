# EMNLP 2025 Award-Paper Visual Benchmark

Date: 2026-05-21

Purpose: quantify whether the current Amygdala submission is visually under-built
relative to EMNLP 2025 award and highlighted award-category papers.

## Sample

12 EMNLP 2025 award-category papers were counted from ACL Anthology PDFs:

- Best Paper: `Infini-gram mini`
- Outstanding: `LingGym`
- Outstanding: `Mind the Value-Action Gap`
- Outstanding: `DiscoSG`
- Outstanding: `Generative or Discriminative?`
- Outstanding: `Measuring Chain of Thought Faithfulness`
- Outstanding: `MiCRo`
- Outstanding: `Causal Interventions`
- Best Special Theme: `InterIDEAS`
- Best Resource: `Autoformalization in the Wild`
- Social Impact: `AccessEval`
- People's Choice: `Randomly Removing 50% of Dimensions`

Counting rule: extract PDF text with `pypdf`, count unique caption labels matching
`Figure N:` and `Table N:` before the first `References` page for main-text
counts, and across the full PDF for total counts. This is an approximate but
consistent visual-density audit.

## Result

| Scope | Avg. figures | Avg. tables | Avg. total visual units |
|---|---:|---:|---:|
| Main text before References | 4.08 | 3.92 | 8.00 |
| Full PDF including appendix | 11.83 | 10.50 | 22.33 |

Current Amygdala main text before this fix:

| Item | Count |
|---|---:|
| Figures | 1 |
| Tables | 3 |
| Algorithms | 1 |

Interpretation: tables are close to the low end of the award-paper range, but
figures are materially under target. The paper should aim for at least 3 main-text
figures and 4 main-text tables/algorithmic visual units if the 8-page content
boundary can be preserved.

## Target For Amygdala

Minimum target for the next visual pass:

- Keep Figure 1 as the architecture figure, already selected through Banana
  multi-candidate review.
- Add Figure 2: a failure-regime / mechanism-flow figure showing why similarity
  and raw PPR fail and how value-retention-geodesic availability fixes the case.
- Add Figure 3: an evidence-boundary map showing which evidence is core
  LongMemEval mechanism evidence, which is second-source diagnostic, and which is
  boundary evidence against Mem0.
- Optionally add Figure 4 only if page budget allows: value-scorer leakage-safety
  audit, emphasizing memory-only annotation and no query/gold/metric access.
- Keep the three main tables; if one more compact table fits, promote a short
  claim-to-evidence table from the appendix into the main text.

## Risk

Adding figures without compression will push the paper past the 8-page content
limit. Any added figure must replace text or be inserted as a compact half-column
figure. The strongest path is two compact AI-drawn figures plus compression of
paragraphs already duplicated in the appendix.
