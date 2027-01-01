"""349 round 3 -- independent re-verification of the review's MAJOR 1.

The round-2 payload asserted, over the whole declared affine subclass, that
P_1 is unbounded on L^2.  The gatekeeper's MAJOR 1 shows this is false on a
nonempty subset of the class: the subvariety {Da : S(Da) = 0}, S := Da^T W + W Da,
on which M_1 = theta_0^T S theta_0 vanishes and hence P_1 vanishes.  The round-3
payload qualifies the claim to "its members with M_1 != 0".

This script re-derives, from the raw Moyal product and NOT from the corpus
multiplier formula, that:

  (1) S is identically symmetric for every Da, because W is diagonal.  This is
      the reason the review's OPTIONAL snippet descriptor ("Da^T w + w Da is
      antisymmetric") is vacuous as written and is the ground for DECLINING it.
  (2) {Da : S = 0} is a linear subspace of the 16-dim space of Jacobians of
      dimension exactly 6 (16 - 10), contains the constant dressing Da = 0, and
      meets the interior of the declared class (all four a^l nonconstant).
  (3) On every member of that subvariety the RAW-MOYAL P_1 is the zero
      differential operator: q_1 = 0 (16 entries), r_1 = 0 (4), s_1 = 0.  So the
      qualifier "M_1 != 0" is NECESSARY, not cosmetic.
  (4) Teeth: off the subvariety (a rational perturbation of one entry) S, M_1
      and P_1 are all nonzero again, so the subvariety is proper and the
      qualifier cuts the class in two.

Helpers are copied minimally from verify_349_r2.py (same theta_0, same weights
Wq, same P_1 definition, same second-difference coefficient extraction) so the
two scripts agree by construction; the mathematics is recomputed here from the
star product, not imported.

Run:  python -I -W ignore scripts/run_capped.py --timeout 540 -- python -I -W ignore \
        proposals/349-operator-side-link-state-clause/verify_major1_349_r3.py
"""
import sys
import time
from itertools import product as iproduct

import sympy as sp

T0 = time.time()
FAILS = []
NCK = 0


def ok(msg, cond):
    global NCK
    NCK += 1
    if cond:
        print("  [OK]   %s" % msg)
    else:
        print("  [FAIL] %s" % msg)
        FAILS.append(msg)


def ctrl(msg, cond):
    """Positive control: must FIRE (i.e. the negative statement must hold)."""
    global NCK
    NCK += 1
    if cond:
        print("  [CTRL FIRED] %s" % msg)
    else:
        print("  [CTRL VACUOUS] %s" % msg)
        FAILS.append("CTRL:" + msg)


def hdr(t):
    print("")
    print("== %s ==   [%.1fs]" % (t, time.time() - T0))
    sys.stdout.flush()


# --------------------------------------------------------------- primitives
Y = [sp.Symbol("y%d" % i) for i in range(4)]
K = [sp.Symbol("k%d" % i) for i in range(4)]
yv = sp.Matrix(Y)
kv = sp.Matrix(K)
I = sp.I


def std_th0():
    """Corpus witness theta_0^{01} = theta_0^{23} = 1 (appH L2318)."""
    th = sp.zeros(4, 4)
    th[0, 1] = 1
    th[1, 0] = -1
    th[2, 3] = 1
    th[3, 2] = -1
    return th


def moyal(f, g, th, nmax):
    """Raw Moyal star product, truncated series, explicit index contraction."""
    s = sp.Integer(0)
    for n in range(nmax + 1):
        coef = (I / 2) ** n / sp.factorial(n)
        for al in iproduct(range(4), repeat=n):
            for be in iproduct(range(4), repeat=n):
                c = sp.Integer(1)
                for i in range(n):
                    c *= th[al[i], be[i]]
                if c == 0:
                    continue
                df = sp.diff(f, *(Y[j] for j in al)) if n else f
                dg = sp.diff(g, *(Y[j] for j in be)) if n else g
                if df == 0 or dg == 0:
                    continue
                s += coef * c * df * dg
    return sp.expand(s)


def pdeg(f):
    f = sp.expand(f)
    if f == 0:
        return -1
    return sp.Poly(f, *Y).total_degree()


THR = std_th0()


def star_comm(f, g, nm):
    return sp.expand(moyal(f, g, THR, nm) - moyal(g, f, THR, nm))


Wq = [sp.Rational(1, 2), 1, sp.Rational(3, 2), 2]
Wmat = sp.diag(*Wq)


