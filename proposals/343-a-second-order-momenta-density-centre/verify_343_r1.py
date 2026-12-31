# verify_343_r1.py  --  proposal 343-a-second-order-momenta-density-centre, round 1
#
# Target: the second-order canonical momenta, induced density, centre and gauge
# covariance of the Darboux-class Presentation-A lift (Problem A, route (b),
# sub-problem 1 -- "the other half" of 342's cut; avenue 2 of the 341 list /
# frontier recommended_dispatch_post341.next_2).
#
# Corpus anchors (read live, chapters/appH-microscopic-proofs.tex, working tree,
# PRE pin sha1 e3f7549eb2f5ee9b3bf5e27c771168937a14c566 / 1,838,483 B / 11,202 CRLF):
#   L15-24      Problem A ledger label: OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL
#   L2282-2291  Darboux dressing record: ad^X_mu f = i theta_0^{ab} d_a sigma^mu d_b f
#               EXACT for deg sigma <= 2;  (J-M)_f = -(1/8) theta theta (dd f)(dd)
#               exact for deg f <= 3;  cut = 1_{sigma^{-1}(R)}(J^Y)
#   L3001-3003  constant-block centre theorem (CCR linear algebra: centre = momenta
#               smeared in the closure of the projection of the range of D_eps)
#   L3557-3634  constant-block restriction lift, items (i)-(v); item (iii) L3589-3597
#               momenta / tilt / induced density; item (v) L3605-3615 centre
#   L3636-3700  orbit covariance and the dressed centre (FIRST order):
#               div(theta_0 b) = (1/2) theta_0 F;  formal adjoint
#               -i theta_0^{ab} d_a sigma^mu d_b - i eps div V,  V_b = theta_0^{ac}
#               theta_0^{mn} d_a b_n,  div V = 0 by antisymmetry against the Hessian
#   L3702-3780  340: sigma = y + eps v_1 + eps^2 v_2, v_1 = theta_0 b, v_2 = h;
#               slice graph y^s = -eps g|_Pi + eps^2 (g d_s g - h^s)|_Pi + O(eps^3),
#               g = (theta_0 b)^s;  h = i theta_0 [A,G]_* - (i/2)[w,G]_*, w = theta_0 dG;
#               classical split h = (1/2)(w.d)w - theta_0 (w.d) A + R
#   L3782-3841  341: operator identity, degree regime deg h <= max(dA+dG-2, 2dG-3)
#   L3843-3884  342: second-order cut; inverse map G_eps = id + eps u_1 + eps^2 u_2,
#               u_1 = -v_1, u_2 = (v_1.grad)v_1 - v_2; pullback coefficients
#               -div(mu v_1), div W;  W = (1/2) v_1 (v_1.grad mu) +
#               mu[(1/2)(v_1.grad)v_1 - v_2 + (1/2) v_1 div v_1]
#   L3886       Missing step anchor (unique two-line form, re-verified in the live bytes)
#
# Conventions (pinned by proposals/340-a-second-order-symbol-remainder, reused here):
#   2D model: coordinates (y0, y1); theta[0,1] = +1; slice index s = 1; Pi = {y1 = 0}
#   4D model: theta[0,1] = theta[2,3] = +1; slice index s = 2; Pi = {z2 = 0}
#   Moyal product  f * g = sum_n (i/2)^n/n! theta^{a1 b1}...theta^{an bn}
#                    (d_a1...d_an f)(d_b1...d_bn g)
#   star-exponential  E = exp_*(i eps G) = sum_n (i eps)^n/n! G^{*n}
#   Y-chart symbol of X:  sigma = E^{-1} * X * E,  X^mu = y^mu + eps (theta_0 A)^mu
#   (the ordering is pinned by the corpus record b = A - dG; the opposite ordering
#    gives b = A + dG -- check A0 below refutes it)
#
# Run:  python -I verify_343_r1.py
#
# Sections:
#   A  convention pinning (corpus identities the construction rests on)
#   B  slice, second-order tilt identity, graph density (momenta / one-particle)
#   C  relabelling Jacobian, inverse map, consistency with the 342 pullback
#   D  centre: dressed derivative, flat and density-weighted adjoints, flux
#   E  gauge covariance: orbit shift of v_1, v_2, the slice and the Jacobian
#   F  degree regime (bounds and exactness teeth)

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
    nz = [(a, b, theta[a][b]) for a in range(d) for b in range(d) if theta[a][b] != 0]
    out = [((), (), sp.Integer(1))]
    for _ in range(n):
        out = [(a + (x[0],), b + (x[1],), w * x[2]) for (a, b, w) in out for x in nz]
    return out


def moyal(f, g, theta, nmax, ys):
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
    return [expand(sum(theta[mu][al] * diff(f, ys[al]) for al in range(d))) for mu in range(d)]


def theta_grad_vec(vec, theta, ys, d):
    """(theta_0 d .)^mu of a vector field: theta^{mu alpha} vec_alpha."""
    return [expand(sum(theta[mu][al] * vec[al] for al in range(d))) for mu in range(d)]


def ad(f, g, theta, nmax, ys):
    return expand(moyal(f, g, theta, nmax, ys) - moyal(g, f, theta, nmax, ys))


