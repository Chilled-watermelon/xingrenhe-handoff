# Citation Audit

Date: 2026-05-11
Target bibliography: `paper/references.bib`

## Status

This is a submission-risk audit, not a claim that all references are final. The bibliography compiles, but several entries remain unsafe for final EMNLP submission.

## Verified Enough For Current Draft

| Key | Status | Note |
|---|---|---|
| `memgpt` | verified-basic | arXiv URL present |
| `memorybank` | verified-basic | arXiv/AAAI metadata present |
| `mem0` | verified-basic | arXiv URL present |
| `hipporag` | verified-basic | arXiv URL present |
| `hipporag2` | verified-basic | arXiv URL present |
| `longmemeval` | verified-basic | arXiv URL and ICLR metadata present |
| `locomo` | verified-basic | arXiv/ACL metadata present |
| `musique` | verified-basic | ACL Anthology URL present |
| `twowiki` | verified-basic | ACL Anthology URL present |
| `hotpotqa` | verified-basic | ACL Anthology URL present |
| `nickel2017poincare` | verified-basic | canonical NeurIPS reference |
| `ganea2018hyperbolic` | verified-basic | canonical NeurIPS reference |

## Must Fix Before Final Submission

| Key | Problem | Required Action |
|---|---|---|
| `memoryos` | `author={Anonymous}` and local PDF note | replace with real authors/venue or remove citation |
| `proprag` | `author={Anonymous}` and local PDF note | replace with real authors/venue or remove citation |
| `regraphrag` | `author={Anonymous}` and local PDF note | replace with real authors/venue or remove citation |
| `lampqa` | arXiv ID/year/venue may be future-dated relative to EMNLP 2026 submission | verify title, date, and venue before final |
| `graphrag` | BibTeX uses `@inproceedings` with `journal` field, causing warning | convert to `@article` or add proper venue |

## Policy For New References

- Do not add K50/K52 external literature citations to the final bibliography until authors, titles, venue/arXiv IDs, and URLs are independently verified.
- Do not cite local PDF filenames in final submission metadata.
- Any unsupported reference should be removed rather than left as `Anonymous`.
