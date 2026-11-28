# Site templates

Jinja2 templates and static assets used by [build.py](build.py) to
generate the static site published to GitHub Pages.  The site is built
in stages; at present it publishes the poem book by book, the Latin
of The Latin Library ([../texts/ilias.txt](../texts/ilias.txt)) with
the translations and commentary of [../commentary/](../commentary/README.md)
and the readings of [../reading/](../reading/README.md),
the transcriptions of the four
editions in [../texts/](../texts/README.md) and their English and
Japanese translations in [../translations/](../translations/README.md),
and the overview of the editors' views, [../texts/OVERVIEW.md](../texts/OVERVIEW.md), with its
translations.

file|description
----|----
[base.html](base.html) | page skeleton shared by all pages: sidebar, main column and footer (with the link to the repository on GitHub)
[_sidebar.html](_sidebar.html) | sidebar: the contents of the poem with the numbers of the books, always shown, then the proper names, then the overview (with its numbered sections on its own pages), then the editions and their files, with the printed pages of the current file; the files link to the variant of the current page (the transcription, or the English or Japanese translation)
[_lang_tabs.html](_lang_tabs.html) | tabs under the title of a page in English and Japanese only (the landing pages, the edition pages, the contents of the poem, the proper names), from its `alternates`
[index.html](index.html) | landing pages: `index.html`, "About the poem" from the root [README.md](../README.md), the poem, then the introduction of the overview and the list of editions from the top of [texts/README.md](../texts/README.md), then the English Wikipedia article, the Portuguese translation and the Greek *Iliad* (Monro and Allen, from Perseus) from the References of the root README (`LANDING_REFERENCES` in build.py; its links to its own sections lead to it on GitHub); `index-ja.html`, the same in Japanese from [translations/ja/README.md](../translations/ja/README.md); the headings of the poem and the overview link to their pages (in translations/ja/README.md the heading is the link, `## [概説](OVERVIEW.md)`; in English the paragraph of texts/README.md, which begins with the link to OVERVIEW.md, is reworded without it); both end with the license (CC0 1.0, from `UI` in build.py), which places no restriction on the transcriptions and translations
[edition.html](edition.html) | per-edition pages (`texts/NAME/index.html` and its Japanese `index-ja.html`, the name of the edition without the number of the Internet Archive list: `texts/lemaire/`): the edition's README up to its Files section, and the full contents of its scan
[text.html](text.html) | per-file pages (`texts/NAME/NNN-SECTION.html`; the number keeps the order of the files in the book): one section file of an edition, with its translations in `NNN-SECTION-en.html` and `NNN-SECTION-ja.html`
[names.html](names.html) | all the proper names (`ilias/names.html`, `ilias/names-ja.html`) from [../commentary/PROPER_NOUN.tsv](../commentary/PROPER_NOUN.tsv), each with the books it is found in
[poem.html](poem.html) | the contents of the poem (`ilias/index.html`, `ilias/index-ja.html`): a table of the books with their verses and the summary in a line from [../commentary/BOOKS.tsv](../commentary/BOOKS.tsv)
[ilias.html](ilias.html) | the poem, a book per page (`ilias/01.html`), with its English and Japanese translations and commentary in `ilias/01-en.html` and `ilias/01-ja.html`, and the readings in `ilias/01-en-reading.html` and `ilias/01-ja-reading.html`
[overview.html](overview.html) | the overview of the editors' views (`overview.html`) from [texts/OVERVIEW.md](../texts/OVERVIEW.md), with its translations in `overview-en.html` and `overview-ja.html`
[static/](static/) | CSS copied as-is into `dist/assets/`
[deploy.sh](deploy.sh) | publishes `dist/` to the `gh-pages` branch

## What build.py reads

- **Languages**: the site is English, with a Japanese landing page,
  `index-ja.html`; the two landing pages link to each other (`hreflang`
  and tabs under the title: English, Japanese; 英語, 日本語).  The words of the site itself are in
  `UI` in build.py.  On a Japanese page the sidebar and the footer are in
  Japanese: the names of the editions are the link texts of the list in
  translations/ja/README.md, and the sections of their files the
  headings of the Japanese translations (`# Lemaire: 本文と注釈`).
  Each edition also has a Japanese page, `texts/NAME/index-ja.html`,
  linked with its English page in the same way (the tabs are in
  [_lang_tabs.html](_lang_tabs.html)): the overview from
  translations/ja/EDITION/README.md (its bibliographic section without
  the heading, then the overview), and the same contents of the volume
  as the English page, whose titles stay in Latin and English (marked
  `lang="en"`), under Japanese headings.  From a Japanese page, links
  to an edition lead to its Japanese page.
