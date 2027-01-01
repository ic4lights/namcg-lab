# verify_347_r4.py  -- proposal 347 round 4
# "Slice generators and relations on nonconstant backgrounds" (route (b))
#
# Run:   python -I proposals/347-presentation-a-algebra-assembly/verify_347_r4.py
# Exit 0 iff every check passes.  Every group carries an injected positive
# control that must FIRE; a control that does not fire is itself a failure.
# No check in this file is allowed to pass by a vacuous disjunction.
#
# Relation to round 1 (verify_347_r1.py, unmodified):
#   G1, G2, G3, G4, G5 are ported unchanged in substance and re-run here, so
#   that the round-2 pack on its own covers every claim the round-2 proposal
#   makes.  G3c/G3c' of round 1 used a CONSTANT v_1, so the round-1 pack did
#   not cover the nonconstant-v_1 transport that the payload claims (review
#   finding m3); G8 below closes that gap.  G4 truncates X_eps to theta_0
#   (review finding m4); G9 below records the truncation as order-consistent
#   through eps^2, quantifies where it fails, and re-derives B_3 independently.
#   New for round 2: G6 (B1, injectivity of R |-> P_eps(R)), G7 (B2, the
#   defect and the transport carry different normal data), G9 (m4), G10 (m5,
#   the pairing under which the symmetrisation shift is controlled).
#
# Round 3 applies the review-r2 corrections and adds no new mathematics:
#   NEW-2  the dead PIN control (its expression ended in "or True", so it
#          could not fail and inflated the published CTRL count) is deleted;
#          the live anchor control below it is kept.
#   NEW-3  G7d sampled ONE theta and took an `any` over two components, which
#          does not establish "for every th".  The datum is -n, so its
#          squared norm is cos^2+sin^2 = 1 EXACTLY at every th; that identity
#          is now checked, with a control that has teeth.
#   NEW-4  the rescaling control was a disjunction of two symbolic
#          non-vanishing tests with b0, b1 and th free.  The two disjuncts
#          force different b values and with b free each side is structurally
#          nonzero, so the control could not fail.  The G7a/G7b witness
#          backgrounds are substituted first and the rescaling question is
#          then asked through the ratio defect/witness, tested for
#          non-constancy in th.
#   NEW-5  the image-class structure behind the corrected pair count is
#          pinned: 196608 is the region EXCESS over the distinct images, and
#          the unordered colliding-pair count is sum over classes of C(n,2).
#   (opt)  the symmetric-difference property is extended from coll6[0] to
#          EVERY colliding region (coll6 holds one record per colliding
#          region, so len(coll6) = 196608 is the region excess, not a pair
#          count), with a control showing the test is not vacuous.
#
# Round 4 applies review-r3 finding R1 (option (a): the payload line-84
# clause) and adds ONE verification group.  It originates no new
# mathematics: G3t checks the tilted-frame commutator identity that
# review-r3 derived, at the evidence level.
#   NEW-6  the tilted slice frame.  The payload declares the single lifted
#          momentum Pi_a = -i T_a with T_a = d_a + (d_a Gamma_eps) d_s,
#          and -- after the R1 clause -- takes the cutoff chi to be a
#          function of the slice-transverse coordinates only.  Group G3t
#          checks, exactly and with no numerical tolerance anywhere, that
#            (i)   [M_chi, Pi_a] = i T_a chi   (the declared lift);
#            (ii)  the residual against i d_a chi is EXACTLY the tilt term
#                  i (d_a Gamma_eps)(d_s chi), carrying the index a;
#            (iii) for chi independent of the fibre coordinate s, so that
#                  d_s chi = 0, the stated identity [M_chi, Pi_a] = i d_a chi
#                  holds -- which is what makes the payload's display true.
#          Teeth in both directions: a control shows the fibre-dependent
#          case genuinely fails the untilted statement; a control shows the
#          tilt term is nonzero and index-diagonal; a control pins the tilt
#          SIGN (the wrong-sign frame gives a different, nonzero defect);
#          and an explicit exact-rational witness is evaluated at two
#          points, one of them off the default, so every nonzero residual
#          is exact rational arithmetic rather than a failed simplification.
#
# Conventions (read from the integrated manuscript, not invented here):
#   * bilinear / formal pairing  <u,v>_rho = Int u v rho   (no conjugation);
#     the convention under which appH states the formal adjoint of the dressed
#     derivative as "the same operator with a minus sign".
#   * eps-expansions are FORMAL.  No convergence, existence, positivity or
#     self-adjointness is claimed or checked anywhere in this file.
#
# Notation carried in from the integrated text:
#   sigma_eps^mu = y^mu + sum_{n>=1} eps^n s_n^mu        (344 symbol formula)
#   s_n^mu = D^{n-1}/n! ( n (theta_0 A)^mu - w^mu )      (344)
#   w^mu = (theta_0 dG)^mu,  v_1 = theta_0 b,  b = A - dG   (342/343)
#   Gamma_eps(z) = sum_{n>=1} eps^n H_n(z)              (345 slice graph)
#   rho_eps = (1 + |grad Gamma_eps|^2)^{1/2}            (345 induced density)
#   X_eps^{mu beta} = theta_0^{alpha beta} d_alpha sigma^mu,  div X_eps^mu = 0
#   B^mu = -i X_eps^{mu beta} d_beta log rho            (343/345 bulk term)
#   cut:  P_eps(R) = 1_{sigma_eps^{-1}(R)}(J^Y)         (appH L3577 and 4 use)

import hashlib
import os
import sys
import time

import sympy as sp

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
I = sp.I
eps = sp.Symbol("eps")
Q = sp.Rational
FAILS = []
N = [0]
T0 = time.time()


def ok(name, cond, detail=""):
    N[0] += 1
    if cond:
        print("  [PASS] %s" % name)
    else:
        print("  [FAIL] %s   %s" % (name, detail))
        FAILS.append(name)


def ctrl(name, fired, detail=""):
    """Injected positive control: `fired` must be True, else this is a failure."""
    N[0] += 1
    if fired:
        print("  [CTRL FIRED] %s" % name)
    else:
        print("  [CTRL VACUOUS] %s   %s" % (name, detail))
        FAILS.append("CTRL:" + name)


def hdr(t):
    print("")
    print("== %s ==   [%.1fs]" % (t, time.time() - T0))
    sys.stdout.flush()


# ==========================================================================
# PIN
# ==========================================================================
hdr("PIN  repository pins asserted by the dispatch")

REL = "chapters/appH-microscopic-proofs.tex"
NSZ, NSA, NCR = 1859491, "c83805d5152d5c2c58ecc1c6548cef8b57923af5", 11571
b = open(os.path.join(ROOT, REL.replace("/", os.sep)), "rb").read()
ok("size %s" % REL, len(b) == NSZ, "got %d want %d" % (len(b), NSZ))
ok("sha1 %s" % REL, hashlib.sha1(b).hexdigest() == NSA,
   "got %s" % hashlib.sha1(b).hexdigest())
ok("CRLF count %s" % REL, b.count(b"\r\n") == NCR,
   "got %d want %d" % (b.count(b"\r\n"), NCR))
ok("no BOM %s" % REL, not b.startswith(b"\xef\xbb\xbf"))

ANCHOR = (b"\\paragraph{Missing step.}\r\n"
          b"Either route of the Problem~A item of Section~\\ref{sec:ch17-done}:")
ok("anchor occurs exactly once", b.count(ANCHOR) == 1, "count %d" % b.count(ANCHOR))
OFF = b.index(ANCHOR)
LINE = b[:OFF].count(b"\r\n") + 1
ok("anchor offset 580010", OFF == 580010, "got %d" % OFF)
ok("anchor line 4255", LINE == 4255, "got %d" % LINE)
ok("anchor preceded by a CRLF blank line", b[OFF - 4:OFF] == b"\r\n\r\n",
   repr(b[OFF - 4:OFF]))
ctrl("PIN perturbation rejected",
     hashlib.sha1(b[:-1] + bytes([b[-1] ^ 0x01])).hexdigest() != NSA,
     "perturbed hash matched")
# NEW-2: the round-2 control "anchor uniqueness is load-bearing (a one-byte
# edit destroys it)" ended in "or True" and so could not fail whatever the
# file contained; it is deleted here.  (It also mis-described what it tested:
# a one-byte edit at the END of appH is some 7,300 lines after the anchor and
# could not destroy anchor uniqueness even if the expression were live.)
# The control below is the live one, and it does fire: drop the trailing CRLF
# of the anchor's second line in a copy and require the count to change.
b2 = b.replace(ANCHOR, ANCHOR[:-2], 1)
ctrl("anchor count changes when the anchor is altered", b2.count(ANCHOR) == 0,
     "count unchanged; control vacuous")

