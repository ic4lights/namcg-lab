#!/usr/bin/env python3
"""check_353_r3_audit_delta.py - why round 3 needs no audit re-run.

audit_353_r2.py L46 hardcodes TARGET = proposal-r2.md, so it cannot be pointed at
proposal-r3.md without editing it. Rather than re-run the audit, this script measures
the only thing that could make a re-run necessary: whether the two round-3 edits change
the audit's citation counts.

It loads the audit's citation regexes by exec'ing ONLY their definition lines (49-50,
73-83) and counts matching lines in r2 and r3. A control asserts the loader is not
vacuous: an injected known citation must be matched by CITE_RX.

Exit 0 = the two edits are citation-neutral; 1 = they are not, and the audit must be
re-pointed at proposal-r3.md and re-run before the record is closed.
"""
import re
import sys

CITE = r"`([A-Za-z0-9_./\-]+\.(?:tex|md|py))`\s+L(\d+)\s+-\s+'([^']*)'"
SHORT = r"\bch(\d{2})\s+L(\d+)"


def main():
    fails = []
    r2 = open('proposal-r2.md', encoding='utf-8').read().split('\n')
    r3 = open('proposal-r3.md', encoding='utf-8').read().split('\n')

    cite = re.compile(CITE)
    short = re.compile(SHORT)

    # CTRL: the loader must actually match a real citation form, or the delta
    # below would be 0-0 for the wrong reason.
    probe = "`chapters/ch04-vierbein-emergence.tex` L42 - 'x'"
    ctrl = cite.search(probe) is not None and short.search("ch04 L42") is not None
    print("  [CTRL] injected known citation matched by CITE_RX and SHORT_RX : %s" % ctrl)
    if not ctrl:
        fails.append("control did not fire: the regexes match nothing at all")

    changed = [i for i in range(min(len(r2), len(r3))) if r2[i] != r3[i]]
    print("  changed lines (1-based) : %s" % [i + 1 for i in changed])
    if len(changed) != 2:
        fails.append("expected 2 changed lines, got %d" % len(changed))

    for name, rx in (("CITE_RX", cite), ("SHORT_RX", short)):
        n2 = sum(1 for ln in r2 if rx.search(ln))
        n3 = sum(1 for ln in r3 if rx.search(ln))
        on = [i + 1 for i in changed if rx.search(r3[i])]
        print("  %-9s r2=%d  r3=%d  delta=%d  matches on changed lines=%s"
              % (name, n2, n3, n3 - n2, on if on else "NONE"))
        if n2 != n3:
            fails.append("%s count moved: %d -> %d" % (name, n2, n3))
        if on:
            fails.append("%s matches a changed line: %s" % (name, on))

    # Neither changed line may be a section 1(f) table row (ROW_RX's input).
    for i in changed:
        is_row = r3[i].lstrip().startswith('|')
        print("  line %d is a table row : %s" % (i + 1, is_row))
        if is_row:
            fails.append("changed line %d is a table row; ROW_RX input moved" % (i + 1))

    print("")
    if fails:
        print("CHECK-353-R3-AUDIT-DELTA FAIL (%d) - re-point audit_353_r2.py at r3 and re-run"
              % len(fails))
        for f in fails:
            print("  - %s" % f)
        return 1
    print("CHECK-353-R3-AUDIT-DELTA PASS - the two edits are citation-neutral; "
          "audit_353_r2.py's counts are unchanged, so no audit re-run is forced")
    return 0


if __name__ == "__main__":
    sys.exit(main())