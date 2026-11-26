# Scripts for `ocr/`

Tools ported from [7shi/dante-la-el (`ocr/scripts/`)](https://github.com/7shi/dante-la-el/tree/main/ocr/scripts)
for comparing `ocr/<edition>/NNN.txt` against GLM-OCR and Tesseract and checking
differences in cropped page images. Run commands from `ocr/` using the repository's
root `pyproject.toml`:

| Script | Description |
|---|---|
| `cmpread.py DIR RETYPE [-t TESS] [-g GLM] [-i IA] [-o OUT] [PAGE...]` | Aligns `DIR/PAGE.txt` (base), `RETYPE/PAGE.txt` (e.g. `DIR/glm-ocr`), and `TESS/PAGE.tsv` word by word; classifies differences as **A** (Tesseract agrees with `RETYPE` against base), **B** (`RETYPE` alone differs), or **C** (length difference >= `--run`, default 6). |
| `wordcrop.py DIR OUT SPEC... [-t TESS]` | Crops horizontal bands of `DIR/PAGE.jpg` (or `.png`) around words (`PAGE:TEXT[:N]`, the Nth match in `TESS/PAGE.tsv`) and stacks them into `OUT` under yellow labels. |
| `txtfix.py DIR FIXES [-n]` | Applies `PAGE:LINE<TAB>old<TAB>new` fixes to `DIR/PAGE.txt` (`old` must appear once on that line; `-n` checks without writing). |
| `txtsync.py DIR [-r REV]` | For the lines of `DIR/PAGE.txt` changed since `REV` (default `HEAD`; `:` for the index), lists the places in the files not rebuilt from the page files (the commentary, the translations in `../translations/`, the overviews) that contain the changed words; the texts themselves are rebuilt by `make join` in `../texts/`. |
| `findline.py DIR FLAGS [-o OUT] [--min R]` | Locates flagged phrases (`page<TAB>phrase<TAB>reason`) in `DIR/PAGE.txt` (ignoring case, punctuation, emphasis, and line-end hyphens, and searching across page breaks). |
| `checkrep.py FILE...` | Detects repetitive output in `.txt` files (e.g. runaway `glm-ocr/*.txt`) using `llm7shi.detect_repetition` and optionally deletes them. |
| `check_outlier.py FILE...` | Lists `.txt` files whose byte size or line count exceeds the `1.5 * IQR` upper fence. |
