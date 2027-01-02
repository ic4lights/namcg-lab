#!/usr/bin/env python3
"""pins_353_r2.py - regenerate out-r2-final-pins.txt for proposal 353, round 2.

Records the byte count and sha1 of every file in the proposal folder at the moment this script
runs, EXCLUDING the pins file itself (a file cannot contain its own hash).

Run this LAST, after every other edit to the folder.

Three checks differ from pins_353_r1.py, each forced by something round 2 actually did.

(1) MARKERS ARE COUNTED AS HEADING LINES, NOT AS SUBSTRINGS. Round 1's script required each of
    the thirteen mandated markers to occur exactly once as a substring. That is wrong for round 2
    and would have failed for the wrong reason: this proposal has to NAME `## Proposed changes`
    and `## Verification scripts` in prose, because the payload-invariant claim is stated in
    terms of that span. Measured: `## Proposed changes` occurs 4 times as a substring and once as
    a heading line; `## Verification scripts` 4 and 1; `## Decisions Taken` 2 and 1. Counting
    heading lines keeps the structural assertion and stops it firing on the proposal describing
    its own structure.

(2) THE PAYLOAD SPAN IS CHECKED AGAINST ROUND 1. The claim "the payload is unchanged" is the
    central claim of this round, so it is checked here rather than asserted: the lines from the
    `## Proposed changes` heading to the `## Verification scripts` heading must be identical in
    proposal-r1.md and proposal-r2.md. Round 1's script could not do this because there was no
    earlier round to compare against.

(3) THE DRIFT CHECK IS RESCOPED. Round 1 banned four stale counts inside fenced expected-output
    blocks. Round 2 bans those plus the counts this round superseded: the 99-token shorthand
    figure that `patch_353_r2d.py` corrected to 101, the 14367-byte and `83f02ee2...` values of
    the first working `audit_353_r2.py`, which `patch_353_r2b.py` superseded. It does NOT ban
    "86 shorthand": that is the round-1 audit's true count and step 3a quotes it correctly.

The positive invariants are the lines a re-run must reproduce. They are listed in the proposal
under "Reproduction pack" and re-checked here so the pins file cannot certify a proposal whose
quoted invariants have drifted.

Run:  python -I proposals/353-composite-metric-definition-coherence/pins_353_r2.py
"""
import hashlib
import pathlib
import re
import sys

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "out-r2-final-pins.txt"
SELF = OUT.name
PROP = HERE / "proposal-r2.md"
PROP1 = HERE / "proposal-r1.md"

R1_BYTES = 82714
R1_SHA1 = "8af502ba596c8b0fa9bf9908da77b8e85c49d8b1"

FENCE_RX = re.compile(r"^```[^\n]*\n(.*?)^```[^\n]*$", re.M | re.S)
STALE_IN_FENCE = ("165/165", "all 165 verified", "parsed 165 citations", "85 shorthand",
                  "99 shorthand", "99 tokens", "14367", "83f02ee2")

POSITIVE = (
    "175/175 citations OK",
    "175/175 exact substring matches",
    "175 (path, line) pairs",
    "144/144 full citations verified against the live bytes",
    "101 shorthand tokens covered",
    "288 controls run",
    "79/79 full citations verified against the live bytes",
    "86 shorthand tokens covered",
    "CENSUS-353-R2 PASS",
    "disagreements: 0",
    "82714 B sha1 8af502ba596c",
    "**24** [22]",
    "**42** [35]",
    "cannot be typed *as a vierbein*",
    "not a different field",
)

markers = [
    "## Result",
    "## Target and status",
    "## Source reading",
    "## Research and reasoning",
    "## Claim classification",
    "## Proposed changes",
    "## Verification scripts",
    "## Decisions Taken",
    "## Milestone assessment",
    "## Status-label recommendation",
    "## Author decision needed",
    "## Remaining open step",
    "## Special instructions for the gatekeeper",
]


def heading_index(text, marker):
    """Index of the heading LINE for marker, or None. Substring mentions are ignored."""
    for i, line in enumerate(text.split("\n")):
        if line.strip() == marker:
            return i
    return None


def payload_span(text):
    lines = text.split("\n")
    idx = [i for i, l in enumerate(lines) if l.startswith("## ")]
    for j, i in enumerate(idx):
        if lines[i].strip() == "## Proposed changes":
            assert j + 1 < len(idx), "no section after '## Proposed changes'"
            return lines[i:idx[j + 1]]
    raise KeyError("## Proposed changes")


# ---------------------------------------------------------- pre-write drift check
prop_bytes = PROP.read_bytes()
prop = prop_bytes.decode("utf-8")
assert "\r" not in prop, "proposal-r2.md must be LF, like proposal-r1.md"

r1_bytes = PROP1.read_bytes()
assert len(r1_bytes) == R1_BYTES, ("proposal-r1.md size moved", len(r1_bytes))
assert hashlib.sha1(r1_bytes).hexdigest() == R1_SHA1, "proposal-r1.md sha1 moved"
prop1 = r1_bytes.decode("utf-8")

