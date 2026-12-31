# verify_341_r1.py  --  proposal 341-a-second-order-operator-identity, round 1
#
# Target: the operator-level second-order identity for the Darboux-class
# Presentation-A lift (Problem A, edge A.beyond-first-order-algebra-all-orders):
#
#   J^X_mu - J'_mu = (J-M)_{sigma^mu}                       (structural, corpus)
#   sigma^mu = y^mu + eps (theta_0 b)^mu + eps^2 h^mu + O(eps^3)   (340, re-derived)
#   =>  J^X_mu - J'_mu
#       = eps (J-M)_{(theta_0 b)^mu} + eps^2 (J-M)_{h^mu} + O(eps^3)
#   and, in the degree regime deg A <= 3, deg G <= 3, deg A + deg G <= 5,
#   both remainders are the fourth-order differential operator
#       (J-M)_f = -1/8 theta^{ab} theta^{cd} (d_a d_c f) d_b d_e .
#
# Corpus anchors (read live, chapters/appH-microscopic-proofs.tex, working tree):
#   L2282-2287  structural operator identity: sigma^mu = symbol of X^mu in the
#               Weyl calculus of the selected Y; J'_mu = sigma^mu(J^Y); for
#               deg sigma <= 2, J^X_mu - J'_mu = -1/8 theta theta (dd sigma) dd
#               exactly, "while in general this is the first term of its Moyal
#               expansion"; J^X - J' annihilates affine functions.
#   L2463       exact identities [ad_G, J_f] = J_{[G,f]_*} and
#               [x^mu, G]_* = i (theta_0 dG)^mu.
#   L2474-2477  (J-M)_f = sum of the even terms of order >= 2 of the Moyal
#               expansion; vanishes for affine f; for deg f <= 3 it is exactly
#               -1/8 theta^{ab} theta^{cd} (d_a d_c f) d_b d_e.
#   L2650       first-order symbol of X in the Weyl calculus of Y:
#               y + eps theta_0 (A - dG).
#   L2656-2657  first-order operator records: J^X = M_{x+eps theta_0 A} +
#               eps (J-M)_{theta_0 A},  J'_G = M_{x+eps theta_0 A} +
#               eps (J-M)_{theta_0 dG}.
#   L2666       first-order difference: omega(J^X) - omega(J'_G) =
#               eps D_omega[(J-M)_{theta_0(A-dG)}] + O(eps^2).
#   L3702-3780  integrated paragraph 340: h^mu = i theta_0^{mu alpha}[A_alpha,G]_*
#               - (i/2)[w^mu,G]_*, w^mu = (theta_0 dG)^mu; corrected degree bound
#               deg h <= max(deg A + deg G - 2, 2 deg G - 3).
#
# Scope of the symbol-level verification below:
#   The operator assembly "J^X - J' = (J-M)_sigma" is the corpus structural
#   identity (L2282-2287 read with L2474-2477); it is consumed, not re-derived.
#   What is verified here is the symbol-level chain:
#     (B) sigma(eps) = y + eps (theta_0 b) + eps^2 h + O(eps^3), via the direct
#         star-series route E^{-1} * X * E AND via the conjugation-flow ODE
#         recursion (two independent routes);
#     (C) the eps-expansion of the difference operator (J-M)_{sigma(eps)} =
#         eps (J-M)_{theta_0 b} + eps^2 (J-M)_h + O(eps^3) (linearity in the
#         symbol, (J-M)_y = 0), and the closed-form exactness regime;
#     (A) the even-order structure of (J-M)_f (odd terms cancel, T_2 is the
#         corpus closed form, exact for deg f <= 3, T_4 nonzero for deg f = 4);
#     (D) first-order consistency with the corpus records L2656-2657/L2666.
#
# Conventions (as in verify_340_r2.py, corpus y^1 <-> y0, y^2 <-> y1):
#   2D model: theta[0,1] = +1.  4D model: theta[0,1] = theta[2,3] = +1.
#   Moyal product  f * g = sum_n (i/2)^n/n! theta^{a1 b1}...theta^{an bn}
#                   (d_a...f)(d_b...g)   (exact for polynomials).
#   Star-exponential  E = exp_*(i eps G) = sum_n (i eps)^n/n! G^{*n}.
#   Y-chart symbol of X:  sigma = E^{-1} * X * E  (the ordering check B4 pins
#   it: the opposite ordering gives b = A + dG, contradicting corpus L2650).
#   (J-M)_f phi = 1/2 (f*phi + phi*f) - f*phi = sum_{n even >= 2} T_n(f,phi).
#
# Run:  python -I verify_341_r1.py
#
# Teeth (checks that fire on known-false variants):
#   A5   deg-4 symbol: closed form NOT exact (T_4 = 1/4 != 0)
#   B4   opposite conjugation ordering: b = A + dG, not A - dG
#   C5   (degA,degG)=(4,1): eps^2 part exact, eps part NOT exact
#   C6   (degA,degG)=(3,3): eps part exact, eps^2 part NOT exact (T_4(h)=-9/4)
#   C7   (degA,degG)=(1,4): eps part exact, eps^2 part NOT exact (deg h = 5)
#   C8   sufficiency-not-necessity witness: (3,3) outside the regime but exact
#   C10  sign/factor teeth on the h formula (w-term sign flip, factor 2 error)

