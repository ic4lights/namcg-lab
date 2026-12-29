# apply_319r5.py - MECHANICAL round-5 revision of proposal 319 (route (a) scoping package).
#
# Applies the gatekeeper's review-r4.md snippets S1-S9 verbatim to proposal-r4.md and
# writes the result to a NEW file proposal-r5.md (new-filename revision convention:
# proposal-r1..r4.md stay byte-identical). No mathematics, assumption, derivation step,
# hypothesis or locator is changed beyond S1-S9 plus the mandated round-5 header line.
#
# Every substitution is asserted to match its old text exactly once in the current
# working text; any mismatch aborts with a loud error and writes nothing.
# The snippets below are additionally re-extracted from review-r4.md at run time and
# compared block-by-block, so any transcription drift fails loudly instead of silently
# editing the proposal.
#
# Read-only over chapters/, reports/, bib/ and every file except the new proposal-r5.md.
# Run: python -I apply_319r5.py   (from the proposal folder)
import difflib
import hashlib
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE / "proposal-r4.md"
REVIEW = HERE / "review-r4.md"
DST = HERE / "proposal-r5.md"

HEADER_OLD = "# Proposal 319-route-a-assumption-dictionary, round 4  [STRUCTURAL - author only]"
HEADER_NEW = "# Proposal 319-route-a-assumption-dictionary, round 5  [STRUCTURAL - author only]"


def block(*lines):
    return "\n".join(lines)


# --- S1 (finding F4) -------------------------------------------------------------
S1_OLD = "(proposal 319 negation; per-class basis in section 3) |"
S1_NEW = "(proposal 319 negation; per-class basis in section 2) |"

# --- S2 (finding F5a) ------------------------------------------------------------
S2_OLD = block(
    "  follow-on routes at L7816-7840; 302 cites this as appH L7700, which was accurate against",
)
S2_NEW = block(
    "  follow-on routes at L7816-7867; 302 cites this as appH L7700, which was accurate against",
)

# --- S3 (finding F5) -------------------------------------------------------------
S3_OLD = block(
    "with the follow-on routes at L7816-7840; 302 cites this as appH L7700, which was "
    "accurate against the pre-integration tree)\"",
)
S3_NEW = block(
    "with the follow-on routes at L7816-7867; 302 cites this as appH L7700, which was "
    "accurate against the pre-integration tree)\" [range corrected at r4 from L7816-7840: "
    "the block opened at L7816 runs to L7867, its two follow-on routes being at "
    "L7823-7840 and L7842-7852]",
)

# --- S4 (finding F5) -------------------------------------------------------------
S4_OLD = block(
    "The line numbers inside R1 were re-verified this round by a targeted read of "
    "appH L7698-7701, L7775-7782, L7799 and L7816-7840. The matching",
)
S4_NEW = block(
    "The line numbers inside R1 were re-verified this round by a targeted read of "
    "appH L7698-7701, L7775-7782, L7799 and L7816-7840, extended at the gatekeeper's "
    "r4 verification to L7816-7867. The matching",
)

# --- S5 (finding F5) -------------------------------------------------------------
S5_OLD = block(
    "  `chapters/appH-microscopic-proofs.tex` L7698-7701, L7775-7782, L7799 and L7816-7840",
    "  (targeted read-only, to confirm the line numbers inside snippet R1 against the current tree:",
    "  L7700 sits inside the covariant-completion scope statement; the eta-contracted-candidate",
    "  paragraph opens at L7775 and the tangent-index shift sentence spans L7778-7782; L7816 opens",
    "  \"Integrable frames and indefinite gauge kinetic terms\" and the paragraph ends at L7840).",
)
S5_NEW = block(
    "  `chapters/appH-microscopic-proofs.tex` L7698-7701, L7775-7782, L7799 and L7816-7840, and",
    "  the gatekeeper's r4 verification L7816-7867 (targeted read-only, to confirm the line",
    "  numbers inside snippet R1 against the current tree: L7700 sits inside the covariant-",
    "  completion scope statement; the eta-contracted-candidate paragraph opens at L7775 and the",
    "  tangent-index shift sentence spans L7778-7782; L7816 opens \"Integrable frames and",
    "  indefinite gauge kinetic terms\", that block runs to L7867, and its two follow-on routes",
    "  are at L7823-7840 and L7842-7852).",
)

# --- S6 (finding F5) -------------------------------------------------------------
S6_OLD = block(
    "  shift-symmetry passage sits at appH L7775-7799 / L7816-7840. The r3 gatekeeper adjudicated",
)
S6_NEW = block(
    "  shift-symmetry passage sits at appH L7775-7799 / L7816-7867. The r3 gatekeeper adjudicated",
)