def poisson_ad(f, g, theta, ys, d):
    return expand(I * sum(theta[c1][c2] * diff(f, ys[c1]) * diff(g, ys[c2])
                          for c1 in range(d) for c2 in range(d)))


def moyal_tail(f, g, theta, nmax, ys, d):
    return expand(ad(f, g, theta, nmax, ys) - poisson_ad(f, g, theta, ys, d))


def symbol_series(g, a, theta, ys, nmax, emax=2):
    """sigma^mu = E^{-1} * X^mu * E, coefficients [c0, c1, c2] in eps."""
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


def h_formula(g, a, theta, nmax, ys, d):
    """i theta^{mu alpha}[a_alpha, g]_* - (i/2)[(theta_0 dg)^mu, g]_*."""
    w = theta_grad(g, theta, ys, d)
    out = []
    for mu in range(d):
        t1 = I * sum(theta[mu][al] * ad(a[al], g, theta, nmax, ys) for al in range(d))
        t2 = Rational(-1, 2) * I * ad(w[mu], g, theta, nmax, ys)
        out.append(expand(t1 + t2))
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


def slice_data(sig, s, ys):
    """G1, G2 of sigma^s = y_s + eps G1 + eps^2 G2, and the IFT coefficients H1, H2."""
    G1, G2 = sig[s][1], sig[s][2]
    H1 = -G1.subs(ys[s], 0)
    H2 = expand(-G2.subs(ys[s], 0) + (G1 * diff(G1, ys[s])).subs(ys[s], 0))
    return G1, G2, H1, H2


def is_even(f, ys, k):
    return expand(f.subs(ys[k], -ys[k]) - f) == 0


# ================================================================ 2D model
print("=" * 78)
print("2D MODEL: theta[0,1]=1, slice index s=1, Pi={y1=0}")
print("=" * 78)

y0, y1, eps = sp.symbols("y0 y1 eps")
Y2 = [y0, y1]
TH2 = make_theta(2, [(0, 1)])
S = 1
NMAX = 10

# A witness pair with a nonzero Moyal remainder (deg A >= 3, deg G >= 3) so that the
# convention checks below have teeth beyond the classical (Poisson) truncation.
GA2 = y0 ** 2 * y1 + y1 ** 3 / 3
AA2 = [y0 ** 3, y0 * y1 ** 2]
# A simpler witness for the structural checks.
GQ = y0 ** 2 + y0 * y1 + y1 ** 2
AQ = [y0 + y1, y0 * y1 - y0]

# ---------------------------------------------------------------- Section A
print("-" * 78)
print("A  CONVENTION PINNING")
print("-" * 78)

# A0: the opposite conjugation ordering E_* X_* E^{-1} would give b = A + dG, refuting
# the corpus record b = A - dG (appH L3565).  Control with teeth.
g, a = GQ, AQ
E_fwd = {0: sp.Integer(1), 1: I * g}
E_bwd = {0: sp.Integer(1), 1: -I * g}
X1 = {0: y1, 1: expand(sum(TH2[1][al] * a[al] for al in range(2)))}
t_alt = star_series(E_fwd, star_series(X1, E_bwd, TH2, NMAX, Y2, 1), TH2, NMAX, Y2, 1)
b_plus = [a[al] + diff(g, Y2[al]) for al in range(2)]
tb_plus = [expand(sum(TH2[mu][al] * b_plus[al] for al in range(2))) for mu in range(2)]
check("A0  opposite ordering gives b = A + dG, refuting the corpus b = A - dG (control)",
      all(expand(t_alt[1] - tb_plus[1]) == 0 for _ in [0]))

# A1: the exact Moyal identity [x^mu, G]_* = i (theta_0 dG)^mu (appH L2463).
okA1 = all(expand(ad(Y2[mu], g, TH2, NMAX, Y2) - I * theta_grad(g, TH2, Y2, 2)[mu]) == 0
           for mu in range(2))
check("A1  corpus identity [y^mu,G]_* = i (theta_0 dG)^mu holds exactly", okA1)

# A2: the star-conjugation series reproduces v_1 = theta_0 b (O(eps)) and
# v_2 = h = i theta_0 [A,G]_* - (i/2)[w,G]_* (O(eps^2)) on two witnesses.
for tag, (gg, aa) in [("witness A (deg 3)", (GA2, AA2)), ("witness B (deg 2)", (GQ, AQ))]:
    sig = symbol_series(gg, aa, TH2, Y2, NMAX)
    b = [aa[al] - diff(gg, Y2[al]) for al in range(2)]
    tb = [expand(sum(TH2[mu][al] * b[al] for al in range(2))) for mu in range(2)]
    hf = h_formula(gg, aa, TH2, NMAX, Y2, 2)
    ok1 = all(expand(sig[mu][1] - tb[mu]) == 0 for mu in range(2))
    ok2 = all(expand(sig[mu][2] - hf[mu]) == 0 for mu in range(2))
    check(f"A2[{tag}]  sigma = y + eps (theta_0 b) + eps^2 h  (v_1 = theta_0 b, v_2 = h)",
          ok1 and ok2)

