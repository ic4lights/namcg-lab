#!/usr/bin/env python3
"""Reword the AUDIT-353 PASS summary line.

"154 controls fired" reads as though 154 controls were supposed to fire; the correct
outcome is that 154 controls ran and 0 of them spuriously passed. The line is reworded
to match the per-citation wording that apply_353_r1_fixes.py installed.

Run:  python -I proposals/353-composite-metric-definition-coherence/patch8_353_r1.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TARGET = HERE / "audit_353_r1.py"

OLD = ('    print("AUDIT-353 PASS - %d/%d full citations verified against the live bytes; "\n'
       '          "%d shorthand tokens covered; %d controls fired; negative control OK"\n'
       '          % (npass, len(found), len(sh), 2 * len(found)))\n')
NEW = ('    print("AUDIT-353 PASS - %d/%d full citations verified against the live bytes; "\n'
       '          "%d shorthand tokens covered; %d controls run with 0 spurious passes; "\n'
       '          "negative control OK"\n'
       '          % (npass, len(found), len(sh), 2 * len(found)))\n')


def main():
    b = TARGET.read_bytes()
    assert b.count(OLD.encode("utf-8")) == 1, "anchor %d" % b.count(OLD.encode("utf-8"))
    TARGET.write_bytes(b.replace(OLD.encode("utf-8"), NEW.encode("utf-8")))
    print("PATCH8-353 OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())