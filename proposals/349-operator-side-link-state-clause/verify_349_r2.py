# verify_349_r2.py  -- proposal 349 round 2
# "The operator-side link in the state clause: the concentration step derived,
#  the obstruction relocated to P_0^{-1}P_1, and the relative-bound route blocked"
#
# Run:   python -I proposals/349-operator-side-link-state-clause/verify_349_r2.py
# Exit 0 iff every check passes.  Every group carries injected positive
# controls that must FIRE; a control that does not fire is itself a failure.
#
# CLASS (stated once, used throughout).  Constant-theta_0 Darboux class,
# Euclidean section, one-particle space L^2(R^4, dy), plane waves e^{ik.y},
# weights w = diag(w_0..w_3) positive, xi = 1, a QUADRATIC dressing
# a^l = (1/2) y^T C^l y with C^l symmetric rational, A = theta_0^{-1} a,
# F = dA, sandwich (theta_0^T F theta_0)^{lk}.  P_0 = sum_l w_l ad^2_{y^l},
# P_1, P_2 exactly as recorded at appH L4196-4206.  SCALAR REDUCTION, stated
# as round-2 MAJOR 1 requires: appH L4199-4201 records the LABEL-INDEXED
# operators, in which the c-term -2i sum_l w_l [(theta_0^T F theta_0)^{lk},
# phi_l]_star couples phi_l to the label k, so the index does NOT drop out
# of the recorded operator.  The reduction used here -- freeze the label
# index at k = 3 and use one scalar field in both slots -- is therefore a
# HYPOTHESIS OF THIS PARAGRAPH, recorded in no integrated text.  It is
# precedented in proposal 348 groups C2/C4 and in verify_348_r1.py L854, and
# group N0 below pins that the corpus record really is label-indexed.
#
# Round-2 additions (group N): N0 the label-indexed corpus record; N1 the
# vanishing-integral step that makes the L^2 clause exact rather than formal
# (N1a P_1, N1b D_v, N1b2 D_v^{(2)}, N1c a three-resolution grid witness
# that discriminates the zero-mode hypothesis); N2 the integrability
# exponent; N3 why P_0^{-1} alone still needs the zero-mode hypothesis while
# P_0^{-1}P_1 does not; N4 the affine-subclass control for Q_vv and
# D_v^{(2)} that MINOR 6 asked for.
#
# Zero-mode hypothesis S_0 (the corpus's own, appH L4436-4437 "Schwartz
# symbols whose Fourier transform vanishes at the origin"): every statement
# about P_0^{-1}P_1 and about P_0^{-1}(eps P_1 + eps^2 P_2) is made on
# S_0 = {phi Schwartz : dhat phi(0) = 0}, on which 1/L is square-integrable
# against dhat phi because L(k) >= lambda_min(K_w)|k|^2.
#
# Corpus lines consumed (appH sha1 dcab5d3544d8f5c7686ae089a3576b635382bc44,
# 1874194 B, 11808 CRLF; verified by group H):
#   L2290       ad-truncation: ad^X_mu f = i theta_0^{ab} d_a sigma^mu d_b f
#               exactly for sigma^mu of degree at most 2
#   L4196-4206  P_X = P_0 + eps P_1 + eps^2 P_2, P_0 = sum_l w_l ad^2_{y^l},
#               and the recorded P_1, P_2
#   L4211-4214  ad_{y^l} e^{ik.y} = p_l e^{ik.y}, p = -theta_0 k,
#               L(k) = k^T K_w k, K_w = theta_0^T w theta_0
#   L4394       M_1 = theta_0^T (Da^T w + w Da) theta_0
#   L4398-4399  affine subclass: P_1 acts on a plane wave as
#               2(theta_0 k)^T w Da theta_0 k
#   L4432       affine subclass: eps S_1 + eps^2 S_2 < lambda_min(K_w)
#   L4436-4437  the zero-mode hypothesis S_0
#   L4453-4475  the round-2 obstruction paragraph (the target of this pack)
#
# Evidence classes:
#   EXACT  - symbolic/rational identity, no tolerance.  Load-bearing.
#   NUM    - grid/FFT witness with stated tolerance.  Witnesses only.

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


def _isbool(cond):
    """A condition must be a real bool.  A truthy non-bool (a tuple,
    a list, an ndarray) would pass a check vacuously: that is how the
    first insertion of F5 in this file reported PASS without ever
    evaluating its condition."""
    return isinstance(cond, (bool, np.bool_))


def ok(name, cond, detail=""):
    assert _isbool(cond), (
        "ok() condition is %s, not a bool: %s"
        % (type(cond).__name__, str(name)[:60]))
    N[0] += 1
    if cond:
        print("  [PASS] %s" % name)
    else:
        print("  [FAIL] %s   %s" % (name, detail))
        FAILS.append(name)


def ctrl(name, fired, detail=""):
    """Injected positive control: `fired` must be True, else this is a failure."""
    assert _isbool(fired), (
        "ctrl() condition is %s, not a bool: %s"
        % (type(fired).__name__, str(name)[:60]))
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
yv = sp.Matrix(Y)
kv = sp.Matrix(K)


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
    """Total degree in y; -1 for the zero polynomial."""
    f = sp.expand(f)
    if f == 0:
        return -1
    return sp.Poly(f, *Y).total_degree()


def diff_apply(q, r, s, f):
    """(sum_bn q_bn d_b d_n + sum_b r_b d_b + s) f."""
    out = s * f
    for b in range(4):
        out += r[b] * sp.diff(f, Y[b])
    for b in range(4):
        for n in range(4):
            out += q[b][n] * sp.diff(f, Y[b], Y[n])
    return sp.expand(out)


def dv_coeffs(q, r, v):
    """D_v = sum_bn (v.grad q_bn) d_b d_n + sum_b (v.grad r_b) d_b (constant)."""
    gq = [[sp.expand(sum(sp.diff(q[b][n], Y[mu]) * v[mu] for mu in range(4)))
           for n in range(4)] for b in range(4)]
    gr = [sp.expand(sum(sp.diff(r[b], Y[mu]) * v[mu] for mu in range(4))) for b in range(4)]
    return gq, gr


def dv_apply(gq, gr, f):
    out = sum(gr[b] * sp.diff(f, Y[b]) for b in range(4))
    for b in range(4):
        for n in range(4):
            out += gq[b][n] * sp.diff(f, Y[b], Y[n])
    return sp.expand(out)


def shift(f, v, t):
    return sp.expand(f.subs({Y[i]: Y[i] - t * v[i] for i in range(4)}))


THR = std_th0()


def star_comm(f, g, nm):
    return sp.expand(moyal(f, g, THR, nm) - moyal(g, f, THR, nm))


# ==========================================================================
# GROUP A -- the witness and the Moyal truncation (EXACT)
# ==========================================================================
hdr("A  Moyal truncation for a quadratic dressing (EXACT, raw series)")

Cls = [sp.Matrix([[2, sp.Rational(1, 2), 0, 0],
                  [sp.Rational(1, 2), -1, 0, sp.Rational(1, 3)],
                  [0, 0, sp.Rational(3, 2), sp.Rational(-1, 4)],
                  [0, sp.Rational(1, 3), sp.Rational(-1, 4), 1]]),
       sp.Matrix([[1, 0, sp.Rational(1, 2), 0],
                  [0, sp.Rational(-1, 2), 0, sp.Rational(1, 4)],
                  [sp.Rational(1, 2), 0, 2, sp.Rational(-1, 3)],
                  [0, sp.Rational(1, 4), sp.Rational(-1, 3), sp.Rational(1, 2)]]),
       sp.Matrix([[-1, sp.Rational(1, 3), 0, sp.Rational(1, 2)],
                  [sp.Rational(1, 3), 2, sp.Rational(-1, 4), 0],
                  [0, sp.Rational(-1, 4), sp.Rational(1, 2), sp.Rational(1, 3)],
                  [sp.Rational(1, 2), 0, sp.Rational(1, 3), -2]]),
       sp.Matrix([[sp.Rational(1, 2), sp.Rational(-1, 4), 1, 0],
                  [sp.Rational(-1, 4), 1, sp.Rational(1, 3), sp.Rational(-1, 2)],
                  [1, sp.Rational(1, 3), -1, sp.Rational(1, 4)],
                  [0, sp.Rational(-1, 2), sp.Rational(1, 4), sp.Rational(3, 2)]])]
aq = sp.Matrix([sp.Rational(1, 2) * (yv.T * Cls[i] * yv)[0] for i in range(4)])
th_inv = -THR                        # theta_0^{-1} = -theta_0 for this witness
Aq = th_inv * aq
Fq = sp.Matrix(4, 4, lambda m, n: sp.diff(Aq[n], Y[m]) - sp.diff(Aq[m], Y[n]))
sandq = sp.expand(THR.T * Fq * THR)
Wq = [sp.Rational(1, 2), 1, sp.Rational(3, 2), 2]
KW = sp.Matrix(THR.T * sp.diag(*Wq) * THR)
Lexpr = sp.expand((kv.T * KW * kv)[0])

ok("A0 witness degrees: a^l exactly 2 (4/4); the sandwich theta_0^T F theta_0 "
   "is ANTISYMMETRIC in (l,k), so exactly 12/16 entries have degree 1 and the "
   "4 diagonal entries vanish identically; L(k) = k^T K_w k a nonzero "
   "quadratic form",
   all(pdeg(aq[l]) == 2 for l in range(4))
   and all(pdeg(sandq[l, k]) == (1 if l != k else -1)
           for l in range(4) for k in range(4))
   and sp.Poly(Lexpr, *K).total_degree() == 2)

phi_t = Y[0] ** 2 * Y[1] + Y[2] * Y[3] + Y[0]
res = []
for l in range(4):
    g = star_comm(aq[l], phi_t, 3)
    closed = sp.I * sum(THR[m, n] * sp.diff(aq[l], Y[m]) * sp.diff(phi_t, Y[n])
                        for m in range(4) for n in range(4))
    res.append(sp.simplify(g - closed))
