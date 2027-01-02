#!/usr/bin/env python3
"""One-shot repair of the spent-script note in proposal-r1.md (round 1).

A previous in-place patch was typed through a shell double-quoted string in which two
backticks were not escaped, so bash performed a command substitution and the anchor
lost its leading token. The replacement therefore produced a duplicated
`patch_353_r1.py` token and two singular pronouns where two scripts are meant.

This script repairs the paragraph. It is written as a file, not as a shell string, so
no backtick can be interpreted. Its final check is targeted at the duplicated token
rather than at every doubled backtick, because the document legitimately contains
`\\\\` immediately followed by a closing backtick inside TeX code spans.

Run:  python -I proposals/353-composite-metric-definition-coherence/patch3_353_r1.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TARGET = HERE / "proposal-r1.md"

REPS = [
    # the duplicated token introduced by the shell substitution
    ("`patch_353_r1.py``patch_353_r1.py` and `patch2_353_r1.py` are SPENT.",
     "`patch_353_r1.py` and `patch2_353_r1.py` are SPENT."),
    # two scripts, so plural
    ("which is fifteen lines not six). Its own assertions require each anchor to match "
     "exactly once, so re-running it now fails by design.",
     "which is fifteen lines not six). Their own assertions require each anchor to match "
     "exactly once, so re-running either now fails by design."),
    ("The final sha1 and byte count of every file in this folder, including the spent "
     "script, are in `out-r1-final-pins.txt`.",
     "The final sha1 and byte count of every file in this folder, including the two spent "
     "scripts, are in `out-r1-final-pins.txt`."),
]


def main():
    b = TARGET.read_bytes()
    for old, new in REPS:
        o, n = old.encode("utf-8"), new.encode("utf-8")
        assert b.count(o) == 1, "anchor matched %d times: %r" % (b.count(o), old[:50])
        b = b.replace(o, n)
        print("  applied: %s..." % old[:44])
    dup = b"`patch_353_r1.py``patch_353_r1.py`"
    assert b.count(dup) == 0, "duplicated token survived"
    assert b.count(b"SPENT") == 1, "SPENT count %d" % b.count(b"SPENT")
    assert b.count(b"patch2_353_r1.py") >= 3, "patch2 mentions %d" % b.count(b"patch2_353_r1.py")
    TARGET.write_bytes(b)
    print("POST %d B" % len(b))
    print("PATCH3-353 OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())