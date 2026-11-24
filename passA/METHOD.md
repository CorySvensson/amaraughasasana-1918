# Pass A method log

- Start: 2026-11-24 17:29 UTC
- Input: `source/scan.pdf` only (SHA-256 in `source/SHA256.txt`). No other edition, e-text, translation or web page opened.
- Tools: `tools/render.sh` (pdftoppm, grayscale PNG; overview at 100 dpi, reading at 300 dpi), ImageMagick for margin-trim and horizontal strips of each page (scratch, git-ignored under `passA/pages/`), `pdftoppm -r 400 -x -y -W -H` for close crops of small or doubtful letters (kept in `passA/crops/`), `tools/add_record.py` to write `passA/text.json`. Tesseract was not needed and not used; pages were located by viewing contact sheets of rendered pages.
- Reading: every letter read by eye from the page images.

## Extent located

- scan p. 46: series half-title (English); p. 47: English title page of KSTS XX; p. 48: imprint (all rights reserved); p. 49 blank; p. 50: Sanskrit title page; p. 51 blank; p. 52: editor's benedictory verses; p. 53 blank; pp. 54-55: editor's Sanskrit preface (printed pp. 1-2 of the front matter); pp. 56-68: the text, printed pp. 1-13; p. 68 also carries the closing colophon and editor's closing verses; pp. 69-71 blank; p. 72 is the English series half-title introducing the next bound volume (outside scope).

## Conventions adopted

- Scope of "root text": the Sanskrit title page's identifying lines (series name, volume number, title, attribution) are recorded as one heading record; the editorial imprint lines on that page, the editor's benedictory verses (p. 52), the editor's preface (pp. 54-55) and the editor's closing verses after the colophon (p. 68) are not transcribed (they are editorial matter, not the work); a note records each omission.
- The text has no printed verse numbers. A unit is: a verse ending in a double daṇḍa; a prose run ending in a double daṇḍa, or a single-daṇḍa sentence printed as a separate line/paragraph; a bold heading line (the "... kathyate" section heads) is a heading record.
- Verse half-lines and lines of one unit are joined with a single space; a printed line-end hyphen is kept as '-' joined directly to the next line's first letter.
- One space before every daṇḍa that follows a word (normalising the variable print spacing).
- Running heads and page numbers are not part of the units; the printed page number is recorded in `printed_page`.
- Footnotes: no footnote apparatus was found on any page of the text (pp. 56-68). The only editorial insertions are square-bracketed readings printed inline (units 25 and 74), kept as printed.

## Decision log
- p. 56: the invocation line opens with a stylised om sign followed by a raised dot; recorded as ॐ plus space (the dot treated as a separator mark, noted).
- p. 60 onward: after a rule the text switches to large-type prose with single daṇḍas and dash-separated lists. Prose units are cut at each single daṇḍa (one sentence or list-group per record), as already done for the single-daṇḍa line at unit 6; a printed comma inside a sentence does not cut. Dashes are transcribed as an en-dash-like '–' only where printed; spacing around the dash follows the print (usually none before 'इति').
- In this type ब has an inner diagonal stroke and व none; each ब/व was decided on that basis.
- Square brackets printed in the text (units 25 and 74) are kept as printed; they appear to be editorial insertions or alternatives.
- Quotation marks printed around a cited verse (unit 85) and around 'दशमद्वारम्' (unit 95) are kept.
- Printer's signature mark (२ at the foot of p. 64) and running heads are not transcribed.
- Unit 86 is a vernacular (non-Sanskrit) couplet set between rules; transcribed letter by letter, with doubtful letters listed, since sense cannot guide the reading.
- Unit 102 is one very long comma-linked prose sentence running from printed p. 11 to p. 13; it was briefly written as a partial record and then completed in place (same n) once its closing double daṇḍa on p. 13 had been read, so that it stays one unit.
- No [?] marks were needed in the Devanagari itself: every doubtful letter received a best reading in the text, with the alternative recorded in that record's "uncertain" list.

## What went wrong

- First margin-trim attempt (plain fuzz trim) kept the scan border, so strips were too wide; replaced with an erode-then-threshold trim. No transcription was affected.
- A first crop helper call for p. 67 (line सदोद्द्योतः) landed one line too high and was re-cut; only the second crop is kept.
- A draft of unit 102 briefly carried two unjustified notes (a speculative 'sic' on लिङ्गः and a muddled ब/व note); both were removed after the crop was checked (the print clearly has वालाग्र with व).

## Totals

- Pages opened: scan pp. 44-74 at overview resolution; pp. 47-68 at 300 dpi; text pp. 56-68 read strip by strip (4 strips per page); 32 close crops at 400 dpi kept in `passA/crops/`.
- Units: 103 (heading 12, verse 46, prose 44, colophon 1). Printed verse numbers: none (the text is unnumbered).
- Doubtful readings listed in "uncertain": 25 entries; [?] marks in text: 0; 'sic' notes: 7 (units 7, 22, 55, 62, 74, 82, 102).
- End: 2026-11-24 (UTC), at the final commit of this file.
