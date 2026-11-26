"""Lists the places that may quote the old reading of corrected lines of the page files.

The page files `DIR/NNN.txt` are the source of the texts `../texts/DIR/NNN-*.md`, which
are rebuilt from them by `make join` in `../texts/`.  Each page file that differs from
git `REV` (default HEAD; `:` for the index, so that corrections staged earlier are not
reported again) is compared line by line with that version (`txtfix.py` keeps the line
count).  The changed stretch of each line (the words that differ, with one word of
context) is looked up in the files that are not rebuilt from the page files: the
commentaries `../texts/DIR/COMMENTARY.md`, the translations `../translations/*/DIR/`
and the overviews `../texts/*.md` and `../translations/*/*.md` (generated notes and
iliad files excluded).  The hits are listed for a decision by hand: they may quote
the old reading.

    uv run scripts/txtsync.py 2-lemaire          # compare with HEAD
    uv run scripts/txtsync.py 2-lemaire -r :     # compare with the index (git add after each batch)
"""
import argparse
import difflib
import re
import subprocess
import sys
from pathlib import Path

ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
ap.add_argument("dir", type=Path, help="directory of the page files (e.g. 2-lemaire)")
ap.add_argument("-r", "--rev", default="HEAD", help="git revision to compare with (HEAD; ':' for the index)")
a = ap.parse_args()

root = Path(subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True,
                           text=True, check=True).stdout.strip())
name = a.dir.name
GENERATED = ("notes", "iliad")
others = sorted((root / "texts" / name).glob("COMMENTARY.md"))
others += sorted((root / "translations").glob(f"*/{name}/*.md"))
others += [f for f in sorted((root / "texts").glob("*.md")) if not f.name.startswith(GENERATED)]
others += [f for f in sorted((root / "translations").glob("*/*.md")) if not f.name.startswith(GENERATED)]
contents = {f: f.read_text(encoding="utf-8").split("\n") for f in others}

index = a.rev == ":"
changed = subprocess.run(["git", "diff", "--name-only", *([] if index else [a.rev]), "--", str(a.dir)],
                         capture_output=True, text=True, check=True).stdout.split()
for path in changed:  # relative to the repository root
    m = re.search(r"/(\d{3})\.txt$", path)
    if not m:
        continue
    old = subprocess.run(["git", "show", f":{path}" if index else f"{a.rev}:{path}"], capture_output=True,
                         text=True, check=True, cwd=root).stdout.split("\n")
    new = (root / path).read_text(encoding="utf-8").split("\n")
    if len(old) != len(new):
        print(f"{path}: line count changed ({len(old)} -> {len(new)}), skipped", file=sys.stderr)
        continue
    for line, (o, w) in enumerate(zip(old, new), 1):
        if o == w:
            continue
        print(f"{m.group(1)}:{line}")
        # the differing stretch, widened by one word on each side
        ow, nw = o.split(" "), w.split(" ")
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ow, nw, autojunk=False).get_opcodes():
            if op == "equal":
                continue
            k = 1  # widen the context until the stretch is long enough to search for
            while len(" ".join(ow[max(0, i1 - k):i2 + k]).strip()) < 8 and k < len(ow):
                k += 1
            frag = " ".join(ow[max(0, i1 - k):i2 + k]).strip()
            if len(frag) < 6:
                continue
            for f, lines in contents.items():
                for n, l in enumerate(lines, 1):
                    if frag in l:
                        print(f"    check {f.relative_to(root)}:{n}: {frag!r} -> "
                              f"{' '.join(nw[max(0, j1 - k):j2 + k])!r}")
