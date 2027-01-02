#!/usr/bin/env python3
"""patch12_353_r1.py - remove a non-reproducible pin from the shipped-file table, add the
measurement that motivates it, and make the spent-script wording count-free.

Four defects found by re-measuring after patch11.

Y1  The table pinned byte counts and sha1 for the five `out-r1-*.txt` captures. Those captures were
    produced through `scripts/run_capped.py`, which appends a `run_capped: rc=0 wall=<t>s` footer,
    and that value is a clock reading. `tworun_353_r1.py` measures the consequence over N=8 runs:
    the audit's own output, run directly, is byte-identical every time (989 B, sha1 2b3daf38...);
    the footer-stripped wrapped output equals it exactly on all eight runs; one `AUDIT-353 PASS`
    line is common to all eight and to the direct runs; and every differing line across all pairs is
    a footer line. Yet the wrapped captures take TWO distinct sha1 values (e52e9bb0... and
    add8a2cce...) purely because the footer read wall=0.2s on five runs and wall=0.3s on three.
    Same checked content, two hashes. A pin that re-running the pack cannot reproduce is worse than
    no pin: the gatekeeper would read the mismatch as a moved target. The capture rows are replaced
    by a pointer to `out-r1-final-pins.txt` plus a note below the table.

    An earlier draft of this patch asserted that two wrapped runs MUST differ. That is wrong and the
    measurement caught it: two consecutive runs sometimes print the same footer width, and an
    earlier pair of this package's own runs did. A test whose outcome depends on clock granularity
    is not a test, so `tworun_353_r1.py` measures and asserts only the invariants.

Y2  The spent-script note named a count ("Eleven ... scripts", "eleven spent scripts"). Every
    bookkeeping patch increments it, so the count is a moving target inside a document that is
    itself being patched. The wording is made count-free.

Y3  Records that patch11's final post-check assertion was mis-specified: it expected two occurrences
    of its own filename and the file contains three (table row, spent-list intro, bullet). The
    assertion fired AFTER `write_bytes`, so patch11's edits are intact and only its exit code was
    wrong (rc=1). Left uncorrected in the spent script; recorded here instead.

Y4  Adds `tworun_353_r1.py` and its capture to the shipped-file table, and a reproduction-pack
    step 0 for it, since it is the measurement that justifies Y1 and takes about 3 s.

Anchored on exact unique substrings; match count asserted to be 1 for each. LF preserved.
This patch adds no `chNN L<n>` shorthand token and no mandated-form citation, so the audit's
77-citation and 86-token counts are unchanged by it.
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


# ------------------------------------------------------------- Y1: table intro + capture rows
sub(
    "All in `proposals/353-composite-metric-definition-coherence/`. Final sha1 of each shipped file:",
    "All in `proposals/353-composite-metric-definition-coherence/`. Final sha1 of each shipped\n"
    "script:",
    "Y1a",
)

OLD_ROWS = (
    "| `out-r1-gen.txt` | 3876 | `564060f027ad09e424f0d3abf142f3a0cee42418` |\n"
    "| `out-r1-verify.txt` | 8145 | `4ec8084bcc0dca9f91617517818f8956d81bd84e` |\n"
    "| `out-r1-cert.txt` | 1901 | `f5f1ec0933152b2d1915490c5592e391db62a8c2` |\n"
    "| `out-r1-cert-diag.txt` | 2022 | `fbd8beba65fba4bba4d23a6987d561b74597a9a6` |\n"
    "| `out-r1-audit.txt` | 1017 | `e52e9bb0c86ebcd5b0f995ffc217b4e1444737fe` |\n"
    "| `out-r1-final-pins.txt` | regenerated last | cannot contain its own hash |\n"
)
NEW_ROWS = (
    "| `tworun_353_r1.py` | measured in step 0 | `see out-r1-final-pins.txt` |\n"
    "| `out-r1-gen.txt`, `out-r1-verify.txt`, `out-r1-cert.txt`, `out-r1-cert-diag.txt`,\n"
    "`out-r1-audit.txt`, `out-r1-tworun.txt` | not pinned | not pinned - see the note below |\n"
    "| `out-r1-final-pins.txt` | regenerated last | cannot contain its own hash |\n"
)
sub(OLD_ROWS, NEW_ROWS, "Y1b")

NOTE_ANCHOR = "Eleven one-shot scripts in this folder are SPENT:"
NOTE = (
    "The six `out-r1-*.txt` captures are deliberately NOT pinned by byte count or sha1, and\n"
    "`tworun_353_r1.py` is the measurement that decision rests on. Each capture ends with a\n"
    "`run_capped: rc=0 wall=<t>s` footer printed by `scripts/run_capped.py`, and that value is a\n"
    "clock reading. Over N=8 back-to-back runs of `audit_353_r1.py` through the wrapper: the\n"
    "audit's own output, run directly, is byte-identical every time (989 B, sha1 `2b3daf38...`);\n"
    "the footer-stripped wrapped output equals those bytes exactly on all eight runs; one\n"
    "`AUDIT-353 PASS` line is common to all eight and to the direct runs; and every differing line\n"
    "across all pairs is a footer line. Yet the wrapped captures take **two** distinct sha1 values,\n"
    "`e52e9bb0...` and `add8a2cce...`, because the footer read `wall=0.2s` on five runs and\n"
    "`wall=0.3s` on three. Same checked content, two hashes. A pin on a wrapped capture is therefore\n"
    "not a re-runnable invariant, and a gatekeeper who re-ran the pack would see a mismatch that\n"
    "means nothing.\n"
    "\n"
    "One correction is recorded because it is the reason the test measures rather than asserts. An\n"
    "earlier draft required two wrapped runs to differ. They do not always: two consecutive runs\n"
    "sometimes print the same footer width, and an earlier pair of this package's own runs did.\n"
    "A test whose outcome depends on clock granularity is not a test. The invariants to re-check are\n"
    "the final lines quoted in the reproduction pack (`GEN-353 OK`, the `RESULT: ALL PASS - ...`\n"
    "line, `CERT-353 PASS`, `AUDIT-353 PASS - ...`); `out-r1-final-pins.txt` records the byte count\n"
    "and sha1 of the copies shipped here and is regenerated after the last edit to this file.\n"
    "\n"
)
sub(NOTE_ANCHOR, NOTE + NOTE_ANCHOR, "Y1c")

# ------------------------------------------------------------- Y2: count-free spent wording
sub(
    "Eleven one-shot scripts in this folder are SPENT: `patch_353_r1.py` through\n"
    "`patch11_353_r1.py`, and `diag_353_f1.py`. Each asserts that its anchor matches exactly once,\n"
    "so re-running any of them now fails by design. They are kept as the audit trail of what\n"
    "changed in this round and why:",
    "Every one-shot script in this folder named `patch*_353_r1.py`, together with `diag_353_f1.py`,\n"
    "is SPENT. Each asserts that its anchor matches exactly once, so re-running any of them now\n"
    "fails by design. They are kept as the audit trail of what changed in this round and why:",
    "Y2a",
)
sub(
    "Two lessons are recorded because they are why this folder carries eleven spent scripts. First, a\n",
    "Two lessons are recorded because they are why this folder carries a dozen spent scripts. First, a\n",
    "Y2b",
)
sub(
    "| `patch_353_r1.py` ... `patch11_353_r1.py`, `diag_353_f1.py` | spent | spent |",
    "| `patch_353_r1.py` ... `patchN_353_r1.py`, `diag_353_f1.py` | spent | spent |",
    "Y2c",
)

# ------------------------------------------------------------- Y3: record patch11/patch12
OLD_TAIL = (
    "- `patch11_353_r1.py` \u2014 this patch: the audit capture hash, the spent-script count, and the\n"
    "  table's spent row.\n"
)
NEW_TAIL = (
    "- `patch11_353_r1.py` \u2014 replaced the audit capture hash in the table and made the spent-script\n"
    "  wording count-aware. Its final post-check assertion was mis-specified: it expected two\n"
    "  occurrences of its own filename and the file contains three (the table row, the spent-list\n"
    "  intro, and its own bullet). The assertion fired after `write_bytes`, so patch11's edits are\n"
    "  intact and only its exit code was wrong (rc=1). The spent script is left as it ran; the\n"
    "  discrepancy is recorded here rather than corrected in place.\n"
    "- `patch12_353_r1.py` \u2014 this patch. Removed the capture pins from the table and added the\n"
    "  N=8 measurement that justifies it (Y1), made the spent-script wording count-free (Y2),\n"
    "  recorded the patch11 assertion defect (Y3), and added `tworun_353_r1.py` plus a\n"
    "  reproduction-pack step 0 for it (Y4). It adds no shorthand token and no mandated-form\n"
    "  citation, so the audit's counts are unchanged by it.\n"
)
sub(OLD_TAIL, NEW_TAIL, "Y3")

# ------------------------------------------------------------- Y4: reproduction-pack step 0
OLD_PACK = (
    "Run from the repository root, in this order. Every command carries an explicit cap.\n"
    "\n"
    "**1. Generator** \u2014 applies the eleven edits in memory, runs the kit guards and their controls,\n"
)
NEW_PACK = (
    "Run from the repository root, in this order. Every command carries an explicit cap.\n"
    "\n"
    "**0. Capture-reproducibility measurement** (optional; about 3 s; justifies the unpinned\n"
    "captures). Runs `audit_353_r1.py` directly twice and through `scripts/run_capped.py` eight\n"
    "times, then reports which bytes are invariant and which are not.\n"
    "\n"
    "```\n"
    "python -I scripts/run_capped.py --timeout 280 -- python -I proposals/353-composite-metric-definition-coherence/tworun_353_r1.py\n"
    "```\n"
    "\n"
    "Expected invariant output (exit 0):\n"
    "```\n"
    "  (a) footer-stripped == direct output, on every run: True\n"
    "  (b) all differing lines are run_capped footers: True\n"
    "  (c) one identical AUDIT-353 PASS line across all 8 wrapped runs and the direct run: True\n"
    "TWORUN-353 PASS\n"
    "```\n"
    "The `MEASURE:` line reports the number of distinct footer strings and distinct sha1 values;\n"
    "two distinct sha1 values over eight runs is the expected outcome and is the evidence for the\n"
    "note under the shipped-file table. A single distinct sha1 would mean this batch happened to\n"
    "print one footer width, not that the pin is safe - the script says so explicitly in that case.\n"
    "\n"
    "**1. Generator** \u2014 applies the eleven edits in memory, runs the kit guards and their controls,\n"
)
sub(OLD_PACK, NEW_PACK, "Y4")

out = text.encode("utf-8")
assert b"\r\n" not in out, "CRLF crept in"
TARGET.write_bytes(out)

print("PATCH12-353 OK")
print("  edits applied: %s" % ", ".join(edits))
print("  bytes %d -> %d (%+d)" % (orig_len, len(out), len(out) - orig_len))
print("  sha1 %s" % hashlib.sha1(out).hexdigest())

t = TARGET.read_bytes().decode("utf-8")
assert "e52e9bb0c86ebcd5b0f995ffc217b4e1444737fe" not in t, "stale capture pin remains"
assert "4ec8084bcc0dca9f91617517818f8956d81bd84e" not in t, "stale capture pin remains"
assert "564060f027ad09e424f0d3abf142f3a0cee42418" not in t, "stale capture pin remains"
assert "Eleven one-shot scripts" not in t, "count wording remains"
assert "eleven spent scripts" not in t, "count wording remains"
assert t.count("### Citation convention") == 1
assert t.count("**0. Capture-reproducibility measurement**") == 1
assert t.count("**3. Proposal-citation audit**") == 1
assert t.count("**5. Probe diagnostic**") == 1
assert t.count("TWORUN-353 PASS") == 1
print("  PATCH12-353 post-checks OK")