import random
import sys
from itertools import product
from math import factorial

import sympy as sp
from sympy import I, Rational, diff, expand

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
    """All (a-tuple, b-tuple, weight) with nonzero theta^{a1 b1}...theta^{an bn}."""
    nz = [(a, b, theta[a][b]) for a in range(d) for b in range(d) if theta[a][b] != 0]
    out = [((), (), sp.Integer(1))]
    for _ in range(n):
        out = [(a + (x[0],), b + (x[1],), w * x[2]) for (a, b, w) in out for x in nz]
    return out


def moyal(f, g, theta, nmax, ys):
    """Exact Moyal product of polynomial symbols (nmax >= max degree)."""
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


def moyal_term(f, g, theta, n, ys):
    """The n-th Moyal term T_n(f,g) = (i/2)^n/n! theta^{a1b1}...(anbn)(d^a f)(d^b g)."""
    d = len(ys)
    if n == 0:
        return expand(f * g)
    Df = _derivs(f, n, ys, d)
    Dg = _derivs(g, n, ys, d)
    term = sp.Integer(0)
    for a, b, w in _theta_pairs(theta, d, n):
        if Df[a] == 0 or Dg[b] == 0:
            continue
        term = term + w * Df[a] * Dg[b]
    return expand((I / 2) ** n / factorial(n) * term)


def star_series(A, B, theta, nmax, ys, emax):
    """Product of two eps-truncated symbol series under the Moyal product."""
    C = {}
    for p, fa in A.items():
        for q, gb in B.items():
            if fa == 0 or gb == 0:
                continue
            if p + q > emax:
                continue
            C[p + q] = C.get(p + q, sp.Integer(0)) + moyal(fa, gb, theta, nmax, ys)
    return {p: expand(v) for p, v in C.items() if p <= emax}


# ---------------------------------------------------------------- new objects
def jm(f, phi, theta, ys):
    """(J-M)_f phi = 1/2 (f*phi + phi*f) - f*phi, exact for polynomials."""
    nmax = max(_total_degree(f, ys), _total_degree(phi, ys))
    return expand(Rational(1, 2) * (moyal(f, phi, theta, nmax, ys)
                                    + moyal(phi, f, theta, nmax, ys)) - f * phi)


def jm_even(f, phi, theta, ys):
    """Sum of T_n(f,phi) over even n, 2 <= n <= max(deg f, deg phi)."""
    nmax = max(_total_degree(f, ys), _total_degree(phi, ys))
    s = sp.Integer(0)
    for n in range(2, nmax + 1, 2):
        s = s + moyal_term(f, phi, theta, n, ys)
    return expand(s)


def jm_closed(f, phi, theta, ys):
    """Corpus closed form (L2476): -1/8 theta^{ab} theta^{cd} (d_a d_c f)(d_b d_e phi).

    Crossed pairing: theta^{ab} pairs f's index a with phi's index b, and
    theta^{cd} pairs f's index c with phi's index d.  This is exactly T_2(f,phi).
    """
    d = len(ys)
    s = sp.Integer(0)
    for a in range(d):
        for b in range(d):
            for c in range(d):
                for e in range(d):
                    if theta[a][b] == 0 or theta[c][e] == 0:
                        continue
                    s = s + theta[a][b] * theta[c][e] * diff(f, ys[a], ys[c]) * diff(phi, ys[b], ys[e])
    return expand(-Rational(1, 8) * s)


def make_theta(d, pairs):
    th = [[sp.Integer(0)] * d for _ in range(d)]
    for (a, b) in pairs:
        th[a][b] = sp.Integer(1)
        th[b][a] = sp.Integer(-1)
    return th


def contract(theta, vec, d):
    """(theta_0 vec)^mu = theta^{mu alpha} vec_alpha."""
    return [expand(sum(theta[mu][al] * vec[al] for al in range(d))) for mu in range(d)]


def theta_grad(f, theta, ys, d):
    """(theta_0 partial f)^mu."""
    return contract(theta, [diff(f, ys[al]) for al in range(d)], d)


def ad(f, g, theta, nmax, ys):
    return expand(moyal(f, g, theta, nmax, ys) - moyal(g, f, theta, nmax, ys))


def h_formula(A, G, theta, nmax, ys, d):
    """h^mu = i theta^{mu alpha}[A_alpha,G]_* - (i/2)[(theta_0 partial G)^mu, G]_*."""
    w = theta_grad(G, theta, ys, d)
    out = []
    for mu in range(d):
        t1 = I * sum(theta[mu][al] * ad(A[al], G, theta, nmax, ys) for al in range(d))
        t2 = Rational(-1, 2) * I * ad(w[mu], G, theta, nmax, ys)
        out.append(expand(t1 + t2))
    return out


