#!/usr/bin/env python3
"""patch17_353_r1.py - record a measured defect in the shared cleanup path, correct the two
overclaims that depended on it, and resync the audit counts it changes.

W1  Measured twice, by running reproduction-pack step 4 and then listing `%TEMP%`:
    `scripts/payload_kit.py`'s `compile_cert(..., keep=False)` removes only its two subdirectories
        `scripts/payload_kit.py` L419 - '_rm(D); _rm(G)'
    and then reports
        `scripts/payload_kit.py` L420 - 'not os.path.exists(D) and not os.path.exists(G)'
    D and G are the two subdirectories the function creates under its `scratch` argument (L350-L351,
    cited as locators, not quotations). The top-level `scratch` argument is never removed. So a
    passing certificate prints `scratch trees removed: True` while leaving
    `%TEMP%\\namcg353-cert-r1` behind as an empty directory (measured: 0 entries, 0 bytes, both
    times). The report is true about D and G and misleading about the scratch root.

    This matters here for one reason. The proposal claimed "No live work remains:
    `%TEMP%\\namcg353*` is empty". That was true only because the leftover directory was removed by
    hand after each cert run. A claim that depends on an unrecorded manual step is not one the
    gatekeeper can reproduce, so it is replaced by the measurement plus the manual step, and the
    defect is recorded as residual R10 with the exact kit lines.

    `scripts/payload_kit.py` is shared, author-approved tooling and is NOT edited here: the
    proposal-only rule forbids it, and a fix to the kit belongs to the integrator or the author.

    Citation form: the two kit lines are quoted in the mandated form, so the audit parses them and
    the count moves 77 -> 79. L350-L351 are deliberately locators, not quotations: the text of L350
    contains single quotes (`tag + '-src'`), which the audit's quote pattern cannot represent, so
    quoting it would produce a citation the audit cannot verify. Saying where D and G are defined is
    the honest option; a malformed quotation is not.

W2  The same overclaim appears in the step-5 note. Corrected to say what was measured and that the
    re-measurement is a manual step, not something the kit guarantees.

W3  Resync every place that quotes the audit's counts: 77 -> 79 full citations, 154 -> 158
    controls. The historical "154 controls fired" inside the patch8 bullet is replaced by a
    count-free statement, because the count is two per citation and moves every time a citation is
    added; a note is added saying so, so the next reader does not have to rediscover this.

No `chNN L<n>` shorthand token is added, so the shorthand count stays 86.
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


# ------------------------------------------------------------- W1a: residual R10
OLD_R9 = (
    "| R9 | the E3a PDF probe is shortened | measured pdftotext artefact, evidenced in "
    "`out-r1-cert-diag.txt`; the clause is correct in the PDF and in the spliced source |\n"
)
NEW_R9 = OLD_R9 + (
    "| R10 | `scripts/payload_kit.py`'s `compile_cert(..., keep=False)` leaves the top-level scratch "
    "directory behind. It removes only the two subdirectories D and G that it creates under its "
    "`scratch` argument (L350-L351, locators) - `scripts/payload_kit.py` L419 - "
    "'_rm(D); _rm(G)' - and then reports `scripts/payload_kit.py` L420 - 'not os.path.exists(D) and "
    "not os.path.exists(G)'. The `scratch` argument itself is never removed. Measured twice by "
    "running step 4 and listing `%TEMP%`: a passing certificate prints `scratch trees removed: True` "
    "and leaves `namcg353-cert-r1` present with 0 entries and 0 bytes. The report is true about D "
    "and G and misleading about the scratch root | shared, author-approved tooling, and the "
    "proposal-only rule forbids editing it here. Not corrected. Recorded with the exact lines so the "
    "one-line fix (remove `scratch` too, or report the root separately) can be made where it "
    "belongs. Until then every run of step 4 leaves an empty directory that has to be removed by "
    "hand, and the cleanup claim under \"Capped or dropped runs\" depends on that hand step |\n"
)
sub(OLD_R9, NEW_R9, "W1a")

# ------------------------------------------------------------- W1b: the overclaim, corrected
OLD_CLEAN = (
    "No computation was launched in the background. No live work remains: `%TEMP%\\namcg353*` is empty and\n"
    "no `__pycache__` is left in the proposal folder (`verify_353_r1.py` sets `sys.dont_write_bytecode`).\n"
)
NEW_CLEAN = (
    "No computation was launched in the background, and no live work remains - but the second half of\n"
    "that sentence needs the measurement rather than the assertion. `compile_cert(..., keep=False)`\n"
    "removes only its two subdirectories (residual R10), so each run of step 4 leaves\n"
    "`%TEMP%\\namcg353-cert-r1` behind as an empty directory while printing `scratch trees removed:\n"
    "True`. Measured twice by listing `%TEMP%` after a passing certificate: present, 0 entries,\n"
    "0 bytes. It was removed by hand after each run, and `%TEMP%\\namcg353*` was re-measured empty as\n"
    "one of the last actions of this round. A gatekeeper who re-runs step 4 should expect the empty\n"
    "directory and should not read the kit's `True` as covering it. No `__pycache__` is left in the\n"
    "proposal folder: `verify_353_r1.py`, `audit_353_r1.py`, `tworun_353_r1.py` and\n"
    "`pins_353_r1.py` each set `sys.dont_write_bytecode` before importing anything.\n"
)
sub(OLD_CLEAN, NEW_CLEAN, "W1b")

# ------------------------------------------------------------- W2: step-5 note
OLD_S5 = (
    "could verify rather than assuming success. The trees were removed afterwards by a retry loop and\n"
    "the current state was re-measured: `%TEMP%\\namcg353*` is empty. This is recorded because a\n"
)
NEW_S5 = (
    "could verify rather assuming success. The tree was removed afterwards by a retry loop, and\n"
    "`%TEMP%\\namcg353*` was re-measured empty as one of the last actions of this round - see\n"
    "residual R10 for why that re-measurement is a manual step rather than something the kit\n"
    "guarantees. This is recorded because a\n"
)
NEW_S5 = NEW_S5.replace("rather assuming", "rather than assuming")
sub(OLD_S5, NEW_S5, "W2")

# ------------------------------------------------------------- W3: resync the audit counts
sub(
    "  splitting the file on CRLF. This proposal carries 77 of them; `audit_353_r1.py` re-parses and\n"
    "  re-tests all 77 against the live bytes, and runs 154 controls (line+1 and a one-character\n"
    "  corruption of each) that must all fail.\n",
    "  splitting the file on CRLF. This proposal carries 79 of them; `audit_353_r1.py` re-parses and\n"
    "  re-tests all 79 against the live bytes, and runs 158 controls (line+1 and a one-character\n"
    "  corruption of each) that must all fail. Both counts move by two per citation added, so they\n"
    "  are resynced whenever a citation is added; the audit prints all of them.\n",
    "W3a",
)
sub(
    "AUDIT-353 PASS - 77/77 full citations verified against the live bytes; 86 shorthand tokens covered; 154 controls run with 0 spurious passes; negative control OK",
    "AUDIT-353 PASS - 79/79 full citations verified against the live bytes; 86 shorthand tokens covered; 158 controls run with 0 spurious passes; negative control OK",
    "W3b",
)
sub(
    "Intermediate invariants that must hold: `parsed 77 citations`; `77 OK, 0 BAD`;\n",
    "Intermediate invariants that must hold: `parsed 79 citations`; `79 OK, 0 BAD`;\n",
    "W3c",
)
sub(
    "has not already been integrated. **0 spurious passes is the correct outcome**: each of the 154\n",
    "has not already been integrated. **0 spurious passes is the correct outcome**: each of the 158\n",
    "W3d",
)
sub(
    "  the correct outcome is 154 controls run with 0 spurious passes.\n",
    "  the correct outcome is that every control fails and the spurious-pass count is 0. The count\n"
    "  itself is two per citation and has moved; the audit prints it, so it is not repeated here.\n",
    "W3e",
)

out = text.encode("utf-8")
assert b"\r\n" not in out, "CRLF crept in"
TARGET.write_bytes(out)

print("PATCH17-353 OK")
print("  edits applied: %s" % ", ".join(edits))
print("  bytes %d -> %d (%+d)" % (orig_len, len(out), len(out) - orig_len))
print("  sha1 %s" % hashlib.sha1(out).hexdigest())

t = TARGET.read_bytes().decode("utf-8")
assert t.count("| R10 |") == 1
assert "No live work remains: `%TEMP%\\namcg353*` is empty and" not in t, "overclaim remains"
assert "77/77 full citations" not in t, "stale 77/77 remains"
assert "154 controls run with 0 spurious passes" not in t, "stale 154 remains"
assert t.count("### Citation convention") == 1
assert t.count("### Capped or dropped runs") == 1
print("  PATCH17-353 post-checks OK")
