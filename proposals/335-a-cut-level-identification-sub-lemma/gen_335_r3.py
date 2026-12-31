#!/usr/bin/env python3
"""Build proposal-r3.md and verify_335_r3.py for package 335 from the r2 files
and the review-r2 corrections F9-F13.

Inputs (read-only):
  proposal-r2.md    66256 B  sha256_16 734639666e05ab7e  (LF, ASCII, no BOM)
  verify_335_r2.py  42698 B  sha256_16 57db4d3fbfde4263  (LF, ASCII, no BOM)
  review-r2.md      27791 B  sha256_16 f3eb46510fab621b  (cited for hashes)

Outputs (written next to this script):
  proposal-r3.md
  verify_335_r3.py

All five corrections are wording-only and taken verbatim from review-r2.md
"Corrected snippet", except: (i) the same-defect second location of F9
(proposal L133; verify module-docstring L53), (ii) the same-defect second
location of F12 (proposal L309-310), and (iii) the revision note. No new
mathematics, no new assumption, no label change.

Run:  python -I gen_335_r3.py
Deterministic; exits nonzero if any anchor count deviates from expectation.
"""
import difflib
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

P2 = os.path.join(HERE, "proposal-r2.md")
V2 = os.path.join(HERE, "verify_335_r2.py")
P3 = os.path.join(HERE, "proposal-r3.md")
V3 = os.path.join(HERE, "verify_335_r3.py")
DIFF = os.path.join(HERE, "diff_r2_r3_335.txt")

PIN_P2_BYTES = 66256
PIN_P2_SHA = "734639666e05ab7e"
PIN_V2_BYTES = 42698
PIN_V2_SHA = "57db4d3fbfde4263"


def sha16(b):
    return hashlib.sha256(b).hexdigest()[:16]


def read_bytes(path):
    b = open(path, "rb").read()
    assert b[:3] != b"\xef\xbb\xbf", "BOM in input"
    return b


def read_ascii(path):
    return read_bytes(path).decode("ascii")   # raises on any non-ASCII byte


def rep1(t, old, new, label):
    """Replace exactly one occurrence of old. The positive control below proves
    this guard fires."""
    n = t.count(old)
    assert n == 1, "CTRL/anchor %s: expected 1 occurrence, found %d" % (label, n)
    return t.replace(old, new)


def repN(t, old, new, expect, label):
    n = t.count(old)
    assert n == expect, "anchor %s: expected %d occurrences, found %d" % (
        label, expect, n)
    return t.replace(old, new)


# ---------------------------------------------------------------------------
# Positive controls: the count guards must fire on absent/wrong anchors, and
# the ASCII guard must fire on non-ASCII input. Without these, a vacuous guard
# would pass silently.
# ---------------------------------------------------------------------------
try:
    rep1("nothing here", "ZZZ_ABSENT_TOKEN_ZZZ", "x", "CTRL-absent")
    raise SystemExit("CTRL FAILURE: rep1 did not fire on an absent anchor")
except AssertionError:
    print("[CTRL] rep1 guard fires on an absent anchor: OK")
try:
    repN("nothing here", "ZZZ_ABSENT_TOKEN_ZZZ", "x", 2, "CTRL-wrongcount")
    raise SystemExit("CTRL FAILURE: repN did not fire on a wrong count")
except AssertionError:
    print("[CTRL] repN guard fires on a wrong count: OK")
try:
    b"\x00\xff".decode("ascii")
    raise SystemExit("CTRL FAILURE: ascii decode did not fire")
except UnicodeDecodeError:
    print("[CTRL] ascii decode guard fires on non-ASCII bytes: OK")