ok("A1 [a^l,phi]_star = i theta_0^{mn} (d_m a^l)(d_n phi) EXACTLY for quadratic a "
   "(raw series to nmax=3: the even Moyal orders cancel in a commutator, the "
   "odd ones double, and the n>=3 terms of a quadratic a vanish)",
   all(r == 0 for r in res), "residuals %r" % res)

resy = []
for l in range(4):
    g = star_comm(Y[l], phi_t, 3)
    closed = sp.I * sum(THR[l, n] * sp.diff(phi_t, Y[n]) for n in range(4))
    resy.append(sp.simplify(g - closed))
ok("A2 [y^l,phi]_star = i theta_0^{ln} d_n phi EXACTLY, so ad_{y^l} is the "
   "first-order constant-coefficient operator i theta_0^{ln} d_n on the whole "
   "symbol algebra and P_0 = sum_l w_l ad^2_{y^l} is a constant-coefficient "
   "second-order differential operator",
   all(r == 0 for r in resy), "residuals %r" % resy)

acub = [Y[0] ** 3, Y[1] ** 3, Y[2] ** 3, Y[3] ** 3]
phi_c = Y[0] ** 3 + Y[1] * Y[2] * Y[3]
miss = 0
for l in range(4):
    if sp.simplify(star_comm(acub[l], phi_c, 2) - star_comm(acub[l], phi_c, 3)) != 0:
        miss += 1
ctrl("A-CTRL A1 has teeth: for a CUBIC dressing the nmax=2 truncation misses a "
     "term on %d/4 components, so the A1 closed form is a degree-2 statement "
     "and the lemma class below is exactly degree <= 2" % miss, miss > 0)

# ==========================================================================
# GROUP B -- P_1 and P_2 as differential operators (EXACT)
# ==========================================================================
hdr("B  P_1, P_2 as differential operators with polynomial coefficients (EXACT)")


def p1_action(f, nm=2):
    """Recorded P_1 (appH L4199-4201), scalar reduction k=3, raw Moyal."""
    out = sp.Integer(0)
    for l in range(4):
        out += Wq[l] * (star_comm(Y[l], star_comm(aq[l], f, nm), 1)
                        + star_comm(aq[l], star_comm(Y[l], f, 1), nm))
        out += -2 * I * Wq[l] * star_comm(sandq[l, 3], f, nm)
    return sp.expand(out)


AA = sp.Matrix(4, 4, lambda l, k: star_comm(aq[l], aq[k], 2))


def p2_action(f, nm=2):
    """Recorded P_2 (appH L4203-4206), scalar reduction k=3, raw Moyal."""
    out = sp.Integer(0)
    for l in range(4):
        out += Wq[l] * star_comm(aq[l], star_comm(aq[l], f, nm), nm)
        out -= 2 * Wq[l] * star_comm(AA[l, 3], f, nm)
    return sp.expand(out)


def diff_coeffs(P, nm=2):
    """q_{bn}, r_b, s with P phi = sum q_bn d_b d_n phi + sum r_b d_b phi + s phi.

    Second-difference extraction, exact for a second-order operator:
      P(y^b y^n) - y^b P(y^n) - y^n P(y^b) + y^b y^n P(1) = 2 q_{bn}.
    """
    s = sp.expand(P(sp.Integer(1), nm))
    r = [sp.expand(P(Y[b], nm) - Y[b] * s) for b in range(4)]
    q = sp.Matrix(4, 4, lambda b, n: sp.Rational(1, 2) * sp.expand(
        P(Y[b] * Y[n], nm) - Y[b] * P(Y[n], nm)
        - Y[n] * P(Y[b], nm) + Y[b] * Y[n] * s))
    return [[q[b, n] for n in range(4)] for b in range(4)], r, s


q1, r1, s1 = diff_coeffs(p1_action)
q2, r2, s2 = diff_coeffs(p2_action)
print("  B: deg q_1 =", sorted({pdeg(q1[b][n]) for b in range(4) for n in range(4)}),
      " deg r_1 =", sorted({pdeg(r1[b]) for b in range(4)}), " s_1 =", s1)
print("  B: deg q_2 =", sorted({pdeg(q2[b][n]) for b in range(4) for n in range(4)}),
      " deg r_2 =", sorted({pdeg(r2[b]) for b in range(4)}), " s_2 =", s2)

ok("B1 P_1 is exactly a SECOND-order differential operator with AFFINE "
   "coefficients: deg q_1 = 1 on 16/16 entries, deg r_1 = 0, s_1 = 0. This is "
   "the hypothesis class of Lemma A and it is a consequence of A1/A2, not an "
   "assumption",
   all(pdeg(q1[b][n]) == 1 for b in range(4) for n in range(4))
   and all(pdeg(r1[b]) == 0 for b in range(4)) and s1 == 0)
ok("B2 P_2 is exactly a SECOND-order differential operator whose second-order "
   "coefficients are at most QUADRATIC in y: deg q_2 <= 2, deg r_2 <= 1, s_2 = 0 "
   "(the degree-2 part comes from (d a^l)(d a^l), a product of two linear "
   "functions)",
   all(pdeg(q2[b][n]) <= 2 for b in range(4) for n in range(4))
   and all(pdeg(r2[b]) <= 1 for b in range(4)) and s2 == 0)

ftest = Y[0] ** 2 * Y[1] + Y[2] * Y[3] + Y[0] + sp.Rational(1, 3)
ok("B3 the extraction is faithful: the extracted (q_1,r_1,s_1) reproduces the "
   "raw-Moyal P_1 on a degree-3 test field, so B1 is a statement about the "
   "recorded operator and not an artifact of the extraction",
   sp.simplify(diff_apply(q1, r1, s1, ftest) - p1_action(ftest)) == 0)
ok("B4 likewise for P_2",
   sp.simplify(diff_apply(q2, r2, s2, ftest) - p2_action(ftest)) == 0)

# ==========================================================================
# GROUP C -- the standard symbol (EXACT) + cross-check against proposal 348
# ==========================================================================
hdr("C  standard symbol sigma_{P_1}: degree 1 in y, nonzero gradient (EXACT)")


def std_symbol(q, r, s):
    return sp.expand(
        sum(q[b][n] * (I * K[b]) * (I * K[n]) for b in range(4) for n in range(4))
        + sum(r[b] * (I * K[b]) for b in range(4)) + s)


sig1 = std_symbol(q1, r1, s1)
sig2 = std_symbol(q2, r2, s2)
ok("C1 sigma_{P_1}(y,k) = e^{-ik.y}P_1e^{ik.y} is exactly affine-linear in y "
   "(deg_y = 1) with a nonzero gradient in %d/4 coordinate directions"
   % sum(1 for mu in range(4) if sp.simplify(sp.diff(sig1, Y[mu])) != 0),
   pdeg(sig1) == 1
   and all(sp.simplify(sp.diff(sig1, Y[mu])) != 0 for mu in range(4)))
ok("C2 deg_y sigma_{P_2} <= 2, so the degree-1 part of "
   "eps*sigma_{P_1} + eps^2*sigma_{P_2} is exactly eps*(the degree-1 part of "
   "sigma_{P_1}) and cannot be cancelled by P_2 at any eps != 0",
   pdeg(sig2) <= 2)

kc2 = [sp.Rational(1, 10), sp.Rational(2, 10), sp.Rational(3, 10), sp.Rational(4, 10)]
pw2 = sp.exp(I * sum(kc2[mu] * Y[mu] for mu in range(4)))
env = sp.Integer(0)
for l in range(4):
    env += Wq[l] * (star_comm(Y[l], star_comm(aq[l], pw2, 2), 1)
                    + star_comm(aq[l], star_comm(Y[l], pw2, 1), 2))
    env += -2 * I * Wq[l] * star_comm(sandq[l, 3], pw2, 2)
sig348 = sp.expand(sp.simplify(env * sp.exp(-I * sum(kc2[mu] * Y[mu] for mu in range(4)))))
sig_here = sp.expand(std_symbol(q1, r1, s1).subs({K[mu]: kc2[mu] for mu in range(4)}))
ok("C3 cross-check: the coefficient-extracted standard symbol equals proposal "
   "348's independent envelope symbol at its witness k = (1,2,3,4)/10 "
   "(residual 0) -- two constructions of sigma_{P_1} agree",
   sp.simplify(sig_here - sig348) == 0,
   "residual %s" % sp.simplify(sig_here - sig348))
kbad = [sp.Rational(1, 10), sp.Rational(2, 10), sp.Rational(3, 10), sp.Rational(1, 2)]
ctrl("C-CTRL C3 has teeth: at the perturbed k = (1,2,3,1/2) the residual is "
     "NONZERO",
     sp.simplify(std_symbol(q1, r1, s1).subs({K[mu]: kbad[mu]
                                             for mu in range(4)}) - sig348) != 0)

# affine control -------------------------------------------------------------
al = [sp.Rational(1, 3), sp.Rational(-2, 5), sp.Rational(1, 7), sp.Rational(3, 2), sp.Rational(-1, 4)]
ak = [sp.Rational(-1, 2), sp.Rational(2, 3), sp.Rational(-3, 4), sp.Rational(1, 5), sp.Rational(2, 7)]


def affsym(c):
    return c[4] + sum(c[i] * Y[i] for i in range(4))


aAff = sp.Matrix([affsym(al), affsym(ak),
                  affsym([sp.Rational(1, 6), 0, sp.Rational(1, 8), 0, sp.Rational(1, 9)]),
                  affsym([0, sp.Rational(-1, 6), 0, sp.Rational(1, 8), sp.Rational(1, 10)])])
AAff = -THR * aAff
FAff = sp.Matrix(4, 4, lambda m, n: sp.diff(AAff[n], Y[m]) - sp.diff(AAff[m], Y[n]))
sandAff = sp.expand(THR.T * FAff * THR)


