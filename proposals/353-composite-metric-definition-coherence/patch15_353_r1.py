#!/usr/bin/env python3
"""patch15_353_r1.py - final bookkeeping: close the pins-file self-reference and finish the
spent-script list.

X1  An attempt to capture the pins run into `out-r1-pins.txt` produced a self-referential record.
    The shell creates the redirect target before the script starts, so when `pins_353_r1.py`
    enumerated the folder it saw `out-r1-pins.txt` at 0 bytes and wrote
    `out-r1-pins.txt  0  da39a3ee5e6b4b0d3255bfef95601890afd80709` - the sha1 of the empty string -
    into the very file that was about to be filled. The capture was deleted and the pins run is now
    left uncaptured: `out-r1-final-pins.txt` is the artifact, and it excludes itself. The note below
    the table says so, so the gatekeeper does not read a missing capture as a missing run.

X2  "The six `out-r1-*.txt` captures" is loose: `out-r1-final-pins.txt` also matches that glob. The
    phrase now names the six run captures listed in the table above it.

X3  The spent-script list stops at patch10. patch11, patch12, patch13 and patch14 are added, with
    the one defect each recorded (patch11's mis-specified post-check; patch12's falsified "must
    differ" assertion; patch13's stale pin and false description of the drift check; patch14's
    rescope). patch15 is named as this patch.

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


# ------------------------------------------------------------- X2: name the six
sub(
    "The six `out-r1-*.txt` captures are deliberately NOT pinned by byte count or sha1, and\n",
    "The six run captures listed in the table above are deliberately NOT pinned by byte count or\n"
    "sha1, and\n",
    "X2a",
)
sub(
    "sha1, and\n"
    "`tworun_353_r1.py` is the measurement that decision rests on.",
    "sha1, and `tworun_353_r1.py` is the measurement that decision rests on.",
    "X2b",
)

# ------------------------------------------------------------- X1: the pins run is not captured
OLD_TAIL = (
    "block, but would fail the `175/175 citations OK` requirement.\n"
    "\n"
)
NEW_TAIL = (
    "block, but would fail the `175/175 citations OK` requirement.\n"
    "\n"
    "The pins run itself is deliberately NOT captured to a file. An earlier attempt redirected it to\n"
    "`out-r1-pins.txt`, and the shell creates a redirect target before the script starts, so the\n"
    "enumeration inside `pins_353_r1.py` saw that file at 0 bytes and recorded its sha1 - the sha1 of\n"
    "the empty string, `da39a3ee...` - in the very file that was about to be filled. A self-reference\n"
    "cannot be closed by pinning; it is closed by not creating the artifact. `out-r1-final-pins.txt`\n"
    "is the record, and it excludes itself.\n"
    "\n"
)
sub(OLD_TAIL, NEW_TAIL, "X1")

# ------------------------------------------------------------- X3: finish the spent list
OLD_TAIL2 = (
    "- `patch13_353_r1.py` \u2014 this patch: names `pins_353_r1.py` in the table, says how the pins\n"
    "  file is regenerated and what it checks, and records patch12 and patch13 here.\n"
)
NEW_TAIL2 = (
    "- `patch13_353_r1.py` \u2014 named `pins_353_r1.py` in the table, described how the pins file is\n"
    "  regenerated, and recorded patch12 and patch13 here. Both of its substantive edits were wrong\n"
    "  and were corrected by patch14: it pinned the pins generator at a hash that its own next\n"
    "  revision invalidated, and it described the drift check as a whole-file ban after the check had\n"
    "  been resscoped.\n"
    "- `patch14_353_r1.py` \u2014 made the pins row pin-free and replaced the false description of the\n"
    "  drift check with what the script does, including why the first version was vacuous.\n"
    "- `patch15_353_r1.py` \u2014 this patch: records the pins-capture self-reference and why the pins\n"
    "  run is left uncaptured, tightens \"the six captures\" to the six named in the table, and\n"
    "  completes the spent-script list.\n"
)
sub(OLD_TAIL2, NEW_TAIL2, "X3")

out = text.encode("utf-8")
assert b"\r\n" not in out, "CRLF crept in"
TARGET.write_bytes(out)

print("PATCH15-353 OK")
print("  edits applied: %s" % ", ".join(edits))
print("  bytes %d -> %d (%+d)" % (orig_len, len(out), len(out) - orig_len))
print("  sha1 %s" % hashlib.sha1(out).hexdigest())

t = TARGET.read_bytes().decode("utf-8")
assert "The six `out-r1-*.txt` captures" not in t, "loose glob phrase remains"
assert "out-r1-pins.txt" in t, "the self-reference note is missing"
assert t.count("- `patch15_353_r1.py` \u2014 this patch") == 1
assert t.count("### Citation convention") == 1
assert t.count("**0. Capture-reproducibility measurement**") == 1
print("  PATCH15-353 post-checks OK")
