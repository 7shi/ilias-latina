# Texts

Processed texts from the public-domain sources.  Each edition in the
[Internet Archive](../README.md#internet-archive) list is organized for
reference in its own directory:

- [2-lemaire/](2-lemaire/README.md) — Lemaire's reprint of Wernsdorf's
  edition: prooemium, testimonia, text with Wernsdorf's notes, excursus.
  The directory is named after the book (Lemaire, 1824), but the text,
  notes and numbering are Wernsdorf's (1784), so the edition is called
  Wernsdorf where its text or numbers are meant.
- [3-baehrens/](3-baehrens/README.md) — Baehrens's edition: preface, text
  with the book numbers in the margin and the apparatus.
- [4-plessis/](4-plessis/README.md) — Plessis's edition: preface,
  introduction, text with the readings of the manuscripts and the notes,
  index of names and subjects.
- [6-vollmer/](6-vollmer/README.md) — Vollmer's edition: preface, text
  with the *Iliad* lines in the margin and the apparatus, index of names.

[OVERVIEW.md](OVERVIEW.md) gathers what the four editors thought of the
poem into one essay in Latin, with
[English](../translations/en/OVERVIEW.md) and
[Japanese](../translations/ja/OVERVIEW.md) translations: the title and
the author (the acrostic ITALICVS SCRIPSIT, the false name of Pindar),
the date, the Latin translators of Homer before it, its sources and its
departures from Homer, the book divisions, its worth and purpose, the
manuscripts and editions, and the scholars who worked on it.  It keeps
the editors' words where possible and links each point to the page of
the edition.

The texts of the editions are built from the page files in
[../ocr/](../ocr/README.md), which are corrected against the page images:
`make join` in this directory ([scripts/join.py](scripts/join.py)) joins
the pages of each edition into its section files, numbered in the order
of the book (`001-preface.md`, `002-ilias.md`, ...), each page introduced
by `<!-- p. N (NNN) -->`, the printed page and the PDF page; each
directory's `INDEX.md` lists the pages of its files.  These files are
never corrected by hand.  This directory holds only the Latin; the
translations are in [../translations/](../translations/), as
`../translations/LANG/EDITION/` with the same file names (see
[Translations](#translations)).

The section files (and the page files they are built from) give the
text of the books, but not only the text: they also hold information
added in this repository, for reading the editions against each other
and against The Latin Library (see [Added information](#added-information)).

[PROOFREADING.md](PROOFREADING.md) records the OCR each edition was
taken from and how the texts were proofread against the page images.

[concordance.md](concordance.md) keys the verses of the four editions to
the numbering of The Latin Library (see [Concordance](#concordance)).

[notes.md](notes.md) goes through the poem verse by verse in
the order of The Latin Library, giving the verse of each edition with
the items of its `COMMENTARY.md` (the notes on the interpretation,
without the readings and conjectures; see [Commentary](#commentary))
and, for Plessis and Vollmer, the rows of its index (`INDEX.tsv`).
Its translations [../translations/en/notes.md](../translations/en/notes.md) and
[../translations/ja/notes.md](../translations/ja/notes.md) are built in the same way from the
translations of the editions' `COMMENTARY.md` and `INDEX.tsv` in
`../translations/LANG/EDITION/`.
[../commentary/commentary-en.tsv](../commentary/commentary-en.tsv) selects and adapts
the English notes to the text of The Latin Library, as context for
translating it, and [../commentary/index-en.tsv](../commentary/index-en.tsv)
gives the rows of the indexes verse by verse, for checking the names
(see [commentary/](../commentary/README.md)).

[iliad.md](iliad.md) lists the lines of the *Iliad* that Vollmer prints
in the left margin of his text, as book.line, with his verses keyed to
The Latin Library (see [Iliad](#iliad)).
[../commentary/alignment.tsv](../commentary/alignment.tsv) gives, verse
by verse, the lines of the *Iliad* that each verse renders, as context
for translating (see [commentary/](../commentary/README.md#alignment)).

[OVERVIEW.md](OVERVIEW.md) (above) draws on the prefaces,
introductions, testimonia, excursus and indexes of the four editions;
its translations follow it section by section.  Since it is published on the website, it links only to the
files of the editions.  Its verse numbers are those of The Latin
Library ([ilias.txt](ilias.txt)), with Wernsdorf's in square brackets
where they differ, and the book divisions of the four editions are
compared in [concordance.md](concordance.md#book-divisions); the
misprint in Vollmer's list of the books 16–18 is discussed under
[Book divisions](#book-divisions).  The passages it draws on were
collected in full in an earlier commit of the file (a08b98f).

[MEMO.md](MEMO.md) records findings from checking the texts against
each other, e.g. that the text of The Latin Library is based on
Vollmer's edition.

## Added information

The texts of the editions are transcriptions of the books, but the
following are not printed in them and were added in this repository,
mostly by the extraction scripts in [src/](../src/README.md), then
checked by hand.  They are kept in the page files and the section files,
since the scripts, notes and translations depend on them; a reader of
the books should not take them for the editors' own.

- **Verse** column of the verse tables: the verse in the numbering of
  The Latin Library ([ilias.txt](ilias.txt)), found by matching the
  text ("—" for a verse it does not have).  The editions do not print
  it; their own numbers are in the Printed column (every fifth verse)
  and in [concordance.md](concordance.md).
- **Wernsdorf** (Lemaire) and **Baehrens** columns: the edition's own
  number of every verse, counted from the rows; the book prints it only
  every fifth verse (the Printed column).
- **(LL n)** after the labels of Lemaire's notes ("1002 (LL 997)"): the
  verse of The Latin Library where it differs from Wernsdorf's.
- **(cont.)**: the beginning of a page that continues a note or an item
  of the apparatus from the page before (Lemaire, Baehrens and Vollmer;
  none in Plessis).
- **Headings** that the books do not print, which name the parts of a
  page: `### Notes`, `### Apparatus`, `### Testimonia`, `### Codices`,
  `### Below the text`.
- **Notes of the transcriber**: "Title: …" before the text of Lemaire
  (p. 515), the remark that Plessis's list of manuscripts was
  transcribed from the page image (p. 2), and the description of
  Vollmer's stemma (p. X).
- **{{printed|fixed}}**: a misprint of the book, in double braces: the
  form the book prints, a bar, and the corrected form, e.g.
  `{{ascendit|accendit}}`, `{{937|938}}`, `{{.|,}}`.  In a row of a
  Markdown table the bar is escaped, `{{ascendit\|accendit}}`.  See
  the READMEs of the editions.
- The **form** of the text: Markdown tables for the verses, lists for
  the notes and the apparatus, and `<!-- p. N (NNN) -->` for the pages.
  The page headers (running heads and page numbers) are left out, and
  the ligatures *æ* and *œ* are written "ae" and "oe".

## Translations

The files of the editions have translations into English and Japanese
in [../translations/](../translations/), under the same names in
`LANG/EDITION/`, e.g. [../translations/en/4-plessis/002-introduction.md](../translations/en/4-plessis/002-introduction.md)
and [../translations/ja/4-plessis/002-introduction.md](../translations/ja/4-plessis/002-introduction.md); for `NNN-ilias.md`, the
Latin of the verse tables is kept verbatim, with a translation of each verse
added (see [../translations/README.md](../translations/README.md#translations-of-the-verses)),
and the apparatus and notes are translated, and
the translations of `COMMENTARY.md` quote the same notes from those of `NNN-ilias.md`,
cut at the same places.  Each
directory's README links them from its table of files.  The page
markers (`<!-- p. N (NNN) -->`, taken from the originals), the
headings, the paragraphs, the footnotes and
the index entries follow the original one for one, so that a passage can
be found in both.  Latin and Greek quoted as readings, headwords or
examples are kept as they are, with a translation where needed.  The
translations are drafts, not yet reviewed.

## The Latin Library text

[ilias.txt](ilias.txt) is the Latin text of The Latin Library, one verse
per line (`N TEXT`), with a Markdown heading `## N` (the book number)
before each of the 24 books.  It is generated by `make text` in
[src/](../src/README.md), which puts the headings at the first verses
given in [books.tsv](books.tsv).

## Concordance

[concordance.md](concordance.md) begins with a table of the book
divisions, followed by a table for each book of The Latin Library, with
a row for each of its verses.  The verse tables were generated once by
`make concordance` in [src/](../src/README.md) (`scripts/concordance.py`) from
the Verse columns of the editions' `NNN-ilias.md`, and are corrected by
hand from then on; the table of the book divisions was added by hand.

### Book divisions

A row for each verse at which a book begins in this repository or in
one of the editions, with the book number (in Arabic figures) and the
page.

- **Book**: the books of this repository ([ilias.txt](ilias.txt)),
  after the Portuguese translation except book 15 (see
  [Books](#books)).
- **Vollmer**: his list in the preface (pp. VII–VIII, a footnote, read
  from the page images), with no page, as he does not mark the books in
  the text.  He gives book 16 as 805–855, 17 as 856–858 and 18 as
  859–891.  This is probably a misprint for 805–835, 836–838 and
  839–891 (a conjecture): 856 falls within a sentence (855–856 *illa
  relictis / fluctibus*), book 17 has three verses in both counts, and
  in his margin the *Iliad* passes to book 17 (Ρ 125) at 835 and to
  book 18 (Σ 2) at 839 (p. 42; checked against the page image).
- **Baehrens**: the book numbers in the right margin (the Book column of
  [3-baehrens/002-ilias.md](3-baehrens/002-ilias.md)); book 1 has none, "(1)".
  At 563 his apparatus says that the manuscripts begin book 7 after
  563, by an error, the number having stood after 574 in the archetype
  (*post 563 librum VII incipiunt 0 …, per errorem cum in archetypo
  numerus post 574 collocandus hic collocatus sit*, p. 35; checked).
- **Plessis**: the headings of the books; books 19 and 20 have one
  heading "XIX-XX", so his 21 and 22 are books 20 and 21 here, and he
  has no division at 944, where his notes record "Lib. XXII Mueller,
  Baehrens" and his readings that E L begin book 22 after 943 (F has
  XXI, V XVIII; p. 76; checked).
- **Wernsdorf**: the book numbers printed at the start of a verse; book
  1 has none, "(1)".  Books 19 and 20 are one ("XIX et XX.", p. 593),
  and his 21 begins at 906 (p. 594) and his 18 at 841 (p. 586), both
  checked against the page images.

The numerals of Baehrens and Wernsdorf have been checked and corrected
against the page images; the places where the books begin are those of
the verses that carry them.

### Verses

- **LL**: the verse of The Latin Library.  A verse that The Latin
  Library does not have is a row "—", placed after the verse it follows
  in the edition (e.g. Plessis's 827 bis, Wernsdorf's 831).
- **Vollmer**, **Baehrens**, **Plessis**, **Wernsdorf**: the edition's
  own number of the verse and its printed page, or "—" if the edition
  does not have it.  Vollmer and Plessis number as The Latin Library.
  The number is in square brackets where the verse is printed in
  brackets, and "below" marks a verse that Plessis prints below the
  text.  A verse printed twice has two entries.
- **Note**: the verses printed out of the order of The Latin Library,
  with the verse of The Latin Library that they follow (e.g. "Vollmer
  after 601" at 597), and a few remarks added by hand.

Only the numbers are compared, not the text: each edition's text is its
own, and a row says only that the verses correspond.  Where the text of
an edition differs much from The Latin Library, the correspondence was
taken from the matching of the text and should be checked in the
edition's `NNN-ilias.md`; the rows least like The Latin Library (a variant
verse, a misread line) were listed when the file was generated.

## Commentary

The project introduces the poem to a general audience, so the notes of
the editions are read for the interpretation of the text rather than for
the manuscripts.  Each edition directory has a `COMMENTARY.md` that keeps
only the notes on the interpretation, quoted from its `NNN-ilias.md`, and
leaves out the readings of the manuscripts and the conjectures:

| Edition | Notes kept | What remains |
|---|---|---|
| [Lemaire](2-lemaire/COMMENTARY.md) | 427 of 769 | The correspondences with Homer and the changes made to him, the imitations of Vergil and Ovid, the persons, usage and style.  Wernsdorf's notes are mostly on the interpretation, so this is the fullest. |
| [Vollmer](6-vollmer/COMMENTARY.md) | 64: all 18 testimonia and 46 of the 770 items of the apparatus | Glosses (such as *pestem i. amorem Chryseidos*), parallels in Homer and the Latin poets, borrowings in later works. |
| [Plessis](4-plessis/COMMENTARY.md) | 44 of 286 | Mainly references identifying the persons by the line of the *Iliad*, and parallels in the Latin poets. |
| [Baehrens](3-baehrens/COMMENTARY.md) | 14 of 784 | Very little, as the apparatus is almost entirely readings and conjectures. |

[notes.md](notes.md) puts them together verse by verse,
following the rows of [concordance.md](concordance.md):

- A verse begins with its number and text in The Latin Library; "79a",
  "79b" are verses that The Latin Library does not have, after the
  verse that precedes them in the editions.
- Then come, as a list, [2] Lemaire (Wernsdorf's numbers), [3]
  Baehrens, [4] Plessis and [6] Vollmer, each with its own number and
  text of the verse ("—" where it does not have the verse) and the items
  of its `COMMENTARY.md` on that verse nested under it.  The editions
  are marked "[2]" rather than "2." so that Markdown does not renumber
  them from 1.
- An item's label is left out where it is only the number of the verse
  above it; it is kept for a range of verses (given at the first of
  them) and for Lemaire's "(cont.)", a note continued from the previous
  page.
- Under [4] Plessis and [6] Vollmer, after the items, come the rows of
  the edition's index (`INDEX.tsv`) that cite the verse, as
  "form (headword): description"; the translations add the translated
  headword ("form (headword; headword-en): description").  A row citing
  a range of verses is given at the first of them, and one citing
  several verses at each of them, but only at the first of consecutive
  ones (Plessis's PRIAMUS "982,983" at 982).  The cross-references,
  without a verse, are left out.

It is built by `make notes` in this directory
([scripts/notes.py](scripts/notes.py)) from [ilias.txt](ilias.txt),
[concordance.md](concordance.md), the verse tables (`NNN-ilias.md`)
and `COMMENTARY.md` of the four editions, and the `INDEX.tsv` of
Plessis and Vollmer, and rebuilt whenever they
change, so it is not corrected by hand; corrections go into the
editions' files.

- The rows follow the concordance, including its rows "—"; each
  edition's number of the verse is taken from its cell, and the text
  from the row of its NNN-ilias.md with the same verse and page.
- A commentary item goes to the verse of its label: Lemaire's labels
  give the verse of The Latin Library ("(LL n)"), and his "(cont.)" goes
  with the last note of the previous page; the numbers of Baehrens,
  Plessis and Vollmer are looked up in their concordance columns.
- The verses of the indexes are the editions' own numbers and are
  looked up in the same way, except Plessis's 873 and 874, which he
  numbers in his order while his concordance column follows The Latin
  Library there (see [4-plessis/README.md](4-plessis/README.md)); they
  are swapped.  Vollmer's 791, which his text does not print, goes to
  the row of The Latin Library's 791.

## Iliad

[iliad.md](iliad.md) is built by `make iliad` in this directory
([scripts/iliad.py](scripts/iliad.py)) from the Margin column of Vollmer's
[002-ilias.md](6-vollmer/002-ilias.md) and the book headings of
[ilias.txt](ilias.txt), and rebuilt whenever they change, so it is not
corrected by hand.

- Only the verses with a line of the *Iliad* or a dash in the margin
  are listed, in Vollmer's order, under the book of The Latin Library;
  a verse he moves back across a book (790 after 794) stays in the
  later book.
- The lines are given as book.line: his Greek book letter, printed
  where the book changes and on the first verse of most pages, is
  carried on and turned into a number ("Α 8" → "1.8"; "148. 369" in
  book 18 → "18.148, 18.369"); a letter after a line applies only to
  the lines after it in the same margin ("425 Ο 11" in book 14 →
  "14.425, 15.11", and the next verses stay in book 14); a letter alone
  gives no line and is left out.
- What the marks mean is set out at the top of iliad.md and in
  [6-vollmer/README.md](6-vollmer/README.md).

## Books

Each book is defined by its first verse and runs up to the verse before
the next book.  The first verses follow the Portuguese translation, which
is based on Scaffai's edition, and were checked against The Latin Library
text (see [Structure](../README.md#structure) in the main README).  Book
15 begins at 790, not at 792 as in the translation, since 790 already
renders *Iliad* 15
([alignment.tsv](../commentary/alignment.tsv)); the editions under
[Book divisions](#book-divisions) all begin it there.

| Book | First verse | Summary |
|---|---|---|
| 1 | 1 | Invocation.  Apollo sends a plague for the wrong done to his priest Chryses; on Calchas' advice Agamemnon gives Chryseis back but takes Briseis from Achilles.  Pallas stops Achilles from drawing his sword; Thetis asks Jupiter to avenge him; Juno's complaint is settled by Vulcan. |
| 2 | 111 | Jupiter sends Sleep to Agamemnon, who calls the leaders to council.  Ulysses strikes Thersites with the sceptre; Nestor recalls the omen of the serpent at Aulis.  Catalogue of the Greek ships; Iris warns Priam, and Hector leads out the Trojans and their allies, listed by name. |
| 3 | 252 | Paris shrinks from Menelaus and is rebuked by Hector.  A truce is sworn and the two fight; Menelaus' sword breaks, he drags Paris by the helmet, and Venus carries Paris off in a cloud.  Helen reproaches Paris; Menelaus searches the field and Agamemnon demands Helen back. |
| 4 | 344 | Pandarus breaks the truce by wounding Menelaus, who is healed by Podalirius.  General battle, with single kills on both sides. |
| 5 | 389 | Diomedes' exploits with the help of Pallas: he kills Phegeus and Pandarus, fells Aeneas with a stone and wounds Venus, who flees to heaven; Apollo saves Aeneas.  Hector and Agamemnon drive back the enemy in turn; Sarpedon kills Tlepolemus; Pallas wounds Mars, who complains to Jupiter. |
| 6 | 538 | Ajax kills Acamas and Menelaus captures Adrastus.  Hector goes to the city and has Hecuba pray to Minerva.  Glaucus attacks Diomedes, who warns him off; they exchange shields and part. |
| 7 | 564 | Hector with Andromache and the infant Astyanax.  Hector challenges the Greek leaders; the lot falls to Ajax, and their duel is broken off at nightfall; recalling Hesione, they exchange a sword and a belt.  Agamemnon rejects the Trojan offer to give back Helen; the Greeks burn their dead and fortify the camp. |
| 8 | 650 | Jupiter forbids the gods to fight and weighs the fates on Ida.  Hector drives the Greeks back; Diomedes kills Agelaus; Teucer's arrows kill Gorgythion and Hector's charioteer until Hector fells him with a stone.  The Greeks are shut in their camp and the Trojans spend the night on the plain. |
| 9 | 686 | On Nestor's advice envoys are sent to Achilles, who refuses the gifts and Briseis. |
| 10 | 696 | Diomedes and Ulysses go out by night, capture the Trojan spy Dolon, learn the Trojan plans and kill him; they kill Rhesus in his sleep and take his Thracian horses. |
| 11 | 741 | Agamemnon kills Antiphus, Pisander and Hippolochus and attacks Iphidamas; wounded in the hand by his brother, a son of Antenor, he kills him.  Hector attacks; Paris wounds Eurypylus in the thigh. |
| 12 | 758 | The Trojans storm the Greek wall; Hector breaks the gate with a stone and the Greeks flee to the ships. |
| 13 | 772 | Neptune strengthens the Greeks.  Idomeneus kills Asius, Hector kills Amphimachus, Alcathous falls, Deiphobus kills Ascalaphus. |
| 14 | 779 | Ajax fells Hector with a stone and the Trojans wash him in the Xanthus.  The battle resumes with more kills. |
| 15 | 790 | The Trojans press on (verse 791 is missing); the Greeks are driven over the wall and ditch to the ships; Hector calls for fire, and Ajax alone defends the ships. |
| 16 | 805 | Patroclus, in the arms of Achilles, routs the Trojans and kills Sarpedon.  Hector challenges him as Achilles; Apollo reveals who he is, and Hector kills him and takes the armour. |
| 17 | 836 | Ajax protects the body of Patroclus. |
| 18 | 839 | Antilochus brings the body to the camp.  Achilles' grief and vow of revenge on Hector.  Thetis asks Vulcan for new armour; description of the shield. |
| 19 | 892 | Achilles enters the battle with Juno and Pallas.  Aeneas meets him and is saved by Neptune, with praise of the line of Augustus that descends from him.  Achilles drives the Trojans into the Xanthus. |
| 20 | 911 | Venus and Apollo rouse the Xanthus against Achilles; Juno comes to his aid with fire, and the gods fight among themselves.  Achilles drives the Trojans back inside the walls. |
| 21 | 931 | Hector alone goes out against Achilles, is seized by fear and flees round the walls; simile of a dream. |
| 22 | 944 | Priam and Hecuba watch from the walls.  Pallas, in the likeness of Deiphobus, deceives Hector.  Duel and death of Hector; Achilles refuses his plea for burial and drags the body round the walls to the ships. |
| 23 | 1004 | Funeral of Patroclus; Hector's body is dragged round the tomb.  Funeral games: foot race, wrestling, boxing, discus and archery. |
| 24 | 1015 | Troy mourns Hector.  Priam goes to Achilles and ransoms the body; Hector's pyre, where Andromache tries to throw herself into the flames.  Epilogue: the poet addresses Calliope, the Muses, Pallas and Phoebus. |
