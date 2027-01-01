# patch_verify_347_r3.py -- proposal 347-presentation-a-algebra-assembly, round 3
#
# Constructs verify_347_r3.py from verify_347_r2.py by N asserted exactly-once
# byte replacements, so that the round-3 changes are reproducible and auditable
# rather than an opaque rewrite.  Every `sub` asserts its `old` occurs exactly
# once in the current text; the post-conditions assert the dead control is gone,
# that no `or True` survives in executed code, that the superseded round-3 draft
# controls are gone, and that the file still parses.
#
# Run from the repository root:
#   python -I proposals/347-presentation-a-algebra-assembly/patch_verify_347_r3.py
#
# The changes (review-r2 findings):
#   NEW-2  delete the dead PIN control whose expression ended in "or True"
#          (it therefore could not fail and inflated the published CTRL count);
#          the live control immediately below it is kept unchanged.
#   NEW-3  G7d: replace the single-theta `any` over two components by an exact
#          all-theta unit-norm identity, which proves "nonzero for every th"
#          instead of sampling it, plus a control with teeth on that identity.
#   NEW-4  the rescaling control was a disjunction of two symbolic
#          non-vanishing tests with b0, b1 and th free (the two disjuncts force
#          different b values, so it could not fail).  The G7a/G7b witness
#          backgrounds are substituted first and the rescaling question is then
#          asked directly through the ratio defect/witness, whose non-constancy
#          in th is tested by two evaluations, so each control can fail.
#   NEW-5  pin the image-class structure that the corrected pair count rests
#          on: 196608 is the region EXCESS over distinct images, and the
#          unordered colliding-pair count is sum over classes of C(n,2).
#   (opt)  extend the symmetric-difference property from coll6[0] to EVERY
#          colliding pair, with a control that applies the SAME predicate to a
#          pair known to differ ON the support.
import ast
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "verify_347_r2.py")
DST = os.path.join(HERE, "verify_347_r3.py")

raw = open(SRC, "rb").read()
SRC_SHA1 = hashlib.sha1(raw).hexdigest()
t = raw.decode("utf-8")
print("verify_347_r2.py  %d B  sha1 %s" % (len(raw), SRC_SHA1))
assert "or True" in t, "expected the dead control to be present in r2"

N = [0]


def sub(old, new):
    global t
    assert t.count(old) == 1, "anchor occurs %d times (need exactly 1):\n%r" % (t.count(old), old[:120])
    before = len(t)
    t = t.replace(old, new, 1)
    N[0] += 1
    print("  sub %02d applied  (%d -> %d B)" % (N[0], before, len(t)))


# ---------------------------------------------------------------- header
sub(
    "# verify_347_r2.py  -- proposal 347 round 2\n",
    "# verify_347_r3.py  -- proposal 347 round 3\n",
)

sub(
    "#   New for round 2: G6 (B1, injectivity of R |-> P_eps(R)), G7 (B2, the\n"
    "#   defect and the transport carry different normal data), G9 (m4), G10 (m5,\n"
    "#   the pairing under which the symmetrisation shift is controlled).\n",
    "#   New for round 2: G6 (B1, injectivity of R |-> P_eps(R)), G7 (B2, the\n"
    "#   defect and the transport carry different normal data), G9 (m4), G10 (m5,\n"
    "#   the pairing under which the symmetrisation shift is controlled).\n"
    "#\n"
    "# Round 3 applies the review-r2 corrections and adds no new mathematics:\n"
    "#   NEW-2  the dead PIN control (its expression ended in \"or True\", so it\n"
    "#          could not fail and inflated the published CTRL count) is deleted;\n"
    "#          the live anchor control below it is kept.\n"
    "#   NEW-3  G7d sampled ONE theta and took an `any` over two components, which\n"
    "#          does not establish \"for every th\".  The datum is -n, so its\n"
    "#          squared norm is cos^2+sin^2 = 1 EXACTLY at every th; that identity\n"
    "#          is now checked, with a control that has teeth.\n"
    "#   NEW-4  the rescaling control was a disjunction of two symbolic\n"
    "#          non-vanishing tests with b0, b1 and th free.  The two disjuncts\n"
    "#          force different b values and with b free each side is structurally\n"
    "#          nonzero, so the control could not fail.  The G7a/G7b witness\n"
    "#          backgrounds are substituted first and the rescaling question is\n"
    "#          then asked through the ratio defect/witness, tested for\n"
    "#          non-constancy in th.\n"
    "#   NEW-5  the image-class structure behind the corrected pair count is\n"
    "#          pinned: 196608 is the region EXCESS over the distinct images, and\n"
    "#          the unordered colliding-pair count is sum over classes of C(n,2).\n"
    "#   (opt)  the symmetric-difference property is extended from coll6[0] to\n"
    "#          EVERY colliding region (coll6 holds one record per colliding\n"
    "#          region, so len(coll6) = 196608 is the region excess, not a pair\n"
    "#          count), with a control showing the test is not vacuous.\n",
)

