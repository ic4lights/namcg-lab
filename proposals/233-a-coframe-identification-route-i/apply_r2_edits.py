"""Item 233 round 2: mechanical, word-only corrections to proposal-r1.md.

Creates proposal-r2.md as a byte-copy of proposal-r1.md and applies exactly
the corrections required by review-r1.md (Finding 2, required; Finding 1,
optional). No other change. Every replacement is guarded by an exactly-once
assertion whose firing is proved by an injected positive control, and by a
backslash-survival guard (raw strings throughout).

Re-run:  python -I proposals/233-a-coframe-identification-route-i/apply_r2_edits.py
Expected: "CTRL PASS", four "OK" replacement lines, "R2 EDITS APPLIED".
"""
import hashlib
import shutil
import sys

FOLDER = r"C:/Users/redgi/Projects/namcg-lab@gpu/proposals/233-a-coframe-identification-route-i"
SRC = FOLDER + "/proposal-r1.md"
DST = FOLDER + "/proposal-r2.md"

R1_SHA1 = "08655fb5b42d618271423c20a328671ed076b5d9"
R1_SIZE = 56108


def rep(text, old, new, tag):
    n = text.count(old)
    if n != 1:
        raise AssertionError("EDIT %s: anchor occurs %d times, expected exactly 1" % (tag, n))
    if new in text:
        raise AssertionError("EDIT %s: replacement text already present (not idempotent)" % tag)
    return text.replace(old, new)


def selftest():
    """Positive controls: the guards above must fire on bad input."""
    # CTRL-1: absent anchor must trip the exactly-once guard.
    try:
        rep("abc", "THIS ANCHOR IS ABSENT", "x", "CTRL-1")
    except AssertionError:
        pass
    else:
        raise AssertionError("CTRL-1 FAIL: exactly-once guard did not fire on absent anchor")
    # CTRL-2: a duplicated anchor must trip the same guard.
    try:
        rep("ab ab", "ab", "z", "CTRL-2")
    except AssertionError:
        pass
    else:
        raise AssertionError("CTRL-2 FAIL: exactly-once guard did not fire on duplicated anchor")
    # CTRL-3: an already-applied edit must trip the idempotence guard.
    try:
        rep("aa", "a", "aa", "CTRL-3")
    except AssertionError:
        pass
    else:
        raise AssertionError("CTRL-3 FAIL: idempotence guard did not fire")
    print("CTRL PASS (3 positive controls fired)")


# ---------------------------------------------------------------- edits
OLD_HEADER = r"""# Proposal 233-a-coframe-identification-route-i, round 1

Frontier edge: `A.coframe-identification-route-i` (gap A, chain-4 head, rank 1).
Round 1, no prior review. Disposition proposed: **RECORD-ONLY** (bounded
negative; no payload; see "Proposed changes").

## Result
"""

NEW_HEADER = r"""# Proposal 233-a-coframe-identification-route-i, round 2

Frontier edge: `A.coframe-identification-route-i` (gap A, chain-4 head, rank 1).
Round 2, revising round 1 per `review-r1.md` (ACCEPT WITH REQUIRED REVISIONS;
the core bounded negative is accepted as sound). Disposition unchanged:
**RECORD-ONLY** (bounded negative; no payload; see "Proposed changes").

## Round 2 revisions (response to review-r1)

Word-only corrections. No new physics, no new assumptions, and no change to any
claim, conclusion, verdict, or status/priority/completion label; the
RECORD-ONLY disposition stands and no payload is engaged. `proposal-r1.md` is
preserved byte-unchanged for the gatekeeper's diff; this file is that copy plus
exactly the three edits below, taking the review's "Corrected snippet" text
word-for-word (math notation as in this document).

- **Finding 2 (REQUIRED) - item 122 corrected to item 059, at both locations
  the review names.** (a) Sec. 4.7 route R3: the quotation-marked caveat
  "noncompact SO(3,1) NOT established" is item 059's hypothesis class (the
  Elitzur / Fradkin-Shenker compact-group caveat), not item 122's. (b) The
  Claim-classification row 9 carries the same D1 noncompactness open point and
  is now attributed to the item-059 record. The substance of R3 is unchanged -
  item 059 is already inside the cited chain "items 059, 114-122, 126", so the
  chain reference stays accurate - and no other passage of this proposal refers
  to item 122's record.
- **Finding 1 (OPTIONAL; applied because the folder is being touched) -
  "Result" item 2.** "the complement, which is where the rank-six
  \(\Theta\mapsto G\) construction of appH L5148-5151/L5268 lives" is replaced
  by "the complement, on which the construction's six-parameter family is
  generic", so the Result no longer implies that the rank-six construction is
  defined only off the consistent class. Sec. 4.5(iv) records the displayed
  datum "the map \(\Theta\mapsto G\) has rank six at every \(\Theta\) with
  \(\operatorname{Pf}\Theta\ne0\)" - a set that contains the consistent class -
  and is unchanged; Sec. 4.5(iii) mentions "the complement" without any such
  claim and is unchanged.
- No other change of any kind. The verification script and its recorded output
  are untouched (`verify233_r1.py`, sha1
  `cce695f2babbd4981809a69c1686f0ba302fe10b`, 14,943 B;
  `verify233_r1_output.txt`, sha1
  `492ad677cfdc67ff663ff995fc3e783bde4ea8af`, 5,301 B; both re-hashed this
  round), and no claim in the reproduction pack depends on either corrected
  phrase.

## Result
"""