# ---------------------------------------------------------------------------
# Inputs, pinned
# ---------------------------------------------------------------------------
p2b = read_bytes(P2)
v2b = read_bytes(V2)
assert len(p2b) == PIN_P2_BYTES and sha16(p2b) == PIN_P2_SHA, "proposal-r2 pin"
assert len(v2b) == PIN_V2_BYTES and sha16(v2b) == PIN_V2_SHA, "verify-r2 pin"
p2 = p2b.decode("ascii")
v2 = v2b.decode("ascii")
print("[PIN] proposal-r2.md  %d B sha256_16 %s" % (len(p2b), sha16(p2b)))
print("[PIN] verify_335_r2.py %d B sha256_16 %s" % (len(v2b), sha16(v2b)))

# ---------------------------------------------------------------------------
# verify_335_r3.py: the F9 docstring sign fix, at both documented locations.
#   L53  module docstring:  (residual -{W-W',C_0})
#   L565 B5 docstring:      -{W - W', C_0}, nonzero)
# The code itself is untouched; the residual is +{W-W',C_0} (verified
# independently with sympy this round and by review-r2 G5c).
# ---------------------------------------------------------------------------
v3 = repN(v2, "-{W-W',C_0}", "+{W-W',C_0}", 1, "verify module docstring F9")
v3 = rep1(v3, "-{W - W', C_0}", "+{W - W', C_0}", "verify B5 docstring F9")
v3b = v3.encode("ascii")
open(V3, "wb").write(v3b)
print("[OUT] verify_335_r3.py %d B sha256_16 %s" % (len(v3b), sha16(v3b)))

# ---------------------------------------------------------------------------
# proposal-r3.md: the five corrections, verbatim from review-r2 "Corrected
# snippet", plus the disclosed same-defect locations.
# ---------------------------------------------------------------------------
p3 = p2

# F9 (review cites proposal L816; L133 carries the identical sign error for
# the same B5 tooth and is corrected with it -- disclosed in the note).
p3 = repN(p3, "-{W-W',C_0}", "+{W-W',C_0}", 2, "proposal F9 (L133 + L816)")

# F10 (review L932, verbatim).
F10_OLD = "**D1-D5 (r1) stand unchanged.**"
F10_NEW = ('**D1-D5 (r1) stand, with two supersessions:** D2 and D5 hold as '
           'stated; D1\'s "positive content (C2, C7)" is superseded by F1/F3 '
           '(C2 is conditional, C7 is not new data) and D4\'s "requires only '
           'a gauge-fixing assumption" by F2 (the corpus supplies the gauge '
           'as an input, so component 2 needs no new assumption).')
p3 = rep1(p3, F10_OLD, F10_NEW, "F10")

# F11 (review L734 C4b class cell, verbatim).
F11_OLD = "**Established** as an asymmetry"
F11_NEW = ("**Established** as an asymmetry (the orbit-invariant half for "
           "constant `theta_0`, as C4)")
p3 = rep1(p3, F11_OLD, F11_NEW, "F11")

# F12 first location (review L684, verbatim).
F12A_OLD = ("None of items 1-3 is dispatchable within-core at the present "
            "HEAD;")
F12A_NEW = ("Items 1-2 are gated on the author-held route-(a) supply and are "
            "not dispatchable within-core; item 3 requires no such supply but "
            "is bounded by the four recorded defects and was ranked by the "
            "review as the most promising within-core relaxation;")
p3 = rep1(p3, F12A_OLD, F12A_NEW, "F12a (L684)")

# F12 second location (review F12 Location lists L309-310; same substance,
# adapted to the local "(1)-(3)" numbering, wrapped in file style).
F12B_OLD = "None of (1)-(3) is dispatchable at the\npresent HEAD."
F12B_NEW = ("Items (1)-(2) are gated on the\n"
            "author-held route-(a) supply and are not dispatchable "
            "within-core; item (3)\n"
            "requires no such supply but is bounded by the four recorded "
            "defects and was\n"
            "ranked by the review as the most promising within-core "
            "relaxation.")
p3 = rep1(p3, F12B_OLD, F12B_NEW, "F12b (L309-310)")

