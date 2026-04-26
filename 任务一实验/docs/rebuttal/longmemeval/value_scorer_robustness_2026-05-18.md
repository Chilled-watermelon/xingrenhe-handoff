# Value-scorer Robustness Audit

## Claim Scope

The contribution should be stated as using a memory-state value field inside retention and retrieval, not as proposing or tuning a specific judge. The scorer is an annotation channel; the mechanism consumes its ordering.

## Ordering Agreement

| scorer pair | Spearman rho | top-10% overlap |
|---|---:|---:|
| NPMI/axiom vs GPT-5.4-medium | 0.098 | 0.095 |
| NPMI/axiom vs Gemini-3-Pro | 0.109 | 0.095 |
| NPMI/axiom vs Sonnet-4.6 | 0.046 | 0.095 |
| GPT-5.4-medium vs Gemini-3-Pro | 0.701 | 0.568 |
| GPT-5.4-medium vs Sonnet-4.6 | 0.855 | 0.743 |
| Gemini-3-Pro vs Sonnet-4.6 | 0.711 | 0.622 |

## Headline Sensitivity

| value field | Amygdala R@4 | PPR R@4 | delta | result |
|---|---:|---:|---:|---|
| NPMI/axiom | 0.163 | 0.135 | +0.027 | frozen NPMI artifact |
| GPT-5.4-medium | n/a | n/a | n/a | snapshot only |
| Gemini-3-Pro | 0.344 | 0.135 | +0.209 | Gemini value-field artifact |
| Sonnet-4.6 | 0.358 | 0.135 | +0.222 | Sonnet value-field artifact |

## Manuscript Use

- Main text: call the value scorer a memory-state annotation channel.
- Appendix: cite this audit as compact evidence that the mechanism is not tied to one single judge.
- JSON: `data/ablation/value_scorer_robustness_2026-05-18.json`