# Finding 1 (optional) - Result item 2.
OLD_RESULT2 = r"""   \(\Theta\) - the complement, which is where the rank-six \(\Theta\mapsto G\)
   construction of appH L5148-5151/L5268 lives - the identification
"""

NEW_RESULT2 = r"""   \(\Theta\) - the complement, on which the construction's six-parameter
   family is generic - the identification
"""

# Finding 2 (required) - Sec. 4.7 route R3.
OLD_R3 = r"""  accepted record is bounded by compact toy hypotheses: item 122's
  hypothesis class records "noncompact SO(3,1) NOT established", and item 119
  records underdetermination instances."""

NEW_R3 = r"""  accepted record is bounded by compact toy hypotheses: item 059's hypothesis
  class records the Elitzur/Fradkin-Shenker compact-group caveat
  ("noncompact SO(3,1) NOT established"), and item 119 records
  underdetermination instances."""

# Finding 2 (required) - Claim-classification row 9.
OLD_ROW9 = r"R3 additionally conditional on the D1 noncompactness open point (item-122 record) |"
NEW_ROW9 = r"R3 additionally conditional on the D1 noncompactness open point (item-059 record) |"


def main():
    selftest()

    src_bytes = open(SRC, "rb").read()
    sha1 = hashlib.sha1(src_bytes).hexdigest()
    if sha1 != R1_SHA1 or len(src_bytes) != R1_SIZE:
        raise AssertionError("proposal-r1.md is not the pinned byte-string (sha1 %s, %d B)"
                             % (sha1, len(src_bytes)))
    print("PRE  proposal-r1.md sha1 %s, %d B (pin verified; left byte-unchanged)" % (sha1, len(src_bytes)))

    text = src_bytes.decode("utf-8")
    if "\r\n" in text:
        raise AssertionError("unexpected CRLF in proposal-r1.md")

    text = rep(text, OLD_HEADER, NEW_HEADER, "A header + round-2 revision block")
    print("OK   A header/round-2 block")
    text = rep(text, OLD_RESULT2, NEW_RESULT2, "B Result item 2 (Finding 1)")
    print("OK   B Result item 2 (Finding 1, optional)")
    text = rep(text, OLD_R3, NEW_R3, "C Sec. 4.7 route R3 (Finding 2)")
    print("OK   C Sec. 4.7 route R3 (Finding 2, required)")
    text = rep(text, OLD_ROW9, NEW_ROW9, "D Claim-classification row 9 (Finding 2)")
    print("OK   D Claim-classification row 9 (Finding 2, required)")

    # Backslash-survival guard: the LaTeX math in the new text must be intact.
    for frag in [r"\(\Theta\mapsto G\)", r"\(\operatorname{Pf}\Theta\ne0\)",
                 r"\(\Theta\)", r"\mathcal", r"\hat\omega", r"\ell"]:
        if frag not in text:
            raise AssertionError("backslash-survival FAIL: %r missing from output" % frag)
    # The corrected wording is present and the misattributed wording is gone.
    flat = " ".join(text.split())
    # the round-2 revision block quotes the replaced phrases, so scope the
    # "old wording absent" check to the body
    flat_body = " ".join(text.replace(NEW_HEADER, "").split())
    for frag in ["item 059's hypothesis class records the Elitzur/Fradkin-Shenker "
                 "compact-group caveat",
                 '"noncompact SO(3,1) NOT established"',
                 "on which the construction's six-parameter",
                 "(item-059 record)"]:
        if frag not in flat:
            raise AssertionError("correction missing: %r" % frag[:40])
    for frag in ["which is where the rank-six", "item 122's", "(item-122 record)"]:
        if frag in flat_body:
            raise AssertionError("old wording still present: %r" % frag)
    # The chain reference must survive (item 059 inside the cited chain).
    if "items 059, 114-122, 126" not in flat:
        raise AssertionError("chain reference 'items 059, 114-122, 126' lost")
    print("GUARD PASS (backslash survival, corrections present, old wording absent)")

    out = text.encode("utf-8")
    with open(DST, "wb") as fh:
        fh.write(out)

    back = open(DST, "rb").read()
    if back != out:
        raise AssertionError("write-back mismatch")
    print("POST proposal-r2.md sha1 %s, %d B, %d lines (delta %+d B vs r1)"
          % (hashlib.sha1(back).hexdigest(), len(back), back.count(b"\n"), len(back) - len(src_bytes)))
    print("R2 EDITS APPLIED")


if __name__ == "__main__":
    sys.exit(main())