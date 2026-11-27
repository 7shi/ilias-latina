# Commentary

An English translation of the *Ilias Latina* with a commentary, made
with an LLM section by section from the text of The Latin Library, the
notes of the editions that apply to it and the Greek of the *Iliad*,
and a Japanese translation made from the English.

GPT-6 Astra created the English translation and commentary, and Claude
Opus 5.5 structured the translation. The text was checked against the
Latin, the notes and the Greek. The translation and commentary are
complete and checked in all 24 books. [en/README.md](en/README.md)
describes the English
book directories (`en/01`–`en/24`), section files, summaries and
records of completed work and proofreading. Each book was committed first
as generated and then with the corrections, so that the history keeps
the two apart.

Its [proper-name table](en/PROPER_NOUN.md) records Latin names and
expressions, their English renderings, categories and descriptions, and
locations by book.

Gemini 3.8 Flash translated the English translation and commentary into
Japanese. The Japanese version is complete and checked in all 24 books,
in `ja/` (`ja/01`–`ja/24`).
[ja/README.md](ja/README.md) describes its corresponding section
files, summaries, proper-name table and records of completed work and
proofreading. Proper names are recorded book by book in
[ja/PROPER_NOUN.md](ja/PROPER_NOUN.md).

[PROPER_NOUN.tsv](PROPER_NOUN.tsv) brings the two tables together, a
row per person, place or word: its Latin (`la`, `—` where it has none),
English and Japanese names and descriptions, and the books it is found
in (`refs`). The rows of the same name in different books were merged
and their descriptions combined; namesakes keep a row each, and the
rows of the same person under different headwords link to each other
in their descriptions (`[Aiax](#aiax)`). The anchors are the Latin
headword, or the English, in lower case with hyphens.

