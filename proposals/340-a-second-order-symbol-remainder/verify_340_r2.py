# verify_340_r2.py  --  proposal 340-a-second-order-symbol-remainder, round 2
#
# Target: the O(eps^2) symbol remainder h of
#     sigma^mu = y^mu + eps (theta_0 b)^mu + O(eps^2),   b = A - partial G,
# the symbol of the coordinate matrices X in the Weyl calculus of the
# selected Darboux tuple Y (Problem A route (b), sub-problem 1).
#
# Corpus anchors (read live, chapters/appH-microscopic-proofs.tex, working tree):
#   L2256     X^mu = x^mu + theta_0^{mu alpha} A_alpha  (A read through the Weyl map of x)
#   L2260     e^{iG} x^mu e^{-iG} = x^mu + theta_0^{mu alpha} partial_alpha G
#   L2282     sigma^mu = symbol of X^mu in the Weyl calculus of the selected Y
#   L2449     X^mu = x^mu + eps theta_0^{mu alpha} A_alpha ;  Y_h = e^{i eps G_h} x e^{-i eps G_h}
#   L2463     [x^mu, G]_star = i (theta_0 partial G)^mu     (EXACT Moyal identity)
#   L3564-3571  sigma^mu = y^mu + eps (theta_0 b)^mu + O(eps^2), slice height -eps (theta_0 b)_2
#   L3644-3648  orbit shift G -> G+lambda moves b -> b - partial lambda
#
# Conventions (2D model, as in proposals 325/339):
#   coordinates (y0, y1);  theta[0,1] = +1  (corpus y^1 <-> y0, y^2 <-> y1)
#   slice index s = 1,  Pi = {y1 = 0}
#   Moyal product  f * g = sum_n (i/2)^n/n! theta^{a1 b1}...theta^{an bn} (d_a f)(d_b g)
#   star-exponential  E = exp_*(i eps g) = sum_n (i eps)^n/n! g^{*n}
#   Y-chart symbol of X:   sigma = E^{-1} * X * E
#   (check C3 pins the ordering: the opposite ordering gives b = A + partial G and
#    contradicts the corpus record b = A - partial G at L3565.)
#
# Run:  python -I verify_340_r2.py
#
# Round 2 (review-r1.md).  The 76 round-1 checks are unchanged except for the
# S6b note printed after the S6b profile (finding M2), and three check groups
# are appended before the summary:
#   S9h, S9, S9t, S9b       the corrected 4D Poisson reduction (snippet S-1,
#                           finding B1) and the teeth that refute the r1 form;
#   S10, S10t, S10b, S10c   the corrected degree bound on h^mu (snippet S-2,
#                           finding B2) and the two profiles that refute r1;
#   S6bt3, S6bt3h           every T_3 of the S6b profile vanishes individually
#                           (finding M2), with a nonzero T_3 as teeth.

import sys
from itertools import product
from math import factorial

import sympy as sp
from sympy import I, Rational, diff, expand, simplify

FAIL = []
NPASS = [0]


def check(name, ok, detail=""):
    if ok:
        NPASS[0] += 1
    else:
        FAIL.append(name)
    print(("PASS " if ok else "FAIL ") + name + (("  " + detail) if detail else ""))
    return ok


# ---------------------------------------------------------------- Moyal product
def _total_degree(expr, ys):
    if expr == 0:
        return 0
    try:
        return int(sp.Poly(expr, *ys).total_degree())
    except sp.PolynomialError:
        return 0


def _derivs(f, n, ys, d):
    out = {}
    for a in product(range(d), repeat=n):
        df = f
        for k in range(n):
            df = diff(df, ys[a[k]])
        out[a] = df
    return out


def _theta_pairs(theta, d, n):
    """All (a-tuple, b-tuple, weight) with nonzero theta^{a1 b1}...theta^{an bn}.

    theta is sparse, so only the nonzero single-factor entries are expanded:
    this replaces d^(2n) index pairs by (#nonzero entries)^n.
    """
    nz = [(a, b, theta[a][b]) for a in range(d) for b in range(d) if theta[a][b] != 0]
    out = [((), (), sp.Integer(1))]
    for _ in range(n):
        out = [(a + (x[0],), b + (x[1],), w * x[2]) for (a, b, w) in out for x in nz]
    return out


def moyal(f, g, theta, nmax, ys):
    """Exact Moyal product of polynomial symbols.

    nmax >= max(total_degree(f), total_degree(g)) makes it exact; higher n
    contribute nothing because the n-th derivatives vanish.
    """
    d = len(ys)
    nmax = min(nmax, max(_total_degree(f, ys), _total_degree(g, ys)))
    res = f * g
    for n in range(1, nmax + 1):
        Df = _derivs(f, n, ys, d)
        Dg = _derivs(g, n, ys, d)
        term = sp.Integer(0)
        for a, b, w in _theta_pairs(theta, d, n):
            if Df[a] == 0 or Dg[b] == 0:
                continue
            term = term + w * Df[a] * Dg[b]
        if term != 0:
            res = res + (I / 2) ** n / factorial(n) * term
    return expand(res)


def star_series(A, B, theta, nmax, ys, emax):
    """Product of two eps-truncated symbol series under the Moyal product."""
    C = {}
    for p, fa in A.items():
        for q, gb in B.items():
            if fa == 0 or gb == 0:
                continue
            C[p + q] = C.get(p + q, sp.Integer(0)) + moyal(fa, gb, theta, nmax, ys)
    return {p: expand(v) for p, v in C.items() if p <= emax}


# ---------------------------------------------------------------- helpers
def make_theta(d, pairs):
    th = [[sp.Integer(0)] * d for _ in range(d)]
    for (a, b) in pairs:
        th[a][b] = sp.Integer(1)
        th[b][a] = sp.Integer(-1)
    return th


def theta_grad(f, theta, ys, d):
    """(theta_0 partial f)^mu = theta^{mu alpha} partial_alpha f."""
    return [expand(sum(theta[mu][al] * diff(f, ys[al]) for al in range(d))) for mu in range(d)]


def ad(f, g, theta, nmax, ys):
    return expand(moyal(f, g, theta, nmax, ys) - moyal(g, f, theta, nmax, ys))


