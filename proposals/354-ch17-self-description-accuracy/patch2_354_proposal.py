"""Second patch to proposal-r1.md: add the stable compiled-book needle invariant and
the transitive-inclusion measurement for figs/ and frontmatter/."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "proposal-r1.md")
with open(P, "rb") as f:
    txt = f.read().decode("utf-8")

REPL = []

# 1. point Measurement 2 at the stable script
REPL.append((
"""**A self-reference artefact, recorded because it changes a quoted figure.** The
repository-wide totals from `verify_354.py` are **not stable across runs**, because
this proposal file quotes the searched strings.""",
"""**A self-reference artefact, recorded because it changes a quoted figure.** The
repository-wide totals from `verify_354.py` are **not stable across runs**, because
this proposal file quotes the searched strings. `needle_354_r1.py` exists to remove
that instability: it scans only the compiled book (the book root plus the 32 files
`namcg-book7.tex` inputs) and prints the same counts, which do not grow. Its current
output is `c_\\star=1` naive 2 hits, lookahead 1 hit, spaced 0 hits, `g_s=\\kappa` with
no factor 0 hits, any numeric assignment to `c_\\star` 2 hits, and the phrase
`None of the appendices` 1 hit — every one of them in `chapters/ch17-agenda.tex`."""
))

# 2. strengthen the outside-chapters/ statement with the transitive measurement
REPL.append((
"""**THE CORRECTION REACHES NO FILE OUTSIDE `chapters/`.** This is measured, not assumed:
of the 32 files the compiled book inputs, exactly one differs after the edit,
`chapters/ch17-agenda.tex`. Proposal 354 therefore does **not** carry the write-scope
question that blocks proposal 353.""",
"""**THE CORRECTION REACHES NO FILE OUTSIDE `chapters/`.** This is measured, not assumed,
and it is measured two ways.

*First*, `namcg-book7.tex` inputs 32 files, and postcheck P5 hashes all 32 before and
after: exactly one differs, `chapters/ch17-agenda.tex`.

*Second*, the dispatch warning is that the compiled book also inputs
`frontmatter/notation.tex`, `frontmatter/preface.tex` and the figures, which the
scan manifest `chapters/**/*.tex` does not cover. That warning is real and I checked
it: `figs/fig01-scalar-vs-gr.tex` and `figs/fig02-derivation-spine.tex` are pulled in
transitively by `chapters/ch01-geometrogenesis.tex`, so the compiled book does contain
five files outside `chapters/`. A scan of all five for the defective strings and for
the `c_\\star` symbol returns **zero hits**. Neither defect has a mirror there, so
neither correction needs to reach them.

Proposal 354 therefore does **not** carry the write-scope question that blocks
proposal 353."""
))

# 3. add the needle script to the table
REPL.append((
"""| `verify_354.py` | Repository-wide `c_\\star` inventory;""",
"""| `needle_354_r1.py` | **The stable compiled-book needle counts**: the same needles as `verify_354.py` but restricted to the book root plus its 32 inputs, so the figures do not grow when a proposal quotes them | `output_needle_354_r1.txt` |
| `verify_354.py` | Repository-wide `c_\\star` inventory;"""
))

# 4. add it to the reproduction pack
REPL.append((
"""python scripts/run_capped.py --timeout 240 -- python -I proposals/354-ch17-self-description-accuracy/verify_354.py""",
"""python scripts/run_capped.py --timeout 200 -- python -I proposals/354-ch17-self-description-accuracy/needle_354_r1.py
python scripts/run_capped.py --timeout 240 -- python -I proposals/354-ch17-self-description-accuracy/verify_354.py"""
))

# 5. add its expected invariant to the pack
REPL.append((
"""- `cites_354_r1.py`: `citations checked: 43   OK: 43   BAD: 0` then `ALL CITATIONS OK`.""",
"""- `needle_354_r1.py`: `compiled-book file set: 33 files`; then `c_\\star=1  (naive substring) -> 2 hit(s)`, `(not followed by digit, / or () -> 1 hit(s)`, `(>=1 space each side) -> 0 hit(s)`, `g_s=\\kappa with no factor -> 0 hit(s)`, `any numeric assignment to c_\\star -> 2 hit(s)`, `phrase 'both appear in this manuscript' -> 1 hit(s)`, `phrase 'None of the appendices' -> 1 hit(s)`. Every listed hit is in `chapters/ch17-agenda.tex`.
- `cites_354_r1.py`: `citations checked: 43   OK: 43   BAD: 0` then `ALL CITATIONS OK`."""
))

for old, new in REPL:
    n = txt.count(old)
    assert n == 1, "anchor count %d for %r" % (n, old[:70])
    txt = txt.replace(old, new, 1)
    print("patched: %r ..." % old[:55])

with open(P, "wb") as f:
    f.write(txt.encode("utf-8"))
print("proposal-r1.md now %d chars" % len(txt))