def b_vec(A, G, ys, d):
    """b_alpha = A_alpha - partial_alpha G."""
    return [expand(A[al] - diff(G, ys[al])) for al in range(d)]


def flow_apply(f, G, theta, nmax, ys, N):
    """F_n[f] for n = 0..N:  F_0 = id,  F_n = (-i/n)[G, F_{n-1}]_*."""
    out = [expand(f)]
    for n in range(1, N + 1):
        out.append(expand(Rational(-1) * I / n * ad(G, out[-1], theta, nmax, ys)))
    return out


def sigma_ode(A, G, theta, ys, d, nmax):
    """sigma^mu via the conjugation-flow recursion.

    F = E^{-1}*(.) *E satisfies dF/deps = -i[G,F]_*, F_0 = id, so
    F_n = (-i/n)[G,F_{n-1}]_* and sigma = F[x + eps theta_0 A] =
    F[x] + eps F[theta_0 A] gives sigma_n = F_n[x^mu] + F_{n-1}[(theta_0 A)^mu].
    Returns [sigma_0, sigma_1, sigma_2] per mu.
    """
    out = []
    for mu in range(d):
        Fx = flow_apply(ys[mu], G, theta, nmax, ys, 2)
        tam = contract(theta, A, d)[mu]
        Fa = flow_apply(tam, G, theta, nmax, ys, 2)
        sig = [expand(Fx[0]),
               expand(Fx[1] + Fa[0]),
               expand(Fx[2] + Fa[1])]
        out.append(sig)
    return out


def sigma_direct(A, G, theta, ys, d, emax=2):
    """sigma^mu = E^{-1} * X^mu * E,  E = exp_*(i eps G),  X^mu = y^mu + eps (theta A)^mu.

    Returns [c0, c1, c2] per mu with sigma^mu = c0 + eps c1 + eps^2 c2 + O(eps^3).
    """
    nmax = max(max(_total_degree(f, ys) for f in A), _total_degree(G, ys)) + 2
    gg = moyal(G, G, theta, nmax, ys)
    gstar = {0: sp.Integer(1), 1: I * G, 2: Rational(-1, 2) * gg}
    gistar = {0: sp.Integer(1), 1: -I * G, 2: Rational(-1, 2) * gg}
    tA = contract(theta, A, d)
    out = []
    for mu in range(d):
        Xm = {0: ys[mu], 1: expand(tA[mu])}
        t1 = star_series(Xm, gstar, theta, nmax, ys, emax)
        t2 = star_series(gistar, t1, theta, nmax, ys, emax)
        out.append([expand(t2.get(p, sp.Integer(0))) for p in range(emax + 1)])
    return out


def sigma_direct_rev(A, G, theta, ys, d, emax=2):
    """Opposite ordering E * X^mu * E^{-1} (the B4 tooth)."""
    nmax = max(max(_total_degree(f, ys) for f in A), _total_degree(G, ys)) + 2
    gg = moyal(G, G, theta, nmax, ys)
    gstar = {0: sp.Integer(1), 1: I * G, 2: Rational(-1, 2) * gg}
    gistar = {0: sp.Integer(1), 1: -I * G, 2: Rational(-1, 2) * gg}
    tA = contract(theta, A, d)
    out = []
    for mu in range(d):
        Xm = {0: ys[mu], 1: expand(tA[mu])}
        t1 = star_series(Xm, gistar, theta, nmax, ys, emax)
        t2 = star_series(gstar, t1, theta, nmax, ys, emax)
        out.append([expand(t2.get(p, sp.Integer(0))) for p in range(emax + 1)])
    return out


# ---------------------------------------------------------------- profiles
def monomials_upto(dg, d):
    return [exps for exps in product(range(dg + 1), repeat=d) if sum(exps) <= dg]


def rand_poly(dg, ys, rng):
    """Random integer-coefficient polynomial of exact total degree dg (dg>=1)."""
    d = len(ys)
    while True:
        f = sp.Integer(0)
        for exps in monomials_upto(dg, d):
            c = rng.randint(-3, 3)
            if c != 0:
                mono = sp.Integer(1)
                for i in range(d):
                    mono = mono * ys[i] ** exps[i]
                f = f + c * mono
        if _total_degree(f, ys) == dg:
            return expand(f)


def rand_const(rng):
    return sp.Integer(rng.randint(-3, 3))


def rand_profile(dgA, dgG, ys, d, rng):
    A = [rand_poly(dgA, ys, rng) if dgA >= 1 else rand_const(rng) for _ in range(d)]
    G = rand_poly(dgG, ys, rng) if dgG >= 1 else rand_const(rng)
    return A, G


# ================================================================ models
y0, y1 = sp.symbols("y0 y1")
Y2 = [y0, y1]
TH2 = make_theta(2, [(0, 1)])
PHI2 = y0 ** 2 * y1 ** 2          # test function, d_0 d_1 PHI2 = 4