def poisson_ad(f, g, theta, ys, d):
    """The n=1 (Poisson) term of the Moyal commutator: i theta^{ab} (d_a f)(d_b g)."""
    return expand(I * sum(theta[c1][c2] * diff(f, ys[c1]) * diff(g, ys[c2])
                          for c1 in range(d) for c2 in range(d)))


def moyal_tail(f, g, theta, nmax, ys, d):
    """[f,g]_* minus its Poisson term = the sum of the ODD Moyal terms of order >= 3.

    This is the object the corpus calls N_chi's kernel at appH L2509-2513: "the sum of
    the odd terms of order at least three of the Moyal expansion of i ad_chi", which
    "vanishes when s is affine".
    """
    return expand(ad(f, g, theta, nmax, ys) - poisson_ad(f, g, theta, ys, d))


def symbol_series(g, a, theta, ys, nmax, emax=2, sl=None):
    """sigma^mu = (E^{-1} * X^mu * E),  E = exp_*(i eps g),  X^mu = y^mu + eps (theta a)^mu.

    The series are stored with the eps factor divided out, so the returned
    coefficient list is [c0, c1, c2] with sigma^mu = c0 + eps c1 + eps^2 c2 + O(eps^3).
    """
    d = len(ys)
    gg = moyal(g, g, theta, nmax, ys)
    gstar = {0: sp.Integer(1), 1: I * g, 2: Rational(-1, 2) * gg}
    gistar = {0: sp.Integer(1), 1: -I * g, 2: Rational(-1, 2) * gg}
    out = []
    for mu in range(d):
        Xm = {0: ys[mu], 1: expand(sum(theta[mu][al] * a[al] for al in range(d)))}
        t1 = star_series(Xm, gstar, theta, nmax, ys, emax)
        t2 = star_series(gistar, t1, theta, nmax, ys, emax)
        out.append([expand(t2.get(p, sp.Integer(0))) for p in range(emax + 1)])
    return out


def h_poisson(g, a, theta, ys, d):
    """(1/2)(w.partial)w^mu - theta^{mu alpha}(w.partial)a_alpha,   w = theta_0 partial g."""
    w = theta_grad(g, theta, ys, d)
    out = []
    for mu in range(d):
        t1 = Rational(1, 2) * sum(w[c] * diff(w[mu], ys[c]) for c in range(d))
        t2 = sum(theta[mu][al] * sum(w[c] * diff(a[al], ys[c]) for c in range(d))
                 for al in range(d))
        out.append(expand(t1 - t2))
    return out


def h_formula(g, a, theta, nmax, ys, d):
    """i theta^{mu alpha}[a_alpha, g]_* - (i/2)[(theta_0 partial g)^mu, g]_*."""
    w = theta_grad(g, theta, ys, d)
    out = []
    for mu in range(d):
        t1 = I * sum(theta[mu][al] * ad(a[al], g, theta, nmax, ys) for al in range(d))
        t2 = Rational(-1, 2) * I * ad(w[mu], g, theta, nmax, ys)
        out.append(expand(t1 + t2))
    return out


def slice_data(sig, s, ys):
    """G1, G2 of sigma^s = y_s + eps G1 + eps^2 G2, and the IFT coefficients H1, H2."""
    G1, G2 = sig[s][1], sig[s][2]
    H1 = -G1.subs(ys[s], 0)
    H2 = expand(-G2.subs(ys[s], 0) + (G1 * diff(G1, ys[s])).subs(ys[s], 0))
    return G1, G2, H1, H2


def resid_coeffs(G1, G2, H1, H2, s, ys):
    ans = eps * H1 + eps ** 2 * H2
    r = expand((ys[s] + eps * G1 + eps ** 2 * G2).subs(ys[s], ans))
    return [expand(sp.Poly(r, eps).nth(p)) for p in range(3)]


# ================================================================ 2D model
print("=" * 74)
print("2D MODEL: theta[0,1]=1, slice index s=1, Pi={y1=0}")
print("=" * 74)

y0, y1, eps = sp.symbols("y0 y1 eps")
Y2 = [y0, y1]
TH2 = make_theta(2, [(0, 1)])
S = 1
NMAX = 10

PROFILES = {
    "P1 (g quadratic, a general)": (
        y0 ** 2 + y0 * y1 + y1 ** 2,
        [y0 + y1, y0 * y1 - y0],
    ),
    "P2 (g cubic, a deg 2)": (
        y0 ** 2 + y0 * y1 ** 2 + y1 ** 3 / 3,
        [y0 * y1, y0 + y1 ** 2],
    ),
    "P3 (g cubic in y1, a deg 3)": (
        y1 ** 3 - y0 * y1,
        [y0 ** 2 + y1, y0 * y1 ** 2 - y1],
    ),
    "P4 (g degree 5, a degree 4)": (
        y0 ** 3 * y1 + y1 ** 5 / 5 - y0 ** 2,
        [y0 * y1 ** 3 + y0, y1 ** 2 - y0 ** 2 * y1],
    ),
    "P5 (g degree 4, a degree 2)": (
        y0 ** 3 * y1 + y1 ** 4 / 4,
        [y0 * y1, y0 ** 2],
    ),
    "P6 (g degree 3, a degree 3)": (
        y0 ** 2 * y1 + y1 ** 3 / 3,
        [y0 ** 3, y0 * y1 ** 2],
    ),
}

TEETH = [False]

