# Lemaire (1824)

The *Ilias Latina* in J. C. Wernsdorf's edition (*Poetae Latini
Minores* IV, 1784), as reprinted in N. E. Lemaire's *Poetae Latini
Minores* III (Paris: Lemaire, 1824) under the title *Incerti auctoris
(vulgo Pindari Thebani) Epitome Iliados Homeri*, from the Internet
Archive scan
[poetaelatinimin00unkngoog](https://archive.org/details/poetaelatinimin00unkngoog)
(item 2 of the [Internet Archive](../../README.md#internet-archive) list).
The scan is in the public domain.

## The edition

Wernsdorf's edition is the oldest of the four and the only one with a
running commentary.  He gathered the studies of his predecessors and
added his own (Vollmer, preface, p. VIII).  His text rests on the Basel edition
of 1541 and on four late manuscripts (prooemium, pp. 499–501), and he
numbers 1075 verses.  The notes on each passage, keyed to his numbers,
discuss the readings and give parallels from Virgil, Ovid, Statius,
Valerius Flaccus and others; those that end with "ED." are additions
of the Paris editor, N. E. Lemaire.  He marked off the books after
those of Homer and numbered them at their beginnings (p. 498).

The long prooemium (pp. 455–507) argues for Avienus as the author,
giving up his earlier Pentadius (p. 468), and against the name
Pindarus Thebanus; it surveys the earlier Latin translators of Homer
with their fragments, and the manuscripts and editions of the poem.
The testimonia and judgements of ancient and later authors on the poem
and four excursus on difficult passages follow.  His dating to the
fourth century and his Avienus were given up by the later editors,
who place the poem before the death of Nero, but the prooemium remains
useful for the history of the question.  Plessis judged that, though
he used poor manuscripts and did some things with a hasty hand, he
"deserved far better of our poet than those who preceded him"
(introduction, p. XLVI).

## Files

The files were extracted once by `make lemaire` in
[src/](../../src/README.md) (`scripts/lemaire.py`) and corrected by hand;
they were then split into the page files of
[../../ocr/2-lemaire/](../../ocr/2-lemaire/), which are now the source: corrections
are made there, and the section files (`NNN-*.md`) are rebuilt by
`make join` in texts/ ([../scripts/join.py](../scripts/join.py)).  Each page
begins with `<!-- p. N (NNN) -->`, the printed page and the PDF page;
[INDEX.md](INDEX.md) lists the pages of each file.  The translations are
in [../../translations/en/2-lemaire/](../../translations/en/2-lemaire/) and
[../../translations/ja/2-lemaire/](../../translations/ja/2-lemaire/), written en/ and ja/
below.  The PDF of the scan has no text layer; the OCR is the
hOCR file of the same scan on archive.org.  The files are arranged by
the page numbers printed in the book, with the page of the PDF for
looking up the page image (the printed page is the PDF page minus 10
throughout).

| File | Contents | Pages |
|---|---|---|
| [001-prooemium.md](001-prooemium.md) ([en](../../translations/en/2-lemaire/001-prooemium.md), [ja](../../translations/ja/2-lemaire/001-prooemium.md)) | Half-title, and Wernsdorf's prooemium on the poem, its author, the name Pindarus, the Latin translators of Homer and the editions | [453], 455–507 |
| [002-testimonia.md](002-testimonia.md) ([en](../../translations/en/2-lemaire/002-testimonia.md), [ja](../../translations/ja/2-lemaire/002-testimonia.md)) | *De Epitome Iliados Homeri ejusque auctore testimonia auctorum ac judicia*, with notes | 508–514 |
| [003-ilias.md](003-ilias.md) ([en](../../translations/en/2-lemaire/003-ilias.md), [ja](../../translations/ja/2-lemaire/003-ilias.md)) | Text and notes | 515–610 |
| [COMMENTARY.md](COMMENTARY.md) ([en](../../translations/en/2-lemaire/COMMENTARY.md), [ja](../../translations/ja/2-lemaire/COMMENTARY.md)) | The notes of 003-ilias.md on the interpretation (Homer, Latin models, persons, language), without the readings and conjectures | 515–610 |
| [004-excursus.md](004-excursus.md) ([en](../../translations/en/2-lemaire/004-excursus.md), [ja](../../translations/ja/2-lemaire/004-excursus.md)) | Excursus I–IV on verses 690 seq., 867–870, 894–896 and 919–921 (Wernsdorf's numbers) | 611–620 |

## 001-prooemium.md

The half-title (p. [453], unnumbered) reads *Incerti auctoris, fortasse
Rufi Festi Avieni, Epitome Iliados Homeri … Accedit T. Petronii Arbitri
Trojae Halosis*.  The prooemium has no section headings; its parts, as
named by the running heads, are:

| Pages | Running head |
|---|---|
| 455 | (title page of the prooemium) |
| 456–457 | *De Epitome Iliados Homeri* |
| 458–467 | *De auctore Epitomes Homeri* |
| 468–471 | *De nomine Pindari Thebani inscripto* |
| 472–473 | *De versione Homeri Lat. e qua ducta est Epit.* |
| 474–497 | *Homeristae Latini eorumque fragmenta* |
| 498–501 | *De Epitomes Homeri edendae ratione et subsidiis* |
| 502–505 | *Epitomes Homeri editiones* |
| 506–507 | *De Petronii Trojae Halosi* |

The running heads were checked against the page images; they are not in the files.
The footnotes ("(1) …") are given as paragraphs at the end of the page.

## 003-ilias.md

Each page has a table of the verses and a list of the notes below it.
The first page begins with the title as printed in the book.

- **Verse**: the verse number in The Latin Library numbering
  ([texts/ilias.txt](../ilias.txt)), found by matching the text.
  Verses that The Latin Library does not have are marked "—".
- **Wernsdorf**: his own verse number, counted from the rows (1–1075).
  He prints no verse out of order, so the count agrees with the numbers
  in the margin wherever the OCR reads them (see Printed).
- **Text**: as printed.  The book number printed at the start of a
  verse is kept there ("III. Jamque duae stabant acies …", p. 538;
  "XXII. Unus, tota salus …", p. 596).
- **Printed**: the verse number in the right margin as printed (every
  fifth verse).  OCR misreadings (such as "aSo" for 250) and numbers
  joined to the verse text (such as "nostis?160" at 160) have been
  corrected and separated against the page images.

### Numbering

Compared with The Latin Library:

- Verses that The Latin Library does not have (Wernsdorf's numbers;
  all checked against the page images):
  270 *Vestrum nunc Helenam sumat quis rectius ipsam*; 587 *[Sortes
  miserunt, quis eorum in bella valeret]*; 590 *Concurrunt armis Ajax
  crudelis et Hector*; 736 *[Rhesi ventigenas secum adduxere jugales]*;
  831 *Objicit et saxum multo cum pondere missum* (Plessis's 827 bis);
  854 *[Tristis ait, jam jamque meo cruciabere ferro]*; 962 *Interea
  validam Thetideius extulit hastam*, in the place of The Latin
  Library's 957 (*Hastam iam manibus saeuus librabat Achilles*), which
  Wernsdorf does not have.  The square brackets are his.
- His 84, *Castraque Myrmidonum praetervolat, inde per auras*, takes
  the place of The Latin Library's 84–85 (checked against the page
  image, p. 523); 85 is therefore not in the table.
- 791, empty in The Latin Library, is his 794 *Instaurantque manus;
  cedit Pelopeia virtus* (p. 583, checked).
- Order: [597] is printed after 594, before 595 (end of p. 566, checked
  against the page image); 874 after 863, with square brackets from
  *liquidas* in 863 to *Oceanum* in 864 (p. 589, checked); [936] before
  935 (p. 596, checked).
- The printed numbers that disagree with the count are misreadings of
  the OCR: 135 read "35", 365 read "355" (checked, p. 547), 870 read
  "87".

In all, his 1075 verses are the 1070 of The Latin Library less 85 and
957, plus the seven above.  The book divisions have not yet been
compared with the other editions.

### Notes

The notes are printed in two columns; each begins on an indented line
with Wernsdorf's number of the verse and a lemma in italics (the OCR
does not keep the italics).

- **Label**: his verse number, followed by "(LL n)" where the verse of
  The Latin Library differs, or "(LL —)" where it has none.  OCR misreadings
  of old-style figures (e.g. "S6." for 86, "x5o." for 150, "3o5." for 205)
  and the 74 note labels originally unreadable ("?") have all been checked
  and corrected against the page images.
- **(cont.)**: text before the first label of the page, a note
  continued from the previous page.  A note continued from the left
  column into the right one is joined to it.
- Many notes end with "ED.", marking the additions of the Paris editor
  (N. E. Lemaire) to Wernsdorf's notes.
- The manuscripts and editions cited (G. 1, G. 2, H., A., L. and
  others) are described in the prooemium, pp. 498–505.

## 002-testimonia.md and 004-excursus.md

Paragraphs as in the prooemium.  The quoted verses, set in smaller type
and indented, are given one per line.  The notes of the testimonia (two
columns, as in the text) are listed after the text of each page,
beginning with the number of the line of the quotation or "*" for a
footnote.

## Accuracy

All four files in this directory ([001-prooemium.md](001-prooemium.md),
[002-testimonia.md](002-testimonia.md), [003-ilias.md](003-ilias.md), and
[004-excursus.md](004-excursus.md)) have been completely proofread and corrected
against the page images of the Google Books scan.

All typographical and OCR errors, misread Greek quotations, note labels,
marginal verse numbers, and paragraph divisions have been verified and
restored.  A literal `<` is written `\<`, as `|` in the tables is written
`\|`, so that they are not taken for markup.  The OCR gives the ligatures
*æ* and *œ* as "ae" and "oe", and the files keep them so.

## Notes and open questions

- What "ED." at the end of many notes marks: the additions of the Paris
  editor (N. E. Lemaire) to Wernsdorf's notes.
- The manuscripts and editions cited in the notes (G. 1, G. 2, H., A.,
  L., "Lips.", "Basil. Torini", "edd." and others) are described in
  Wernsdorf's prooemium, pp. 498–505.
- How far the text and notes of 1824 reproduce Wernsdorf's edition of
  1784; that edition has not been consulted.
- His 962 *Interea validam Thetideius extulit hastam* against The Latin
  Library's 957 *Hastam iam manibus saeuus librabat Achilles*: Wernsdorf's
  note on 962 indicates that the verse is missing in H. and G. 1, while
  other manuscripts have variants.
- The book numbers printed at the start of verses (e.g. "XV." at his
  793, p. 583; "XVII." at 840 and "XVIII." at 845, p. 586) have been
  compared with the other editions in [concordance.md](../concordance.md).
