"""Join the page files of an edition in ocr/ into its section files in texts/.

Usage: python join.py EDITION... (e.g. 2-lemaire; all four without arguments)

The page files ../ocr/EDITION/NNN.txt (NNN the PDF page) are the source of
the texts: corrections are made there, against the page images, and the
section files ../texts/EDITION/NNN-SLUG.md are rebuilt from them and never
edited by hand.  Each section file has a heading and a short description,
then its pages in order, each introduced by `<!-- p. N (NNN) -->` with the
printed page (`[N]` if unnumbered, Roman for front matter) and the PDF
page.  A page shared by two sections (Baehrens p. 7, where the preface
ends and the text begins) is cut at the first line that begins with the
given prefix.  ../texts/EDITION/INDEX.md lists the files with their pages.

Every page file of the edition must belong to exactly one section (or two,
when it is cut), and every page of a section must have its page file;
blank pages have none and are left out.
"""
import re
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OCR = ROOT / "ocr"
TEXTS = ROOT / "texts"


def roman(n: int) -> str:
    out = ""
    for value, numeral in ((50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= value:
            out += numeral
            n -= value
    return out


@dataclass
class Section:
    slug: str
    title: str        # the heading, after "EDITOR: "
    description: str  # the paragraph before the pages, without the source sentence
    first: int        # first PDF page
    last: int         # last PDF page
    offset: int       # printed page = PDF page - offset
    numerals: bool = False  # printed in Roman numerals
    printed: dict[int, str] | None = None  # printed pages that do not follow the offset
    start: str | None = None  # the first page begins at the line with this prefix
    end: str | None = None    # the last page ends before the line with this prefix

    def label(self, pdf: int) -> str:
        if self.printed and pdf in self.printed:
            return self.printed[pdf]
        n = pdf - self.offset
        return roman(n) if self.numerals else str(n)


LEMAIRE = "*Poetae Latini Minores* III (Paris: Lemaire, 1824)"
EDITIONS = {
    "2-lemaire": ("Lemaire", [
        Section("prooemium", "prooemium",
                "Wernsdorf's prooemium on the *Epitome Iliados*, its author and the Latin translators "
                f"of Homer, {LEMAIRE}, pp. 453–507.",
                463, 517, 10, printed={463: "[453]"}),
        Section("testimonia", "testimonia",
                "*De Epitome Iliados Homeri ejusque auctore testimonia auctorum ac judicia*, "
                f"{LEMAIRE}, pp. 508–514.",
                518, 524, 10),
        Section("ilias", "text and notes",
                "Incerti auctoris (vulgo Pindari Thebani) Epitome Iliados Homeri, ed. J. C. Wernsdorf, "
                f"reprinted in {LEMAIRE}, pp. 515–610.",
                525, 620, 10),
        Section("excursus", "excursus",
                f"Excursus I–IV on the *Epitome Iliados*, {LEMAIRE}, pp. 611–620.",
                621, 630, 10),
    ]),
    "3-baehrens": ("Baehrens", [
        Section("preface", "preface",
                "The preface, with the list of manuscripts, *Poetae Latini Minores* III (1881), pp. 3–7.",
                7, 11, 4, end="| Verse |"),
        Section("ilias", "text and apparatus",
                "Italici Ilias Latina, ed. E. Baehrens, *Poetae Latini Minores* III (1881), pp. 7–59.",
                11, 63, 4, start="| Verse |"),
    ]),
    "4-plessis": ("Plessis", [
        Section("preface", "preface",
                "The preface (prooemium), Italici Ilias Latina, ed. F. Plessis (Paris, 1885), pp. I–III.",
                15, 17, 14, numerals=True),
        Section("introduction", "introduction",
                "The introduction, *De Italici Iliade Latina*, ed. F. Plessis (Paris, 1885), pp. V–LI.",
                19, 65, 14, numerals=True),
        Section("ilias", "text and notes",
                "Italici Ilias Latina, ed. F. Plessis (Paris, 1885), pp. 2–85.",
                68, 151, 66),
        Section("index", "index of names and subjects",
                "The index of names and subjects, ed. F. Plessis (Paris, 1885), pp. 87–98.",
                153, 164, 66),
    ]),
    "6-vollmer": ("Vollmer", [
        Section("preface", "preface",
                "The preface and the list of manuscripts, *Poetae Latini Minores* II 3 (1913), pp. IV–X.",
                152, 158, 148, numerals=True),
        Section("ilias", "text and apparatus",
                "Baebi Italici Ilias, ed. F. Vollmer, *Poetae Latini Minores* II 3 (1913), pp. 1–55.",
                159, 213, 158),
        Section("index", "index of names",
                "The index of names, *Poetae Latini Minores* II 3 (1913), pp. 56–65.",
                214, 223, 158),
    ]),
}


def wrap(text: str, width: int = 72) -> list[str]:
    lines, line = [], ""
    for word in text.split(" "):
        if line and len(line) + 1 + len(word) > width:
            lines.append(line)
            line = word
        else:
            line = f"{line} {word}" if line else word
    return lines + [line]


def cut(text: str, prefix: str) -> tuple[str, str]:
    """Split a page before its first line that begins with prefix."""
    m = re.search(rf"^{re.escape(prefix)}", text, flags=re.M)
    if not m:
        raise ValueError(f"no line begins with {prefix!r}")
    return text[:m.start()], text[m.start():]


def ranges(items: list) -> str:
    """Compress consecutive page numbers or labels into ranges."""
    out, run = [], []
    for pdf, label in items:
        if run and pdf == run[-1][0] + 1:
            run.append((pdf, label))
            continue
        if run:
            out.append(run)
        run = [(pdf, label)]
    if run:
        out.append(run)
    return out


def fmt(runs, key) -> str:
    parts = []
    for run in runs:
        a, b = key(run[0]), key(run[-1])
        parts.append(a if len(run) == 1 else f"{a}–{b}")
    return ", ".join(parts)


def join(edition: str) -> None:
    editor, sections = EDITIONS[edition]
    pages = {int(p.stem): p for p in (OCR / edition).glob("[0-9][0-9][0-9].txt")}
    used: dict[int, int] = {}
    out_dir = TEXTS / edition
    index = [f"# {editor}: files", "",
             *wrap(f"The section files of this edition, generated by `texts/scripts/join.py` "
                   f"from the page files in [ocr/{edition}/](../../ocr/{edition}/), with their "
                   "PDF pages (`NNN.txt` there) and printed pages; blank pages have no "
                   "page file and are left out.  See [README.md](README.md)."), "",
             "| File | Section | PDF pages | Printed pages |", "|---|---|---|---|"]
    for num, s in enumerate(sections, 1):
        name = f"{num:03d}-{s.slug}.md"
        lines = [f"# {editor}: {s.title}", "",
                 *wrap(f"{s.description}  Generated by `texts/scripts/join.py` from "
                       f"[ocr/{edition}/](../../ocr/{edition}/); see [README.md](README.md)."), ""]
        kept = []
        for pdf in range(s.first, s.last + 1):
            if pdf not in pages:
                continue
            text = pages[pdf].read_text(encoding="utf-8")
            if pdf == s.first and s.start:
                text = cut(text, s.start)[1]
            if pdf == s.last and s.end:
                text = cut(text, s.end)[0].rstrip("\n") + "\n"
            used[pdf] = used.get(pdf, 0) + 1
            kept.append((pdf, s.label(pdf)))
            lines += [f"<!-- p. {s.label(pdf)} ({pdf:03d}) -->", "", text]
        (out_dir / name).write_text("\n".join(lines).rstrip("\n") + "\n", encoding="utf-8")
        runs = ranges(kept)
        index.append(f"| [{name}]({name}) | {s.title} | "
                     f"{fmt(runs, lambda p: f'{p[0]:03d}')} | {fmt(runs, lambda p: p[1])} |")
    (out_dir / "INDEX.md").write_text("\n".join(index) + "\n", encoding="utf-8")
    shared = {s.last for s in sections if s.end}
    for pdf in sorted(pages):
        if used.get(pdf, 0) != (2 if pdf in shared else 1):
            print(f"{edition}/{pdf:03d}.txt: used {used.get(pdf, 0)} times", file=sys.stderr)


if __name__ == "__main__":
    for edition in sys.argv[1:] or EDITIONS:
        join(edition.rstrip("/"))
