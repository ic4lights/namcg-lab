#!/usr/bin/env python3
"""patch10_353_r1.py - resync the shorthand-token count quoted in proposal-r1.md.

patch9 added reproduction-pack step 3, whose text quotes the audit's pass-(D) line and therefore
contains one more `chNN L<n>` shorthand token (`ch02 L120`). The audit now reports 86 tokens, not
85. Three places in the proposal quote the old number. `ch02 L120` is covered by verify_353_r1.py's
CITES list, so coverage is unaffected (86 tokens, 0 uncovered).

Anchored on exact unique substrings; match count asserted to be 1 for each. LF preserved.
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


sub(
    "- **Shorthand**: `chNN L<n>` in running text, resolved through the audit's `ALIAS` table. 85\n"
    "  tokens, 0 uncovered.",
    "- **Shorthand**: `chNN L<n>` in running text, resolved through the audit's `ALIAS` table. 86\n"
    "  tokens, 0 uncovered.",
    "W1",
)
sub(
    "AUDIT-353 PASS - 77/77 full citations verified against the live bytes; 85 shorthand tokens covered; 154 controls run with 0 spurious passes; negative control OK",
    "AUDIT-353 PASS - 77/77 full citations verified against the live bytes; 86 shorthand tokens covered; 154 controls run with 0 spurious passes; negative control OK",
    "W2",
)
sub(
    "`verify_353_r1.py CITES covers 175 (path, line) pairs`; `85 shorthand tokens; 0 uncovered`;",
    "`verify_353_r1.py CITES covers 175 (path, line) pairs`; `86 shorthand tokens; 0 uncovered`;",
    "W3",
)

out = text.encode("utf-8")
assert b"\r\n" not in out, "CRLF crept in"
TARGET.write_bytes(out)

print("PATCH10-353 OK")
print("  edits applied: %s" % ", ".join(edits))
print("  bytes %d -> %d (%+d)" % (orig_len, len(out), len(out) - orig_len))
print("  sha1 %s" % hashlib.sha1(out).hexdigest())

t = TARGET.read_bytes().decode("utf-8")
assert "85 shorthand" not in t, "stale 85 shorthand remains"
assert t.count("86 shorthand tokens") == 2, t.count("86 shorthand tokens")
assert t.count("86\n  tokens, 0 uncovered") == 1
print("  PATCH10-353 post-checks OK")
