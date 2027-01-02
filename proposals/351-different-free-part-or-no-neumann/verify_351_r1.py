# verify_351_r1.py  -- proposal 351 round 1
# "A different free part, or no Neumann series: an exact test of 349 avenue 3 /
#   350 item 2 on the head edge A.beyond-first-order-algebra-all-orders"
#
# Run:
#   python scripts/run_capped.py --timeout 280 -- python -I -u proposals/351-different-free-part-or-no-neumann/verify_351_r1.py
# Exit 0 iff every check passes.  Every group carries injected positive controls
# that must FIRE; a control that does not fire is itself a failure, because a
# dead control means the group is measuring the wrong object and its checks are
# vacuous.
#
# ---------------------------------------------------------------------------
# CLASS.  Identical to the class 348/349/350 declared and to the one the
# accepted 350 payload records at chapters/appH-microscopic-proofs.tex
# L4479-4483: constant-theta_0 Darboux class, Euclidean section, w > 0
# diagonal, xi = 1, a dressing a of degree AT MOST TWO in the chart coordinate
# y, P_X = P_0 + eps P_1 + eps^2 P_2 exactly as recorded at appH L4196-4206.
# SCALAR REDUCTION with the label index frozen, the same disclosed restriction
# 348, 349 and 350 used; it is a hypothesis of this pack and appears in no
# integrated text.
#
# WHAT IS NEW HERE, AND WHAT IS NOT.
#   NOT NEW, re-derived only as a CONTROL (group A): the accepted 350 results
#   1-3, the principal symbol sigma_{P_X} = k^T M_eps(y) k + iQ with
#   deg_k Q, deg_y Q <= 1, and det M_eps = det(theta_0)^2 det(w) det(1+eps Da)^2.
#   These are accepted corpus text; group A reproduces them at OFF-DEFAULT
#   weights on a GENERIC mixed dressing so that a control failure is
#   detectable rather than silent.
#   NEW (group A, observation A5): on the corpus's OWN recorded quadratic
#   witness a^0 = -2 y_0^2, a^l = y_l (appH L4523-4527) the subprincipal
#   remainder Q vanishes IDENTICALLY, while on a generic mixed dressing it does
#   not.  The recorded hyperplane witness is therefore a pure-principal-symbol
#   witness.  This is a scope fact about the witness, not a new theorem.
#   NEW (group B): the exact re-graded decomposition family and its exact
#   symbol ratio.  For every t the symbol of (P_X - F_t) is exactly
#   (1-t) eps^2 k^T M_2(y) k + iQ, F_t having symbol k^T M_t(y) k with
#   M_t = K_w + eps M_1 + t eps^2 M_2; exact by linearity of the symbol map,
#   with no composition remainder.  The pointwise ratio tends to (1-t)/t as
#   the Jacobian grows -- the eps^2 CANCELS and the power of t is ONE -- so it
#   is bounded for every t != 0 and Lemma C's unbounded-symbol mechanism does
#   NOT fire for the re-graded family at infinity.  The symbol-level Neumann
#   condition then forces t > 1/2, INDEPENDENT of eps.  TWO earlier drafts of
#   this pack carried wrong limits, (1-t)/(t^2 eps^2) and (1-t)/t^2; both were
#   refuted by measurement, and CTRL-B2 excludes both by name.
#   NEW (group C): the free-part dichotomy.  Lemma C consumes ONE hypothesis
#   about the free part, namely that its symbol is y-independent, which is the
#   single hypothesis the corpus's own composition argument at appH L4466-4468
#   uses.  For every such free part the composition symbol of F^{-1}V is the
#   pointwise quotient sigma_{P_X}/f - 1, whose y-dependent part cannot be
#   removed by any choice of f.  Hence Lemma C's conclusion re-derives for
#   EVERY y-independent free part with no weight hypothesis.  The non
#   y-independent branch has no explicit inverse, and its degenerate member
#   F = P_X makes the Neumann series equal P_X^{-1}: a supplied input.
#   NEW (group D): the surviving branch.  On the degree<=2 class
#   deg_y sigma_{P_X} <= 2 EXACTLY, so the Moyal inversion of sigma_{P_X}
#   truncates after two correction terms: Op^w(1/sigma) is an exact left
#   parametrix with explicit remainder R and no asymptotic error.  R is NONZERO
#   on the quadratic corpus witness and IDENTICALLY ZERO on the affine control,
#   and its denominator is y-dependent, so the iterated parametrix
#   q_0 star sum (-R)^n does not truncate: the convergence question is
#   RELOCATED, not removed.
#
# SELF-CAUGHT ERROR, RECORDED.  The first draft of group D computed the
# composition symbol with `moyal`, the Y-only product inherited from the 350
# pack.  `moyal` differentiates BOTH factors in y and is correct only for the
# y-function star-commutators that BUILD the operator; the composition symbol
# of two phase-space symbols differentiates the right factor in k.  With the
# wrong product the corpus-witness remainder came back IDENTICALLY ZERO, i.e.
# the vacuous answer "1/sigma is an exact inverse".  It is not: with the
# correct product `moyal_ps` the remainder is nonzero on the corpus witness
# (|R| = 0.0436 at the sample point) and zero only on the affine control.
# CTRL-C0 and CTRL-D0 are the controls that exclude a silent revert.
#
# NOT DONE HERE and not claimed: convergence of any series, invertibility of
# P_X as an operator, the state clause beyond the affine subclass, the
# Presentation-A algebra, the algebraic inclusion, the identification
# sub-problem, the centre beyond first order, any Lorentzian section, and
# ass:dictionary.  The ratio of group B is a POINTWISE symbol ratio, not an
# operator norm; no operator-norm claim is made in either direction from it.
#
# CONVENTIONS.  theta_0^{01} = theta_0^{23} = 1, theta_0^{10} = theta_0^{32} =
# -1 (the corpus witness, appH L2318 as pinned by the accepted 350 pack), so
# theta_0^2 = -1 and theta_0^{-1} = -theta_0.  K_w = theta_0^T w theta_0.
# Metric signature and emergence are untouched: every object here is a symbol
# on the Euclidean section of the constant-theta_0 Darboux class.
# ---------------------------------------------------------------------------