- **Translations**: each section file has two more pages, its English
  and Japanese translations from translations/{en,ja}/EDITION/
  (`003-ilias-en.html`, `003-ilias-ja.html`), with the sidebar and the
  footer in the language of the translation.  Tabs above the text link
  the three pages (Latin, English, Japanese; ラテン語, 英語, 日本語), and a
  small script carries the printed page in view over as the anchor
  (`#p-5`), since the three share the page marks; the `hreflang`
  alternates name the Latin, English and Japanese pages.  The sidebar, the pager
  and the contents of a Japanese edition page link to the files in the
  same variant: the Latin from an English page of the site, the
  translation from a translation or from a Japanese page.  A
  translation is processed like its original (the verse tables, which
  the translations keep in Latin with a column Translation after the
  Text, shown after the verse, and under it on a narrow screen; page
  marks, misprints, and the notes
  of the transcriber); its opening note, which
  names its original in the repository ("English translation of …;
  see …", "… の日本語訳。… を参照。"), is dropped, and a line says that
  the translation is a draft checked only in its names and the items of
  the proofreading logs.
- **The poem**: texts/ilias.txt, the Latin of The Latin Library
  divided into 24 books (`## N`), and the translations with
  commentary in commentary/{en,ja}/NN/ are pages like the three of a
  section file, a book each (`ilias/01.html`, `ilias/01-en.html`,
  `ilias/01-ja.html`), with the same tabs, listed first in
  the sidebar under "Commentary and reading" (解説・読解) as the
  numbers of the books, shown on every page; the heading links to the
  contents of the poem
  (`ilias/index.html`, `ilias/index-ja.html`): a table of the books,
  their verses and their summaries in a line (commentary/BOOKS.tsv).  The Latin page is a table of the verses with their numbers, without a head;
  a translation has the summary of the book (its README.md), then each
  section file (`NNNN.md`): its heading (`### 1–8 (*Iliad* 1.1–7)`,
  with the anchor `#s1`), its verses as a table without a head, with the Latin as the
  file quotes it, macronized (see [../macron/](../macron/README.md)),
  and the translation without its parentheses, and the commentary;
  only the Latin page keeps the spelling of ilias.txt.  Every verse has the anchor `#v` and its number on the
  three pages, its number links to it, and the tabs carry the verse in
  view over.  The editorial signs of The Latin Library (`<que>` a word
  supplied, `<>` the missing verse 791, `*…*` and a final `*` a doubtful
  reading) are kept and highlighted, with their meaning in their title
  and in the footer.  A line above a translation says how the
  translation and commentary were made and links to
  commentary/README.md on GitHub; it replaces the draft note of the
  editions.  The other files of commentary/ (the records of the work)
  are not published, except the proper names below.
- **The readings**: the readings of the Latin in reading/{en,ja}/NN/,
  with the same section files as the commentary, are two more pages of
  each book (`ilias/01-en-reading.html`, `ilias/01-ja-reading.html`),
  so that the tabs are five: Latin, English (commentary), English
  (reading), Japanese (commentary), Japanese (reading) (ラテン語,
  英語（解説）, 英語（読解）, 日本語（解説）, 日本語（読解）).  Each section has the same heading and anchor (`#s1`)
  as in the commentary, and beside the heading a link to the same
  section of the commentary ("Commentary →", 解説 →), which links back
  in the same way ("Reading →", 読解 →).  Each group of verses
  (`#### Lines 4–5`) becomes a table of its Latin without a head, with
  the anchors of the verses and the translation of each verse from the
  same section of the commentary, then its reading; the subheading is left
  out.  A line above says how the readings were made and links to
  reading/README.md on GitHub.  The row of tabs scrolls on its own
  when it is too wide for the screen.
- **Proper names**: the table of each book in
  commentary/{en,ja}/PROPER_NOUN.md (`## Book N`, `## 第N巻`) ends the
  page of the commentary of that book, under the heading "Proper
  names" (固有名詞, `#names`), each row
  with an anchor from its Latin, or its English where it has none
  (`#n-achilles`, numbered `#n-acamas-2` for a namesake in the same
  book), the same in both languages; in English "commentary 1–8" is
  shown as "c. 1–8", like "v. 5".  The Latin of each row, or the
  English where it has none, links to its row among all the names
  below.  Its locations link to the verse
  (`#v`), the section (`#s`) or the summary (`#summary`) on the same
  page.  All the names, a row per person, place or word
  (commentary/PROPER_NOUN.tsv), are a page of their own in each
  language (`ilias/names.html`, `ilias/names-ja.html`), "Proper names"
  (固有名詞) in the sidebar after "Commentary and reading": each row
  has an anchor from its Latin (`#achilles`, `#acamas-2`), which the
  links of the descriptions to other rows use, and the numbers of the
  books where it is found link to its row in the table of each book.
  On a phone each row of these tables becomes a block.
- **Overview**: texts/OVERVIEW.md, in Latin, and its translations in
  translations/{en,ja}/OVERVIEW.md are pages like the three of a
  section file (`overview.html`, `overview-en.html`,
  `overview-ja.html`), with the same tabs, listed in
  the sidebar ("Overview", 概説).  Its numbered sections have the same
  anchors in the three (`## 1. …` is `#s1`), listed in the sidebar on
  its pages and carried over by the tabs.  The opening note of a
  translation is dropped, and a link to texts/OVERVIEW.md leads to the
  Latin page; the overview links only to the files of the editions.
  There is no draft note.

- **Editions**: the four directories of texts/; each edition's name is
  the heading of its README.md, and its files, with their sections and
  printed pages, are the rows of its INDEX.md.
- **Edition pages**: the README.md of each edition up to `## Files`,
  i.e. the bibliographic paragraph and the overview (`## The edition`),
  with the link to the scan on the Internet Archive; then the contents
  of the volume, like those of a book, from the section of the edition
  in [../src/INDEX.md](../src/INDEX.md): its title, the number of pages
  of the scan, and an entry for each row with its first printed page,
  the parts not published included.  The rows that belong to the scan
  (leaves without a printed page, blank pages, title pages, half-titles
  of sections, and of a part where its row lists the pages after it),
  the remarks on the scan (PDF pages, blank versos, the
  text layer) and the bold of INDEX.md are left out; an entry published
  on the site links to the page of its file at its first printed page
  (`003-ilias.html#p-3`).  The sidebar lists only the published files.
- **Text pages**: the section files `NNN-*.md`, as built by `make join`
  in texts/.  The title is the file's heading and the source note its
  first paragraph, without the sentence on how it was generated.
  - `<!-- p. N (NNN) -->` becomes a page mark with the anchor `#p-N`
    (`#p-515`, `#p-xli`; `[453]` is `#p-453`), listed in the sidebar.
  - The verse tables are rewritten for reading, without what the
    repository adds to the books (see
    [Added information](../texts/README.md#added-information)): the
    source's Verse column (the numbering of The Latin Library) and the
    Printed column give way to a column **Verse** with the edition's own
    number of every verse.  For Lemaire and Baehrens it is the counted
    Wernsdorf or Baehrens column; Plessis and Vollmer number as The Latin
    Library, so it is the printed number where there is one (as printed:
    `[109]`, `[245 bis]`, Vollmer's 958 at the verse he moves before 957)
    and otherwise the source's Verse.  A number printed in the book
    (every fifth verse) is in bold.  The margins come first: Book
    (Baehrens's right margin) and **Homer** (Vollmer's left margin, the
    source's Margin column, the lines of the *Iliad*).  So the "Verse" of
    the site is not the Verse of the source.  Where neither gives the
    edition's own number, `OWN_NUMBER_FIXES` in build.py does: Plessis
    prints The Latin Library's 874 before 873 and numbers them in his
    order (873 *Nereidas*, 874 *Tritones*), as his index shows.  As an
    exception, Baehrens's Book has "I" at the first verse
    (`BOOK_ADDITIONS`), though he numbers the books only from II.
    The tables have no head, except Vollmer's, which keeps one with
    only "Homer" over his margin and the other headers empty.
  - The row of each verse has the anchor `#v` and its number
    (`#v123`, `#v245bis`; the first row only, where a verse is printed
    twice), and its number links to it as a permalink, like the page
    marks.  Every cell has the class `col-` and the header of its
    column (`col-verse`, `col-text`, `col-homer`, …).
  - An item continued from the previous page ("(cont.)") is joined to
    the last item of that page, as befits an electronic edition, so
    the joined text comes before the mark of its page; a word broken
    by a hyphen across them is joined.  The translations have no
    "(cont.)": they put such an item whole on its first page.
  - The other additions: "(LL n)" in Lemaire's note labels is dropped;
    the title before Lemaire's text ("Title: …", set as a
    title) and the two notes of the transcriber (Plessis p. 2, Vollmer
    p. X) are set apart from the text of the book.
  - `{{printed|fixed}}` (`{{printed\|fixed}}` in a table row), a
    misprint in the original (see the READMEs of the editions), shows the
    corrected form highlighted, with the printed form in its title (the
    tooltip on hover), or "Missing in the original edition" when the
    printed side is empty, i.e. the book omits it.
  - `\<` is a literal `<` (Python-Markdown does not take it as an
    escape).
  - A block of short lines (quoted verse) keeps its line breaks; a block
    of long lines is wrapped prose.

The numbers that prefix the editions in the repository (their items
in the [Internet Archive](../README.md#internet-archive) list of the
root README) are internal and not shown: the URLs leave them out, the
list of editions on the landing page names each edition by the heading of its README instead of
its directory, and "(item N of the Internet Archive list)" is dropped
from the READMEs.

Links to a file published on the site (an edition's README or section
file) are rewritten to its page.  Links to any other file of the
repository point to it on GitHub on the landing page (the Internet
Archive list of the root README) and are dropped elsewhere, keeping
their text.

## Build and deploy

Run in the root of the repository ([../Makefile](../Makefile)):

```bash
make build       # build the pages into dist/
make serve       # serve dist/ at http://localhost:8000
make deploy      # build, then push dist/ to the gh-pages branch
make clean-dist  # remove dist/
```

`deploy.sh` checks out the `gh-pages` branch into `.gh-pages-worktree/`
via `git worktree`, replaces its contents with `dist/`, and commits and
pushes.  It is a no-op when there is nothing to deploy.  The branch is
created on the first `make deploy`; then, in **Settings → Pages** on
GitHub, set **Source** to `Deploy from a branch` and **Branch** to
`gh-pages` / `/ (root)`.
