# Guide: checking OCR transcriptions against GLM-OCR and Tesseract

Adapted from [7shi/dante-la-el (`ocr/GUIDE.md`)](https://github.com/7shi/dante-la-el/blob/main/ocr/GUIDE.md)
for proofreading the four public-domain *Ilias Latina* editions in this repository
(`2-lemaire`, `3-baehrens`, `4-plessis`, `6-vollmer`).

## Principles

- **Decide only the places where readings differ, in the image.** Comparing
  independent readings and judging each difference against the page scan is faster
  and surer than re-reading every page from scratch.
- **A comparison with another edition is not a check of the transcription.** Only
  the scan image tells an edition's own reading (such as *Lemaire* `j`/`v` vs.
  *Baehrens* `i`/`u`, or normalized `ae`/`oe`) from an OCR misreading.
- **One pass for all kinds of decision.** Words, numbers, punctuation, and printed
  misprints are decided together in the same pass.

## Starting point (how `*.txt` was built)

Unlike a project starting from raw scans, the scan preparation and initial
transcription are already complete:

- **Base text (`<edition>/NNN.txt`)**: Extracted from coordinate-aware OCR
  (`pdftotext -bbox-layout` for `3-baehrens`, `4-plessis`, `6-vollmer`; ABBYY
  `_hocr.html` for `2-lemaire`) into [../texts/](../texts/README.md), proofread
  through five passes against the 150 dpi `NNN.jpg` scans and high-resolution
  crops (with suspected printed misprints marked `{{...}}`), and split per PDF
  page into `ocr/<edition>/NNN.txt` without the `## p. X` / `PDF page N.`
  headers.
- **Scope**: Restricted to the 440 *Ilias Latina* pages documented in
  [README.md](README.md) and [../src/INDEX.md](../src/INDEX.md).
- **Page images (`<edition>/NNN.jpg`)**: 150 dpi scans rendered from the source
  PDFs (ignored by git).

Because the base and images already exist, scan selection (`iascan.py`), PDF
rendering (`iapdf.py`), whole-page vision transcription (`ocr.py`), whole-page
retype trials, figure extraction, and `stdcmp.py` from `dante-la-el` are omitted.

## Steps

All commands below are run from `ocr/`.

| Step | What | Tool |
|---|---|---|
| 1 | Generate independent readings (Tesseract & GLM-OCR) and check for runaways | `Makefile`, `checkrep.py`, `check_outlier.py` |
| 2 | Compare `<edition>/NNN.txt` with GLM-OCR and Tesseract word by word | `scripts/cmpread.py` |
| 3 | Crop page images around differing words and decide in the image | `scripts/wordcrop.py` |
| 4 | Apply fixes to `ocr/` and mirror them to `../texts/` | `scripts/txtfix.py`, `scripts/findline.py` |
| 5 | Close: verify sync between `ocr/` and `../texts/`, commit | `git diff` |

### 1. Generate and sanity-check the readings

Run Tesseract (`-l lat`, producing 8-column word-box TSVs) and GLM-OCR (`llm7shi ocr`)
via [Makefile](Makefile):

```sh
make tesseract
make glm-ocr
```

Check GLM-OCR outputs for runaway loops or outlier lengths before comparing:

```sh
uv run scripts/checkrep.py 2-lemaire/glm-ocr/*.txt
uv run scripts/check_outlier.py 2-lemaire/glm-ocr/*.txt
```

### 2. Compare readings (`cmpread.py`)

Align `<edition>/NNN.txt` (base) with `<edition>/glm-ocr/NNN.txt` and
`<edition>/tesseract/NNN.tsv` word by word:

```sh
uv run scripts/cmpread.py 2-lemaire 2-lemaire/glm-ocr -o 2-lemaire-cmp.tsv
```

Each differing span is classified:

- **Class A** *(highest priority)*: Tesseract agrees with GLM-OCR against the base.
  Most real residual errors in `*.txt` appear here.
- **Class B**: GLM-OCR alone differs from the base. Because `*.txt` is Markdown
  split from `../texts/` (with normalized `ae`/`oe` instead of `æ`/`œ`, table pipes
  `|`, headings `###`, and bold/list markers), most class B rows are expected
  formatting or ligature differences.
- **Class C**: Base and GLM-OCR differ in token length by `--run` (default 6) or
  more, indicating dropped text in either reading or a runaway GLM-OCR page.

### 3. Decide differences in the image (`wordcrop.py`)

Collect `PAGE:TEXT[:N]` specs from the comparison TSV and crop horizontal bands from
`<edition>/NNN.jpg` using Tesseract's word bounding boxes:

```sh
uv run scripts/wordcrop.py 2-lemaire check.png 470:59 473:vertebat 475:priorem
```

Inspect `check.png` and decide each place as one of three outcomes:

- **misread**: The scan shows the OCR/base reading is wrong — fix it in `*.txt` and
  in `../texts/`.
- **misprint**: The scan itself has a typographical error — keep the printed reading
  and mark it with `{{...}}` if appropriate.
- **printed**: The base reading matches the scan (false positive from GLM-OCR /
  Tesseract or intentional normalization such as `ae`/`oe` for `æ`/`œ`) — keep as-is.

If a 150 dpi crop is ambiguous on small punctuation, superscripts, or apparatus
symbols, verify against a higher-resolution render of the source PDF in `../src/tmp/`.

### 4. Apply fixes (`txtfix.py`, `findline.py`)

Record verified fixes in a TSV (`PAGE:LINE<TAB>old<TAB>new`) and apply them to
`<edition>/NNN.txt`:

```sh
uv run scripts/txtfix.py 2-lemaire fixes.tsv -n   # dry-run check
uv run scripts/txtfix.py 2-lemaire fixes.tsv      # apply
```

If starting from a phrase list (e.g. from `../texts/` or a read-through), locate
the corresponding `PAGE:LINE` in `ocr/<edition>/` first with `scripts/findline.py`:

```sh
uv run scripts/findline.py 2-lemaire flags.tsv -o found.tsv
```

Every **misread** fixed in `ocr/<edition>/NNN.txt` must also be applied to the
corresponding file in `../texts/<edition>/` so the two stay in sync.
`scripts/txtsync.py` does this for the uncommitted changes of the page files:
each changed line is replaced where it occurs once as a whole line in the
texts (translations, commentaries and indexes excluded), and the changed words
are looked up in the remaining files of `../texts/` for a decision by hand:

```sh
uv run scripts/txtsync.py 2-lemaire -n   # report only
uv run scripts/txtsync.py 2-lemaire      # write
```

When the work runs over many pages without committing, stage each batch with
`git add` after syncing and compare with the index instead, so that earlier
batches are not reported again:

```sh
uv run scripts/txtsync.py 2-lemaire -r :
```

### 5. Close

- Remove temporary TSV/PNG check files (do not leave scratch outputs in `ocr/`).
- Confirm `ocr/<edition>/NNN.txt` and `../texts/<edition>/*.md` match on all
  corrected passages, and commit the changes.