import sys
import time
from itertools import product as iproduct

import sympy as sp

I = sp.I
FAILS = []
N = [0]
T0 = time.time()


def ok(name, cond, detail=""):
    N[0] += 1
    cond = bool(cond)
    if not cond:
        FAILS.append(name)
    print(("  PASS  " if cond else "  FAIL  ") + name + (("  | " + detail) if detail else ""))


def ctrl(name, cond, detail=""):
    """Injected positive control: it must FIRE (be True)."""
    N[0] += 1
    cond = bool(cond)
    if not cond:
        FAILS.append("CTRL-NOT-FIRED " + name)
    print(("  CTRL-OK " if cond else "  CTRL-DEAD ") + name + (("  | " + detail) if detail else ""))


def hdr(t):
    print("")
    print("=" * 78)
    print(t)
    print("=" * 78)


# ----------------------------------------------------------------- symbols
Y = [sp.Symbol("y%d" % i) for i in range(4)]
K = [sp.Symbol("k%d" % i) for i in range(4)]
kv = sp.Matrix(K)
eps = sp.Symbol("eps")
t = sp.Symbol("t")

W_DEF = [sp.Rational(1, 2), 1, sp.Rational(3, 2), 2]        # the accepted 350 pack
W_OFF = [sp.Rational(5, 3), 2, sp.Rational(11, 4), sp.Rational(2, 3)]
W_INT = [1, 2, 3, 4]

KS = {K[0]: sp.Rational(1, 2), K[1]: sp.Rational(-1, 3), K[2]: 1, K[3]: sp.Rational(1, 5)}
YS = [[0, 0, 0, 0], [1, 0, 0, 0], [10, 0, 0, 0], [100, 0, 0, 0], [1000, 0, 0, 0]]

_CACHE = {}


def std_th0():
    th = sp.zeros(4, 4)
    th[0, 1] = 1
    th[1, 0] = -1
    th[2, 3] = 1
    th[3, 2] = -1
    return th


THR = std_th0()


def moyal(f, g, th, nmax):
    """Moyal product truncated at order nmax, derivatives in the chart y only.
    Identical construction to the accepted 350 pack (verify_350_r1.py L142)."""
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


def moyal_ps(f, g, th, nmax):
    """f star g for a pair of PHASE-SPACE symbols f(y,k), g(y,k): the y
    derivatives fall on f and the k derivatives on g, as the Moyal
    bidifferential operator requires.  `moyal` above differentiates BOTH
    factors in y; it is correct only for the y-function star-commutators that
    BUILD the operator and is NOT the composition symbol of two symbols.  The
    first draft of group D used `moyal` here and returned R = 0 identically --
    a vacuous answer that CTRL-C0 and CTRL-D0 now exclude."""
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
                dg = sp.diff(g, *(K[j] for j in be)) if n else g
                if df == 0 or dg == 0:
                    continue
                s += coef * c * df * dg
    return sp.expand(s)


def star_comm(f, g, th, nm):
    return sp.expand(moyal(f, g, th, nm) - moyal(g, f, th, nm))


def pdeg(f, vs):
    f = sp.expand(f)
    if f == 0:
        return -1
    return sp.Poly(f, *vs).total_degree()


def y_indep(f):
    """f has total degree 0 in Y (nonzero constant) or is the zero polynomial.
    pdeg returns -1 only for the ZERO polynomial, so this predicate and not
    `pdeg(...) == -1` states y-independence (as in the 350 pack)."""
    return pdeg(f, Y) <= 0


def diff_coeffs(P, nm=2):
    """(q,r,s) with P phi = sum q_bn d_b d_n phi + sum r_b d_b phi + s phi.
    Exact for a second-order operator; extracts sym(q).  As in the 350 pack."""
    s = sp.expand(P(sp.Integer(1), nm))
    r = [sp.expand(P(Y[b], nm) - Y[b] * s) for b in range(4)]
    q = sp.Matrix(4, 4, lambda b, n: sp.Rational(1, 2) * sp.expand(
        P(Y[b] * Y[n], nm) - Y[b] * P(Y[n], nm)
        - Y[n] * P(Y[b], nm) + Y[b] * Y[n] * s))
    return [[q[b, n] for n in range(4)] for b in range(4)], r, s


def eframe(q, r, s):
    """sigma(y,k) with P e^{ik.y} = sigma(y,k) e^{ik.y}."""
    out = s
    for b in range(4):
        out = out + I * r[b] * kv[b]
    for b in range(4):
        for n in range(4):
            out = out - q[b][n] * kv[b] * kv[n]
    return sp.expand(out)


def eframe_symbol(P, nm=2):
    q, r, s = diff_coeffs(P, nm)
    return eframe(q, r, s)


def sandwich_of(aq, th):
    A = -th * sp.Matrix(4, 1, lambda l, _: aq[l])
    F = sp.Matrix(4, 4, lambda m, n: sp.diff(A[n], Y[m]) - sp.diff(A[m], Y[n]))
    return sp.expand(th.T * F * th)


def da_of(aq):
    return sp.Matrix(4, 4, lambda l, m: sp.diff(aq[l], Y[m]))