for name, (g, a) in PROFILES.items():
    sig = symbol_series(g, a, TH2, Y2, NMAX)
    b = [a[al] - diff(g, Y2[al]) for al in range(2)]
    tb = [expand(sum(TH2[mu][al] * b[al] for al in range(2))) for mu in range(2)]

    ok1 = all(expand(sig[mu][1] - tb[mu]) == 0 for mu in range(2))
    check(f"S1[{name}]  first-order record: eps^1 coeff = (theta_0 b)^mu, b = A - dG", ok1)

    hf = h_formula(g, a, TH2, NMAX, Y2, 2)
    check(f"S2[{name}]  h = i theta^{{mu alpha}}[a_alpha,g]_* - (i/2)[(theta_0 dg)^mu,g]_*",
          all(expand(sig[mu][2] - hf[mu]) == 0 for mu in range(2)))

    hp = h_poisson(g, a, TH2, Y2, 2)
    R = [expand(sig[mu][2] - hp[mu]) for mu in range(2)]
    da = max(_total_degree(a[0], Y2), _total_degree(a[1], Y2), 1)
    dg = max(_total_degree(g, Y2), 1)
    # The Moyal correction of [f,h]_* lives in the odd terms of order >= 3 of the
    # Moyal expansion, i.e. it pairs the 3rd (and higher) derivatives of BOTH factors.
    # Hence it needs (deg a >= 3 and deg g >= 3) for the a-part, or deg g >= 4 for the
    # w-part (w = theta_0 dg has degree deg g - 1).  This is the same "order at least
    # three / vanishes when s is affine" structure the corpus records for N_chi at L2509-2513.
    possible = (da >= 3 and dg >= 3) or (dg >= 4)
    print(f"       R = {[str(r) for r in R]}   (degree criterion allows R != 0: {possible})")
    if not possible:
        check(f"S3[{name}]  deg g={dg}, deg a={da}: R = 0 necessarily (h exactly classical)",
              all(r == 0 for r in R))
    # structural check: R is exactly the odd-Moyal tail (order >= 3) of the two commutators
    w = theta_grad(g, TH2, Y2, 2)
    Rt = [expand(I * sum(TH2[mu][al] * moyal_tail(a[al], g, TH2, NMAX, Y2, 2) for al in range(2))
                 + Rational(-1, 2) * I * moyal_tail(w[mu], g, TH2, NMAX, Y2, 2))
          for mu in range(2)]
    check(f"S3t[{name}]  R = i theta^{{mu alpha}}tail(a_alpha,g) - (i/2)tail((theta_0 dg)^mu,g)",
          all(expand(R[mu] - Rt[mu]) == 0 for mu in range(2)))
    TEETH[0] = TEETH[0] or any(r != 0 for r in R)

    G1, G2, H1, H2 = slice_data(sig, S, Y2)
    rc = resid_coeffs(G1, G2, H1, H2, S, Y2)
    check(f"S4[{name}]  IFT slice: O(eps^0) residual = 0", rc[0] == 0)
    check(f"S4[{name}]  IFT slice: O(eps^1) residual = 0  =>  H1 = -G1|_Pi", rc[1] == 0)
    check(f"S4[{name}]  IFT slice: O(eps^2) residual = 0  =>  H2 = G1 d_s G1|_Pi - h^s|_Pi",
          rc[2] == 0)
    print(f"       H1 = {H1}")
    print(f"       H2 = {H2}")
    print(f"       h^s|_Pi = {G2.subs(y1, 0)}")

check("S3teeth  at least one profile has a nonzero Moyal remainder R (controls have teeth)",
      TEETH[0])

# ---------------------------------------------------------------- S5: link to 339
print("-" * 74)
g, a = PROFILES["P1 (g quadratic, a general)"]
sig = symbol_series(g, a, TH2, Y2, NMAX)
G1, G2, H1, H2 = slice_data(sig, S, Y2)
H2_339 = expand((G1 * diff(G1, y1)).subs(y1, 0))
check("S5   exact slice coefficient = 339 constructed coefficient - h^s|_Pi",
      expand(H2 - (H2_339 - G2.subs(y1, 0))) == 0)
print(f"       339 coefficient g d_s g|_Pi = {H2_339}")
print(f"       exact coefficient           = {H2}")
print(f"       shift -h^s|_Pi              = {-G2.subs(y1, 0)}")

# ---------------------------------------------------------------- S7: parity
print("-" * 74)
print("PARITY: data even in the slice coordinate")


def is_even(f, ys, k):
    """f is even in the coordinate ys[k]: f(..., -ys[k], ...) == f."""
    return expand(f.subs(ys[k], -ys[k]) - f) == 0


# With slice index s=1 the slice component of the remainder is
#     h^1 = i theta^{1 alpha}[a_alpha,g]_* - (i/2)[w^1,g]_*,  w^1 = theta^{10} d_0 g,
# and theta^{11}=0 kills the a_1 term, so only g and the theta-partner component
# a_0 enter h^s.  The parity hypothesis is therefore evenness of g and a_0 in y1;
# a_1 is unconstrained (checked in S7d).
EVEN2 = {
    "E1": (y0 ** 2 - y1 ** 2, [y0, y0 * y1]),
    "E2": (y1 ** 2 + y0 ** 4, [y1 ** 2, y0]),
    "E3": (y0 ** 2 * y1 ** 2 + y1 ** 4, [y0 * y1 ** 2, y1]),
}
for name, (g, a) in EVEN2.items():
    check(f"S7h[{name}]  hypothesis: g and the partner component a_0 are even in y1",
          is_even(g, Y2, S) and is_even(a[0], Y2, S))
    sig = symbol_series(g, a, TH2, Y2, NMAX)
    G1, G2, H1, H2 = slice_data(sig, S, Y2)
    check(f"S7[{name}]  2D even data: d_s G1|_Pi = 0 AND h^s|_Pi = 0  =>  exact slice O(eps^3)",
          diff(G1, y1).subs(y1, 0) == 0 and G2.subs(y1, 0) == 0,
          f"d_sG1|_Pi={diff(G1,y1).subs(y1,0)}, h^s|_Pi={G2.subs(y1,0)}")

# S7g: the same statement for GENERIC even data of total degree <= 4 with
# independent symbolic coefficients, so the conclusion is not a property of the
# three fixed profiles above.
EVENS = [sp.Integer(1), y0 ** 2, y1 ** 2, y0 ** 4, y0 ** 2 * y1 ** 2]
# explicit names: sympy's "a10:5" range form parses to the empty tuple
CG = tuple(sp.Symbol("g%d" % i) for i in range(5))
CA = tuple(sp.Symbol("p%d" % i) for i in range(5))
CB = tuple(sp.Symbol("q%d" % i) for i in range(5))
gG = sum(c * e for c, e in zip(CG, EVENS))
aG = [sum(c * e for c, e in zip(CA, EVENS)), sum(c * e for c, e in zip(CB, EVENS))]
# structural guard on the generic construction itself: an empty coefficient tuple
# would silently produce the integer 0 and fake a "generic" check.
check("S7g0  generic coefficient sets are non-empty (guard against an empty-tuple bug)",
      len(CG) == 5 and len(CA) == 5 and len(CB) == 5 and len(EVENS) == 5)
