# Guide: checking OCR transcriptions against GLM-OCR and Tesseract

Adapted from [7shi/dante-la-el (`ocr/GUIDE.md`)](https://github.com/7shi/dante-la-el/blob/main/ocr/GUIDE.md)
for checking an existing transcription of printed editions page by page
against their scans.  What is particular to this repository (the
editions, how their transcriptions were made, where the files are and
in what order the work was done) is in [README.md](README.md).

## Principles

- **Decide only the places where readings differ, in the image.** Comparing
  independent readings and judging each difference against the page scan is faster
  and surer than re-reading every page from scratch.
- **A comparison with another edition is not a check of the transcription.** Only
  the scan image tells an edition's own reading (such as `j`/`v` against `i`/`u`,
  or `ae`/`oe` against `æ`/`œ`) from an OCR misreading.
- **One pass for all kinds of decision.** Words, numbers, punctuation, and printed
  misprints are decided together in the same pass.
- **One edition at a time.** Each edition is carried through all the steps
  before the next is begun.

## Starting point

The method assumes that a base transcription and the page scans exist:

- **Base text (`<edition>/NNN.txt`)**: one file per page, already proofread,
  with printed misprints marked `{{printed|fixed}}`.  The page files are the
  source: any texts derived from them are rebuilt from them and never corrected
  by hand.
- **Page images (`<edition>/NNN.jpg`)**: scans of the same pages (`NNN` the
  page number of the scan), from which the readings are decided.

Scan selection, PDF rendering, whole-page vision transcription and the other
steps of `dante-la-el` that produce these are therefore omitted.

## Steps

All commands below are run from `ocr/`.  `TMP/` stands for a scratch
directory outside the edition directories; temporary comparison tables,
crops and fix lists are written there, not beside the page files.

| Step | What | Tool |
|---|---|---|
| 1 | Generate independent readings (Tesseract & GLM-OCR) and check for runaways | `Makefile`, `checkrep.py`, `check_outlier.py` |
| 2 | Compare `<edition>/NNN.txt` with GLM-OCR and Tesseract word by word | `scripts/cmpread.py` |
| 3 | Crop page images around differing words and decide in the image | `scripts/wordcrop.py` |
| 4 | Apply fixes to the page files and rebuild the texts derived from them | `scripts/txtfix.py`, `scripts/findline.py`, `scripts/txtsync.py` |
| 5 | Close: remove scratch files, check the rebuilt texts, commit | `git diff` |

### 1. Generate and sanity-check the readings

Run Tesseract (`-l lat`, producing 8-column word-box TSVs) and GLM-OCR (`llm7shi ocr`)
via [Makefile](Makefile), and check that every page of the edition has both
readings:

```sh
make tesseract
make glm-ocr
```

Check GLM-OCR outputs for runaway loops or outlier lengths before comparing:

```sh
uv run scripts/checkrep.py <edition>/glm-ocr/*.txt
uv run scripts/check_outlier.py <edition>/glm-ocr/*.txt
```

### 2. Compare readings (`cmpread.py`)

Align `<edition>/NNN.txt` (base) with `<edition>/glm-ocr/NNN.txt` and
`<edition>/tesseract/NNN.tsv` word by word:

```sh
uv run scripts/cmpread.py <edition> <edition>/glm-ocr -o TMP/<edition>-cmp.tsv
```

Each differing span is classified:

- **Class A**: Tesseract agrees with GLM-OCR against the base.
  Most real residual errors in `*.txt` appear here.
- **Class B**: GLM-OCR alone differs from the base. Where the base is
  Markdown or normalizes characters (ligatures, table pipes, headings,
  bold and list markers), most class B rows are expected formatting or
  ligature differences.
- **Class C**: Base and GLM-OCR differ in token length by `--run` (default 6) or
  more, indicating dropped text in either reading or a runaway GLM-OCR page.

Check class A and class C first, then the class B rows that are not
explained by formatting.

### 3. Decide differences in the image (`wordcrop.py`)

Collect `PAGE:TEXT[:N]` specs from the comparison TSV and crop horizontal bands from
`<edition>/NNN.jpg` using Tesseract's word bounding boxes:

```sh
uv run scripts/wordcrop.py <edition> TMP/<edition>-check.png 470:59 473:vertebat 475:priorem
```

Inspect the image and decide each place as one of three outcomes:

- **misread**: The scan shows the OCR/base reading is wrong — fix it in `*.txt`
  (step 4).
- **misprint**: The scan itself has a typographical error — keep the printed reading
  and add the corrected one in the mark `{{printed|fixed}}`, e.g. `{{ascendit|accendit}}`
  or `{{.|,}}`; in a row of a Markdown table the bar is escaped,
  `{{ascendit\|accendit}}`.  `cmpread.py` and `findline.py` compare the printed
  side with the readings; they also accept `{{printed}}` and
  `{{printed|LIST|fixed}}` (LIST being numbers joined by `&`), which this
  repository does not use.
- **printed**: The base reading matches the scan (false positive from GLM-OCR /
  Tesseract or intentional normalization such as `ae`/`oe` for `æ`/`œ`) — keep as-is.

If a crop of the page image is ambiguous on small punctuation, superscripts, or
apparatus symbols, verify against a higher-resolution render of the source PDF.

### 4. Apply fixes (`txtfix.py`, `findline.py`, `txtsync.py`)

Record verified fixes in a TSV (`PAGE:LINE<TAB>old<TAB>new`) and apply them to
`<edition>/NNN.txt`:

```sh
uv run scripts/txtfix.py <edition> TMP/<edition>-fixes.tsv -n   # dry-run check
uv run scripts/txtfix.py <edition> TMP/<edition>-fixes.tsv      # apply
```

If starting from a phrase list (e.g. from the derived texts or a read-through),
locate the corresponding `PAGE:LINE` in `<edition>/` first with
`scripts/findline.py`:

```sh
uv run scripts/findline.py <edition> TMP/flags.tsv -o TMP/found.tsv
```

Then rebuild the texts derived from the page files.  Files that are not
rebuilt from them (commentaries, translations and the like) may quote the old
reading; `scripts/txtsync.py` looks the changed words of the uncommitted
changes of the page files up in them, for a decision by hand:

```sh
uv run scripts/txtsync.py <edition>
```

When the work runs over many pages without committing, stage each batch with
`git add` after checking and compare with the index instead, so that earlier
batches are not reported again:

```sh
uv run scripts/txtsync.py <edition> -r :
```

### 5. Close

- Remove the temporary TSV/PNG files from `TMP/`.
- Rebuild the derived texts, check them with `git diff`, and commit the page
  files with the rebuilt texts.