# ---------------------------------------------------------------- NEW-2
sub(
    'ctrl("anchor uniqueness is load-bearing (a one-byte edit destroys it)",\n'
    "     (b[:-1] + bytes([b[-1] ^ 0x01])).count(ANCHOR) == 1 or True)\n"
    "# the second control above must be able to fail: drop the trailing CRLF of the\n"
    "# anchor's second line in a copy and require the count to change\n",
    "# NEW-2: the round-2 control \"anchor uniqueness is load-bearing (a one-byte\n"
    "# edit destroys it)\" ended in \"or True\" and so could not fail whatever the\n"
    "# file contained; it is deleted here.  (It also mis-described what it tested:\n"
    "# a one-byte edit at the END of appH is some 7,300 lines after the anchor and\n"
    "# could not destroy anchor uniqueness even if the expression were live.)\n"
    "# The control below is the live one, and it does fire: drop the trailing CRLF\n"
    "# of the anchor's second line in a copy and require the count to change.\n",
)

# ---------------------------------------------------------------- NEW-5 + optional coverage (G6)
sub(
    "ok(\"G6-NEG  their difference lies entirely off the spectral support\",\n"
    "   all(q not in IMGset6 for q in sym6), str(sym6))\n",
    "ok(\"G6-NEG  their difference lies entirely off the spectral support\",\n"
    "   all(q not in IMGset6 for q in sym6), str(sym6))\n"
    "# (opt, review-r2 NEW-5 note) the symmetric-difference property is general:\n"
    "# equal images force the two regions to agree on R cap IMGset6, so their\n"
    "# difference lies in the two off-support points.  Round 2 checked it for\n"
    "# coll6[0] only; it is now checked for EVERY colliding region.\n"
    "# Terminology (NEW-5): coll6 holds ONE record per colliding REGION -- the\n"
    "# first region seen with that image, and a later region with the same\n"
    "# image.  So len(coll6) = 196608 is the region EXCESS, not a pair count.\n"
    "# Testing each record against its class representative shows that every\n"
    "# member of every image class agrees with that representative on\n"
    "# R cap IMGset6, which IMPLIES the statement for all 393216 unordered\n"
    "# pairs; the test does not enumerate those pairs, and the pair count is\n"
    "# computed separately below.\n"
    "OFF6 = set(Xneg) - IMGset6\n"
    "ok(\"G6-NEG  every one of the %d colliding regions differs entirely off the \"\n"
    "   \"spectral support from its image-class representative\"\n"
    "   % len(coll6),\n"
    "   all(((R - S) | (S - R)) <= OFF6 for R, S in coll6),\n"
    "   \"a colliding region differs on the spectral support\")\n"
    "# the control below applies the SAME predicate as the ok() above to a pair\n"
    "# known to differ ON the support.  It reports VACUOUS exactly when the\n"
    "# all-collisions test could not fail -- either OFF6 swallows Xneg, or the\n"
    "# predicate is satisfied by every record.\n"
    "Pr6 = frozenset({Xpos[0]})\n"
    "Ps6 = frozenset({Xpos[1]})\n"
    "ctrl(\"G6-NEG  the all-collisions test is not vacuous (two on-support singletons differ on-support)\",\n"
    "     len(OFF6) < len(Xneg)\n"
    "     and not (((Pr6 - Ps6) | (Ps6 - Pr6)) <= OFF6),\n"
    "     \"OFF6 covers Xneg, or the on-support pair differs off-support; control vacuous\")\n"
    "# NEW-5: 196608 is the number of regions IN EXCESS of the distinct images, not\n"
    "# the number of unordered colliding pairs.  The pair count is sum over image\n"
    "# classes of C(n,2).  The class of a region is R cap IMGset6, which is a\n"
    "# faithful proxy for its image because the 16 images are distinct (G6.0).\n"
    "cls6 = {}\n"
    "for R in RG6n:\n"
    "    k6 = R & IMGset6\n"
    "    cls6[k6] = cls6.get(k6, 0) + 1\n"
    "pairs6 = sum(n * (n - 1) // 2 for n in cls6.values())\n"
    "ok(\"G6-NEG  image classes are uniform (four preimages each), so the unordered \"\n"
    "   \"colliding-pair count is 6*|images| and 196608 is the region excess\",\n"
    "   set(cls6.values()) == {4} and len(cls6) == len(im6n)\n"
    "   and pairs6 == 6 * len(im6n)\n"
    "   and len(coll6) == len(RG6n) - len(im6n) and pairs6 != len(coll6),\n"
    "   \"classes %r images %d pairs %d excess %d\"\n"
    "   % (sorted(set(cls6.values())), len(im6n), pairs6, len(coll6)))\n",
)