check("S7gh  hypothesis: the generic 2D data are even in y1 (built from even monomials)",
      all(is_even(x, Y2, S) for x in [gG] + aG)
      and all(isinstance(x, sp.Expr) for x in [gG] + aG))
sigG = symbol_series(gG, aG, TH2, Y2, 6)
check("S7g  GENERIC 2D even data (degree <= 4): h^s|_Pi = 0 and d_s G1|_Pi = 0 identically",
      expand(sigG[1][2].subs(y1, 0)) == 0 and expand(diff(sigG[1][1], y1).subs(y1, 0)) == 0,
      f"h^s|_Pi={expand(sigG[1][2].subs(y1,0))}, "
      f"d_sG1|_Pi={expand(diff(sigG[1][1],y1).subs(y1,0))}")

# S7n: negative control.  The hypothesis is needed: an odd partner component
# a_0 gives h^s|_Pi != 0, so the vanishing in S7/S7g is not automatic.
sigN = symbol_series(y0 ** 2, [y1, sp.Integer(0)], TH2, Y2, NMAX)
check("S7n  negative control: odd partner component a_0 gives h^s|_Pi != 0",
      expand(sigN[1][2].subs(y1, 0)) != 0, f"h^s|_Pi={expand(sigN[1][2].subs(y1,0))}")

# S7d: structural.  h^s is a polynomial identity independent of a_s (theta^{ss}=0),
# while h^0 does depend on a_1 - teeth for the previous line.
gD = y0 ** 2 - y1 ** 2
sigD1 = symbol_series(gD, [y0, y0 * y1], TH2, Y2, NMAX)
sigD2 = symbol_series(gD, [y0, y0 * y1 + y1 ** 3], TH2, Y2, NMAX)
check("S7d  h^s is independent of a_s as a polynomial, and h^0 is not (teeth)",
      expand(sigD1[1][2] - sigD2[1][2]) == 0 and expand(sigD1[0][2] - sigD2[0][2]) != 0,
      f"h^1 difference={expand(sigD1[1][2]-sigD2[1][2])}, "
      f"h^0 difference={expand(sigD1[0][2]-sigD2[0][2])}")

# ================================================================ 4D
print("=" * 74)
print("4D MODEL: theta[0,1]=theta[2,3]=1, slice index s=2, Pi={y2=0}")
print("=" * 74)

z0, z1, z2, z3 = sp.symbols("z0 z1 z2 z3")
Z = [z0, z1, z2, z3]
TH4 = make_theta(4, [(0, 1), (2, 3)])
S4 = 2
NMAX4 = 8

g4 = z0 * z1 + z2 ** 2 + z3 * z2 + z2 ** 3 / 3
a4 = [z0 + z3, z1 * z2, z0 * z1 - z3, z2 ** 2 + z0]
sig4 = symbol_series(g4, a4, TH4, Z, NMAX4)
# g4 has degree 3 and a4 degree 2, so the degree criterion puts R = 0 here.
# The 4D teeth control (S6c) is the single-block profile below, whose remainder is
# the constant 3/2 and can be checked by hand.
b4 = [a4[al] - diff(g4, Z[al]) for al in range(4)]
tb4 = [expand(sum(TH4[mu][al] * b4[al] for al in range(4))) for mu in range(4)]
check("S6[4D]  first-order record: eps^1 coeff = (theta_0 b)^mu",
      all(expand(sig4[mu][1] - tb4[mu]) == 0 for mu in range(4)))

hf4 = h_formula(g4, a4, TH4, NMAX4, Z, 4)
check("S6[4D]  h formula (exact Moyal commutators)",
      all(expand(sig4[mu][2] - hf4[mu]) == 0 for mu in range(4)))

hp4 = h_poisson(g4, a4, TH4, Z, 4)
R4 = [expand(sig4[mu][2] - hp4[mu]) for mu in range(4)]
da4 = max(_total_degree(x, Z) for x in a4)
dg4 = _total_degree(g4, Z)
check(f"S6[4D]  deg g={dg4}, deg a={da4}: Moyal remainder R = 0 by the degree criterion",
      all(r == 0 for r in R4), f"R = {[str(r) for r in R4]}")

g4b = z0 ** 2 * z1 + z2 ** 3 / 3 + z3 * z2 ** 2
a4b = [z0 ** 3, z1 * z2 ** 2, z0 * z1, z2 * z3]
sig4b = symbol_series(g4b, a4b, TH4, Z, NMAX4)
b4b = [a4b[al] - diff(g4b, Z[al]) for al in range(4)]
tb4b = [expand(sum(TH4[mu][al] * b4b[al] for al in range(4))) for mu in range(4)]
check("S6b[4D] deg-3 g, deg-3 a: first-order record still exact",
      all(expand(sig4b[mu][1] - tb4b[mu]) == 0 for mu in range(4)))
check("S6b[4D] deg-3 g, deg-3 a: h formula (exact Moyal commutators)",
      all(expand(sig4b[mu][2] - h_formula(g4b, a4b, TH4, NMAX4, Z, 4)[mu]) == 0
          for mu in range(4)))
hp4b = h_poisson(g4b, a4b, TH4, Z, 4)
R4b = [expand(sig4b[mu][2] - hp4b[mu]) for mu in range(4)]
print("       S6b note: R = 0 here although the degree criterion allows R != 0."
      "  Check S6bt3 below shows that every T_3 argument of this profile vanishes"
      "  individually, so R = 0 is by individual vanishing and NOT by cancellation"
      "  between the two theta_0 blocks (review-r1 finding M2).  The genuine"
      "  cancellation case is P5 in 2D; the nonzero-remainder case is S6c.")

