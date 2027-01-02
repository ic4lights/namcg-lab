#!/usr/bin/env python3
"""Sync proposal-r2.md with the final audit_353_r2.py, by byte-exact anchor replacement.

`patch_353_r2.py` wrote proposal-r2.md while `audit_353_r2.py` was still at its first working
version. Two things moved afterwards and both are recorded in the proposal, so both must move
with it:

  * the shipped-script table's row for `audit_353_r2.py` (bytes and sha1);
  * the two lines of reproduction-pack step 3 that quote the audit's own output.

The audit's pass (F) changed from "banned strings absent" to "every occurrence framed", because
the change-log table has to NAME the round-1 wording in order to record its correction; and the
pass (E) corruption controls now print a `CTRL-EXPECTED` tag instead of a line that reads like a
failure. Neither change touches a citation, a count or a finding.

Anchors are exactly-once; the script fails loudly otherwise and never writes a partial file.

Run:  python -I proposals/353-composite-metric-definition-coherence/patch_353_r2b.py
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R2 = os.path.join(HERE, "proposal-r2.md")
AUDIT = os.path.join(HERE, "audit_353_r2.py")


def main():
    sys.dont_write_bytecode = True
    with open(AUDIT, "rb") as fh:
        ab = fh.read()
    n_a, h_a = len(ab), hashlib.sha1(ab).hexdigest()
    with open(R2, "rb") as fh:
        raw = fh.read()
    text = raw.decode("utf-8")
    assert "\r" not in text
    print("audit_353_r2.py final: %d B sha1 %s" % (n_a, h_a))
    print("proposal-r2.md before: %d B sha1 %s" % (len(raw), hashlib.sha1(raw).hexdigest()))

    # The row is located by its file name, not by its bytes or hash, so this script does not have
    # to know the values it is replacing.
    old_row_pre = "| `audit_353_r2.py` | "
    lines = text.split("\n")
    hits = [i for i, l in enumerate(lines) if l.startswith(old_row_pre)]
    assert len(hits) == 1, ("audit row anchor", len(hits))
    old_row = lines[hits[0]]
    lines[hits[0]] = "| `audit_353_r2.py` | %d | `%s` |" % (n_a, h_a)
    print("row: %r\n  -> %r" % (old_row, lines[hits[0]]))

    text = "\n".join(lines)

    OLD = ("corruption controls; F1/F2/F3 corrections present and round-1 wording absent")
    NEW = ("corruption controls; F1/F2/F3 corrections present and every round-1 wording "
           "occurrence framed")
    assert text.count(OLD) == 1, ("expected-output anchor", text.count(OLD))
    text = text.replace(OLD, NEW)
    print("step-3 expected output line synced")

    OLD2 = "`8 required strings present, 4 banned strings absent`"
    NEW2 = ("`8 required strings present; 4 banned strings, 2 occurrence(s), all framed`")
    assert text.count(OLD2) == 1, ("intermediate anchor", text.count(OLD2))
    text = text.replace(OLD2, NEW2)
    print("step-3 intermediate invariants synced")

    assert "\r" not in text
    out = text.encode("utf-8")
    with open(R2, "wb") as fh:
        fh.write(out)
    print("proposal-r2.md after: %d B sha1 %s" % (len(out), hashlib.sha1(out).hexdigest()))
    print("PATCH-353-R2B OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())