y2, y3 = sp.symbols("y2 y3")
Y4 = [y0, y1, y2, y3]
TH4 = make_theta(4, [(0, 1), (2, 3)])
PHI4 = y0 ** 2 * y1 ** 2 + y2 ** 2 * y3 ** 2

rng = random.Random(341)


def nmax2(ys, degs):
    return max(degs) + 2


print("=" * 74)
print("GROUP A: structure of (J-M)_f   [2D model, theta[0,1]=1, phi = y0^2 y1^2]")
print("=" * 74)

# A1: (J-M)_f = sum of even Moyal terms T_n(f,phi), n >= 2 (odd terms cancel).
f_list = [
    rand_poly(1, Y2, rng), rand_poly(2, Y2, rng), rand_poly(3, Y2, rng),
    rand_poly(4, Y2, rng), rand_poly(5, Y2, rng),
    y0 ** 3 * y1 ** 2, y0 ** 2 * y1 ** 3, y0 ** 4, y0 ** 2 * y1 ** 2,
]
okA1 = True
for f in f_list:
    okA1 = okA1 and check("A1 jm == even-sum  deg f=%d" % _total_degree(f, Y2),
                          jm(f, PHI2, TH2, Y2) == jm_even(f, PHI2, TH2, Y2))

# A2: odd-order cancellation T_n(f,phi) + T_n(phi,f) = 0, n = 1, 3.
f4 = y0 ** 2 * y1 ** 2 + y0 ** 4
okA2 = all(check("A2 odd cancellation n=%d" % n,
                 moyal_term(f4, PHI2, TH2, n, Y2) + moyal_term(PHI2, f4, TH2, n, Y2) == 0)
           for n in (1, 3))

# A3: T_2 = corpus closed form (crossed pairing).
okA3 = all(check("A3 T_2 == closed form  deg f=%d" % _total_degree(f, Y2),
                 moyal_term(f, PHI2, TH2, 2, Y2) == jm_closed(f, PHI2, TH2, Y2))
           for f in f_list)

# A4: exactness for deg f <= 3.
okA4 = True
for dg in (0, 1, 2, 3):
    for t in range(2):
        f = rand_poly(dg, Y2, rng) if dg >= 1 else rand_const(rng)
        okA4 = okA4 and check("A4 deg f=%d exact: jm == closed" % dg,
                              jm(f, PHI2, TH2, Y2) == jm_closed(f, PHI2, TH2, Y2))

# A5 (TOOTH): deg f = 4 with d_0 d_1 f != 0: closed form NOT exact; the
# difference is exactly T_4 and T_4 = 1/4 != 0 (phi = y0^2 y1^2).
f_tooth = y0 ** 2 * y1 ** 2 + y0 ** 4
diff_tooth = expand(jm(f_tooth, PHI2, TH2, Y2) - jm_closed(f_tooth, PHI2, TH2, Y2))
T4_tooth = moyal_term(f_tooth, PHI2, TH2, 4, Y2)
check("A5a deg-4: jm - closed == T_4", diff_tooth == T4_tooth,
      "T_4 = %s" % T4_tooth)
check("A5b deg-4 TOOTH: T_4 != 0 (closed form not exact in general)",
      T4_tooth != 0, "T_4 = %s" % T4_tooth)
check("A5c deg-4: T_4 == 1/16 * d0 d1 f  (2D coefficient check)",
      T4_tooth == Rational(1, 16) * diff(f_tooth, y0, y0, y1, y1),
      "T_4 = %s" % T4_tooth)

print()
print("=" * 74)
print("GROUP B: second-order symbol sigma(eps)   [two independent routes]")
print("=" * 74)

# B1: exact corpus identity [y^mu, G]_* = i (theta_0 dG)^mu  (L2463, in the Y-chart).
okB1 = True
for dgG in (1, 2, 3, 4):
    G = rand_poly(dgG, Y2, rng)
    w = theta_grad(G, TH2, Y2, 2)
    for mu in range(2):
        okB1 = okB1 and check("B1 [y^%d,G]_* == i(theta_0 dG)^%d  degG=%d" % (mu, mu, dgG),
                              expand(ad(Y2[mu], G, TH2, dgG, Y2)) == expand(I * w[mu]))

# Representative profiles for the two-route comparison.
REP = {
    "R1 (2,2)": ([y0 ** 2 + y0 * y1, y1 ** 2 - y0], y0 * y1 + y0 ** 2),
    "R2 (3,1)": ([y0 ** 3, y0 * y1 ** 2 - y1], y0 + y1 ** 2),
    "R3 (1,3)": ([y0, y1 ** 2], y0 ** 3 + y0 * y1 ** 2),
}
okB2 = True
for name, (A, G) in REP.items():
    nmax = nmax2(Y2, [_total_degree(f, Y2) for f in A] + [_total_degree(G, Y2)])
    sd = sigma_direct(A, G, TH2, Y2, 2)
    so = sigma_ode(A, G, TH2, Y2, 2, nmax)
    tb = contract(TH2, b_vec(A, G, Y2, 2), 2)
    hh = h_formula(A, G, TH2, nmax, Y2, 2)
    for mu in range(2):
        okB2 = okB2 and check("B2a %s mu=%d: direct c0 == y^mu" % (name, mu),
                              sd[mu][0] == Y2[mu])
        okB2 = okB2 and check("B2a %s mu=%d: direct c1 == (theta_0 b)^mu" % (name, mu),
                              sd[mu][1] == tb[mu])
        okB2 = okB2 and check("B2a %s mu=%d: direct c2 == h^mu" % (name, mu),
                              sd[mu][2] == hh[mu])
        okB2 = okB2 and check("B2b %s mu=%d: ODE route == direct route" % (name, mu),
                              so[mu] == sd[mu])

