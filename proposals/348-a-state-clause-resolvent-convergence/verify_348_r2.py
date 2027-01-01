# verify_348_r2.py  -- proposal 348 round 2 (revision of review-r1)
#
# Run:   PYTHONIOENCODING=utf-8 python -I proposals/348-a-state-clause-resolvent-convergence/verify_348_r2.py
# Exit 0 iff every check passes.  Every group carries injected positive controls
# that must FIRE; a control that does not fire is itself a failure.
#
# WHAT THIS PACK IS.  Round 1 (verify_348_r1.py, 77 checks) established the
# within-class derivation and is RE-RUN UNCHANGED beside this file; it pins the
# live appH PRE bytes (its group D), which this package does not modify.  This
# pack adds exactly the two things review-r1 named:
#
#   GROUP E -- the DEGREE AUDIT correcting the round-1 beyond-class descriptors
#              (review-r1 MAJOR, L31).  Re-derived from the recorded definitions
#              at appH L4184-4188 and the RAW Moyal series, on a NEW quadratic
#              witness and a SECOND theta_0, independently of the round-1
#              witness.  Result, for quadratic dressing a:
#                z^{lk} = (theta_0 partial a^k)^l                     degree 1 in y
#                sandwich (theta_0^T F theta_0)^{lk} = z^{lk}-z^{kl}  degree 1
#                [a^l,a^k]_star = i theta_0^{mn} da^l_m da^k_n        degree 2
#                c^{lk} = i eps (z^{lk}-z^{kl}) + eps^2 [a^l,a^k]_star
#                                                                       degree 2
#              so the round-1 words "degree one" (for c^{lk}) and "linear" (for
#              [a^l,a^k]_star) were WRONG, while "the sandwich is linear" was
#              right.  The class boundary is re-derived too: inside a commutator
#              the even-order Moyal terms cancel by relabelling and the odd ones
#              double, so the identity holds exactly for quadratic a (n=2 term
#              cancels, n>=3 dies) and fails for cubic a (the n=3 term survives).
#
#   GROUP F -- the divergent-but-nonsingular regime (review-r1 MINOR, L35,
#              "coverage gap, no action required"), now witnessed: det(1+eps Da)
#              != 0 (congruence nonsingular, the resolvent 1/Pi_X finite) while
#              eps exceeds the root modulus, so the resolvent SERIES in eps
#              diverges.  Two witnesses: an exact rational one and the shift
#              family at the review's off-default values t=0.2, eps=6.0.
#
# Corpus lines consumed (appH sha1 79bc5d0cf2ea6bca1fd31d72d9a06948a73df4f3,
# 1866556 B, 11682 CRLF -- re-pinned by E0 below and by group D of the r1 pack):
#   L4184-4188  c^{lk} = i eps (z^{lk}-z^{kl}) + eps^2 [a^l,a^k]_star,
#               z^{lk} = (theta_0 da^k)^l
#   L4189-4194  sandwich z^{lk}-z^{kl} = (theta_0^T F theta_0)^{lk}
#   L2307       shift formulas e^{ia.y} star f = e^{ia.y} f(y+theta_0 a/2),
#               f star e^{ia.y} = e^{ia.y} f(y-theta_0 a/2)
#   L2318       witness convention theta_0^{01} = theta_0^{23} = 1
#
# Evidence classes: EXACT (symbolic/rational, no tolerance) for group E and the
# exact core of F; NUM (stated tolerance and grid) for the F grid estimates.

import hashlib
import os
import sys
import time
from itertools import product as iproduct

import numpy as np
import sympy as sp

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
I = sp.I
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


# ---------------------------------------------------------------- helpers
Y = [sp.Symbol("y%d" % i) for i in range(4)]
K = [sp.Symbol("k%d" % i) for i in range(4)]
EPS = sp.Symbol("eps")


def std_th0():
    """Corpus witness theta_0^{01} = theta_0^{23} = 1 (appH L2318)."""
    th = sp.zeros(4, 4)
    th[0, 1] = 1
    th[1, 0] = -1
    th[2, 3] = 1
    th[3, 2] = -1
    return th


def alt_th0():
    """Second symplectic witness theta^{02} = theta^{13} = 1."""
    th = sp.zeros(4, 4)
    th[0, 2] = 1
    th[2, 0] = -1
    th[1, 3] = 1
    th[3, 1] = -1
    return th