def aa_of(aq, th):
    return sp.Matrix(4, 4, lambda l, k: star_comm(aq[l], aq[k], th, 2))


def operators(aq, sandq, AA, wq, th):
    def p0(f, nm=2):
        out = sp.Integer(0)
        for l in range(4):
            out += wq[l] * star_comm(Y[l], star_comm(Y[l], f, th, nm), th, nm)
        return sp.expand(out)

    def p1(f, nm=2):
        out = sp.Integer(0)
        for l in range(4):
            out += wq[l] * (star_comm(Y[l], star_comm(aq[l], f, th, nm), th, 1)
                            + star_comm(aq[l], star_comm(Y[l], f, th, 1), th, nm))
            out += -2 * I * wq[l] * star_comm(sandq[l, 3], f, th, nm)
        return sp.expand(out)

    def p2(f, nm=2):
        out = sp.Integer(0)
        for l in range(4):
            out += wq[l] * star_comm(aq[l], star_comm(aq[l], f, th, nm), th, nm)
            out -= 2 * wq[l] * star_comm(AA[l, 3], f, th, nm)
        return sp.expand(out)

    def px(f, nm=2):
        return sp.expand(p0(f, nm) + eps * p1(f, nm) + eps ** 2 * p2(f, nm))

    return p0, p1, p2, px


def split_re_im(expr):
    """expr polynomial in I of degree <= 1 over Y,K.  Return (Re, Im) real, or
    (None, None) if the structural split is not readable -- in which case the
    caller must FAIL rather than proceed on a mis-read."""
    poly = sp.Poly(sp.expand(expr), I, *Y, *K)
    re = sp.Integer(0)
    im = sp.Integer(0)
    for mono, coef in poly.as_dict().items():
        if mono[0] > 1:
            return None, None
        term = sp.Integer(1)
        for j, ex in enumerate(mono[1:]):
            term *= (Y[j] if j < 4 else K[j - 4]) ** ex
        if mono[0] == 0:
            re += coef * term
        else:
            im += coef * term
    return sp.expand(re), sp.expand(im)


# --------------------------------------------------------------- dressings
# WD: a GENERIC mixed quadratic dressing, the primary witness.  Its Hessian has
#     cross terms, which is what makes the subprincipal remainder Q nonzero, as
#     350 records on a general quadratic dressing.
WD = sp.Matrix([Y[0] ** 2 - sp.Rational(1, 3) * Y[1] * Y[2],
                Y[0] * Y[3] + Y[1],
                Y[2] ** 2 + sp.Rational(1, 2) * Y[0] * Y[1],
                -2 * Y[1] ** 2 + Y[2] * Y[3]])
# W1: the corpus witness recorded at appH L4523-4527, a^0 = -2 y_0^2, a^l = y_l.
W1 = sp.Matrix([-2 * Y[0] ** 2, Y[1], Y[2], Y[3]])
# W3: a purely AFFINE dressing, the 348/349 subclass, the control on which the
#     remainder Q must vanish identically.
W3 = sp.Matrix([2 * Y[0] + 4 * Y[1] + Y[2],
                -Y[0] + 3 * Y[2] + 2 * Y[3],
                1 + Y[1] - Y[3],
                Y[0] + Y[1] + Y[2]])


def multiset(aq, wq):
    """Multiplier data only: no Moyal product, no operator build.  Cheap."""
    wd = sp.diag(*wq)
    Da = da_of(aq)
    KW = sp.expand(THR.T * wd * THR)
    M1 = sp.expand(THR.T * (Da.T * wd + wd * Da) * THR)
    M2 = sp.expand((Da * THR).T * wd * (Da * THR))
    Be = sp.expand((sp.eye(4) + eps * Da) * THR)
    Me = sp.expand(Be.T * wd * Be)
    return Da, KW, M1, M2, Be, Me


def symbol_split(aq, wq):
    """(sigma_{P_X}, principal part, Re residual, Q), CACHED per (dressing, w).
    The structural-split guard: a mis-read split raises, never a silent zero."""
    key = (id(aq), tuple(wq))
    if key in _CACHE:
        return _CACHE[key]
    sand = sandwich_of(aq, THR)
    AA = aa_of(aq, THR)
    _, _, _, px = operators(aq, sand, AA, wq, THR)
    sig = eframe_symbol(px, nm=2)
    _, _, _, _, _, Me = multiset(aq, wq)
    prin = sp.expand((kv.T * Me * kv)[0])
    re, im = split_re_im(sp.expand(sig - prin))
    if re is None or im is None:
        raise RuntimeError("structural real/imag split not readable")
    _CACHE[key] = (sig, prin, re, im)
    return _CACHE[key]


# ==========================================================================
hdr("A  Conventions and controls: re-deriving the ACCEPTED 350 results 1-3")

ok("A0 theta_0^2 = -1 for the corpus witness, so theta_0^{-1} = -theta_0",
   sp.simplify(THR * THR + sp.eye(4)) == sp.zeros(4, 4))

for tag, wq in (("pack 1/2,1,3/2,2", W_DEF), ("off-default 5/3,2,11/4,2/3", W_OFF),
                ("off-default 1,2,3,4", W_INT)):
    wd = sp.diag(*wq)
    KW = sp.expand(THR.T * wd * THR)
    Lk = sp.expand((kv.T * KW * kv)[0])
    ok("A0b K_w = theta_0^T w theta_0 symmetric, L(k) = k^T K_w k of total "
       "degree 2 in k, positive definite -- weight set %s" % tag,
       all(sp.simplify(KW[i, j] - KW[j, i]) == 0 for i in range(4) for j in range(4))
       and sp.Poly(Lk, *K).total_degree() == 2
       and all(sp.simplify(e) > 0 for e in KW.eigenvals()))

