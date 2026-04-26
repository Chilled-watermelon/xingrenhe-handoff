# Reference Verification and Submission Checklist, 2026-05-24

## Scope

This audit verifies the 38 entries in `paper/references.bib` for EMNLP/ARR
integrity readiness. The criterion is deliberately mechanical: each entry must
have at least one stable, checkable source such as ACL Anthology, arXiv,
OpenReview, JMLR, NeurIPS proceedings, DOI, or an institutional report page.

## Summary

- Entries checked: 38.
- Direct URL checks returning HTTP 200: 37.
- DOI-only / access-restricted but verifiable: 1 (`park2023generativeagents`;
  ACM DOI returned 403 to scripted access but the DOI is stable).
- Missing URLs: 0.
- High-risk paper-specific entries checked: `mem0`, `hipporag2`, `memoryos`,
  `proprag`, `regraphrag`, and `lampqa`.
- Hallucinated or unverifiable references found: none.

## Verification Table

| Key | Source Type | Status | URL |
|---|---|---:|---|
| `memgpt` | arXiv | 200 | https://arxiv.org/abs/2310.08560 |
| `memorybank` | arXiv | 200 | https://arxiv.org/abs/2305.10250 |
| `memoryos` | ACL Anthology | 200 | https://aclanthology.org/2025.emnlp-main.1318/ |
| `mem0` | arXiv | 200 | https://arxiv.org/abs/2504.19413 |
| `hipporag` | arXiv | 200 | https://arxiv.org/abs/2405.14831 |
| `hipporag2` | arXiv | 200 | https://arxiv.org/abs/2502.14802 |
| `proprag` | ACL Anthology | 200 | https://aclanthology.org/2025.emnlp-main.317/ |
| `regraphrag` | ACL Anthology | 200 | https://aclanthology.org/2025.findings-emnlp.290/ |
| `graphrag` | arXiv | 200 | https://arxiv.org/abs/2404.16130 |
| `karpukhin2020dpr` | ACL Anthology | 200 | https://aclanthology.org/2020.emnlp-main.550/ |
| `lewis2020rag` | arXiv | 200 | https://arxiv.org/abs/2005.11401 |
| `guu2020realm` | arXiv | 200 | https://arxiv.org/abs/2002.08909 |
| `izacard2021fid` | ACL Anthology | 200 | https://aclanthology.org/2021.eacl-main.74/ |
| `izacard2023atlas` | JMLR | 200 | https://www.jmlr.org/papers/v24/23-0037.html |
| `asai2024selfrag` | arXiv | 200 | https://arxiv.org/abs/2310.11511 |
| `khattab2020colbert` | arXiv | 200 | https://arxiv.org/abs/2004.12832 |
| `izacard2022contriever` | arXiv | 200 | https://arxiv.org/abs/2112.09118 |
| `khandelwal2020knnlm` | OpenReview | 200 | https://openreview.net/forum?id=HklBjCEKvH |
| `borgeaud2022retro` | arXiv | 200 | https://arxiv.org/abs/2112.04426 |
| `longmemeval` | arXiv | 200 | https://arxiv.org/abs/2410.10813 |
| `locomo` | arXiv | 200 | https://arxiv.org/abs/2402.17753 |
| `lampqa` | arXiv | 200 | https://arxiv.org/abs/2506.00137 |
| `musique` | ACL Anthology | 200 | https://aclanthology.org/2022.tacl-1.31/ |
| `twowiki` | ACL Anthology | 200 | https://aclanthology.org/2020.coling-main.580/ |
| `hotpotqa` | ACL Anthology | 200 | https://aclanthology.org/D18-1259/ |
| `lamp` | arXiv | 200 | https://arxiv.org/abs/2304.11406 |
| `park2023generativeagents` | DOI / ACM | DOI verifiable; scripted HTTP 403 | https://doi.org/10.1145/3586183.3606763 |
| `dai2019transformerxl` | ACL Anthology | 200 | https://aclanthology.org/P19-1285/ |
| `beltagy2020longformer` | arXiv | 200 | https://arxiv.org/abs/2004.05150 |
| `wu2022memorizing` | arXiv | 200 | https://arxiv.org/abs/2203.08913 |
| `graves2014ntm` | arXiv | 200 | https://arxiv.org/abs/1410.5401 |
| `liu2024lostmiddle` | ACL Anthology | 200 | https://aclanthology.org/2024.tacl-1.9/ |
| `pagerank` | Stanford InfoLab | 200 | http://ilpubs.stanford.edu:8090/422/ |
| `angeli2015openie` | ACL Anthology | 200 | https://aclanthology.org/P15-1034/ |
| `zheng2023llmjudge` | arXiv | 200 | https://arxiv.org/abs/2306.05685 |
| `nickel2017poincare` | NeurIPS proceedings | 200 | https://proceedings.neurips.cc/paper_files/paper/2017/hash/59dfa2df42d9e3d41f5b02bfc32229dd-Abstract.html |
| `ganea2018hyperbolic` | NeurIPS proceedings | 200 | https://proceedings.neurips.cc/paper/2018/hash/dbab2adc8f9d078009ee3fa810bea142-Abstract.html |
| `ragsurvey` | arXiv | 200 | https://arxiv.org/abs/2312.10997 |

## OpenReview / ARR Submission Checklist

- Title: `Amygdala: Value-Governed Geodesic Memory for Long-Term LLM Agents`.
- Abstract source: use the updated abstract in `paper/main.tex`.
- Venue intent: EMNLP 2026 via ARR cycle, with double-blind review enabled.
- Subject areas: long-term memory for LLM agents; retrieval-augmented generation;
  graph retrieval; evaluation and benchmarking.
- Author registration: all authors must be registered as reviewers by the ARR /
  EMNLP deadline if required.
- Anonymity: current PDF uses anonymous EMNLP banner; no author names or
  institutions visible in the rendered main PDF.
- Integrity: references are URL/DOI verifiable; generated figures are scientific
  schematics, not experimental images; main claims are scoped to LongMemEval
  postgt with diagnostics clearly labeled.
- Upload artifacts: final `main.pdf`, source zip, supplementary appendix/artifact
  references, and any required ethics / reproducibility / limitation fields.

## Residual Risk

The URL audit proves that citation targets are reachable, not that every venue
metadata field is maximally polished. Before final upload, re-run a bibliographic
style check against the exact EMNLP 2026 template and confirm whether accepted
2025 entries should be cited as ACL Anthology proceedings or arXiv preprints in
the final camera-ready style.