def sym_th0():
    """Generic antisymmetric theta_0 (six independent symbols)."""
    th = sp.zeros(4, 4)
    for a in range(4):
        for b in range(a + 1, 4):
            s = sp.Symbol("th%d%d" % (a, b))
            th[a, b] = s
            th[b, a] = -s
    return th


def moyal(f, g, th, nmax):
    """(f star g) from the raw Moyal series truncated at order nmax:
         f star g = sum_n (i/2)^n/n! th^{a1 b1}...th^{an bn}
                    (d_a1...d_an f)(d_b1...d_bn g).
    Index pairs whose theta contraction vanishes are skipped exactly (their
    coefficient is zero), which is what makes the cubic witnesses cheap."""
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


def moyal_order(f, g, th, n):
    """The single order-n term of the raw Moyal series."""
    s = sp.Integer(0)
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
            s += c * df * dg
    return sp.expand((I / 2) ** n / sp.factorial(n) * s)


def poisson(f, g, th):
    return sp.I * sum(th[m, n] * sp.diff(f, Y[m]) * sp.diff(g, Y[n])
                      for m in range(4) for n in range(4))


def matz(M):
    return all(sp.simplify(M[i, j]) == 0
               for i in range(M.rows) for j in range(M.cols))


def tdeg(e):
    """Total polynomial degree in y; -1 for the zero polynomial."""
    e = sp.expand(e)
    if e == 0:
        return -1
    return int(sp.Poly(e, *Y).total_degree())


def tdegmat(M):
    """List of lists of total y-degrees."""
    return [[tdeg(M[i, j]) for j in range(M.cols)] for i in range(M.rows)]


def degset(M):
    return sorted({tdeg(M[i, j]) for i in range(M.rows) for j in range(M.cols)})


def homog(e, d):
    """The degree-d homogeneous part of e as a polynomial in y: the sum of
    coeff(m) * m(y) over the monomials m of total degree d (the coefficients
    alone are NOT the term)."""
    p = sp.Poly(sp.expand(e), *Y)
    return sp.expand(sum(c * sp.prod([Y[i] ** m[i] for i in range(4)])
                         for c, m in zip(p.coeffs(), p.monoms()) if sum(m) == d))


def plane(k):
    return sp.exp(I * sum(kk * yy for kk, yy in zip(k, Y)))


def aff(coeffs):
    return coeffs[4] + sum(coeffs[i] * Y[i] for i in range(4))


# ---------------------------------------------------------------- E0: pin
hdr("E0  corpus pin (the live appH bytes this audit reads)")
appH = open(os.path.join(ROOT, "chapters", "appH-microscopic-proofs.tex"), "rb").read()
sha = hashlib.sha1(appH).hexdigest()
ok("E0a appH sha1 79bc5d0c... (%d B, %d CRLF) -- unchanged by this package"
   % (len(appH), appH.count(b"\r\n")),
   sha == "79bc5d0cf2ea6bca1fd31d72d9a06948a73df4f3" and len(appH) == 1866556
   and appH.count(b"\r\n") == 11682, "sha1 %s" % sha)
CITES = [(b"c^{lk}=\\mathrm i\\epsilon\\,(z^{lk}-z^{kl})+\\epsilon^2[a^l,a^k]_\\star", "L4185 c^{lk}"),
         (b"z^{lk}-z^{kl}=(\\theta_0^{T}F\\theta_0)^{lk}", "L4191 sandwich"),
         (b"z^{lk}=(\\theta_0\\partial a^k)^l", "L4187 z^{lk}"),
         (b"e^{\\mathrm ia\\cdot y}\\star f=e^{\\mathrm ia\\cdot y}f(y+\\tfrac12\\theta_0a)", "L2307 shift"),
         (b"\\theta_0^{01}=\\theta_0^{23}=1", "L2318 witness convention")]
for c, tag in CITES:
    ok("E0b cited string present (%s)" % tag, appH.count(c) >= 1, "NOT FOUND %r" % c[:40])
ctrl("E0c a perturbed citation is NOT found (the string search has teeth)",
     appH.count(b"c^{lk}=\\mathrm i\\epsilon\\,(z^{lk}-z^{kl})+\\epsilon^3[a^l,a^k]_\\star") == 0)

# ---------------------------------------------------------------- E1: machinery
hdr("E1  Moyal machinery validated against the recorded shift formulas (EXACT)")
th_g = sym_th0()
gaff = aff([sp.Rational(1, 3), sp.Rational(-2, 5), sp.Rational(1, 7), sp.Rational(-1, 2),
            sp.Rational(3, 4)])
