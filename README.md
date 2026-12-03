# Amaraughaśāsana of Gorakṣanātha: the 1918 Kashmir Series print, transcribed letter by letter from the page images

**Version 0.9: public review draft.** Corrections are welcome (see "Report a correction" below). Version 1.0 follows an independent human proofreading.

**Series:** one of the Akṣara Editions, Sanskrit texts transcribed letter by letter from public-domain prints: https://github.com/CorySvensson/sanskrit-akshara-editions

> *These editions are dedicated to Śiva and Śakti, who answered me in a time of need when all I had to offer was a plea for help. To the sages who first taught these words, the gurus who passed them on, the scribes who copied them leaf by leaf, and the families, temples and libraries who kept them safe over the centuries, so that we may read them today. And to my family, who gave me the time and space to do this work.*
>
> *May all who read them find the same grace.*

**By:** Cory Svensson, computer engineer and independent researcher. Contact: C.J.Svensson@proton.me. ORCID: https://orcid.org/0009-0007-1628-6065.

## What this is
A letter-by-letter transcription of the Amaraughaśāsana attributed to Gorakṣanātha, as printed in Kashmir Series of Texts and Studies XX (Srinagar, printed at Bombay, 1918), edited by Mukunda Rāma Śāstrī (1860-1921, per the Deutsche Nationalbibliothek authority record GND 1130592227; the title page spells the name Mukund Rām Shāstrī). The print is in the public domain.

It records what is printed: misprints are kept and marked *sic* in the notes with the expected form; the editor's two readings printed in square brackets in the 1918 text (units 28 and 77) and a vernacular couplet (unit 89, apparently early Hindi or Apabhraṃśa) are kept as printed. It is not a translation and not a critical edition.

The git history of this repository is part of the evidence: every transcription step was committed as it was made (rules in `PROTOCOL.md`, fixed before the first transcription commit).

## Files
- `release/`: the established text in Devanagari and IAST (plain text, one unit per line). Hyphens: as printed, including hyphens at line ends inside a word, so a word search may need to ignore '-'; the print's dash is written –.
- `established/text.json`: every unit with its scan page, printed page, notes, *sic* flags and the decisions that settled it.
- `passA/`, `passB/`: the two independent transcriptions, each with its method and the page crops it used.
- `compare/`: the machine comparison of the two passes (`differences.tsv`, `boundaries.tsv`), every difference settled from the page image (`decisions.tsv`, crops in `compare/crops/`), the conventions (`CONVENTIONS.md`), a cross-check that used an outside e-text only to point at places worth re-reading (`CROSSCHECK.md`, `crosscheck_decisions.tsv`), and the scripts (`compare/tools/`).
- `source/SHA256.txt`: the fingerprint of the scan used (Internet Archive scan SP_4070, binding KSTS XIX, XX and XXIV). The scan itself is not stored here.

## How to check any unit yourself
1. Download the scan from the Internet Archive and compare its SHA-256 with `source/SHA256.txt`.
2. Look up the unit in `established/text.json`; open the scan page given in `scan_page` and read it against our text.
3. To rebuild from the two passes, run from the repository root, in order: `python3 compare/diff_passes.py`, `python3 compare/tools/establish.py`, `python3 compare/tools/apply_crosscheck.py`, `python3 compare/tools/export_text.py`.

## Limits
- Both passes were made by the same AI system (Claude, an Anthropic model), run as two separate sessions without access to each other's output, under the author's direction. Independence is procedural: an outside human proofreader is the condition for version 1.0.
- The cross-checks found three places where both passes had written the expected word instead of the printed one (X01-X03, `compare/CROSSCHECK.md` and `CHANGELOG.md`). They are fixed, with crops.
- The vernacular couplet (unit 89, scan p. 64) is in small type, and its sense cannot be used to check the letters: in हकारण, मरणहजं, मइ and इसरण the letters read as ह and इ look alike at this resolution. Proofreader first.
- A machine OCR comparison (Surya, an open-source OCR program) was used only to point to unexpected letters, which were then re-read on the page; see `CHANGELOG.md`.
- Third-party e-text readings are not reproduced; only our own decisions are recorded.

## Report a correction
Give the unit number and scan page, and what the page shows. Every accepted correction is listed in `CHANGELOG.md` with its evidence.

## Licence and citation
Transcription, notes and audit files: Creative Commons Attribution 4.0 International (CC BY 4.0), see `LICENSE`. The 1918 print itself is public domain.

**How to credit** (the attribution requested under CC BY 4.0): "Transcription: Cory Svensson, Akṣara Editions (https://github.com/CorySvensson/amaraughasasana-1918), CC BY 4.0". How to cite in scholarship: `CITATION.cff`.
