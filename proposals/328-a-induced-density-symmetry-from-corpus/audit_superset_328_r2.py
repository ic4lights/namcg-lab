#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
audit_superset_328_r2.py - proves that verify_328_r2.py is a STRICT SUPERSET of
verify_328_r1.py, i.e. that round 2 added checks and deleted or edited nothing
else.  Three audit groups, six assertions:

  1. RUN  : run both packs as subprocesses (`python -I -B`) and compare the
            emitted (check-name, PASS/FAIL) sequences.  Every r1 check must
            appear in r2 with the SAME status; the extra r2 checks must be
            exactly {A17, A18, A19, D3b, D6, D7}; the counts must be 34 and 40.
  2. TEXT : every code line of r1 (everything after the module docstring) must
            occur in r2 in the same order - a subsequence test.  This rules out
            any deleted or edited code line, leaving insertion only.
  3. PIN  : verify_328_r1.py must still hash d80a93f075270ab5 / 26,021 B, so
            the round-1 baseline the gatekeeper re-ran is byte-identical.

Exit 0 only if every assertion passes.  Deterministic; no RNG.

Run:
    python -I -B audit_superset_328_r2.py
    python -I -B audit_superset_328_r2.py --selftest   # positive controls
"""

import hashlib
import io
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R1 = os.path.join(HERE, "verify_328_r1.py")
R2 = os.path.join(HERE, "verify_328_r2.py")

R1_SHA = "d80a93f075270ab5"
R1_BYTES = 26021
EXPECTED_EXTRA = ["A17", "A18", "A19", "D3b", "D6", "D7"]

FAILURES = []
COUNT = [0]


def note(ok, label, detail=""):
    COUNT[0] += 1
    print("%-5s %-16s | %s" % ("PASS" if ok else "FAIL", label, detail))
    if not ok:
        FAILURES.append(label)
    return ok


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


def lost_checks(rows1, rows2):
    """r1 checks whose name or status is missing from r2."""
    d2 = dict(rows2)
    return [n for n, s in rows1 if d2.get(n) != s]


def extra_checks(rows1, rows2):
    """Names present in r2 but not in r1."""
    d1 = dict(rows1)
    return [n for n, _ in rows2 if n not in d1]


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
    triple quote (opening at line 3, closing after it); taking the first such
    line alone would wrongly include the docstring body, which round 2 edits.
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

    # T1: a dropped r1 check must be caught by the superset assertion.
    rows_a = [("A1", "PASS"), ("A2", "PASS"), ("D5", "PASS")]
    rows_b = [("A1", "PASS"), ("A2", "PASS"), ("D7", "PASS")]
    expect_caught("T1 dropped r1 check caught", lost_checks(rows_a, rows_b) == ["D5"])

    # T2: a status flip must be caught too, not only a missing name.  (rows_c
    # omits D5, so the detector must report BOTH A2 and D5 as lost.)
    rows_c = [("A1", "PASS"), ("A2", "FAIL")]
    expect_caught("T2 status flip caught", lost_checks(rows_a, rows_c) == ["A2", "D5"])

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

    print("--- audit selftest: %d controls, %d dead ---" % (total, total - fired))
    return total - fired


def main():
    if "--selftest" in sys.argv:
        sys.exit(1 if selftest() else 0)

    # ---- audit group 3 (pin) first: it gates the others --------------------
    with open(R1, "rb") as fh:
        blob = fh.read()
    h1 = hashlib.sha256(blob).hexdigest()[:16]
    note(h1 == R1_SHA and len(blob) == R1_BYTES, "PIN-r1",
         "verify_328_r1.py %s / %d B (expect %s / %d B; the r1 pack is untouched)"
         % (h1, len(blob), R1_SHA, R1_BYTES))

    rc1, rows1, sum1 = run_pack(R1)
    rc2, rows2, sum2 = run_pack(R2)

    # ---- audit group 1 (run) ----------------------------------------------
    note(rc1 == 0 and rc2 == 0, "RUN-exit",
         "r1 exit %d, r2 exit %d (expect 0, 0)" % (rc1, rc2))
    lost = lost_checks(rows1, rows2)
    note(not lost, "RUN-superset",
         "every r1 check appears in r2 with the same status; mismatched or missing: %s"
         % (lost if lost else "none"))
    extra = extra_checks(rows1, rows2)
    note(extra == EXPECTED_EXTRA, "RUN-extra",
         "checks added by r2 = %s (expect %s)" % (extra, EXPECTED_EXTRA))
    note(len(rows1) == 34 and len(rows2) == 40, "RUN-count",
         "r1 %d checks, r2 %d checks (expect 34, 40)" % (len(rows1), len(rows2)))
    print("      r1 summary: %s" % sum1)
    print("      r2 summary: %s" % sum2)

    # ---- audit group 2 (text) ---------------------------------------------
    t1, t2 = code_tail(R1), code_tail(R2)
    note(is_subsequence(t1, t2), "TEXT-subsequence",
         "all %d r1 code lines occur in r2 in order (r2 has %d): insertions only, "
         "no code line deleted or edited" % (len(t1), len(t2)))

    print("--- audit summary: %d assertions, %d failures ---" % (COUNT[0], len(FAILURES)))
    return 1 if FAILURES else 0


if __name__ == "__main__":
    sys.exit(main())