kc = [sp.Rational(1, 5), sp.Rational(-1, 3), sp.Rational(2, 7), sp.Rational(1, 2)]
pw = plane(kc)
# the shift uses the SAME numeric k as the plane wave (a symbolic k here would
# not be a check of anything)
shift_minus = {Y[i]: Y[i] - sum(th_g[i, j] * kc[j] for j in range(4)) / 2 for i in range(4)}
shift_plus = {Y[i]: Y[i] + sum(th_g[i, j] * kc[j] for j in range(4)) / 2 for i in range(4)}
ok("E1a f star e^{ik.y} = e^{ik.y} f(y - theta_0 k/2), affine f (appH L2307)",
   sp.simplify(moyal(gaff, pw, th_g, 2) - pw * gaff.subs(shift_minus)) == 0)
ok("E1b e^{ik.y} star f = e^{ik.y} f(y + theta_0 k/2), affine f (appH L2307)",
   sp.simplify(moyal(pw, gaff, th_g, 2) - pw * gaff.subs(shift_plus)) == 0)
ctrl("E1c the opposite shift sign fails E1a (the validation is not vacuous)",
   sp.simplify(moyal(gaff, pw, th_g, 2) - pw * gaff.subs(shift_plus)) != 0)
lin = Y[0] + sp.Rational(1, 2) * Y[2]
cub = Y[0] ** 3 + Y[1] * Y[2] ** 2
ok("E1d [linear, cubic]_star = i theta_0^{mn} d_m(linear) d_n(cubic), exact "
   "(the order-n>=2 terms of the commutator cancel or die)",
   sp.simplify(moyal(lin, cub, th_g, 3) - moyal(cub, lin, th_g, 3) - poisson(lin, cub, th_g)) == 0)
ctrl("E1e [quadratic, quadratic]_star is NOT the Poisson bracket in general "
     "(the relabelling cancellation is a property of the commutator, not of "
     "every product)",
     sp.simplify(moyal(Y[0] ** 2, Y[1] ** 2, th_g, 2) - poisson(Y[0] ** 2, Y[1] ** 2, th_g)) != 0)

# ---------------------------------------------------------------- E2: witnesses
hdr("E2  the recorded sandwich identity on a NEW quadratic dressing (EXACT)")


def rat(i, j, salt):
    """Deterministic rational; no randomness, no seed, no imports."""
    v = ((i * 7 + j * 13 + salt * 29) % 25) - 12
    d = ((i * 3 + j * 5 + salt * 11) % 7) + 1
    return sp.Rational(v, d)


def Cmat(l):
    """Symmetric rational 4x4 matrix (entries symmetrised in the indices)."""
    return sp.Matrix(4, 4, lambda m, n: (rat(m, n, l) + rat(n, m, l)) / 2)


Cls = [Cmat(l) for l in range(4)]
yvec = sp.Matrix(Y)
aq = sp.Matrix([sp.Rational(1, 2) * (yvec.T * Cls[l] * yvec)[0] for l in range(4)])
DaT = sp.Matrix(4, 4, lambda l, mu: sp.diff(aq[l], Y[mu]))      # DaT[l][mu] = d_mu a^l
print("  quadratic witness: a^l = (1/2) y^T C^l y, C^l symmetric rational")
print("  degrees of the a^l: %s" % [tdeg(aq[l]) for l in range(4)])