fences = FENCE_RX.findall(prop)
assert fences, "no fenced code blocks found; the parser is wrong"
bad = []
for k, body in enumerate(fences):
    for s in STALE_IN_FENCE:
        if s in body:
            bad.append((k, s))
assert not bad, "stale count inside a fenced expected-output block: %s" % bad

missing_pos = [s for s in POSITIVE if s not in prop]
assert not missing_pos, "positive invariant missing from the proposal: %s" % missing_pos

lines_p = prop.split("\n")
counts = {m: sum(1 for l in lines_p if l.strip() == m) for m in markers}
wrong = {m: n for m, n in counts.items() if n != 1}
assert not wrong, "mandated section headings wrong (expected exactly 1 each): %s" % wrong
order = [heading_index(prop, m) for m in markers]
assert None not in order, "a mandated heading line is missing"
assert order == sorted(order), "mandated sections are out of order"

span2 = payload_span(prop)
span1 = payload_span(prop1)
assert span2 == span1, (
    "PAYLOAD CONTAMINATED: the span from '## Proposed changes' to '## Verification scripts' "
    "differs between round 1 and round 2 (%d vs %d lines)" % (len(span1), len(span2)))
span_sha = hashlib.sha1("\n".join(span2).encode("utf-8")).hexdigest()

# ---------------------------------------------------------- write
lines = []
lines.append("out-r2-final-pins.txt - proposal 353-composite-metric-definition-coherence, round 2")
lines.append("Regenerated by pins_353_r2.py. Excludes this file (a file cannot contain its own hash).")
lines.append("")
lines.append("Drift check passed before writing:")
lines.append("  - proposal-r1.md untouched: %d B sha1 %s" % (len(r1_bytes), R1_SHA1))
lines.append("  - %d fenced expected-output blocks scanned; none contains a stale count"
             % len(fences))
lines.append("  - %d positive invariants present in proposal-r2.md" % len(POSITIVE))
lines.append("  - all %d mandated section headings present exactly once and in order"
             % len(markers))
lines.append("    (counted as heading LINES, not substrings: '## Proposed changes' occurs 4 times")
lines.append("     as a substring and once as a heading, because the proposal names the span in prose)")
lines.append("  - PAYLOAD SPAN identical between round 1 and round 2: %d lines, sha1 %s"
             % (len(span2), span_sha))
lines.append("")
lines.append("%-52s %9s  %s" % ("file", "bytes", "sha1"))
lines.append("%-52s %9s  %s" % ("-" * 52, "-" * 9, "-" * 40))

entries = []
for p in sorted(HERE.iterdir()):
    if not p.is_file() or p.name == SELF:
        continue
    b = p.read_bytes()
    entries.append((p.name, len(b), hashlib.sha1(b).hexdigest()))
    lines.append("%-52s %9d  %s" % (p.name, len(b), hashlib.sha1(b).hexdigest()))

lines.append("")
lines.append("%d files recorded." % len(entries))
lines.append("")
lines.append("NOTE on the out-r2-*.txt captures. Their sha1 below is the copy shipped here, not a")
lines.append("re-runnable invariant: each ends with a `run_capped: rc=0 wall=<t>s` footer whose")
lines.append("value is a clock reading. Round 1 measured this with tworun_353_r1.py - over 8")
lines.append("wrapped runs of identical checked content, 2 distinct footer strings and 2 distinct")
lines.append("sha1 values, while the footer-stripped bytes equalled the directly-run output")
lines.append("exactly on every run and one AUDIT-353 PASS line was common to all. Round 2 did not")
lines.append("re-run that measurement; the decision to leave the captures unpinned is inherited")
lines.append("from it and is stated in the proposal under 'Verification scripts'. Re-check the")
lines.append("final invariant lines quoted in the reproduction pack, not these hashes.")
lines.append("")
lines.append("NOTE on proposal-r1.md. It is a reviewed artefact and round 2 did not edit it. Its")
lines.append("pin above is the value census_353_r2.py section (0) re-asserts on every run, and")
lines.append("audit_353_r1.py still audits it (capture out-r2-audit-r1.txt).")
lines.append("")

OUT.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
print("PINS-353-R2 OK")
print("  proposal-r1.md untouched: %d B sha1 %s" % (len(r1_bytes), R1_SHA1))
print("  drift check: %d fenced blocks clean, %d positive invariants, %d headings in order"
      % (len(fences), len(POSITIVE), len(markers)))
print("  payload span identical to round 1: %d lines sha1 %s" % (len(span2), span_sha))
print("  %d files recorded (excluding %s)" % (len(entries), SELF))
print("  %s: %d bytes  sha1 %s" % (SELF, OUT.stat().st_size,
                                   hashlib.sha1(OUT.read_bytes()).hexdigest()))
for name, n, h in entries:
    print("    %-52s %9d  %s" % (name, n, h))