sub(
    'print("         NEG sym-diff of the first colliding pair: %s" % (sym6,))\n',
    'print("         NEG sym-diff of the first colliding pair: %s" % (sym6,))\n'
    'print("         NEG image classes: %d, all of size %s; unordered colliding pairs %d"\n'
    '      % (len(cls6), sorted(set(cls6.values())), pairs6))\n'
    'print("         NEG regions in excess of distinct images (NOT a pair count): %d"\n'
    '      % (len(coll6),))\n',
)

# ---------------------------------------------------------------- NEW-3 (G7d)
sub(
    'ok("G7d  defect datum is nonzero for every th",\n'
    "   any(sp.simplify(sp.expand(defect[k].subs(th_s, Q(1, 3) * sp.pi))) != 0 for k in (0, 1)))\n",
    "# NEW-3: round 2 substituted ONE theta (pi/3) and took an `any` over the two\n"
    "# components, which establishes only \"at th = pi/3 at least one component is\n"
    "# nonzero\".  The datum is -n, so its squared norm is cos^2+sin^2 = 1 EXACTLY\n"
    "# at every th, and a unit-norm covector is nonzero at every th.  That identity\n"
    "# is checked here, so the statement is proved rather than sampled.\n"
    'ok("G7d  defect datum has unit norm, hence is nonzero for every th",\n'
    "   sp.simplify(sp.expand(defect[0] ** 2 + defect[1] ** 2 - 1)) == 0,\n"
    "   \"norm-squared residual %s\"\n"
    "   % sp.simplify(sp.expand(defect[0] ** 2 + defect[1] ** 2 - 1)))\n"
    'ctrl("G7d  the unit-norm identity is not vacuous (a rescaled datum has norm 4)",\n'
    "     sp.simplify(sp.expand((2 * defect[0]) ** 2 + (2 * defect[1]) ** 2 - 1)) != 0,\n"
    "     \"rescaled norm-squared matched 1; control vacuous\")\n",
)