def p1_action_aff(f, nm=1):
    out = sp.Integer(0)
    for l in range(4):
        out += Wq[l] * (star_comm(Y[l], star_comm(aAff[l], f, nm), 1)
                        + star_comm(aAff[l], star_comm(Y[l], f, 1), nm))
        out += -2 * I * Wq[l] * star_comm(sandAff[l, 3], f, nm)
    return sp.expand(out)


qa, ra, sa = diff_coeffs(p1_action_aff, 1)
siga = std_symbol(qa, ra, sa)
ok("C4 affine control: for affine dressing q is CONSTANT (deg 0 or 0-valued on "
   "16/16, with at least one nonzero) and sigma_{P_1} is y-INDEPENDENT, so the "
   "hypothesis 'nonzero y-gradient' on which every lemma below rests fails "
   "exactly on the affine subclass",
   all(pdeg(qa[b][n]) in (0, -1) for b in range(4) for n in range(4))
   and any(pdeg(qa[b][n]) == 0 for b in range(4) for n in range(4))
   and pdeg(siga) in (0, -1))
ctrl("C-CTRL C1 discriminates: the y-gradient test returns 0/4 nonzero "
     "directions for the affine dressing",
     sum(1 for mu in range(4) if sp.simplify(sp.diff(siga, Y[mu])) != 0) == 0)

# ==========================================================================
# GROUP D -- LEMMA A: translation concentration (EXACT)
# ==========================================================================
hdr("D  Lemma A: P phi_t = (P phi + t D_v phi)_t  (EXACT, no inequality)")

V = [sp.Rational(1, 3), sp.Rational(-1, 2), sp.Rational(2, 5), 1]
TT = sp.Rational(3, 7)
PHIS = [sp.Integer(1), Y[0] ** 2, Y[1] * Y[3] + Y[2],
        Y[0] ** 2 * Y[1] - sp.Rational(1, 4) * Y[2] * Y[3] + Y[0]]
gq1, gr1 = dv_coeffs(q1, r1, V)


def lemmaA_residual(q, r, s, v, t, gq, gr, ph):
    """P phi_t - (P phi + t D_v phi)_t ; the D_v phi term is shifted too."""
    lhs = diff_apply(q, r, s, shift(ph, v, t))
    rhs = shift(diff_apply(q, r, s, ph) + t * dv_apply(gq, gr, ph), v, t)
    return sp.simplify(sp.expand(lhs - rhs))


ok("D1 D_v has CONSTANT coefficients: deg (v.grad q_1) = 0 or 0-valued on "
   "16/16 (with at least one nonzero) and v.grad r_1 = 0 because r_1 is "
   "constant, so D_v is a constant-coefficient second-order operator. The "
   "degree-1 growth of the coefficients of P_1 is exactly what the linear-in-t "
   "term absorbs",
   all(pdeg(gq1[b][n]) in (0, -1) for b in range(4) for n in range(4))
   and all(pdeg(gr1[b]) in (0, -1) for b in range(4))
   and any(pdeg(gq1[b][n]) == 0 for b in range(4) for n in range(4)))
worst = max(abs(lemmaA_residual(q1, r1, s1, V, TT, gq1, gr1, ph)) for ph in PHIS)
ok("D2 LEMMA A holds EXACTLY: P_1 phi_t = (P_1 phi + t D_v phi)_t on %d test "
   "fields at v = (1/3,-1/2,2/5,1), t = 3/7 (max residual %s). NOTE the "
   "D_v phi term is shifted with phi: control D2b below shows the unshifted "
   "form P phi_t = t D_v phi + (P phi)_t is FALSE on the degree-3 test field. "
   "Consequence, with no inequality and no asymptotics: "
   "||P_1 phi_t|| = ||P_1 phi + t D_v phi|| >= t||D_v phi|| - ||P_1 phi|| and "
   "||phi_t|| = ||phi||, so P_1 is unbounded on L^2 whenever D_v phi != 0"
   % (len(PHIS), worst), worst == 0)
V2 = [1, 0, 0, -1]
T2 = sp.Rational(-5, 2)
gq2, gr2 = dv_coeffs(q1, r1, V2)
worst2 = max(abs(lemmaA_residual(q1, r1, s1, V2, T2, gq2, gr2, ph)) for ph in PHIS)
ok("D3 Lemma A at a second (v,t) = ((1,0,0,-1), -5/2), including a NEGATIVE t "
   "(max residual %s)" % worst2, worst2 == 0)

# D2b: the discriminating field.  The WRONG (unshifted) statement holds on every
# field of deg <= 2, where D_v phi is constant, and fails on the degree-3 field.
old_ok, old_bad = 0.0, 0.0
for ph in PHIS:
    l_ = diff_apply(q1, r1, s1, shift(ph, V, TT))
    r_wrong = TT * dv_apply(gq1, gr1, ph) + shift(diff_apply(q1, r1, s1, ph), V, TT)
    d_ = float(abs(sp.simplify(sp.expand(l_ - r_wrong))))
    if pdeg(ph) <= 2:
        old_ok = max(old_ok, d_)
    else:
        old_bad = max(old_bad, d_)
ctrl("D-CTRL D2b discriminates the two candidate statements: the unshifted form "
     "P phi_t = t D_v phi + (P phi)_t has residual %.3g on the deg<=2 fields "
     "and %.3g on the degree-3 field, so the shift of the D_v phi term is "
     "load-bearing and was caught by the degree-3 test field"
     % (old_ok, old_bad), old_ok == 0.0 and old_bad > 0)

q1p = [row[:] for row in q1]
q1p[0][0] = q1p[0][0] + Y[0] ** 2
gqp, grp = dv_coeffs(q1p, r1, V)
rp = max(abs(lemmaA_residual(q1p, r1, s1, V, TT, gqp, grp, ph)) for ph in PHIS[:2])
ctrl("D-CTRL D2 has teeth: adding y_0^2 to q_{00} puts P_1 outside the "
     "affine-coefficient class and the residual becomes nonzero (%s)"
     % sp.nsimplify(rp), rp != 0)

gqa, gra = dv_coeffs(qa, ra, V)
ctrl("D-CTRL D2 discriminates: for the affine dressing D_v is IDENTICALLY zero "
     "(q constant), so Lemma A carries no information there and the "
     "unboundedness of P_1 in the affine subclass must come from elsewhere "
     "(group G supplies it)",
     all(gqa[b][n] == 0 for b in range(4) for n in range(4))
     and all(gra[b] == 0 for b in range(4)))

# ==========================================================================
# GROUP E -- LEMMA B and LEMMA C (EXACT chain + NUM witness)
# ==========================================================================
hdr("E  Lemma B (T_1 unbounded) and Lemma C (no relative bound)")

P0q = sp.Matrix(4, 4, lambda a, b: -sum(Wq[l] * THR[l, a] * THR[l, b] for l in range(4)))
P0r = [sp.Integer(0)] * 4
P0s = sp.Integer(0)
P0qL = [[P0q[a, b] for b in range(4)] for a in range(4)]
ok("E1 P_0 = -sum_l w_l theta_0^{la} theta_0^{lb} d_a d_b has CONSTANT "
   "coefficients (from A2), so P_0 phi_t = (P_0 phi)_t and ||P_0 phi_t|| is "
   "t-independent: the denominator of the relative-bound ratio is frozen while "
   "the numerator grows",
   all(pdeg(P0qL[a][b]) in (0, -1) for a in range(4) for b in range(4))
   and any(pdeg(P0qL[a][b]) == 0 for a in range(4) for b in range(4)))

pwk = sp.exp(I * sum(K[mu] * Y[mu] for mu in range(4)))
P0act = sp.Integer(0)
for l in range(4):
    P0act += Wq[l] * star_comm(Y[l], star_comm(Y[l], pwk, 1), 1)
P0sym = sp.simplify(sp.expand(P0act * sp.exp(-I * sum(K[mu] * Y[mu] for mu in range(4)))))
ok("E2 P_0 e^{ik.y} = L(k) e^{ik.y} with L(k) = k^T K_w k (raw Moyal, ad "
   "applied twice at nmax=1) -- the recorded plane-wave datum, re-derived",
   sp.simplify(P0sym - Lexpr) == 0, "residual %s" % sp.simplify(P0sym - Lexpr))
ok("E3 1/L is y-independent (4/4 derivatives vanish), so every Moyal or "
   "Leibniz correction term of the composition P_0^{-1}P_1 carries a "
   "y-derivative of 1/L and vanishes: the composition symbol is the pointwise "
   "product sigma_{P_1}/L in the standard AND the Weyl convention alike. This "
   "is the premise review-r2 observation (2) found unrecorded in the corpus",
   all(sp.simplify(sp.diff(1 / Lexpr, Y[mu])) == 0 for mu in range(4)))

# --- NUM grid.  EVERY array is kept 4-D: np.fft.fftn on a flattened 4-D grid
# would transform along the wrong axis and silently produce garbage (an earlier
# draft of this pack did exactly that; control E0 is the positive control that
# catches it).
NG = 24
gax = np.arange(-12.0, 12.0, 1.0)
stp = 1.0
Kg = 2 * np.pi * np.fft.fftfreq(NG, d=stp)
MG4 = np.meshgrid(gax, gax, gax, gax, indexing="ij")
KG4 = np.meshgrid(Kg, Kg, Kg, Kg, indexing="ij")
Karr = np.stack([m.ravel() for m in KG4], axis=1)
KWf = np.array(KW.tolist(), dtype=float)
Lg = np.einsum("ij,jk,ik->i", Karr, KWf, Karr).reshape((NG,) * 4)
Linv = np.zeros_like(Lg)
nz = np.abs(Lg) > 1e-9
Linv[nz] = 1.0 / Lg[nz]
print("  E: grid %d^4 on [-12,12), step %.3f, ||L||_max %.4e, zero-mode %d"
      % (NG, stp, np.max(np.abs(Lg)), int((~nz).sum())))
