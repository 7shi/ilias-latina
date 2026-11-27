# Plan for the commentary

Notes for the next session.  Read README.md, this file,
commentary/README.md, texts/README.md and src/README.md first.

## Current state and next work

The work is complete in content.  Two more steps come before it is
published; how each is done is to be settled with the user first:

1. Macrons in the Latin, marking the long vowels, with consonantal u
   written v.  This is done only in the Latin of the translations and
   the readings, English and Japanese (commentary/{en,ja}/NN/ and
   reading/{en,ja}/NN/): the verses quoted in their section files and
   the words cited from them, and the Latin of the proper names
   (commentary/{en,ja}/PROPER_NOUN.md and commentary/PROPER_NOUN.tsv).
   The Latin page of each book shows the text of The Latin Library as
   it is, which stays the base text (see [Rules](#rules)); only the
   spelling changes, never a word.  English names keep their English
   forms (Jupiter, Ajax, Ulysses).  The anchors of the proper names
   (`#vlixes`, `#n-achiui`) stay as they are: the build takes them from
   the Latin brought back to the spelling of The Latin Library, without
   macrons and with U written V and v written u, which is mechanical
   where the other way is not.

   The marked text is made in [macron/](macron/README.md), which gives
   the spelling (that of the *Oxford Latin Dictionary*, Ørberg and
   Wheelock).  Done: the output of the Latin Macronizer
   (macron/ilias-auto.txt), and the review recorded in
   macron/REVIEW.tsv of the verses it could not scan, the forms it did
   not know and book 1.  Next: books 2–24 read through in the same
   way, then the Latin of the commentary, the readings and the proper
   names replaced from macron/ilias.txt.
2. A review of the Japanese translation by other models, for wording
   that is correct but hard to follow.  The reading of book 1 found
   such places: in its summary, "笏を執るアトリデス、アガメムノン" read
   as two people (ead0876, where the English had the same fault and
   was corrected too), and 敵手 for someone the speaker is not
   fighting suggested the Trojans (428f2dc, in the commentary and the
   readings of four books).  Similar places are likely throughout the
   commentary and the readings.  What is found is reported first and
   corrected after the user agrees, in the English as well where the
   cause is there.

Then it is published: `make deploy` (the first run creates the
`gh-pages` branch), the setting of GitHub Pages, and pushing `main`,
which is ahead of `origin/main`.  These wait for the user's
instruction.

What is done:

- **The texts**: the four editions (Lemaire, Baehrens, Plessis,
  Vollmer) transcribed in ocr/ and texts/ and proofread against the
  page images, with their English and Japanese translations in
  translations/, which remain drafts outside the names and the items
  reviewed.
- **The commentary**: the English and Japanese translations with
  commentary in commentary/, complete and checked in all 24 books.
  Reviewed names and notes have been carried over to the edition files
  (the Latin in ocr/, from which texts/ is built, the translations in
  translations/), and the derived notes and local Greek context have
  been rebuilt.  The checks and decisions, including the review of the
  reported draft differences, are in
  [English proofreading](commentary/en/PROOFREADING.md) and
  [Japanese proofreading](commentary/ja/PROOFREADING.md#reviewing-the-reported-draft-differences).
- **The known-to-unknown method**
  ([commentary/METHOD.md](commentary/METHOD.md)): the commentary has
  been checked with it in all 24 books, in English and Japanese; and
  the Latin is read in the order of the verse in [reading/](reading/),
  apart from the commentary, in the
  [Japanese readings](reading/ja/README.md) and the
  [English readings](reading/en/README.md) of all 24 books, drafted by
  models and corrected by hand.  Their READMEs record the models and the
  corrections book by book, and [HARNESS.md](HARNESS.md) how they were
  drafted in an agent harness.
- **The proper names**: a table per book in
  commentary/{en,ja}/PROPER_NOUN.md and all of them in
  commentary/PROPER_NOUN.tsv (see [5. The proper names](#5-the-proper-names)).
- **The website**, described below.

## Website

Built in [templates/](templates/README.md), deployed like
dante-commentary (`make build`, `make serve`, `make deploy` in the
root; Jinja2 into `dist/`, pushed to the `gh-pages` branch), with a new
design and the index in a sidebar on the left.  The page bodies are
static HTML, so that they can be found by search engines.  It was built
in these steps:

1. The transcriptions of the four editions (texts/*/NNN-*.md),
   each edition with the overview from its README and the contents of
   its volume from src/INDEX.md.  The site shows only what the books
   print: the numbers of the Internet Archive list are left out of the
   URLs and names, the verse tables give each edition's own verse
   numbers instead of The Latin Library's (see templates/README.md),
   and GitHub is linked only as the repository.
2. A Japanese landing page, index-ja.html, beside index.html,
   from translations/ja/README.md, with the sidebar and the footer in
   Japanese.  Both landing pages end with the references (the
   Portuguese translation and the Greek *Iliad*) and the license.
3. A Japanese page of each edition, texts/NAME/index-ja.html,
   with the overview from translations/ja/EDITION/README.md and the
   contents of the volume under Japanese headings.
4. The English and Japanese translations of the files of each
   edition (`NNN-*.md` in translations/{en,ja}/EDITION/), each a page of
   its own beside the Latin (`NNN-*-en.html`, `NNN-*-ja.html`), linked
   by tabs above the text, with a line saying that the translation is a
   draft.  OVERVIEW.md is published on a page of its own.
   COMMENTARY.md, INDEX.tsv and notes.md, which are not printed in the
   books, are the working material from which the commentary was made,
   and are not published; nor are links between the pages of the
   editions and those of the poem, since the concordance of the verses
   was made only to relate the notes.  They are in the repository.
5. The poem book by book (`ilias/NN.html`), the Latin of The
   Latin Library with the English and Japanese translations and
   commentary (`NN-en.html`, `NN-ja.html`) and the readings
   (`NN-en-reading.html`, `NN-ja-reading.html`), linked by tabs and
   section by section, with the contents in `ilias/index{,-ja}.html`.
6. The proper names of each book
   (`commentary/{en,ja}/PROPER_NOUN.md`) at the end of its commentary,
   each location linked to the verse, the section or the summary; and
   all of them, a row per person, place or word
   (`commentary/PROPER_NOUN.tsv`), on `ilias/names.html` and
   `ilias/names-ja.html`, "Proper names" (固有名詞) in the sidebar after
   "Commentary and reading", the numbers of the books linked to the
   name in the table of each book, and the Latin of each book's row
   linked back to it.

## Completed workflows

The completed generation, translation, checking and propagation steps
are archived in [English DONE.md](commentary/en/DONE.md) and
[Japanese DONE.md](commentary/ja/DONE.md). Individual proofreading
decisions remain in the logs linked above.

## How the present state is built

Each step depends only on the ones before it.

### 1. The texts

- The Latin Library (LL, texts/ilias.txt) is the base text, with its
  numbering and book divisions (texts/books.tsv).
- The Portuguese translation (Almeida, Coimbra 2021, on Scaffai's
  edition), from a PDF the user has, is extracted and paired with LL
  line by line by `make pt` in src/ (tmp/ilias_la_pt.txt, not
  committed); `make check-pt` confirmed that the pairing holds
  throughout, and src/PORTUGUESE.md records the places where the
  translation departs from LL (75–76 and 100–101 transposed, 827a,
  864, 890).  The book divisions of texts/books.tsv follow it, except
  book 15 (see texts/README.md, Books).
- The four editions (Lemaire, Baehrens, Plessis, Vollmer) are
  extracted by the scripts in src/, once, into texts/, and proofread
  against the page images (texts/PROOFREADING.md).  texts/concordance.md
  relates their verses to LL.
- Their English and Japanese translations (`ilias-{en,ja}.md`,
  `COMMENTARY-{en,ja}.md`, `index-{en,ja}.md`, …) remain drafts outside
  the names and individual items reviewed in commentary/ja/PROOFREADING.md.

### 2. The indexes

- Plessis and Vollmer have indexes of proper names (Lemaire and
  Baehrens have none).  Their NNN-index.md is compared letter by letter
  with the page images (texts/PROOFREADING.md, step 8) and turned into
  INDEX.tsv: headword, verse, form and description (see the README of
  each edition).
- translations/{en,ja}/EDITION/INDEX.tsv are made from INDEX.tsv and
  the translations of NNN-index.md by texts/scripts/index_translations.py.
- `make notes` in texts/ places the verses of the editions, their
  commentaries and the rows of their indexes side by side, verse by
  verse, in texts/notes.md and translations/{en,ja}/notes.md.

### 3. The data for the commentary

In commentary/, made by hand or once from translations/en/notes.md and
corrected by hand from then on (see commentary/README.md):

- alignment.tsv: the lines of the *Iliad* each verse renders
  (`make homer` in src/ downloads the Greek, not committed); it has
  been reviewed book by book against the Greek;
- commentary-en.tsv and commentary-ja.tsv: the English and Japanese
  notes of the editions that apply to the text of LL, with matching
  rows and columns;
- index-en.tsv and index-ja.tsv: the English and Japanese rows of the
  indexes of Plessis and Vollmer at their verses, with the Latin
  headword, translated headword (`headword-en` or `headword-ja`),
  quoted form and description in columns of their own.

### 4. The sections

`make greek` in src/ builds tmp/greek.md from LL, alignment.tsv
and commentary-en.tsv: the sections of the poem, each with its verses,
the lines of the *Iliad* they render, the notes that apply and the
Greek.

The subsequent generation, checking and propagation workflow is recorded
in [English DONE.md](commentary/en/DONE.md#generation); the Japanese
translation and checking workflow is recorded in
[Japanese DONE.md](commentary/ja/DONE.md#translating-into-japanese).

### 5. The proper names

- commentary/en/PROPER_NOUN.md and commentary/ja/PROPER_NOUN.md: a
  table per book (`## Book N`, `## 第N巻`) of the names in its
  commentary, with the Latin, the English (and the Japanese), a
  description and the locations in that book.  The two have the same
  rows in the same order, with the same Latin and English.
- commentary/PROPER_NOUN.tsv: all the names, a row per person, place
  or word, made once by a script from the two tables (the rows of the
  same name in different books grouped) and merged by hand: the
  descriptions combined, the English forms made consistent (Troes
  "Trojans / Trojan", Vlixes "Ulysses / Odysseus"), namesakes kept
  apart (Acamas, Atrides, Xanthus …), and the rows of the same person
  under different headwords linked to each other in their descriptions
  (`[Aiax](#aiax)と同一人物`, also the Greek names such as Zeus and
  Iuppiter).  It is corrected by hand from then on, not regenerated.
- The build checks that every location lies in its book, that every
  row of the TSV is found in the tables of the books in its `refs`, and
  that every link in a description has its row.  The anchors come from
  the Latin, or the English where there is none (`#n-achilles` on the
  book pages, `#achilles` on the names page).

## Correcting the data

- A note in commentary-en.tsv or commentary-ja.tsv that seems wrong
  is checked against the original in the edition's `NNN-ilias.md` (and the page images if the
  text itself is in doubt) before the translation follows or departs
  from it.  The notes are translations of the editions' Latin
  (or French) notes, and the bracketed glosses of a lemma were added
  in the drafts, not by the editors (see the
  [individual note example](commentary/en/PROOFREADING.md#individual-note-example)).
  A note is corrected only where its English or Japanese
  differs from the original; an original that is itself mistaken or
  open to question is left as it is, since the translation does not
  have to follow it.  When the user agrees, it is corrected in every
  affected copy: commentary-{en,ja}.tsv, the edition's
  `NNN-ilias.md` and `COMMENTARY.md` in translations/{en,ja}/; then
  `make notes` in texts/. Sections translated after the wrong note are corrected too.
- An index row that seems wrong is checked in the edition's NNN-index.md
  and NNN-ilias.md (the page images as a last resort) and reported.  It is
  marked `{{printed|fixed}}` in the page file of the index in ocr/ (then
  `make join` in texts/) and in its translations, without
  braces in INDEX*.tsv, and by hand in commentary/index-{en,ja}.tsv; then
  `make notes` in texts/.
- A name corrected in the commentary is corrected in the tables of its
  book in commentary/{en,ja}/PROPER_NOUN.md, in both languages, and in
  its row of commentary/PROPER_NOUN.tsv (its forms, description and
  `refs`).  Changing the Latin or English of a row changes its anchor,
  so the links to it in the descriptions of the TSV follow; `make
  build` reports any that no longer resolve.
- The translations of the editions' files remain drafts outside the
  checked items. Other draft differences are reported before correction;
  completed decisions are kept in the English and Japanese proofreading
  logs linked above.

## Rules

- Files are written in English, conversation is in Japanese.  "book 1"
  for a book; a line of the *Ilias Latina* is a verse, a line of the
  *Iliad* a line.
- LL stays the base text, with its numbering and book divisions
  (texts/books.tsv is not changed).  Arranging the editions into a
  text of our own would make a new edition; their differences go into
  the notes.
- The Portuguese translation is not in the public domain: it is only a
  guide to the book divisions and an aid for checking the content, and
  of it only src/PORTUGUESE.md, with short quotations, is published.
  The translation is made without consulting it and is compared with
  it only when finished; an error found is corrected from the Latin
  and the notes, not from its wording.
- A script extracts a source only once; later corrections are made in
  the output files, never in the scripts, and `make` does not rebuild
  an existing file.  The exception is the derived files rebuilt by
  `make` in texts/ (notes.md, notes-en/ja.md, iliad.md), which are not
  corrected by hand.
- File names: a file a reader or a model is meant to read is in
  capitals (README.md, PLAN.md, COMMENTARY.md, INDEX.tsv, the
  instructions such as ONESHOT.md), as is one the website publishes
  (OVERVIEW.md, PROPER_NOUN.md, PROPER_NOUN.tsv, BOOKS.tsv).  A file
  made or kept along the way, as input to a script or as context for a
  model, is in lower case (ilias.txt, books.tsv, concordance.md,
  iliad.md, notes.md, alignment.tsv, commentary-en.tsv, index-en.tsv),
  even where it is corrected by hand; so are the numbered files of the
  texts, the commentary and the readings.
- The translations (`-en.md`, `-ja.md`) follow their originals one for
  one; a correction to an original is made in its translations too.
- Notation: hands as each edition prints them; a literal `<` is `\<`,
  `|` in a table `\|`.  Ask the user before settling a notation.
- Check facts in the sources before writing them, and mark conjectures
  as such.  Modern editions and commentaries (Scaffai, Kennedy,
  Perkins, Falcone & Schubert, Green) may be cited, not copied.
- The spelling of the English is American.
- The root README does not mention tmp/ or download steps, and lists
  as requirements only uv, make, curl and poppler-utils.
- Page images are a last resort: `ocr/<edition>/NNN.jpg` or
  `tmp/<number>-<id>/NNN.jpg` (150 dpi, NNN = PDF page; Vollmer p. 1 =
  PDF 159), or render with
  `pdftoppm -r 300..600` and crop with Pillow.
- Problems are reported first; nothing is edited until the user asks.
  Commit only after the user has reviewed, with /commit (staged files
  only).  The generated files, the corrections of the translation and
  the commentary (with the corrections of index-en.tsv they entail), and
  the corrections of the data in texts/ are committed separately.
  Do not restore or fix tracked files that look changed or missing;
  ask first.