# ==========================================================================
# G1   The cut part of the algebra is a projection-valued measure.
#      P_eps(R) = 1_{sigma_eps^{-1}(R)}(J^Y); sigma_eps enters only through
#      the set map y |-> sigma_eps(y).  Exact rational arithmetic.
# ==========================================================================
hdr("G1  cut part is a projection-valued measure (exact, every order in eps)")

y1s, y2s = sp.symbols("y1 y2")
A1, A2, A3, A4, B1, B2 = sp.symbols("A1 A2 A3 A4 B1 B2")
S1x = A1 * y1s + A2 * y2s
S2x = B1 * y1s ** 2 + Q(1, 3) * y2s
S1y = A3 * y1s + A4 * y2s
S2y = B2 * y2s ** 2 + Q(-1, 5) * y1s
COEF = {A1: Q(1, 2), A2: Q(-1, 3), A3: Q(2, 5), A4: Q(1, 4),
        B1: Q(3, 7), B2: Q(-2, 9)}
S1x, S2x, S1y, S2y = (sp.expand(t.subs(COEF)) for t in (S1x, S2x, S1y, S2y))


def sig_at(p, e):
    return (p[0] + e * S1x.subs({y1s: p[0], y2s: p[1]})
            + e ** 2 * S2x.subs({y1s: p[0], y2s: p[1]}),
            p[1] + e * S1y.subs({y1s: p[0], y2s: p[1]})
            + e ** 2 * S2y.subs({y1s: p[0], y2s: p[1]}))


LAM = [(Q(1, 3), Q(-1, 7)), (Q(-2, 5), Q(4, 9)), (Q(7, 11), Q(-5, 13))]
EPS = [Q(0), Q(1, 10), Q(1, 100), Q(1, 1000)]


def box(a1, b1, a2, b2):
    return lambda y: (a1 <= y[0] <= b1) and (a2 <= y[1] <= b2)


BOXES = [("R1", box(Q(-1), Q(1), Q(-1), Q(1))),
         ("R2", box(Q(0), Q(2), Q(-3), Q(1))),
         ("R3", box(Q(-9), Q(9), Q(-1, 5), Q(1, 5))),
         ("R4", box(Q(-99), Q(99), Q(-99), Q(99)))]


def Pvec(R, e):
    return [Q(1) if R(sig_at(l, e)) else Q(0) for l in LAM]


for e in EPS:
    for na, Ra in BOXES:
        for nb, Rb in BOXES:
            vA, vB = Pvec(Ra, e), Pvec(Rb, e)
            vI = Pvec(lambda y: Ra(y) and Rb(y), e)
            ok("G1a P(%s)P(%s)=P(cap) eps=%s" % (na, nb, e),
               [a * b for a, b in zip(vA, vB)] == vI)
        vA = Pvec(Ra, e)
        ok("G1a idempotent %s eps=%s" % (na, e), all(a * a == a for a in vA))
        ok("G1a self-adjoint %s eps=%s" % (na, e), all(a in (0, 1) for a in vA))
        vC = Pvec(lambda y: not Ra(y), e)
        ok("G1a complement %s eps=%s" % (na, e),
           all(a + c == 1 for a, c in zip(vA, vC)))
    ok("G1a P(empty)=0 P(R^d)=I eps=%s" % e,
       Pvec(lambda y: False, e) == [Q(0)] * len(LAM)
       and Pvec(lambda y: True, e) == [Q(1)] * len(LAM))
    vA = Pvec(BOXES[0][1], e)
    vB = Pvec(box(Q(50), Q(99), Q(50), Q(99)), e)
    vU = Pvec(lambda y: BOXES[0][1](y) or box(Q(50), Q(99), Q(50), Q(99))(y), e)
    ok("G1a additivity on a disjoint pair eps=%s" % e,
       [a + b for a, b in zip(vA, vB)] == vU)

hdr("G1b  pullback sigma_eps^{-1} is a Boolean homomorphism (set level)")
GRID = [(Q(k, 4), Q(m, 4)) for k in range(-4, 5) for m in range(-4, 5)]
for e in EPS[1:]:
    for na, Ra in BOXES[:3]:
        for nb, Rb in BOXES[:3]:
            pa = set(p for p in GRID if Ra(sig_at(p, e)))
            pb = set(p for p in GRID if Rb(sig_at(p, e)))
            pi = set(p for p in GRID if Ra(sig_at(p, e)) and Rb(sig_at(p, e)))
            ok("G1b pullback^intersection %s,%s eps=%s" % (na, nb, e), pa & pb == pi)
            ok("G1b pullback^complement %s eps=%s" % (na, e),
               set(p for p in GRID if not Ra(sig_at(p, e))) == set(GRID) - pa)

hdr("G1c CONTROL  non-pullback relabelling breaks multiplicativity")
e = Q(1, 10)
Ra = box(Q(-9), Q(-1, 2), Q(-9), Q(9))
Rb = box(Q(-1, 2), Q(9), Q(-9), Q(9))


def T(R):
    return lambda y: R(y) or R((y[0] + e, y[1]))


tA = set(p for p in GRID if T(Ra)(sig_at(p, e)))
tB = set(p for p in GRID if T(Rb)(sig_at(p, e)))
tI = set(p for p in GRID if T(lambda y: Ra(y) and Rb(y))(sig_at(p, e)))
ctrl("G1c non-pullback relabelling is non-multiplicative",
     (tA & tB) != tI, "multiplicativity held anyway; control vacuous")
pA = set(p for p in GRID if Ra(sig_at(p, e)))
pB = set(p for p in GRID if Rb(sig_at(p, e)))
pI = set(p for p in GRID if Ra(sig_at(p, e)) and Rb(sig_at(p, e)))
ok("G1c' genuine pullback multiplicative on the same grid", pA & pB == pI)

hdr("G1d CONTROL  noncommuting generators break the PVM structure")
sx = sp.Matrix([[0, 1], [1, 0]])
sz = sp.Matrix([[1, 0], [0, -1]])
ok("G1d [sigma_x, sigma_z] != 0", (sx * sz - sz * sx) != sp.zeros(2, 2))
QA = sp.diag(Q(1), Q(0))
QB = sp.Matrix([[Q(1, 2), Q(1, 2)], [Q(1, 2), Q(1, 2)]])
ctrl("G1d product of two single-operator spectral projections is not a projection",
     (QA * QB) * (QA * QB) != QA * QB, "(QA QB)^2 = QA QB; control vacuous")

# ==========================================================================
# G6   INJECTIVITY of  R |-> P_eps(R).   (review B1)
#
# The homomorphism of G1 is exact; injectivity is a separate question and the
# round-2 payload states it as NOT established.  Model: the spectral measure of
# J^Y is carried by a finite set SPEC of ambient points; P_eps(R) is the
# indicator vector (sigma_eps(lam) in R)_{lam in SPEC}.  A region R is a subset
# of a finite codomain sample X.  Two regimes are computed exhaustively:
#   POS  X = sigma_eps(SPEC)  and  sigma_eps|SPEC injective  ->  injective;
#   NEG  X strictly larger than sigma_eps(SPEC)  ->  collisions, and the
#        difference of a colliding pair is exactly off the spectral support.
# ==========================================================================
hdr("G6  injectivity of R |-> P_eps(R): positive and negative regimes (B1)")

import itertools as _it
from fractions import Fraction as _Fr


def sig6(q):
    """The 344 symbol to order 2 at eps = 1/7, in exact rational arithmetic.
    Pure Fraction, not sympy: this group is a finite combinatorial model of the
    spectral support, and sympy expression canonicalization makes the 2^18
    region enumeration impractical (measured: >2.5 min and 6.8 GB RSS at the
    first attempt, 31 s here)."""
    q0, q1 = q
    return (q0 + _Fr(1, 7) * (_Fr(1, 3) * q0 - _Fr(2, 5) * q1)
            + _Fr(1, 49) * (-_Fr(1, 6) * q0 ** 2 + _Fr(1, 9) * q1),
            q1 + _Fr(1, 7) * (_Fr(3, 7) * q0 + _Fr(1, 4) * q1)
            + _Fr(1, 49) * (_Fr(2, 9) * q0 ** 2 - _Fr(1, 3) * q1))