print("  E: box [-12,12) with t<=4 and v=(1,1,-1,1): max |shift| 4, Gaussian reach "
      "4+5 = 9 < 12.  t=5,6 are EXCLUDED, not because the identity fails but "
      "because the periodized field jumps at the face: measured by diag_349_e5.py")


def to_grid(fexpr):
    fl = sp.lambdify(Y, fexpr, "numpy")
    return np.asarray(fl(*MG4), dtype=float)


def p0inv(h):
    """P_0^{-1}: the Fourier multiplier 1/L(k), 4-D throughout."""
    return np.real(np.fft.ifftn(np.fft.fftn(h) * Linv))


def l2(h):
    return float(np.sqrt(np.sum(np.abs(np.asarray(h).ravel()) ** 2) * stp ** 4))


def roll(h, sh):
    """f -> f(. - sh) by the Fourier shift theorem, 4-D."""
    ph = np.exp(-1j * sum(KG4[i] * sh[i] for i in range(4)))
    return np.real(np.fft.ifftn(np.fft.fftn(h) * ph))


_g0 = np.exp(-0.5 * sum(MG4[i] ** 2 for i in range(4)))
_sh0 = (2, 1, -1, 1)
_dev0 = l2(roll(_g0, _sh0)
           - np.exp(-0.5 * sum((MG4[i] - _sh0[i]) ** 2 for i in range(4)))) / l2(_g0)
_dev0b = l2(roll(p0inv(_g0), _sh0)
            - p0inv(np.exp(-0.5 * sum((MG4[i] - _sh0[i]) ** 2 for i in range(4))))) \
    / l2(p0inv(_g0))
ctrl("E0 grid machinery: the roll reproduces a shifted resolved Gaussian (rel "
     "dev %.2e) and commutes with the multiplier 1/L (rel dev %.2e). Without "
     "this control a flattened-array FFT passes every check below vacuously"
     % (_dev0, _dev0b), _dev0 < 1e-10 and _dev0b < 1e-10)

phS = (sum(Y[i] ** 2 for i in range(4)) - 4) * sp.exp(
    -sp.Rational(1, 2) * sum(Y[i] ** 2 for i in range(4)))
VI = [1, 1, -1, 1]
Vi = [sp.Integer(x) for x in VI]
gqI, grI = dv_coeffs(q1, r1, Vi)
P1S = to_grid(diff_apply(q1, r1, s1, phS))
P0S = to_grid(diff_apply(P0qL, P0r, P0s, phS))
DvS = to_grid(dv_apply(gqI, grI, phS))
T1S = p0inv(P1S)
P1Dv = p0inv(DvS)
PHI = to_grid(phS)
print("  E: ||phi||=%.4e ||P_0 phi||=%.4e ||D_v phi||=%.4e ||P_1 phi||=%.4e "
      "||P_0^{-1}P_1 phi||=%.4e"
      % (l2(PHI), l2(P0S), l2(DvS), l2(P1S), l2(T1S)))
ok("E4 S_0 membership is effective: ||P_0^{-1}P_1 phi|| is finite and nonzero "
   "on the grid for phi = (|y|^2-4)e^{-|y|^2/2}, whose Fourier transform "
   "vanishes to second order at k = 0, and ||D_v phi|| > 0",
   0 < l2(T1S) < np.inf and l2(DvS) > 0)

# S_0 membership of the witness, EXACT.  phi = (|y|^2-4)e^{-|y|^2/2} has
# phi_hat(k) = -(2pi)^2 |k|^2 e^{-|k|^2/2}, obtained from
# phi_hat = -Delta_k G - 4 G with G = (2pi)^2 e^{-|k|^2/2} and the radial 4-D
# Laplacian Delta e^{-r^2/2} = (r^2-4)e^{-r^2/2}.  It vanishes to SECOND order
# at k=0, so phi is in S_0 and P_0^{-1} is applied inside the hypothesis class.
kks = sp.Symbol("kk", positive=True)
Gsym = (2 * sp.pi) ** 2 * sp.exp(-kks / 2)
lapG = (kks - 4) * sp.exp(-kks / 2) * (2 * sp.pi) ** 2
phihat = sp.expand(-lapG - 4 * Gsym)
_res4 = sp.simplify(phihat + (2 * sp.pi) ** 2 * kks * sp.exp(-kks / 2))
ok("E4b the witness lies in S_0 EXACTLY: phi_hat(k) = -(2pi)^2|k|^2 e^{-|k|^2/2} "
   "(residual %s), which vanishes to second order at k=0 (phi_hat(0) = %s), so "
   "P_0^{-1} is applied inside the zero-mode hypothesis class recorded at appH "
   "L4436-4437" % (_res4, sp.simplify(phihat.subs(kks, 0))),
   _res4 == 0 and sp.simplify(phihat.subs(kks, 0)) == 0)
ctrl("E4-CTRL E4b has teeth: the bare Gaussian e^{-|y|^2/2} WITHOUT the "
     "(|y|^2-4) factor has phi_hat(0) = (2pi)^2 != 0 and is NOT in S_0, so the "
     "test discriminates the hypothesis class",
     sp.simplify(Gsym.subs(kks, 0)) != 0)
_z = float(np.abs(np.fft.fftn(PHI)[0, 0, 0, 0])) / max(l2(PHI), 1e-300)
ok("E4c the grid zero mode is removed, not assumed: the computed DFT zero mode "
   "of the witness is %.2e relative to ||phi|| (the trapezoid aliasing tail of "
   "the exact cancellation int phi = 0) and Linv sets it to zero by construction"
   % _z, _z < 1e-4)

# t <= 4 only.  diag_349_e5.py measures the residual against the shift: at
# t=1..4 it is 5e-15..2.5e-11, at t=5 2.4e-08 and at t=6 7.5e-06, tracking
# the BOX-TRUNCATION column (1.7e-06 at t=6) exactly, while the two
# independent evaluation routes (expanded-shifted vs direct-at-shifted-args)
# agree to 1.9e-12 at every t.  Cause: at t=6 with v=(1,1,-1,1) the shifted
# Gaussian centre sits 6 from the box face y=12, where the field is
# 32*exp(-18) ~ 5e-7, so the periodization jumps.  The identity is exact
# (group D); the grid resolves it only for t <= 4.
TS = [1, 2, 3, 4]
SHIFT = {tt: to_grid(diff_apply(q1, r1, s1, shift(phS, Vi, tt))) for tt in TS}
maxdev, wrongdev = 0.0, 0.0
for tt in TS:
    lhs = p0inv(SHIFT[tt])
    rhs = roll(T1S + tt * P1Dv, [tt * x for x in VI])
    maxdev = max(maxdev, l2(lhs - rhs) / max(l2(lhs), 1e-300))
    wrongdev = max(wrongdev, l2(lhs - T1S - tt * P1Dv) / max(l2(lhs), 1e-300))
print("  E: per-t Lemma B residual:", ["(%d, %.2e)" % (tt, l2(p0inv(SHIFT[tt]) - roll(T1S + tt * P1Dv, [tt * x for x in VI])) / max(l2(p0inv(SHIFT[tt])), 1e-300)) for tt in TS])
ok("E5 LEMMA B holds on the grid: T_1 phi_t = (T_1 phi + t P_0^{-1} D_v phi)_t "
   "at t = 1..4 along v = (1,1,-1,1) (max relative deviation %.2e). Hence "
   "||T_1 phi_t|| >= t||P_0^{-1} D_v phi|| - ||T_1 phi||: P_0^{-1}P_1 is "
   "UNBOUNDED on L^2 restricted to S_0, for every non-affine quadratic "
   "dressing with D_v phi != 0.  Tolerance 1e-8: the measured residual is a "
   "box-truncation effect documented by diag_349_e5.py" % maxdev,
   maxdev < 1e-8)

ctrl("E-CTRL E5 has teeth: the WRONG (unshifted) form T_1 phi_t = T_1 phi + "
     "t P_0^{-1} D_v phi -- i.e. forgetting to translate the right-hand side -- "
     "gives deviation %.3e, five orders above the 1e-8 tolerance" % wrongdev,
     wrongdev > 1e-2)

lb_ok, rat, bound = True, [], []
for tt in TS:
    n1 = l2(SHIFT[tt])
    rat.append((tt, n1 / l2(P0S)))
    bound.append((tt, tt * l2(DvS) - l2(P1S)))
    if n1 < tt * l2(DvS) - l2(P1S) - 1e-6 * max(n1, 1.0):
        lb_ok = False
print("  E: (t, ||P_1 phi_t||/||P_0 phi||):", ["(%d, %.3f)" % r for r in rat])
print("  E: (t, exact bound t||D_v phi||-||P_1 phi||):",
      ["(%d, %.2f)" % b for b in bound])
first_pos = next((b[0] for b in bound if b[1] > 0), -1)
ok("E6 LEMMA C, exact part: the Lemma A bound ||P_1 phi_t|| >= "
   "t||D_v phi|| - ||P_1 phi|| holds on the grid at every t = 1..4, and the "
   "bound is positive and growing from t = %d, so ||P_1 phi_t||/||phi|| -> "
   "infinity: P_1 is NOT P_0-bounded with ANY finite relative bound "
   "||P_1 phi|| <= a||P_0 phi|| + b||phi||, because ||P_0 phi_t|| = ||P_0 phi|| "
   "is frozen (E1) while the numerator grows without bound. The "
   "Kato-Rellich / analytic-perturbation route is blocked at the hypothesis "
   "level" % first_pos, lb_ok and bound[-1][1] > 0)
ok("E6b NUM witness: the measured ratio ||P_1 phi_t||/||P_0 phi|| grows from "
   "%.3f (t=1) to %.3f (t=4), a factor %.2f"
   % (rat[0][1], rat[-1][1], rat[-1][1] / rat[0][1]),
   rat[-1][1] > 2.0 * rat[0][1])