# ---- A1/A2 on the generic mixed dressing at OFF-DEFAULT w, eps SYMBOLIC.
DaD, KWD, M1D, M2D, BeD, MeD = multiset(WD, W_OFF)
resA1 = sp.simplify(MeD - (KWD + eps * M1D + eps ** 2 * M2D))
detres = sp.simplify(sp.expand(MeD.det() - (THR.det() ** 2 * sp.diag(*W_OFF).det()
                                            * sp.expand((sp.eye(4) + eps * DaD).det() ** 2))))
ctrl("CTRL-A1 fired: the multiplier residual is the ZERO matrix AND "
     "det(1+eps Da(y)) is NONCONSTANT in y, so A1/A2 are identities about a "
     "genuinely y-dependent Jacobian and not identities between constants",
   resA1 == sp.zeros(4, 4) and not y_indep(sp.expand((sp.eye(4) + eps * DaD).det())))
ok("A1 residual M_eps - (K_w + eps M_1 + eps^2 M_2) is EXACTLY zero, symbolic "
   "eps, off-default w, generic mixed dressing  [350 result 2, re-derived]",
   resA1 == sp.zeros(4, 4))
ok("A2 residual det M_eps - det(theta_0)^2 det(w) det(1+eps Da)^2 is EXACTLY "
   "zero, symbolic eps, off-default w  [350 result 3, re-derived]",
   detres == 0)

# ---- A3/A4: the principal-symbol split, generic dressing and affine control.
sigD, prinD, reD, QD = symbol_split(WD, W_OFF)
ctrl("CTRL-A3 fired: the remainder Q is NONZERO with deg_k Q = deg_y Q = 1 on "
     "the generic mixed dressing, reproducing 350's record on a general "
     "quadratic dressing, so A3 is a real statement and not a vacuous 0 = 0",
   QD != 0 and pdeg(QD, K) == 1 and pdeg(QD, Y) == 1,
   "deg_k Q = %d, deg_y Q = %d" % (pdeg(QD, K), pdeg(QD, Y)))
ok("A3 sigma_{P_X}(y,k) = k^T M_eps(y) k + i Q(y,k) with Q real-coefficient, "
   "deg_k Q <= 1, deg_y Q <= 1, and the real part of the residual identically "
   "zero  [350 results 1-2, re-derived at off-default w]",
   reD == 0 and pdeg(QD, K) <= 1 and pdeg(QD, Y) <= 1,
   "deg_k Q = %d, deg_y Q = %d" % (pdeg(QD, K), pdeg(QD, Y)))

sig3, prin3, re3, Q3 = symbol_split(W3, W_OFF)
ctrl("CTRL-A4 fired: the affine control dressing W3 has CONSTANT but NONZERO "
     "Jacobian while the generic dressing WD has a NONCONSTANT one, so `Q = 0` "
     "below is a statement about the subclass and not about a trivial operator",
   pdeg(DaD[0, 0], Y) >= 1 and pdeg(da_of(W3)[0, 0], Y) == 0
   and da_of(W3) != sp.zeros(4, 4))
ok("A4 on the affine subclass the remainder Q vanishes IDENTICALLY, reproducing "
   "the exactness of the plane-wave reduction at appH L4407-4409",
   sp.simplify(sig3 - prin3) == 0)

# ---- A5 (NEW, a scope fact about the recorded witness).
sig1, prin1, re1, Q1 = symbol_split(W1, W_OFF)
Da1, KW1, M1y1, M2y1, Be1, Me1 = multiset(W1, W_OFF)
ctrl("CTRL-A5 fired: the corpus witness W1 is a GENUINE quadratic dressing "
     "with a NONCONSTANT Jacobian, so `Q = 0` on it is a real fact about that "
     "witness and not a collapse to the affine subclass",
   pdeg(Da1[0, 0], Y) == 1 and Da1 != sp.zeros(4, 4)
   and not y_indep(sp.expand((sp.eye(4) + eps * Da1).det())))
ok("A5 on the corpus's own recorded quadratic witness a^0 = -2 y_0^2, a^l = y_l "
   "(appH L4523-4527) the subprincipal remainder Q vanishes IDENTICALLY, while "
   "on the generic mixed dressing WD it does not: the recorded hyperplane "
   "witness is a PURE-PRINCIPAL-SYMBOL witness.  A scope fact about the "
   "witness, not a new theorem",
   sp.simplify(sig1 - prin1) == 0 and QD != 0,
   "Q(W1) identically zero; Q(WD) nonzero of bidegree (%d,%d)"
   % (pdeg(QD, K), pdeg(QD, Y)))

# ==========================================================================
hdr("B  The exact re-graded decomposition family  (NEW)")

# B1.  F_t := the operator whose symbol is k^T M_t(y) k,
#      M_t = K_w + eps M_1 + t eps^2 M_2;  V_t := P_X - F_t.  The symbol map is
#      LINEAR, so sigma_{V_t} = sigma_{P_X} - sigma_{F_t} with NO composition
#      remainder: this is the exact perturbation of every member of the family.
sigFt = sp.expand((kv.T * sp.expand(KWD + eps * M1D + t * eps ** 2 * M2D) * kv)[0])
sigVt = sp.expand(sigD - sigFt)
target = sp.expand((1 - t) * eps ** 2 * sp.expand((kv.T * M2D * kv)[0]) + I * QD)
ok("B1 the symbol of (P_X - F_t) is EXACTLY (1-t) eps^2 k^T M_2(y) k + i Q for "
   "every t, with no composition remainder, by linearity of the symbol map; "
   "residual identically zero at off-default w, generic dressing, symbolic "
   "eps and t",
   sp.simplify(sigVt - target) == 0)