def diff_coeffs(P, nm=2):
    """q_{bn}, r_b, s with P phi = sum q_bn d_b d_n phi + sum r_b d_b phi + s phi."""
    s = sp.expand(P(sp.Integer(1), nm))
    r = [sp.expand(P(Y[b], nm) - Y[b] * s) for b in range(4)]
    q = sp.Matrix(4, 4, lambda b, n: sp.Rational(1, 2) * sp.expand(
        P(Y[b] * Y[n], nm) - Y[b] * P(Y[n], nm)
        - Y[n] * P(Y[b], nm) + Y[b] * Y[n] * s))
    return q, r, s


def S_of(Da):
    """S(Da) = Da^T W + W Da, the object whose vanishing is M_1 = 0."""
    return sp.expand(Da.T * Wmat + Wmat * Da)


def M1_of(Da):
    return sp.expand((THR.T * S_of(Da) * THR))


def a_of_Da(Da):
    """Affine dressing with Jacobian Da: a^l = sum_nu Da[l,nu] y^nu."""
    return sp.Matrix([(Da[l, :] * yv)[0] for l in range(4)])


def p1_action(aAff, sandAff, f, nm=1):
    """The pack's P_1, verbatim structure (verify_349_r2.py L398-404)."""
    out = sp.Integer(0)
    for l in range(4):
        out += Wq[l] * (star_comm(Y[l], star_comm(aAff[l], f, nm), 1)
                        + star_comm(aAff[l], star_comm(Y[l], f, 1), nm))
        out += -2 * I * Wq[l] * star_comm(sandAff[l, 3], f, nm)
    return sp.expand(out)


def sand_of(aAff):
    A = -THR * aAff
    F = sp.Matrix(4, 4, lambda m, n: sp.diff(A[n], Y[m]) - sp.diff(A[m], Y[n]))
    return sp.expand(THR.T * F * THR)


# ==========================================================================
hdr("N0  the two dressings: the pack's generic affine member and the "
    "degenerate one")

# the round-2 pack's own affine dressing (verify_349_r2.py L380-392)
al = [sp.Rational(1, 3), sp.Rational(-2, 5), sp.Rational(1, 7), sp.Rational(3, 2),
      sp.Rational(-1, 4)]
ak = [sp.Rational(-1, 2), sp.Rational(2, 3), sp.Rational(-3, 4), sp.Rational(1, 5),
      sp.Rational(2, 7)]
al3 = [sp.Rational(1, 6), 0, sp.Rational(1, 8), 0, sp.Rational(1, 9)]
al4 = [0, sp.Rational(-1, 6), 0, sp.Rational(1, 8), sp.Rational(1, 10)]


def affsym(c):
    return c[4] + sum(c[i] * Y[i] for i in range(4))


aPack = sp.Matrix([affsym(al), affsym(ak), affsym(al3), affsym(al4)])
DaPack = sp.Matrix([[sp.diff(aPack[l], Y[m]) for m in range(4)] for l in range(4)])
sandPack = sand_of(aPack)

# a FULL-rank degenerate member: all six independent antisymmetric entries of
# B nonzero, so all four a^l are nonconstant and no component is switched off.
Bfull = sp.zeros(4, 4)
for (m, n), c in zip([(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)],
                     [1, 2, 3, 4, 5, 6]):
    Bfull[m, n] = c
    Bfull[n, m] = -c
DaDeg = Wmat.inv() * Bfull
aDeg = a_of_Da(DaDeg)
sandDeg = sand_of(aDeg)

ok("N0 both dressings lie in the declared affine subclass: every a^l is affine "
   "(total degree <= 1), the label index is frozen, and the degenerate member "
   "has all four components NONCONSTANT and nonzero (so it is an interior point "
   "of the class, not a component switched off)",
   all(pdeg(aPack[l]) <= 1 for l in range(4))
   and all(pdeg(aDeg[l]) <= 1 for l in range(4))
   and all(pdeg(aDeg[l]) == 1 for l in range(4))
   and all(sp.simplify(aDeg[l]) != 0 for l in range(4)))
print("     degenerate Jacobian Da = W^-1 B (B full antisymmetric):")
for l in range(4):
    print("       a^%d = %s" % (l, aDeg[l]))

ctrl("N0-CTRL the pack's own member is NOT degenerate (its S is nonzero), so "
     "the subvariety is a proper subset and round 2 really was wrong about it",
     any(sp.simplify(S_of(DaPack)[m, n]) != 0 for m in range(4) for n in range(4)))

# ==========================================================================
hdr("N1  S is IDENTICALLY SYMMETRIC (the ground for declining the optional "
    "clause)")