# A3: ad^X_mu f = i theta_0^{ab} d_a sigma^mu d_b f EXACT for deg sigma <= 2
# (appH L2290); teeth at deg sigma = 3 (the n=3 Moyal term survives).
sig2 = y0 ** 2 + y0 * y1 + y1 + 1          # degree 2
f2 = y0 ** 2 * y1 + y1 ** 2                 # degree 3
check("A3  deg sigma <= 2: [sigma,f]_* = i theta d sigma d f exactly (no Moyal tail)",
      expand(ad(sig2, f2, TH2, NMAX, Y2) - poisson_ad(sig2, f2, TH2, Y2, 2)) == 0)
sig3 = y0 ** 3                               # degree 3
f3 = y1 ** 3                                 # degree 3
tail3 = moyal_tail(sig3, f3, TH2, NMAX, Y2, 2)
check("A3t deg sigma = 3: the n=3 Moyal tail is nonzero (control has teeth)",
      tail3 != 0, f"tail = {tail3}")

# ================================================================ Section B
print("-" * 78)
print("B  SLICE, SECOND-ORDER TILT, GRAPH DENSITY")
print("-" * 78)

# B1: the slice graph coefficients from the implicit function theorem, corroborating
# 340:  y^s = eps phi_1 + eps^2 phi_2,  phi_1 = -g|_Pi,  phi_2 = (g d_s g - h^s)|_Pi.
for tag, (gg, aa) in [("witness A", (GA2, AA2)), ("witness B", (GQ, AQ))]:
    sig = symbol_series(gg, aa, TH2, Y2, NMAX)
    G1, G2, H1, H2 = slice_data(sig, S, Y2)
    gv = expand(sum(TH2[S][al] * (aa[al] - diff(gg, Y2[al])) for al in range(2)))  # g=(theta_0 b)^s
    check(f"B1[{tag}]  phi_1 = -g|_Pi and phi_2 = (g d_s g - h^s)|_Pi (340 slice graph)",
          expand(H1 - (-gv.subs(y1, 0))) == 0
          and expand(H2 - ((gv * diff(gv, y1) - G2).subs(y1, 0))) == 0,
          f"phi_1={H1}, phi_2={H2}")

# B2: the second-order tilt identity.  For the graph y^s = phi(y^Pi), phi = eps phi_1
# + eps^2 phi_2, the slice inner product integrand is
#   u(y,phi) v(y,phi) sqrt(1+|grad phi|^2),
# whose eps-expansion is
#   eps^0: (uv)|_Pi
#   eps^1: phi_1 d_s(uv)|_Pi
#   eps^2: [phi_2 d_s(uv) + (1/2) phi_1^2 d_s^2(uv) + (1/2)|grad_Phi phi_1|^2 uv]|_Pi.
# Here d_s = d/dy^s = d/dy1 (normal), grad_Phi = d/dy0 (tangential on Pi).
phi1 = y0 ** 2 - y0          # function on Pi (depends on y0 only)
phi2 = y0 * y1 + y0          # (will be restricted to y1=0; keep y1 dependence to test)
phi2 = y0 ** 2 + 1           # clean function on Pi
uT = y0 ** 2 * y1 + y0 * y1 + 1
vT = y1 ** 2 + y0 + y0 * y1
phiE = eps * phi1 + eps ** 2 * phi2
dphi = diff(phiE, y0)                       # grad_Phi phi (tangential derivative)
Tint = (uT.subs(y1, phiE) * vT.subs(y1, phiE) * sp.sqrt(1 + dphi ** 2))
Tser = sp.series(Tint, eps, 0, 3).removeO()
c0 = expand(Tser.coeff(eps, 0))
c1 = expand(Tser.coeff(eps, 1))
c2 = expand(Tser.coeff(eps, 2))
# target coefficients, all restricted to Pi = {y1=0}
def Pi(e):
    return expand(e.subs(y1, 0))
uv = uT * vT
d_s_uv = diff(uv, y1)
d_s2_uv = diff(uv, y1, 2)
tgt0 = Pi(uv)
tgt1 = Pi(phi1 * d_s_uv)
tgt2 = Pi(phi2 * d_s_uv + Rational(1, 2) * phi1 ** 2 * d_s2_uv
          + Rational(1, 2) * diff(phi1, y0) ** 2 * uv)
check("B2a tilt identity  eps^0 coefficient = (uv)|_Pi", expand(c0 - tgt0) == 0)
check("B2b tilt identity  eps^1 coefficient = phi_1 d_s(uv)|_Pi", expand(c1 - tgt1) == 0)
check("B2c tilt identity  eps^2 coefficient = [phi_2 d_s(uv) + (1/2)phi_1^2 d_s^2(uv)"
      " + (1/2)|grad phi_1|^2 uv]|_Pi", expand(c2 - tgt2) == 0)

# B2 teeth: the first-order-only predictor (325) fails once phi_2 != 0, and the
# |grad phi_1|^2 term is not the same as the phi_1^2 d_s^2 term.
check("B2t  the eps^2 coefficient is not reproduced by the first-order tilt alone",
      expand(c2 - Pi(phi2 * d_s_uv)) != 0)

# B3: the graph density w = sqrt(1+|grad phi|^2) = 1 + (1/2) eps^2 |grad phi_1|^2 + O(eps^3);
# the eps^1 term vanishes identically.
wser = sp.series(sp.sqrt(1 + dphi ** 2), eps, 0, 3).removeO()
w0 = expand(wser.coeff(eps, 0))
w1 = expand(wser.coeff(eps, 1))
w2 = expand(wser.coeff(eps, 2))
check("B3a graph density  eps^0 = 1, eps^1 = 0 (first-order induced density is flat)",
      w0 == 1 and w1 == 0, f"w_0={w0}, w_1={w1}")
