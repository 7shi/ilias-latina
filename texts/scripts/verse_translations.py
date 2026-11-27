"""Add a translation of each verse to the verse tables of a translated text.

Usage: python verse_translations.py draft EDITION LANG
       python verse_translations.py merge EDITION LANG

EDITION is a directory of texts/ (2-lemaire, 3-baehrens, 4-plessis,
6-vollmer), LANG is en or ja.  The verses are translated in
../../commentary/LANG/ for the text of The Latin Library (LL), which the
editions follow closely but not word for word.

draft writes the work file tmp/verses/EDITION-LANG.md (in the root of
the repository, not committed) with an entry for each row of the verse
tables of translations/LANG/EDITION/NNN-ilias.md, in order:

    ### LL 7
    Latin: Volverunt ex quo discordi pectore turbas
    LL: protulerant* ex quo discordia pectora pugnas,
    LL translation: ever since their hostile hearts had stirred up strife—
    Translation:

- A verse the same as its verse in LL, apart from case, the spellings
  i/j, u/v, ae/æ and oe/œ and the spaces before punctuation, has the translation of LL in
  Translation, and no LL lines.
- Another verse the same, in the same way, as a row of the same LL
  verse in an edition whose tables already have the column (Vollmer,
  Plessis, Baehrens and Lemaire are done in this order) has the
  translation of that row.
- Another verse has LL and its translation for reference and an empty
  Translation, filled by hand.
- A verse with no verse of LL ("LL —") has neither; a row with no
  letters (the dots of a lacuna) has its Latin in Translation.

The file is not overwritten once it exists, so that the entries filled
by hand are kept.

merge adds a Translation column after the Text column of the verse
tables, from the Translation lines of the work file, in place.  It
refuses while a Translation is empty, when the entries do not match
the rows (by LL verse and Latin), or when the column is already there.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
# The order in which the verses are translated.
EDITIONS = ["6-vollmer", "4-plessis", "3-baehrens", "2-lemaire"]
TMP = ROOT / "tmp" / "verses"
ENTRY_RE = re.compile(r"^### LL (\S+)\n((?:[A-Za-z ]+:.*\n?)*)", re.M)
FIELD_RE = re.compile(r"^([A-Za-z ]+): ?(.*)$")
QUOTE_RE = re.compile(r"^> (\d+[a-z]?) (.*)\n> [(（](.*)[)）]$", re.M)


def split_row(line: str) -> list[str]:
    """The cells of a Markdown table row (a `\\|` is not a separator)."""
    return [c.strip() for c in re.split(r"(?<!\\)\|", line.strip())[1:-1]]


def norm(text: str) -> str:
    """The verse with case and the spellings i/j, u/v, ae/æ, oe/œ ignored,
    the misprints read as corrected ({{printed|fixed}}) and the spaces
    collapsed, also those before a punctuation mark and after «;
    punctuation counts."""
    text = re.sub(r"\{\{(?:[^{}]*?\\?\|)?([^{}|]*)\}\}", r"\1", text).replace("\\<", "<").replace("\\|", "|")
    text = text.lower().replace("æ", "ae").replace("œ", "oe").replace("j", "i").replace("v", "u")
    text = re.sub(r"\s+([,.;:?!»])", r"\1", re.sub(r"«\s+", "«", text))
    return " ".join(text.split())


def ilias_file(edition: str, lang: str) -> Path:
    files = sorted((ROOT / "translations" / lang / edition).glob("[0-9][0-9][0-9]-ilias.md"))
    if len(files) != 1:
        sys.exit(f"no single NNN-ilias.md in translations/{lang}/{edition}")
    return files[0]


def rows(path: Path) -> list[tuple[int, dict[str, str]]]:
    """The line index and the cells of each row of the verse tables."""
    out = []
    heads = None
    for i, line in enumerate(path.read_text().split("\n")):
        if line.startswith("| Verse |"):
            heads = split_row(line)
        elif heads is None or not line.startswith("|"):
            heads = None
        elif not line.startswith("|---"):
            out.append((i, dict(zip(heads, split_row(line)))))
    return out


def ll_latin() -> dict[str, str]:
    verses = {}
    for line in (ROOT / "texts" / "ilias.txt").read_text().splitlines():
        m = re.match(r"(\d+[a-z]?) (.*)", line)
        if m:
            verses[m.group(1)] = m.group(2)
    return verses


def ll_translations(lang: str) -> dict[str, str]:
    out = {}
    for path in sorted((ROOT / "commentary" / lang).glob("[0-9][0-9]/*.md")):
        for m in QUOTE_RE.finditer(path.read_text()):
            out[m.group(1)] = m.group(3).strip()
    return out


def finished(edition: str, lang: str) -> dict[tuple[str, str], str]:
    """The translations of the verses of the other editions that have
    them, keyed by LL verse and normalized Latin."""
    out: dict[tuple[str, str], str] = {}
    for other in EDITIONS:
        if other == edition:
            continue
        for _, c in rows(ilias_file(other, lang)):
            if "Translation" in c:
                out.setdefault((c["Verse"], norm(c["Text"])), c["Translation"].replace("\\|", "|"))
    return out


def draft(edition: str, lang: str) -> None:
    work = TMP / f"{edition}-{lang}.md"
    if work.exists():
        sys.exit(f"{work.relative_to(ROOT)} exists; not overwritten")
    latin, trans, done = ll_latin(), ll_translations(lang), finished(edition, lang)
    entries, counts = [], {"same": 0, "same as an edition": 0, "differs": 0, "no LL": 0}
    for _, c in rows(ilias_file(edition, lang)):
        verse, text = c["Verse"], c["Text"]
        lines = [f"### LL {verse}", f"Latin: {text}"]
        if not re.search(r"[A-Za-z]", text):
            lines.append(f"Translation: {text}")
        elif verse in latin and norm(text) == norm(latin[verse]):
            lines.append(f"Translation: {trans[verse]}")
            counts["same"] += 1
        elif (verse, norm(text)) in done:
            lines.append(f"Translation: {done[verse, norm(text)]}")
            counts["same as an edition"] += 1
        elif verse not in latin:
            lines.append("Translation:")
            counts["no LL"] += 1
        else:
            lines += [f"LL: {latin[verse]}", f"LL translation: {trans[verse]}", "Translation:"]
            counts["differs"] += 1
        entries.append("\n".join(lines))
    TMP.mkdir(parents=True, exist_ok=True)
    work.write_text(f"# {edition} ({lang})\n\n" + "\n\n".join(entries) + "\n")
    print(work.relative_to(ROOT), counts)


def merge(edition: str, lang: str) -> None:
    work = TMP / f"{edition}-{lang}.md"
    entries = []
    for m in ENTRY_RE.finditer(work.read_text()):
        fields = dict(FIELD_RE.match(f).groups() for f in m.group(2).strip().split("\n"))
        entries.append((m.group(1), fields))
    path = ilias_file(edition, lang)
    table = rows(path)
    if len(entries) != len(table):
        sys.exit(f"{len(entries)} entries for {len(table)} rows")
    problems = []
    for (verse, fields), (_, c) in zip(entries, table):
        if (verse, fields.get("Latin")) != (c["Verse"], c["Text"]):
            problems.append(f"LL {verse}: does not match the row LL {c['Verse']}")
        elif "Translation" in c:
            sys.exit(f"{path.relative_to(ROOT)} has a Translation column already")
        elif not fields.get("Translation", "").strip():
            problems.append(f"LL {verse}: no translation")
    if problems:
        sys.exit("\n".join(problems))
    lines = path.read_text().split("\n")
    rows_at = {i: fields["Translation"].strip().replace("|", "\\|") for (_, fields), (i, _) in zip(entries, table)}
    heads = None
    for i, line in enumerate(lines):
        if line.startswith("| Verse |"):
            heads = split_row(line)
            col = heads.index("Text") + 1
            cells = heads[:col] + ["Translation"] + heads[col:]
        elif heads is None or not line.startswith("|"):
            heads = None
            continue
        elif line.startswith("|---"):
            cells = ["---"] * (len(heads) + 1)
            lines[i] = "|" + "|".join(cells) + "|"
            continue
        else:
            row = split_row(line)
            cells = row[:col] + [rows_at[i]] + row[col:]
        lines[i] = "| " + " | ".join(cells) + " |"
    path.write_text("\n".join(lines))
    print(path.relative_to(ROOT), len(entries), "rows")


if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[1] not in ("draft", "merge"):
        sys.exit(__doc__)
    {"draft": draft, "merge": merge}[sys.argv[1]](sys.argv[2], sys.argv[3])