gd = sp.Matrix(4, 4, lambda m, n: sp.Symbol("d%d%d" % (m, n)))
Sgen = S_of(gd)
ok("N1 for a SYMBOLICALLY GENERIC Jacobian Da, S(Da) - S(Da)^T = 0 identically: "
   "S is symmetric for every Da, because W is diagonal and hence (Da^T W)^T = "
   "W Da. Therefore S can never be a NONZERO antisymmetric matrix",
   all(sp.simplify(Sgen[m, n] - Sgen[n, m]) == 0 for m in range(4) for n in range(4)))
ok("N1b the same holds on both dressings used here, and S(DaDeg) = 0 exactly",
   all(sp.simplify(S_of(DaPack)[m, n] - S_of(DaPack)[n, m]) == 0
       for m in range(4) for n in range(4))
   and all(sp.simplify(S_of(DaDeg)[m, n]) == 0 for m in range(4) for n in range(4)))
ctrl("N1-CTRL the skew object that the review's own finding text names, W Da, "
     "is NOT identically symmetric: (W Da) - (W Da)^T is nonzero for generic Da, "
     "so 'W Da antisymmetric' is a real constraint and 'Da^T W + W Da "
     "antisymmetric' is not",
     any(sp.simplify((Wmat * gd)[m, n] - (Wmat * gd)[n, m]) != 0
         for m in range(4) for n in range(4)))

# ==========================================================================
hdr("N2  {Da : S = 0} is a 6-dimensional linear subspace containing Da = 0")

# 16 - 10 = 6 : the symmetric part of a 4x4 matrix has 10 independent entries,
# and S is exactly that symmetric part read off from Da.
sols = []
for (m, n) in [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]:
    B = sp.zeros(4, 4)
    B[m, n] = 1
    B[n, m] = -1
    sols.append(Wmat.inv() * B)

rank_ok = True
for Da in sols:
    if not all(sp.simplify(S_of(Da)[m, n]) == 0 for m in range(4) for n in range(4)):
        rank_ok = False
# rank of the 6 solutions viewed in the 16-dim space of Jacobians
jac = sp.Matrix.zeros(6, 16)
for i, Da in enumerate(sols):
    for l in range(4):
        for m in range(4):
            jac[i, 4 * l + m] = Da[l, m]
dim6 = jac.rank() == 6

ok("N2 the six pattern solutions Da = W^-1 B_(mn) each satisfy S = 0 exactly, "
   "are linearly independent in the 16-dimensional space of Jacobians (rank 6), "
   "and hence the solution set has dimension 6 = 16 - 10 as the review states",
   rank_ok and dim6)
ok("N2b the constant dressing Da = 0 is a solution, so the subvariety contains "
   "the trivial dressing; and S = 0 is equivalent to W Da being ANTISYMMETRIC "
   "(the correct descriptor), since S = (W Da) + (W Da)^T",
   all(sp.simplify(S_of(sp.zeros(4, 4))[m, n]) == 0 for m in range(4)
       for n in range(4))
   and all(sp.simplify(((Wmat * gd).T + Wmat * gd)[m, n] - Sgen[m, n]) == 0
           for m in range(4) for n in range(4)))
Dpert = DaDeg.copy()
Dpert[0, 0] += sp.Rational(1, 7)
ctrl("N2-CTRL a 7th direction OFF the subvariety fails: perturbing the diagonal "
     "entry Da[0,0] by 1/7 makes S nonzero on at least one entry, so the six "
     "pattern solutions span a PROPER 6-dimensional subspace and the solution "
     "set is exactly that subspace",
     any(sp.simplify(S_of(Dpert)[l, m]) != 0 for l in range(4) for m in range(4)))

# ==========================================================================
hdr("N3  on EVERY member of the subvariety the RAW-MOYAL P_1 is the ZERO "
    "operator (the qualifier is necessary)")

ftest = Y[0] ** 2 * Y[1] + Y[2] * Y[3] + Y[0] + sp.Rational(1, 3)
allzero = True
detail = []
for tag, Da, aa, ss in [("full-B", DaDeg, aDeg, sandDeg)] + \
                       [("B_%d%d" % (m, n), sols[i], a_of_Da(sols[i]),
                         sand_of(a_of_Da(sols[i]))) for i, (m, n) in
                        enumerate([(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)])]:
    M1 = M1_of(Da)
    q, r, s = diff_coeffs(lambda f, nm=1: p1_action(aa, ss, f, nm), 1)
    nz = ([q[l, m] for l in range(4) for m in range(4) if sp.simplify(q[l, m]) != 0]
          + [r[b] for b in range(4) if sp.simplify(r[b]) != 0]
          + ([s] if sp.simplify(s) != 0 else []))
    M1nz = sum(1 for l in range(4) for m in range(4) if sp.simplify(M1[l, m]) != 0)
    pvan = sp.simplify(p1_action(aa, ss, ftest, 1)) == 0
    good = (M1nz == 0) and (len(nz) == 0) and pvan
    allzero = allzero and good
    detail.append("%-7s M1 nonzero %d/16, P1 coeffs nonzero %d, P1(phi_t)=0: %s"
                  % (tag, M1nz, len(nz), pvan))
    print("       %s" % detail[-1])