def powerset6(xs):
    return [frozenset(c) for k in range(len(xs) + 1)
            for c in _it.combinations(xs, k)]


def P6(R, img):
    """P_eps(R) as the indicator vector of the spectral support."""
    return tuple(1 if q in R else 0 for q in img)


Y6 = [(_Fr(k, 4), _Fr(m, 4)) for k in range(-3, 4) for m in range(-3, 4)]
SPEC6 = [q for q in Y6 if q[0] >= 0 and q[1] >= 0]
SPECset6 = set(SPEC6)
IMG6 = [sig6(q) for q in SPEC6]
IMGset6 = set(IMG6)
ok("G6.0 sigma_eps|SPEC6 is injective", len(IMGset6) == len(SPEC6),
   "%d distinct of %d" % (len(IMGset6), len(SPEC6)))
Xpos = sorted(IMGset6)
RG6 = powerset6(Xpos)
ok("G6.0 region count is 2^|X|", len(RG6) == 2 ** len(Xpos),
   "%d vs %d" % (len(RG6), 2 ** len(Xpos)))
im6 = {}
for R in RG6:
    im6.setdefault(P6(R, IMG6), R)
ok("G6-POS  R |-> P_eps(R) is injective when the support exhausts X",
   len(im6) == len(RG6), "%d distinct images of %d regions" % (len(im6), len(RG6)))
ok("G6-POS  the map is not constant (non-vacuity)", len(im6) > 1)
R6a = frozenset({Xpos[0]})
R6b = frozenset({Xpos[0], Xpos[1]})
ok("G6-POS  an explicit distinct pair has distinct images (non-vacuity)",
   R6a != R6b and P6(R6a, IMG6) != P6(R6b, IMG6))
# control: the POS conclusion needs the support to EXHAUST X.  Keep X = Xpos but
# drop one support point; two regions differing only at the lost image then
# collide, which is the NEG mechanism one step smaller.
SPECs6 = SPEC6[:-1]
IMGs6 = [sig6(q) for q in SPECs6]
lost6 = [q for q in IMG6 if q not in set(IMGs6)]
ok("G6.0 the dropped support point has exactly one lost image", len(lost6) == 1,
   str(lost6))
Ra6 = frozenset(Xpos)
Rb6 = frozenset(Xpos) - set(lost6)
ctrl("G6-POS  shrinking the support while keeping X breaks injectivity",
     Ra6 != Rb6 and P6(Ra6, IMGs6) == P6(Rb6, IMGs6),
     "still injective; the POS conclusion would not depend on exhaustion")

# NEG regime: two codomain sample points lie outside sigma_eps(SPEC6)
PRE6 = {sig6(q): q for q in Y6}
OFFIMG = sorted(set(sig6(q) for q in Y6 if q not in SPECset6) - IMGset6)
ok("G6.0 off-support codomain points exist", len(OFFIMG) >= 2,
   "only %d" % len(OFFIMG))
Xneg = sorted(IMGset6 | set(OFFIMG[:2]))
ok("G6.0 the two extra points have ambient preimages",
   all(OFFIMG[j] in PRE6 for j in (0, 1)))
RG6n = powerset6(Xneg)
im6n = {}
coll6 = []
for R in RG6n:
    v = P6(R, IMG6)
    if v in im6n:
        coll6.append((im6n[v], R))
    else:
        im6n[v] = R
ok("G6-NEG  R |-> P_eps(R) is NOT injective when X exceeds the support",
   len(coll6) > 0, "no collision found")
R6c, R6d = coll6[0]
ok("G6-NEG  the colliding pair is genuinely distinct as sets", R6c != R6d)
sym6 = sorted((R6c - R6d) | (R6d - R6c))
ok("G6-NEG  their difference lies entirely off the spectral support",
   all(q not in IMGset6 for q in sym6), str(sym6))
# (opt, review-r2 NEW-5 note) the symmetric-difference property is general:
# equal images force the two regions to agree on R cap IMGset6, so their
# difference lies in the two off-support points.  Round 2 checked it for
# coll6[0] only; it is now checked for EVERY colliding region.
# Terminology (NEW-5): coll6 holds ONE record per colliding REGION -- the
# first region seen with that image, and a later region with the same
# image.  So len(coll6) = 196608 is the region EXCESS, not a pair count.
# Testing each record against its class representative shows that every
# member of every image class agrees with that representative on
# R cap IMGset6, which IMPLIES the statement for all 393216 unordered
# pairs; the test does not enumerate those pairs, and the pair count is
# computed separately below.
OFF6 = set(Xneg) - IMGset6
ok("G6-NEG  every one of the %d colliding regions differs entirely off the "
   "spectral support from its image-class representative"
   % len(coll6),
   all(((R - S) | (S - R)) <= OFF6 for R, S in coll6),
   "a colliding region differs on the spectral support")
# the control below applies the SAME predicate as the ok() above to a pair
# known to differ ON the support.  It reports VACUOUS exactly when the
# all-collisions test could not fail -- either OFF6 swallows Xneg, or the
# predicate is satisfied by every record.
Pr6 = frozenset({Xpos[0]})
Ps6 = frozenset({Xpos[1]})
ctrl("G6-NEG  the all-collisions test is not vacuous (two on-support singletons differ on-support)",
     len(OFF6) < len(Xneg)
     and not (((Pr6 - Ps6) | (Ps6 - Pr6)) <= OFF6),
     "OFF6 covers Xneg, or the on-support pair differs off-support; control vacuous")
# NEW-5: 196608 is the number of regions IN EXCESS of the distinct images, not
# the number of unordered colliding pairs.  The pair count is sum over image
# classes of C(n,2).  The class of a region is R cap IMGset6, which is a
# faithful proxy for its image because the 16 images are distinct (G6.0).
cls6 = {}
for R in RG6n:
    k6 = R & IMGset6
    cls6[k6] = cls6.get(k6, 0) + 1
