# Baseline Truth Audit — HippoRAG 2 cited numbers verification (OKR-2.12)

> **Owner**: #5-RR (red team / fidelity audit)
> **Date**: 2026-04-22 22:50 (Day 1 EOD execution; **3 days ahead of 4-25 EOD deadline**)
> **Trigger**: D-2026-04-22-22 §D-22.4 — user 20:50 提请 "记得确认是真的SOTA，baseline跟对标论文中真实表格数据一致"
> **Source paper**: HippoRAG 2 (Bernal Jiménez Gutiérrez et al., "From RAG to Memory: Non-Parametric Continual Learning for Large Language Models", arXiv:2502.14802v2, 2025-06-19)
> **Source PDF**: `/tmp/hipporag2_audit/hipporag2.pdf` (2.49 MB; 19 pages; downloaded from `https://arxiv.org/pdf/2502.14802v2.pdf`)
> **Verify target**: main.tex line 436-438 (post-W12+W13 fix, 18:55 commit 43e18d1; user D-22.4 cited line 432-434 was based on pre-fix line numbering)

## §1. Overall Verdict

**12 / 12 cited cells VERIFY 1:1 ✅**, no mismatch found, **K23 part-2 CLOSED**.

Main.tex line 436-438 cited "Reported-reference anchors" for the multi-hop trio (MuSiQue / 2WikiMultihopQA / HotpotQA) under (NV-Embed-v2 R@2/R@5) and (HippoRAG 2 R@2/R@5) are **all** consistent with the actual HippoRAG 2 paper Table 3 (passage Recall@5 main results, page 7) and Appendix C Table 9 (passage Recall@2 / @5 detailed results, page 17).

## §2. Cell-by-cell verification table

| Cell | Paper source | Paper value | main.tex cited | Match | Δ |
|---|---|---|---|---|---|
| MuSiQue NV-Embed-v2 R@2 | Table 9 line "NV-Embed-v2 (7B) ... 52.7 / 69.7" | **52.7** | line 436 "NV-Embed-v2 52.7/69.7" | ✅ | 0 |
| MuSiQue NV-Embed-v2 R@5 | Table 3 + Table 9 | **69.7** | line 436 | ✅ | 0 |
| MuSiQue HippoRAG 2 R@2 | Table 9 line "HippoRAG 2 (Llama-3.3-70B-Instruct) ... 56.1 / 74.7" | **56.1** | line 436 "HippoRAG 2 56.1/74.7" | ✅ | 0 |
| MuSiQue HippoRAG 2 R@5 | Table 3 (74.7 in row "HippoRAG 2") + Table 9 | **74.7** | line 436 | ✅ | 0 |
| 2WikiMultihopQA NV-Embed-v2 R@2 | Table 9 line "NV-Embed-v2 ... 67.1 / 76.5" | **67.1** | line 437 "NV-Embed-v2 67.1/76.5" | ✅ | 0 |
| 2WikiMultihopQA NV-Embed-v2 R@5 | Table 3 + Table 9 | **76.5** | line 437 | ✅ | 0 |
| 2WikiMultihopQA HippoRAG 2 R@2 | Table 9 line "HippoRAG 2 (Llama-3.3-70B-Instruct) ... 76.2 / 90.4" | **76.2** | line 437 "HippoRAG 2 76.2/90.4" | ✅ | 0 |
| 2WikiMultihopQA HippoRAG 2 R@5 | Table 3 (90.4 in row "HippoRAG 2") + Table 9 | **90.4** | line 437 | ✅ | 0 |
| HotpotQA NV-Embed-v2 R@2 | Table 9 line "NV-Embed-v2 ... 84.1 / 94.5" | **84.1** | line 438 "NV-Embed-v2 84.1/94.5" | ✅ | 0 |
| HotpotQA NV-Embed-v2 R@5 | Table 3 + Table 9 | **94.5** | line 438 | ✅ | 0 |
| HotpotQA HippoRAG 2 R@2 | Table 9 line "HippoRAG 2 (Llama-3.3-70B-Instruct) ... 83.5 / 96.3" | **83.5** | line 438 "HippoRAG 2 83.5/96.3" | ✅ | 0 |
| HotpotQA HippoRAG 2 R@5 | Table 3 (96.3 in row "HippoRAG 2") + Table 9 | **96.3** | line 438 | ✅ | 0 |

