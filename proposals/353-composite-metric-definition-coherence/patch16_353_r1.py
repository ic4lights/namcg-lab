#!/usr/bin/env python3
"""patch16_353_r1.py - disclose the failed and non-terminating runs of this round, and correct the
step-5 expected-output block so it quotes what the probe diagnostic actually prints.

V1  The "Capped or dropped runs" table listed only three earlier-round rows. Five runs of THIS round
    ended non-zero or were dropped, and the execution directive requires each to be recorded with its
    exact command and cap:
      - `tworun_353_r1.py` first draft, rc=1. Its TEST 2 asserted that two wrapped runs MUST differ.
        Falsified by measurement: five of eight runs printed the same footer width. The script was
        rewritten to measure and to assert only the invariants; the second version passes.
      - `pins_353_r1.py` first run, rc=1. `SELF.name` on a str. The pins file had already been
        written, so the defect was cosmetic; fixed and re-run.
      - `pins_353_r1.py` second run, rc=1. Its whole-file substring ban fired on the proposal's own
        explanation of the ban. Rescoped (fenced blocks + four positive invariants) rather than
        loosened; the third run passes.
      - the `out-r1-pins.txt` capture, dropped. Self-referential: the shell created the redirect
        target before the script ran, so the enumeration recorded its sha1-of-empty inside the file
        about to be filled. Deleted; the pins run is left uncaptured.
      - `patch11_353_r1.py`, rc=1 after a successful write. Its post-check expected two occurrences
        of its own filename; the file has three. Recorded, not corrected in place.

V2  Step 5 quoted three of the five lines the probe diagnostic prints and omitted its final report.
    The capture reads `scratch removed: False`, not True: on that run the `finally` block's removal
    of the ~5 GB scratch tree hit a Windows handle delay. The trees were removed afterwards by a
    retry loop and the current state was re-measured empty. The block now quotes all five lines and
    says what `False` meant, so the gatekeeper is not left to discover a discrepancy in the capture.

No `chNN L<n>` shorthand token and no mandated-form citation is added, so the audit's 77-citation
and 86-token counts are unchanged.
"""
import hashlib
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")

HERE = pathlib.Path(__file__).resolve().parent
TARGET = HERE / "proposal-r1.md"

raw = TARGET.read_bytes()
assert b"\r\n" not in raw, "proposal-r1.md is expected to be LF"
text = raw.decode("utf-8")
orig_len = len(raw)
edits = []


def sub(old, new, tag):
    global text
    n = text.count(old)
    assert n == 1, "%s: anchor matched %d times, expected 1" % (tag, n)
    text = text.replace(old, new)
    edits.append(tag)


# ------------------------------------------------------------- V2: step 5 quotes the real output
OLD_STEP5 = (
    "Expected invariant output (exit 0):\n"
    "```\n"
    "long probe  in PDF text (flat): False\n"
    "short probe in PDF text (flat): True\n"
    "long probe  in spliced SOURCE (flat): True\n"
    "```\n"
    "with the extracted window reading\n"
)
NEW_STEP5 = (
    "Expected invariant output (exit 0). The script prints five result lines; all five are quoted\n"
    "here because the fifth is a disclosure, not decoration:\n"
    "```\n"
    "long probe  in PDF text (raw): False\n"
    "long probe  in PDF text (flat): False\n"
    "short probe in PDF text (flat): True\n"
    "long probe  in spliced SOURCE (flat): True\n"
    "scratch removed: False\n"
    "```\n"
    "`scratch removed: False` is what the `finally` block reported on the run whose output is\n"
    "captured: removing a ~5 GB tree hit a Windows handle delay, so the script reported the state it\n"
    "could verify rather than assuming success. The trees were removed afterwards by a retry loop and\n"
    "the current state was re-measured: `%TEMP%\\namcg353*` is empty. This is recorded because a\n"
    "gatekeeper who re-runs step 5 and reads `True` would otherwise find the capture and the run\n"
    "disagreeing, and because reporting a cleanup that was not verified is the same error as reporting\n"
    "a derivation that was not done.\n"
    "\n"
    "With the extracted window reading\n"
)
sub(OLD_STEP5, NEW_STEP5, "V2")

