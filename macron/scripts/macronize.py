"""Mark the long vowels of the Latin text with Johan Winge's Latin
Macronizer (https://alatius.com/macronizer/).

Usage: python macronize.py LL.txt RAW_DIR OUTPUT.txt AUTO.tsv

The verses of LL.txt (../texts/ilias.txt) are sent to the online
macronizer in two parts, scanned as dactylic hexameters, with u
converted to v where it is a consonant.  The pages it returns are kept
in RAW_DIR (../tmp/macron/) and are not requested again while they
are there.

Before the verses are sent, the marks of The Latin Library (`*`, `<`,
`>`) are taken out, an empty verse is sent as "—", and a capital V
before a consonant, which is a vowel (Vt, Vlixes), is written U, since
the macronizer takes a capital V for a consonant.

OUTPUT.txt is LL.txt with the macronized verses, the marks put back
where they stood.  AUTO.tsv lists what the macronizer could not settle:
the forms it found ambiguous (ambig) or did not know (unknown), and the
verses that it could not scan (noscan).
"""

import html
import re
import sys
import unicodedata
import urllib.parse
import urllib.request
from pathlib import Path

URL = "https://alatius.com/macronizer/"
MARKS = "*<>"
PARTS = 2


def prepare(text: str) -> str:
    text = re.sub(r"\bV(?=[^aeiouy])", "U", "".join(c for c in text if c not in MARKS))
    return text or "—"


def fetch(verses: list[str], raw: Path) -> None:
    data = urllib.parse.urlencode({
        "textcontent": "\n".join(verses), "macronize": "on", "scan": "1", "utov": "on",
    }).encode()
    req = urllib.request.Request(URL, data, headers={"User-Agent": "Mozilla/5.0"})
    raw.write_text(urllib.request.urlopen(req, timeout=600).read().decode())


def parse(page: str) -> tuple[list[str], list[list[tuple[str, str]]], list[str]]:
    """The verses, the forms not settled in each, and the scansions."""
    body = re.search(r'id="selectme"[^>]*>(.*?)</div>', page, re.S).group(1)
    verses, forms = [], []
    for line in body.split("\n"):
        words = re.finditer(
            r'<span class="(auto|ambig|unknown)">((?:<span>[^<]*</span>|[^<])*)</span>', line)
        forms.append([(m.group(1), re.sub(r"<[^>]+>", "", m.group(2)))
                      for m in words if m.group(1) != "auto"])
        verses.append(html.unescape(re.sub(r"<[^>]+>", "", line)))
    feet = re.search(r'<div class="feet">(.*?)</div>', page, re.S).group(1).split("<br>")
    return verses, forms, feet


def reduce(text: str) -> str:
    """The spelling of The Latin Library: no macrons, U written V, v u."""
    text = "".join(c for c in unicodedata.normalize("NFD", text) if not unicodedata.combining(c))
    return text.replace("U", "V").replace("v", "u")


def restore(ll: str, marked: str) -> str:
    """Put the marks of the LL verse back into the macronized verse."""
    if marked == "—":
        marked = ""
    out, chars = [], iter(marked)
    for c in ll:
        if c in MARKS:
            out.append(c)
            continue
        m = next(chars)
        assert reduce(m) == c.replace("U", "V"), (ll, marked)
        out.append(m)
    assert next(chars, None) is None, (ll, marked)
    return "".join(out)


def main() -> None:
    src, raw_dir, out, auto = (Path(a) for a in sys.argv[1:])
    lines = src.read_text().splitlines()
    numbered = [l.split(" ", 1) for l in lines if re.match(r"\d+ ", l)]
    sent = [prepare(text) for _, text in numbered]
    size = -(-len(sent) // PARTS)
    raw_dir.mkdir(parents=True, exist_ok=True)
    verses, forms, feet = [], [], []
    for i in range(PARTS):
        raw = raw_dir / f"raw{i + 1}.html"
        if not raw.exists():
            fetch(sent[i * size:(i + 1) * size], raw)
        v, f, s = parse(raw.read_text())
        verses += v
        forms += f
        feet += s
    assert len(verses) == len(forms) == len(feet) == len(numbered)
    marked = {n: restore(text, v) for (n, text), v in zip(numbered, verses)}
    out.write_text("\n".join(
        f"{l.split(' ', 1)[0]} {marked[l.split(' ', 1)[0]]}".rstrip() if re.match(r"\d+ ", l) else l
        for l in lines) + "\n")
    rows = ["verse\tkind\tform"]
    for (n, _), f, s in zip(numbered, forms, feet):
        if not s.strip():
            rows.append(f"{n}\tnoscan\t")
        rows += [f"{n}\t{kind}\t{form}" for kind, form in f]
    auto.write_text("\n".join(rows) + "\n")


if __name__ == "__main__":
    main()
