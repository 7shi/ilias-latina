"""Apply the review of the macronized text.

Usage: python apply.py AUTO.txt REVIEW.tsv LL.txt OUTPUT.txt

AUTO.txt is the output of the macronizer (ilias-auto.txt), REVIEW.tsv
the forms checked in it (columns verse, auto, final, stage, note).  A
form must stand once in its verse; where final differs from auto it
replaces it.  OUTPUT.txt is checked to reduce, without macrons and
with U written V and v written u, to LL.txt.
"""

import csv
import re
import sys
from pathlib import Path

from macronize import reduce


def main() -> None:
    auto, review, ll, out = (Path(a) for a in sys.argv[1:])
    lines = auto.read_text().splitlines()
    index = {l.split(" ", 1)[0]: i for i, l in enumerate(lines) if re.match(r"\d+ ", l)}
    with review.open(newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))
    for r in rows:
        i = index[r["verse"]]
        verse = lines[i].split(" ", 1)[1]
        found = len(re.findall(rf"(?<!\w){re.escape(r['auto'])}", verse))
        assert found == 1, (r, verse)
        lines[i] = lines[i].replace(r["auto"], r["final"], 1)
    for a, b in zip(lines, ll.read_text().splitlines(), strict=True):
        assert reduce(a) == b.replace("U", "V"), (a, b)
    out.write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
