#!/usr/bin/env python3
"""Resync the six count strings inside proposal-r2.md to freshly measured values, to a fixed point.

`patch_353_r2.py` computed its own citation and shorthand counts before the file was finished, and
`patch_353_r2c.py` then added two shorthand tokens (the capped-runs row names ch04 L285 and
ch09 L399). So the proposal quoted 99 shorthand tokens where `audit_353_r2.py` measures 101. A
proposal that quotes a stale count is the same defect as one that quotes an unmeasured count, which
is what finding F1 was about, so this script does not patch the two numbers by hand: it measures
all six count strings with the audit's own regexes, substitutes the measured values, re-measures,
and asserts the result is a fixed point. If a substitution ever changed the count it was
substituting, the assertion fires and nothing is written.

Run:  python -I proposals/353-composite-metric-definition-coherence/patch_353_r2d.py
"""
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R2 = os.path.join(HERE, "proposal-r2.md")

# The same two regexes audit_353_r2.py uses, so the count quoted in the proposal is by
# construction the count the audit will report.
CITE_RX = re.compile(r"`([A-Za-z0-9_./\-]+\.(?:tex|md|py))`\s+L(\d+)\s+-\s+'([^']*)'")
SHORT_RX = re.compile(r"\bch(\d{2})\s+L(\d+)")
R1_CITATIONS = 79


def counts(text):
    return len(CITE_RX.findall(text)), len(SHORT_RX.findall(text))


def main():
    sys.dont_write_bytecode = True
    with open(R2, "rb") as fh:
        raw = fh.read()
    text = raw.decode("utf-8")
    assert "\r" not in text
    nc, ns = counts(text)
    print("measured before: %d citations, %d shorthand tokens, %d controls"
          % (nc, ns, 2 * nc))

    # Each entry: (regex, replacement template, label). The templates take (nc, ns).
    PATS = [
        (r"This proposal carries \d+ of them",
         lambda c, s: "This proposal carries %d of them" % c,
         "citation-convention: citations carried"),
        (r"round 2 adds \d+,",
         lambda c, s: "round 2 adds %d," % (c - R1_CITATIONS),
         "citation-convention: citations added in round 2"),
        (r"\n  \d+ tokens, 0 uncovered\.",
         lambda c, s: "\n  %d tokens, 0 uncovered." % s,
         "citation-convention: shorthand tokens"),
        (r"AUDIT-353-R2 PASS - \d+/\d+ full citations verified against the live bytes; "
         r"\d+ shorthand tokens covered; \d+ controls run",
         lambda c, s: ("AUDIT-353-R2 PASS - %d/%d full citations verified against the live "
                       "bytes; %d shorthand tokens covered; %d controls run" % (c, c, s, 2 * c)),
         "reproduction pack step 3: expected audit output"),
        (r"`\d+ shorthand tokens; 0",
         lambda c, s: "`%d shorthand tokens; 0" % s,
         "reproduction pack step 3: intermediate invariants"),
        (r"both pass: \d+/\d+ on",
         lambda c, s: "both pass: %d/%d on" % (c, c),
         "reproduction pack step 3a: both audits"),
    ]

    out = text
    for pat, tmpl, label in PATS:
        hits = re.findall(pat, out)
        assert len(hits) == 1, ("pattern not unique", label, len(hits))
        new = tmpl(nc, ns)
        old = hits[0]
        if old != new:
            out = out.replace(old, new, 1)
            print("  updated %-52s %r -> %r" % (label, old[:60], new[:60]))
        else:
            print("  already correct %-49s %r" % (label, old[:60]))

    nc2, ns2 = counts(out)
    assert (nc2, ns2) == (nc, ns), ("the resync moved the counts it was fixing",
                                    (nc, ns), (nc2, ns2))
    out = out.replace("@@NCITE@@", str(nc)).replace("@@NSHORT@@", str(ns)) \
             .replace("@@NCTRL@@", str(2 * nc))
    assert "@@" not in out, "a placeholder survived"
    nc3, ns3 = counts(out)
    assert (nc3, ns3) == (nc, ns), "placeholder substitution moved the counts"
    if out == text:
        print("fixed point reached with no change; nothing written")
        print("RESYNC-353-R2 OK (no change)")
        return 0
    assert "\r" not in out
    blob = out.encode("utf-8")
    with open(R2, "wb") as fh:
        fh.write(blob)
    print("proposal-r2.md after: %d B, sha1 %s" % (len(blob), hashlib.sha1(blob).hexdigest()))
    print("fixed point: %d citations, %d shorthand tokens, %d controls" % (nc, ns, 2 * nc))
    print("RESYNC-353-R2 OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())