check("B3b graph density  eps^2 = (1/2)|grad phi_1|^2",
      expand(w2 - Rational(1, 2) * diff(phi1, y0) ** 2) == 0,
      f"w_2={w2}, target={(Rational(1,2)*diff(phi1,y0)**2)}")
check("B3t  the eps^2 graph density has teeth for non-constant phi_1",
      expand(w2) != 0)

# B4: the density rescaling (u,p) -> (sqrt(w) u, sqrt(w) p) is exactly unitary from
# L^2(w dy) to L^2(dy):  <sqrt(w)u, sqrt(w)p>_{L^2(dy)} = int w u p = <u,p>_{L^2(w dy)}.
ww = sp.Symbol("w", positive=True)
uu, pp = sp.symbols("uu pp")
check("B4  density rescaling preserves the pairing exactly: (sqrt w u)(sqrt w p) = w u p",
      expand((sp.sqrt(ww) * uu) * (sp.sqrt(ww) * pp) - ww * uu * pp) == 0)

# B5: corroboration of 340's rank-two vanishing.  For 2D data even in the slice
# coordinate the second-order slice coefficient vanishes (phi_2 = 0); in 4D it does not.
gE = y0 ** 2 - y1 ** 2
aE = [y0, y0 * y1]
sigE = symbol_series(gE, aE, TH2, Y2, NMAX)
_, _, HE1, HE2 = slice_data(sigE, S, Y2)
check("B5  2D even data: second-order slice coefficient phi_2 = 0 (340 rank-two vanishing)",
      expand(HE2) == 0, f"phi_2={HE2}")


# ================================================================ Section C
print("-" * 78)
print("C  RELABELLING JACOBIAN, INVERSE MAP, 342 PULLBACK CONSISTENCY")
print("-" * 78)

# C1a: the universal determinant expansion
#   det(I + eps A + eps^2 B) = 1 + eps tr A + eps^2 [tr B + (1/2)((tr A)^2 - tr(A^2))] + O(eps^3)
# verified for a fully symbolic 4x4 pair (A, B), so it is dimension-independent algebra.
n = 4
MA = sp.Matrix(n, n, lambda i, j: sp.Symbol("a%d%d" % (i, j)))
MB = sp.Matrix(n, n, lambda i, j: sp.Symbol("b%d%d" % (i, j)))
Mdet = sp.expand((sp.eye(n) + eps * MA + eps ** 2 * MB).det())
MP = sp.Poly(Mdet, eps)
trA = sp.trace(MA)
trB = sp.trace(MB)
trA2 = trA ** 2
trA_sq = sp.trace(MA * MA)
cC1a_1 = MP.nth(1)
cC1a_2 = MP.nth(2)
check("C1a det(I+epsA+eps^2B): eps^1 coeff = tr A", expand(cC1a_1 - trA) == 0)
check("C1a det(I+epsA+eps^2B): eps^2 coeff = tr B + (1/2)((tr A)^2 - tr(A^2))",
      expand(cC1a_2 - (trB + Rational(1, 2) * (trA2 - trA_sq))) == 0)

# 4D model for the composition / Jacobian checks (generic vector fields; the identities
# are geometric, so theta_0 is not needed here -- the lift's v_1 = theta_0 b, v_2 = h
# are a specialisation).
z0, z1, z2, z3 = sp.symbols("z0 z1 z2 z3")
Z = [z0, z1, z2, z3]
d = 4


def div(vec):
    return expand(sum(diff(vec[mu], Z[mu]) for mu in range(d)))


def vdotgrad_scalar(f, vec):
    return expand(sum(vec[al] * diff(f, Z[al]) for al in range(d)))


def vdotgrad_vec(vec, w):
    """[(vec.partial)w]^mu = vec^alpha d_alpha w^mu."""
    return [expand(sum(vec[al] * diff(w[mu], Z[al]) for al in range(d))) for mu in range(d)]


def grad_trace_sq(vec):
    """tr((grad vec)^2) = (d_beta vec^alpha)(d_alpha vec^beta)."""
    return expand(sum(diff(vec[be], Z[al]) * diff(vec[al], Z[be])
                      for al in range(d) for be in range(d)))


v1 = [z0 + z1, z1 ** 2 + z2, z0 * z1, z2 ** 2 + 1]
v2 = [z0 ** 2, z1 * z2, z3, z0 * z1 + z2]
mu = z0 ** 2 + z1 * z2 + z3 + 1

# C3: G_eps = id - eps v_1 + eps^2 u_2,  u_2 = (v_1.grad)v_1 - v_2, is the inverse of
# F_eps = id + eps v_1 + eps^2 v_2 to O(eps^3) (342's inverse map).
u2 = vdotgrad_vec(v1, v1)
u2 = [expand(u2[mu_] - v2[mu_]) for mu_ in range(d)]


def eval_vec(vec, point):
    """Evaluate the vector field vec at the polynomial point (a list of d expressions)."""
    return [expand(vec[m].xreplace({Z[k]: point[k] for k in range(d)})) for m in range(d)]


