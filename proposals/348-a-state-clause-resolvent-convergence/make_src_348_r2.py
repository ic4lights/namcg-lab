# make_src_348_r2.py -- proposal 348 round 2: build payload_src_348_r2.tex
# from the audited round-1 source by TWO exact, asserted replacements.
#
#   R1 (MAJOR, review-r1 L31): the beyond-class degree descriptors.  The wording
#      follows the review's corrected snippet (review-r1 L52-63) with ONE
#      deliberate addition: the explicit descriptor "a polynomial of degree two
#      in y" for c^{lk} itself, which the snippet leaves implicit.  Justified by
#      the review's own verified-value list (sandwich 1, [a,a]_star 2, c^{lk} 2)
#      and by the new ban guard barring the round-1 "degree one" descriptor: an
#      explicit corrected degree is visible, an implicit one is re-inferable
#      (wrongly) from "the sandwich is linear".  Everything else is r1's own
#      sentence architecture, kept for a minimal diff.
#      The r1 text
#      says the defect c^{lk} is "a polynomial of degree one in y" and that
#      [a^l,a^k]_star is "linear"; for quadratic dressing partial a is LINEAR,
#      so [a^l,a^k]_star = i theta_0^{mn} partial_m a^l partial_n a^k is
#      QUADRATIC and c^{lk} is degree TWO.  Re-derived independently in
#      verify_348_r2.py group E (new quadratic witness, second theta_0, raw
#      Moyal series, exact rational arithmetic).
#   R2 (MINOR, review-r1 L33): "grow linearly in n" -> "grow with n".  The
#      measured packet-ratio differences 11.29, 12.33, 12.65, 12.79 are not
#      constant, so "linearly" is an approximation; the load-bearing point
#      (the ratios grow, P_1 unbounded) is unaffected.
#
# Every replacement is applied with an exactly-once assertion; the byte
# accounting is printed.  Escape-eating guard (item-144): the expected TeX
# fragments are ALSO rebuilt here from bytes([92]) and asserted present, each
# with a one-byte-deletion control that must fire, so a backslash eaten by a
# non-raw string cannot pass silently.
#
# Run from the repository root:
#   python -I proposals/348-a-state-clause-resolvent-convergence/make_src_348_r2.py
import hashlib
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC1 = os.path.join(HERE, "payload_src_348_r1.tex")
SRC2 = os.path.join(HERE, "payload_src_348_r2.tex")
BS = bytes([92])          # backslash, built explicitly (item-144 discipline)

src = open(SRC1, "rb").read()
print("r1 source: sha1 %s  %d B  LF %d  CR %d"
      % (hashlib.sha1(src).hexdigest(), len(src), src.count(b"\n"), src.count(b"\r")))
assert hashlib.sha1(src).hexdigest() == "d8c357db89762bd914bad1627cf89f2ca8dfe608", \
    "the r1 source is not the audited round-1 record"
BS1 = src.count(BS)

# ---------------------------------------------------------------- R1: degrees
OLD1 = (b"For a quadratic dressing the defect\n"
        b"\\(c^{lk}\\) is a polynomial of degree one in \\(y\\), non-constant on the\n"
        b"checked family: the sandwich \\((\\theta_0^{T}F\\theta_0)^{lk}\\) is then linear\n"
        b"in \\(y\\) and\n"
        b"\\([a^l,a^k]_\\star=\\mathrm i\\theta_0^{mn}\\partial_ma^l\\partial_na^k\\) is\n"
        b"linear -- the identity extends to quadratic \\(a\\), its \\(n=2\\) Moyal term\n"
        b"cancelling by relabelling, and failing at cubic degree, the \\(n=3\\) term\n"
        b"surviving -- so the \\(c\\)-term of \\(P_1\\) is a genuine potential. On a\n")

NEW1 = (b"For a quadratic dressing the defect\n"
        b"\\(c^{lk}=\\mathrm i\\epsilon\\,(z^{lk}-z^{kl})+\\epsilon^2[a^l,a^k]_\\star\\) is\n"
        b"a polynomial of degree two in \\(y\\), and non-constant on the checked\n"
        b"family: the sandwich \\((\\theta_0^{T}F\\theta_0)^{lk}=z^{lk}-z^{kl}\\) is\n"
        b"linear in \\(y\\) while\n"
        b"\\([a^l,a^k]_\\star=\\mathrm i\\theta_0^{mn}\\partial_ma^l\\partial_na^k\\) is\n"
        b"quadratic in \\(y\\) -- the identity extends to quadratic \\(a\\), its \\(n=2\\)\n"
        b"Moyal term cancelling by relabelling, and failing at cubic degree, the\n"
        b"\\(n=3\\) term surviving -- so the \\(c\\)-term of \\(P_1\\), built from the\n"
        b"sandwich, is a genuine potential. On a\n")