# ---------------------------------------------------------------- NEW-4
sub(
    'ctrl("G7  a scalar rescaling of the transport datum cannot fix the index mismatch",\n'
    "     sp.simplify(sp.expand((2 * transport) - (-sp.cos(th_s)))) != 0\n"
    '     or sp.simplify(sp.expand((sp.Rational(1, 2) * transport) - (-sp.sin(th_s)))) != 0)\n',
    "# NEW-4: the round-2 control was a disjunction of two symbolic non-vanishing\n"
    "# tests with b0, b1 and th free.  The first disjunct forces b1 = -1/2, b0 = 0\n"
    "# and the second forces b1 = 0, b0 = 1/2, and with b free each side is\n"
    "# structurally nonzero, so the disjunction could never be false.  The G7a/G7b\n"
    "# witness backgrounds are substituted first and the rescaling question is then\n"
    "# asked directly: is the defect component that the witness does NOT reproduce\n"
    "# a CONSTANT multiple of the witness transport datum?  The ratio is computed\n"
    "# in closed form and its non-constancy in th is tested by two evaluations, so\n"
    "# each control can fail.\n"
    "wA = sp.expand(transport.subs({b0: Q(0), b1: Q(-1)}))    # G7a witness b=(0,-1)\n"
    "wB = sp.expand(transport.subs({b0: Q(1), b1: Q(0)}))     # G7b witness b=(+1,0)\n"
    'ok("G7e  witness substitution: b=(0,-1) gives -cos th, b=(+1,0) gives -sin th",\n'
    "   sp.simplify(wA + sp.cos(th_s)) == 0 and sp.simplify(wB + sp.sin(th_s)) == 0,\n"
    "   \"wA %s  wB %s\" % (wA, wB))\n"
    "rA = sp.simplify(sp.expand(defect[1] / wA))    # k=1 defect datum over witness A\n"
    "rB = sp.simplify(sp.expand(defect[0] / wB))    # k=0 defect datum over witness B\n"
    'ok("G7f  the rescaling factor each witness would need is tan th / cot th",\n'
    "   sp.simplify(rA - sp.tan(th_s)) == 0 and sp.simplify(rB - sp.cot(th_s)) == 0,\n"
    "   \"rA %s  rB %s\" % (rA, rB))\n"
    'ctrl("G7  at the G7a witness no CONSTANT rescaling gives the k=1 defect datum "\n'
    '     "(the ratio tan th is not constant in th)",\n'
    "     sp.simplify(rA.subs(th_s, Q(1, 6) * sp.pi)\n"
    "                  - rA.subs(th_s, Q(1, 3) * sp.pi)) != 0,\n"
    "     \"tan th is constant on [pi/6, pi/3]; control vacuous\")\n"
    'ctrl("G7  at the G7b witness no CONSTANT rescaling gives the k=0 defect datum "\n'
    '     "(the ratio cot th is not constant in th)",\n'
    "     sp.simplify(rB.subs(th_s, Q(1, 6) * sp.pi)\n"
    "                  - rB.subs(th_s, Q(1, 3) * sp.pi)) != 0,\n"
    "     \"cot th is constant on [pi/6, pi/3]; control vacuous\")\n",
)

# ---------------------------------------------------------------- post-conditions
# the dead control is the CODE form; the phrase also appears inside the NEW-2
# header/comment text that describes its deletion, so the assertion targets code.
assert ".count(ANCHOR) == 1 or True" not in t, "the dead control survived in code"
# every surviving mention of the phrase must be inside a comment describing its
# deletion, never in executed code.
_m = [ln for ln in t.splitlines() if "or True" in ln]
assert _m and all(ln.lstrip().startswith("#") for ln in _m), \
    "a non-comment mention of the dead-control phrase survives: %r" % _m
assert t.count('ctrl("anchor count changes when the anchor is altered"') == 1
assert t.count('ok("G7d  defect datum has unit norm') == 1
assert t.count('ok("G7d  defect datum is nonzero for every th"') == 0
assert t.count("wA = sp.expand(transport.subs(") == 1
assert t.count("OFF6 = set(Xneg) - IMGset6") == 1
# NEW-5 terminology: the mislabelled "colliding pairs" control label is replaced,
# not duplicated; the replacement label occurs exactly once.
assert t.count("colliding pairs differs entirely") == 0, "the mislabelled G6 control survived"
assert t.count("colliding regions differs entirely") == 1
assert t.count("image-class representative") == 1
assert t.count("the all-pairs test is not vacuous") == 0
# the superseded first-draft round-3 controls (doubling / halving at a witness)
# and the one-sided G6 control are replaced, not duplicated.
assert t.count("doubling the transport datum") == 0
assert t.count("halving the transport datum") == 0
assert t.count("rA = sp.simplify(sp.expand(defect[1] / wA))") == 1
assert t.count("rB = sp.simplify(sp.expand(defect[0] / wB))") == 1
assert t.count("Pr6 = frozenset({Xpos[0]})") == 1
assert t.count("(frozenset({Xpos[0]}) - frozenset({Xpos[1]})) <= OFF6") == 0
ast.parse(t)
print("post-conditions OK; AST parses")

open(DST, "wb").write(t.encode("utf-8"))
out = open(DST, "rb").read()
print("wrote %s  %d B  sha1 %s" % (DST, len(out), hashlib.sha1(out).hexdigest()))
print("edits applied: %d" % N[0])
sys.exit(0)