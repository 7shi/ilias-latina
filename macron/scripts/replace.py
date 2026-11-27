"""Put the macronized Latin into the commentary, the readings and the
tables of proper names.

Usage: python replace.py check|apply

Run from the root of the repository.  The Latin cited there is in the
spelling of The Latin Library (texts/ilias.txt); it is replaced with the
spelling of macron/ilias.txt:

- a quoted verse (`> N TEXT`) becomes verse N of macron/ilias.txt;
- each word of a span in italics (`*...*`) becomes its form in the verses
  quoted in the same file, else its form in macron/LEMMAS.tsv, else its
  form in the whole poem where there is only one; a word followed there
  by -que or -ve counts as well.  A span with a word found nowhere (a
  reading of another edition, an English word) is left as it is;
- the Latin column of commentary/{en,ja}/PROPER_NOUN.md and of
  commentary/PROPER_NOUN.tsv, each name looked up as in a span in
  italics, and the links between the rows of PROPER_NOUN.tsv, whose
  text is a Latin name and whose anchor follows it.

`check` lists the words that could not be settled and the forms taken
from the whole poem; `apply` writes the files.
"""

import collections
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from macronize import reduce  # noqa: E402

TREES = ["commentary/en", "commentary/ja", "reading/en", "reading/ja"]
NAMES_MD = ["commentary/en/PROPER_NOUN.md", "commentary/ja/PROPER_NOUN.md"]
NAMES_TSV = "commentary/PROPER_NOUN.tsv"
WORD = re.compile(r"[^\W\d_]+")
QUOTE = re.compile(r"^> (\d+) (.*)$", re.M)
ITALIC = re.compile(r"(?<![*\w])\*([^*\n]+?)\*(?![*\w])")
LINK = re.compile(r"\[([^\]]+)\]\(#([^)]+)\)")
ENCLITICS = ("que", "ve")


def key(word: str) -> str:
    """A word in the spelling of The Latin Library, as the files have it
    (some names in the tables are written with v)."""
    return reduce(word).replace("U", "V")