# S6c: single-block 4D profile with a hand-computable nonzero remainder.
# g = z1^3, a = (0, z0^3, 0, 0), theta^{01} = theta^{23} = 1.
# Only mu = 0 survives: h^0 = i theta^{01}[a_1,g]_* - (i/2)[w^0,g]_*, w^0 = 3 z1^2.
# [z0^3, z1^3]_* = (i/2)^3/3! (theta^{01})^3 (3!)(3!) = -3i/2 (the n=1 term vanishes),
# [3 z1^2, z1^3]_* = 0, so h^0 = i(-3i/2) = 3/2 and h_poisson^0 = -(w.d)a_1 = -9 z0^2 z1^2.
g4c = z1 ** 3
a4c = [0, z0 ** 3, 0, 0]
sig4c = symbol_series(g4c, a4c, TH4, Z, NMAX4)
b4c = [a4c[al] - diff(g4c, Z[al]) for al in range(4)]
tb4c = [expand(sum(TH4[mu][al] * b4c[al] for al in range(4))) for mu in range(4)]
check("S6c[4D] single-block teeth profile: first-order record exact",
      all(expand(sig4c[mu][1] - tb4c[mu]) == 0 for mu in range(4)))
check("S6c[4D] single-block teeth profile: h formula (exact Moyal commutators)",
      all(expand(sig4c[mu][2] - h_formula(g4c, a4c, TH4, NMAX4, Z, 4)[mu]) == 0
          for mu in range(4)))
R4c = [expand(sig4c[mu][2] - h_poisson(g4c, a4c, TH4, Z, 4)[mu]) for mu in range(4)]
check("S6c[4D] Moyal remainder R != 0 (the 4D control has teeth)",
      any(r != 0 for r in R4c), f"R = {[str(r) for r in R4c]}")
check("S6c[4D] hand value R^0 = 3/2, h^0 = 3/2 - 9 z0^2 z1^2, other components 0",
      R4c[0] == sp.Rational(3, 2) and R4c[1] == 0 and R4c[2] == 0 and R4c[3] == 0
      and expand(sig4c[0][2]) == sp.Rational(3, 2) - 9 * z0 ** 2 * z1 ** 2,
      f"R^0 = {R4c[0]}, h^0 = {sig4c[0][2]}")

G14, G24, H14, H24 = slice_data(sig4, S4, Z)
rc4 = resid_coeffs(G14, G24, H14, H24, S4, Z)
check("S6[4D]  IFT slice: O(eps^0),O(eps^1),O(eps^2) residuals all vanish",
      all(r == 0 for r in rc4))
print(f"       H1 = {H14}")
print(f"       H2 = {H24}")
print(f"       h^s|_Pi = {G24.subs(z2, 0)}")

# ---------------------------------------------------------------- S8: 4D parity failure
print("-" * 74)
print("4D EVEN DATA DOES NOT FORCE h^s|_Pi = 0 (refines the 325 D1 / 339 mechanism)")
# Data even in the slice coordinate z2 (the 2D parity hypothesis), but in 4D the
# theta structure has a second block, so the slot-pairing argument that forces
# every odd Moyal term to be odd in the slice coordinate no longer closes.
g4e = z0 ** 2 + z2 ** 2
a4e = [z0 * z1, z0 * z1 + z2 * z3, z0, z0 * z1]
# Only g and the theta-partner component a_3 enter h^2 (theta^{2 alpha}=0 for
# alpha != 3), so the hypothesis is evenness of those two in z2; a4e[1] is odd in
# z2 and irrelevant to the slice component.
check("S8h[4D]  hypothesis: g and the partner component a_3 are even in z2",
      is_even(g4e, Z, S4) and is_even(a4e[3], Z, S4))
sig4e = symbol_series(g4e, a4e, TH4, Z, NMAX4)
G14e, G24e, H14e, H24e = slice_data(sig4e, S4, Z)
dsG1 = diff(G14e, z2).subs(z2, 0)
hp4e = h_poisson(g4e, a4e, TH4, Z, 4)
R4e = [expand(sig4e[mu][2] - hp4e[mu]) for mu in range(4)]
print(f"       G1 (first-order slice coefficient) = {G14e}")
print(f"       d_s G1|_Pi = {dsG1}   (the 325 D1 / 339 vanishing mechanism)")
print(f"       h^s|_Pi    = {G24e.subs(z2, 0)}")
print(f"       Moyal remainder R  = {[str(r) for r in R4e]}  (R = 0: the failure is classical)")
print(f"       339 constructed-slice coefficient = {expand((G14e*diff(G14e,z2)).subs(z2,0))}")
print(f"       exact slice coefficient           = {H24e}")
check("S8   4D even data: d_s G1|_Pi = 0 but h^s|_Pi != 0, so the exact slice is O(eps^2)",
      dsG1 == 0 and G24e.subs(z2, 0) != 0)
check("S8b[4D] the 4D parity failure is not a Moyal-remainder effect: R = 0 here",
      all(r == 0 for r in R4e), f"R = {[str(r) for r in R4e]}")
check("S8c[4D] hand value h^s|_Pi = 2 z0^2 from the cross-block Poisson term alone",
      G24e.subs(z2, 0) == 2 * z0 ** 2, f"h^s|_Pi = {G24e.subs(z2, 0)}")

# S8e: the minimal profile quoted in the manuscript.  theta^{2 alpha}=0 for
# alpha != 3, so only G and A_3 enter h^2 and G_1; the other components are zero.
# G = z0^2 + z2^2 (even in z2), A_3 = z0 z1 (even in z2).
#   G_1 = (theta_0 b)^2 = A_3 - d_3 G = z0 z1, so d_s G_1|_Pi = 0;
#   h^2 = i theta^{23}[A_3,G]_* = i[A_3,G]_*, since w^2 = theta^{23} d_3 G = 0.
#   [z0 z1, z0^2+z2^2]_*: the Poisson term is i theta^{10} (d_1 A_3)(d_0 G) = -2i z0^2
#   (the theta^{01} term carries d_1 G = 0); every Moyal term of order >= 2 vanishes,
#   the order-2 term because d^2 G is supported on (0,0),(2,2) where theta = 0 and the
#   order >= 3 terms because A_3 has degree 2.  So the commutator is -2i z0^2 exactly.
#   Hence h^2|_Pi = i(-2i z0^2) = 2 z0^2 != 0, with R = 0 (deg A_3 = deg G = 2).
g4m = z0 ** 2 + z2 ** 2
a4m = [sp.Integer(0), sp.Integer(0), sp.Integer(0), z0 * z1]
sig4m = symbol_series(g4m, a4m, TH4, Z, NMAX4)
G14m, G24m = sig4m[2][1], sig4m[2][2]
R4m = [expand(sig4m[mu][2] - h_poisson(g4m, a4m, TH4, Z, 4)[mu]) for mu in range(4)]
check("S8e[4D] minimal profile G=z0^2+z2^2, A_3=z0*z1: d_s G1|_Pi=0, h^s|_Pi=2 z0^2, R=0",
      expand(diff(G14m, z2).subs(z2, 0)) == 0 and G24m.subs(z2, 0) == 2 * z0 ** 2
      and all(r == 0 for r in R4m),
      f"G1={G14m}, h^s|_Pi={G24m.subs(z2, 0)}, R={[str(r) for r in R4m]}")

