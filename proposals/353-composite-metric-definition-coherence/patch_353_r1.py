#!/usr/bin/env python3
"""One-shot in-place corrections to proposal-r1.md (round 1).

Three corrections, each asserted to match exactly once:
  P1  the pass-5 grep-scope citation was attributed to the wrong lines
      (L492/L493 instead of L491-L493);
  P2  the sentence that followed P1 then duplicated "The misses are ...";
  P3  residual R5 listed six hard-coded chapter-number lines in ch01; the
      measured count is fifteen.

Run:  python -I proposals/353-composite-metric-definition-coherence/patch_353_r1.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TARGET = HERE / "proposal-r1.md"
EMDASH = "\u2014"

P1_OLD = (
    "2. Two sites were missed entirely, because pass 5's grep was scoped to "
    "`chapters/` " + EMDASH + " see its own\n"
    "   L492 - 'my grep over all of' (continued on L493: '`chapters/` returns "
    "exactly one hit, its own `\\label`. So the false attribution is not caught by').\n"
    "   The misses are `figs/fig02-derivation-spine.tex` L17 and "
    "`frontmatter/notation.tex` L18. The\n"
    "   second is the more consequential:"
)
P1_NEW = (
    "2. Two sites were missed entirely, because pass 5's grep was scoped to "
    "`chapters/`. Its own words, at L491-L493 of `scratch/scan-3a/verify-pass5-major.md`:\n"
    "   - L491 - 'The label `eq:vierbein-next` (ch03 L928) is defined and "
    "**never referenced** - my grep over all of'\n"
    "   - L492 - '`chapters/` returns exactly one hit, its own `\\label`. So the "
    "false attribution is not caught by'\n"
    "   - L493 - 'any cross-reference.'\n"
    "   The misses are `figs/fig02-derivation-spine.tex` L17 and "
    "`frontmatter/notation.tex` L18. The\n"
    "   second miss is the more consequential:"
)

P3_OLD = ("| R5 | ch01 has pre-existing hard-coded chapter numbers "
          "(L174, L201, L211, L271, L377, L391); the new text uses `\\ref` |")
P3_NEW = ("| R5 | ch01 has pre-existing hard-coded chapter numbers on 15 lines "
          "(L146, L154, L174, L182, L201, L206, L211, L223, L271, L344, L345, "
          "L377, L385, L391, L396); the new text uses `\\ref` |")


def main():
    b = TARGET.read_bytes()
    print("PRE  %d B  sha1-ish len ok" % len(b))
    for name, old, new in (("P1", P1_OLD, P1_NEW), ("P3", P3_OLD, P3_NEW)):
        o = old.encode("utf-8")
        n = new.encode("utf-8")
        c = b.count(o)
        assert c == 1, "%s anchor matched %d times" % (name, c)
        b = b.replace(o, n)
        print("  %s applied" % name)
    # P2 is folded into P1 (the duplicated sentence is inside the P1 block).
    assert b.count(b"The misses are") == 1, "P2: duplicated sentence survived"
    assert b.count(b"L174, L201, L211") == 0, "P3: old R5 list survived"
    TARGET.write_bytes(b)
    print("POST %d B" % len(b))
    print("PATCH-353 OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())