def strip(text: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", text) if not unicodedata.combining(c))


def anchor(text: str) -> str:
    """The anchor of a name, as templates/build.py makes it."""
    return re.sub(r"[^a-z0-9]+", "-", strip(text).casefold()).strip("-")


def load_verses(path: str) -> dict[int, str]:
    verses = {}
    for line in Path(path).read_text().splitlines():
        if m := re.match(r"(\d+) (.*)", line):
            verses[int(m.group(1))] = m.group(2)
    return verses


def index(lines) -> dict[str, collections.Counter]:
    """The macronized forms of each word in the lines, under its LL
    spelling, with the words before -que and -ve under (key, "stem")."""
    forms = collections.defaultdict(collections.Counter)
    for line in lines:
        for w in WORD.findall(line):
            forms[key(w)][w] += 1
            for e in ENCLITICS:
                if len(w) > len(e) + 2 and w.endswith(e):
                    forms[(key(w[: -len(e)]), "stem")][w[: -len(e)]] += 1
    return forms


def load_lemmas(path: str) -> dict[str, str]:
    lines = Path(path).read_text().splitlines()
    assert lines[0] == "ll\tauto\tfinal\tnote", lines[0]
    lemmas = {}
    for line in lines[1:]:
        ll, _auto, final, _note = line.split("\t")
        assert ll not in lemmas, ll
        assert key(final) == key(ll), (ll, final)
        lemmas[ll] = final
    return lemmas


class Replacer:
    def __init__(self):
        self.ll = load_verses("texts/ilias.txt")
        self.mac = load_verses("macron/ilias.txt")
        self.poem = index(self.mac.values())
        self.lemmas = load_lemmas("macron/LEMMAS.tsv")
        self.unsettled = collections.Counter()
        self.from_poem = collections.Counter()

    def word(self, w: str, local) -> str | None:
        """The macronized form of w, or None."""
        for cand in (w, w.lower(), w.capitalize()):
            got = self.lookup(cand, local)
            if got is not None:
                return got[0].upper() + got[1:] if w[0].isupper() else got[0].lower() + got[1:]
        return None

    def lookup(self, w: str, local) -> str | None:
        k = key(w)
        if local is not None:
            for kk in (k, (k, "stem")):
                if len(local.get(kk, ())) == 1:
                    return next(iter(local[kk]))
        if w in self.lemmas:
            return self.lemmas[w]
        for kk in (k, (k, "stem")):
            if len(self.poem.get(kk, ())) == 1:
                got = next(iter(self.poem[kk]))
                self.from_poem[(w, got)] += 1
                return got
        return None

    def span(self, text: str, local, where: str) -> str:
        """The text of a span with each word macronized, or the text as
        it is where a word cannot be settled."""
        out, pos = [], 0
        for m in WORD.finditer(text):
            new = self.word(m.group(), local)
            if new is None:
                self.unsettled[(text, where)] += 1
                return text
            out += [text[pos:m.start()], new]
            pos = m.end()
        return "".join(out) + text[pos:]

    def md(self, path: Path) -> str:
        text = path.read_text()
        nums = [int(m.group(1)) for m in QUOTE.finditer(text)]
        local = index(self.mac[n] for n in nums) if nums else None

        def quote(m):
            n = int(m.group(1))
            assert m.group(2).replace("\\<", "<").replace("\\>", ">") == self.ll[n], (path, n)
            return f"> {n} " + self.mac[n].replace("<", "\\<").replace(">", "\\>")

        def italic(m):
            return "*" + self.span(m.group(1), local, str(path)) + "*"

        out = []
        for line in text.split("\n"):
            if QUOTE.match(line):
                out.append(QUOTE.sub(quote, line))
            else:
                out.append(ITALIC.sub(italic, line))
        return "\n".join(out)

    def name(self, cell: str, where: str) -> str:
        if cell == "—":
            return cell
        parts = []
        for part in cell.split(" / "):
            new = self.span(part, None, where)
            if new not in parts:  # Achiui / Achivi, Vlixes / Ulixes
                parts.append(new)
        return " / ".join(parts)

    def names_md(self, path: Path) -> str:
        out = []
        for line in path.read_text().split("\n"):
            if line.startswith("| ") and not line.startswith("|---"):
                cells = line.split(" | ")
                first = cells[0][2:]
                if first not in ("Latin", "ラテン語"):
                    cells[0] = "| " + self.name(first, str(path))
                    line = " | ".join(cells)
                line = ITALIC.sub(lambda m: "*" + self.span(m.group(1), None, str(path)) + "*", line)
            out.append(line)
        return "\n".join(out)

    def names_tsv(self, path: Path) -> str:
        lines = path.read_text().split("\n")
        renamed = {}
        for line in lines[1:]:
            if line:
                la = line.split("\t")[0]
                renamed[la] = self.name(la, str(path))

        def link(m):
            text, target = m.groups()
            if text in renamed and target.startswith(anchor(text)):
                return f"[{renamed[text]}](#{anchor(renamed[text])}{target[len(anchor(text)):]})"
            return m.group()

        out = [lines[0]]
        for line in lines[1:]:
            if line:
                cells = line.split("\t")
                cells[0] = renamed[cells[0]]
                cells[1:] = [ITALIC.sub(lambda m: "*" + self.span(m.group(1), None, str(path)) + "*",
                                        LINK.sub(link, c)) for c in cells[1:]]
                line = "\t".join(cells)
            out.append(line)
        return "\n".join(out)

    def files(self):
        for tree in TREES:
            for path in sorted(Path(tree).glob("[0-9][0-9]/*.md")):
                yield path, self.md
        for p in NAMES_MD:
            yield Path(p), self.names_md
        yield Path(NAMES_TSV), self.names_tsv


def main():
    mode = sys.argv[1]
    assert mode in ("check", "apply"), mode
    r = Replacer()
    changed = 0
    for path, fn in r.files():
        new = fn(path)
        if new != path.read_text():
            changed += 1
            if mode == "apply":
                path.write_text(new)
    print(f"{changed} files {'written' if mode == 'apply' else 'to change'}", file=sys.stderr)
    if mode == "check":
        print("# unsettled")
        for (text, where), n in sorted(r.unsettled.items()):
            print(f"{text}\t{where}\t{n}")
        print("# from the whole poem")
        for (w, got), n in sorted(r.from_poem.items()):
            print(f"{w}\t{got}\t{n}")


if __name__ == "__main__":
    main()