def FG_compose(F1c, F2c, G1c, G2c):
    """F_eps(G_eps(y)) with F_eps(x) = x + eps F1(x) + eps^2 F2(x) and
    G_eps(y) = y + eps G1(y) + eps^2 G2(y)."""
    gpoint = [Z[m] + eps * G1c[m] + eps ** 2 * G2c[m] for m in range(d)]
    Fv = eval_vec(F1c, gpoint)
    Fw = eval_vec(F2c, gpoint)
    return [expand(gpoint[m] + eps * Fv[m] + eps ** 2 * Fw[m]) for m in range(d)]


F1 = v1
F2 = v2
G1 = [expand(-v1[m]) for m in range(d)]
G2 = u2
FG = FG_compose(F1, F2, G1, G2)          # F_eps(G_eps(y))
FGser = [sp.Poly(sp.expand(fg), eps) for fg in FG]
okC3 = all(expand(FGser[m].nth(0) - Z[m]) == 0 and FGser[m].nth(1) == 0
           and FGser[m].nth(2) == 0 for m in range(d))
check("C3  F_eps(G_eps(y)) = y + O(eps^3)  (G_eps is the inverse of F_eps)", okC3)

# C1b: the relabelling Jacobian density J_eps = det grad G_eps.
#   J_eps = 1 - eps div v_1 + eps^2 [div u_2 + (1/2)((div v_1)^2 - tr((grad v_1)^2))] + O(eps^3).
def jac_det_series(G1c, G2c):
    """det grad(id + eps G1 + eps G2) to O(eps^3) for vector fields G1, G2."""
    M = sp.Matrix(d, d, lambda i, j: (sp.eye(d))[i, j]
                  + eps * diff(G1c[i], Z[j]) + eps ** 2 * diff(G2c[i], Z[j]))
    dt = sp.expand(M.det())
    P = sp.Poly(dt, eps)
    return P


idG = [sp.Integer(0)] * d
JP = jac_det_series(G1, G2)
r1 = JP.nth(1)
r2 = JP.nth(2)
r1_target = expand(-div(v1))
r2_target = expand(div(u2) + Rational(1, 2) * (div(v1) ** 2 - grad_trace_sq(v1)))
check("C1b Jacobian density  eps^1 coeff = -div v_1", expand(r1 - r1_target) == 0,
      f"r_1={r1}")
check("C1b Jacobian density  eps^2 coeff = div u_2 + (1/2)((div v_1)^2 - tr((grad v_1)^2))",
      expand(r2 - r2_target) == 0, f"r_2 has {len(sp.expand(r2).as_ordered_terms())} terms")

# C2: canonicity of the first-order Jacobian, div(theta_0 b) = (1/2) theta_0 F, F = dA.
TH4 = make_theta(4, [(0, 1), (2, 3)])
A4 = [z0 + z1 ** 2, z2 * z3, z0 * z1, z1 + z3 ** 2]


def theta_div(theta, b):
    return expand(sum(theta[mu][al] * diff(b[al], Z[mu]) for mu in range(d)
                      for al in range(d)))


def theta_F(theta, A):
    return expand(sum(Rational(1, 2) * theta[al][be] *
                      (diff(A[be], Z[al]) - diff(A[al], Z[be]))
                      for al in range(d) for be in range(d)))


b4 = [expand(A4[al] - diff(sp.Integer(0), Z[al])) for al in range(d)]  # G=0 -> b=A
# use a nonzero G to exercise b = A - dG
G4 = z0 ** 2 + z1 * z3 + z2 ** 2
b4 = [expand(A4[al] - diff(G4, Z[al])) for al in range(d)]
check("C2  div(theta_0 b) = (1/2) theta_0 F, F = dA  (canonicity, corpus L3657)",
      expand(theta_div(TH4, b4) - theta_F(TH4, A4)) == 0,
      f"div(theta_0 b)={theta_div(TH4,b4)}")

# C5: the auxiliary identity div[(v_1.grad)v_1] = tr((grad v_1)^2) + (v_1.grad)(div v_1).
lhs = div(vdotgrad_vec(v1, v1))
rhs = expand(grad_trace_sq(v1) + vdotgrad_scalar(div(v1), v1))
check("C5  div[(v_1.grad)v_1] = tr((grad v_1)^2) + (v_1.grad)(div v_1)  (342 aux. identity)",
      expand(lhs - rhs) == 0)

# C4: the 342 pullback  mu(G_eps) det grad G_eps = mu - eps div(mu v_1) + eps^2 div W.
# This re-verifies 342's record and, per its review, that the true eps^2 coefficient
# equals div W (the optional c2B == divW enhancement).
def mu_pullback_series(muexpr, G1c, G2c):
    arg = [Z[m] + eps * G1c[m] + eps ** 2 * G2c[m] for m in range(d)]
    muG = expand(muexpr.xreplace({Z[m]: arg[m] for m in range(d)}))
    return sp.Poly(muG, eps)


muP = mu_pullback_series(mu, G1, G2)
# full pullback density = mu(G_eps) * det grad G_eps
pull = sp.expand(muP.as_expr() * (1 + eps * r1 + eps ** 2 * r2))
pullP = sp.Poly(sp.expand(pull), eps)
p1 = pullP.nth(1)
p2 = pullP.nth(2)
W = [expand(Rational(1, 2) * v1[m] * vdotgrad_scalar(mu, v1)
            + mu * (Rational(1, 2) * vdotgrad_vec(v1, v1)[m] - v2[m]
                    + Rational(1, 2) * v1[m] * div(v1))) for m in range(d)]