# S8d: the 4D failure is generic, not a property of the profile above.  Degree <= 2
# data makes every Moyal tail vanish by the degree criterion, so h = h_poisson and
# the slice component reduces to the hand formula
#     h^s|_Pi = -theta^{01}(d_0 a_3 d_1 g - d_1 a_3 d_0 g)
#               + (1/2)theta^{01}(d_0 d_3 g d_1 g - d_1 d_3 g d_0 g)   on Pi,
# the cross-block (a,b != s) Poisson terms; the block-(2,3) terms carry a d_s
# derivative of an even function and vanish on Pi.
EV4 = [sp.Integer(1), z0 ** 2, z1 ** 2, z2 ** 2, z3 ** 2, z0 * z1, z0 * z3, z1 * z3]
CG4 = tuple(sp.Symbol("G%d" % i) for i in range(8))
CA4 = tuple(sp.Symbol("A%d" % i) for i in range(8))
g4g = sum(c * e for c, e in zip(CG4, EV4))
a4g = [sp.Integer(0)] * 4
a4g[3] = sum(c * e for c, e in zip(CA4, EV4))
check("S8dh0[4D] generic coefficient sets are non-empty (guard against an empty-tuple bug)",
      len(CG4) == 8 and len(CA4) == 8 and len(EV4) == 8)
check("S8dh[4D]  hypothesis: the generic 4D data are even in z2 (built from even monomials)",
      is_even(g4g, Z, S4) and is_even(a4g[3], Z, S4)
      and isinstance(g4g, sp.Expr) and isinstance(a4g[3], sp.Expr))
sig4g = symbol_series(g4g, a4g, TH4, Z, 6)
hs4g = expand(sig4g[2][2].subs(z2, 0))
hand4g = expand(-(diff(a4g[3], z0) * diff(g4g, z1) - diff(a4g[3], z1) * diff(g4g, z0)).subs(z2, 0)
                + Rational(1, 2) * (diff(diff(g4g, z3), z0) * diff(g4g, z1)
                                    - diff(diff(g4g, z3), z1) * diff(g4g, z0)).subs(z2, 0))
R4g = [expand(sig4g[mu][2] - h_poisson(g4g, a4g, TH4, Z, 4)[mu]) for mu in range(4)]
check("S8d[4D] GENERIC 4D even data (degree <= 2): h^s|_Pi is a nonzero polynomial",
      hs4g != 0 and expand(hs4g - hand4g) == 0 and all(r == 0 for r in R4g),
      f"h^s|_Pi has {len(hs4g.as_ordered_terms())} terms; matches the hand formula; R = 0")

# ================================================================ controls
print("=" * 74)
print("CONTROLS")
print("=" * 74)

g, a = PROFILES["P2 (g cubic, a deg 2)"]
sig = symbol_series(g, a, TH2, Y2, NMAX)
G1, G2, H1, H2 = slice_data(sig, S, Y2)
H2_flip = expand(+G2.subs(y1, 0) + (G1 * diff(G1, y1)).subs(y1, 0))
rc_ok = resid_coeffs(G1, G2, H1, H2, S, Y2)
rc_flip = resid_coeffs(G1, G2, H1, H2_flip, S, Y2)
check("C1   sign-flipped h leaves an O(eps^2) residual (control fires)", rc_flip[2] != 0,
      f"wrong H2 residual = {rc_flip[2]}")
check("C1b  the correct H2 cancels it", rc_ok[2] == 0)

H2_fo = expand((G1 * diff(G1, y1)).subs(y1, 0))
rc_fo = resid_coeffs(G1, G2, H1, H2_fo, S, Y2)
check("C2   first-order-only predictor (339 without -h) fails when h^s|_Pi != 0",
      rc_fo[2] != 0, f"residual = {rc_fo[2]}")

# C3: opposite conjugation ordering
E_fwd = {0: sp.Integer(1), 1: I * g}
E_bwd = {0: sp.Integer(1), 1: -I * g}
X1 = {0: y1, 1: expand(sum(TH2[1][al] * a[al] for al in range(2)))}
t_alt = star_series(E_fwd, star_series(X1, E_bwd, TH2, NMAX, Y2, 1), TH2, NMAX, Y2, 1)
b_plus = [a[al] + diff(g, Y2[al]) for al in range(2)]
tb_plus = [expand(sum(TH2[mu][al] * b_plus[al] for al in range(2))) for mu in range(2)]
b_minus = [a[al] - diff(g, Y2[al]) for al in range(2)]
tb_minus = [expand(sum(TH2[mu][al] * b_minus[al] for al in range(2))) for mu in range(2)]
check("C3   opposite ordering E*X*E^{-1} gives b = A + dG, not the corpus b = A - dG",
      all(expand(t_alt[1] - tb_plus[1]) == 0 for _ in [0])
      and any(expand(tb_plus[1] - tb_minus[1]) != 0 for _ in [0]))

# C4: the corpus exact identity [y^mu, g]_* = i (theta_0 dg)^mu (appH L2463)
ok4 = True
for mu in range(2):
    ok4 = ok4 and expand(ad(Y2[mu], g, TH2, NMAX, Y2) - I * theta_grad(g, TH2, Y2, 2)[mu]) == 0
check("C4   corpus identity [y^mu,g]_* = i (theta_0 dg)^mu holds exactly (appH L2463)", ok4)

# ================================================================ gauge covariance
print("=" * 74)
print("GAUGE COVARIANCE (orbit shift g -> g + lambda, a fixed; corpus L3644-3648)")
print("=" * 74)