th = std_th0()
for tname, thx in (("std theta_0^{01}=theta_0^{23}=1", std_th0()),
                   ("alt theta_0^{02}=theta_0^{13}=1", alt_th0())):
    Ax = -thx * aq                                  # a = theta_0 A, theta_0^{-1} = -theta_0
    Fx = sp.Matrix(4, 4, lambda m, n: sp.diff(Ax[n], Y[m]) - sp.diff(Ax[m], Y[n]))
    sandx = sp.expand(thx.T * Fx * thx)              # (theta_0^T F theta_0)^{lk}
    Zx = sp.expand(thx * DaT.T)                      # z^{lk} = theta_0^{l mu} d_mu a^k
    ok("E2a recorded sandwich identity z^{lk}-z^{kl} = (theta_0^T F theta_0)^{lk} (%s)"
       % tname, matz(sp.expand(Zx - Zx.T) - sandx))
    # teeth: a transposed sandwich is NOT a control here -- theta_0^T = -theta_0
    # for an antisymmetric theta_0, so (theta_0 F theta_0^T) = -(theta_0^T F
    # theta_0) and the E2c sign flip already covers that direction.  The live
    # control is a WRONG OBJECT: F built from a instead of from A = -theta_0 a.
    Fa = sp.Matrix(4, 4, lambda m, n: sp.diff(aq[n], Y[m]) - sp.diff(aq[m], Y[n]))
    ctrl("E2b a wrong object (F built from a instead of A = -theta_0 a) fails E2a (%s)"
         % tname, not matz(sp.expand(thx.T * Fa * thx - (Zx - Zx.T))))
    # NB (Da theta_0)^{lk} = -(theta_0 Da^T)^{kl} is NOT a wrong object: it
    # reproduces the sandwich exactly.  The live wrong-slot control interchanges
    # the DERIVATIVE slot instead: (Da^T theta_0)^{lk} = d_l a^mu theta_0^{mu k}.
    Zbad = sp.expand(DaT.T * thx)
    ctrl("E2b2 the wrong derivative slot in z (Da^T theta_0) fails E2a (%s)"
         % tname, not matz(sp.expand(Zbad - Zbad.T - sandx)))
    ctrl("E2c an F-sign flip fails E2a (%s)" % tname,
         not matz(sp.expand(-(thx.T * Fx * thx)) - (Zx - Zx.T)))

Ax = -th * aq
Fx = sp.Matrix(4, 4, lambda m, n: sp.diff(Ax[n], Y[m]) - sp.diff(Ax[m], Y[n]))
sand = sp.expand(th.T * Fx * th)
Z = sp.expand(th * DaT.T)
aa_form = sp.Matrix(4, 4, lambda l, k: poisson(aq[l], aq[k], th))
aa_raw2 = sp.Matrix([[sp.expand(moyal(aq[l], aq[k], th, 2) - moyal(aq[k], aq[l], th, 2))
                      for k in range(4)] for l in range(4)])
aa_raw4 = sp.Matrix([[sp.expand(moyal(aq[l], aq[k], th, 4) - moyal(aq[k], aq[l], th, 4))
                      for k in range(4)] for l in range(4)])
ok("E2d [a^l,a^k]_star = i theta_0^{mn} da^l_m da^k_n EXACT for the quadratic "
   "witness: the raw series at nmax=2 and at nmax=4 agree with the closed form",
   matz(aa_raw2 - aa_form) and matz(aa_raw4 - aa_form))

# ---------------------------------------------------------------- E3: degrees
hdr("E3  the degree audit (EXACT): sandwich 1, [a,a]_star 2, c^{lk} 2")
d_z, d_sand, d_aa = tdegmat(Z), tdegmat(sp.expand(Z - Z.T)), tdegmat(aa_form)
ok("E3a z^{lk} = (theta_0 partial a^k)^l has total degree %s in y (max %d)"
   % (degset(Z), max(max(r) for r in d_z)), max(max(r) for r in d_z) == 1)
ok("E3b sandwich (theta_0^T F theta_0)^{lk} = z^{lk}-z^{kl} has max degree %d "
   "-- LINEAR, the round-1 half that was right" % max(max(r) for r in d_sand),
   max(max(r) for r in d_sand) == 1)
ok("E3c [a^l,a^k]_star = i theta_0^{mn} da^l_m da^k_n has max degree %d -- "
   "QUADRATIC, the round-1 word 'linear' was wrong" % max(max(r) for r in d_aa),
   max(max(r) for r in d_aa) == 2)
ctrl("E3d the degree test has teeth: 2 for a quadratic input, 1 for a linear one, "
     "0 for a nonzero constant, -1 for zero",
     tdeg(Y[0] * Y[1]) == 2 and tdeg(Y[0] + Y[1]) == 1
     and tdeg(sp.Rational(3, 7)) == 0 and tdeg(0) == -1)

c_mat = sp.Matrix(4, 4, lambda l, k: sp.I * EPS * (Z[l, k] - Z[k, l]) + EPS ** 2 * aa_form[l, k])
d_c = tdegmat(c_mat)
G = sp.expand(DaT * th * DaT.T)                       # G^{lk} = theta_0^{mn} d_m a^l d_n a^k
hp = sp.Matrix(4, 4, lambda l, k: homog(c_mat[l, k], 2))
ok("E3e c^{lk} = i eps (z^{lk}-z^{kl}) + eps^2 [a^l,a^k]_star has max total degree %d "
   "in y -- DEGREE TWO, the round-1 words 'degree one' were wrong"
   % max(max(r) for r in d_c), max(max(r) for r in d_c) == 2)