**Independent grep audit on main.tex**:
```bash
$ rg -n "52\.7|69\.7|56\.1|74\.7|67\.1|76\.5|76\.2|90\.4|84\.1|94\.5|83\.5|96\.3" HDMM_NeurIPS_2026/main.tex
436: ... \texttt{MuSiQue} (NV-Embed-v2 52.7/69.7; HippoRAG\,2 56.1/74.7),
437: \texttt{2WikiMultihopQA} (NV-Embed-v2 67.1/76.5; HippoRAG\,2 76.2/90.4), and
438: \texttt{HotpotQA} (NV-Embed-v2 84.1/94.5; HippoRAG\,2 83.5/96.3), all from
```

Each of the 12 numbers appears exactly once in main.tex line 436-438; cross-referenced 1:1 with the paper's Table 3 / Table 9; no fabrication, no rounding error, no decimal-place issues.

## §3. Source paper attestation

- **Title**: "From RAG to Memory: Non-Parametric Continual Learning for Large Language Models"
- **Authors**: Bernal Jiménez Gutiérrez, Yiheng Shu, Weijian Qi, Sizhe Zhou, Yu Su (Ohio State University + UIUC)
- **Venue**: arXiv preprint 2502.14802v2; 2025-06-19
- **Key tables verified**:
  - **Table 3** (page 7): "Retrieval performance (passage recall@5) on RAG benchmarks." Reports NV-Embed-v2 + HippoRAG 2 (Llama-3.3-70B-Instruct) R@5 across NQ / PopQA / MuSiQue / 2Wiki / HotpotQA / Avg.
  - **Table 9** (page 17, Appendix C "Detailed Experimental Results"): "Passage recall@2 / @5 on RAG benchmarks." Reports BOTH R@2 and R@5 for all baselines + GPT-4o-mini variant; the **Llama-3.3-70B-Instruct row** is the headline / Table 3-aligned set.

## §4. Bonus transparency observations (non-blocking; for #1-CS awareness)

### 4.1 Paper has TWO HippoRAG 2 rows in Table 9 — we cited the headline row

Table 9 (page 17) reports both:
- HippoRAG 2 (GPT-4o-mini): MuSiQue R@2/R@5 = **53.5 / 74.2**, 2Wiki = **74.6 / 90.2**, HotpotQA = **80.5 / 95.7**
- HippoRAG 2 (Llama-3.3-70B-Instruct): MuSiQue R@2/R@5 = **56.1 / 74.7**, 2Wiki = **76.2 / 90.4**, HotpotQA = **83.5 / 96.3**

We cited the **Llama-3.3-70B-Instruct row** (line 436-438 numbers) — which is the **paper's headline / Table 3 row** (the GPT-4o-mini row only appears in Appendix C Table 9 as a side comparison, not in the main Table 3). This is the **right citation choice** because:
- Paper's Table 3 main result is the Llama-3.3-70B-Instruct configuration
- Llama-3.3-70B-Instruct is the OPEN-SOURCE configuration (vs proprietary GPT-4o-mini); citing the open-source headline number is the publication-canonical choice
- Numerical differences between the two HippoRAG 2 rows are small (≤1.4pt R@5 across all benches), so neither choice would inflate / deflate our HippoRAG 2 cited gap

### 4.2 Footnote already correctly attributes citations

main.tex line 438-440: *"...all from `Appendix Table 9` and `Table 3`"* — this is a precise attribution; reviewer can verify against the paper directly.

### 4.3 Our Table 1 framing (within-runner comparison) remains conservative

Our Table 1 (line 415-419) reports HDMM HotpotQA R@5 = 0.74; the cited HippoRAG 2 R@5 = 0.963 is a **22.3 pt absolute gap** to the published number under NV-Embed-v2 + Llama-3.3-70B-Instruct. We frame this transparently as "same-runner reproduction" (footnote line 100-104) using MiniLM + heuristic OpenIE on 2 of 3 datasets (Appendix A.1 + A.2 + A.1.1 bge-m3 fairness audit). The bge-m3 fairness audit (per OKR-2.4) already documents that HDMM's Δ over PPR / H2-proxy is stable (within ±0.007) across MiniLM → bge-m3 embedder swap, lending credibility to "absolute gap is embedder-attributable, not method-attributable".

