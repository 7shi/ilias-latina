"""Copies corrected lines of the page files back to the texts they were split from.

Each page file `DIR/NNN.txt` that differs from git `REV` (default HEAD; `:` for the index,
so that corrections staged earlier are not reported again) is compared line by
line with that version (`txtfix.py` keeps the line count). Every changed line must
occur exactly once as a whole line in the texts `../texts/DIR/*.md` (translations `-en`/`-ja`,
README, COMMENTARY and INDEX files excluded); it is replaced there by the corrected line.
A changed line found zero or several times is reported and left alone.

Then the changed stretch of each line (the words that differ, with one word of context) is
looked up in the other files of `../texts/DIR/` (translations, commentaries) and in
`../texts/*.md` (overviews; generated notes and iliad files excluded), and the hits are
listed for a decision by hand: they may quote the old reading.

    uv run scripts/txtsync.py 2-lemaire          # write
    uv run scripts/txtsync.py 2-lemaire -n       # report only
    uv run scripts/txtsync.py 2-lemaire -r :     # compare with the index (git add after each sync)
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
ap.add_argument("-n", "--dry-run", action="store_true", help="report only, write nothing")
a = ap.parse_args()

texts = Path("..") / "texts"
SKIP = re.compile(r"-(en|ja)\.md$|^(README|COMMENTARY|INDEX)")
targets = {f: f.read_text(encoding="utf-8").split("\n")
           for f in sorted((texts / a.dir.name).glob("*.md")) if not SKIP.search(f.name)}
# the rest of the edition (translations, commentaries) and the overviews; generated
# files (notes*.md, iliad*.md) are rebuilt from the texts and not listed
others = [f for f in sorted((texts / a.dir.name).glob("*.md")) if f not in targets]
others += [f for f in sorted(texts.glob("*.md")) if not f.name.startswith(("notes", "iliad"))]

index = a.rev == ":"
changed = subprocess.run(["git", "diff", "--name-only", *([] if index else [a.rev]), "--", str(a.dir)],
                         capture_output=True, text=True, check=True).stdout.split()
root = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True,
                      text=True, check=True).stdout.strip()
pairs = []
for name in changed:  # paths relative to the repository root
    m = re.search(r"/(\d{3})\.txt$", name)
    if not m:
        continue
    old = subprocess.run(["git", "show", f":{name}" if index else f"{a.rev}:{name}"], capture_output=True, text=True,
                         check=True, cwd=root).stdout.split("\n")
    new = (Path(root) / name).read_text(encoding="utf-8").split("\n")
    if len(old) != len(new):
        print(f"{name}: line count changed ({len(old)} -> {len(new)}), skipped", file=sys.stderr)
        continue
    pairs += [(m.group(1), n + 1, o, w) for n, (o, w) in enumerate(zip(old, new)) if o != w]

bad = 0
for page, line, old, new in pairs:
    hits = [(f, i) for f, ls in targets.items() for i, l in enumerate(ls) if l == old]
    if len(hits) != 1:
        print(f"{page}:{line}: found {len(hits)} times in texts, not synced", file=sys.stderr)
        bad += 1
        continue
    f, i = hits[0]
    targets[f][i] = new
    print(f"{page}:{line} -> {f.relative_to(texts)}:{i + 1}")

    # the differing stretch, widened by one word on each side
    ow, nw = old.split(" "), new.split(" ")
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ow, nw, autojunk=False).get_opcodes():
        if op == "equal":
            continue
        w = 1  # widen the context until the stretch is long enough to search for
        while len(" ".join(ow[max(0, i1 - w):i2 + w]).strip()) < 8 and w < len(ow):
            w += 1
        frag = " ".join(ow[max(0, i1 - w):i2 + w]).strip()
        if len(frag) < 6:
            continue
        for g in others:
            for k, l in enumerate(g.read_text(encoding="utf-8").split("\n"), 1):
                if frag in l:
                    print(f"    check {g.relative_to(texts)}:{k}: {frag!r} -> "
                          f"{' '.join(nw[max(0, j1 - w):j2 + w])!r}")

if not a.dry_run:
    for f, ls in targets.items():
        text = "\n".join(ls)
        if text != f.read_text(encoding="utf-8"):
            f.write_text(text, encoding="utf-8")
sys.exit(1 if bad else 0)
