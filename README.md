# Bhagavatam-GitaPress

The Śrīmad Bhāgavata Mahāpurāṇa as printed by the Gita Press, Gorakhpur (twelve skandhas, Sanskrit text only), one TeX file per
adhyāya, with the two Māhātmyas the print gives with it: from the Padma Purāṇa at the beginning (6 adhyāyas) and from the Skanda
Purāṇa at the end (4).

**State (2026-12-31): proofreading has begun, and the house conventions are applied.** `TeX/` differs from the print by the 45
corrections in `proofreading/decisions-BH1.tsv` and by the house conventions listed below. The text as printed, with only the
45 corrections, is `skandhas-orig.tex`. The books have not been compiled.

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

# House conventions, BH2 (2026-12-31)

`skandhas-orig.tex` is the text as Gita Press prints it with only the misprints corrected; never edit it for spelling or spacing. The
house conventions are applied to `TeX/` on top of it, by rule. `proofreading/house-BH2.tsv` has one row for each change:

- class nasal inside a word, 2,268 (किञ्चित्, पञ्चविंशतिः, सन्न्यस्य); संज्ञा keeps its anusvāra;
- avagraha, 1,755 words (तथाऽपि, मायया + अ- as माययाऽ-, so माययाऽर्पितम्; इवाऽऽत्मानं). ā+a is ाऽ; a+ā and ā+ā are ाऽऽ; a+a (चापि) and compounds are left
  unmarked. So are तु + ā- (त्वात्मभुवादयः) and यद्/तद् + ā- (यदाह, तदाहुः, तदाददे). The print itself already marks 554;
- consonant-final words written apart, 2,388 (यद् भवेत्, तान् निवार्य). Joined still: compounds, त्/द् changed by the next sound (तन्मे,
  यच्च), and द्ध from द् + ह (यावद्धसितं, तद्धि, अभूद्धरिः);
- pāda breaks in four-line verses, 1,148: the sandhi consonant ends the pāda with a hyphen (समाधिभिस्- / तवार्हणं), म् and न् before a
  vowel without one (त्वाम् / एवं);
- -न् before श, 2: प्रहसन् श्लक्ष्णया (9-20-10, 10-85-21); -ञ्छ- stays;
- three wrong joins or splits of the decoded text: यर्हि त्वयि (10-85-14), पदानि च्छन्दसामहम् (11-16-12), न यस्याद्यन्तौ (8-1-12).

Checked: with spaces, avagrahas, hyphens and nasals ignored, all 14,802 verses and prose passages are letter for letter the same as in
`skandhas-orig.tex`. About 1,490 of them are also in `bhagavata-stotra-sudha`, already in house style: 1,302 breaks after a consonant are
the same in both, 22 are only here and 5 only there; 62 could not be
compared this way: mostly prose set differently there, and otherwise n/ṃ spellings; one real difference is 4-30-38 (स्मः here, स्म there).