GPT-6.1 Sol subsequently proofread the Japanese version, corrected
Japanese and English errors found during the review, organized both
proper-name tables and maintained the review records and directory
guides. The contributions are described in the production and review
sections of [en/README.md](en/README.md#production-and-review) and
[ja/README.md](ja/README.md#production-and-review).

## Policy

The translation with its commentary is meant to be read as an
abridged *Iliad* by a reader with no previous knowledge of the poem or
of Homer.  It follows the course of the story rather than the scholarly
interpretation of the Latin text.

- The commentary is an essay on each section as a whole, not a note on
  each verse: it tells what happens and what it means, how the passage
  retells the *Iliad* (what is kept, condensed, changed or added), and
  the persons, places and background the reader needs.  Verse numbers
  are given only where the reader would otherwise not find what is
  meant.
- Each verse is translated on its own line with its own words only,
  even where a sentence runs over and the English becomes less natural.
- Names of persons and peoples are given in the translation in their
  usual English forms from the Latin (*Vlixes* Ulysses, *Aiax* Ajax,
  *Iuppiter* Jupiter, *Priamus* Priam; *Grai* Greeks, *Danai*
  Danaans, *Achiui* Achaeans, *Pelasgi* Pelasgians, *Phryges*
  Phrygians).  Patronymics and names used as they are in English
  (Atrides, Pelides, Somnus, Pergama, Cytherea) are kept.  The
  commentary explains whom they mean.
- Where a note explains what a word or phrase means, the translation
  and the commentary follow it, even against a reading that seems more
  natural.  A parallel from another author, or an opinion that a note
  reports or disputes, does not decide the meaning; where the meaning
  remains uncertain, no reading is stated as fact.
- The reader sees only the verses and the commentary.  The notes and
  the Greek are given to the model to make the translation and the
  commentary accurate and are not reported: no parallels or references
  from them, and no mention of the notes, the editions or their
  editors, except where differing readings or identifications leave
  a person's identity uncertain. In those cases, the commentary gives
  both Plessis's and Vollmer's interpretations without choosing between
  them. Other matters of the transmission of the text (other readings,
  manuscripts, quotations by later authors) are left out.
- The Greek is not quoted; the *Iliad* is cited in English translation
  with its book and line.

## Generation

`make generate MODEL=...` in this directory ([scripts/generate.py](scripts/generate.py))
takes the sections of `../tmp/greek.md` (`make greek` in src/),
which begin at the lines of the *Iliad* in Vollmer's margin and at the
first verse of each book.  `BOOKS=1-3` limits the run to some books;
`VERSE=9`, for testing, generates only the section of verse 9, with
what context there is, and no summary.

- Each section is saved as `en/NN/VVVV.md` (NN the book, VVVV the first
  verse) under its heading: every verse quoted with its translation
  (`> N Latin`, then `> (translation)`), then the commentary.
- The model is given the whole previous section in `<previous>`; the
  first section of a book is given instead the summary of the previous
  book in `<summary>` (`en/NN/README.md`), which is made from the
  translations of a book once all its sections are there.  It is
  context for the model, not meant for reading.
- An answer is saved only when it quotes every verse of the section
  once, in order, with the Latin unchanged and a translation; otherwise
  it is asked again (`-r`, 3 times by default).  Existing files are
  skipped, so an interrupted run resumes where it left off.

## Alignment

[alignment.tsv](alignment.tsv) gives the lines of the *Iliad* that each
verse of The Latin Library renders, found by reading the verse against
the Greek.  Vollmer's margin gives only where the correspondences
begin; this gives them verse by verse.  It is made and corrected by
hand, and is data for scripts rather than for reading: it is meant to
be read together with the Greek, as `make greek` in
[src/](../src/README.md) does.  It has been reviewed book by book
against the Greek.

- Columns: `verse` (The Latin Library), `iliad`, `note`.
- `iliad`: book.line, ranges with "–", separate places with ", ", in
  the order of the verse; "—" for a verse with no Homeric counterpart,
  "?" after a correspondence that is uncertain.  A verse without a
  counterpart, or with only part of one, has here the lines it draws
  on or recalls elsewhere, so that their Greek is printed beside it.
  The line numbers are those of Monro and Allen, *Homeri Opera*, 3rd
  ed. (Oxford, 1908–1920), as downloaded by `make homer` in
  [src/](../src/README.md).
- `note`: only where the Latin differs from the Greek it renders
  (persons, numbers, who does what), where the alignment differs from
  Vollmer's margin.  Observations made in aligning, not taken from
  the editions.
- Only the Greek line numbers are kept here, not the Greek text.

## Commentary

The notes of the editions belong to their own texts, which in places
read differently from The Latin Library: at 11, for example, all four
editions read *Infestus*, and their notes explain it (= χολωθείς),
while The Latin Library has *infestam regi pestem*.
[commentary-en.tsv](commentary-en.tsv) keeps the notes that apply to the
text of The Latin Library, as curated context for translating it into
English.  It was made once from the items of the editions'
commentaries in [translations/en/notes.md](../translations/en/notes.md) (then
the English `COMMENTARY.md` files, before the rows of the indexes were put in it),
and is corrected by hand from then on; it is not rebuilt when the
editions' files change.

[commentary-ja.tsv](commentary-ja.tsv) contains the corresponding
Japanese notes, with the same rows and columns as commentary-en.tsv.
The notes were taken from the editions' Japanese drafts and adapted
to match the English excerpts, joined continuations and verse references.
The reviewed corrections have been carried over to the corresponding
edition files. Both TSVs are maintained by hand; neither is rebuilt
when the editions' files change. The completed Japanese review is
recorded in [ja/DONE.md](ja/DONE.md#translation-and-tsv-review) and
[ja/PROOFREADING.md](ja/PROOFREADING.md).

- Columns: `verse` (The Latin Library), `edition` (2 Lemaire, 3
  Baehrens, 4 Plessis, 6 Vollmer), `note`, in the order of the English notes.md.
  A note continued from the previous page ("(cont.)") is joined to the
  note it continues, and the label of a range of verses is kept at the
  start of the note ("432-433: …").
- A note is copied as it is when it applies to The Latin Library.  A
  note on a reading that The Latin Library does not have is left out
  (e.g. 47, *arbor* for *aer*).  A note that applies only in part is
  rewritten to fit, keeping the editor's words where possible and
  naming the edition's reading where it matters (e.g. 5, Plessis's
  *Ipsorum* for *Illorum*).
- The notes were chosen by comparing each edition's verse with that of
  The Latin Library and checking whether the words a note discusses
  are there, reading the full notes in the English `NNN-ilias.md` of the editions
  where the English notes.md cuts them.
- Wernsdorf's references to other verses of the poem are given in the
  numbering of The Latin Library, found by their content: his figures
  do not always follow his own numbering (at 28 his "v. 1012", *arat
  unguibus ora*, is 1017, his 1022).  References to the *Iliad* and to
  other works are left as they are.

## Index

[index-en.tsv](index-en.tsv) gives, verse by verse, the rows of the indexes
of Plessis and Vollmer (their English `INDEX.tsv` in translations/en/), for checking
the names of the translation and the commentary: whom a name,
patronymic or periphrasis means, and how the editors describe the
person.  It was made once from the editions' English `INDEX.tsv`, placing
the rows at their verses as `make notes` in texts/
([notes.py](../texts/scripts/notes.py)) does for
[translations/en/notes.md](../translations/en/notes.md), after the sections
had been generated and checked, and is corrected by hand from then on;
it is not rebuilt when the editions' files change.

[index-ja.tsv](index-ja.tsv) contains the corresponding Japanese rows
from the editions' Japanese `INDEX.tsv`, in the same order as index-en.tsv.
Its columns are `verse`, `edition`, `headword`, `headword-ja`, `form`
and `description`: the Latin headword, verse and quoted form are shared
with the English table; the translated headword and description are
Japanese. Reviewed names in both languages have been carried over to
the editions' index files. Both commentary index TSVs are maintained
by hand and are not rebuilt when those files change.

- Columns: `verse` (The Latin Library; "245a" a verse it does not
  have), `edition` (4 Plessis, 6 Vollmer), `headword`, `headword-en`,
  `form` and `description` as in the English `INDEX.tsv`: the headword in Latin
  and English, the form of the word in the edition's verse (empty where
  the verse does not have it) and the description in English.  The rows
  of a verse are in the order of the English notes.md: Plessis before
  Vollmer, each in the order of its index.
- A row citing a range of verses is at the first of them, though the
  word may be in a later one (184, *Tydides* in 185); a row citing
  several verses is at each of them, but only at the first of
  consecutive ones.  Cross-references, without a verse, are left out.
- Unlike the commentary note TSVs, both index TSVs keep all the rows,
  including those on a reading that The Latin Library does not have
  (151 *Pelasgi* for *Achiui*, 195
  *Nireus* for *Teucer*): the forms are the editions', and whether a
  row applies is judged in checking.

## Books

[BOOKS.tsv](BOOKS.tsv) gives the summary of each book in a line, in
English and Japanese (`book`, `en`, `ja`), for the contents of the poem
on the website.  Each line was written by Claude Opus 5.5 from the
summary of the book (`en/NN/README.md`, `ja/NN/README.md`), with the
names as the commentary spells them.