# B3: E^{-1} * E = 1 + O(eps^3) (the truncation is consistent to the order used).
G = REP["R1 (2,2)"][1]
nmax = nmax2(Y2, [_total_degree(G, Y2)])
gg = moyal(G, G, TH2, nmax, Y2)
gstar = {0: sp.Integer(1), 1: I * G, 2: Rational(-1, 2) * gg}
gistar = {0: sp.Integer(1), 1: -I * G, 2: Rational(-1, 2) * gg}
prod = star_series(gistar, gstar, TH2, nmax, Y2, 2)
check("B3 E^{-1}*E == 1 + O(eps^3)",
      prod.get(0, 0) == 1 and prod.get(1, 0) == 0 and prod.get(2, 0) == 0,
      "coeffs: %s" % {k: str(v) for k, v in sorted(prod.items())})

# B4 (TOOTH): opposite ordering gives b = A + dG, contradicting corpus L2650.
A, G = REP["R1 (2,2)"][0], REP["R1 (2,2)"][1]
nmax = nmax2(Y2, [_total_degree(f, Y2) for f in A] + [_total_degree(G, Y2)])
sr = sigma_direct_rev(A, G, TH2, Y2, 2)
tAplus = contract(TH2, [expand(A[al] + diff(G, Y2[al])) for al in range(2)], 2)
tb = contract(TH2, b_vec(A, G, Y2, 2), 2)
okB4 = True
for mu in range(2):
    okB4 = okB4 and check("B4a rev ordering c1 == (theta_0 (A+dG))^mu  mu=%d" % mu,
                          sr[mu][1] == tAplus[mu])
    okB4 = okB4 and check("B4b rev ordering c1 != (theta_0 b)^mu  mu=%d (TOOTH)" % mu,
                          sr[mu][1] != tb[mu])

print()
print("=" * 74)
print("GROUP C: operator identity and degree regime")
print("=" * 74)

# C1: linearity in the symbol and annihilation of affine symbols / affine inputs.
A, G = REP["R1 (2,2)"][0], REP["R1 (2,2)"][1]
nmax = nmax2(Y2, [_total_degree(f, Y2) for f in A] + [_total_degree(G, Y2)])
hh = h_formula(A, G, TH2, nmax, Y2, 2)
tb = contract(TH2, b_vec(A, G, Y2, 2), 2)
f1, f2 = rand_poly(2, Y2, rng), rand_poly(3, Y2, rng)
check("C1a jm linear (sum)",
      jm(expand(f1 + f2), PHI2, TH2, Y2) == expand(jm(f1, PHI2, TH2, Y2) + jm(f2, PHI2, TH2, Y2)))
check("C1b jm linear (scalar)",
      jm(expand(3 * f1), PHI2, TH2, Y2) == expand(3 * jm(f1, PHI2, TH2, Y2)))
check("C1c (J-M)_{y^mu} = 0 (affine symbol annihilated)",
      all(jm(Y2[mu], PHI2, TH2, Y2) == 0 for mu in range(2)))
check("C1d (J-M)_f annihilates affine inputs (L2283)",
      jm(hh[0], y0 + 2 * y1 + 5, TH2, Y2) == 0 and jm(tb[0], 3, TH2, Y2) == 0)

# C2: eps-expansion of the difference operator, end to end through the full
# sigma(eps) series:  D_k = 1/2(sigma_k*phi + phi*sigma_k) - sigma_k phi,
# and D_1 = (J-M)_{(theta_0 b)^mu} phi,  D_2 = (J-M)_{h^mu} phi.
okC2 = True
for name, (A, G) in REP.items():
    nmax = nmax2(Y2, [_total_degree(f, Y2) for f in A] + [_total_degree(G, Y2)])
    sd = sigma_direct(A, G, TH2, Y2, 2)
    tb = contract(TH2, b_vec(A, G, Y2, 2), 2)
    hh = h_formula(A, G, TH2, nmax, Y2, 2)
    for mu in range(2):
        D1 = jm(sd[mu][1], PHI2, TH2, Y2)
        D2 = jm(sd[mu][2], PHI2, TH2, Y2)
        okC2 = okC2 and check("C2 %s mu=%d: D_0 = (J-M)_{y} = 0" % (name, mu),
                              jm(sd[mu][0], PHI2, TH2, Y2) == 0)
        okC2 = okC2 and check("C2 %s mu=%d: D_1 == (J-M)_{(theta_0 b)^mu}" % (name, mu),
                              D1 == jm(tb[mu], PHI2, TH2, Y2))
        okC2 = okC2 and check("C2 %s mu=%d: D_2 == (J-M)_{h^mu}" % (name, mu),
                              D2 == jm(hh[mu], PHI2, TH2, Y2))

