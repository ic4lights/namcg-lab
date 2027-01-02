#!/usr/bin/env python3
"""Fix the F1_OLD anchor inside patch5_353_r1.py.

patch5's F1_OLD omitted the closing backtick of the code span that precedes
"(TeX source:", so its anchor matched 0 times in proposal-r1.md. This inserts the
backtick. Written as a file because the character to insert is a backtick, which a
shell string could reinterpret.

Run:  python -I proposals/353-composite-metric-definition-coherence/patch6_353_r1.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TARGET = HERE / "patch5_353_r1.py"
BT = chr(96).encode("utf-8")

OLD = b'          " (TeX source: "\n'
NEW = b'          "' + BT + b' (TeX source: "\n'


def main():
    b = TARGET.read_bytes()
    assert b.count(OLD) == 1, "anchor matched %d times" % b.count(OLD)
    TARGET.write_bytes(b.replace(OLD, NEW))
    t = TARGET.read_text(encoding="utf-8")
    assert '"` (TeX source: "' in t, "backtick not inserted"
    print("PATCH6-353 OK: F1_OLD now carries the closing backtick")
    return 0


if __name__ == "__main__":
    sys.exit(main())