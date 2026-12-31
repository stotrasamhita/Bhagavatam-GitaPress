# Bhagavatam-GitaPress

The Śrīmad Bhāgavata Mahāpurāṇa as printed by the Gita Press, Gorakhpur (twelve skandhas, Sanskrit text only), one TeX file per
adhyāya, with the two Māhātmyas the print gives with it: from the Padma Purāṇa at the beginning (6 adhyāyas) and from the Skanda
Purāṇa at the end (4).

**State (2026-12-30): cut from the decoded text; proofreading has begun.** The words and spellings are the print's except for
the 45 corrections in `proofreading/decisions-BH1.tsv`; none of the house
conventions (avagraha, words written apart, class nasal, pāda breaks) has been applied. The books have not been compiled.

- `source/`: the text decoded from the PDFs' own font encoding (not OCR), copied unchanged from `lipi-drishti`, branch
  `gitapress-text`, where the method and the PDFs' checksums are recorded. Decoded again on 2026-12-31: 382 lines have a word space
  that the first decoding lost (मुख्यैः परिसेवितं); the same spaces were put into `TeX/`.
- `scripts/cut.py`: turns `source/` into `TeX/`, `skandhas.tex` and `REPORT.md`; its header says what it does. It checks that every
  letter of the source is either in `TeX/` or in a line listed in the report. **It overwrites `TeX/`: do not run it again, since
  `TeX/` now holds proofreading corrections.**
- `scripts/fixes.tsv`: slips of the print's numbers and signs that the script needs corrected.
- `REPORT.md`: verses per skandha, places to look at, and every line left out (the Hindi headings, the ārati, and the
  stotras the publisher adds after skandhas 8 and 12).
- `TeX/NN-Skandha/skandha-NN-adhyaya-NN.tex`: 335 adhyāyas; `00-Mahatmya-Padma` and `13-Mahatmya-Skanda`: 10.

Each verse ends with a comment `%skandha-adhyaya-verse` (`M1`, `M2` for the Māhātmyas); the numbers are the print's. Prose, mostly in
skandha 5, is `\gadyam{…}` (defined in `preamble.tex`), one numbered passage each. The headings give only the adhyāya's number: the print's own titles are in
Hindi, and none has been made up here.

About 230 verses do not have the regular number of syllables. They have not been gone through: some are misprints
(अथर्वाङ्गिगरसाम् 1-4-22, पशून 1-18-44), and the Bhāgavata also has irregular verses of its own.

- `proofreading/BH1-candidates.tsv`: 40 likely misprints, 26 of them sure and applied (`decisions-BH1.tsv`, with `scripts/apply.py`), 14 decided by Karthik on 2026-12-31: 2 corrected, 12 kept as printed (`kept-BH1.tsv`). They come from comparing the twelve skandhas verse by verse
  with GRETIL's text (Ulrich Stiehl): about 11,200 of the 14,099 verses and prose passages are the same in both, spacing, avagraha and nasals apart.
  Only the differences where the Gita Press reading looked odd (rare letters, wrong syllable count) have been read; the others,
  and the two Māhātmyas, which GRETIL does not have, are still to do. A handful were looked at on the page.
