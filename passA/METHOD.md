# Pass A method log

- Start: 2026-11-24 17:29 UTC
- Input: `source/scan.pdf` only (SHA-256 in `source/SHA256.txt`). No other edition, e-text, translation or web page opened.
- Tools: `tools/render.sh` (pdftoppm, grayscale PNG; overview at 100 dpi, reading at 300 dpi), ImageMagick for margin-trim and horizontal strips of each page (scratch, git-ignored under `passA/pages/`), `pdftoppm -r 400 -x -y -W -H` for close crops of small or doubtful letters (kept in `passA/crops/`), `tools/add_record.py` to write `passA/text.json`. Tesseract was not needed and not used; pages were located by viewing contact sheets of rendered pages.
- Reading: every letter read by eye from the page images.

## Extent located

- scan p. 46: series half-title (English); p. 47: English title page of KSTS XX; p. 48: imprint (all rights reserved); p. 49 blank; p. 50: Sanskrit title page; p. 51 blank; p. 52: editor's benedictory verses; p. 53 blank; pp. 54-55: editor's Sanskrit preface (printed pp. 1-2 of the front matter); pp. 56-68: the text, printed pp. 1-13; p. 68 also carries the closing colophon and editor's closing verses; pp. 69-72 blank/series pages; p. 73 begins KSTS XXIV.

## Conventions adopted

- Scope of "root text": the Sanskrit title page's identifying lines (series name, volume number, title, attribution) are recorded as one heading record; the editorial imprint lines on that page, the editor's benedictory verses (p. 52), the editor's preface (pp. 54-55) and the editor's closing verses after the colophon (p. 68) are not transcribed (they are editorial matter, not the work); a note records each omission.
- The text has no printed verse numbers. A unit is: a verse ending in a double daṇḍa; a prose run ending in a double daṇḍa, or a single-daṇḍa sentence printed as a separate line/paragraph; a bold heading line (the "... kathyate" section heads) is a heading record.
- Verse half-lines and lines of one unit are joined with a single space; a printed line-end hyphen is kept as '-' joined directly to the next line's first letter.
- One space before every daṇḍa that follows a word (normalising the variable print spacing).
- Running heads and page numbers are not part of the units; the printed page number is recorded in `printed_page`.
- Footnotes: none of the root-text pages carry a footnote apparatus except where noted in a record.

## Decision log
- p. 56: the invocation line opens with a stylised om sign followed by a raised dot; recorded as ॐ plus space (the dot treated as a separator mark, noted).
- p. 60 onward: after a rule the text switches to large-type prose with single daṇḍas and dash-separated lists. Prose units are cut at each single daṇḍa (one sentence or list-group per record), as already done for the single-daṇḍa line at unit 6; a printed comma inside a sentence does not cut. Dashes are transcribed as an en-dash-like '–' only where printed; spacing around the dash follows the print (usually none before 'इति').
- In this type ब has an inner diagonal stroke and व none; each ब/व was decided on that basis.
