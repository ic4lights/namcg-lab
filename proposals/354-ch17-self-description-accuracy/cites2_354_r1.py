"""Proposal 354 r1 citation verifier, part 2.

The non-.tex citations used in proposal-r1.md (ledger, run-cycle, the two scan
reports) plus the two ch17 citations that cites_354_r1.py does not carry. Same
exact-substring test, same printed list length.

Run from the repo root:
    python -I proposals/354-ch17-self-description-accuracy/cites2_354_r1.py
"""
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

CITES = [
    # the two ch17 citations missing from part 1
    ("chapters/ch17-agenda.tex", 538, r"\emph{OPEN; OPTIONAL research within the theory.} The claim given"),
    ("chapters/ch17-agenda.tex", 339, r"\paragraph{Problem D: local Lorentz invariance from Presentation~A.}"),
    ("chapters/ch17-agenda.tex", 121, r"\paragraph{Problem B: entanglement equilibrium from the path"),
    ("chapters/ch17-agenda.tex", 123, r"\emph{CRITICAL PATH; OPEN.} The fixed-algebra first-law identity"),
    ("chapters/ch17-agenda.tex", 757, r"Problem~D stays OPEN and CRITICAL PATH"),
    # run-cycle: the M3 routing rule
    (".claude/commands/run-cycle.md", 139, r"- **M3 / `PRIOR-CLAIM-ERROR`:** have the researcher write the correction as a proposal; integrate it on the"),
    # ledger: the routing queue item, the tally, the appH shift map, the 352 class
    ("reports/ledger.md", 11467, r"(3) ch17 self-description, claims E and F, including F-24 whose c_star=1 occurs nowhere but in the claim itself."),
    ("reports/ledger.md", 11445, r"F-13 severity arguable."),
    ("reports/ledger.md", 11465, r"PRE L4470-L4641 plus 8; PRE L4646-L12013 plus 10;"),
    ("reports/ledger.md", 11455, r"An M3 correction to a materially false claim already in the manuscript."),
    ("reports/ledger.md", 11461, r"NO STATUS LABEL CHANGED."),
    # the two scan reports
    ("scratch/scan-3a/verify-pass5-major.md", 24, r"| F | F-24 ch17 L579-L584, c_star=1 | **CONFIRMED** |"),
    ("scratch/scan-3a/verify-pass5-major.md", 23, r"| E | F-13 ch17 L799-L811 vs appE, appL | **CONFIRMED** (severity arguable) |"),
    ("scratch/scan-3a/verify-pass5-major.md", 299, r"**CONFIRMED.** On severity I part company slightly with the UPGRADE to MAJOR: this is a false"),
    ("scratch/scan-3a/verify-pass5-major.md", 316, r"value 1 to c_star.** The only place the string 'c_\star=1' occurs is ch17 L580 itself, i.e. the"),
    ("scratch/scan-3a/verify-pass5-major.md", 508, r"5e68dd9d80bbf9fbd7120147bc2b0f86c6f0af56, 12013 CRLF lines, 0 bare LF - matching"),
    ("scratch/scan-3a/pass-5.md", 632, r"### F-24  MAJOR  ch17 L579-L584  (a stated fact about the manuscript is not true of the manuscript)"),
    ("scratch/scan-3a/pass-5.md", 590, r"### F-13 (UPGRADED to MAJOR)  ch17 L799-L811 versus appE L161-L193 and appL L1-L23"),
]

ok = bad = 0
lines_out = []
for rel, ln, quoted in CITES:
    p = os.path.join(ROOT, rel.replace("/", os.sep))
    with open(p, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8", errors="replace")
    ls = text.split("\r\n") if "\r\n" in text else text.split("\n")
    actual = ls[ln - 1] if ln - 1 < len(ls) else "<PAST EOF>"
    hit = quoted in actual
    ok += hit
    bad += (not hit)
    lines_out.append("%s %s L%d" % ("OK " if hit else "BAD", rel, ln))
    if not hit:
        lines_out.append("     quoted : %r" % quoted)
        lines_out.append("     actual : %r" % actual[:200])

print("part-2 citations checked: %d   OK: %d   BAD: %d" % (len(CITES), ok, bad))
assert len(CITES) > 15, "citation list parsed too small; check the harness"
for l in lines_out:
    print(l)
assert bad == 0, "%d BAD citations" % bad
print("ALL PART-2 CITATIONS OK")

with open(os.path.join(os.path.dirname(__file__), "output_cites2_354_r1.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines_out) + "\npart-2 citations checked: %d   OK: %d   BAD: %d\nALL PART-2 CITATIONS OK\n"
        % (len(CITES), ok, bad))