# LaMP-QA Benchmark Result

## Purpose

Record the first usable extension beyond the three multi-hop public benchmarks.

This note answers one narrow question:

`Can LaMP-QA provide an additional HDMM evidence block right now?`

## Data Artifacts

- `data/lamp_qa_sc_100k_arena.txt`
- `data/lamp_qa_sc_100k_qa.json`
- `data/lamp_qa_sc_100k_manifest.json`
- `data/lamp_qa_sc_100k_snapshot.json`
- `data/lamp_qa_sc_100k_report_ppr_fixed06.json`
- `data/lamp_qa_sc_100k_report_hipporag2proxy_fixed06.json`

## Construction Summary

Current setting:

- dataset: `alireza7/LaMP-QA`
- config: `Society_and_Culture`
- split: `train`
- questions: `100`
- selected words: `74,317`
- support paragraphs: `183`
- noise paragraphs: `495`

Support extraction policy:

- use `rubric_aspects.evidence` as the supervision anchor
- map it first to `profile` text or `narrative` chunk
- if mapping fails, fall back to the full `narrative`

## Retrieval Results

### Against `HippoRAG2 PPR`

- `Base R@2 = 0.212`
- `Base R@4 = 0.252`
- `HDMM R@2 = 0.324`
- `HDMM R@4 = 0.484`
- `Delta R@2 = +0.112`
- `Delta R@4 = +0.232`

### Against `HippoRAG2 proxy`

- `Base R@2 = 0.250`
- `Base R@4 = 0.257`
- `HDMM R@2 = 0.324`
- `HDMM R@4 = 0.484`
- `Delta R@2 = +0.073`
- `Delta R@4 = +0.227`

## Immediate Interpretation

This is a strong positive signal.

In particular:

- HDMM again beats the flat `PPR` baseline by a large margin.
- HDMM also remains clearly above the stronger `HippoRAG2 proxy`.
- The `Recall@4` gap is especially large, which is consistent with the HDMM story that richer memory state helps retrieve broader supporting evidence.

## Important Caveat

This benchmark is **not yet a final main-table benchmark** in the same sense as the public multi-hop trio.

Reason:

- the current `LaMP-QA` arena is our retrieval-style adaptation
- support paragraphs are inferred from `rubric evidence` alignment, not provided as an official retrieval benchmark format
- one warning already appeared: at least one question had `no GT particles found`

Therefore the right label is:

- `strong extension signal`

not:

- `final reviewer-proof benchmark`

## Usefulness For The Paper

This result is still valuable because it changes the paper state from:

- `only graph-retrieval evidence is strong`

to:

- `there is now at least one additional memory/personalized-style extension result showing the same direction`

That is strategically useful for the abstract and introduction.

## Current Label

Recommended label for this benchmark:

- `extension benchmark`
- `appendix or secondary main-text evidence`

## Decision

`LaMP-QA` is now worth keeping in the project evidence pool.

But for a truly reviewer-hardened memory benchmark closure, we still need one of:

- a cleaner `LongMemEval` path
- a cleaner `LoCoMo` path
- or a stronger official-format adaptation audit for `LaMP-QA`