P1a_rat = [l2(to_grid(diff_apply(qa, ra, sa, shift(phS, Vi, tt)))) / l2(P0S)
           for tt in TS]
dev = max(abs(x - P1a_rat[0]) for x in P1a_rat) / P1a_rat[0]
ctrl("E-CTRL E6 discriminates: for the AFFINE dressing the same ratio is "
     "t-independent to %.2e, because a constant-coefficient P_1 commutes with "
     "translations. The affine P_1 is nevertheless UNBOUNDED on L^2 (group G), "
     "so the ratio growth of 348 C4 is a y-DEPENDENCE diagnostic, not an "
     "L^2-unboundedness diagnostic" % dev, dev < 1e-9)

# ==========================================================================
# GROUP F -- LEMMA D: the Neumann criterion (EXACT + NUM)
# ==========================================================================
hdr("F  Lemma D: eps P_0^{-1}P_1 + eps^2 P_0^{-1}P_2 is unbounded")

EPS = sp.Symbol("eps", positive=True)
Qvv = sp.Matrix(4, 4, lambda b, n: sp.expand(
    sum(sp.diff(q2[b][n], Y[mu], Y[nu]) * Vi[mu] * Vi[nu]
        for mu in range(4) for nu in range(4))))
QvvL = [[Qvv[b, n] for n in range(4)] for b in range(4)]
ok("F1 the second-order coefficients of P_2 are quadratic, so the second "
   "difference Q_vv = sum_bn (d_v^2 q^{(2)}_{bn}) d_b d_n is a NONTRIVIAL "
   "constant-coefficient operator: %d/16 entries nonzero"
   % sum(1 for b in range(4) for n in range(4) if sp.simplify(QvvL[b][n]) != 0),
   sum(1 for b in range(4) for n in range(4) if sp.simplify(QvvL[b][n]) != 0) > 0)

worstF = 0.0
TT2 = sp.Integer(2)
gqF, grF = dv_coeffs(q2, r2, Vi)
for ph in PHIS:
    lhs = diff_apply(q2, r2, s2, shift(ph, Vi, TT2))
    rhs = shift(diff_apply(q2, r2, s2, ph) + TT2 * dv_apply(gqF, grF, ph)
                + (TT2 ** 2 / 2) * dv_apply(QvvL, [sp.Integer(0)] * 4, ph),
                Vi, TT2)
    worstF = max(worstF, abs(sp.simplify(sp.expand(lhs - rhs))))
ok("F2 P_2 phi_t = (P_2 phi + t D_v^{(2)} phi + (t^2/2) Q_vv phi)_t EXACTLY on "
   "%d test fields at t = 2 (max residual %s): the P_2 contribution enters the "
   "translation family at order t^2, one order above P_1's"
   % (len(PHIS), worstF), worstF == 0)

gqF1, grF1 = dv_coeffs(q1, r1, Vi)
gqF2, grF2 = dv_coeffs(q2, r2, Vi)
mixq = [[sp.expand(EPS * gqF1[b][n] + EPS ** 2 * gqF2[b][n]) for n in range(4)]
        for b in range(4)]
mixr = [sp.expand(EPS * grF1[b] + EPS ** 2 * grF2[b]) for b in range(4)]
worstF3 = 0.0
for ph in PHIS:
    lhs = sp.expand(EPS * diff_apply(q1, r1, s1, shift(ph, Vi, 2))
                    + EPS ** 2 * diff_apply(q2, r2, s2, shift(ph, Vi, 2)))
    inner = sp.expand(EPS * diff_apply(q1, r1, s1, ph)
                      + EPS ** 2 * diff_apply(q2, r2, s2, ph)
                      + 2 * dv_apply(mixq, mixr, ph)
                      + (EPS ** 2 * (2 ** 2) / 2) * dv_apply(QvvL,
                                                              [sp.Integer(0)] * 4, ph))
    rhs = sp.expand(shift(inner, Vi, 2))
    worstF3 = max(worstF3, abs(sp.simplify(sp.expand(lhs - rhs))))
ok("F3 (eps P_1 + eps^2 P_2) phi_t = ((eps P_1 + eps^2 P_2) phi + "
   "t D_v(eps P_1 + eps^2 P_2) phi + (eps^2 t^2/2) Q_vv phi)_t EXACTLY at t = 2 "
   "on %d test fields (max residual %s). Applying P_0^{-1} (translation-"
   "equivariant, E3) gives S phi_t with a leading t^2 coefficient "
   "(eps^2/2) P_0^{-1} Q_vv phi, so ||S phi_t|| grows at least quadratically "
   "whenever Q_vv phi != 0 and the operator-norm Neumann criterion "
   "||eps T_1 + eps^2 T_2|| < 1 is unavailable for every eps != 0"
   % (len(PHIS), worstF3), worstF3 == 0)

epv = 1.0 / 3.0
Sq = [[sp.expand(epv * q1[b][n] + epv ** 2 * q2[b][n]) for n in range(4)]
      for b in range(4)]
Sr = [sp.expand(epv * r1[b] + epv ** 2 * r2[b]) for b in range(4)]
Ss = sp.expand(epv * s1 + epv ** 2 * s2)
gr = []
for tt in TS:
    Sph = to_grid(diff_apply(Sq, Sr, Ss, shift(phS, Vi, tt)))
    gr.append((tt, l2(p0inv(Sph))))
print("  F: (t, ||P_0^{-1}(eps P_1 + eps^2 P_2) phi_t||):",
      ["(%d, %.3f)" % g for g in gr])
ok("F4 NUM witness: ||P_0^{-1}(eps P_1 + eps^2 P_2) phi_t|| at eps = 1/3 grows "
   "from %.3f (t=1) to %.3f (t=4), a factor %.2f (pure linear in t would give 4, "
   "pure quadratic 16; the t range is capped at 4 by the box truncation measured "
   "by diag_349_e5.py)" % (gr[0][1], gr[-1][1], gr[-1][1] / gr[0][1]),
   gr[-1][1] / gr[0][1] > 6.0)

qvvS = l2(to_grid(diff_apply(QvvL, [sp.Integer(0)] * 4, sp.Integer(0), phS)))
qvvC = l2(to_grid(diff_apply(QvvL, [sp.Integer(0)] * 4, sp.Integer(0),
                             sp.Integer(1))))
phiSn = l2(to_grid(phS))
ok("F5 the t^2 coefficient of F4 is nonzero on the RECORDED witness: "
   "||Q_vv phi_S|| = %.4f, %.4f%% of ||phi_S|| = %.4f, while Q_vv annihilates "
   "every constant field (%.1f).  So the growth measured in F4 is the Q_vv term "
   "and not a grid artifact, the payload qualifier 'whenever Q_vv phi != 0' is "
   "satisfied by the witness this pack uses, and F5 has teeth on the constant "
   "field"
   % (qvvS, 100.0 * qvvS / phiSn, phiSn, qvvC),
   qvvS > 0.0 and qvvC == 0.0)

# ==========================================================================
# GROUP G -- the affine subclass separates the two conclusions (EXACT)
# ==========================================================================
hdr("G  the affine subclass: P_1 UNBOUNDED while T_1 is BOUNDED (EXACT)")

Da = sp.Matrix(4, 4, lambda mu, nu: sp.diff(aAff[mu], Y[nu]))
M1 = sp.expand(THR.T * (Da.T * sp.diag(*Wq) + sp.diag(*Wq) * Da) * THR)
mplane = sp.expand((kv.T * M1 * kv)[0])
pw_aff = sp.exp(I * sum(K[mu] * Y[mu] for mu in range(4)))
P1a_pw = sp.Integer(0)
for l in range(4):
    P1a_pw += Wq[l] * (star_comm(Y[l], star_comm(aAff[l], pw_aff, 1), 1)
                       + star_comm(aAff[l], star_comm(Y[l], pw_aff, 1), 1))
    P1a_pw += -2 * I * Wq[l] * star_comm(sandAff[l, 3], pw_aff, 1)
P1a_sym = sp.simplify(sp.expand(P1a_pw * sp.exp(-I * sum(K[mu] * Y[mu] for mu in range(4)))))
ok("G1 affine subclass, recorded plane-wave datum re-derived: P_1 e^{ik.y} = "
   "k^T M_1 k e^{ik.y} with M_1 = theta_0^T(Da^T w + w Da)theta_0, i.e. "
   "2(theta_0 k)^T w Da theta_0 k (appH L4398-4399, L4394)",
   sp.simplify(P1a_sym - mplane) == 0, "residual %s" % sp.simplify(P1a_sym - mplane))
nzM1 = sum(1 for a in range(4) for b in range(4) if sp.simplify(M1[a, b]) != 0)
ok("G2 the affine P_1 multiplier k^T M_1 k is homogeneous of degree 2 and "
   "NONZERO (%d/16 entries of M_1 nonzero), so sup_k |m(k)| = infinity: P_1 is "
   "UNBOUNDED on L^2 inside the affine subclass, where sigma_{P_1} is "
   "y-independent and 348 C4's ratio is the constant 2.83" % nzM1, nzM1 > 0)
ratio_aff = sp.simplify(mplane / Lexpr)
lam = sp.Symbol("lam", positive=True)
scale_inv = sp.simplify(ratio_aff.subs({K[i]: lam * K[i] for i in range(4)}) - ratio_aff)
ok("G3 the affine T_1 = P_0^{-1}P_1 is the Fourier multiplier pi_1(k)/L(k), "
   "scale invariant in k (residual %s), hence bounded on the unit sphere by "
   "S_1/lambda_min(K_w) and bounded on S_0: the operator-norm Neumann "
   "criterion IS available there (appH L4428-4440)" % scale_inv, scale_inv == 0)