ok("E3f the degree-2 part of c^{lk} is exactly eps^2 i (Da theta_0 Da^T)^{lk} and is "
   "NONZERO on the checked family",
   matz(hp - EPS ** 2 * sp.I * G)
   and any(sp.simplify(hp[l, k]) != 0 for l in range(4) for k in range(4)))
ctrl("E3g the round-1 descriptor is falsified, not merely imprecise: no degree-one "
     "polynomial has this nonzero degree-2 part",
     any(tdeg(hp[l, k]) == 2 for l in range(4) for k in range(4)))

y0 = sp.zeros(4, 1)
y1 = sp.Matrix([sp.Rational(1, 2), sp.Rational(-1, 3), sp.Rational(2, 5), sp.Rational(-1, 7)])


def at(exprs, pt):
    return [sp.simplify(e.subs({Y[i]: pt[i] for i in range(4)})) for e in exprs]


cflat = [c_mat[l, k] for l in range(4) for k in range(4)]
c0, c1 = at(cflat, y0), at(cflat, y1)
ndiff = sum(1 for j in range(16) if c0[j] != c1[j])
ok("E3h c^{lk} (eps = 1) nonconstant on the checked family: %d/16 entries differ "
   "at two rational points" % ndiff, ndiff > 0)

affc = [sp.Rational(1, 3), sp.Rational(-2, 5), sp.Rational(1, 7), sp.Rational(3, 2), sp.Rational(-1, 4)]
affk = [sp.Rational(-1, 2), sp.Rational(2, 3), sp.Rational(-3, 4), sp.Rational(1, 5), sp.Rational(2, 7)]
aAff = sp.Matrix([aff(affc), aff(affk),
                  aff([sp.Rational(1, 6), 0, sp.Rational(1, 8), 0, sp.Rational(1, 9)]),
                  aff([0, sp.Rational(-1, 6), 0, sp.Rational(1, 8), sp.Rational(1, 10)])])
AAff = -th * aAff
FAff = sp.Matrix(4, 4, lambda m, n: sp.diff(AAff[n], Y[m]) - sp.diff(AAff[m], Y[n]))
sandAff = sp.expand(th.T * FAff * th)
aaAff = sp.Matrix([[poisson(aAff[l], aAff[k], th) for k in range(4)] for l in range(4)])
ok("E3i affine control: sandwich constant (degrees %s) and [a,a]_star constant "
   "(degrees %s), so c^{lk} is constant and the c-term of P_1 vanishes"
   % (degset(sandAff), degset(aaAff)),
   max(max(r) for r in tdegmat(sandAff)) == 0 and max(max(r) for r in tdegmat(aaAff)) == 0)
fAff = [sandAff[l, k] for l in range(4) for k in range(4)] + \
       [aaAff[l, k] for l in range(4) for k in range(4)]
g0, g1 = at(fAff, y0), at(fAff, y1)
ctrl("E3j the two-point constancy test is not vacuous: the affine dressing returns "
     "ZERO difference on all 32 entries", all(g0[j] == g1[j] for j in range(32)))
ok("E3k [constant, cubic]_star = 0 (constants central: the mechanism by which the "
   "c-term of P_1 vanishes inside the class)",
   sp.simplify(moyal(sp.Rational(3, 7), cub, th, 3) - moyal(cub, sp.Rational(3, 7), th, 3)) == 0)