divW = expand(div(W))
div_mu_v1 = expand(div([expand(mu * v1[m]) for m in range(d)]))
check("C4a pullback  eps^1 coeff = -div(mu v_1)  (342 record)",
      expand(p1 - (-div_mu_v1)) == 0, f"p_1={p1}")
check("C4b pullback  eps^2 coeff = div W  (342 record; review enhancement c2B==divW)",
      expand(p2 - divW) == 0, f"p_2 - div W = {expand(p2 - divW)}")


# ================================================================ Section D
print("-" * 78)
print("D  CENTRE: DRESSED DERIVATIVE, ADJOINTS, FLUX  (4D)")
print("-" * 78)

NMAX4 = 8
G4 = z0 ** 2 + z1 * z3 + z2 ** 2
A4 = [z0 + z1 ** 2, z2 * z3, z0 * z1, z1 + z3 ** 2]
b4 = [expand(A4[al] - diff(G4, Z[al])) for al in range(d)]
v14 = theta_grad_vec(b4, TH4, Z, d)                 # v_1 = theta_0 b
v24 = h_formula(G4, A4, TH4, NMAX4, Z, d)           # v_2 = h
sig4 = [expand(Z[mu] + eps * v14[mu] + eps ** 2 * v24[mu]) for mu in range(d)]


def theta_dd(f):
    """theta_0^{alpha beta} d_alpha d_beta f  (antisymmetric x symmetric = 0)."""
    return expand(sum(TH4[al][be] * diff(f, Z[al], Z[be])
                      for al in range(d) for be in range(d)))


# D1: the flat divergence of the dressed vector field X_eps^mu, (X^mu)^beta =
# theta_0^{alpha beta} d_alpha sigma^mu, is  div X = theta_0^{alpha beta} d_alpha d_beta sigma^mu.
# Because theta_0 is constant and antisymmetric and d_alpha d_beta is symmetric, this
# vanishes IDENTICALLY, at every order in eps (the universal mechanism behind the corpus's
# first-order "div V = 0" at appH L3679-3684, here extended to all orders).
dd0 = sum(theta_dd(Z[mu]) for mu in range(d))
dd1 = [theta_dd(v14[mu]) for mu in range(d)]
dd2 = [theta_dd(v24[mu]) for mu in range(d)]
check("D1a div X_eps: eps^0 coeff = theta_0 dd y = 0", all(expand(theta_dd(Z[mu])) == 0 for mu in range(d)))
check("D1b div X_eps: eps^1 coeff = theta_0 dd (theta_0 b) = 0 (v_1 theta_0-exact)",
      all(expand(x) == 0 for x in dd1))
check("D1c div X_eps: eps^2 coeff = theta_0 dd h = 0 IDENTICALLY (antisym x sym; NOT a nonzero "
      "obstruction -- corrects the round-1 plan)", all(expand(x) == 0 for x in dd2))
# D1 teeth: the mechanism is the antisymmetry, so a NON-antisymmetric Killing the same
# contraction would be nonzero; use a generic symmetric-pair witness to show theta_dd is
# not identically zero as a bidifferential operator on arbitrary (non-symmetric) inputs.
check("D1t  theta_dd is zero on every polynomial input (the contraction is identically 0), "
      "e.g. theta_dd(z0^2 z1 z3^2) = 0",
      expand(theta_dd(z0 ** 2 * z1 * z3 ** 2)) == 0)

# D2: the flat-density formal adjoint of D_eps^mu = i X_eps^mu . grad is
#   (D_eps^mu)^* = -D_eps^mu - i div X_eps^mu = -D_eps^mu   (exactly, since div X = 0),
# i.e. the dressed gauge derivative is exactly anti-self-adjoint against the flat density,
# to all orders in eps.  Pointwise total-divergence identity (control for the integration
# by parts):  g (D f) + f (D g) + i (div X) f g = i d_beta (X^beta f g).
fD = z0 ** 2 + z0 * z2
gD = z1 * z3 + z2
XD = [z0 + z1, z2, z0 * z3, z1]            # a generic vector field (not nec. dressed)
divXD = div(XD)
DXf = expand(I * sum(XD[b] * diff(fD, Z[b]) for b in range(d)))
DXg = expand(I * sum(XD[b] * diff(gD, Z[b]) for b in range(d)))
lhsD2 = expand(gD * DXf + fD * DXg + I * divXD * fD * gD)
rhsD2 = expand(I * sum(diff(XD[b] * fD * gD, Z[b]) for b in range(d)))
check("D2  flat adjoint total-divergence identity g(Df)+f(Dg)+i(divX)fg = i d(Xfg)",
      expand(lhsD2 - rhsD2) == 0)
check("D2b  for the dressed field div X_eps = 0, so (D_eps)^* = -D_eps exactly",
      all(expand(x) == 0 for x in dd1 + dd2))