# F13 (review: after "and L5094, an **input**.", verbatim clause).
F13_OLD = "and L5094, an **input**."
F13_NEW = ('and L5094, an **input**. The single `ch03-matrix-action.tex` '
           'occurrence (L912, "prepared here") is prose, not a state record.')
p3 = rep1(p3, F13_OLD, F13_NEW, "F13")

# ---------------------------------------------------------------------------
# Revision note, inserted at the top (after the title line and its blank).
# ---------------------------------------------------------------------------
NOTE = """## Revision note, round 3 (per finding)

This is `proposal-r3.md`, the round-3 revision of `proposal-r2.md` (66,256 B,
sha256_16 `734639666e05ab7e`), in response to `review-r2.md` (27,791 B,
sha256_16 `f3eb46510fab621b`), verdict `ACCEPT WITH REQUIRED REVISIONS |
MILESTONE: none | FLAGS: none | PROGRESS: improving | OPEN: 0/0`. All five
findings F9-F13 are minor and wording-only; each review-specified correction is
applied exactly as given in the review's "Corrected snippet". **No new physics,
no new assumption, no new claim, and no status, priority or completion-
classification change** enters. Spacetime and the metric remain emergent; no
structural change is proposed and none of the `REJECT`-on-non-emergence
condition arises. The title line retains the r2 wording because everything
outside the five corrections and this note is kept byte-identical to r2; this
note fixes the round.

**Two scope disclosures, both of the same defects F9 and F12 identify.**
(i) F9's negative sign is documented in two places in each r2 file, not one:
at proposal L816 (the review's cited location) and at proposal L133 (the
round-2 revision note's description of the same B5 tooth), and likewise in
`verify_335_r2.py` at the B5 docstring L565 (the review's cited location) and
at the module docstring L53 (the same tooth's summary line). Both copies of
each carry the identical documented sign error the review identifies, so both
are corrected; correcting one and not the other would leave the r3 files
internally contradictory about the same residual. (ii) The review's F12
location lists `proposal-r2.md` L684-687 **and** L309-310; L309-310 carries
the same blanket dispatchability statement in the local "(1)-(3)" numbering,
so it is split with the same substance as the L684 correction. Both
disclosures are wording-only; neither adds a claim.

**The r3 pack.** `verify_335_r3.py` (@SB@ B, sha256_16 `@SH@`) is a byte-copy
of `verify_335_r2.py` with the F9 docstring sign fix only: its internal header,
usage lines and report label still read `verify_335_r2`, because the task
specification is that the file differ from r2 in the F9 docstring fix alone.
All 61 checks pass and the selftest fires all 62 controls; the captures
`output_verify_335_r3.txt` and `output_selftest_335_r3.txt` are deterministic
(byte-identical on re-run) and carry the same bytes as the r2 captures, since
the only script change is docstring text that is never printed (verified with
`cmp`). Built by `gen_335_r3.py` in this folder (deterministic; rerun with
`python -I gen_335_r3.py`).

Format per finding: **what changed -> why**.

- **F9 (sign slip; the B5 differing-density residual).** The pack defines
  `res = expand(lift - prep) - (dCl - dCp)` with `prep` built from `W'`, so
  the residual is `+{W-W',C_0}`, not the negative. Independently re-derived
  with sympy this round (n=3, the pack's own symbol helpers): entry `[0,1]`
  of `res` matches `+{W-W',C_0}` term for term
  (`C00*W01/2 + C00*W10/2 - C00*Wp01/2 - C00*Wp10/2 + ...`) and
  `res + {W-W',C_0}` is nonzero. Applied: proposal L816 `(residual
  `-{W-W',C_0}`, nonzero)` -> `(residual `+{W-W',C_0}`, nonzero)`, the
  review's exact wording; likewise proposal L133 and `verify_335_r3.py` L565
  (B5 docstring) and L53 (module docstring). The 333 ledger record already
  spells it positively (`ledger.md` L10460-10461: "differing densities leave
  the residual {W1-W2, C0}, generically nonzero"), which the r3 text now
  matches. No code, check or control changes; the residual is nonzero either
  way and the B5 control fires as before. The B4 tooth `-{W,C_0}` is correct
  as documented (re-verified this round) and is untouched.
- **F10 (stale D1-D5 statement).** Proposal L932: `**D1-D5 (r1) stand
  unchanged.**` is replaced by the review's exact qualified wording:
  `**D1-D5 (r1) stand, with two supersessions:** D2 and D5 hold as stated;
  D1's "positive content (C2, C7)" is superseded by F1/F3 (C2 is conditional,
  C7 is not new data) and D4's "requires only a gauge-fixing assumption" by F2
  (the corpus supplies the gauge as an input, so component 2 needs no new
  assumption).` The following sentence ("In particular D2 (scope to the `Xi`
  clause only) is not relaxed, and D5 (no label, scope or completion change)
  holds.") is kept verbatim: it elaborates D2 and D5, which the replacement
  states hold as stated, so no contradiction arises. **Why:** a stale D4
  could propagate into the by-slug ledger record.
- **F11 (C4b missing the constant-`theta_0` qualifier).** Proposal L734, claim
  row C4b: `**Established** as an asymmetry` -> `**Established** as an
  asymmetry (the orbit-invariant half for constant `theta_0`, as C4)`, the
  review's exact text. **Why:** the orbit-invariance record at `appH`
  L3653-3655 holds for constant `theta_0` (`appH` L2241), as row C4 and the F4
  qualifier already record; the new row now carries the same qualifier.
- **F12 (dispatchability statement conflict).** Proposal L684: `None of items
  1-3 is dispatchable within-core at the present HEAD;` is replaced by the
  review's exact wording: `Items 1-2 are gated on the author-held route-(a)
  supply and are not dispatchable within-core; item 3 requires no such supply
  but is bounded by the four recorded defects and was ranked by the review as
  the most promising within-core relaxation;`. The second cited location,
  L309-310 (`None of (1)-(3) is dispatchable at the present HEAD.`), is split
  with the same substance adapted to the local numbering: `Items (1)-(2) are
  gated on the author-held route-(a) supply and are not dispatchable
  within-core; item (3) requires no such supply but is bounded by the four
  recorded defects and was ranked by the review as the most promising
  within-core relaxation.` **Why:** the blanket statement conflicts with
  `review-r1.md`, which calls the `S_h`-representative clause "the most
  promising *within-core* item this review surfaces"; that ranking is the
  review's, cited here, not originated by this package.
- **F13 (scoped-sweep enumeration incomplete).** After `and L5094, an
  **input**.` (r2 L536; the review cites the L532-538 paragraph), the
  review's exact clause is added: `The single `ch03-matrix-action.tex`
  occurrence (L912, "prepared here") is prose, not a state record.` The
  anchor is re-verified live: `chapters/ch03-matrix-action.tex` L912 reads
  "(This is the algebra of Chapter~10, prepared here.)" -- the file's only
  `prepared` occurrence, and prose. **Why:** the per-file counts (18 `appH` +
  1 `ch03`) were given but the enumeration listed only the `appH` records."""