# ---------------------------------------------------------------- E4: boundary
hdr("E4  class boundary: even Moyal orders cancel in a commutator, odd double (EXACT)")
cq = Y[0] ** 3 + sp.Rational(1, 2) * Y[1] ** 2 * Y[2] + sp.Rational(1, 3) * Y[3] ** 3
cq2 = Y[1] ** 3 - sp.Rational(1, 4) * Y[0] * Y[2] ** 2 + Y[3] * Y[0] ** 2
for tname, thx in (("std", std_th0()), ("alt", alt_th0())):
    t1q = sp.expand(moyal_order(cq, cq2, thx, 1) - moyal_order(cq2, cq, thx, 1))
    t2q = sp.expand(moyal_order(cq, cq2, thx, 2) - moyal_order(cq2, cq, thx, 2))
    t3q = sp.expand(moyal_order(cq, cq2, thx, 3) - moyal_order(cq2, cq, thx, 3))
    ok("E4a the n=2 commutator term vanishes by relabelling for CUBIC a (%s)" % tname,
       t2q == 0)
    ok("E4b the n=3 commutator term is NONZERO for cubic a (%s): the identity "
       "[a,a]_star = i theta_0 da da FAILS at cubic degree" % tname, t3q != 0)
    ctrl("E4c the n=3 term is not an artifact: it vanishes identically for "
         "QUADRATIC a (%s)" % tname,
         moyal_order(Y[0] ** 2, Y[1] ** 2, thx, 3) == 0)
    raw = sp.expand(moyal(cq, cq2, thx, 3) - moyal(cq2, cq, thx, 3))
    ok("E4d raw cubic bracket (nmax=3) = n=1 term + n=3 term and differs from the "
       "Poisson form (%s)" % tname,
       sp.simplify(raw - (t1q + t3q)) == 0 and sp.simplify(raw - t1q) != 0)
    ctrl("E4e teeth: an nmax=2 truncation of the CUBIC bracket misses the n=3 term "
         "(%s)" % tname,
     sp.simplify((moyal(cq, cq2, thx, 2) - moyal(cq2, cq, thx, 2)) - raw) != 0)

# ---------------------------------------------------------------- F1
hdr("F1  divergent-but-nonsingular, exact witness (Da = -diag(1,0,0,0), eps = 6)")
Dar3 = sp.diag(-1, 0, 0, 0)
Wr3 = sp.eye(4)
Kw3 = sp.expand(th.T * Wr3 * th)
M1_3 = sp.expand(th.T * (Dar3.T * Wr3 + Wr3 * Dar3) * th)
M2_3 = sp.expand((Dar3 * th).T * Wr3 * (Dar3 * th))
e1 = sp.Matrix([0, 1, 0, 0])       # e_1 = the first basis vector, 1-based naming
                                    # (the round-1 W3 convention, verify_348_r1 L681)
L3 = sp.simplify((e1.T * Kw3 * e1)[0])
p1_3 = sp.simplify((e1.T * M1_3 * e1)[0])
p2_3 = sp.simplify((e1.T * M2_3 * e1)[0])
det3 = sp.simplify(sp.det(sp.eye(4) + EPS * Dar3))
Pi3 = sp.expand(L3 + EPS * p1_3 + EPS ** 2 * p2_3)
ok("F1a exact data at k = e_1: L = %s, pi_1 = %s, pi_2 = %s" % (L3, p1_3, p2_3),
   L3 == 1 and p1_3 == -2 and p2_3 == 1)
ok("F1b det(1+eps Da) = %s; at eps = 6 it is %s != 0, so the congruence is "
   "NONSINGULAR" % (det3, det3.subs(EPS, 6)), det3 == 1 - EPS and det3.subs(EPS, 6) == -5)
ok("F1c Pi_X(e_1; eps) = (1-eps)^2, so at eps = 6 it is %s and the resolvent "
   "1/Pi_X = %s is FINITE" % (Pi3.subs(EPS, 6), sp.simplify(1 / Pi3.subs(EPS, 6))),
   sp.expand(Pi3 - (1 - EPS) ** 2) == 0 and Pi3.subs(EPS, 6) == 25)
tc = [sp.expand((1 / Pi3).series(EPS, 0, 7).removeO()).coeff(EPS, n) for n in range(6)]
ok("F1d the recursion coefficients are q_n = n+1 (Taylor of 1/(1-eps)^2): %s, so the "
   "series terms eps^n q_n at eps=6 are %s -- increasing without bound, the SERIES "
   "DIVERGES while the resolvent is finite"
   % (tc[:4], [6 ** n * (n + 1) for n in range(4)]),
   tc == [n + 1 for n in range(6)])
ctrl("F1e teeth: at eps = 1 the SAME witness is SINGULAR (det = 0, Pi_X = 0), so "
     "divergence and singularity are distinct failure modes",
     det3.subs(EPS, 1) == 0 and Pi3.subs(EPS, 1) == 0)

