"""Patch proposal-r1.md to record the self-reference inflation of the
repository-wide needle counts, and to state the manuscript-restricted figures
precisely. Line-addressed, with an assertion on every replacement.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "proposal-r1.md")

with open(P, "rb") as f:
    txt = f.read().decode("utf-8")

REPL = []

REPL.append((
"""**Measurement 2 — the value 1.** The string `c_\\star=1` occurs in the manuscript at
**exactly one line, ch17 L580, which is the claim itself.** A negative lookahead
excluding a following digit, `/` or `(` — which is needed because `c_\\star=1/(2\\pi)`
contains `c_\\star=1` as a prefix — also returns exactly one hit, ch17 L580. The
spaced form `c_\\star = 1` returns **0 hits repository-wide**. A search for
`g_s=\\kappa` with no factor (which would be `c_\\star=1` in disguise) returns **0 hits**.

Repository-wide the string `c_\\star=1` returns 54 hits, but 52 of them are copies of
ch17 under `proposals/` (spliced previews), `scratch/` (compile mirrors and
integrator backups) and the two scan reports. **This is why the dispatch instruction
to "search the whole repository, not just chapters/" matters**: a repository-wide grep
alone would have reported 54 hits and could have been read as support for the claim.
The manuscript-restricted scan is the one that decides it, and it decides against.""",
"""**Measurement 2 — the value 1.** Restricted to the 35 manuscript files, the naive
substring `c_\\star=1` matches **two lines, ch17 L580 and L581, and both are the claim
itself** — L581 matches only because `c_\\star=1/(2\\pi)` contains `c_\\star=1` as a
prefix. A negative lookahead excluding a following digit, `/` or `(` removes that
prefix artefact and leaves **exactly one manuscript hit, ch17 L580**. The spaced form
`c_\\star = 1` returns **0 manuscript hits**. A search for `g_s=\\kappa` with no factor
(which would be `c_\\star=1` in disguise) returns **0 hits manuscript-wide**.

**A self-reference artefact, recorded because it changes a quoted figure.** The
repository-wide totals from `verify_354.py` are **not stable across runs**, because
this proposal file quotes the searched strings. On the first run, before this proposal
existed, the repository-wide count for `c_\\star=1` was **54**; on a re-run after the
proposal was written it is **196**, and the spaced form went from 0 to 2. The
manuscript-restricted figures above are unaffected and are the ones that decide the
finding. **The gatekeeper must re-check the manuscript-restricted lines, not the
repository-wide totals.**

The first-run split is still worth recording, because it is why the dispatch
instruction to "search the whole repository, not just chapters/" matters in both
directions: of the 54 repository-wide hits, 52 were copies of ch17 under `proposals/`
(spliced previews), `scratch/` (compile mirrors and integrator backups) and the two
scan reports. A repository-wide grep alone would have reported 54 hits and could have
been read as support for the claim; the manuscript-restricted scan decides against it.""",
))

REPL.append((
"""- `verify_354.out`: `MANUSCRIPT 'c star' hits total: 8`; `needle (no spaces): 'c_\\star=1' -> 54 hits` of which the manuscript ones are ch17 L580 and L581; `needle (spaced) : 'c_\\star = 1' -> 0 hits`; `Appendix chapter files (chapters/app[A-L]*.tex): 12`; `TOTAL \\chapter across appA-appL files: 12`.""",
"""- `verify_354.out`: `MANUSCRIPT 'c star' hits total: 8`; `Appendix chapter files (chapters/app[A-L]*.tex): 12`; `TOTAL \\chapter across appA-appL files: 12`. For the needles, re-check the **manuscript** lines only: under `TEST 1` the manuscript hits for `c_\\star=1` are `chapters/ch17-agenda.tex L580` and `L581`, and the manuscript hits for the spaced form are none. **Do not compare the repository-wide totals across runs** — they were 54 and 0 on the first run and 196 and 2 after this proposal was written, because the proposal quotes the strings it searches for.""",
))

for old, new in REPL:
    n = txt.count(old)
    assert n == 1, "anchor count %d for %r..." % (n, old[:60])
    txt = txt.replace(old, new, 1)
    print("patched 1 block, %d -> %d chars" % (len(old), len(new)))

with open(P, "wb") as f:
    f.write(txt.encode("utf-8"))
print("proposal-r1.md now %d chars" % len(txt))