NOTE = NOTE.replace("@SB@", "{:,}".format(len(v3b))).replace("@SH@", sha16(v3b))

TITLE = "# Proposal 335-a-cut-level-identification-sub-lemma, round 2\n"
assert p3.startswith(TITLE + "\n"), "title anchor"
body3 = p3   # corrected r2 body, captured before the note is inserted
p3 = TITLE + "\n" + NOTE + "\n\n" + p3[len(TITLE) + 1:]

p3b = p3.encode("ascii")
open(P3, "wb").write(p3b)
print("[OUT] proposal-r3.md %d B sha256_16 %s" % (len(p3b), sha16(p3b)))

# ---------------------------------------------------------------------------
# Hygiene on the written bytes.
# ---------------------------------------------------------------------------
for path, b in ((P3, p3b), (V3, v3b)):
    rb = read_bytes(path)
    assert rb == b, "round-trip %s" % path
    assert rb[:3] != b"\xef\xbb\xbf", "BOM %s" % path
    assert b"\r" not in rb, "CR %s" % path
    rb.decode("ascii")
    assert all(c < 128 for c in rb)
print("[HYGIENE] both outputs: ASCII, LF-only, no BOM, round-trip OK")

s3 = p3b.decode("ascii")
assert s3.count("## Revision note, round 3 (per finding)") == 1
# The revision note quotes both old and new strings, so the
# corrected/old string-count assertions run against the corrected r2
# body captured before note insertion (body3), not the whole file.
b3 = body3
assert b3.count("+{W-W',C_0}") == 2 and b3.count("-{W-W',C_0}") == 0
assert b3.count("**D1-D5 (r1) stand, with two supersessions:**") == 1
assert b3.count("stand unchanged") == 0
assert b3.count("(the orbit-invariant half for constant `theta_0`, as C4)") == 1
assert b3.count("Items 1-2 are gated on the author-held route-(a) supply") == 1
assert b3.count("None of items 1-3") == 0
assert b3.count("Items (1)-(2) are gated on the") == 1
assert b3.count("None of (1)-(3)") == 0
assert b3.count('The single `ch03-matrix-action.tex` occurrence (L912, '
                '"prepared here") is prose, not a state record.') == 1