# --- S7 (findings F4 + F5), two parts --------------------------------------------
S7A_OLD = block(
    "  \"flagged rather than fixed\" note is updated accordingly. One further stale pointer of",
    "  the same class as finding 3 was found and is NOT corrected (no text invented): the",
    "  register-delta table row 3 above still reads \"(proposal 319 negation; per-class basis in",
    "  section 3)\" and should read \"section 2\"; it is flagged for the gatekeeper rather than",
    "  edited, because it was not in a supplied snippet. The line numbers inside R1 were",
)
S7A_NEW = block(
    "  \"flagged rather than fixed\" note is updated accordingly. One further stale pointer of",
    "  the same class as finding 3 was found and flagged rather than corrected at round 4 (no",
    "  text invented): the register-delta table row 3 read \"(proposal 319 negation; per-class",
    "  basis in section 3)\". The r4 gatekeeper confirmed that it needs correction, supplied the",
    "  wording \"per-class basis in section 2\", and it is corrected in this round. The line",
    "  numbers inside R1 were",
)
S7B_OLD = block(
    "  re-verified by a targeted read of appH L7698-7701, L7775-7782, L7799 and L7816-7840.",
)
S7B_NEW = block(
    "  re-verified by a targeted read of appH L7698-7701, L7775-7782, L7799 and L7816-7840; the",
    "  gatekeeper's r4 verification extended that last range to L7816-7867.",
)

# --- S8 (finding F5) -------------------------------------------------------------
S8_OLD = block(
    "- **Both items flagged rather than fixed at r3 are now fixed, and one new item is flagged",
    "  rather than fixed.** The r3 gatekeeper adjudicated both r3 flags and supplied the",
    "  corrections, so r3 item (a) (the 302 shift-symmetry line cite) is closed by snippet R1 and",
    "  r3 item (b) (the residual leg-numbering ambiguity in the per-class applicability note) is",
    "  closed by snippet R2, both verbatim. **Newly flagged, not fixed (no text invented):** the",
    "  register-delta table row 3 above still reads \"(proposal 319 negation; per-class basis in",
    "  section 3)\"; that is the same stale-pointer class as r3 finding 3, it was not in a supplied",
    "  snippet, and it should read \"section 2\". The gatekeeper should confirm or supply wording.",
)
S8_NEW = block(
    "- **Both items flagged rather than fixed at r3 are now fixed, and the one item flagged at",
    "  r4 is fixed on the r4 gatekeeper's supplied wording.** The r3 gatekeeper adjudicated both",
    "  r3 flags and supplied the corrections, so r3 item (a) (the 302 shift-symmetry line cite)",
    "  is closed by snippet R1 and r3 item (b) (the residual leg-numbering ambiguity in the",
    "  per-class applicability note) is closed by snippet R2, both verbatim. **Flagged at r4,",
    "  fixed on the gatekeeper's wording:** the register-delta table row 3 read \"(proposal 319",
    "  negation; per-class basis in section 3)\", the same stale-pointer class as r3 finding 3;",
    "  the gatekeeper confirmed it and supplied \"per-class basis in section 2\", applied in this",
    "  round. The gatekeeper's r4 verification also corrected the follow-on-routes locator in R1",
    "  from L7816-7840 to L7816-7867: the block opened at L7816 runs to L7867, with its two",
    "  follow-on routes at L7823-7840 and L7842-7852.",
)

# --- S9 (finding F5) -------------------------------------------------------------
S9_OLD = block(
    "  cites (appH L7775-7799, L7778-7782, L7816-7840) are the current-tree sites of the",
)
S9_NEW = block(
    "  cites (appH L7775-7799, L7778-7782, L7816-7867) are the current-tree sites of the",
)

SNIPPETS = [
    ("S1", S1_OLD, S1_NEW),
    ("S2", S2_OLD, S2_NEW),
    ("S3", S3_OLD, S3_NEW),
    ("S4", S4_OLD, S4_NEW),
    ("S5", S5_OLD, S5_NEW),
    ("S6", S6_OLD, S6_NEW),
    ("S7a", S7A_OLD, S7A_NEW),
    ("S7b", S7B_OLD, S7B_NEW),
    ("S8", S8_OLD, S8_NEW),
    ("S9", S9_OLD, S9_NEW),
]

fails = 0


def fail(msg):
    global fails
    fails += 1
    print("MISMATCH " + msg)


def check(ok, msg):
    if not ok:
        fail(msg)
        return False
    print("PASS " + msg)
    return True


def review_blocks():
    """Extract the 20 fenced old/new blocks from review-r4.md 'Corrected snippet'."""
    text = REVIEW.read_text(encoding="utf-8")
    sec = text.split("## Corrected snippet")[1]
    return re.findall(r"```\n(.*?)```", sec, re.S)


