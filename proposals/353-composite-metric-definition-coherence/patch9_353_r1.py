#!/usr/bin/env python3
"""patch9_353_r1.py - bring the 'Verification scripts' section of proposal-r1.md up to date.

Round-1 bookkeeping drift found by re-measuring the folder after the F2 citation expansion
(EXPECTED_CITATIONS 165 -> 175) and after audit_353_r1.py was added:

  V1  three stale citation counts in 'Source reading' and the reproduction pack
  V2  the shipped-file table: verify_353_r1.py hash moved, audit/apply/patch3-8/diag_f1 and
      out-r1-audit.txt were missing, out-r1-verify.txt hash moved
  V3  the spent-scripts note: nine spent scripts, not two, with what each did and why
  V4  a new reproduction-pack step 3 (the proposal-citation audit); cert and diag renumbered
  V5  a 'Citation convention' subsection distinguishing the three densities
  V6  the 'three scripts were revised in place' note

Every replacement is anchored on an exact unique substring of the live file and asserts a match
count of 1 before writing. The file is UTF-8 with LF endings; that is preserved.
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


# ---------------------------------------------------------------- V1: stale counts
sub(
    "- Targeted single-line reads (via the citation harness, all 165 verified as exact substrings) in\n"
    "  ch05, ch09, ch10, ch16, ch18.",
    "- Targeted single-line reads (via the citation harness; every quoted line is re-verified as an\n"
    "  exact substring by `verify_353_r1.py`) in ch05, ch09, ch10, ch16, ch18.",
    "V1a",
)
sub(
    "165/165 exact substring matches.",
    "175/175 exact substring matches.",
    "V1b",
)
sub(
    "RESULT: ALL PASS - 165/165 citations OK,",
    "RESULT: ALL PASS - 175/175 citations OK,",
    "V1c",
)
sub(
    "Intermediate invariants that must hold: `parsed 165 citations: 165 OK, 0 BAD`; all four `CTRL-OK`",
    "Intermediate invariants that must hold: `parsed 175 citations: 175 OK, 0 BAD`; all four `CTRL-OK`",
    "V1d",
)
sub(
    "What each of the 165 citations is: an exact substring test at the claimed line, after splitting the",
    "What each of the 175 citations is: an exact substring test at the claimed line, after splitting the",
    "V1e",
)

# ---------------------------------------------------------------- V2: shipped-file table
OLD_TABLE_START = "| file | bytes | sha1 |\n|---|---|---|\n"
OLD_TABLE_END = "| five `*.spliced.tex` | \u2014 | see the POST table above |\n"
i = text.index(OLD_TABLE_START)
j = text.index(OLD_TABLE_END) + len(OLD_TABLE_END)
old_table = text[i:j]
assert old_table.count("| `patch2_353_r1.py` | spent | spent |") == 1

NEW_TABLE = (
    "| file | bytes | sha1 |\n"
    "|---|---|---|\n"
    "| `gen_payload_353_r1.py` | 13332 | `e868f3eacfddadb05b47c864b1597b57ab62f942` |\n"
    "| `verify_353_r1.py` | 32800 | `3dd99f81e026b2b635253f850223e6f760b0fb80` |\n"
    "| `cert_353_r1.py` | 4359 | `cf78755f25eeeaac1f71775f898e817cfc93bdaf` |\n"
    "| `audit_353_r1.py` | 7020 | `8b327d1f0003758770978e7462175705e6a310ca` |\n"
    "| `diag_353_r1_probe.py` | 4447 | `d871efdc6807152d7cf52b5c16382d897a29c7de` |\n"
    "| `apply_353_r1_fixes.py` | 6111 | `244617727a15a6948793c34fe7fbe1810d4699a0` |\n"
    "| `patch_353_r1.py` ... `patch8_353_r1.py`, `diag_353_f1.py` | spent | spent |\n"
    "| `out-r1-gen.txt` | 3876 | `564060f027ad09e424f0d3abf142f3a0cee42418` |\n"
    "| `out-r1-verify.txt` | 8145 | `4ec8084bcc0dca9f91617517818f8956d81bd84e` |\n"
    "| `out-r1-cert.txt` | 1901 | `f5f1ec0933152b2d1915490c5592e391db62a8c2` |\n"
    "| `out-r1-cert-diag.txt` | 2022 | `fbd8beba65fba4bba4d23a6987d561b74597a9a6` |\n"
    "| `out-r1-audit.txt` | 1017 | `a25d7a39273da54bbbeac320c7745662e1c17a1e` |\n"
    "| `out-r1-final-pins.txt` | regenerated last | cannot contain its own hash |\n"
    "| five `*.spliced.tex` | \u2014 | see the POST table above |\n"
)
sub(old_table, NEW_TABLE, "V2")

# ---------------------------------------------------------------- V3: spent-scripts note
OLD_SPENT_START = "`patch_353_r1.py` and `patch2_353_r1.py` are SPENT."
OLD_SPENT_END = "are in `out-r1-final-pins.txt`.\n"
i = text.index(OLD_SPENT_START)
j = text.index(OLD_SPENT_END, i) + len(OLD_SPENT_END)

NEW_SPENT = (
    "Nine one-shot scripts in this folder are SPENT: `patch_353_r1.py`, `patch2_353_r1.py`,\n"
    "`patch3_353_r1.py`, `patch4_353_r1.py`, `patch5_353_r1.py`, `patch6_353_r1.py`,\n"
    "`patch7_353_r1.py`, `patch8_353_r1.py` and `diag_353_f1.py`. Each asserts that its anchor\n"
    "matches exactly once, so re-running any of them now fails by design. They are kept as the\n"
    "audit trail of what changed in this round and why:\n"
    "\n"
    "- `patch_353_r1.py` \u2014 three in-place corrections to this proposal (the pass-5 grep-scope line\n"
    "  attribution, a duplicated sentence that its first correction absorbed, and the R5\n"
    "  hard-coded-line count, which is fifteen lines not six).\n"
    "- `patch2_353_r1.py` \u2014 dropped a pseudo-rendered unicode prefix from two citation lines and\n"
    "  self-checked that each cleaned quote is an exact substring of `frontmatter/notation.tex`\n"
    "  before writing.\n"
    "- `patch3_353_r1.py` \u2014 repaired a corruption introduced by shell quoting, not by a script:\n"
    "  a `python -c` argument passed in double quotes containing unescaped backticks made bash run a\n"
    "  backticked filename as a command substitution, so one anchor lost its leading token and the\n"
    "  replacement duplicated it. This was caught by grep, not by any script's assertion.\n"
    "- `patch4_353_r1.py` \u2014 rewrote two malformed multi-line citations in \"Remaining open step\"\n"
    "  into the mandated single-line form, with quote self-checks.\n"
    "- `patch5_353_r1.py`, `patch6_353_r1.py`, `patch7_353_r1.py` \u2014 three successive attempts at fix\n"
    "  F1 (the `frontmatter/notation.tex` L14 citation). All three failed their own exactly-once\n"
    "  assertion: the first anchor omitted the closing backtick of the code span, the second inserted\n"
    "  one where the live line actually carries an apostrophe closing a pseudo-rendered quote.\n"
    "  `diag_353_f1.py` is the byte-level first-divergence dump that diagnosed this. The chain was\n"
    "  then abandoned rather than patched a fourth time.\n"
    "- `apply_353_r1_fixes.py` \u2014 supersedes patch5/6/7. It does F1 *structurally*: locate the live\n"
    "  line by its `L14 - ` marker, split at the TeX-source marker, extract the span, assert the span\n"
    "  equals the live line, and rebuild from the extracted bytes instead of a retyped string. It\n"
    "  also carries F2 (ten added citations, `EXPECTED_CITATIONS` 165 -> 175) and F3 (audit reword\n"
    "  plus its meta-control). It printed `APPLY-353-FIXES OK`.\n"
    "- `patch8_353_r1.py` \u2014 reworded the audit summary line, which had read \"154 controls fired\";\n"
    "  the correct outcome is 154 controls run with 0 spurious passes.\n"
    "\n"
    "Two lessons are recorded because they are why this folder carries nine spent scripts. First, a\n"
    "citation whose text contains backticks or a pseudo-rendered quote must be patched by extracting\n"
    "the live bytes, never by retyping them. Second, shell quoting is a live source of silent\n"
    "corruption: every edit to this proposal is now made by a script file run with `python -I`, and\n"
    "every such edit is re-checked by `audit_353_r1.py` before the round is closed.\n"
    "\n"
    "`out-r1-final-pins.txt` records the final byte count and sha1 of every file in this folder,\n"
    "including the spent scripts. It is regenerated last, so it cannot contain its own hash.\n"
)
sub(text[i:j], NEW_SPENT, "V3")

# ---------------------------------------------------------------- V5: citation convention
CONV_ANCHOR = "### Reproduction pack\n"
CONV = (
    "### Citation convention\n"
    "\n"
    "Three densities of citation appear in this package and the audit distinguishes them, so that a\n"
    "gatekeeper reading a bare `chNN L<n>` knows what has and has not been tested.\n"
    "\n"
    "- **Full citation** (the mandated form): a path, then `L<number>`, then a dash, then the\n"
    "  verbatim text in single quotes. The quoted text is an exact substring of that line after\n"
    "  splitting the file on CRLF. This proposal carries 77 of them; `audit_353_r1.py` re-parses and\n"
    "  re-tests all 77 against the live bytes, and runs 154 controls (line+1 and a one-character\n"
    "  corruption of each) that must all fail.\n"
    "- **Verification-pack citation**: `verify_353_r1.py` holds a `CITES` list of 175\n"
    "  (path, line, text) triples. These are the manuscript lines the eleven *edits* depend on,\n"
    "  including lines this proposal never quotes. The audit requires every shorthand token to be\n"
    "  covered by one of the two sets.\n"
    "- **Shorthand**: `chNN L<n>` in running text, resolved through the audit's `ALIAS` table. 85\n"
    "  tokens, 0 uncovered.\n"
    "- **Locators, not citations**: the read-range lists under \"Source reading\" and the line ranges\n"
    "  in the POST table name a place to read. They carry no quoted text and are not tested by\n"
    "  either script.\n"
    "\n"
    "Every number in this proposal is either quoted from a cited line or measured by a script in this\n"
    "folder. No number is unsourced.\n"
    "\n"
)
sub(CONV_ANCHOR, CONV + CONV_ANCHOR, "V5")

# ---------------------------------------------------------------- V4: new step 3 (audit)
OLD_STEP3 = "**3. Compile certificate** \u2014 out-of-repo `pdflatex; bibtex; pdflatex; pdflatex`, log scan, PDF\n"
NEW_STEP3 = (
    "**3. Proposal-citation audit** \u2014 read-only. Parses every citation this proposal writes in the\n"
    "mandated form, re-tests each against the live bytes, and runs its own controls. Run this after\n"
    "any further edit to `proposal-r1.md`; it is the only check that reads the proposal itself.\n"
    "\n"
    "```\n"
    "python -I proposals/353-composite-metric-definition-coherence/audit_353_r1.py\n"
    "```\n"
    "\n"
    "Expected invariant output (exit 0), final line verbatim:\n"
    "```\n"
    "AUDIT-353 PASS - 77/77 full citations verified against the live bytes; 85 shorthand tokens covered; 154 controls run with 0 spurious passes; negative control OK\n"
    "```\n"
    "Intermediate invariants that must hold: `parsed 77 citations`; `77 OK, 0 BAD`;\n"
    "`verify_353_r1.py CITES covers 175 (path, line) pairs`; `85 shorthand tokens; 0 uncovered`;\n"
    "`meta-control: injected wrong citation rejected: True`; and pass (D)\n"
    "`POST text of E3b at ch02 L120 of the LIVE file: CTRL-OK (absent)`, which proves the correction\n"
    "has not already been integrated. **0 spurious passes is the correct outcome**: each of the 154\n"
    "controls is a deliberately wrong citation and must FAIL. A control that passes means the parser\n"
    "is broken and every PASS above is void; the meta-control closes that vacuity risk by injecting\n"
    "a citation known to be wrong and requiring its rejection.\n"
    "\n"
    "**4. Compile certificate** \u2014 out-of-repo `pdflatex; bibtex; pdflatex; pdflatex`, log scan, PDF\n"
)
sub(OLD_STEP3, NEW_STEP3, "V4a")
sub("**4. Probe diagnostic** (optional;", "**5. Probe diagnostic** (optional;", "V4b")

# ---------------------------------------------------------------- V6: revised-in-place note
sub(
    "- **The three scripts were revised in place during round 1.** The hashes in the table above are the\n"
    "  final on-disk versions and are the ones the reproduction pack names.",
    "- **The scripts were revised in place during round 1.** `verify_353_r1.py`, `cert_353_r1.py`\n"
    "  and `diag_353_r1_probe.py` were each edited after their first run; `audit_353_r1.py` and\n"
    "  `apply_353_r1_fixes.py` were added mid-round (F2 expanded the citation list from 165 to 175,\n"
    "  and F1 was rebuilt structurally after three failed anchor attempts). The hashes in the table\n"
    "  above are the final on-disk versions and are the ones the reproduction pack names. This\n"
    "  proposal's own sha1 is not self-referential and is recorded only in\n"
    "  `out-r1-final-pins.txt`, which is regenerated after the last edit to this file.",
    "V6",
)

# ---------------------------------------------------------------- write
out = text.encode("utf-8")
assert b"\r\n" not in out, "CRLF crept in"
TARGET.write_bytes(out)

print("PATCH9-353 OK")
print("  edits applied: %s" % ", ".join(edits))
print("  bytes %d -> %d (%+d)" % (orig_len, len(out), len(out) - orig_len))
print("  sha1 %s" % hashlib.sha1(out).hexdigest())

# ---------------------------------------------------------------- post-checks
t = TARGET.read_bytes().decode("utf-8")
assert "165/165" not in t, "stale 165/165 remains"
assert "all 165 verified" not in t, "stale 'all 165 verified' remains"
assert "`parsed 165 citations" not in t, "stale parsed-165 remains"
assert t.count("AUDIT-353 PASS") == 1, t.count("AUDIT-353 PASS")
assert t.count("**5. Probe diagnostic**") == 1
assert t.count("**4. Compile certificate**") == 1
assert t.count("**3. Proposal-citation audit**") == 1
assert t.count("### Citation convention") == 1
assert t.count("### Reproduction pack") == 1
print("  PATCH9-353 post-checks OK")