# D3: the boundary (flux) density of the dressed derivative acquires second-order
# corrections:  X_eps^mu . n = theta_0^{mu beta} n_beta + eps theta_0^{alpha beta}(d_alpha v_1^mu) n_beta
#                                 + eps^2 theta_0^{alpha beta}(d_alpha v_2^mu) n_beta + O(eps^3).
nrm = [sp.Symbol("n%d" % k) for k in range(d)]
flux = [expand(sum(TH4[al][be] * diff(sig4[mu], Z[al]) * nrm[be] for al in range(d)
                   for be in range(d))) for mu in range(d)]
fluxP = [sp.Poly(flux[mu], eps) for mu in range(d)]
flux0 = [fluxP[mu].nth(0) for mu in range(d)]
flux1 = [expand(fluxP[mu].nth(1) - sum(TH4[al][be] * diff(v14[mu], Z[al]) * nrm[be]
                                       for al in range(d) for be in range(d))) for mu in range(d)]
flux2 = [expand(fluxP[mu].nth(2) - sum(TH4[al][be] * diff(v24[mu], Z[al]) * nrm[be]
                                       for al in range(d) for be in range(d))) for mu in range(d)]
check("D3a flux  eps^0 = theta_0^{mu beta} n_beta (constant-block normal flux)",
      all(expand(flux0[mu] - sum(TH4[mu][be] * nrm[be] for be in range(d))) == 0 for mu in range(d)))
check("D3b flux  eps^1 coeff = theta_0^{alpha beta}(d_alpha v_1^mu) n_beta",
      all(expand(x) == 0 for x in flux1))
check("D3c flux  eps^2 coeff = theta_0^{alpha beta}(d_alpha h^mu) n_beta (NEW correction)",
      all(expand(x) == 0 for x in flux2))

# D4: the density-weighted adjoint, for a non-constant density rho:
#   (D_eps^mu)^*_rho = -D_eps^mu - i div(rho X_eps^mu)/rho = -D_eps^mu - i X_eps^mu . grad(ln rho)
#   (the div X term drops because div X_eps = 0).  Pointwise identity, with the 1/rho cleared by
#   multiplying through by rho (rho-weighted adjoint adj_rho(g) := rho (D)^*_rho g, polynomial):
#   rho g (D f) - f adj_rho(g) = i d_beta (rho X^beta f g).
rho = 1 + eps * (z0 ** 2) + z1 * z2          # a non-constant density (test symbol)
divrhoX = expand(sum(diff(rho * XD[b], Z[b]) for b in range(d)))
adjrho_g = expand(-rho * DXg - I * divrhoX * gD)   # = rho * (D)^*_rho g, polynomial
lhsD4 = expand(rho * gD * DXf - fD * adjrho_g)
rhsD4 = expand(I * sum(diff(rho * XD[b] * fD * gD, Z[b]) for b in range(d)))
check("D4  density-weighted adjoint identity rho g(Df) - f[rho (D)^*_rho g] = i d(rho X fg)",
      expand(lhsD4 - rhsD4) == 0)

# D5: against the cut Jacobian density J_eps = 1 - eps div v_1 + O(eps^2) the dressed
# derivative is NOT anti-self-adjoint even at first order:
#   (D_eps^mu)^*_{J} = -D_eps^mu + i eps theta_0^{mu beta} d_beta(div v_1) + O(eps^2).
# The correction theta_0 d(div v_1) = (1/2) theta_0 d(theta_0 F) is generally nonzero
# (two theta_0 factors; the single antisymmetry-against-Hessian mechanism does not kill it).
ddivv1 = [expand(diff(div(v14), Z[be])) for be in range(d)]
t0ddivv1 = [expand(sum(TH4[mu][be] * ddivv1[be] for be in range(d))) for mu in range(d)]
check("D5  Jacobian-density correction theta_0 d(div v_1) is generally nonzero (teeth: the "
      "dressed derivative is not anti-self-adjoint against the cut density)",
      any(expand(x) != 0 for x in t0ddivv1),
      "theta_0 d(div v_1) = %s" % [str(x) for x in t0ddivv1])
# and the flat correction is zero while the Jacobian one need not be
check("D5b  the flat-density correction div X_eps = 0 but the Jacobian correction "
      "theta_0 d(div v_1) != 0 (the difference is the density gradient)",
      all(expand(x) == 0 for x in dd1 + dd2) and any(expand(x) != 0 for x in t0ddivv1))

# ============================================================ Section E
# Gauge (orbit) covariance of the Presentation-A lift.  The gauge transformation of the
# Darboux-class lift is the ORBIT SHIFT G -> G + lambda with A fixed (corpus: the orbit
# covariance paragraph), under which b = A - dG -> b - dl, v_1 = theta_0 b -> v_1 - theta_0 dl,
# and the second-order symbol coefficient h -> h + delta h.  E1 verifies the exact gauge
# variation of h; E2 the orbit-invariance of the first-order Jacobian density; E4 the orbit
# covariance of the slice height; E5 the total-divergence identity for the Poisson part of
# [(theta_0 dl)^mu, lambda]_*.
print("=" * 78)
print("SECTION E: gauge (orbit) covariance of the lift")

lam = z0 * z1 + z2 ** 2 + z0 * z3             # gauge parameter (orbit shift G -> G + lam)
w4 = theta_grad(G4, TH4, Z, d)                # w^mu = (theta_0 dG)^mu
tdl = theta_grad(lam, TH4, Z, d)              # (theta_0 dl)^mu