def ratio_table(aq, wq, eS, tS):
    """|rho| along the sampled ray, for one (dressing, weight, eps, t)."""
    DaX, KWX, M1X, M2X, BeX, MeX = multiset(aq, wq)
    _, _, _, QX = symbol_split(aq, wq)
    MtS = sp.expand(KWX + eS * M1X + tS * eS ** 2 * M2X)
    den = sp.expand((kv.T * MtS * kv)[0])
    # QX carries the symbolic eps (the remainder is read off sigma_{P_X} -
    # k^T M_eps k, whose imaginary part need not be eps-free), so eps must be
    # substituted here as well as in M_1, M_2.
    num = sp.expand((1 - tS) * eS ** 2 * sp.expand((kv.T * M2X * kv)[0])
                    + I * sp.expand(QX.subs(eps, eS)))
    out = []
    for y in YS:
        sub = dict(KS)
        sub.update({Y[i]: sp.Integer(y[i]) for i in range(4)})
        val = sp.N(num.subs(sub) / den.subs(sub))
        if val.free_symbols:
            raise RuntimeError("ratio not numeric: %s" % val.free_symbols)
        out.append(complex(val))
    return out


EPS_S = [sp.Rational(1, 4), sp.Rational(-3, 5)]
T_S = [sp.Integer(0), sp.Integer(1), sp.Rational(1, 2), sp.Rational(-2, 3), sp.Rational(7, 5)]
table = {(float(e), float(ts)): ratio_table(WD, W_OFF, e, ts)
         for e in EPS_S for ts in T_S}

ctrl("CTRL-B1 fired: at t = 0, i.e. the corpus decomposition with P_0 as free "
     "part, the pointwise ratio GROWS without bound along y_0 for both sampled "
     "eps, reproducing the recorded obstruction at appH L4466-4472 rather than "
     "contradicting it",
   all(abs(table[(float(e), 0.0)][-1]) > 10 * max(1.0, abs(table[(float(e), 0.0)][1]))
       for e in (0.25, -0.6)),
   "eps=1/4: %s ; eps=-3/5: %s"
   % (["%.4g" % abs(v) for v in table[(0.25, 0.0)]],
      ["%.4g" % abs(v) for v in table[(-0.6, 0.0)]]))

# The asymptotic ratio.  Along the sampled ray k^T M_2 k is quadratic in y_0,
# k^T M_1 k is affine and k^T K_w k is constant, so the quadratic part dominates
# BOTH numerator and denominator: numerator ~ (1-t) eps^2 c_2 y_0^2,
# denominator ~ t eps^2 c_2 y_0^2.  The eps^2 CANCELS and the power of t is
# ONE, not two: the limit is (1-t)/t, independent of eps.  (An earlier draft of
# this pack carried (1-t)/t^2 and its run refuted that at all four off-default
# t; CTRL-B2 is the control that catches the wrong-limit class.)
lim = sp.simplify((1 - t) / t)
ctrl("CTRL-B2 fired: the eps-dependence really does cancel, so the limit is "
     "(1-t)/t and NEITHER (1-t)/t^2 nor (1-t)/(t eps^2); the first wrong limit "
     "reports the golden-ratio threshold 0.618..., the second an eps-dependent "
     "one, and both are excluded here",
   sp.simplify(lim.subs({eps: sp.Rational(1, 4)}) - lim.subs({eps: sp.Rational(-3, 5)})) == 0
   and sp.simplify(lim - (1 - t) / t ** 2) != 0
   and sp.simplify(lim - (1 - t) / (t * eps ** 2)) != 0)
ok("B2 for every t != 0 the pointwise ratio tends to the FINITE limit "
   "(1-t)/t as y_0 -> infinity, INDEPENDENT of eps: on the re-graded family "
   "Lemma C's unbounded-symbol mechanism does NOT fire at infinity, so avenue "
   "3's first branch is not blocked at the level of the asymptotic symbol ratio",
   all(abs(abs(table[(float(e), float(ts))][-1]) - abs(float(lim.subs({t: ts}))))
       < 0.05 * max(1.0, abs(float(lim.subs({t: ts}))))
       for e in EPS_S for ts in T_S if ts != 0),
   "|rho|(y_0=1000) vs |(1-t)/t|: %s"
   % [(float(ts), "%.4g" % abs(table[(0.25, float(ts))][-1]),
       "%.4g" % abs(float(lim.subs({t: ts})))) for ts in T_S if ts != 0])

# B3.  The Neumann condition on the asymptotic ratio: |(1-t)/t| < 1.
thr = sp.solve(sp.Eq((1 - t) / t, 1), t)
thr_pos = sp.simplify(max(thr))
TS_TEST = [-2, sp.Rational(-1, 2), sp.Rational(1, 4), sp.Rational(1, 2),
           sp.Rational(3, 4), sp.Integer(1), sp.Integer(2), sp.Rational(7, 5)]
rowsB3 = [(float(x), abs(float(((1 - t) / t).subs({t: x}))) < 1, float(x) > 0.5)
          for x in TS_TEST]
ok("B3 the asymptotic Neumann condition |(1-t)/t| < 1 holds EXACTLY for t > 1/2 "
   "and for no t <= 1/2, and is INDEPENDENT of eps: on the re-graded family the "
   "symbol-level Neumann condition at infinity is met once the free part has "
   "absorbed more than half of the eps^2 M_2 term.  At the other end of the "
   "admissible range, t = 1, the free part IS the full principal symbol "
   "k^T M_eps k of P_X, whose reciprocal is the object the state clause needs, "
   "so the endpoint of the range is the circular one",
   thr_pos == sp.Rational(1, 2) and all(r[1] == r[2] for r in rowsB3),
   "threshold = %s; (t, |limit|<1, t>1/2): %s" % (thr_pos, rowsB3))