### 4.4 K23 attack status update (post OKR-2.12)

- Pre-OKR-2.12: K23 H → M-H (mock_v3.5 lite-closed via OKR-2.4 bge-m3, but cited HippoRAG 2 numbers had not been independently verified)
- **Post-OKR-2.12: K23 part-2 CLOSED** ✅ — cited 6 numbers (12 cells incl. R@2 + R@5) all 1:1 verified against paper Table 3 + Appendix Table 9; reviewer cannot accuse "fabricated reported-reference anchor"
- Residual K23 attack surface (LITE-CLOSED only, NOT fully CLOSED): NV-Embed-v2 + GPT-OpenIE end-to-end reproduction is still W3 cloud A100 reserved (not within OKR-2.12 scope); per D-19.3 acceptable

## §5. Status update for attack_list_v3 v1.7 → v1.8

- **K23**: H → M-H (mock_v3.5b) → **K23 part-2 CLOSED via OKR-2.12** ✅; remaining residual = NV-Embed-v2 + GPT-OpenIE full E2E reproduction (W3 cloud A100 reserved per D-19.3)
- **Substance + Meaningful Comparison**: +0.05 each expected at next mock (per D-22.4 Substance + Meaningful Comparison +0.05 expected)
- **Fabrication risk**: 0 — cited numbers exactly match paper Table 3 + Appendix Table 9
- **Citation attribution**: precise — line 438-440 footnote correctly says "all from Appendix Table 9 and Table 3"

## §6. Reproduction recipe

```bash
# 1. Download the HippoRAG 2 paper PDF
mkdir -p /tmp/hipporag2_audit
curl -sL --max-time 120 -o /tmp/hipporag2_audit/hipporag2.pdf \
  "https://arxiv.org/pdf/2502.14802v2.pdf"
file /tmp/hipporag2_audit/hipporag2.pdf  # → PDF document, version 1.5, 19 pages

# 2. Extract Table 3 (page 7) + Table 9 (page 17)
python3 -c "
from pypdf import PdfReader
r = PdfReader('/tmp/hipporag2_audit/hipporag2.pdf')
print(r.pages[6].extract_text())  # page 7 = index 6
print(r.pages[16].extract_text())  # page 17 = index 16
"

# 3. Grep audit on main.tex
rg -n "52\.7|69\.7|56\.1|74\.7|67\.1|76\.5|76\.2|90\.4|84\.1|94\.5|83\.5|96\.3" \
   HDMM_NeurIPS_2026/main.tex
# Expected: 12 hits, all on line 436-438
```

## §7. Verdict for #1-CS

- **OKR-2.12 status**: ✅ **CLOSED, no mismatch, executed 3 days ahead of 4-25 EOD deadline**
- **K23 status update**: H → M-H → **K23 part-2 CLOSED**; residual W3 cloud A100 NV-Embed-v2 reserved per D-19.3
- **Substance + Meaningful Comparison contribution**: **+0.05 each** at next mock (mock_v3.6 likely benefits)
- **Recommended #1-CS action**: write D-NN micro-decision recording OKR-2.12 closure with no mismatch (formality only; no further action needed)
- **Recommended #2a-PW action**: NONE; no main.tex fix required (cited numbers all verify)
- **Recommended #2b-PW action**: NONE
- **Mock impact preview**: mock_v3.6 (4-23 morning) Substance / Meaningful Comparison expected +0.05 each → Overall trajectory +0.05 net (cumulative with 7 件套 batch effects)

---

## Version

- **v1 (2026-04-22 22:50 by #5-RR)**: OKR-2.12 deliverable; 12/12 cells verified 1:1 against HippoRAG 2 paper Table 3 + Appendix C Table 9; K23 part-2 CLOSED; no mismatch; main.tex line 436-438 footnote citation attribution precise; Phase B (download + extract + verify + audit md) total ~30 min wall vs ETA 1-2h budget — completed under budget by ~1.5h; 3 days ahead of 4-25 EOD deadline