t3 = v3b.decode("ascii")
assert t3.count("+{W-W',C_0}") == 1 and t3.count("-{W-W',C_0}") == 0
assert t3.count("+{W - W', C_0}") == 1 and t3.count("-{W - W', C_0}") == 0
print("[HYGIENE] corrected strings present once/twice as expected; old strings absent")

# ---------------------------------------------------------------------------
# Diff scope: enumerate every changed hunk. Expected: 8 hunks for the proposal
# (note insertion + F9 x2 + F10 + F11 + F12 x2 + F13), 2 for the script (F9 x2).
# ---------------------------------------------------------------------------
def hunks(a, b):
    al, bl = a.split("\n"), b.split("\n")
    sm = difflib.SequenceMatcher(None, al, bl, autojunk=False)
    return [op for op in sm.get_opcodes() if op[0] != "equal"]


hp = hunks(p2, s3)
hv = hunks(v2, t3)
print("[DIFF] proposal: %d changed hunks" % len(hp))
for tag, i1, i2, j1, j2 in hp:
    print("   %s r2 L%d-%d -> r3 L%d-%d" % (tag, i1 + 1, i2, j1 + 1, j2))
print("[DIFF] verify: %d changed hunks" % len(hv))
for tag, i1, i2, j1, j2 in hv:
    print("   %s r2 L%d-%d -> r3 L%d-%d" % (tag, i1 + 1, i2, j1 + 1, j2))
assert len(hp) == 8, "expected 8 proposal hunks, got %d" % len(hp)
assert len(hv) == 2, "expected 2 script hunks, got %d" % len(hv)

with open(DIFF, "wb") as f:
    f.write("=== proposal-r2.md -> proposal-r3.md ===\n".encode("ascii"))
    for line in difflib.unified_diff(p2.split("\n"), s3.split("\n"),
                                     fromfile="proposal-r2.md",
                                     tofile="proposal-r3.md", lineterm="", n=1):
        f.write((line + "\n").encode("ascii"))
    f.write(b"\n=== verify_335_r2.py -> verify_335_r3.py ===\n")
    for line in difflib.unified_diff(v2.split("\n"), t3.split("\n"),
                                     fromfile="verify_335_r2.py",
                                     tofile="verify_335_r3.py", lineterm="", n=1):
        f.write((line + "\n").encode("ascii"))
print("[OUT] %s written (%d B)" % (os.path.basename(DIFF), os.path.getsize(DIFF)))
print("GEN OK")