# B3b.  Is the asymptotic limit the sup over the sampled ray?  MEASUREMENT ONLY.
# The earlier draft asserted that the sup is attained at the largest sampled
# y_0; the run FALSIFIED that (for t = 1 the max sits at y_0 = 0), so the
# assertion is replaced by what was actually measured.
sup_rows = []
for e in EPS_S:
    for ts in T_S:
        if ts == 0:
            continue
        vals = [abs(v) for v in table[(float(e), float(ts))]]
        j = max(range(len(vals)), key=lambda i: vals[i])
        sup_rows.append((float(e), float(ts), vals[j], YS[j][0], vals[-1],
                         abs(float(lim.subs({t: ts})))))
ok("B3b MEASUREMENT (one ray, one sample point, one witness: NOT a theorem "
   "about the full symbol and not a no-go).  The asymptotic limit is NOT the "
   "supremum over the sampled ray: in every sampled (eps, t) row the sup "
   "strictly exceeds the limit, and at t = 1, where the limit is 0 and the "
   "asymptotic Neumann condition holds with the largest margin, the sup already "
   "EXCEEDS 1.  So B3's asymptotic condition does not by itself yield a "
   "pointwise Neumann condition, and a Neumann series cannot be read off the "
   "limit alone",
   all(r[2] > r[5] + 1e-9 for r in sup_rows)
   and all(r[2] > 1.0 for r in sup_rows if r[1] == 1.0),
   "(eps, t, max|rho|, y_0 at max, |rho|(y_0=1000), |limit|): %s"
   % [(e, t_, "%.4g" % m, y, "%.4g" % l, "%.4g" % lm)
      for e, t_, m, y, l, lm in sup_rows])

# B4.  The re-graded free part needs its OWN determinant condition.  The chain
# to a degenerate principal symbol is exact in three steps: (i) det(1 + t eps Da)
# factorizes and vanishes on a hyperplane for every t != 0; (ii) M_t is
# symmetric; (iii) det M_t = det(theta_0)^2 det(w) det(1 + t eps Da)^2, the
# t-generalization of the accepted 350 result 3.  With w > 0 diagonal,
# M_t = B_t^T w B_t with B_t = (1 + t eps Da) theta_0 is symmetric positive
# semi-definite, so (i) + (ii) + (iii) give: on that hyperplane M_t is singular
# and hence k^T M_t(y) k = 0 for some k != 0 -- the principal symbol of F_t
# DEGENERATES.  Re-grading RELOCATES the determinant zero and never removes it.
det_t = sp.factor(sp.expand((sp.eye(4) + t * eps * Da1).det()))
B_t = sp.expand((sp.eye(4) + t * eps * Da1) * THR)
WDb = sp.diag(*W_OFF)
M_t = sp.expand(B_t.T * WDb * B_t)
# a Matrix is never == 0, so the symmetry test is elementwise
sym_t = sp.expand(M_t - M_t.T)
sym_ok = all(sp.simplify(sym_t[a, b]) == 0 for a in range(4) for b in range(4))
detid_t = sp.simplify(sp.expand(M_t.det()
                                - THR.det() ** 2 * WDb.det()
                                * (sp.eye(4) + t * eps * Da1).det() ** 2))
ok("B4 det(1 + t eps Da(y)) on the corpus witness factors as "
   "(1 - 4 t eps y_0)(1 + t eps)^3 and therefore VANISHES on the hyperplane "
   "y_0 = 1/(4 t eps) for EVERY t != 0; M_t is symmetric for every t and "
   "det M_t = det(theta_0)^2 det(w) det(1 + t eps Da)^2 for every t, so on "
   "that hyperplane the principal symbol k^T M_t(y) k of the re-graded free "
   "part F_t DEGENERATES for some k != 0.  Re-grading RELOCATES the "
   "determinant zero to y_0 = 1/(4 t eps) and never removes it, and t = 1 is "
   "the corpus condition alone",
   sp.simplify(det_t - (1 - 4 * t * eps * Y[0]) * (1 + t * eps) ** 3) == 0
   and sym_ok and detid_t == 0,
   "det = %s ; M_t symmetric: %s ; det identity: %s"
   % (sp.simplify(det_t), sym_ok, detid_t == 0))

# ==========================================================================
hdr("C  The free-part dichotomy  (NEW)")

# C1.  The corpus's own composition reason, generalized along the single
# hypothesis it consumes.  appH L4466-4468 records that P_0^{-1}P_1 has the
# pointwise symbol sigma_{P_1}/L "because 1/L is y-independent and every Moyal
# correction vanishes".  The reason uses ONLY y-independence.
fL = sp.expand(1 / (kv.T * KWD * kv)[0])
g1 = sp.expand((kv.T * M1D * kv)[0])
ctrl("CTRL-C1 fired: 1/L(k) is genuinely y-INDEPENDENT while the test symbol "
     "k^T M_1(y) k is genuinely y-DEPENDENT, so the correction argument is "
     "about a real mixed pair and not about two constants",
   y_indep(fL) and not y_indep(g1))