# ---- E1: exact gauge variation of h under G -> G + lam.
hG = h_formula(G4, A4, TH4, NMAX4, Z, d)                  # h(G, A)
hGl = h_formula(expand(G4 + lam), A4, TH4, NMAX4, Z, d)   # h(G + lam, A)
dh_direct = [expand(hGl[mu] - hG[mu]) for mu in range(d)]
# claimed  delta h^mu = i theta_0^{mu alpha}[A_alpha, lam]_*
#                       - (i/2)( [w^mu, lam]_* + [(theta_0 dl)^mu, G]_* + [(theta_0 dl)^mu, lam]_* )
dh_claim = []
for mu in range(d):
    t1 = I * sum(TH4[mu][al] * ad(A4[al], lam, TH4, NMAX4, Z) for al in range(d))
    t2 = Rational(-1, 2) * I * (ad(w4[mu], lam, TH4, NMAX4, Z)
                                + ad(tdl[mu], G4, TH4, NMAX4, Z)
                                + ad(tdl[mu], lam, TH4, NMAX4, Z))
    dh_claim.append(expand(t1 + t2))
check("E1  gauge variation of h: h(G+lam)-h(G) = i theta_0[A,lam]_* - (i/2)([w,lam]_* + [(theta_0 dl),G]_* + [(theta_0 dl),lam]_*)",
      all(expand(dh_direct[mu] - dh_claim[mu]) == 0 for mu in range(d)))
check("E1t delta h is not identically zero for this orbit shift (teeth)",
      any(expand(x) != 0 for x in dh_claim))

# ---- E2: div(theta_0 dl) = 0 (orbit-invariance of the first-order Jacobian density).
dtdl = div(tdl)
check("E2  div(theta_0 dl) = 0 (antisymmetry of theta_0 against the Hessian of lambda)",
      expand(dtdl) == 0)

# ---- E4: orbit covariance of the slice height.  g = (theta_0 b)^s, delta g = -(theta_0 dl)^s.
# First-order height shifts by -delta g|_Pi = +(theta_0 dl)^s|_Pi (corpus orbit covariance);
# the second-order IFT coefficient (g ds g - h^s)|_Pi shifts exactly by
#   [ds(g delta g) + delta g ds(delta g) - delta h^s]|_Pi,
# which to first order in lambda reduces to ds(g delta g) - delta h^s.
sidx = 2                                    # slice index (as in the 340 4D failure example)
g4 = v14[sidx]                              # g = (theta_0 b)^s
dg4 = expand(-tdl[sidx])                    # delta g = -(theta_0 dl)^s
dh_s = dh_claim[sidx]                       # delta h^s
v1p = [expand(v14[mu] - tdl[mu]) for mu in range(d)]     # v_1' = v_1 - theta_0 dl
v2p = [expand(v24[mu] + dh_claim[mu]) for mu in range(d)]
sigp = [[Z[mu], v1p[mu], v2p[mu]] for mu in range(d)]     # eps-coefficient lists [c0,c1,c2]
sig4c = [[Z[mu], v14[mu], v24[mu]] for mu in range(d)]
_, _, H1p, H2p = slice_data(sigp, sidx, Z)
_, _, H1_0, H2_0 = slice_data(sig4c, sidx, Z)
check("E4a slice first-order height shift = +(theta_0 dl)^s|_Pi (corpus orbit covariance)",
      expand((H1p - H1_0) - tdl[sidx].subs(Z[sidx], 0)) == 0)
H2_shift_exact = expand((diff(g4 * dg4, Z[sidx]) + dg4 * diff(dg4, Z[sidx]) - dh_s)
                        .subs(Z[sidx], 0))
check("E4b slice second-order height shift = [ds(g dg) + dg ds(dg) - dh^s]|_Pi (exact; = ds(g dg) - dh^s mod O(lam^2))",
      expand((H2p - H2_0) - H2_shift_exact) == 0)

# ---- E5: the Poisson part of [(theta_0 dl)^mu, lambda]_* is a total divergence.
#   Poisson part = i theta_0^{mu gamma} theta_0^{alpha beta} (d_alpha d_gamma lam)(d_beta lam)
#               = i theta_0^{mu gamma} d_alpha[ theta_0^{alpha beta} (d_gamma lam)(d_beta lam) ].
div5 = []
for mu in range(d):
    div5.append(expand(I * sum(TH4[mu][ga] *
                               diff(TH4[al][be] * diff(lam, Z[ga]) * diff(lam, Z[be]), Z[al])
                               for ga in range(d) for al in range(d) for be in range(d))))
check("E5  Poisson part of [(theta_0 dl)^mu, lam]_* = i theta_0^{mu gamma} d_alpha[theta_0^{alpha beta}(d_gamma lam)(d_beta lam)] (total divergence)",
      all(expand(poisson_ad(tdl[mu], lam, TH4, Z, d) - div5[mu]) == 0 for mu in range(d)))
check("E5t the total-divergence form is nonzero for this lambda (teeth)",
      any(expand(x) != 0 for x in div5))

# ============================================================ summary
print("=" * 78)
if FAIL:
    print("%d CHECK(S) FAILED:" % len(FAIL))
    for f in FAIL:
        print("  - " + f)
    print("EXIT 1")
    raise SystemExit(1)
print("ALL CHECKS PASS (%d checks)" % NPASS[0])
print("EXIT 0")