# C3: regime grid, 2D.  All (degA, degG) with degA <= 3, degG <= 3,
# degA + degG <= 5, one generic profile each: the full identity holds with both
# remainders equal to the fourth-order closed form.
print()
print("-- C3 regime grid (2D): degA <= 3, degG <= 3, degA+degG <= 5 --")
okC3 = True
for dgA in range(4):
    for dgG in range(4):
        if dgA + dgG > 5:
            continue
        A, G = rand_profile(dgA, dgG, Y2, 2, rng)
        nmax = nmax2(Y2, [_total_degree(f, Y2) for f in A] + [_total_degree(G, Y2)])
        tb = contract(TH2, b_vec(A, G, Y2, 2), 2)
        hh = h_formula(A, G, TH2, nmax, Y2, 2)
        sd = sigma_direct(A, G, TH2, Y2, 2)
        tag = "(%d,%d)" % (dgA, dgG)
        degs_ok = all(_total_degree(tb[mu], Y2) <= 3 and _total_degree(hh[mu], Y2) <= 3
                      for mu in range(2))
        print("   %s  deg(theta_0 b) = %s,  deg h = %s" %
              (tag, [_total_degree(tb[mu], Y2) for mu in range(2)],
               [_total_degree(hh[mu], Y2) for mu in range(2)]))
        okC3 = okC3 and check("C3 %s degrees within regime (<=3)" % tag, degs_ok)
        for mu in range(2):
            okC3 = okC3 and check("C3 %s mu=%d: sigma c1 == (theta_0 b)^mu" % (tag, mu),
                                  sd[mu][1] == tb[mu])
            okC3 = okC3 and check("C3 %s mu=%d: sigma c2 == h^mu" % (tag, mu),
                                  sd[mu][2] == hh[mu])
            okC3 = okC3 and check("C3 %s mu=%d: eps part exact (jm == closed)" % (tag, mu),
                                  jm(tb[mu], PHI2, TH2, Y2) == jm_closed(tb[mu], PHI2, TH2, Y2))
            okC3 = okC3 and check("C3 %s mu=%d: eps^2 part exact (jm == closed)" % (tag, mu),
                                  jm(hh[mu], PHI2, TH2, Y2) == jm_closed(hh[mu], PHI2, TH2, Y2))
            okC3 = okC3 and check("C3 %s mu=%d: full identity closed form" % (tag, mu),
                                  jm(sd[mu][1], PHI2, TH2, Y2) == jm_closed(tb[mu], PHI2, TH2, Y2)
                                  and jm(sd[mu][2], PHI2, TH2, Y2) == jm_closed(hh[mu], PHI2, TH2, Y2))

# C4: 4D model in regime.
print()
print("-- C4 4D model: theta[0,1]=theta[2,3]=1 --")
okC4 = True
for dgA, dgG in [(2, 2), (1, 3), (2, 1), (3, 2), (1, 2), (0, 3)]:
    A = [rand_poly(dgA, Y4, rng) if dgA >= 1 else rand_const(rng) for _ in range(4)]
    G = rand_poly(dgG, Y4, rng) if dgG >= 1 else rand_const(rng)
    nmax = nmax2(Y4, [_total_degree(f, Y4) for f in A] + [_total_degree(G, Y4)])
    tb = contract(TH4, b_vec(A, G, Y4, 4), 4)
    hh = h_formula(A, G, TH4, nmax, Y4, 4)
    sd = sigma_direct(A, G, TH4, Y4, 4)
    tag = "4D (%d,%d)" % (dgA, dgG)
    degs_ok = all(_total_degree(tb[mu], Y4) <= 3 and _total_degree(hh[mu], Y4) <= 3
                  for mu in range(4))
    print("   %s  deg(theta_0 b) max = %s,  deg h max = %s" %
          (tag, max(_total_degree(tb[mu], Y4) for mu in range(4)),
           max(_total_degree(hh[mu], Y4) for mu in range(4))))
    okC4 = okC4 and check("C4 %s degrees within regime (<=3)" % tag, degs_ok)
    for mu in range(4):
        okC4 = okC4 and check("C4 %s mu=%d: sigma c1 == (theta_0 b)^mu" % (tag, mu),
                              sd[mu][1] == tb[mu])
        okC4 = okC4 and check("C4 %s mu=%d: sigma c2 == h^mu" % (tag, mu),
                              sd[mu][2] == hh[mu])
        okC4 = okC4 and check("C4 %s mu=%d: eps part exact" % (tag, mu),
                              jm(tb[mu], PHI4, TH4, Y4) == jm_closed(tb[mu], PHI4, TH4, Y4))
        okC4 = okC4 and check("C4 %s mu=%d: eps^2 part exact" % (tag, mu),
                              jm(hh[mu], PHI4, TH4, Y4) == jm_closed(hh[mu], PHI4, TH4, Y4))