# ---------------------------------------------------------------- R2: growth
OLD2 = (b"Schwartz symbols the ratios \\(\\|P_1\\phi_n\\|/\\|\\phi_n\\|\\) grow linearly in\n"
        b"\\(n\\) (measured on the witness: \\(16.8\\) to \\(65.9\\) for \\(n=1,\\dots,5\\),\n")
NEW2 = (b"Schwartz symbols the ratios \\(\\|P_1\\phi_n\\|/\\|\\phi_n\\|\\) grow with\n"
        b"\\(n\\) (measured on the witness: \\(16.8\\) to \\(65.9\\) for \\(n=1,\\dots,5\\),\n")

for tag, old, new in (("R1 degrees", OLD1, NEW1), ("R2 growth", OLD2, NEW2)):
    n = src.count(old)
    print("%s: old occurs %d time(s)" % (tag, n))
    assert n == 1, "%s: expected exactly one occurrence, got %d" % (tag, n)
    src = src.replace(old, new, 1)
    print("%s: applied; delta %+d B; backslashes %+d" % (tag, len(new) - len(old),
                                                         new.count(BS) - old.count(BS)))

# ---------------------------------------------------------------- hygiene
assert not src.startswith(b"\xef\xbb\xbf"), "BOM"
assert b"\r" not in src, "CR in source"
assert not any(ln.endswith((b" ", b"\t")) for ln in src.split(b"\n")), "trailing whitespace"
assert b"\n\n\n" not in src, "double blank line"
assert all(c < 128 for c in src), "non-ASCII"
assert src.startswith(b"\\paragraph{"), "does not start with \\paragraph{"
assert src.rstrip(b"\n").endswith(b"PROGRAMME CONDITIONAL."), "does not end with the status sentence"
assert b"a polynomial of degree one in" not in src, "the old degree misstatement survives"
assert b"grow linearly in" not in src, "the approximate growth claim survives"
assert b"exactly of degree one in" in src, "the sigma_{P_1} degree-one claim was lost"
# descriptor counts, built from bytes([92]) so no escape is ambiguous
DEG2Y = b"degree two in " + BS + b"(y" + BS + b")"
QUADY = b"quadratic in " + BS + b"(y" + BS + b")"
LINY = b"linear in " + BS + b"(y" + BS + b")"
assert src.count(DEG2Y) == 1, "degree-two-in-y descriptor count %d" % src.count(DEG2Y)
assert src.count(QUADY) == 1, "quadratic-in-y descriptor count %d" % src.count(QUADY)
assert src.count(LINY) == 1, "linear-in-y descriptor count %d" % src.count(LINY)
# the two PRE-EXISTING "degree two in (epsilon)" statements of the reduction
# paragraph must be untouched
DEG2E = b"degree two in " + BS + b"(" + BS + b"epsilon" + BS + b")"
assert src.count(DEG2E) == 2, "degree-two-in-epsilon count %d (expected 2, untouched)" % src.count(DEG2E)

# item-144 escape-eating control: rebuild the load-bearing fragments from
# bytes([92]) and require them byte-exactly; each is checked present exactly
# once AND absent after a deliberate one-byte deletion (control must fire).
FRAG = [BS + b"(c^{lk}=" + BS + b"mathrm i" + BS + b"epsilon" + BS + b",(z^{lk}-z^{kl})+"
        + BS + b"epsilon^2[a^l,a^k]_" + BS + b"star" + BS + b") is",
        b"a polynomial of degree two in " + BS + b"(y" + BS + b"), and non-constant on the checked",
        b"z^{lk}-z^{kl}" + BS + b") is\nlinear in " + BS + b"(y" + BS + b") while",
        b"quadratic in " + BS + b"(y" + BS + b") -- the identity extends",
        BS + b"(n=3" + BS + b") term surviving -- so the " + BS + b"(c" + BS + b")-term of "
        + BS + b"(P_1" + BS + b"), built from the",
        b"sandwich, is a genuine potential. On a",
        b"grow with\n" + BS + b"(n" + BS + b") (measured on the witness: "]
for i, f in enumerate(FRAG):
    assert src.count(f) == 1, "fragment %d missing or duplicated: %r" % (i, f[:60])
    mut = src.replace(f, f[:-1], 1)
    assert mut.count(f) == 0, "fragment %d control did not fire" % i
print("escape-eating fragments: %d present exactly once, %d controls fired"
      % (len(FRAG), len(FRAG)))
print("backslash count: r1 %d -> r2 %d (%+d)" % (BS1, src.count(BS), src.count(BS) - BS1))
_lines = src.split(b"\n")
print("max line length %d (title line); body max %d"
      % (max(len(x) for x in _lines), max(len(x) for x in _lines[1:])))

open(SRC2, "wb").write(src)
print("wrote %s" % SRC2)
print("r2 source: sha1 %s  %d B  LF %d  CR %d"
      % (hashlib.sha1(src).hexdigest(), len(src), src.count(b"\n"), src.count(b"\r")))