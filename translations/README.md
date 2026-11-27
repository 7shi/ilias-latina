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
in both.  In the texts (`NNN-ilias.md`) the verse tables are kept
verbatim and the apparatus and notes are translated.  The originals of
the sections are rebuilt from the page files in [../ocr/](../ocr/README.md);
the translations are not, so a correction there is carried into them by
hand (`ocr/scripts/txtsync.py` lists the places).  See
[../texts/README.md](../texts/README.md#translations) and the README of
each edition for details.