# C5 (TOOTH): (degA,degG) = (4,1).  eps^2 part exact (deg h <= 3 by the
# corrected bound max(4+1-2, 2-3) = 3), eps part NOT exact (deg(theta_0 b) = 4).
print()
print("-- C5/C6/C7/C8 regime-boundary teeth --")
A5 = [sp.Integer(0), y0 ** 2 * y1 ** 2]
G5 = y0
nmax = nmax2(Y2, [4, 1])
tb5 = contract(TH2, b_vec(A5, G5, Y2, 2), 2)
hh5 = h_formula(A5, G5, TH2, nmax, Y2, 2)
print("   C5 (4,1): (theta_0 b)^0 = %s,  h^0 = %s" % (tb5[0], hh5[0]))
check("C5a (4,1): deg h <= 3 (eps^2 regime holds)",
      all(_total_degree(hh5[mu], Y2) <= 3 for mu in range(2)))
check("C5b (4,1): eps^2 part exact",
      jm(hh5[0], PHI2, TH2, Y2) == jm_closed(hh5[0], PHI2, TH2, Y2))
d5 = expand(jm(tb5[0], PHI2, TH2, Y2) - jm_closed(tb5[0], PHI2, TH2, Y2))
check("C5c (4,1) TOOTH: eps part NOT exact; jm - closed == T_4 != 0",
      d5 == moyal_term(tb5[0], PHI2, TH2, 4, Y2) and d5 != 0,
      "jm-closed = %s" % d5)

# C6 (TOOTH): (degA,degG) = (3,3), outside the regime (sum 6 > 5).
# eps part exact (deg b = 3); eps^2 part NOT exact: deg h^0 = 4, T_4(h^0) = -9/4.
# The commutator [A_1,G]_* feeds h^0, so A_1 (not A_0) carries the cubic.
A6 = [sp.Integer(0), y0 ** 3]
G6 = y1 ** 3
nmax = nmax2(Y2, [3, 3])
tb6 = contract(TH2, b_vec(A6, G6, Y2, 2), 2)
hh6 = h_formula(A6, G6, TH2, nmax, Y2, 2)
print("   C6 (3,3): h^0 = %s" % hh6[0])
check("C6a (3,3): eps part exact (deg b = 3)",
      all(jm(tb6[mu], PHI2, TH2, Y2) == jm_closed(tb6[mu], PHI2, TH2, Y2) for mu in range(2)))
check("C6b (3,3): deg h^0 = 4 (outside the eps^2 regime)",
      _total_degree(hh6[0], Y2) == 4)
d6 = expand(jm(hh6[0], PHI2, TH2, Y2) - jm_closed(hh6[0], PHI2, TH2, Y2))
check("C6c (3,3) TOOTH: eps^2 part NOT exact; jm - closed == T_4 = -9/4",
      d6 == moyal_term(hh6[0], PHI2, TH2, 4, Y2) and d6 == Rational(-9, 4),
      "jm-closed = %s" % d6)

# C7 (TOOTH): (degA,degG) = (1,4).  eps part exact (deg b = 3); eps^2 part
# NOT exact: deg h = 5 via the w-branch bound 2 degG - 3 = 5.
A7 = [sp.Integer(0), y0]
G7 = y0 ** 2 * y1 ** 2
nmax = nmax2(Y2, [1, 4])
tb7 = contract(TH2, b_vec(A7, G7, Y2, 2), 2)
hh7 = h_formula(A7, G7, TH2, nmax, Y2, 2)
print("   C7 (1,4): h^0 = %s" % hh7[0])
check("C7a (1,4): eps part exact (deg b = 3)",
      all(jm(tb7[mu], PHI2, TH2, Y2) == jm_closed(tb7[mu], PHI2, TH2, Y2) for mu in range(2)))
check("C7b (1,4): deg h^0 = 5 (w-branch bound 2degG-3 = 5 attained)",
      _total_degree(hh7[0], Y2) == 5)
d7 = expand(jm(hh7[0], PHI2, TH2, Y2) - jm_closed(hh7[0], PHI2, TH2, Y2))
check("C7c (1,4) TOOTH: eps^2 part NOT exact; jm - closed == T_4 != 0",
      d7 == moyal_term(hh7[0], PHI2, TH2, 4, Y2) and d7 != 0,
      "jm-closed = %s" % d7)

# C8: sufficiency-not-necessity witness.  (3,3) is outside the regime
# (sum 6 > 5) but this profile has deg h <= 3 by cancellation, so the
# identity is still exact: the regime is sufficient, not necessary.
A8 = [y1 ** 3, y0]
G8 = y1 ** 3
nmax = nmax2(Y2, [3, 3])
tb8 = contract(TH2, b_vec(A8, G8, Y2, 2), 2)
hh8 = h_formula(A8, G8, TH2, nmax, Y2, 2)
print("   C8 witness (3,3): h^0 = %s,  h^1 = %s" % (hh8[0], hh8[1]))
check("C8a witness: deg h <= 3 by cancellation (outside regime)",
      all(_total_degree(hh8[mu], Y2) <= 3 for mu in range(2)))