def main():
    print("apply_319r5.py: applying review-r4.md snippets S1-S9 verbatim")
    print("source :", SRC.name, hashlib.sha256(SRC.read_bytes()).hexdigest(),
          len(SRC.read_bytes()), "bytes")
    print("review :", REVIEW.name, hashlib.sha256(REVIEW.read_bytes()).hexdigest(),
          len(REVIEW.read_bytes()), "bytes")

    # (1) The hard-coded snippet text must equal the review's own blocks, in order.
    blocks = review_blocks()
    if not check(len(blocks) == 20, "review-r4.md 'Corrected snippet' yields 20 fenced blocks "
                                    "(found %d)" % len(blocks)):
        print("ABORT: cannot map snippets to the review's fenced blocks")
        return 1
    flat = []
    for name, old, new in SNIPPETS:
        flat.append((name + " old", old))
        flat.append((name + " new", new))
    for i, (label, lit) in enumerate(flat):
        exp = blocks[i]
        if not exp.endswith("\n"):
            fail("review block %d (%s) does not end with a newline" % (i, label))
            continue
        exp = exp[:-1]
        if exp == lit:
            print("PASS verbatim-match review block %2d = %s (%d chars)"
                  % (i, label, len(lit)))
        else:
            fail("hard-coded %s differs from review block %d\n  review: %r\n  literal: %r"
                 % (label, i, exp, lit))
    if fails:
        print("ABORT: snippet literals are not verbatim; nothing written")
        return 1

    # (2) Apply in order, one occurrence each.
    text = SRC.read_text(encoding="utf-8")
    if check("\r" not in text, "source has no CR byte (LF file)"):
        pass
    if check(text.count(HEADER_OLD) == 1, "header line found exactly once"):
        text = text.replace(HEADER_OLD, HEADER_NEW, 1)
        print("PASS header line rewritten to round 5 (mandated output-file constraint; "
              "not one of S1-S9)")

    for name, old, new in SNIPPETS:
        n = text.count(old)
        if not check(n == 1, "%s old text occurs exactly once (found %d)" % (name, n)):
            print("  old text was: %r" % old[:160])
            print("ABORT: %s did not match uniquely; nothing written" % name)
            return 1
        text = text.replace(old, new, 1)
        print("APPLIED %s" % name)

    # (3) Post-conditions.
    for name, old, new in SNIPPETS:
        check(text.count(new) >= 1, "%s new text present after substitution" % name)
    for name, old, _new in SNIPPETS:
        check(text.count(old) == 0, "%s old text no longer present" % name)
    check(text.count(HEADER_NEW) == 1, "round-5 header present exactly once")
    check(HEADER_OLD not in text, "round-4 header gone")

    data = text.encode("utf-8")
    check(not any(b > 127 for b in data), "output is pure ASCII (0 non-ASCII bytes)")
    check(not data.startswith(b"\xef\xbb\xbf"), "output has no UTF-8 BOM")
    check(b"\r" not in data, "output contains no CR byte")
    check(data.split(b"\n")[0].decode("ascii") == HEADER_NEW,
          "first line is exactly the round-5 header")

    DST.write_bytes(data)
    print("WROTE %s  %d bytes  sha256 %s" % (DST.name, len(data), hashlib.sha256(data).hexdigest()))

    # (4) Round-trip proof: inverting the ten substitutions on the written file must
    # reproduce proposal-r4.md byte for byte, so nothing else changed.
    back = DST.read_text(encoding="utf-8").replace(HEADER_NEW, HEADER_OLD, 1)
    for name, _old, _new in SNIPPETS:
        if back.count(_new) != 1:
            fail("round-trip: %s new text not found exactly once for inversion" % name)
            continue
        back = back.replace(_new, _old, 1)
    check(back.encode("utf-8") == SRC.read_bytes(),
          "round-trip: inverting the 10 substitutions on %s reproduces %s byte-for-byte"
          % (DST.name, SRC.name))

    # (5) Diff summary against the source (record only; the substitutions are the delta).
    src_lines = SRC.read_text(encoding="utf-8").split("\n")
    dst_lines = text.split("\n")
    diff = list(difflib.unified_diff(src_lines, dst_lines, "proposal-r4.md",
                                     "proposal-r5.md", lineterm="", n=1))
    changed = [l for l in diff if l.startswith(("+", "-")) and not l.startswith(("+++", "---"))]
    print("DIFF: %d source lines -> %d output lines; %d +/- lines"
          % (len(src_lines), len(dst_lines), len(changed)))
    for l in diff:
        print(l)

    print("TOTAL FAILURES:", fails)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())