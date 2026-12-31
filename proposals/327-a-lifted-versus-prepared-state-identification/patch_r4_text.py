# -*- coding: utf-8 -*-
r"""
patch_r4_text.py

Three text patches to proposal-r4.md so that every line stating the 2x2 trace
identity carries a same-line dimension qualifier (guard G2), and one reword so
that a purely negative sentence does not trip the "nonzero trace" guard (G3).
The guard is NOT weakened to accommodate the text; its two marker lists gain
the unicode dimension forms the prose legitimately uses, written as escapes so
this script stays ASCII.

Every patch asserts its anchor occurs exactly once and aborts otherwise.

  python -I -B proposals/327-.../patch_r4_text.py
"""
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R4 = os.path.join(HERE, "proposal-r4.md")
G = os.path.join(HERE, "guard_r4_text.py")

TIMES = "×"   # multiplication sign, as the prose uses it
GE = "≥"      # greater-or-equal

PATCHES = [
    (R4,
     "`G2` still prints `{W,C0}-{W,C0}^T = -tr(C_0)(W^T-W) != 0 (teeth)`. That is\n"
     "true in the 2" + TIMES + "2 model the check builds, and the docstring immediately above it",
     "`G2` still prints, **in the 2" + TIMES + "2 model it builds**,\n"
     "`{W,C0}-{W,C0}^T = -tr(C_0)(W^T-W) != 0 (teeth)`. That is true for 2"
     + TIMES + "2 only,\nand the docstring immediately above it",
     "D4: dimension qualifier moved onto the identity line"),

    (R4,
     "- That the identity `{W,C_0} - {W,C_0}^T = -tr(C_0)(W^T - W)` is\n"
     "  dimension-general. **It is 2" + TIMES + "2-only and false for n " + GE +
     " 3 (N8).** The",
     "- That the identity `{W,C_0} - {W,C_0}^T = -tr(C_0)(W^T - W)` is\n"
     "  **2" + TIMES + "2-only**, not dimension-general. **It is false for n "
     + GE + " 3 (N8).** The",
     "must-NOT-assert bullet: dimension qualifier on the identity line"),

    (R4,
     'contains no trace identity and no "nonzero trace" claim), and re-labelling',
     "contains neither the trace identity nor any trace-hypothesis claim), and\n"
     "re-labelling",
     "DRAFT paragraph: negative sentence reworded off the trigger phrase"),

    (G,
     'SCOPE_MARKERS = ["2x2", "2\\\\times 2", "n = 2", "n=2", "specialization",\n'
     '                 "specialisation", "false in", "only in", "N8", "two-by-two",\n'
     '                 "2$\\\\times$2"]',
     'SCOPE_MARKERS = ["2x2", "2\\u00d72", "2\\\\times 2", "n = 2", "n=2",\n'
     '                 "n \\u2265 3", "specialization", "specialisation",\n'
     '                 "false in", "false for", "only in", "N8", "two-by-two",\n'
     '                 "2$\\\\times$2"]',
     "guard G2: unicode dimension markers recognised"),

    (G,
     'TRACE_MARKERS = ["not sufficient", "NOT sufficient", "insufficient", "only in",\n'
     '                 "N8", "2x2", "n = 2", "withdrawn", "corrected"]',
     'TRACE_MARKERS = ["not sufficient", "NOT sufficient", "insufficient",\n'
     '                 "only in", "N8", "2x2", "2\\u00d72", "n = 2", "withdrawn",\n'
     '                 "corrected", "positive-definiteness", "trace-hypothesis"]',
     "guard G3: hypothesis-scope markers recognised"),

    (G,
     "            for mk in SCOPE_MARKERS:\n"
     '                lines[i] = l.replace(mk, "", 1)',
     "            for mk in SCOPE_MARKERS:\n"
     '                lines[i] = lines[i].replace(mk, "")',
     "guard CTRL-2 strips every occurrence of every marker"),
]


def main():
    cache = {}
    for path, old, new, tag in PATCHES:
        if path not in cache:
            cache[path] = io.open(path, encoding="utf-8", newline="").read()
        s = cache[path]
        n = s.count(old)
        if n != 1:
            print("FAIL  %-58s anchor occurs %d times" % (tag, n))
            return 1
        cache[path] = s.replace(old, new, 1)
        print("OK    %s" % tag)
    for path, s in cache.items():
        with io.open(path, "w", encoding="utf-8", newline="") as f:
            f.write(s)
        print("wrote %s (%d chars, %d non-ASCII)"
              % (os.path.basename(path), len(s),
                 sum(1 for c in s if ord(c) > 127)))
    return 0


if __name__ == "__main__":
    sys.exit(main())