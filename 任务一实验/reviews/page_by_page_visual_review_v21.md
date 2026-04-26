# Page-by-Page Visual Review V21

Date: 2026-05-17

Scope: `paper/main_review.pdf` after Figure 1 insertion and cached
theory-prediction audit integration.

Rendered pages:

- `reviews/page_images_v21_stable95/page_01.png` ... `page_10.png`

## Result

- `main_review.pdf`: 10 pages.
- Conclusion begins and ends on page 8.
- Page 9 starts with Limitations; References begin later on page 9.
- References continue to page 10.
- Tables 1--3 remain in the main experiment section; no table drift to appendix.
- No visual evidence of page-limit overflow in the review-only packet.

## Page Notes

1. Page 1: abstract and introduction are dense but readable. The title block still
   shows the official ACL anonymous review header; this is expected because the
   official ACLPUB style file was not modified.
2. Page 2: Figure 1 appears at the top of the left column and improves first-pass
   orientation. The active V21 figure is now an in-source one-column TikZ/vector
   diagram, replacing the smaller raster candidate. It is less decorative than a
   hand-drawn Illustrator figure but more camera-ready at reviewer zoom.
3. Pages 3--5: related work and method formulas are legible. The method spine is
   now clear: value score, scalar retention, geometry-aware retrieval, and
   provisional revision.
4. Pages 6--8: experiment tables remain in the correct section. Table 3 is small
   but readable enough for review; the theory-prediction audit appears on page 8
   without pushing any conclusion text past the content boundary.
5. Pages 9--10: limitations and references are formatted normally.

## Stable-95 Judgment

The review-only packet is format-stable. A full-width Figure 1 trial pushed the
conclusion to page 9 and was rejected. The current TikZ figure preserves the page
boundary and removes the raster small-text blocker; optional human Illustrator
polish can still improve aesthetics before upload.

