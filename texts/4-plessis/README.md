# Plessis (1885)

The *Ilias Latina* in F. Plessis's edition, *Italici Ilias Latina*
(Paris: Hachette, 1885), a Latin thesis, from the Internet Archive scan
[italiciiliaslati00plesuoft](https://archive.org/details/italiciiliaslati00plesuoft)
(item 4 of the [Internet Archive](../../README.md#internet-archive) list).
The scan is in the public domain.

## The edition

Plessis's edition, a Latin thesis made with the help of Louis Havet,
has the fullest introduction of the four (pp. V–LI): the name of the
author, Italicus, whom he takes for a schoolmaster and not for Silius
Italicus; the date, before 68 and perhaps before 37; the Latin
translations of Homer at Rome; the method, talent and purpose of the
poem, which he thinks was written for schools, with its imitation of
Virgil and Ovid and the way it abridges the *Iliad*; the manuscripts
and editions; and the false name Pindarus.

He saw no manuscript himself and took much of his apparatus from
Baehrens, adding further manuscripts and the readings of three more
collated for him (introduction, pp. XLI–XLV): the readings of thirteen manuscripts are given
throughout and those of three more (T C D) in part (p. XLIII).  The
verses he holds to be spurious are printed below the text with a short
remark, and separate notes give the conjectures of earlier editors and
parallels in the *Iliad*.  Books 19 and 20 are joined into one.  The
index of names and subjects tells, for each name, the scene at each of
its verses.  Vollmer judged that Plessis "achieved almost nothing"
(preface, p. VIII).

## Files

The files were extracted once by `make plessis` in
[src/](../../src/README.md) (`scripts/plessis.py`) and corrected by hand;
they were then split into the page files of
[../../ocr/4-plessis/](../../ocr/4-plessis/), which are now the source: corrections
are made there, and the section files (`NNN-*.md`) are rebuilt by
`make join` in texts/ ([../scripts/join.py](../scripts/join.py)).  Each page
begins with `<!-- p. N (NNN) -->`, the printed page and the PDF page;
[INDEX.md](INDEX.md) lists the pages of each file.  The translations are
in [../../translations/en/4-plessis/](../../translations/en/4-plessis/) and
[../../translations/ja/4-plessis/](../../translations/ja/4-plessis/), written en/ and ja/
below.  They are arranged by the page numbers printed in the
book, with the page of the PDF for looking up the page image.

| File | Contents | Pages |
|---|---|---|
| [001-preface.md](001-preface.md) ([en](../../translations/en/4-plessis/001-preface.md), [ja](../../translations/ja/4-plessis/001-preface.md)) | Preface (*prooemium*) | I–III |
| [002-introduction.md](002-introduction.md) ([en](../../translations/en/4-plessis/002-introduction.md), [ja](../../translations/ja/4-plessis/002-introduction.md)) | Introduction, *De Italici Iliade Latina*: the name of the author, the date, the Silius Italicus question; Latin translations of Homer; the method and purpose of the poem; manuscripts and editions; the name Pindarus | V–LI |
| [003-ilias.md](003-ilias.md) ([en](../../translations/en/4-plessis/003-ilias.md), [ja](../../translations/ja/4-plessis/003-ilias.md)) | List of manuscripts, text, verses printed below the text, readings of the manuscripts and notes | 2–85 |
| [COMMENTARY.md](COMMENTARY.md) ([en](../../translations/en/4-plessis/COMMENTARY.md), [ja](../../translations/ja/4-plessis/COMMENTARY.md)) | The references to the *Iliad* and the Latin parallels in the notes of 003-ilias.md, without the readings and conjectures | 3–74 |
| [004-index.md](004-index.md) ([en](../../translations/en/4-plessis/004-index.md), [ja](../../translations/ja/4-plessis/004-index.md)) | Index of names and subjects (*index nominum et rerum*), one entry per line | 87–98 |
| [INDEX.tsv](INDEX.tsv) | The index as a table of headword, verse, form and description, one row per place cited (see [below](#indextsv)) | 87–98 |
| [../../translations/en/4-plessis/INDEX.tsv](../../translations/en/4-plessis/INDEX.tsv), [../../translations/ja/4-plessis/INDEX.tsv](../../translations/ja/4-plessis/INDEX.tsv) | INDEX.tsv with the description in English and Japanese, cut from en/004-index.md and ja/004-index.md, and the headword translated (see [below](#enindextsv-and-jaindextsv)) | 87–98 |

## 003-ilias.md

p. 2 is the list of manuscripts (E L F V M N B G Y R A I S T C D),
which is not in the text layer and was transcribed from the page image.
The introduction (p. XLIII) says that the readings of thirteen of them
are given throughout, and those of T, C and D for verses 1–111 and
1000–1070 and some doubtful places.

Each page of the text has a table of the verses and up to three
sections below it.

- **Book heading**: each book begins on a new page with its number as
  a heading, given before the table as read by the OCR (books 19 and
  20 together as "XIX-XX").  The OCR has no heading on p. 3; "I" was
  read from the page image.
- **Verse**: the verse number in The Latin Library numbering
  ([texts/ilias.txt](../ilias.txt)), found by matching the text.
  Plessis's own numbers, printed every five verses, are the same, so
  there is no separate column for them.  The verses keep his order:
  108 comes after 110 ("Sic versus disposuit Havet", p. 9, printed as
  [109], [110], [108]), and 874 before 873.  Verses not in The Latin
  Library have "—": 245 bis, supplied by Plessis with its words in
  angle brackets (p. 18); 827 bis, in square brackets (p. 64); and
  869 bis, a lacuna printed as a row of dots after "\<Sol." (p. 69).
- **Text**: as printed; a long verse whose end is printed on a row of
  its own is joined into one row.
- **Printed**: the verse number in the right margin (printed every five
  verses); OCR misreadings (such as "2Z|0" for 240) have been corrected
  against the page images.
- **Below the text**: on some pages the verses that Plessis leaves out
  of the text are printed after the rule below it, in smaller type
  with their numbers, followed by a remark in italics (e.g. "spurium
  esse Mueller vidit") and a second rule.  As found in the OCR these
  are 69, 222, 297, 597, 601, 621–626, 695, 791, 843–844, 863, 864 and
  874 (the last printed after 863 as "863 bis"; 874 also stands in
  the text), 936, 942, 1003 and 1054 (69, 222, 621–626, 695, 791 and
  863–864 checked against the page images).  Verse 791, empty in The Latin
  Library, is numbered from the printed number.  The same place holds
  a remark without verses on p. 9 (the order of 107–110), p. 15 and
  p. 18 (the lacuna filled by 245 bis).
- **Codices**: the readings of the manuscripts, split into items at the
  verse numbers after a double bar (‖) or after the end of an item.
  Dropped bars and OCR misreadings (such as "II", "j|") have been
  corrected against the page images.
  The first page of a book begins with "Codices —" (the heading
  `### Codices`) and the book division in the manuscripts, set as a
  paragraph before the items ("Lib. XV L (E?) om. cet."); on p. 3 it is
  the title ("Titul."), and on p. 70 a remark without a verse number on
  880–888 in the *Gesta Berengarii*.  No item continues from the
  previous page.
- **Notes**: in smaller type, the conjectures of Plessis and earlier
  editors and the parallels in the *Iliad* (e.g. "cf. Iliad. I, 4"),
  one item per verse.  The labels misread by the OCR have been
  corrected against the page images; besides verse numbers they
  include ranges and lists ("432-433", "242, 243, 244"), "post 345",
  "827 bis" and the book divisions of other editors ("Lib. XX").

## INDEX.tsv

The index (index.md) as a table, one row for each place cited, with a
header row and four columns:

- **headword**: the word in capitals that begins the entry.  The lines
  after it, with other forms and names of the same person (Pelides,
  Aeacides under ACHILLES; Achivi, Danai, Pelasgi under GRAI), belong
  to it.  Homonyms keep the description by which Plessis tells them
  apart ("ACAMAS Antenoris filius", "ACAMAS dux Thracum").
- **verse**: the verse as printed in the index, written in full:
  "205-6" is "205-206", "245 bis" is "245bis", "895 sqq." is
  "895-899" (Aeneas meets Achilles and is saved by Neptune), and places
  cited together ("248 et 520") share one row as "248,520".  A
  cross-reference ("ACHIVI cf. Grai.") has no verse.
- **form**: the word of the verse that the row cites, as it stands in
  003-ilias.md; for a range, the word in one of its verses, and for a list,
  one form for each verse.  It is empty where the verse does not have
  the word: at 151 the vulgate reading *Achivi*, where Plessis reads
  *Pelasgi*, and at 257-258, which describe Paris without naming him.
- **description**: Plessis's Latin as printed, without the verse: his
  own summary of the passage around the words of the verse, not a
  quotation (« » marks one, and ( ) his remarks).  A dash (—) stands
  for the form last named, as in the index.  Brackets are closed within
  the row: [ ] marks a verse Plessis rejects, < > a supplement.

The misprints of the index are marked `{{printed|fixed}}` in 004-index.md:
{{Amphimacus|Amphimachus}} (ELIS), {{MESTHLFS|MESTHLES}},
{{navec|naves}} (NESTOR), {{Idemeneus|Idomeneus}} (PHAESTUS) and
{{Itachus|Ithacus}} (ULIXES), and two verses, {{937|938}} (ACHILLES;
*Nereius* is in 938) and {{250|249}} (COROEBUS).  The translations
keep the braces where they quote the Latin, and around the verses.  The rows of INDEX.tsv and its
translations give the corrections without braces.

The verses are Plessis's own numbers.  They are those of The Latin
Library except at 873 and 874, which he prints in the other order and
numbers in his order: 873 is *Nereidas* and 874 *Tritones … Dorida*,
where 003-ilias.md, numbered by The Latin Library, has 874 and 873.

The table was drafted once by [../scripts/plessis_index.py](../scripts/plessis_index.py), and the form added
by [../scripts/plessis_index_forms.py](../scripts/plessis_index_forms.py), which matches the first letters of
the headword, the description or the form of the row before against the
words of the verse; both drafts were then checked row by row and
corrected by hand.

### en/INDEX.tsv and ja/INDEX.tsv

INDEX.tsv in English and Japanese: the same rows in the same order,
with headword, verse and form in Latin as in INDEX.tsv.  After the
headword a column is added, and the description is translated:

- **headword-en**, **headword-ja**: the headword in the language of the
  file.  The Japanese is the reading given in brackets after the
  headword in ja/004-index.md ("ABAS(アバース)" gives アバース), and for
  homonyms the description of the heading ("アカマース、アンテーノールの子");
  the English of homonyms is taken from the heading of en/004-index.md
  ("Acamas, son of Antenor").  The other English headwords, which
  en/004-index.md leaves in Latin, were added by hand, following the names
  used in the translations.
- **description**: the translation of the row, cut from en/004-index.md or
  ja/004-index.md at the same verses where INDEX.tsv cuts 004-index.md, not
  translated anew.  Like the Latin it leaves out the verse and the
  headword that begins the entry; the Latin forms that the translations
  keep ("Abanta: Diomedes kills him") and the dash (—) for the form last
  named are kept.  Ranges and punctuation are those of the translation.
  ARCTUS and LUCIFER, empty in INDEX.tsv, are empty here too.

The braces of the misprints are dropped, as in INDEX.tsv ("Ithacus
Ithaci").

The files were drafted once by [../scripts/index_translations.py](../scripts/index_translations.py),
which uses the verse numbers of each entry, the same in 004-index.md and
its translations, as anchors, and repeats the cut on 004-index.md to check
it against INDEX.tsv; the drafts were then checked row by row and
corrected by hand.

## Sigla

- The manuscripts are those of the list on p. 2 (see above); they are
  printed in bold, written here as plain capitals.  OCR misreadings
  have been corrected against the page images.
- Hands are written as printed: "m 1" (the first hand), "m 2" (a
  corrector), "man. rec." (a later hand), after the siglum, e.g.
  "regis E m 2 T." at 11 (p. 4) and "tempore uite E L m 1" at 13.
  They are not turned into superscripts as in Vollmer's files.
- "omnes", "ceteri", "plerique" (in italics in the book) refer to the
  manuscripts; "Baehrensiani" to those used by Baehrens (introduction,
  p. XLIII: "Baehrensianis (praeter E et L)").
- Within an item a single bar (|) separates the readings of different
  words, and "]" closes a lemma ("Phoebi] diui T." at 68); items are
  separated by the double bar (‖).
- "≡" stands for letters erased in a manuscript (e.g. "lingua ≡ ≡ (nec
  m 2 supra lin. praefixit.)" at 137, p. 11); the meaning is inferred
  from its use with "ras." (rasura).  The OCR reads it as "=" or "==".
- Italics, which the book uses for the editor's own words and the
  names of scholars, are not kept.
- `<` (Plessis's angle brackets, e.g. `<Sol.` at 869 bis, and OCR
  noise) is written `\<`, as `|` in the tables is written `\|`, so
  that it is not taken for markup.

## Accuracy

All files in this directory ([001-preface.md](001-preface.md),
[002-introduction.md](002-introduction.md), [003-ilias.md](003-ilias.md), and
[004-index.md](004-index.md)) have been checked against the page images of the
scan.  The full image recheck in
[PROOFREADING.md](../PROOFREADING.md), step 10, includes every verse and
note, including readings that form valid Latin words.  Suspected errors
in the printed text are marked inline as `{{printed|fixed}}`.

Misread letters, sigla (such as "IV" or "X" for N, "IVI" for M), numbers,
Greek quotations, double bars (‖), and index entries have been verified
and corrected against the page images.