# ---------------------------------------------------------------- F2
hdr("F2  divergent-but-nonsingular, shift family at the review's off-default values")
S4s = sp.Matrix([[1 if (i + 1) % 4 == j else 0 for j in range(4)] for i in range(4)])
S4 = np.array(S4s.evalf(), dtype=float)
thf = np.array(std_th0().evalf(), dtype=float)
Wf = np.eye(4)
t, eps6 = 0.2, 6.0
Daf = t * S4
det6 = sp.simplify(sp.det(sp.eye(4) + sp.Rational(6, 5) * S4s))
ok("F2a det(1+eps Da) at t=0.2, eps=6 is %s = %.4f != 0: congruence NONSINGULAR "
   "(closed form 1-(eps t)^4 = 1-(6/5)^4 = -671/625)" % (det6, float(det6)),
   det6 == sp.Rational(-671, 625))


def crit_mats(Df):
    M1 = thf.T @ (Df.T @ Wf + Wf @ Df) @ thf
    M2 = (Df @ thf).T @ Wf @ (Df @ thf)
    K0 = thf.T @ Wf @ thf
    return (M1 + M1.T) / 2, (M2 + M2.T) / 2, (K0 + K0.T) / 2


M1f, M2f, Kf = crit_mats(Daf)
rng = np.random.default_rng(3482)
grid = rng.standard_normal((4000, 4))
grid /= np.linalg.norm(grid, axis=1, keepdims=True)
L = np.einsum("ij,jk,ik->i", grid, Kf, grid)
p1 = np.einsum("ij,jk,ik->i", grid, M1f, grid)
p2 = np.einsum("ij,jk,ik->i", grid, M2f, grid)
roots = []
for i in range(len(grid)):
    if abs(p2[i]) < 1e-14:
        continue
    disc = p1[i] ** 2 - 4 * p2[i] * L[i]
    if disc >= 0:
        r1 = (-p1[i] + np.sqrt(disc)) / (2 * p2[i])
        r2 = (-p1[i] - np.sqrt(disc)) / (2 * p2[i])
        roots += [abs(r1), abs(r2)]
    else:
        roots.append(np.sqrt(L[i] / p2[i]))
rstar = float(min(roots))
ok("F2b sharp radius r* = %.4f (= 1/t = %.4f) < eps = %.1f: the SERIES diverges "
   "although the congruence is nonsingular" % (rstar, 1 / t, eps6),
   abs(rstar - 1 / t) < 0.05 and eps6 > rstar)
ok("F2c pi_2(nu) = t^2 = %.4f constant on the sphere (M_2 = t^2 theta_0^T theta_0 "
   "= t^2 for the orthogonal cyclic shift)" % float(np.max(np.abs(p2))),
   np.max(np.abs(p2 - t ** 2 * np.ones_like(p2))) < 1e-12)


def root_rate(Df, eps_, nmax=24):
    """Root-test diagnostic of the recorded recursion at the given eps:
    rho = eps * max_grid |q_nmax|^(1/nmax), an estimate of eps/r(nu)."""
    a1, a2, K0 = crit_mats(Df)
    L_ = np.einsum("ij,jk,ik->i", grid, K0, grid)
    q1 = np.einsum("ij,jk,ik->i", grid, a1, grid)
    q2 = np.einsum("ij,jk,ik->i", grid, a2, grid)
    qs = [np.ones_like(L_) / L_]
    for n in range(1, nmax + 1):
        prev2 = qs[n - 2] if n >= 2 else 0.0
        qs.append(-(q1 * qs[n - 1] + q2 * prev2) / L_)
    return float(eps_ * np.max(np.abs(qs[nmax]) ** (1.0 / nmax))), \
        float(np.max(np.abs(eps_ ** nmax * qs[nmax])))


rate6, term6 = root_rate(Daf, eps6)
ok("F2d root-test rate at eps=6: eps*|q_24|^(1/24) sup = %.4f > 1, max term %.3e "
   "-- DIVERGENT" % (rate6, term6), rate6 > 1.0)
rate3, term3 = root_rate(Daf, 0.3)
ok("F2e control on the SAME family at eps=0.3 (round-1 W1): rate %.4f < 1, max term "
   "%.2e -- convergent, so the divergence at eps=6 is not a grid artifact"
   % (rate3, term3), rate3 < 1.0)
ctrl("F2f teeth: the Neumann-style bound at eps=6 is >= 1 (the criterion checker is "
     "not vacuously True)", float(np.max(np.abs(p1))) * eps6 + float(np.max(np.abs(p2)))
     * eps6 ** 2 >= 1.0)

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