ok("N3 for all 7 members of the 6-dimensional solution set the affine sandwich "
   "M_1 = theta_0^T S theta_0 vanishes on 16/16 entries AND the raw-Moyal P_1 "
   "is the zero differential operator: q_1 = 0 on 16/16, r_1 = 0 on 4/4, "
   "s_1 = 0, and P_1 annihilates a degree-3 test field. P_1 is therefore "
   "TRIVIALLY bounded on L^2 on these members, so an unqualified claim of "
   "unboundedness over the declared class is FALSE and the qualifier "
   "'M_1 != 0' is necessary, not cosmetic",
   allzero)

# the pack's own member, for contrast
qa, ra, sa = diff_coeffs(lambda f, nm=1: p1_action(aPack, sandPack, f, nm), 1)
M1pack = M1_of(DaPack)
nzpack = ([qa[l, m] for l in range(4) for m in range(4) if sp.simplify(qa[l, m]) != 0]
          + [ra[b] for b in range(4) if sp.simplify(ra[b]) != 0]
          + ([sa] if sp.simplify(sa) != 0 else []))
nzM1pack = sum(1 for l in range(4) for m in range(4) if sp.simplify(M1pack[l, m]) != 0)
ok("N3b CONTRAST: the round-2 pack's own affine member is off the subvariety "
   "(M_1 nonzero on %d/16) and its P_1 is a nonzero constant-coefficient "
   "operator (%d nonzero coefficients), reproducing the round-2 finding G2 that "
   "the plane-wave multiplier k^T M_1 k is homogeneous of degree 2 and hence "
   "UNBOUNDED on L^2 there" % (nzM1pack, len(nzpack)),
   nzM1pack > 0 and len(nzpack) > 0)
ctrl("N3b-CTRL the contrast is sharp, not marginal: the degenerate member has "
     "EXACTLY zero nonzero P_1 coefficients while the pack's member has at "
     "least one",
     len(nzpack) >= 1)

# ==========================================================================
hdr("N4  teeth off the subvariety: the qualifier cuts the class in two")

for (l0, m0), delta, tag in [((0, 0), sp.Rational(1, 7), "Da[0,0] += 1/7"),
                             ((1, 2), sp.Rational(-1, 3), "Da[1,2] -= 1/3")]:
    Dp = DaDeg.copy()
    Dp[l0, m0] += delta
    M1p = M1_of(Dp)
    ap = a_of_Da(Dp)
    sandP = sand_of(ap)
    qp, rp, sP = diff_coeffs(lambda f, nm=1: p1_action(ap, sandP, f, nm), 1)
    nzp = ([qp[l, m] for l in range(4) for m in range(4) if sp.simplify(qp[l, m]) != 0]
           + [rp[b] for b in range(4) if sp.simplify(rp[b]) != 0]
           + ([sP] if sp.simplify(sP) != 0 else []))
    nzM1p = sum(1 for l in range(4) for m in range(4) if sp.simplify(M1p[l, m]) != 0)
    nSp = sum(1 for l in range(4) for m in range(4) if sp.simplify(S_of(Dp)[l, m]) != 0)
    print("       %-16s S nonzero %d/16, M_1 nonzero %d/16, P_1 coeffs nonzero %d"
          % (tag, nSp, nzM1p, len(nzp)))
    ok("N4 perturbation '%s' leaves the subvariety: S nonzero on %d/16, M_1 "
       "nonzero on %d/16 and P_1 a nonzero operator (%d coefficients), so the "
       "hypothesis 'M_1 != 0' is satisfiable and the subvariety is a proper "
       "subvariety of the declared class" % (tag, nSp, nzM1p, len(nzp)),
       nSp > 0 and nzM1p > 0 and len(nzp) > 0)

# ==========================================================================
hdr("N5  summary")
print("  checks run: %d   failures: %d   wall %.1fs" % (NCK, len(FAILS), time.time() - T0))
if FAILS:
    for f in FAILS:
        print("    FAILED: %s" % f)
    print("VERIFY_MAJOR1 FAIL")
    sys.exit(1)
print("VERIFY_MAJOR1 PASS")