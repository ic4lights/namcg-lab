#!/usr/bin/env python3
"""Fix one over-clever self-check assertion in patch5_353_r1.py.

patch5 asserted that the F1 replacement ends with a two-backslash suffix by writing
`.replace(b"\\\\\\\\", b"\\\\")`, which collapsed the suffix to one backslash and so
never matched. The assertion is replaced by a direct endswith on the same literal.

Run:  python -I proposals/353-composite-metric-definition-coherence/patch7_353_r1.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TARGET = HERE / "patch5_353_r1.py"

BS = chr(92)                      # one backslash
OLD = ('    assert n.endswith(b"Ch.~3 ' + BS * 4 + r"').\".replace(b\"" + BS * 4
       + b"\", b\"" + BS * 2 + b'"))\n').encode("utf-8")
NEW = ('    assert n.endswith(b"Ch.~3 ' + BS * 4 + r"').\")\n").encode("utf-8")


def main():
    b = TARGET.read_bytes()
    assert b.count(OLD) == 1, "anchor matched %d times" % b.count(OLD)
    TARGET.write_bytes(b.replace(OLD, NEW))
    t = TARGET.read_text(encoding="utf-8")
    assert ".replace(b\"" not in t.split("F1 anchor")[0].split("F1 self-check")[-1]
    print("PATCH7-353 OK")
    print("NEW line:", repr(NEW))
    return 0


if __name__ == "__main__":
    sys.exit(main())