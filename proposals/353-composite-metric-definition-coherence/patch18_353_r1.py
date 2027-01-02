#!/usr/bin/env python3
"""patch18_353_r1.py - record the one consequence of R10 that a future integrator will hit.

R10 proposes a one-line fix to `scripts/payload_kit.py`. Two citations in this proposal's residual
table quote that file at L419 and L420, and `audit_353_r1.py` verifies them against the live bytes
as it verifies every other citation. So the moment the fix lands, those two citations fail - not
because the proposal is wrong but because the lines moved. That is the correct behaviour of an
exact-line citation harness, and it is worth one sentence here so the failure is not misread as a
defect in this package.

The sentence goes in the gatekeeper notes, next to the existing note about the appH pin, which is
the same class of event (a pin or citation invalidated by another chain's legitimate edit).

No citation and no `chNN L<n>` shorthand token is added, so the audit's 79 / 86 / 158 counts are
unchanged by this patch.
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


OLD = (
    "  independent exact-line substring tests and will fail on their own if appH shifts, which is the\n"
    "  real signal.\n"
)
NEW = (
    "  independent exact-line substring tests and will fail on their own if appH shifts, which is the\n"
    "  real signal.\n"
    "- **Two citations point into shared tooling, and residual R10 proposes changing it.** The R10\n"
    "  row quotes `scripts/payload_kit.py` at L419 and L420, and the audit verifies those against\n"
    "  the live bytes like every other citation. If the one-line cleanup fix R10 recommends is ever\n"
    "  applied, those line numbers move and the audit will report two BAD citations. That is the\n"
    "  harness working, not this package going stale: re-pin the two lines to their new numbers, or\n"
    "  drop R10 from the residual table once the fix has landed. `scripts/payload_kit.py` is not\n"
    "  modified in this round (`git status` lists only `chapters/appH-microscopic-proofs.tex`,\n"
    "  `reports/ledger.md` and `scripts/verify_pairs.py` as modified, all by other chains).\n"
)
sub(OLD, NEW, "Z1")

out = text.encode("utf-8")
assert b"\r\n" not in out, "CRLF crept in"
TARGET.write_bytes(out)

print("PATCH18-353 OK")
print("  edits applied: %s" % ", ".join(edits))
print("  bytes %d -> %d (%+d)" % (orig_len, len(out), len(out) - orig_len))
print("  sha1 %s" % hashlib.sha1(out).hexdigest())

t = TARGET.read_bytes().decode("utf-8")
assert t.count("- **Two citations point into shared tooling") == 1
assert t.count("### Notes for the gatekeeper re-running this pack") == 1
assert t.count("### Citation convention") == 1
print("  PATCH18-353 post-checks OK")