# ------------------------------------------------------------- V1: this round's failed runs
OLD_TABLE_TAIL = (
    "| probe-extraction diagnostic (earlier round of work) | manual `pdftotext` on a kept scratch PDF | "
    "\u2014 | dropped: superseded by `diag_353_r1_probe.py`, which is reproducible |\n"
)
NEW_TABLE_TAIL = (
    "| probe-extraction diagnostic (earlier round of work) | manual `pdftotext` on a kept scratch PDF | "
    "\u2014 | dropped: superseded by `diag_353_r1_probe.py`, which is reproducible |\n"
    "| `tworun_353_r1.py`, first draft | `python -I scripts/run_capped.py --timeout 280 -- python -I .../tworun_353_r1.py` | 280 s | "
    "**rc=1, and the failure was the script's, not the measurement's**: TEST 2 asserted that two "
    "wrapped runs must differ. Falsified \u2014 five of eight runs printed the same footer width. "
    "Rewritten to measure and to assert only the invariants; the second version passes (rc=0, wall 3.0 s) |\n"
    "| `pins_353_r1.py`, first run | `python -I scripts/run_capped.py --timeout 120 -- python -I .../pins_353_r1.py` | 120 s | "
    "**rc=1**: `SELF.name` on a `str`. The pins file had already been written, so the defect was "
    "cosmetic. Fixed, re-run |\n"
    "| `pins_353_r1.py`, second run | as above | 120 s | "
    "**rc=1**: its whole-file substring ban fired on this proposal's own explanation of the ban. "
    "Rescoped to fenced blocks plus four positive invariants rather than loosened; third run passes "
    "(rc=0) |\n"
    "| the `out-r1-pins.txt` capture | shell redirect of the pins run into the proposal folder | "
    "\u2014 | **dropped**. Self-referential: the shell creates a redirect target before the script "
    "starts, so the enumeration recorded the sha1 of the empty string inside the file about to be "
    "filled. Deleted; the pins run is left uncaptured and `out-r1-final-pins.txt` is the record |\n"
    "| `patch11_353_r1.py` | `python -I scripts/run_capped.py --timeout 120 -- python -I .../patch11_353_r1.py` | 120 s | "
    "**rc=1 after a successful write**: its post-check expected two occurrences of its own filename "
    "and the file contains three. The edits are intact; the discrepancy is recorded here rather than "
    "corrected in the spent script |\n"
)
sub(OLD_TABLE_TAIL, NEW_TABLE_TAIL, "V1")

out = text.encode("utf-8")
assert b"\r\n" not in out, "CRLF crept in"
TARGET.write_bytes(out)

print("PATCH16-353 OK")
print("  edits applied: %s" % ", ".join(edits))
print("  bytes %d -> %d (%+d)" % (orig_len, len(out), len(out) - orig_len))
print("  sha1 %s" % hashlib.sha1(out).hexdigest())

t = TARGET.read_bytes().decode("utf-8")
assert "scratch removed: False" in t, "step 5 does not quote the real fifth line"
assert t.count("long probe  in PDF text (raw): False") == 1
assert t.count("### Capped or dropped runs") == 1
assert t.count("### Citation convention") == 1
assert t.count("**5. Probe diagnostic**") == 1
# every fenced block still free of stale counts
import re
for body in re.compile(r"^```[^\n]*\n(.*?)^```[^\n]*$", re.M | re.S).findall(t):
    for s in ("165/165", "all 165 verified", "parsed 165 citations", "85 shorthand"):
        assert s not in body, "stale %r inside a fenced block" % s
print("  PATCH16-353 post-checks OK")
