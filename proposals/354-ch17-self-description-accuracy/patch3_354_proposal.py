"""Third patch to proposal-r1.md: register cites2_354_r1.py and the 61-citation total."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "proposal-r1.md")
with open(P, "rb") as f:
    txt = f.read().decode("utf-8")

REPL = []

REPL.append((
"""| `cites_354_r1.py` | **Exact-substring test of all 43 citations at their claimed line numbers**, with a printed list length so a vacuous parse cannot pass | `output_cites_354_r1.txt` |""",
"""| `cites_354_r1.py` | **Exact-substring test of 43 manuscript citations at their claimed line numbers**, with a printed list length so a vacuous parse cannot pass | `output_cites_354_r1.txt` |
| `cites2_354_r1.py` | **Exact-substring test of the 18 non-`.tex` citations** (ledger, run-cycle, the two scan reports) and the five ch17 citations part 1 does not carry. 61 citations verified in total | `output_cites2_354_r1.txt` |"""
))

REPL.append((
"""python scripts/run_capped.py --timeout 200 -- python -I proposals/354-ch17-self-description-accuracy/cites_354_r1.py""",
"""python scripts/run_capped.py --timeout 200 -- python -I proposals/354-ch17-self-description-accuracy/cites_354_r1.py
python scripts/run_capped.py --timeout 200 -- python -I proposals/354-ch17-self-description-accuracy/cites2_354_r1.py"""
))

REPL.append((
"""- `cites_354_r1.py`: `citations checked: 43   OK: 43   BAD: 0` then `ALL CITATIONS OK`.""",
"""- `cites_354_r1.py`: `citations checked: 43   OK: 43   BAD: 0` then `ALL CITATIONS OK`.
- `cites2_354_r1.py`: `part-2 citations checked: 18   OK: 18   BAD: 0` then `ALL PART-2 CITATIONS OK`."""
))

REPL.append((
"""1. Re-run `cites_354_r1.py`. It prints the list length (43) before the verdict, so a
   check that parsed nothing cannot report success. Two earlier passes in this chain
   reported false CLEAN results from checks that parsed nothing.""",
"""1. Re-run `cites_354_r1.py` and `cites2_354_r1.py`. Each prints its list length (43
   and 18) before the verdict, so a check that parsed nothing cannot report success.
   Two earlier passes in this chain reported false CLEAN results from checks that
   parsed nothing. Together the two scripts verify all 61 citations in this proposal."""
))

for old, new in REPL:
    n = txt.count(old)
    assert n == 1, "anchor count %d for %r" % (n, old[:70])
    txt = txt.replace(old, new, 1)
    print("patched: %r ..." % old[:55])

with open(P, "wb") as f:
    f.write(txt.encode("utf-8"))
print("proposal-r1.md now %d chars" % len(txt))