pairs6 = sum(n * (n - 1) // 2 for n in cls6.values())
ok("G6-NEG  image classes are uniform (four preimages each), so the unordered "
   "colliding-pair count is 6*|images| and 196608 is the region excess",
   set(cls6.values()) == {4} and len(cls6) == len(im6n)
   and pairs6 == 6 * len(im6n)
   and len(coll6) == len(RG6n) - len(im6n) and pairs6 != len(coll6),
   "classes %r images %d pairs %d excess %d"
   % (sorted(set(cls6.values())), len(im6n), pairs6, len(coll6)))
ok("G6-NEG  the map is still not constant (non-vacuity)", len(im6n) > 1)
SPEC6e = SPEC6 + [PRE6[OFFIMG[0]], PRE6[OFFIMG[1]]]
IMG6e = IMG6 + [OFFIMG[0], OFFIMG[1]]
ok("G6.0 the enlarged support is still injective onto Xneg",
   len(set(IMG6e)) == len(SPEC6e) == len(Xneg),
   "%d %d %d" % (len(set(IMG6e)), len(SPEC6e), len(Xneg)))
ctrl("G6-NEG  enlarging the support to cover the difference restores injectivity",
     len({P6(R, IMG6e) for R in powerset6(sorted(set(Xneg)))}) == 2 ** len(Xneg))
print("         POS: |X|=%d regions=%d images=%d" % (len(Xpos), len(RG6), len(im6)))
print("         NEG: |X|=%d regions=%d images=%d collisions=%d"
      % (len(Xneg), len(RG6n), len(im6n), len(coll6)))
print("         NEG sym-diff of the first colliding pair: %s" % (sym6,))
print("         NEG image classes: %d, all of size %s; unordered colliding pairs %d"
      % (len(cls6), sorted(set(cls6.values())), pairs6))
print("         NEG regions in excess of distinct images (NOT a pair count): %d"
      % (len(coll6),))

# ==========================================================================
# G2   The momentum part: slice-tangent lift, exact CCR at every order.
#      Symbols are written mathsf T_a and mathsf Pi_a in the payload (review
#      m2) because T_a / T^a are the so(4,2) generators and Pi_a the kernel
#      momenta elsewhere in appH; the mathematics is unchanged.
# ==========================================================================
hdr("G2  momentum part: slice-tangent lift, exact CCR at every order")

x = sp.symbols("x0:6")
CASES = [(3, 2, 3), (4, 0, 4), (4, 3, 2), (2, 1, 5), (5, 2, 3), (3, 0, 1)]
for (d, s, Nn) in CASES:
    za = [k for k in range(d) if k != s]
    cs = sp.symbols("c0:%d" % max(1, Nn * len(za)))
    G = sp.Integer(0)
    idx = 0
    for n in range(1, Nn + 1):
        for j in range(len(za)):
            G += eps ** n * cs[idx] * x[za[j]] ** (j + 1)
            idx += 1
    ok("G2.0 Gamma_eps independent of x^s (d=%d s=%d N=%d)" % (d, s, Nn),
       sp.simplify(sp.diff(G, x[s])) == 0)
    graphfn = x[s] - G
    tan = [sp.expand(sp.diff(graphfn, x[a]) + sp.diff(G, x[a]) * sp.diff(graphfn, x[s]))
           for a in za]
    ok("G2.i T_a(x^s - Gamma_eps) = 0  (d=%d s=%d N=%d)" % (d, s, Nn),
       all(sp.simplify(t) == 0 for t in tan))
    br = []
    for a in za:
        for b_ in za:
            Va = [sp.Integer(0)] * d
            Va[a] = 1
            Va[s] = sp.diff(G, x[a])
            Vb = [sp.Integer(0)] * d
            Vb[b_] = 1
            Vb[s] = sp.diff(G, x[b_])
            c = sp.Integer(0)
            for m in range(d):
                c += Va[m] * sp.diff(Vb[m], x[m]) - Vb[m] * sp.diff(Va[m], x[m])
            br.append(sp.simplify(sp.expand(c)))
    ok("G2.ii [T_a,T_b] = 0  (d=%d s=%d N=%d)" % (d, s, Nn),
       all(t == 0 for t in br))
    f = sp.Function("f")(*[x[a] for a in za])
    Pi = {a: -sp.I * (sp.diff(f, x[a]) + sp.diff(G, x[a]) * sp.diff(f, x[s]))
          for a in za}
    good = True
    for a in za:
        for b_ in za:
            c = sp.expand(x[a] * Pi[b_]
                          - (-sp.I * (sp.diff(x[a] * f, x[b_])
                                      + sp.diff(G, x[b_]) * sp.diff(x[a] * f, x[s]))))
            c = c.subs(sp.Derivative(f, x[s]), 0)
            want = sp.I * (Q(1) if a == b_ else Q(0)) * f
            if sp.simplify(sp.expand(c - want)) != 0:
                good = False
    ok("G2.iii [z^a,Pi_b] = i delta_ab  (d=%d s=%d N=%d)" % (d, s, Nn), good)

hdr("G2 controls")
za = [0, 1]
G = eps * (sp.Symbol("c1") * x[0] ** 2 + sp.Symbol("c2") * x[1])
graphfn = x[2] - G
ctrl("G2 wrong tilt sign breaks tangency",
     sp.simplify(sp.diff(graphfn, x[0]) - sp.diff(G, x[0]) * sp.diff(graphfn, x[2])) != 0)
ok("G2 correct tilt sign restores tangency",
   sp.simplify(sp.diff(graphfn, x[0]) + sp.diff(G, x[0]) * sp.diff(graphfn, x[2])) == 0)
Gbad = eps * (sp.Symbol("c3") * x[2] ** 2)
gf2 = x[2] - Gbad
ctrl("G2 Gamma depending on x^s violates the slice-graph hypothesis",
     sp.simplify(sp.diff(gf2, x[2])) != 0)

# ==========================================================================
# G3   Cut/momentum compatibility defect = boundary normal flux.
# ==========================================================================
hdr("G3  cut/momentum defect is a boundary normal flux")

y1, y2 = sp.symbols("y1 y2")
f = sp.Function("f")(y1, y2)
chi = sp.exp(-(y1 - Q(1, 2)) ** 2 * 4) * sp.exp(-(y2 - Q(1, 2)) ** 2 * 4)
dchi = [sp.diff(chi, y1), sp.diff(chi, y2)]


def Pi_flat(k, w):
    return -sp.I * sp.diff(w, (y1, y2)[k])


for k in (0, 1):
    res = sp.simplify(sp.expand(chi * Pi_flat(k, f) - Pi_flat(k, chi * f)
                                - sp.I * dchi[k] * f))
    ok("G3a [M_chi, Pi_%d] = i d_%d chi   (exact operator identity)" % (k, k),
       res == 0, "residual %s" % res)

rho_f = sp.Function("rho")(y1, y2)


def Pi_w(k, w):
    return -sp.I * sp.diff(w, (y1, y2)[k]) \
        - (sp.I / 2) * sp.diff(sp.log(rho_f), (y1, y2)[k]) * w


for k in (0, 1):
    res = sp.simplify(sp.expand(chi * Pi_w(k, f) - Pi_w(k, chi * f) - sp.I * dchi[k] * f))
    ok("G3a' density-symmetrised lift: defect still i d_%d chi" % k, res == 0)
ctrl("G3a' rescaled lift c*Pi gives a defect c*i d chi, not i d chi",
     sp.simplify(sp.expand(chi * ((2) * Pi_w(0, f)) - (2) * Pi_w(0, chi * f)
                           - sp.I * dchi[0] * f)) != 0)
ctrl("G3a' a nonzero d chi exists for the chosen cutoff",
     any(sp.simplify(d) != 0 for d in dchi))

lam = sp.Symbol("lambda", positive=True)
step = (1 + sp.tanh(lam * y1)) / 2
flux = sp.integrate(sp.diff(step, y1), (y1, -sp.oo, sp.oo))
ok("G3a'' mollified step has unit total flux for every lambda",
   sp.simplify(flux - 1) == 0, "got %s" % flux)

# ==========================================================================
# G3t  TILTED-FRAME COMMUTATOR (review-r3 finding R1, option (a)).
#
# The payload declares ONE lifted momentum, Pi_a = -i T_a, with the tilted
# slice frame  T_a = d_a + (d_a Gamma_eps) d_s   (payload L28; the lift at
# L17 and L30), and -- after the R1 clause at payload L84 -- a cutoff chi
# that is a function of the slice-transverse coordinates z only, i.e.
# d_s chi = 0.  The displayed relation is  [M_chi, Pi_k] = i d_k chi.
#
# G3/G3a above check the UNTILTED lift -i d_a against a Gaussian cutoff of
# two variables; they therefore do not test the operator the payload
# actually declares.  This group closes that gap in both directions:
#   * the tilted identity holds exactly for a chi that DOES depend on s;
#   * the residual against the untilted i d_a chi is exactly the tilt term
#     i (d_a Gamma_eps)(d_s chi), with the index of the commutator, so the
#     payload's display is true precisely because the R1 clause kills it;
#   * a wrong tilt sign would give a different defect, so the sign is pinned.
# No tolerance is used: every test is an exact sympy zero/nonzero test, and
# each nonzero test is backed by explicit exact-rational witness values.
# ==========================================================================
hdr("G3t  tilted-frame commutator [M_chi, Pi_a] = i T_a chi (review-r3 R1)")

tz1, tz2, tsf = sp.symbols("tz1 tz2 tsf")
tAX = (tz1, tz2)                        # slice-transverse coordinates z^a
tGam = sp.Function("tGam")(tz1, tz2)    # Gamma_eps(z), fibre-independent
tdG = [sp.diff(tGam, a) for a in tAX]   # d_a Gamma_eps
tchi = sp.Function("tchi")(tz1, tz2, tsf)    # chi(z, s): fibre-DEPENDENT
tchiz = sp.Function("tchiz")(tz1, tz2)       # chi(z):  fibre-INDEPENDENT
tpsi = sp.Function("tpsi")(tz1, tz2, tsf)    # test function


def tPi(w, a, aG):
    """Pi_a = -i T_a acting on w, with T_a = d_a + aG d_s."""
    return -I * (sp.diff(w, a) + aG * sp.diff(w, tsf))


def tPi_wrong(w, a, aG):
    """The WRONG-sign frame d_a - aG d_s; must give a different defect."""
    return -I * (sp.diff(w, a) - aG * sp.diff(w, tsf))


def tcomm(P, c, w, a, aG):
    """[M_c, P] w = c P w - P (c w)."""
    return sp.expand(c * P(w, a, aG) - P(c * w, a, aG))


# (i) the declared tilted identity, exactly, for a fibre-dependent chi
tID = [sp.simplify(sp.expand(tcomm(tPi, tchi, tpsi, a, tdG[ai])
                                - I * (sp.diff(tchi, a)
                                   + tdG[ai] * sp.diff(tchi, tsf)) * tpsi))
       for ai, a in enumerate(tAX)]
ok("G3t.1  [M_chi, Pi_a] = i T_a chi exactly, tilted frame, chi(z,s) (a=1,2)",
   all(r == 0 for r in tID), "residuals %s" % tID)

# (ii) residual against the untilted i d_a chi is EXACTLY the tilt term
tRES = [sp.expand(tcomm(tPi, tchi, tpsi, a, tdG[ai])
                    - I * sp.diff(tchi, a) * tpsi) for ai, a in enumerate(tAX)]
ttTIL = [sp.expand(I * tdG[ai] * sp.diff(tchi, tsf) * tpsi)
         for ai, a in enumerate(tAX)]
tDIFF = [sp.simplify(sp.expand(tRES[ai] - ttTIL[ai])) for ai in (0, 1)]
ok("G3t.2  residual against i d_a chi is exactly i (d_a Gamma)(d_s chi) (a=1,2)",
   all(d == 0 for d in tDIFF), "difference %s" % tDIFF)

# (iii) the R1 clause: chi(z) only, so d_s chi = 0 and the display holds
tFZ = [sp.simplify(sp.expand(tcomm(tPi, tchiz, tpsi, a, tdG[ai])
                                - I * sp.diff(tchiz, a) * tpsi))
      for ai, a in enumerate(tAX)]
ok("G3t.3  chi(z) only: [M_chi, Pi_a] = i d_a chi exactly (a=1,2)",
   all(r == 0 for r in tFZ), "residuals %s" % tFZ)

# explicit exact-rational witness: turns every nonzero test into arithmetic
wG = tz1 ** 2 / 3 + tz1 * tz2
wdG = [sp.diff(wG, a) for a in tAX]
wchi = (1 + tz1 ** 2 + tz2) * (1 + tsf / 7)
wchi0 = 1 + tz1 ** 2 + tz2
wpsi = tz1 + tsf
PTS = [{tz1: Q(1), tz2: Q(1), tsf: Q(1)},
       {tz1: Q(1, 2), tz2: Q(-3, 2), tsf: Q(2)}]


def wval(P, c, a, aG, pt):
    """Exact value at pt of [M_c,P]w - i (d_a c) w, for the cutoff c."""
    return sp.simplify(sp.expand(tcomm(P, c, wpsi, a, aG)
                                 - I * sp.diff(c, a) * wpsi).subs(pt))


tWRES = [[wval(tPi, wchi, a, wdG[ai], pt) for pt in PTS]
         for ai, a in enumerate(tAX)]
tWTIL = [[sp.simplify((I * wdG[ai] * sp.diff(wchi, tsf) * wpsi).subs(pt))
          for pt in PTS] for ai, a in enumerate(tAX)]
tWFROZ = [[wval(tPi, wchi0, a, wdG[ai], pt) for pt in PTS]
          for ai, a in enumerate(tAX)]
tWWRS = [[wval(tPi_wrong, wchi, a, wdG[ai], pt) for pt in PTS]
         for ai, a in enumerate(tAX)]
ok("G3t.4  exact-rational witness: residual equals the tilt term at both points",
   all(tWRES[ai][pi] == tWTIL[ai][pi] and tWRES[ai][pi] != 0
       for ai in (0, 1) for pi in (0, 1)),
   "resid %s  tilt %s" % (tWRES, tWTIL))
ctrl("G3t.C1  fibre-dependent chi genuinely FAILS the untilted identity (a=1,2)",
     all(sp.simplify(tRES[ai]) != 0 for ai in (0, 1))
     and all(v != 0 for row in tWRES for v in row),
     "a residual vanished; the R1 clause would then be unnecessary")
ctrl("G3t.C2  the tilt term i (d_a Gamma)(d_s chi) is nonzero (a=1,2)",
     all(sp.simplify(ttTIL[ai]) != 0 for ai in (0, 1))
     and all(v != 0 for row in tWTIL for v in row),
     "a tilt term vanished; G3t.2 would then be vacuous")
ctrl("G3t.C3  freezing the fibre dependence makes every residual exactly zero",
     all(v == 0 for row in tWFROZ for v in row)
     and sp.simplify(sp.diff(wchi, tsf)) != 0,
     "fibre independence is not what kills the residual")
ctrl("G3t.C4  the wrong tilt sign gives a different nonzero defect (a=1,2)",
     all(v != 0 for row in tWWRS for v in row),
     "the wrong-sign frame also satisfies the identity; the sign is unpinned")
ctrl("G3t.C5  the tilt term is index-diagonal: a=1 residual != a=2 tilt term",
     sp.simplify(sp.expand(tRES[0] - ttTIL[1])) != 0
     and sp.simplify(sp.expand(tRES[1] - ttTIL[0])) != 0,
     "the two components of the tilt term coincide; the index is unpinned")

hdr("G3b  s_1 = v_1 = theta_0 b")
th0 = sp.Matrix([[0, 1], [-1, 0]])
A0, A1v, Gs = sp.symbols("A0 A1 G")
Avec = sp.Matrix([A0, A1v])
dG = sp.Matrix([sp.diff(Gs, y1), sp.diff(Gs, y2)])
w = th0 * dG
s1_344 = (sp.Symbol("D") ** 0 / sp.factorial(1)) * (1 * (th0 * Avec) - w)
v1 = th0 * (Avec - dG)
ok("G3b  s_1 = 1!(theta_0 A - w) = theta_0 b = v_1",
   all(sp.simplify(s1_344[i] - v1[i]) == 0 for i in (0, 1)))

# ==========================================================================
# G7   NORMAL DATA DO NOT COINCIDE (review B2).
#
# Two facts, stated separately in the round-2 payload:
#   (i)  the defect:  [M_chi, Pi_k] = i d_k chi, sharpened to d_k chi ->
#        -n_k delta_{dR}, a normal datum carrying the free index k;
#   (ii) the transport: the eps-coefficient of the pulled-back cut integral is
#        -Int_{dR} mu v_1.n, a scalar normal datum v_1.n.
# The payload no longer identifies them.  This group checks that the two
# normal data are not the same object: on the unit circle in d=2 the defect
# datum is the covector (-cos th, -sin th) and the transport datum is the
# scalar v_1.n = b_1 cos th - b_0 sin th, and no b makes them coincide in
# BOTH slots simultaneously.
# ==========================================================================
hdr("G7  defect normal data vs transport normal data (B2)")

th_s = sp.Symbol("th")
b0, b1 = sp.symbols("b0 b1")
nvec = sp.Matrix([sp.cos(th_s), sp.sin(th_s)])
defect = -nvec                                   # d_k chi -> -n_k delta_{dR}
v1_7 = th0 * sp.Matrix([b0, b1])                 # v_1 = theta_0 b
transport = sp.expand((v1_7.T * nvec)[0])        # scalar v_1 . n
ok("G7.0  v_1 = theta_0 b = (b_1, -b_0)",
   [sp.simplify(t) for t in v1_7] == [b1, -b0], str([sp.simplify(t) for t in v1_7]))
ok("G7.0  transport datum is a SCALAR, defect datum is a COVECTOR (d=2 slots)",
   isinstance(transport, sp.Expr) and not isinstance(transport, sp.Matrix)
   and isinstance(defect, sp.Matrix) and defect.shape == (2, 1)
   and transport.free_symbols == {b0, b1, th_s},
   "transport %r defect %r" % (type(transport), type(defect)))
# require the two identities  v_1.n = -cos th  (k=0)  and  v_1.n = -sin th
# (k=1)  to hold as functions of th; match the coefficients of cos and sin by
# evaluating at th=0 and differentiating once.
eq0c = sp.Eq(sp.expand(transport.subs(th_s, 0)), -Q(1))
eq0s = sp.Eq(sp.expand(sp.diff(transport, th_s).subs(th_s, 0)), -Q(0))
eq1c = sp.Eq(sp.expand(transport.subs(th_s, 0)), -Q(0))
eq1s = sp.Eq(sp.expand(sp.diff(transport, th_s).subs(th_s, 0)), -Q(1))
sol0 = sp.solve([eq0c, eq0s], [b0, b1], dict=True)
sol1 = sp.solve([eq1c, eq1s], [b0, b1], dict=True)
both = sp.solve([eq0c, eq0s, eq1c, eq1s], [b0, b1], dict=True)
ok("G7a  slot k=0 alone is solvable:  b = (0, -1)", sol0 == [{b0: Q(0), b1: Q(-1)}],
   str(sol0))
ok("G7b  slot k=1 alone is solvable:  b = (+1, 0)", sol1 == [{b0: Q(1), b1: Q(0)}],
   str(sol1))
ok("G7c  BOTH slots simultaneously: no solution (the two data differ)",
   both == [], str(both))
ctrl("G7  the coincidence solver is not vacuously empty (each single slot solves)",
     sol0 != [] and sol1 != [] and sol0 != sol1)
ctrl("G7  the two slot solutions are different backgrounds", sol0 != sol1,
     "identical solutions; control vacuous")
r_q1 = sp.simplify((defect[0] / defect[1]).subs(th_s, sp.pi / 4))
r_q2 = sp.simplify((defect[0] / defect[1]).subs(th_s, sp.pi / 2))
ctrl("G7  the two defect components are not proportional in th (genuine covector)",
     sp.simplify(r_q1 - r_q2) != 0,
     "ratio constant (%s); control vacuous" % r_q1)
# the defect datum is a covector, not a rescaled scalar: the scale factor that
# slot k=0 would require already differs between th=0 and th=pi/2
c_at0 = sp.simplify((defect[0] / transport).subs(th_s, Q(0)))
c_atp = sp.simplify((defect[0] / transport).subs(th_s, sp.pi / 2))
ctrl("G7  the defect datum is not a scalar rescaling of the transport datum",
     sp.simplify(c_at0 - c_atp) != 0, "c(0) == c(pi/2) = %s" % c_at0)
# NEW-3: round 2 substituted ONE theta (pi/3) and took an `any` over the two
# components, which establishes only "at th = pi/3 at least one component is
# nonzero".  The datum is -n, so its squared norm is cos^2+sin^2 = 1 EXACTLY
# at every th, and a unit-norm covector is nonzero at every th.  That identity
# is checked here, so the statement is proved rather than sampled.
ok("G7d  defect datum has unit norm, hence is nonzero for every th",
   sp.simplify(sp.expand(defect[0] ** 2 + defect[1] ** 2 - 1)) == 0,
   "norm-squared residual %s"
   % sp.simplify(sp.expand(defect[0] ** 2 + defect[1] ** 2 - 1)))
ctrl("G7d  the unit-norm identity is not vacuous (a rescaled datum has norm 4)",
     sp.simplify(sp.expand((2 * defect[0]) ** 2 + (2 * defect[1]) ** 2 - 1)) != 0,
     "rescaled norm-squared matched 1; control vacuous")
# NEW-4: the round-2 control was a disjunction of two symbolic non-vanishing
# tests with b0, b1 and th free.  The first disjunct forces b1 = -1/2, b0 = 0
# and the second forces b1 = 0, b0 = 1/2, and with b free each side is
# structurally nonzero, so the disjunction could never be false.  The G7a/G7b
# witness backgrounds are substituted first and the rescaling question is then
# asked directly: is the defect component that the witness does NOT reproduce
# a CONSTANT multiple of the witness transport datum?  The ratio is computed
# in closed form and its non-constancy in th is tested by two evaluations, so
# each control can fail.
wA = sp.expand(transport.subs({b0: Q(0), b1: Q(-1)}))    # G7a witness b=(0,-1)
wB = sp.expand(transport.subs({b0: Q(1), b1: Q(0)}))     # G7b witness b=(+1,0)
ok("G7e  witness substitution: b=(0,-1) gives -cos th, b=(+1,0) gives -sin th",
   sp.simplify(wA + sp.cos(th_s)) == 0 and sp.simplify(wB + sp.sin(th_s)) == 0,
   "wA %s  wB %s" % (wA, wB))
rA = sp.simplify(sp.expand(defect[1] / wA))    # k=1 defect datum over witness A
rB = sp.simplify(sp.expand(defect[0] / wB))    # k=0 defect datum over witness B
ok("G7f  the rescaling factor each witness would need is tan th / cot th",
   sp.simplify(rA - sp.tan(th_s)) == 0 and sp.simplify(rB - sp.cot(th_s)) == 0,
   "rA %s  rB %s" % (rA, rB))
ctrl("G7  at the G7a witness no CONSTANT rescaling gives the k=1 defect datum "
     "(the ratio tan th is not constant in th)",
     sp.simplify(rA.subs(th_s, Q(1, 6) * sp.pi)
                  - rA.subs(th_s, Q(1, 3) * sp.pi)) != 0,
     "tan th is constant on [pi/6, pi/3]; control vacuous")
ctrl("G7  at the G7b witness no CONSTANT rescaling gives the k=0 defect datum "
     "(the ratio cot th is not constant in th)",
     sp.simplify(rB.subs(th_s, Q(1, 6) * sp.pi)
                  - rB.subs(th_s, Q(1, 3) * sp.pi)) != 0,
     "cot th is constant on [pi/6, pi/3]; control vacuous")

# ==========================================================================
# G8   O(eps) boundary transport with NONCONSTANT v_1 = theta_0 b, b = A - dG
#      (review m3: the round-1 G3c/G3c' used a constant v_1, so the
#      nonconstant case claimed in the payload was not covered here).
#      d = 2 and d = 3, box region, explicit face sums and Gauss, exact.
# ==========================================================================
hdr("G8  O(eps) transport with nonconstant v_1 = theta_0 b (m3)")

yy = sp.symbols("y0:4", real=True)
a0, a1, c0, c1, e0, e1 = sp.symbols("a0 a1 c0 c1 e0 e1")
th3 = sp.Matrix([[0, 1, -1], [-1, 0, 1], [1, -1, 0]])


def transport_case(d, Avec_, G_, mu_, th_):
    Yv = yy[:d]
    bb = [Avec_[i] - sp.diff(G_, Yv[i]) for i in range(d)]
    v1c = th_ * sp.Matrix(bb)
    Ginv = [Yv[i] - eps * v1c[i] for i in range(d)]
    divv = sp.expand(sum(sp.diff(v1c[i], Yv[i]) for i in range(d)))
    M = sp.Matrix([[sp.diff(Ginv[i], Yv[j]) for j in range(d)] for i in range(d)])
    J = sp.expand(M.det())
    res = sp.expand(J - (1 - eps * divv))
    ok("G8a  det D Ginv - (1 - eps div v_1) is O(eps^2)  (d=%d)" % d,
       all(sp.expand(res.coeff(eps, k)) == 0 for k in (0, 1)),
       "order 0 or 1 residual %s" % sp.expand(sp.Add(*[res.coeff(eps, k)
                                                       for k in (0, 1)])))
    ok("G8a' div v_1 is nonzero, so the Jacobian is load-bearing  (d=%d)" % d,
       divv != 0, "div v_1 = 0")
    muG = sp.expand(mu_.subs({Yv[i]: Ginv[i] for i in range(d)}))
    integ = sp.expand(muG * J)
    coef1 = sp.expand(sp.diff(integ, eps).subs(eps, 0))
    divmu = sp.expand(sum(sp.diff(mu_ * v1c[i], Yv[i]) for i in range(d)))
    ok("G8b  O(eps) integrand coefficient = -div(mu v_1), pointwise  (d=%d)" % d,
       sp.expand(coef1 + divmu) == 0, "residual %s" % sp.expand(coef1 + divmu))
    box = coef1
    for i in range(d):
        box = sp.integrate(box, (Yv[i], -1, 1))
    box = sp.expand(box)
    fs = sp.Integer(0)
    for idx in range(d):
        for val, sgn in [(1, 1), (-1, -1)]:
            rest = [Yv[j] for j in range(d) if j != idx]
            fac = sp.expand((mu_ * v1c[idx]).subs({Yv[idx]: sp.Integer(val)}))
            it = fac
            for r in rest:
                it = sp.integrate(it, (r, -1, 1))
            fs = fs + sgn * sp.expand(it)
    gu = sp.Integer(0)
    for i in range(d):
        it = sp.diff(mu_ * v1c[i], Yv[i])
        for j in range(d):
            if j != i:
                it = sp.integrate(it, (Yv[j], -1, 1))
        gu = gu + sp.expand(sp.integrate(it, (Yv[i], -1, 1)))
    ok("G8c  explicit face sum = Gauss  Int_{dR} mu v_1.n ds = Int div(mu v_1)  (d=%d)" % d,
       sp.expand(fs - gu) == 0, "residual %s" % sp.expand(fs - gu))
    ok("G8d  eps-coefficient of the pulled-back integral = -Int_{dR} mu v_1.n  (d=%d)" % d,
       sp.expand(box + fs) == 0, "got %s want %s" % (box, -fs))
    ok("G8e  the eps-coefficient is nonzero (check is not vacuous)  (d=%d)" % d,
       box != 0, "coefficient vanished")
    # non-vacuity in the Jacobian direction: dropping the induced Jacobian
    # changes the O(eps) coefficient by -Int_R mu div v_1, nonzero by G8a'.
    shift_only = -sum(sp.diff(mu_, Yv[i]) * v1c[i] for i in range(d))
    it = sp.expand(shift_only)
    for i in range(d):
        it = sp.integrate(it, (Yv[i], -1, 1))
    box_noJ = sp.expand(it)
    jac_term = sp.expand(-sp.integrate(mu_ * divv,
                                       *[ (Yv[i], -1, 1) for i in range(d) ]))
    ok("G8f  box = shift-only + Jacobian term (decomposition is exact)  (d=%d)" % d,
       sp.expand(box - box_noJ - jac_term) == 0,
       "residual %s" % sp.expand(box - box_noJ - jac_term))
    ok("G8f' the induced Jacobian is load-bearing at O(eps)  (d=%d)" % d,
       sp.expand(box - box_noJ) != 0,
       "difference %s" % sp.expand(box - box_noJ))
    ok("G8f'' the shift-only part alone is nonzero  (d=%d)" % d, box_noJ != 0)
    print("         d=%d  div v_1 = %s" % (d, divv))
    print("         d=%d  Int_{dR} mu v_1.n ds = %s" % (d, fs))


A2_ = (a0 + a1 * yy[0] + c0 * yy[1], c1 * yy[0] + e0 * yy[1])
G2_ = a1 * c0 * yy[0] ** 2 * yy[1] + e0 * yy[0] * yy[1] ** 2
mu2 = (1 + yy[0] ** 2) * (1 + yy[0] * yy[1])
transport_case(2, A2_, G2_, mu2, th0)

A3_ = (a0 + a1 * yy[0] + c0 * yy[1], c1 * yy[0] + e0 * yy[1], e1 * yy[0] + a0 * yy[2])
G3_ = a1 * c0 * yy[0] ** 2 * yy[1] + e0 * yy[0] * yy[1] ** 2 + e1 * yy[2] * yy[0] * yy[1]
mu3 = (1 + yy[0] * yy[1]) * (1 + yy[2])
transport_case(3, A3_, G3_, mu3, th3)

# ==========================================================================
# G4   One function carries both the centre bulk term and the slice density:
#      log rho_eps.  Reproduces 345's B_1 = 0 and B_2 from first principles.
#      LIMITATION (review m4): this group sets X_eps -> theta_0.  G9 below
#      shows that is order-consistent through eps^2 and quantifies eps^3.
# ==========================================================================
hdr("G4  shared log rho_eps reproduces 345 B_1 = 0 and B_2")

tt = sp.Symbol("t")
_h = [sp.Function(n) for n in ("H1x", "H1y", "H2x", "H2y")]
H1x, H1y, H2x, H2y = (h(tt) for h in _h)
g1 = H1x ** 2 + H1y ** 2
rho = 1 + eps ** 2 / 2 * g1 + eps ** 3 * (H1x * H2x + H1y * H2y)
lrho = sp.expand(sp.series(sp.log(rho), eps, 0, 5).removeO())
ok("G4a  log rho_eps = (eps^2/2)|grad H1|^2 + eps^3 gradH1.gradH2 + O(eps^4)",
   sp.simplify(lrho.coeff(eps, 1)) == 0
   and sp.simplify(lrho.coeff(eps, 2) - sp.expand(g1 / 2)) == 0
   and sp.simplify(lrho.coeff(eps, 3)
                   - sp.expand(H1x * H2x + H1y * H2y)) == 0,
   "got %s" % lrho)
ok("G4a' the eps^2 coefficient is nonzero (check is not vacuous)",
   sp.simplify(lrho.coeff(eps, 2)) != 0)

th0m = sp.Symbol("th0")
Bx = sp.expand((-I * th0m * sp.diff(lrho, tt)))
ok("G4b  B_1 = 0  (345)", sp.simplify(Bx.coeff(eps, 1)) == 0)
target = sp.expand((-I * th0m / 2 * sp.diff(g1, tt)))
ok("G4c  B_2 = -(i/2) theta_0 d_t |grad H1|^2  (345)",
   sp.simplify(Bx.coeff(eps, 2) - target) == 0)
ok("G4c' B_2 is nonzero (check is not vacuous)", sp.simplify(target) != 0)
ctrl("G4  using rho instead of log rho changes B at O(eps^4)",
     sp.simplify(sp.expand((-I * th0m * sp.diff(rho, tt))).coeff(eps, 4)
                 - Bx.coeff(eps, 4)) != 0)
ok("G4  log rho and rho agree at O(eps^2) and O(eps^3), differ at O(eps^4)",
   sp.simplify(sp.expand((-I * th0m * sp.diff(rho, tt))).coeff(eps, 2)
               - Bx.coeff(eps, 2)) == 0
   and sp.simplify(sp.expand((-I * th0m * sp.diff(rho, tt))).coeff(eps, 4)
                   - Bx.coeff(eps, 4)) != 0)

shift = sp.expand((-(sp.I / 2) * sp.diff(lrho, tt)))
ok("G4d  momentum shift -(i/2) d_t log rho_eps starts at eps^2",
   sp.simplify(shift.coeff(eps, 1)) == 0)
starget = sp.expand((-sp.I / 4 * sp.diff(g1, tt)))
ok("G4d' its eps^2 coefficient is -(i/4) d_t |grad H1|^2",
   sp.simplify(shift.coeff(eps, 2) - starget) == 0)
ok("G4d'' the shift is nonzero at eps^2 (check is not vacuous)",
   sp.simplify(starget) != 0)

# ==========================================================================
# G9   The G4 truncation X_eps -> theta_0 (review m4).
#      X_eps^{mu beta} = theta_0^{mu beta} + eps theta_0^{alpha beta} d_alpha
#      v_1^mu + O(eps^2),  v_1 = theta_0 b.  Checked: the truncation leaves
#      B_1 and B_2 unchanged, changes B_3, and the full-flux B_3 is
#      B_3 = -i[ theta_0^{mu beta} d_beta(grad H1.grad H2)
#                 + (1/2) theta_0^{alpha beta}(d_alpha v_1^mu) d_beta|grad H1|^2 ]
#      re-derived here independently of scratch/gk347.
# ==========================================================================
hdr("G9  truncation X_eps -> theta_0: order-consistent through eps^2 (m4)")

ts, ss = yy[0], yy[1]
p9, q9, r9, u9 = sp.symbols("p q r u")
v19 = sp.Matrix([p9 * ts + q9 * ss, r9 * ts + u9 * ss])       # nonconstant v_1
X0 = th0
# X1^{mu beta} = sum_alpha theta_0^{alpha beta} d_alpha v_1^mu
X1 = sp.Matrix([[sum(th0[aa, bb] * sp.diff(v19[mu], yy[aa]) for aa in range(2))
                 for bb in range(2)] for mu in range(2)])
gg = sp.Symbol("g", positive=True) * (ts ** 2 + ss ** 2)      # |grad H1|^2
hh = sp.Symbol("k") * ts * ss                                 # grad H1 . grad H2
lrho9 = eps ** 2 / 2 * gg + eps ** 3 * hh
dl = sp.Matrix([sp.diff(lrho9, yy[0]), sp.diff(lrho9, yy[1])])
Bfull = sp.expand((-I * (sp.Matrix(X0 + eps * X1) * dl))[0])
Btrunc = sp.expand((-I * (sp.Matrix(X0) * dl))[0])
divX1 = [sp.expand(sum(sp.diff(X1[m, bb], yy[bb]) for bb in range(2)))
         for m in range(2)]
ok("G9.0  div X_1^mu = 0, so the full flux stays divergence-free",
   all(t == 0 for t in divX1), "got %s" % divX1)
Ys = sp.Matrix([[yy[0], 0], [0, yy[1]]])
ctrl("G9.0' the divergence test is not vacuous (a diagonal perturbation has div != 0)",
     sp.expand(sum(sp.diff(Ys[0, bb], yy[bb]) for bb in range(2))) != 0,
     "divergence vanished; control vacuous")
for k in (1, 2):
    ok("G9a  truncation leaves B_%d unchanged" % k,
       sp.expand(Bfull.coeff(eps, k) - Btrunc.coeff(eps, k)) == 0,
       "difference %s" % sp.expand(Bfull.coeff(eps, k) - Btrunc.coeff(eps, k)))
d3 = sp.expand(Bfull.coeff(eps, 3) - Btrunc.coeff(eps, 3))
ctrl("G9a' the truncation DOES change B_3 (the limitation is real)", d3 != 0,
     "B_3 unaffected; limitation vacuous")
want3 = sp.expand(-I * (th0[0, 0] * sp.diff(hh, yy[0]) + th0[0, 1] * sp.diff(hh, yy[1])
                        + Q(1, 2) * sum(th0[aa, bb] * sp.diff(v19[0], yy[:2][aa])
                                        * sp.diff(gg, yy[:2][bb])
                                        for aa in range(2) for bb in range(2))))
ok("G9b  B_3 from the full flux matches the independent re-derivation",
   sp.expand(Bfull.coeff(eps, 3) - want3) == 0,
   "got %s want %s" % (sp.expand(Bfull.coeff(eps, 3)), want3))
ok("G9b' B_3 is nonzero (check is not vacuous)",
   sp.expand(Bfull.coeff(eps, 3)) != 0)
ok("G9c  B_1 = 0 and B_2 = -(i/2) theta_0 d |grad H1|^2 with the full flux too",
   sp.expand(Bfull.coeff(eps, 1)) == 0
   and sp.expand(Bfull.coeff(eps, 2)
                 - (-I * Q(1, 2) * (th0[0, 0] * sp.diff(gg, yy[0])
                                    + th0[0, 1] * sp.diff(gg, yy[1])))) == 0)

# ==========================================================================
# G5   Bilinear formal adjoint of the dressed derivative (343/345 convention)
# ==========================================================================
hdr("G5  bilinear formal adjoint of the dressed derivative (343/345)")

xs = sp.symbols("x0:3")
A, Bf, C = sp.symbols("A B C", cls=sp.Function)
X = [sp.diff(C(*xs), xs[1]) - sp.diff(Bf(*xs), xs[2]),
     -(sp.diff(C(*xs), xs[0]) - sp.diff(A(*xs), xs[2])),
     sp.diff(Bf(*xs), xs[0]) - sp.diff(A(*xs), xs[1])]
Xb = [X[0] + sp.Symbol("k") * xs[0], X[1], X[2]]
divX = sp.simplify(sum(sp.diff(X[k], xs[k]) for k in range(3)))
ok("G5a  div X = 0 for X = curl A", divX == 0, "got %s" % divX)
ctrl("G5a  the divergence test is not vacuous (a shifted X has div != 0)",
     sp.simplify(sum(sp.diff(Xb[k], xs[k]) for k in range(3))) != 0)

u, v, rhof = sp.symbols("u v rho", cls=sp.Function)
rho = rhof(*xs)
uf, vf = u(*xs), v(*xs)


def D(w):
    return I * sum(X[k] * sp.diff(w, xs[k]) for k in range(3))


def Ddag(w):
    return -D(w) - I * sum(X[k] * sp.diff(sp.log(rho), xs[k]) for k in range(3)) * w


lhs = sp.expand(uf * D(vf) * rho - Ddag(uf) * vf * rho)
rhs = sum(sp.I * sp.diff(uf * vf * X[k] * rho, xs[k]) for k in range(3))
ok("G5b  u D(v) rho - Ddag(u) v rho = i div(u v X rho)   (pointwise)",
   sp.simplify(sp.expand(lhs - rhs)) == 0)
ctrl("G5  div X != 0 invalidates the stated adjoint",
     any(sp.simplify(sp.diff(Xb[k], xs[k])) != 0 for k in range(3)))
wrong = sp.expand(uf * D(vf) * rho
                  - (D(uf) - I * sum(X[k] * sp.diff(sp.log(rho), xs[k])
                                     for k in range(3)) * uf) * vf * rho
                  - sum(sp.I * sp.diff(uf * vf * X[k] * rho, xs[k]) for k in range(3)))
ctrl("G5  the minus sign in front of D is load-bearing",
     sp.simplify(wrong) != 0)

# ==========================================================================
# G10  The pairing under which the symmetrisation shift is controlled (m5).
#
# The payload names the bilinear pairing Int u v rho_eps (the convention of
# appH L214/L220 and of the centre clause above).  For THAT pairing the
# conjugated lift  S = rho^{-1/2}(-i d) rho^{1/2}  has formal adjoint MINUS
# itself, with no residual bulk term, while the plain lift leaves a residual.
# (The round-1 review's snippet said "symmetric"; that is false for the
# bilinear pairing -- see G10b -- and the payload says anti-self-adjoint /
# formal adjoint equals minus itself, matching appH's own wording for the
# dressed derivative.  No self-adjointness of an operator is claimed.)
# ==========================================================================
hdr("G10  symmetrisation shift: formal adjoint under the bilinear pairing (m5)")

xr = sp.Symbol("xr")
rf = sp.Function("rf")(xr)
ff = sp.Function("ff")(xr)
gf = sp.Function("gg")(xr)
dlog = sp.diff(sp.log(rf), xr)


def Sconj(w):
    """S w = rho^{-1/2} (-i d) (rho^{1/2} w), the conjugated lift."""
    return sp.expand(rf ** sp.Rational(-1, 2)
                     * (-sp.I * sp.diff(rf ** sp.Rational(1, 2) * w, xr)))


def Sshift(w):
    """-i d w - (i/2)(d log rho) w, the shift form of the same operator."""
    return sp.expand(-sp.I * sp.diff(w, xr) - sp.I / 2 * dlog * w)


def Pcon(w):
    """the plain lift -i d."""
    return -sp.I * sp.diff(w, xr)


ok("G10a  rho^{-1/2}(-i d)rho^{1/2} = -i d - (i/2)(d log rho)   (exact)",
   sp.expand(Sconj(ff) - Sshift(ff)) == 0,
   "residual %s" % sp.expand(Sconj(ff) - Sshift(ff)))
ok("G10a' the shift -(i/2) d log rho is nonzero (check is not vacuous)",
   sp.simplify(dlog) != 0)
# bilinear pairing, pointwise density form: <w,z>_rho = w z rho
adj_S = sp.expand(ff * Sconj(gf) * rf + gf * Sconj(ff) * rf
                  + sp.I * sp.diff(rf * ff * gf, xr))
ok("G10b  <S f,g>_rho + <f,S g>_rho = -i d(rho f g):  formal adjoint is -S",
   sp.simplify(adj_S) == 0, "residual %s" % sp.simplify(adj_S))
adj_P = sp.expand(ff * Pcon(gf) * rf + gf * Pcon(ff) * rf
                  + sp.I * sp.diff(rf * ff * gf, xr))
res_P = sp.simplify(adj_P - sp.I * sp.diff(rf, xr) * ff * gf)
ok("G10c  the plain lift leaves exactly the residual i (d rho) f g",
   res_P == 0, "residual of the residual %s" % res_P)
ctrl("G10  the plain lift is NOT skew for the bilinear pairing (residual != 0)",
     sp.simplify(adj_P) != 0, "adj_P vanished; control vacuous")
ctrl("G10  the plain-lift residual is nonzero (non-vacuity of G10c)",
     sp.simplify(sp.I * sp.diff(rf, xr) * ff * gf) != 0)
# reverse conjugation direction differs by i d log rho (round-1 review H2b)
Srev = sp.expand(rf ** sp.Rational(1, 2)
                 * (-sp.I * sp.diff(rf ** sp.Rational(-1, 2) * ff, xr)))
ok("G10d  rho^{1/2}(-i d)rho^{-1/2} = S + i (d log rho)",
   sp.simplify(Srev - Sshift(ff) - sp.I * dlog * ff) == 0,
   "residual %s" % sp.expand(Srev - Sshift(ff) - sp.I * dlog * ff))
ctrl("G10d  the two conjugation directions differ (H2b is not vacuous)",
     sp.simplify(Srev - Sshift(ff)) != 0)

# ==========================================================================
print("")
print("checks / controls run : %d" % N[0])
print("failures              : %d" % len(FAILS))
for f_ in FAILS:
    print("   FAILED: %s" % f_)
print("elapsed               : %.1fs" % (time.time() - T0))
if FAILS:
    print("RESULT                : FAIL")
    sys.exit(1)
print("RESULT                : ALL CHECKS AND CONTROLS PASS")
sys.exit(0)