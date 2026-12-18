#!/usr/bin/env python3
"""verify_pins.py - item 225 (OS-vs-Krein-majorant fork): source-pin and
line-number verification for the fork analysis.

This package originates NO new mathematics; it states what the recorded
NAMCG framework forces and does not force. The gatekeeper's re-check is the
source reading, so this script reproduces the pins and the line-number probes
the proposal cites, against the live bytes.

Re-run from the repository root:
    python -I proposals/225-b-os-versus-krein-majorant-reading/verify_pins.py

Expected: every line prints MATCH or FOUND; the final line prints
ALL CHECKS PASS. Any MISMATCH / MISSING / FAIL is a failure (exit 1).
"""
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

FAILURES = []


def sha1(path):
    h = hashlib.sha1()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def check(label, got, want):
    ok = got == want
    print("%-52s %s  got=%r want=%r" % (label, "MATCH" if ok else "MISMATCH", got, want))
    if not ok:
        FAILURES.append(label)
    return ok


# ---- file pins (sha1 + size) ------------------------------------------------
PINS = {
    "chapters/appH-microscopic-proofs.tex": (
        "d39752ea2e28b887f800e1f73129dc4c80562bcf", 1350461),
    "reports/ledger.md": (
        "9969b893237f4539217c93c6ab3c563d02ba08ac", 1082291),
    "reports/graph/frontier.yaml": (
        "ada9eb5fb93d4e4bad4249c0a26185f6eb5d44b6", 2857590),
    "reports/sme-scout-20261215-1733.md": (
        "02bdbbb76ef8e716632a6b01c329641c88d7ab8a", None),
}
for rel, (want_sha, want_size) in PINS.items():
    path = os.path.join(ROOT, rel)
    check("sha1 " + rel, sha1(path), want_sha)
    if want_size is not None:
        check("size " + rel, os.path.getsize(path), want_size)

# ---- manuscript structure ---------------------------------------------------
appH = os.path.join(ROOT, "chapters/appH-microscopic-proofs.tex")
data = open(appH, "rb").read()
check("appH CRLF count", data.count(b"\r\n"), 6769)
check("appH bare LF", data.count(b"\n") - data.count(b"\r\n"), 0)
check("appH status-sentence count",
      data.count("Problem~B remains open and PROGRAMME CONDITIONAL.".encode()), 21)

# ---- line-number probes cited by the proposal -------------------------------
lines = data.split(b"\r\n")
PROBES = {
    2769: b"Osterwalder-Schrader reconstruction",          # item-224 (I) clause
    2730: b"Osterwalder-Schrader reconstruction",          # item-220 (I) clause
    2738: b"Osterwalder-Schrader reconstruction",          # item-221 (I) clause
    2748: b"Osterwalder-Schrader reconstruction",          # item-222 (I) clause
    2759: b"Osterwalder-Schrader reconstruction",          # item-223 (I) clause
    2796: b"Pairing.",                                     # Pairing sentence (item 219 re-tier)
    2991: b"conjugate of the half-space state",            # item-218 paragraph title
    2992: b"reflection of the chart alone",                # the three pairings
    2994: b"No reflection of the slice from the matrix algebra",  # Lemma O
    2996: b"gauge transformations select the pairing",     # gauge selection
    3000: b"not antisymmetric",                            # chart-alone fails gauge selection
    3002: b"Reflected two-point forms",                    # reflected forms / Krein structure
    3004: b"Consequence for",                              # Consequence for rho_D under (I)
    3006: b"The reconstruction is an input here",          # closer: (I) is an input
    4169: b"majorant in the sense of Krein spaces",        # recorded Krein majorant (D/E)
    4179: b"is a majorant of the covariant form",          # recorded Krein majorant (D/E)
    2226: b"microscopic dynamics",                         # Problem-B Missing step
}
for ln in sorted(PROBES):
    needle = PROBES[ln]
    found = ln <= len(lines) and needle in lines[ln - 1]
    check("line %d probe" % ln, found, True)

# ---- positive controls (the check must be able to fail) ---------------------
# A wrong line number must report MISSING, proving the probe is not vacuous.
ctrl = 2770 <= len(lines) and b"Osterwalder-Schrader reconstruction" in lines[2769]
check("positive control: L2770 must NOT carry the (I) probe", ctrl, False)
ctrl2 = 3005 <= len(lines) and b"The reconstruction is an input here" in lines[3004]
check("positive control: L3005 must NOT carry the input-here probe", ctrl2, False)

n = len(FAILURES)
print("")
if n == 0:
    print("ALL CHECKS PASS")
    sys.exit(0)
else:
    print("%d CHECK(S) FAILED: %s" % (n, ", ".join(FAILURES)))
    sys.exit(1)