M1f = np.array(M1.tolist(), dtype=float)
Kwf = np.array(KW.tolist(), dtype=float)
S1 = float(np.max(np.abs(np.linalg.eigvalsh((M1f + M1f.T) / 2))))
lmin = float(np.linalg.eigvalsh((Kwf + Kwf.T) / 2)[0])
ctrl("G-CTRL G3 has teeth: S_1/lambda_min(K_w) = %.4f is finite and positive, "
     "so eps S_1 + eps^2 S_2 < lambda_min(K_w) is a genuine constraint rather "
     "than a vacuous one" % (S1 / lmin), 0 < S1 / lmin < 1e6)

# ==========================================================================
# GROUP H -- corpus lineage (EXACT string searches on the live appH bytes)
# ==========================================================================
hdr("H  corpus lineage (EXACT string searches on the live appH bytes)")

appH = open(os.path.join(ROOT, "chapters", "appH-microscopic-proofs.tex"), "rb").read()
sha = hashlib.sha1(appH).hexdigest()
nbytes = len(appH)
nlines = appH.count(b"\r\n")
ok("H0 appH pin: sha1 dcab5d35..., 1874194 B, 11808 CRLF, no BOM",
   sha == "dcab5d3544d8f5c7686ae089a3576b635382bc44" and nbytes == 1874194
   and nlines == 11808 and not appH.startswith(b"\xef\xbb\xbf"),
   "sha1 %s  %d B  %d CRLF" % (sha, nbytes, nlines))
CITES = [
    (b"\\mathrm i\\theta_0^{\\alpha\\beta}\\partial_\\alpha\\sigma^\\mu\\,"
     b"\\partial_\\beta f", "L2290 ad-truncation"),
    (b"P_X=P_0+\\epsilon P_1+\\epsilon^2P_2", "L4196 P_X expansion"),
    (b"P_0=\\sum_lw_l\\,\\mathrm{ad}^2_{y^l}", "L4197 P_0"),
    (b"(P_1\\phi)_k=\\sum_lw_l\\bigl([y^l,[a^l,\\phi_k]]_\\star", "L4199 P_1"),
    (b"(P_2\\phi)_k=\\sum_lw_l\\,[a^l,[a^l,\\phi_k]]_\\star", "L4204 P_2"),
    (b"\\mathrm{ad}_{y^l}e^{\\mathrm i k\\cdot y}=p_l\\,e^{\\mathrm i k\\cdot y}",
     "L4212 plane-wave datum"),
    (b"L(k)=\\sum_lp_l^2=k^{T}K_wk", "L4213-4214 L(k)"),
    (b"M_1=\\theta_0^{T}\\bigl(Da^{T}w+w\\,Da\\bigr)\\theta_0", "L4394 M_1"),
    (b"P_1\) by \(2(\\theta_0k)^{T}w\\,Da\\,\\theta_0k", "L4398 affine P_1 datum"),
    (b"\\epsilon S_1+\\epsilon^2S_2<\\lambda_{\\min}(K_w)", "L4432 criterion"),
    (b"vanishes at the origin", "L4437 zero-mode hypothesis"),
    (b"so \\(P_1\\) is unbounded on \\(L^2\\) and the", "L4472-4473 target clause"),
    (b"measured on the witness: \\(16.8\\) to \\(65.9\\)", "L4471 the 348 ratios"),
    (b"against \\(2.83\\) constant for affine dressing", "L4472 affine control"),
    (b"operator-norm Neumann criterion is unavailable", "L4472-4473 criterion"),
    (b"The named relaxation is a", "L4473-4475 named relaxation"),
]
for c, tag in CITES:
    ok("H1 cited string present (%s)" % tag, appH.count(c) >= 1,
       "NOT FOUND: %r" % c[:60])
ctrl("H-CTRL the search has teeth: a perturbed citation is NOT found",
     appH.count(b"so \\(P_1\\) is unbounded on \\(L^3\\) and the") == 0)
ctrl("H-CTRL a second perturbation is NOT found",
     appH.count(b"the operator-norm Neumann criterion are unavailable") == 0)

# ==========================================================================
# GROUP N -- round-2 additions.  Three things the round-1 pack did not carry:
#   N0  the corpus record at appH L4199-4201 is LABEL-INDEXED, which is the
#       basis of round-2 MAJOR 1 (the scalar reduction is a hypothesis of this
#       pack, not a record of the corpus).
#   N1  the vanishing-integral step behind MINOR 5, EXACT, together with the
#       integrability exponent and the reason P_0^{-1} alone needs the
#       zero-mode hypothesis while P_0^{-1}P_1 does not.
#   N4  the affine-subclass control for Q_vv that MINOR 6 asked for, which is
#       review check 11 re-derived here rather than quoted.
# Every group carries injected positive controls that must FIRE.
# ==========================================================================
hdr("N  round 2: the label-indexed record, the vanishing integrals, Q_vv affine")

# --- N0 ---------------------------------------------------------------------
# MAJOR 1.  appH L4199-4201 records (P_1 phi)_k with the sandwich term
# -2i sum_l w_l [(theta_0^T F theta_0)^{lk}, phi_l]_star, in which the
# sandwich carries the label k and the field carries the label l.  The index
# therefore does NOT drop out of the recorded operator, and any reduction to a
# single scalar field is an extra hypothesis.  This check pins that the corpus
# really is label-indexed, so that the round-2 payload wording ("the reduction
# of the label-indexed operators recorded above") is accurate in both halves.
APP = open(os.path.join(ROOT, "chapters", "appH-microscopic-proofs.tex"), "rb").read()
ok("N0a appH L4199-4201 records P_1 LABEL-INDEXED: the string (P_1\\phi)_k= is "
   "present and the sandwich term couples phi_l to the label k through "
   "(theta_0^T F theta_0)^{lk}, so the label does not drop out of the recorded "
   "operator",
   bool(APP.count(b"(P_1\\phi)_k=\\sum_lw_l\\bigl([y^l,[a^l,\\phi_k]]_\\star") >= 1
        and APP.count(b"-2\\mathrm i\\sum_lw_l\\,[(\\theta_0^{T}F\\theta_0)^{lk},\\phi_l]_\\star,") >= 1))
ctrl("N0-CTRL N0a has teeth: an UNLABELED form (P_1\\phi)= without the _k "
     "subscript does not occur in appH, so the search is not matching a "
     "generic prefix",
     bool(APP.count(b"(P_1\\phi)=\\sum_lw_l") == 0))
ctrl("N0-CTRL N0a discriminates the sandwich: the label pair (lk) is present "
     "while the diagonal-only form (ll) is not",
     bool(APP.count(b"[(\\theta_0^{T}F\\theta_0)^{lk},\\phi_l]_\\star") >= 1
          and APP.count(b"[(\\theta_0^{T}F\\theta_0)^{ll},\\phi_l]_\\star") == 0))

# --- N1a --------------------------------------------------------------------
# EXACT.  Write P phi = sum_bn q_bn d_b d_n phi + sum_b r_b d_b phi + s phi.
# Two integrations by parts against a Schwartz phi (all boundary terms vanish)
# give
#     int P phi dy = int [ sum_bn d_b d_n q_bn - sum_b d_b r_b + s ] phi dy,
# so int P phi dy = 0 for EVERY Schwartz phi exactly when the bracket is the
# zero polynomial.  That is strictly stronger than the review's check-10 route,
# which concluded from deg q_1 <= 1, deg r_1 = 0, s_1 = 0 AND int phi = 0 by
# S_0: here the bracket vanishes identically, so S_0 is not needed for this
# step.  The stronger form is what the round-2 payload's L^2 clause rests on,
# and it is the form that survives if the zero-mode hypothesis is ever relaxed.
def div_bracket(q, r, s):
    """sum_bn d_b d_n q_bn - sum_b d_b r_b + s, expanded."""
    out = sp.expand(s)
    for b in range(4):
        out = out - sp.expand(sp.diff(r[b], Y[b]))
    for b in range(4):
        for n in range(4):
            out = out + sp.expand(sp.diff(q[b][n], Y[b], Y[n]))
    return sp.expand(out)


br1 = div_bracket(q1, r1, s1)
br2 = div_bracket(q2, r2, s2)
ok("N1a int P_1 phi dy = 0 for EVERY Schwartz phi, not only for phi in S_0: the "
   "divergence bracket sum_bn d_b d_n q_1bn - sum_b d_b r_1b + s_1 is the zero "
   "POLYNOMIAL (residual %s), so the hypothesis int phi = 0 is not used.  "
   "Review check 10 reached the same conclusion through S_0; this is the "
   "stronger statement and it is recorded as the round-2 strengthening" % br1,
   bool(br1 == 0))
ok("N1a2 the same bracket vanishes for P_2 as well (residual %s, degree %s): "
   "int P_2 phi dy = 0 for every Schwartz phi.  RECORDED AS AN OBSERVATION "
   "ONLY -- the round-2 payload claims this for P_1 and D_v and is not widened "
   "here, because widening the declared class is a scope change" % (br2, pdeg(br2)),
   bool(br2 == 0))
q1t = [row[:] for row in q1]
q1t[0][0] = sp.expand(q1t[0][0] + Y[0] ** 2)
brt = div_bracket(q1t, r1, s1)
ctrl("N1a-CTRL N1a has teeth: raising q_1[0][0] to quadratic degree (adding "
     "y_0^2) makes the bracket the nonzero constant %s, so the vanishing is a "
     "consequence of the affine degree and not an identity of the extraction"
     % brt, bool(brt != 0 and pdeg(brt) == 0))
ctrl("N1a-CTRL the bracket extraction itself is faithful: applied to the round-1 "
     "coefficients it reproduces s_1 = 0 and the constant terms it must "
     "reproduce, i.e. div_bracket(q1,r1,s1) equals the hand-computed "
     "sum_bn d_b d_n q_1bn - sum_b d_b r_1b",
     bool(div_bracket(q1, r1, sp.Integer(0))
          == sp.expand(sum(sp.diff(q1[b][n], Y[b], Y[n])
                           for b in range(4) for n in range(4))
                       - sum(sp.diff(r1[b], Y[b]) for b in range(4)))))