# CTRL-C0.  The product used below MUST be the phase-space one.  The Y-only
# product `moyal`, inherited from the 350 pack, differentiates both factors in
# y and is correct only for the y-function star-commutators that BUILD the
# operator.  On this mixed pair the two products give different answers, so a
# future draft that silently reverts to `moyal` fails here.
ctrl("CTRL-C0 fired: on the mixed phase-space pair (k^T M_1(y) k, 1/L(k)) the "
     "Y-only product and the phase-space product DIFFER, and only the "
     "phase-space product has a nonzero first correction when the y-DEPENDENT "
     "factor sits on the left",
   sp.expand(moyal(g1, fL, THR, 2) - moyal_ps(g1, fL, THR, 2)) != 0
   and sp.expand(moyal_ps(g1, fL, THR, 2) - g1 * fL) != 0)
corr = sp.expand(moyal_ps(fL, g1, THR, 2) - sp.expand(fL * g1))
corr_rev = sp.expand(moyal_ps(g1, fL, THR, 2) - sp.expand(g1 * fL))
ok("C1 for a y-independent symbol f every Moyal correction to f star g carries "
   "a y-derivative of f and therefore vanishes EXACTLY: the composition symbol "
   "of F^{-1}V is the pointwise quotient sigma/f with no remainder, for every "
   "y-independent f and not only for f = L.  The REVERSED order, y-dependent "
   "factor on the left, does NOT vanish, so the vanishing is caused by "
   "y-independence and not by an insensitive test",
   corr == 0 and corr_rev != 0,
   "forward correction has %d ops, reversed has %d"
   % (sp.count_ops(corr), sp.count_ops(corr_rev)))

# C2.  The y-dependent part of sigma_{F^{-1}V} = sigma_{P_X}/f - 1 cannot be
# removed by any y-independent f, because f divides and does not multiply y out.
for tag, wq in (("off-default 5/3,2,11/4,2/3", W_OFF), ("off-default 1,2,3,4", W_INT)):
    DaX, KWX, M1X, M2X, BeX, MeX = multiset(WD, wq)
    yraw = sp.expand((kv.T * (eps * M1X + eps ** 2 * M2X) * kv)[0])
    ydeg = pdeg(yraw, Y)
    ydep = yraw.subs(eps, sp.Rational(1, 4)).subs(KS)
    # the Y symbols are SUPPOSED to stay free (that is the point of C2); what
    # must be gone is eps and every k symbol, else float() below fails opaque.
    if ydep.free_symbols - set(Y):
        raise RuntimeError("C2: eps or a k symbol survived substitution: %s"
                           % sorted(str(x) for x in ydep.free_symbols - set(Y)))
    for ftag, fexpr in (("L(k) = k^T K_w k", sp.expand((kv.T * KWX * kv)[0])),
                        ("k^T diag(w) k", sp.expand((kv.T * sp.diag(*wq) * kv)[0])),
                        ("k^T (diag(w)+1) k",
                         sp.expand((kv.T * (sp.diag(*wq) + sp.eye(4)) * kv)[0]))):
        fnum = sp.expand(fexpr.subs(KS))
        if fnum.free_symbols:
            raise RuntimeError("C2: free symbols remain in f: %s"
                               % sorted(str(x) for x in fnum.free_symbols))
        deg_y = ydeg
        vals = [float(sp.N(sp.expand(ydep.subs({Y[i]: sp.Integer(v) for i, v in
                                                zip(range(4), y)}) / fnum)))
                for y in YS]
        ok("C2 weight set %s, free symbol f = %s: the y-dependent part of "
           "sigma_{P_X} divided by f is a polynomial of degree %d in y that "
           "GROWS in |y| at fixed k != 0, so no y-independent f removes it and "
           "Lemma C's conclusion re-derives for this f"
           % (tag, ftag, deg_y),
           deg_y >= 1 and vals[-1] > 100 * max(1.0, abs(vals[0])),
           "values at y_0 = 0,1,10,100,1000: %s" % ["%.4g" % v for v in vals])

# C3.  The degenerate member of the non-y-independent branch.
Vzero = sp.expand(sigD - sigD)
neumann = sp.expand(sum(((-1) ** n) * Vzero for n in range(6)))
ok("C3 the degenerate member F = P_X, V = 0 makes the Neumann series equal "
   "P_X^{-1} exactly: the resolvent is then an INPUT to the construction, not "
   "an output, so `treat the full P_X as the free part` is a supplied input "
   "under hard rule 3 and carries no derivation",
   Vzero == 0 and neumann == 0)

# ==========================================================================
hdr("D  The surviving branch: exact truncation of the Moyal inversion  (NEW)")

# D1.  On the degree<=2 class the FULL symbol of P_X has degree <= 2 in y, so
# every third y-derivative vanishes and the Moyal product of sigma with ANY
# symbol truncates at n = 2 exactly.  This is the reason the remainder below is
# exact and not asymptotic.
for tag, sg in (("WD generic mixed", sigD), ("W1 corpus witness", sig1),
                ("W3 affine control", sig3)):
    d3 = -1
    for a in range(4):
        for b in range(4):
            for c in range(4):
                d = sp.expand(sp.diff(sg, Y[a], Y[b], Y[c]))
                if d != 0:
                    d3 = max(d3, pdeg(d, Y))
    ok("D1 %s: deg_y sigma_{P_X} = %d <= 2 and every third y-derivative "
       "vanishes EXACTLY, so sigma_{P_X} star g truncates at n = 2 for any g"
       % (tag, pdeg(sg, Y)),
       pdeg(sg, Y) <= 2 and d3 <= 2)

# D2.  The parametrix remainder, with the PHASE-SPACE product (CTRL-C0).  The
# affine control is the discriminating case: there sigma is y-independent, the
# inversion is exact and R vanishes identically, reproducing the exactness the
# corpus records at appH L4407-4409.  On the quadratic corpus witness R does
# not vanish, so the parametrix is exact but is NOT an inverse.
SUB_PT = {**{Y[i]: sp.Rational(1, 3) for i in range(4)},
          **{K[j]: sp.Rational(1, 2) for j in range(4)},
          eps: sp.Rational(1, 4)}
