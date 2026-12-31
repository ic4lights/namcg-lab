#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
audit_superset_328_r3.py - proves that verify_328_r3.py is a STRICT SUPERSET of
verify_328_r2.py, i.e. that round 3 added checks and deleted or edited nothing
else.  Four audit groups, seven assertions:

  1. PIN  : verify_328_r1.py must still hash d80a93f075270ab5 / 26,021 B and
            verify_328_r2.py must still hash 34b4a8889917cc92 / 36,706 B, so
            both earlier baselines the gatekeeper re-ran are byte-identical.
  2. RUN  : run both packs as subprocesses (`python -I -B`) and compare the
            emitted (check-name, PASS/FAIL) sequences.  Every r2 check must
            appear in r3 with the SAME status; the extra r3 checks must be
            exactly {A20, A21, A22, A23, A24, D8}; the counts must be 40 and 46.
  3. TEXT : every code line of r2 (everything after the module docstring) must
            occur in r3 in the same order - a subsequence test.  This rules out
            any deleted or edited code line, leaving insertion only.

Exit 0 only if every assertion passes.  Deterministic; no RNG.

NOTE: group 2 runs verify_328_r3.py, whose check A24 reads proposal-r3.md.  If
proposal-r3.md is missing or breaks the LF-citation rule, A24 fails and
RUN-exit / RUN-superset fail with it.  That is deliberate: the audit is
fail-closed on the round-3 deliverable, not only on the pack.

Run:
    python -I -B audit_superset_328_r3.py
    python -I -B audit_superset_328_r3.py --selftest   # positive controls
"""

import hashlib
import io
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R1 = os.path.join(HERE, "verify_328_r1.py")
R2 = os.path.join(HERE, "verify_328_r2.py")
R3 = os.path.join(HERE, "verify_328_r3.py")

PINS = [(R1, "d80a93f075270ab5", 26021, "PIN-r1"),
        (R2, "34b4a8889917cc92", 36706, "PIN-r2")]
EXPECTED_EXTRA = ["A20", "A21", "A22", "A23", "A24", "D8"]
EXPECTED_COUNTS = (40, 46)

FAILURES = []
COUNT = [0]


def note(ok, label, detail=""):
    COUNT[0] += 1
    print("%-5s %-16s | %s" % ("PASS" if ok else "FAIL", label, detail))
    if not ok:
        FAILURES.append(label)
    return ok


def pin_problems(path, want_sha, want_bytes):
    """Non-empty iff the file is not the pinned baseline.  Used by PIN and S6/S7."""
    with open(path, "rb") as fh:
        blob = fh.read()
    got = hashlib.sha256(blob).hexdigest()[:16]
    bad = []
    if got != want_sha:
        bad.append(("sha256-16", got, want_sha))
    if len(blob) != want_bytes:
        bad.append(("bytes", len(blob), want_bytes))
    return bad


def run_pack(path):
    """Run a pack, return (exit_code, [(name, status), ...], summary_line)."""
    proc = subprocess.run([sys.executable, "-I", "-B", path],
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    text = proc.stdout.decode("utf-8", "replace")
    rows = []
    summary = ""
    for line in text.splitlines():
        if line.startswith("PASS ") or line.startswith("FAIL "):
            parts = line.split(None, 2)
            rows.append((parts[1], parts[0]))
        elif line.startswith("--- summary:"):
            summary = line
    return proc.returncode, rows, summary


def lost_checks(rows_small, rows_big):
    """Checks of the smaller pack whose name or status is missing from the bigger."""
    d2 = dict(rows_big)
    return [n for n, s in rows_small if d2.get(n) != s]


def extra_checks(rows_small, rows_big):
    """Names present in the bigger pack but not in the smaller."""
    d1 = dict(rows_small)
    return [n for n, _ in rows_big if n not in d1]


def is_subsequence(small, big):
    """True if small is a subsequence of big (order-preserving, gaps allowed)."""
    it = iter(big)
    missing = 0
    for x in small:
        for y in it:
            if y == x:
                break
        else:
            missing += 1
    return missing == 0


def code_tail(path):
    """All lines AFTER the module docstring, i.e. code only.

    The module docstring is delimited by the first two lines that are exactly a
    triple quote; taking the first such line alone would wrongly include the
    docstring body, which a later round edits.
    """
    lines = io.open(path, "r", encoding="utf-8", newline="").read().splitlines()
    idx = [i for i, ln in enumerate(lines) if ln.strip() == '"""']
    if len(idx) < 2:
        raise SystemExit("module docstring not delimited in %s" % path)
    return lines[idx[1] + 1:]