# --- N1b --------------------------------------------------------------------
# D_v = sum_bn (d_v q_bn) d_b d_n + sum_b (d_v r_b) d_b has CONSTANT
# coefficients on the affine-coefficient class and NO zeroth-order term, so its
# divergence bracket vanishes for the same reason and int D_v phi dy = 0 for
# every Schwartz phi.
gq1N, gr1N = dv_coeffs(q1, r1, V)
brD = div_bracket(gq1N, gr1N, sp.Integer(0))
ok("N1b int D_v phi dy = 0 for every Schwartz phi: the divergence bracket of "
   "D_v is zero (residual %s), D_v having constant coefficients and no "
   "zeroth-order term.  Together with N1a this is the pair of vanishing "
   "integrals the round-2 payload states at the L^2 clause" % brD,
   bool(brD == 0))
ctrl("N1b-CTRL N1b has teeth: giving D_v a zeroth-order term of coefficient 1 "
     "makes the bracket %s, so the vanishing comes from the absence of that "
     "term and not from the extraction" % div_bracket(gq1N, gr1N, sp.Integer(1)),
     bool(div_bracket(gq1N, gr1N, sp.Integer(1)) != 0))
gq2N, gr2N = dv_coeffs(q2, r2, V)
degDv2 = sorted({pdeg(gq2N[b][n]) for b in range(4) for n in range(4)})
ok("N1b2 D_v^{(2)}, the operator D_v built from the coefficients of P_2, has "
   "coefficients of degree %s (affine, NOT constant) and zero divergence "
   "bracket; this is the definition the round-2 payload now states explicitly "
   "(MINOR 3) and it agrees with review check 7" % degDv2,
   bool(degDv2 == [1] and div_bracket(gq2N, gr2N, sp.Integer(0)) == 0))

# --- N1c --------------------------------------------------------------------
# Numerical witness at three independent grid resolutions.  The bare Gaussian
# is NOT in S_0 (its Fourier transform at the origin is (2pi)^2 != 0), so it
# discriminates the hypothesis: int phi dy is large while int P_1 phi dy and
# int D_v phi dy stay at the rectangle-rule level.
def grid_pair(fl, spacing, radius):
    """[(integral estimate, L1 mass)] for a grid of 2*radius/spacing points per
    axis over [-radius, radius) and for the same grid with its origin shifted by
    half a spacing along every axis.  The estimate is the direct Riemann sum,
    which for a decaying integrand equals the FFT zero mode.  The two ORIGIN
    SHIFTS are the independent routes: a cancellation fixed by the grid would
    move with the origin, a true zero would not.  An earlier draft compared the
    Riemann sum against the FFT zero mode of the SAME array; those are
    algebraically identical, so that control could not fail -- a vacuous control
    of the item-117 class.  `fl` is passed in so that a 32^4 expression is not
    recompiled once per origin."""
    out = []
    for off in (0.0, spacing / 2.0):
        ax = np.arange(-radius + off, radius, spacing, dtype=float)
        g = np.meshgrid(*([ax] * 4), indexing="ij")
        h = np.asarray(fl(*g), dtype=float)
        out.append((float(np.sum(h)) * spacing ** 4,
                    float(np.sum(np.abs(h))) * spacing ** 4))
    return out


phS_N = (sum(Y[i] ** 2 for i in range(4)) - 4) * sp.exp(
    -sp.Rational(1, 2) * sum(Y[i] ** 2 for i in range(4)))
gB_N = sp.exp(-sp.Rational(1, 2) * sum(Y[i] ** 2 for i in range(4)))
# V is used EXACTLY as the rational vector.  Coercing it with sp.Integer
# truncates (sp.Integer(Rational(1,3)) == 0) and silently changes the
# translation direction; see the N4c-CTRL control, which reproduces that.
Vi_N = list(V)
gqN, grN = dv_coeffs(q1, r1, Vi_N)
P1phi_N = diff_apply(q1, r1, s1, phS_N)
Dvphi_N = dv_apply(gqN, grN, phS_N)
P1phiB_N = diff_apply(q1, r1, s1, gB_N)
DvphiB_N = dv_apply(gqN, grN, gB_N)
RADIUS = 8.0
GRIDZ = [(16, 1.0), (32, 0.5)]
CASES = ((P1phi_N, "p1"), (Dvphi_N, "dv"), (P1phiB_N, "p1b"), (DvphiB_N, "dvb"))
REL = {a: {} for _e, a in CASES}
ROUTE = {a: {} for _e, a in CASES}
PHIB = {}
for ng, st in GRIDZ:
    for ex, acc in CASES:
        (d0, m0), (d1, _m1) = grid_pair(sp.lambdify(Y, ex, "numpy"), st, RADIUS)
        REL[acc][st] = max(abs(d0), abs(d1)) / m0
        ROUTE[acc][st] = abs(d0 - d1) / m0
    (dB, mB), _ = grid_pair(sp.lambdify(Y, gB_N, "numpy"), st, RADIUS)
    PHIB[st] = abs(dB) / mB
WORST = {a: max(d.values()) for a, d in REL.items()}
WROUTE = max(max(d.values()) for d in ROUTE.values())
DMIN = min(PHIB.values())
print("  N1c: relative grid integral on [-%g,%g) at spacing %r ->"
      % (RADIUS, RADIUS, [s for _n, s in GRIDZ]))
for _n, st in GRIDZ:
    print("        st=%.1f  P_1 phi %.2e  D_v phi %.2e  P_1 phi (bare) %.2e"
          "  D_v phi (bare) %.2e  route %.2e  bare Gaussian %.2e"
          % (st, REL["p1"][st], REL["dv"][st], REL["p1b"][st], REL["dvb"][st],
             max(ROUTE["p1"][st], ROUTE["dv"][st], ROUTE["p1b"][st],
                 ROUTE["dvb"][st]), PHIB[st]))
# EVIDENCE CLASS.  NUM witness only.  The vanishing integrals are established
# EXACTLY by N1a and N1b (residual 0 on the divergence bracket) and the
# faithfulness of the (q, r, s) extraction EXACTLY by B3 and B4.  What this adds
# is a direct check that the two exact results concern the same operator as the
# one evaluated on a grid.  The threshold is the measured worst value times a
# stated factor of about 40, not a claim of exactness.
ok("N1c grid witness on [-%g,%g)^4 at spacings %r: the relative grid integral "
   "of P_1 phi and of D_v phi stays at or below %.1e / %.1e (bare Gaussian "
   "%.1e / %.1e), against %.1e for the bare Gaussian's own integral, which is "
   "its full L1 mass because the Gaussian is positive.  The bare Gaussian is "
   "NOT in S_0 -- its Fourier transform at the origin is (2pi)^2 -- so this "
   "discriminates the zero-mode hypothesis: the vanishing integrals of N1a/N1b "
   "are not a consequence of that hypothesis"
   % (RADIUS, RADIUS, [s for _n, s in GRIDZ], WORST["p1"], WORST["dv"],
      WORST["p1b"], WORST["dvb"], DMIN),
   bool(WORST["p1"] < 1e-4 and WORST["dv"] < 1e-4
        and WORST["p1b"] < 1e-4 and WORST["dvb"] < 1e-4 and DMIN > 1e-1))
ctrl("N1c-CTRL the residual is discretization error and not a nonzero integral: "
     "halving the spacing from %.1f to %.1f reduces the D_v phi relative "
     "integral from %.1e to %.1e, a factor of %.0e, and the P_1 phi relative "
     "integral stays below %.1e on both grids, while the bare Gaussian's own "
     "integral stays at %.1e and %.1e of its L1 mass on the two grids.  The "
     "D_v residual is the "
     "one that moves, because D_v phi is a pure second derivative of a "
     "Gaussian-scale field and its rectangle-rule aliasing is the largest of "
     "the four; P_1 phi carries polynomial coefficients that suppress it"
     % (GRIDZ[0][1], GRIDZ[1][1], REL["dv"][GRIDZ[0][1]], REL["dv"][GRIDZ[1][1]],
        REL["dv"][GRIDZ[0][1]] / max(REL["dv"][GRIDZ[1][1]], 1e-300),
        max(REL["p1"][GRIDZ[0][1]], REL["p1"][GRIDZ[1][1]]),
        PHIB[GRIDZ[0][1]], PHIB[GRIDZ[1][1]]),
     bool(REL["dv"][GRIDZ[1][1]] < REL["dv"][GRIDZ[0][1]] / 1e3
          and max(REL["p1"][GRIDZ[0][1]], REL["p1"][GRIDZ[1][1]]) < 1e-10
          and PHIB[GRIDZ[0][1]] > 1e-1 and PHIB[GRIDZ[1][1]] > 1e-1))
ctrl("N1c-CTRL2 the witness is not an artifact of one discretization: shifting "
     "the grid origin by half a spacing along every axis moves every integral "
     "estimate by at most %.1e of the L1 mass, on every grid and every function"
     % WROUTE, bool(WROUTE < 1e-4))
(_d1, _m1), _ = grid_pair(sp.lambdify(Y, P1phiB_N, "numpy"), GRIDZ[1][1], RADIUS)
(_d2, _m2), _ = grid_pair(sp.lambdify(Y, gB_N, "numpy"), GRIDZ[1][1], RADIUS)
ctrl("N1c-CTRL3 the discrimination is not marginal: at the finest grid "
     "|integral of P_1 phi| is %.1e of the L1 mass while |integral of the bare "
     "Gaussian| is %.1e of its own, a ratio of about %.0e"
     % (abs(_d1) / _m1, abs(_d2) / _m2, (abs(_d2) / _m2) / max(abs(_d1) / _m1, 1e-300)),
     bool(abs(_d1) / _m1 < 1e-9 and abs(_d2) / _m2 > 1e-1))