lam = y0 + y0 * y1 ** 2
g, a = PROFILES["P2 (g cubic, a deg 2)"]
sig_a = symbol_series(g, a, TH2, Y2, NMAX)
sig_b = symbol_series(expand(g + lam), a, TH2, Y2, NMAX)
Ga1, Ga2, Ha1, Ha2 = slice_data(sig_a, S, Y2)
Gb1, Gb2, Hb1, Hb2 = slice_data(sig_b, S, Y2)
dlam = theta_grad(lam, TH2, Y2, 2)
dlam_pi = dlam[S].subs(y1, 0)
print(f"       corpus first-order height shift: +(theta_0 dlambda)_s|_Pi = {dlam_pi}")
print(f"       actual first-order height shift: {expand(Hb1 - Ha1)}")
check("G1   first-order height shift = +(theta_0 dlambda)_s|_Pi (corpus L3644-3648)",
      expand((Hb1 - Ha1) - dlam_pi) == 0 and dlam_pi != 0)
rcb = resid_coeffs(Gb1, Gb2, Hb1, Hb2, S, Y2)
check("G2   second-order height satisfies the same IFT identity for the shifted data",
      all(r == 0 for r in rcb))
print(f"       second-order height shift = {expand(Hb2 - Ha2)}")

# ================================================================ round 2: corrected statements
print("=" * 74)
print("ROUND 2 CORRECTIONS (review-r1.md): the corrected 4D Poisson reduction (B1/S-1)")
print("and the corrected degree bound on h^mu (B2/S-2)")
print("=" * 74)


def t_n(f, g, theta, n, ys):
    """The n-th order Moyal bidifferential

        T_n(f,g) = sum theta^{a1 b1} ... theta^{an bn}
                   (d_a1 ... d_an f)(d_b1 ... d_bn g),

    whose (i/2)^n/n! multiples are the n-th order terms of f star g, so that
    [f,g]_star = 2 sum_{n odd} (i/2)^n/n! T_n(f,g).
    """
    tot = sp.Integer(0)
    for a, b, w in _theta_pairs(theta, len(ys), n):
        df = f
        for k in range(n):
            df = diff(df, ys[a[k]])
        if df == 0:
            continue
        dg = g
        for k in range(n):
            dg = diff(dg, ys[b[k]])
        if dg == 0:
            continue
        tot = tot + w * df * dg
    return expand(tot)


def on_pi(e):
    """Restrict a symbol to Pi = {z2 = 0}."""
    return expand(e.subs(z2, 0))


def poisson_restricted(f, g, theta, ys, d, s):
    """i sum_{alpha, beta != s} theta^{alpha beta} (d_alpha f)(d_beta g).  [S-1, first form]"""
    return expand(I * sum(theta[c1][c2] * diff(f, ys[c1]) * diff(g, ys[c2])
                          for c1 in range(d) if c1 != s
                          for c2 in range(d) if c2 != s))


def poisson_antisym(f, g, theta, ys, d, s):
    """i sum_{alpha < beta, alpha, beta != s} theta^{alpha beta}
       [(d_alpha f)(d_beta g) - (d_beta f)(d_alpha g)].  [S-1, second form]"""
    idx = [c for c in range(d) if c != s]
    return expand(I * sum(theta[c1][c2]
                          * (diff(f, ys[c1]) * diff(g, ys[c2])
                             - diff(g, ys[c1]) * diff(f, ys[c2]))
                          for c1 in idx for c2 in idx if c1 < c2))


def poisson_r1_form(f, g, theta, ys, d, s):
    """The round-1 (incorrect) display 2i sum_{alpha<beta, alpha,beta != s}
       theta^{alpha beta}(d_alpha f)(d_beta g), kept only as the refuted alternative."""
    idx = [c for c in range(d) if c != s]
    return expand(2 * I * sum(theta[c1][c2] * diff(f, ys[c1]) * diff(g, ys[c2])
                              for c1 in idx for c2 in idx if c1 < c2))


PAIRS4 = [
    ("z0^2, z0 z1", z0 ** 2, z0 * z1),
    ("z0, z1", z0, z1),
    ("z0^2+z2^2, z0 z1+z3^2", z0 ** 2 + z2 ** 2, z0 * z1 + z3 ** 2),
    ("z0 z3, z1^2+z2^4", z0 * z3, z1 ** 2 + z2 ** 4),
    ("z0 z1, z0^2+z1^2+z2^2", z0 * z1, z0 ** 2 + z1 ** 2 + z2 ** 2),
]
check("S9h[4D]  hypothesis: every test pair is even in the slice coordinate z2",
      all(is_even(f, Z, S4) and is_even(g, Z, S4) for _, f, g in PAIRS4))

# S9n: the evenness hypothesis is needed.  With data odd in the slice coordinate
# the Poisson part on Pi keeps the terms carrying d_s, so it is NOT the restricted
# sum: f = z2 (odd in z2), g = z0 z3 gives Poisson = i theta^{23}(d_2 f)(d_3 g)|_Pi
# = i z0 != 0, while the restricted sum over alpha, beta != s vanishes.
neg_full = on_pi(poisson_ad(z2, z0 * z3, TH4, Z, 4))
neg_red = on_pi(poisson_restricted(z2, z0 * z3, TH4, Z, 4, S4))
check("S9n[4D] negative control: data odd in z2 give Poisson part on Pi != the "
      "restricted sum, so the evenness hypothesis is needed",
      neg_full == I * z0 and neg_red == 0 and neg_full != neg_red,
      "Poisson part on Pi = %s, restricted sum = %s" % (neg_full, neg_red))

for tag, f, g in PAIRS4:
    full = on_pi(poisson_ad(f, g, TH4, Z, 4))
    red = on_pi(poisson_restricted(f, g, TH4, Z, 4, S4))
    anti = on_pi(poisson_antisym(f, g, TH4, Z, 4, S4))
    old = on_pi(poisson_r1_form(f, g, TH4, Z, 4, S4))
    check("S9[4D]  %s: Poisson part on Pi = i sum_{alpha,beta != s} = antisymmetrised form"
          % tag, full == red and red == anti,
          "Poisson part on Pi = %s" % red)
    check("S9t[4D] %s: the round-1 form 2i sum_{alpha<beta} differs (teeth for B1)" % tag,
          old != red, "round-1 value = %s vs corrected %s" % (old, red))

