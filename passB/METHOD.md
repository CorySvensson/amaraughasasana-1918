# Pass B method record

- Start: 2026-11-24 17:42 UTC
- End: 2026-11-24 (same session; final commit time is the end time in git)
- Input: source/scan.pdf only. No other edition, e-text, translation or web page was opened. Nothing in passA/ was opened, listed or diffed.
- Tools: tools/render.sh (100-dpi overview pages into passB/pages/), ImageMagick montage contact sheets to find the text, pdftoppm -r 300 full pages, tools/strips_b.sh (added in this pass: trims a 300-dpi page and cuts it into overlapping horizontal strips that were read one by one), tools/crop_b.sh (added: 400-dpi crops of doubtful places, saved to passB/crops/), plus a few 300-dpi crops cut directly from the trimmed page image. Tesseract was not used at all. Records were written with tools/add_record.py.

## Scope and layout
- Text located by viewing pages: scan p. 49 imprint (verso of the title), p. 50 Sanskrit title page, p. 51 blank, p. 52 editor's benedictory verses, p. 53 blank, pp. 54-55 editor's Sanskrit preface (printed page २ on p. 55, signed by the editor), pp. 56-68 the text (printed pages 1-13; first page unnumbered), p. 69 blank.
- Transcribed: title-page title and author line (p. 50), the invocation and headings at the head of p. 56, all verse and prose of pp. 56-68, the vernacular couplet on p. 64, inline bracketed readings ([ने] p. 58; [एभि-र्यदा मुक्तिः स] p. 63), the closing colophon on p. 68.
- Left out: running heads and page numbers (printed page numbers are recorded in printed_page); series/volume/editor/publisher lines of the title page; p. 49 imprint; p. 52 benedictory verses; pp. 54-55 editor's preface; the editor's three closing verses on p. 68 after the colophon (signed '(तिलकम्)') and the final line श्रीमदमरेशशिवार्पणं भूयात् ।; the gathering signature '२' at the foot of p. 64. No footnotes were seen on any text page.
- Layout: verses are in smaller indented type, unnumbered throughout (printed_number is null for every record). Prose sections (from p. 60 foot onward, and p. 56 statement) are in larger type, justified, with line-break hyphens. Bold headings of the form '... कथ्यते' introduce the sāraṇā verses on pp. 56-58.

## Conventions
- Line-break hyphens kept as '-' joined to the next line's text; justified extra spaces normalised to one; a space put before daṇḍa where print omitted it (noted). Dashes printed as short rules transcribed as '–'. Single quotation marks kept as printed (‘ ’).
- Old ṛ ligatures (शृ, कृ, दृ, सृ, हृ, पृ, असृक्) transcribed with the standard vowel sign.
- Prose units cut at each daṇḍa; a long prose stretch with commas only (unit 105, pp. 66-68) is one unit as printed, closed by ॥.

## Decision log
- Unit 9 वद्ध्वा, unit 13 and 21 वत: no ba-stroke visible at 400 dpi; kept as printed with sic notes.
- Unit 23 बोधनं: ba-stroke visible, read ब.
- Unit 31 विसर्पिंते: anusvara printed with repha; sic.
- Unit 58 व्याना, (no visarga) and unit 65 श्लेष्माण: sic.
- Unit 80: मो of मोक्षः is damaged type; read मो.
- Unit 89 vernacular couplet: transcribed letter by letter; several letters flagged uncertain.
- Unit 96: half-verse with single daṇḍa, no second half printed; recorded as a verse unit.

## What went wrong
- crop_b.sh first mis-mapped coordinates (strip pixels vs displayed pixels); fixed by scaling and re-cropping; early crops were regenerated. Some crops of the wrong region were replaced by crops cut directly from the trimmed 300-dpi page.

## Totals
- 106 records: 45 verse, 44 prose, 14 heading, 1 colophon, 2 other (invocation, vernacular couplet).
- 17 uncertain entries; 6 sic notes.
- Scan pages opened: 44-74 at overview; 49-69 checked page by page; 56-68 read at 300 dpi strip by strip.
