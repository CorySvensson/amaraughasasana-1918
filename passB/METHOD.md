# Pass B method record

- Start: 2026-11-24 17:42 UTC
- Input: source/scan.pdf only (no other edition, e-text, translation or web page opened; passA/ not opened).
- Tools: tools/render.sh (150/100 dpi overview), pdftoppm -r 300 full pages, tools/strips_b.sh (cuts 300-dpi pages into overlapping horizontal strips for reading), pdftoppm -r 400 crops for doubtful letters (kept in passB/crops/), ImageMagick montage for page-finding contact sheets. Tesseract was not used.