# C5 evidence after the S6b mechanism is corrected (M2): P5 is the profile on which
# "the degree criterion is necessary but not sufficient" rests.  The criterion allows
# R != 0 here (deg G = 4) and R = 0 by cancellation; assert it rather than print it.
gP5, aP5 = PROFILES["P5 (g degree 4, a degree 2)"]
sigP5 = symbol_series(gP5, aP5, TH2, Y2, NMAX)
RP5 = [expand(sigP5[mu][2] - h_poisson(gP5, aP5, TH2, Y2, 2)[mu]) for mu in range(2)]
check("S11   P5 (deg A = 2, deg G = 4): the criterion allows R != 0 and R = 0, so it "
      "is necessary but not sufficient",
      all(r == 0 for r in RP5), f"R = {[str(r) for r in RP5]}")

# S9b: the corrected reduction reproduces the Poisson value quoted for the counterexample.
red_c = on_pi(poisson_restricted(a4m[3], g4m, TH4, Z, 4, S4))
check("S9b[4D] the corrected reduction gives the counterexample value -2i z0^2, so "
      "h^s|_Pi = 2 z0^2",
      red_c == -2 * I * z0 ** 2 and expand(I * red_c) == 2 * z0 ** 2,
      "reduction = %s, i x reduction = %s" % (red_c, expand(I * red_c)))

# ---------------------------------------------------------------- degree bound (B2 / S-2)
print("-" * 74)
print("DEGREE BOUND: deg h <= max(deg A + deg G - 2, 2 deg G - 3)")


def deg_h(hs, ys):
    return max(_total_degree(h, ys) for h in hs)


def bound_s2(da, dg):
    """The corrected bound (S-2)."""
    return max(da + dg - 2, 2 * dg - 3)


def bound_r1(da, dg):
    """The round-1 bound, which omits the w-part."""
    return da + dg - 2


ok2, teeth = True, []
for name, (gp, ap) in PROFILES.items():
    sig = symbol_series(gp, ap, TH2, Y2, NMAX)
    da = max(_total_degree(x, Y2) for x in ap)
    dg = _total_degree(gp, Y2)
    dh = deg_h([sig[mu][2] for mu in range(2)], Y2)
    ok2 = ok2 and dh <= bound_s2(da, dg)
    print("       %-30s deg A=%d deg G=%d  deg h=%d  corrected bound=%d  round-1 bound=%d"
          % (name, da, dg, dh, bound_s2(da, dg), bound_r1(da, dg)))
    if dh > bound_r1(da, dg):
        teeth.append(name.split(" ")[0])
check("S10  deg h <= max(deg A + deg G - 2, 2 deg G - 3) on all six 2D profiles", ok2)
check("S10t the round-1 bound deg A + deg G - 2 is refuted in 2D (teeth for B2)",
      "P5" in teeth, "profiles violating the round-1 bound: %s" % teeth)

# The second refutation: A constant, G = y0^3 y1.  The A-part vanishes identically and
# the w-part w^0 = theta^{01} d_1 G = y0^3 gives the Poisson term -(i/2)[y0^3, y0^3 y1]_*
# = (3/2) y0^5, so deg h = 5 = 2 deg G - 3 against a round-1 bound of 2.
gK, aK = y0 ** 3 * y1, [sp.Integer(1), sp.Integer(0)]
sigK = symbol_series(gK, aK, TH2, Y2, NMAX)
hK = [sigK[mu][2] for mu in range(2)]
dK = deg_h(hK, Y2)
check("S10b[2D] A constant, G = y0^3 y1: deg h = 5 > round-1 bound 2, equals 2 deg G - 3",
      dK == 5 and dK > bound_r1(0, 4) and dK == bound_s2(0, 4),
      "deg h = %d, round-1 bound = %d, corrected bound = %d, h^0 = %s"
      % (dK, bound_r1(0, 4), bound_s2(0, 4), hK[0]))

PROFILES4 = [
    ("S6  (deg G 3, deg A 2)", g4, a4),
    ("S6b (deg G 3, deg A 3)", g4b, a4b),
    ("S6c (deg G 3, deg A 3)", g4c, a4c),
    ("S8  (deg G 2, deg A 2)", g4e, a4e),
    ("S8e (deg G 2, deg A 2)", g4m, a4m),
]
ok4 = True
for tag, gp, ap in PROFILES4:
    sig = symbol_series(gp, ap, TH4, Z, NMAX4)
    da = max(_total_degree(x, Z) for x in ap)
    dg = _total_degree(gp, Z)
    dh = deg_h([sig[mu][2] for mu in range(4)], Z)
    ok4 = ok4 and dh <= bound_s2(da, dg)
    print("       %-24s deg A=%d deg G=%d  deg h=%d  corrected bound=%d  round-1 bound=%d"
          % (tag, da, dg, dh, bound_s2(da, dg), bound_r1(da, dg)))
check("S10c[4D] deg h <= max(deg A + deg G - 2, 2 deg G - 3) on all five 4D profiles", ok4)

# ---------------------------------------------------------------- S6b mechanism (M2)
print("-" * 74)
print("S6b MECHANISM (review-r1 M2): every T_3 vanishes individually")
w6b = theta_grad(g4b, TH4, Z, 4)
T3 = [("T_3(A_%d,G)" % al, t_n(a4b[al], g4b, TH4, 3, Z)) for al in range(4)]
T3 += [("T_3(w^%d,G)" % mu, t_n(w6b[mu], g4b, TH4, 3, Z)) for mu in range(4)]
check("S6bt3  all eight T_3 arguments of the S6b profile vanish individually, so R = 0 "
      "by individual vanishing and not by inter-block cancellation",
      all(v == 0 for _, v in T3), "; ".join("%s = %s" % kv for kv in T3))
check("S6bt3h the T_3 helper has teeth: T_3(z0^3, z1^3) = 36",
      t_n(z0 ** 3, z1 ** 3, TH4, 3, Z) == 36,
      "T_3(z0^3, z1^3) = %s" % t_n(z0 ** 3, z1 ** 3, TH4, 3, Z))

# ================================================================ summary
print("=" * 74)
if FAIL:
    print(f"FAILURES ({len(FAIL)}): {FAIL}")
    print("CHECKS FAILED")
    sys.exit(1)
print(f"ALL CHECKS PASS  ({NPASS[0]} checks)")
print("EXIT 0")