check("C8b witness: identity still exact (regime sufficient, not necessary)",
      all(jm(hh8[mu], PHI2, TH2, Y2) == jm_closed(hh8[mu], PHI2, TH2, Y2) for mu in range(2))
      and all(jm(tb8[mu], PHI2, TH2, Y2) == jm_closed(tb8[mu], PHI2, TH2, Y2) for mu in range(2)))

# C10 (TOOTH): sign/factor teeth on the h formula.
A, G = REP["R2 (3,1)"][0], REP["R2 (3,1)"][1]
nmax = nmax2(Y2, [_total_degree(f, Y2) for f in A] + [_total_degree(G, Y2)])
w = theta_grad(G, TH2, Y2, 2)
h_wrong_sign = [expand(I * sum(TH2[mu][al] * ad(A[al], G, TH2, nmax, Y2) for al in range(2))
                       + Rational(1, 2) * I * ad(w[mu], G, TH2, nmax, Y2)) for mu in range(2)]
h_wrong_factor = [expand(I * sum(TH2[mu][al] * ad(A[al], G, TH2, nmax, Y2) for al in range(2))
                         - I * ad(w[mu], G, TH2, nmax, Y2)) for mu in range(2)]
hh = h_formula(A, G, TH2, nmax, Y2, 2)
check("C10a TOOTH: w-term sign flip gives a different h (sign pinned)",
      any(h_wrong_sign[mu] != hh[mu] for mu in range(2)))
check("C10b TOOTH: w-term factor-2 error gives a different h (factor pinned)",
      any(h_wrong_factor[mu] != hh[mu] for mu in range(2)))

print()
print("=" * 74)
print("GROUP D: first-order consistency with the corpus records")
print("=" * 74)

# D1: (J-M)_{theta_0 A} - (J-M)_{theta_0 b} = (J-M)_{theta_0 dG} (linearity);
# this is the difference of the two first-order records L2656-2657 and equals
# the first-order difference L2666 uses.
okD1 = True
for name, (A, G) in REP.items():
    nmax = nmax2(Y2, [_total_degree(f, Y2) for f in A] + [_total_degree(G, Y2)])
    tA = contract(TH2, A, 2)
    tb = contract(TH2, b_vec(A, G, Y2, 2), 2)
    tw = theta_grad(G, TH2, Y2, 2)
    for mu in range(2):
        okD1 = okD1 and check("D1 %s mu=%d: jm(theta_0 A) - jm(theta_0 b) == jm(theta_0 dG)" % (name, mu),
                              expand(jm(tA[mu], PHI2, TH2, Y2) - jm(tb[mu], PHI2, TH2, Y2))
                              == jm(tw[mu], PHI2, TH2, Y2))

# D2: the structural identity at O(eps) reproduces the first-order records:
# D_1 = (J-M)_{(theta_0 b)^mu} = (J-M)_{(theta_0 A)^mu} - (J-M)_{(theta_0 dG)^mu}.
okD2 = True
for name, (A, G) in REP.items():
    nmax = nmax2(Y2, [_total_degree(f, Y2) for f in A] + [_total_degree(G, Y2)])
    sd = sigma_direct(A, G, TH2, Y2, 2)
    tA = contract(TH2, A, 2)
    tw = theta_grad(G, TH2, Y2, 2)
    for mu in range(2):
        D1 = jm(sd[mu][1], PHI2, TH2, Y2)
        okD2 = okD2 and check("D2 %s mu=%d: O(eps) difference == record difference" % (name, mu),
                              D1 == expand(jm(tA[mu], PHI2, TH2, Y2) - jm(tw[mu], PHI2, TH2, Y2)))

# D3: first-order symbol record L2650: sigma_1 = (theta_0 (A - dG))^mu already
# checked in B2a/C3; here the 4D version on one profile.
A = [rand_poly(2, Y4, rng) for _ in range(4)]
G = rand_poly(2, Y4, rng)
nmax = nmax2(Y4, [_total_degree(f, Y4) for f in A] + [_total_degree(G, Y4)])
sd = sigma_direct(A, G, TH4, Y4, 4)
tb = contract(TH4, b_vec(A, G, Y4, 4), 4)
check("D3 4D first-order symbol record: c1 == (theta_0 (A-dG))^mu",
      all(sd[mu][1] == tb[mu] for mu in range(4)))

# ---------------------------------------------------------------- summary
print()
print("=" * 74)
if FAIL:
    print("FAILURES (%d):" % len(FAIL))
    for f_ in FAIL:
        print("  " + f_)
    print("checks passed: %d" % NPASS[0])
    sys.exit(1)
print("ALL CHECKS PASSED (%d)" % NPASS[0])
sys.exit(0)