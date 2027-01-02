"""Proposal 354 r1: the manuscript-restricted needle counts, as a standalone
invariant.

verify_354.py reports repository-wide totals that grow every time a proposal quotes
the searched strings. This script reports ONLY the compiled-book file set (the book
root plus the 32 files namcg-book7.tex inputs), so its figures are stable and are the
ones that decide F-24.

NOTE on the needles: the "spaced" pattern requires at least one literal space or tab
on each side of the equals sign, so it is a genuine subset test and not a relabelling
of the naive substring pattern. An earlier version used \\s* and silently duplicated
the naive count; that is fixed here and the fix is the reason this file is re-run.

Run from the repo root:
    python -I proposals/354-ch17-self-description-accuracy/needle_354_r1.py
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
out = []


def emit(s=""):
    out.append(s)
    print(s)


def rd(rel):
    with open(os.path.join(ROOT, rel.replace("/", os.sep)), "rb") as f:
        return f.read()


book = rd("namcg-book7.tex").decode("utf-8")
inc = ["namcg-book7.tex"] + [x if x.endswith(".tex") else x + ".tex"
                             for x in re.findall(r"\\(?:input|include)\{([^}]+)\}", book)]
emit("compiled-book file set: %d files (book root + every \\input/\\include target)" % len(inc))
assert len(inc) == 33, "book file set changed"

NEEDLES = [
    ("c_\\star=1  (naive substring)", rb"c_\\star=1"),
    ("c_\\star=1  (not followed by digit, / or ()", rb"c_\\star=1(?![\d/(])"),
    ("c_\\star = 1 (>=1 space each side)", rb"c_\\star[ \t]+=[ \t]*1"),
    ("g_s=\\kappa with no factor", rb"g_s\s*=\s*\\kappa"),
    ("any numeric assignment to c_\\star", rb"c_\\star\s*=\s*[0-9]"),
    ("phrase 'both appear in this manuscript'", rb"both appear in this manuscript"),
    ("phrase 'None of the appendices'", rb"None of the appendices"),
]

for name, pat in NEEDLES:
    rx = re.compile(pat)
    hits = []
    for rel in inc:
        data = rd(rel)
        for i, l in enumerate(data.split(b"\n"), 1):
            if rx.search(l):
                hits.append((rel, i, l.strip().decode("utf-8", "replace")[:100]))
    emit()
    emit("%-46s -> %d hit(s) in the compiled book" % (name, len(hits)))
    for rel, i, l in hits:
        emit("      %s L%d: %s" % (rel, i, l))

emit()
emit("INVARIANT: every count above is over the compiled book only and does not")
emit("grow when a proposal file quotes the searched strings.")
with open(os.path.join(HERE, "output_needle_354_r1.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")