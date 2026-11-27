# Translations

English (`en/`) and Japanese (`ja/`) translations of the files in
[../texts/](../texts/README.md), which holds only the Latin.  Each file
has the same path under `LANG/` as its original under `texts/`:

| Translation | Original |
|---|---|
| `LANG/EDITION/NNN-SLUG.md` | `texts/EDITION/NNN-SLUG.md`, the sections of the editions |
| `LANG/EDITION/COMMENTARY.md` | `texts/EDITION/COMMENTARY.md`, the notes on the interpretation |
| `LANG/EDITION/INDEX.tsv` | `texts/EDITION/INDEX.tsv`, the indexes of Plessis and Vollmer as tables |
| `LANG/overview.md` | `texts/overview.md`, the essay on the editors' views |
| `LANG/notes.md` | `texts/notes.md`, built by `make notes` in `../texts/` from the translations of `COMMENTARY.md` and `INDEX.tsv`; not corrected by hand |
| `ja/README.md` | "About the poem" in `../README.md` and the list of editions in `texts/README.md`: the text of the Japanese landing page of the website (`index-ja.html`) |
| `ja/EDITION/README.md` | `texts/EDITION/README.md` up to its Files section (the bibliographic paragraph and the overview): the text of the Japanese page of the edition on the website (`texts/NAME/index-ja.html`) |

The sections follow the originals one for one: the page markers
(`<!-- p. N (NNN) -->`, the printed page and the PDF page), headings,
paragraphs, footnotes and index entries, so that a passage can be found
in both.  An item that runs on to the next page, where the original
continues it as "(cont.)", is translated whole on its first page, so
that it is not cut in the middle of a word or a sentence (except in
Plessis, whose "(cont.)" is not a continuation).  In the texts (`NNN-ilias.md`) the Latin of the verse tables
is kept verbatim, with a translation of each verse added (below), and
the apparatus and notes are translated.  The originals of
the sections are rebuilt from the page files in [../ocr/](../ocr/README.md);
the translations are not, so a correction there is carried into them by
hand (`ocr/scripts/txtsync.py` lists the places).  See
[../texts/README.md](../texts/README.md#translations) and the README of
each edition for details.

## Translations of the verses

The verse tables of `NNN-ilias.md` have a column **Translation** after
the Text, with a translation of each verse of the edition.  It is based
on the translations of the verses of The Latin Library (LL) in
[../commentary/](../commentary/README.md), from which the editions
differ in places, and it is made with `texts/scripts/verse_translations.py`:

1. `draft EDITION LANG` (in `../texts/`) writes a work file,
   `tmp/verses/EDITION-LANG.md` (not committed), with an entry for
   each row of the tables.  A verse the same as its verse in LL, apart
   from case, the spellings i/j, u/v, ae/æ and oe/œ and the spaces
   before punctuation, has the translation of LL; a verse the same
   as the verse of an edition done before (in the order Vollmer,
   Plessis, Baehrens, Lemaire) has its translation; another verse,
   including one that differs only in punctuation, has an empty
   translation, with the verse of LL and its translation beside it.
2. The empty translations are filled by hand from the translation of
   LL, following the reading of the edition (checked in its apparatus
   and notes), and the lines around them are read on for the sense; a
   copied line may be adjusted to fit them.  The crux (†) and the
   brackets of the edition are kept in the translation.  The Japanese
   follows the Japanese of LL and refers to the finished English.
3. `merge EDITION LANG` adds the column to the tables, and refuses
   while a translation is empty.

This has been done for all four editions in English and Japanese.
