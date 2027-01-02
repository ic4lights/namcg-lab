#!/usr/bin/env python3
"""tworun_353_r1.py - controlled measurement: which part of a captured run is reproducible?

Motivation. The shipped-file table in proposal-r1.md originally pinned byte counts and sha1 for the
five `out-r1-*.txt` captures. Those captures were produced through `scripts/run_capped.py`, which
appends a final `run_capped: rc=0 wall=<t>s` line. Two runs of the pack that differ only in that
footer produce different sha1 for the same checked content, so a pin on a wrapped capture is not a
re-runnable invariant: the gatekeeper would read the mismatch as a moved target.

An earlier draft asserted that two wrapped runs MUST differ. That is wrong and this script found it:
the footer is a wall-clock value, so two consecutive runs sometimes print the same width (measured:
one pair agreed at `wall=0.2s`, an earlier pair did not, 0.2s against 0.3s). A test whose outcome
depends on clock granularity is not a test. This script therefore measures instead of asserting, over
N repeated runs, and asserts only what is actually invariant.

  TEST 1  run `audit_353_r1.py` directly, twice.
          ASSERT: the two captures are byte-identical. The audit is deterministic, so its own
          output is a legitimate pin target.
  TEST 2  run the same command through `scripts/run_capped.py`, N=8 times.
          ASSERT (invariant, must hold on every run):
            (a) the footer-stripped bytes of every wrapped capture equal TEST 1's bytes exactly;
            (b) every differing line, across all pairs, is a `run_capped:` footer line;
            (c) the final non-footer line is the same `AUDIT-353 PASS - ...` line in all N runs.
          MEASURE (reported, not asserted): the number of distinct footer strings and distinct
          sha1 values observed. >= 2 distinct sha1 values is the direct evidence that pinning a
          wrapped capture is unstable.

Exit 0 if every ASSERT holds; 1 otherwise. The MEASURE line is printed either way so the reader can
see the granularity effect rather than have it folded into a pass/fail.

Run:  python -I proposals/353-composite-metric-definition-coherence/tworun_353_r1.py
"""
import hashlib
import pathlib
import subprocess
import sys

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
AUDIT = str(HERE / "audit_353_r1.py")
CAPPED = str(ROOT / "scripts" / "run_capped.py")
PY = sys.executable
N = 8


def sha(b):
    return hashlib.sha1(b).hexdigest()


def split(blob):
    return blob.split(b"\r\n")


def footer(lines):
    return [ln for ln in lines if ln.startswith(b"run_capped:")]


def nonfooter(blob):
    return b"\r\n".join(ln for ln in split(blob) if not ln.startswith(b"run_capped:"))


def last_real(lines):
    for ln in reversed(lines):
        if ln.strip() and not ln.startswith(b"run_capped:"):
            return ln
    return b""


def main():
    fails = []

    print("=" * 72)
    print("TWORUN-353 TEST 1: the audit's own output, run directly, twice")
    direct = []
    for tag in ("A", "B"):
        proc = subprocess.run([PY, "-I", AUDIT], cwd=str(ROOT), capture_output=True)
        assert proc.returncode == 0, "audit failed on run %s: rc=%d" % (tag, proc.returncode)
        blob = proc.stdout + proc.stderr
        print("  run %s: %d bytes  sha1 %s" % (tag, len(blob), sha(blob)))
        direct.append(blob)
    if direct[0] != direct[1]:
        fails.append("test1")
        print("  FAIL the audit's own output is not deterministic")
        la, lb = split(direct[0]), split(direct[1])
        for i in range(min(len(la), len(lb))):
            if la[i] != lb[i]:
                print("    [%d] A %r" % (i, la[i]))
                print("    [%d] B %r" % (i, lb[i]))
    else:
        print("  byte-identical: True")
        print("  => the audit is deterministic; its own output IS a legitimate pin target")
    reference = direct[0]

    print("=" * 72)
    print("TWORUN-353 TEST 2: the same command through run_capped, N=%d" % N)
    wrapped = []
    for k in range(N):
        proc = subprocess.run(
            [PY, "-I", CAPPED, "--timeout", "200", "--", PY, "-I", AUDIT],
            cwd=str(ROOT), capture_output=True,
        )
        assert proc.returncode == 0, "capped audit failed on run %d: rc=%d" % (k, proc.returncode)
        blob = proc.stdout + proc.stderr
        wrapped.append(blob)
        f = footer(split(blob))
        print("  run %d: %4d bytes  sha1 %s  footer %r"
              % (k, len(blob), sha(blob), f[0].decode("utf-8", "replace") if f else None))

    # (a) footer-stripped bytes equal the direct output, every run
    bad_a = [k for k, b in enumerate(wrapped) if nonfooter(b) != reference]
    print("  (a) footer-stripped == direct output, on every run: %s" % (not bad_a))
    if bad_a:
        fails.append("test2a")
        print("      FAIL runs %s" % bad_a)

    # (b) every differing line across all pairs is a footer line
    bad_b = []
    for i in range(len(wrapped)):
        for j in range(i + 1, len(wrapped)):
            la, lb = split(wrapped[i]), split(wrapped[j])
            if len(la) != len(lb):
                bad_b.append((i, j, "length"))
                continue
            for idx in range(len(la)):
                if la[idx] != lb[idx] and not la[idx].startswith(b"run_capped:"):
                    bad_b.append((i, j, idx, la[idx], lb[idx]))
    print("  (b) all differing lines are run_capped footers: %s" % (not bad_b))
    if bad_b:
        fails.append("test2b")
        for row in bad_b[:6]:
            print("      %r" % (row,))

    # (c) the final non-footer line is the same AUDIT-353 PASS line in all runs
    reals = {last_real(split(b)) for b in wrapped} | {last_real(split(reference))}
    ok_c = len(reals) == 1 and next(iter(reals)).startswith(b"AUDIT-353 PASS")
    print("  (c) one identical AUDIT-353 PASS line across all %d wrapped runs and the direct "
          "run: %s" % (N, ok_c))
    if not ok_c:
        fails.append("test2c")
        for r in reals:
            print("      %r" % (r[:96],))

    footers = {footer(split(b))[0] for b in wrapped if footer(split(b))}
    hashes = {sha(b) for b in wrapped}
    print("  MEASURE: %d distinct footer strings, %d distinct sha1 values over %d runs"
          % (len(footers), len(hashes), N))
    for f in sorted(footers):
        print("           %r" % f.decode("utf-8", "replace"))
    if len(hashes) >= 2:
        print("  => direct evidence: the same checked content yields %d different sha1 values "
              "purely from the footer. Pinning a wrapped capture is unstable." % len(hashes))
    else:
        print("  => note: this batch happened to print one footer width, so the instability did "
              "not appear here. It is a clock-granularity effect, not an absence: an earlier pair "
              "of runs measured 0.2s against 0.3s for the same 1017 bytes. The pin is therefore "
              "still not safe, and TEST 1 shows the deterministic object to pin instead.")

    print("=" * 72)
    if fails:
        print("TWORUN-353 FAIL - %s" % sorted(set(fails)))
        return 1
    print("TWORUN-353 PASS - TEST 1: the audit's own output is byte-identical across runs "
          "(%d bytes, sha1 %s). TEST 2: over %d wrapped runs the footer-stripped bytes equal that "
          "output exactly, every differing line is a run_capped footer, and one AUDIT-353 PASS line "
          "is common to all; %d distinct sha1 values were observed, which is the direct evidence "
          "that a sha1 pin on a wrapped capture is not a re-runnable invariant."
          % (len(reference), sha(reference), N, len(hashes)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