def selftest():
    """Positive controls: each detector must fire on a defect and pass a good input."""
    fired = 0
    total = 0

    def expect_caught(label, condition):
        nonlocal fired, total
        total += 1
        if condition:
            fired += 1
            print("FIRED  %s" % label)
        else:
            print("DEAD   %s (detector did not fire)" % label)

    # T1: a dropped r2 check must be caught by the superset assertion.
    rows_a = [("A1", "PASS"), ("A2", "PASS"), ("D7", "PASS")]
    rows_b = [("A1", "PASS"), ("A2", "PASS"), ("D8", "PASS")]
    expect_caught("T1 dropped r2 check caught", lost_checks(rows_a, rows_b) == ["D7"])

    # T2: a status flip must be caught too, not only a missing name.
    rows_c = [("A1", "PASS"), ("A2", "FAIL")]
    expect_caught("T2 status flip caught", lost_checks(rows_a, rows_c) == ["A2", "D7"])

    # T3: a wrong extra set must be caught.
    expect_caught("T3 wrong extra set caught",
                  extra_checks(rows_a, rows_b) != EXPECTED_EXTRA)

    # T4: a deleted code line must break the subsequence test ...
    big = ["a", "b", "c", "d"]
    expect_caught("T4 non-subsequence caught", not is_subsequence(["a", "c", "d", "zz"], big))

    # T5: ... and the detector must NOT be vacuously False on a true subsequence.
    total += 1
    if is_subsequence(["a", "c"], big):
        fired += 1
        print("FIRED  T5 subsequence detector accepts a true subsequence")
    else:
        print("DEAD   T5 subsequence detector rejects a true subsequence")

    # T6: the pin detector must fire on a wrong hash and on a wrong size.
    expect_caught("T6 pin detector fires on a wrong pin",
                  pin_problems(R2, "0000000000000000", 36706) and
                  pin_problems(R2, "34b4a8889917cc92", 1))

    # T7: ... and must accept the true pin (not vacuously False).
    total += 1
    if not pin_problems(R2, "34b4a8889917cc92", 36706):
        fired += 1
        print("FIRED  T7 pin detector accepts the true r2 pin")
    else:
        print("DEAD   T7 pin detector rejects the true r2 pin")

    print("--- audit selftest: %d controls, %d dead ---" % (total, total - fired))
    return total - fired


def main():
    if "--selftest" in sys.argv:
        sys.exit(1 if selftest() else 0)

    # ---- audit group 1 (pins) first: they gate the others -------------------
    for path, want_sha, want_bytes, label in PINS:
        bad = pin_problems(path, want_sha, want_bytes)
        note(not bad, label,
             "%s: expected %s / %d B; %s"
             % (os.path.basename(path), want_sha, want_bytes,
                "pin ok" if not bad else "MISMATCH %s" % (bad,)))

    rc2, rows2, sum2 = run_pack(R2)
    rc3, rows3, sum3 = run_pack(R3)

    # ---- audit group 2 (run) ------------------------------------------------
    note(rc2 == 0 and rc3 == 0, "RUN-exit",
         "r2 exit %d, r3 exit %d (expect 0, 0)" % (rc2, rc3))
    lost = lost_checks(rows2, rows3)
    note(not lost, "RUN-superset",
         "every r2 check appears in r3 with the same status; mismatched or missing: %s"
         % (lost if lost else "none"))
    extra = extra_checks(rows2, rows3)
    note(extra == EXPECTED_EXTRA, "RUN-extra",
         "checks added by r3 = %s (expect %s)" % (extra, EXPECTED_EXTRA))
    note(len(rows2) == EXPECTED_COUNTS[0] and len(rows3) == EXPECTED_COUNTS[1],
         "RUN-count", "r2 %d checks, r3 %d checks (expect %d, %d)"
         % (len(rows2), len(rows3), EXPECTED_COUNTS[0], EXPECTED_COUNTS[1]))
    print("      r2 summary: %s" % sum2)
    print("      r3 summary: %s" % sum3)

    # ---- audit group 3 (text) ----------------------------------------------
    t2, t3 = code_tail(R2), code_tail(R3)
    note(is_subsequence(t2, t3), "TEXT-subsequence",
         "all %d r2 code lines occur in r3 in order (r3 has %d): insertions only, "
         "no code line deleted or edited" % (len(t2), len(t3)))

    print("--- audit summary: %d assertions, %d failures ---" % (COUNT[0], len(FAILURES)))
    return 1 if FAILURES else 0


if __name__ == "__main__":
    sys.exit(main())