# --- N2 ---------------------------------------------------------------------
# The integrability exponent.  With (P_1 phi)^ (k) = O(|k|^alpha), alpha >= 1
# (which N1a supplies, since the transform vanishes at the origin), and
# L(k) >= lambda_min(K_w)|k|^2, the integrand of ||P_0^{-1}P_1 phi||^2 behaves
# like |k|^{2alpha-4} and the radial measure contributes r^3 dr, so the
# question is the convergence of int_0 r^{2alpha-1} dr, finite iff alpha > 0.
# Review check 10 quoted the alpha = 1 case, |k|^2/(c|k|^2)^2 = |k|^{-2}; that
# arithmetic is correct and is the worst case the vanishing integral supplies.
# Stated for general alpha it covers every alpha >= 1.
rr = sp.Symbol("rrN", positive=True)
EXP = {}
for a in (sp.Rational(1, 2), 1, sp.Rational(3, 2), 2, 3):
    EXP[str(a)] = sp.integrate(rr ** (2 * a - 1), (rr, 0, 1))
ok("N2 the radial integrability exponent: int_0^1 r^{2alpha-1} dr = %s for "
   "alpha = 1/2, 1, 3/2, 2, 3, all finite, so 1/L applied to a transform "
   "vanishing at the origin to order alpha >= 1 is square integrable near k = 0 "
   "in four dimensions.  Review check 10's alpha = 1 value %s is reproduced"
   % ({k: str(v) for k, v in EXP.items()}, EXP["1"]),
   bool(all(v.is_finite for v in EXP.values()) and EXP["1"] == sp.Rational(1, 2)))
for a in (0, -1, sp.Rational(-1, 2)):
    dv_ = sp.integrate(rr ** (2 * a - 1), (rr, 0, 1))
    ctrl("N2-CTRL alpha = %s diverges (sympy %s), so the exponent test is not "
         "vacuous: it fails exactly when the transform does NOT vanish at the "
         "origin" % (a, dv_), bool(dv_ in (sp.oo, sp.zoo)) or dv_.has(sp.oo))

# --- N3 ---------------------------------------------------------------------
# Why the zero-mode hypothesis is still needed for P_0^{-1} ALONE, and why the
# round-2 payload's L^2 clause is correctly about P_1 phi and D_v phi rather
# than about phi.  If phi_hat(0) != 0 then |phi_hat|^2/L^2 ~ |k|^{-4} near the
# origin and int |k|^{-4} d^4k = int dr/r diverges logarithmically.
cut = sp.Symbol("cutN", positive=True)
LOGDIV = sp.integrate(rr ** -1, (rr, cut, 8))
ok("N3 P_0^{-1} alone does NOT map Schwartz functions into L^2 when "
   "phi_hat(0) != 0: the radial integral int_cut^8 r^{-4} r^3 dr = %s, which "
   "diverges as cut -> 0+.  This is why the declared class carries the "
   "zero-mode hypothesis for P_0^{-1}, and why the L^2 clause of the round-2 "
   "payload is stated for P_1 phi and D_v phi -- whose transforms DO vanish at "
   "the origin by N1a/N1b -- and not for phi" % LOGDIV,
   bool(sp.limit(LOGDIV, cut, 0, "+") == sp.oo))
_FIN = sp.integrate(rr ** 1, (rr, cut, 8))
_LIMF = sp.limit(_FIN, cut, 0, "+")
ctrl("N3-CTRL N3 has teeth: the same integral with the measure of a transform "
     "vanishing to second order, int_cut^8 r^{2-4} r^3 dr = int_cut^8 r dr = "
     "%s, tends to the FINITE value %s as cut -> 0+, so the divergence recorded "
     "in N3 is caused by the nonzero zero mode and not by the radial measure"
     % (_FIN, _LIMF), bool(_LIMF.is_finite and _LIMF == 32))

# --- N4 ---------------------------------------------------------------------
# MINOR 6 / review check 11, re-derived here rather than quoted.  On the
# affine subclass a^l = c^l_0 + sum_m c^l_m y_m, so d a is constant and
# [a^l, phi]_star = i theta^{mn} c^l_m d_n phi has constant coefficients.
# Hence [a^l,[a^l,·]]_star is constant-coefficient, and
# [a^l,a^k]_star = i theta^{mn} c^l_m c^k_n is a CONSTANT, so the second term
# of P_2 annihilates everything.  P_2 is therefore constant-coefficient,
# d_v^2 q^{(2)} = 0 and Q_vv vanishes identically, and D_v^{(2)} vanishes too.
AAaff_N = sp.Matrix(4, 4, lambda l, k: star_comm(aAff[l], aAff[k], 2))
resN = []
for l in range(4):
    for k in range(4):
        closed = I * sum(THR[m, n] * sp.diff(aAff[l], Y[m]) * sp.diff(aAff[k], Y[n])
                         for m in range(4) for n in range(4))
        resN.append(sp.simplify(AAaff_N[l, k] - closed))
degAA = sorted({pdeg(AAaff_N[l, k]) for l in range(4) for k in range(4)})
ok("N4a on the affine subclass [a^l,a^k]_star = i theta_0^{mn} c^l_m c^k_n on "
   "16/16 components (residuals %s) and is of degree %s, i.e. CONSTANT: the "
   "second term of the recorded P_2 therefore annihilates every field"
   % (set(resN), degAA),
   bool(all(r == 0 for r in resN) and all(d in (0, -1) for d in degAA)))
ctrl("N4a-CTRL N4a discriminates: for the QUADRATIC dressing the same "
     "commutator is NOT constant on every component (degrees %s), so the "
     "constancy is a property of the affine subclass and not of the extraction"
     % sorted({pdeg(AA[l, k]) for l in range(4) for k in range(4)}),
     bool(any(pdeg(AA[l, k]) > 0 for l in range(4) for k in range(4))))


def p2_action_aff(f, nm=2):
    """Recorded P_2 (appH L4203-4206) on the affine dressing, scalar k = 3."""
    out = sp.Integer(0)
    for l in range(4):
        out += Wq[l] * star_comm(aAff[l], star_comm(aAff[l], f, nm), nm)
        out -= 2 * Wq[l] * star_comm(AAaff_N[l, 3], f, nm)
    return sp.expand(out)


q2a, r2a, s2a = diff_coeffs(p2_action_aff, 2)
degq2a = sorted({pdeg(q2a[b][n]) for b in range(4) for n in range(4)})
ok("N4b P_2 is CONSTANT-COEFFICIENT on the affine subclass: deg q^{(2)} = %s, "
   "deg r^{(2)} = %s, s^{(2)} = %s.  This is the clause the round-2 payload "
   "now states (MINOR 6), and it is what makes Q_vv and D_v^{(2)} vanish there"
   % (degq2a, sorted({pdeg(r2a[b]) for b in range(4)}), s2a),
   bool(all(d in (0, -1) for d in degq2a)
        and all(pdeg(r2a[b]) in (0, -1) for b in range(4))
        and pdeg(s2a) in (0, -1)))


def d2_coeffs(q, v):
    """partial_v^2 q_bn = v^T (Hess q_bn) v."""
    return [[sp.expand(sum(v[mu] * v[nu] * sp.diff(q[b][n], Y[mu], Y[nu])
                           for mu in range(4) for nu in range(4)))
             for n in range(4)] for b in range(4)]


VvN = list(V)
VvI = [sp.Integer(1), sp.Integer(1), sp.Integer(-1), sp.Integer(1)]
QA, QA2 = d2_coeffs(q2a, VvN), d2_coeffs(q2a, VvI)
Q2, Q22 = d2_coeffs(q2, VvN), d2_coeffs(q2, VvI)
nzA = sum(1 for b in range(4) for n in range(4) if QA[b][n] != 0)
nzA2 = sum(1 for b in range(4) for n in range(4) if QA2[b][n] != 0)
nz2 = sum(1 for b in range(4) for n in range(4) if Q2[b][n] != 0)
nz22 = sum(1 for b in range(4) for n in range(4) if Q22[b][n] != 0)
degQ2 = sorted({pdeg(Q2[b][n]) for b in range(4) for n in range(4)})
ok("N4c Q_vv vanishes IDENTICALLY on the affine subclass: partial_v^2 q^{(2)} "
   "is zero on 0/16 entries for BOTH translation vectors v = (1/3,-1/2,2/5,1) "
   "and v = (1,1,-1,1), while on the quadratic dressing it is nonzero on 16/16 "
   "and of degree %s for both, agreeing with pack F1 and with review check 7. "
   "So the round-2 payload's fourth statement and the corpus's affine criterion "
   "statement do not conflict (MINOR 6)" % degQ2,
   bool(nzA == 0 and nzA2 == 0 and nz2 == 16 and nz22 == 16 and degQ2 == [0]))
ctrl("N4c-CTRL the translation vector must be carried exactly: an earlier draft "
     "built it as [sp.Integer(x) for x in V], and sympy truncates a Rational to "
     "an Integer, sp.Integer(Rational(1,3)) = %s, so the vector silently became "
     "(0,0,0,1) and the quadratic count fell to 14/16.  The control reproduces "
     "the truncation and the pack uses the exact rational vector"
     % sp.Integer(V[0]), bool(sp.Integer(V[0]) == 0 and sp.Integer(V[1]) == 0))
gq2a, gr2a = dv_coeffs(q2a, r2a, V)
ok("N4d D_v^{(2)} vanishes identically on the affine subclass: both its "
   "coefficient families are zero on %d/16 and %d/4 entries"
   % (sum(1 for b in range(4) for n in range(4) if gq2a[b][n] != 0),
      sum(1 for b in range(4) if gr2a[b] != 0)),
   bool(all(gq2a[b][n] == 0 for b in range(4) for n in range(4))
        and all(gr2a[b] == 0 for b in range(4))))
ctrl("N4-CTRL N4c has teeth: the same partial_v^2 extraction applied to the "
     "quadratic dressing's q^{(2)} returns %d nonzero entries out of 16, so the "
     "affine zero is a property of the subclass" % nz2, bool(nz2 > 0))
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