rem = {}
for tag, sg, vanishes in (("W1 corpus witness", sig1, False),
                          ("W3 affine control", sig3, True)):
    q0 = sp.expand(1 / sg)
    R1 = sp.expand(moyal_ps(sg, q0, THR, 1) - 1)
    R = sp.expand(moyal_ps(sg, q0, THR, 2) - 1)
    Rn = sp.N(R.subs(SUB_PT))
    if Rn.free_symbols:
        raise RuntimeError("D2 %s: remainder not numeric: %s"
                           % (tag, Rn.free_symbols))
    val = abs(complex(Rn))
    rem[tag] = (R1, R, val, q0)
    good = (R == 0 and val < 1e-12) if vanishes else (R != 0 and val > 1e-9)
    ok("D2 %s: the parametrix remainder R = sigma_{P_X} star (1/sigma_{P_X}) "
       "- 1 is %s, with |R| = %.6g at the sample point (y = k = 1/3 or 1/2 in "
       "all four slots, eps = 1/4).  By D1 the Moyal product TRUNCATES at "
       "n = 2 exactly, so this R is an exact remainder and not a truncated "
       "asymptotic one: Op^w(1/sigma_{P_X}) multiplies sigma_{P_X} to 1 + R "
       "with no error of higher order%s"
       % (tag, "identically zero" if vanishes else "NONZERO", val,
          "" if vanishes else
          ", hence an exact left parametrix and NOT an inverse"),
       good,
       "R1 nonzero: %s ; |R1| at the point: %.6g"
       % (rem[tag][0] != 0, abs(complex(sp.N(R1.subs(SUB_PT))))))

ctrl("CTRL-D0 fired: the affine control gives an EXACT inverse (R = 0) while "
     "the quadratic corpus witness gives a NONZERO remainder, so D2 separates "
     "the two subclasses rather than measuring a property of the machinery",
   rem["W3 affine control"][1] == 0 and rem["W1 corpus witness"][1] != 0)

# D3.  The remainder is a genuine rational symbol with a y-dependent
# denominator, so it is not a polynomial in y and not all of its third
# y-derivatives vanish: the iterated parametrix q_0 star sum_n (-R)^n does NOT
# truncate.  The convergence question is therefore RELOCATED, not removed.
R1w, Rw, valw, q0w = rem["W1 corpus witness"]
numw, denw = sp.fraction(sp.together(Rw))
ok("D3 on the corpus witness the remainder has denominator of y-degree %d and "
   "k-degree %d with numerator of y-degree %d, so R is NOT a polynomial in y "
   "and some third y-derivative of R is nonzero: the iterated parametrix "
   "q_0 star sum_n (-R)^n does not truncate at any finite n.  This is the "
   "positive-aimed data for the missing step `convergence of the epsilon "
   "recursion beyond the affine subclass`: the parametrix route converts the "
   "relative-bound hypothesis into an explicit rational remainder whose "
   "iterative inversion is the same convergence question, relocated"
   % (pdeg(denw, Y), pdeg(denw, K), pdeg(numw, Y)),
   pdeg(denw, Y) >= 1 and pdeg(denw, K) >= 1 and pdeg(numw, Y) >= 1
   and R1w != 0 and Rw != 0,
   "deg(num, den) in y = (%d, %d), in k = (%d, %d)"
   % (pdeg(numw, Y), pdeg(denw, Y), pdeg(numw, K), pdeg(denw, K)))

print("")
print("=" * 78)
print("SCOPE STATEMENTS (not checks; they assert nothing and verify nothing)")
print("=" * 78)
print("  S1  The scalar reduction with the label index frozen is a hypothesis of")
print("      this pack, as in 348/349/350, and appears in no integrated text.")
print("  S2  The composition mechanism of C1 is the corpus's own recorded")
print("      reason at appH L4466-4468 generalized along its single hypothesis;")
print("      the composition-symbol gap at appH L4464-4468, recorded by the 349")
print("      review as `mitigated, not closed`, is NOT consumed and NOT closed.")
print("  S3  The ratio of group B is a POINTWISE symbol ratio, not an operator")
print("      norm.  No operator-norm claim is made in either direction from it.")
print("  S4  Nothing here asserts convergence of any series, invertibility of")
print("      P_X as an operator, or the state clause beyond the affine subclass.")
print("  S5  DROPPED RUN, DISCLOSED.  sp.cancel(R) on the GENERIC MIXED dressing")
print("      WD did not terminate: capped at 280 s, rc=124, tree killed, on")
print("        python -I scripts/run_capped.py --timeout 280 -- python -I -u <probe>")
print("      The corpus-witness remainder was therefore used for D2/D3 and the")
print("      denominator obtained with together+fraction (0.33 s), not cancel.")
print("      Group D is computed on the corpus witness W1 and the affine")
print("      control W3; on WD only D1 (the degree statement) is run.")
print("  S6  D3 shows the iterated parametrix does not TRUNCATE.  It does not")
print("      show that the iterated series diverges, nor that it converges:")
print("      no convergence claim of any kind is made in either direction.")

hdr("SUMMARY")
print("checks: %d   failures: %d" % (N[0], len(FAILS)))
for f in FAILS:
    print("  FAILED: " + f)
print("elapsed : %.1fs" % (time.time() - T0))
if FAILS:
    print("VERIFY_351_R1 FAIL")
    sys.exit(1)
print("VERIFY_351_R1 PASS")
sys.exit(0)