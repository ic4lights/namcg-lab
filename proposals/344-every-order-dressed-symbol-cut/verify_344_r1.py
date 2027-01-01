# verify_344_r1.py  --  proposal 344-every-order-dressed-symbol-cut, round 1
#
# Target: the every-order continuation of the dressed symbol and the dressed cut of
# the Darboux-class Presentation-A lift (Problem A, route (b) sub-problem 1; edge
# A.beyond-first-order-algebra-all-orders, avenue 5 of the 343 list -- the
# O(eps^3) symbol and the every-order symbol/transport/boundary data).
#
# Source material: the author-pasted draft held verbatim at
#   reports/imported-draft-every-order-cut-20261231.md
# (UNTRUSTED; its verify_A_cut.py is absent from this repository and was NOT run).
# This script is an INDEPENDENT in-repo re-derivation and machine check of the
# draft's general-order claims, built from the corpus definitions only:
#   D g = i [g, G]_star,   w^mu = theta_0^{mu alpha} d_alpha G,
#   Moyal star product with constant theta_0 on the spectral coordinates y,
#   sigma^mu = E^{-1} * X^mu * E,  E = exp_*(i eps G),  X^mu = y^mu + eps (theta_0 A)^mu.
#
# Corpus anchors (read live, chapters/appH-microscopic-proofs.tex, PRE pin
# sha1 a6488e6fc6a06fc63c1ee5874bcf66b7e50eee2d / 1,841,813 B / 11,243 CRLF):
#   L15-24      Problem A ledger label: OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL
#   L3577-3588  item (ii) cut: first-order boundary transport, R_eps = {y: y+eps v_1 in R}
#   L3702-3780  340: sigma = y + eps v_1 + eps^2 h; [x^mu,G]_* = i(theta_0 dG)^mu (L3713);
#               h = i theta_0 [A,G]_* - (i/2)[w,G]_* (L3716); b = A - dG (L3705)
#   L3843-3884  342: second-order cut; R_eps = {y: y + eps v_1 + eps^2 v_2 in R} (L3850);
#               inverse map G_eps = id + eps u_1 + eps^2 u_2, u_1 = -v_1,
#               u_2 = (v_1.grad)v_1 - v_2 (L3853-3854); pullback coefficients
#               -div(mu v_1), div W (L3856); W = (1/2) v_1 (v_1.grad mu) +
#               mu[(1/2)(v_1.grad)v_1 - v_2 + (1/2) v_1 div v_1] (L3858); B_2 = W.n
#   L3886-3925  343: div X_eps = 0 at every order (L3894-3896); flux expansion
#               X_eps^mu . n = theta_0^{mu beta} n_beta + eps theta_0^{ab}(d_a v_1^mu) n_b
#               + eps^2 theta_0^{ab}(d_a h^mu) n_b + O(eps^3) (L3901-3903)
#   L3927       Missing step anchor (unique two-line form)
#
# Conventions (pinned by the 340/342/343 records and their packs, reused here):
#   2D model: theta[0,1] = +1;  3D model: theta[0,1] = theta[1,2] = +1;
#   4D model (off-default, the 343 gatekeeper's choice): theta[0,3] = theta[1,2] = +1.
#   Moyal product  f * g = sum_n (i/2)^n/n! theta^{a1 b1}...theta^{an bn}
#                    (d_a1...d_an f)(d_b1...d_bn g)
#   star-exponential  E = exp_*(i eps G) = sum_n (i eps)^n/n! G^{*n},
#                     E^{-1} = exp_*(-i eps G) = sum_n (-i eps)^n/n! G^{*n}
#                     (E * E^{-1} = 1 + O(eps^{N+1}) when both are truncated at N)
#   Y-chart symbol of X:  sigma = E^{-1} * X * E,  X^mu = y^mu + eps (theta_0 A)^mu
#   (the ordering is pinned by the corpus record b = A - dG; check A4t3 refutes
#    the opposite ordering E * X * E^{-1}, which gives b = A + dG)
#
# The draft's boundary-recursion vector field is recorded here as Z_k (the payload
# renames the draft's W_k to avoid the corpus collision with the Weyl operator
# W_k = e^{i k.X/2} at appH L2637, inside the same sec:status-A section).
# At k = 2, (1/2!) Z_2(0) equals the vector W of the recorded second-order cut
# (check D4: B == W); the 1/k! in the boundary coefficient is exactly the
# reconciliation factor.
#
# Run:  python -I proposals/344-every-order-dressed-symbol-cut/verify_344_r1.py
#
# Sections:
#   A  every-order symbol formula: corpus specializations, three independent
#      routes (closed form, nested-conjugation expansion, intertwining recursion),
#      and ordering/sign teeth
#   B  transport recursion V_m: defining equation (D_y sigma) V = d_eps sigma and
#      the explicit Neumann-inverse route
#   C  chain rule and the integration-by-parts integrand identity (Q[F] core)
#   D  every-order boundary recursion: induction F^{(k)} = div Z_k and the
#      end-to-end boundary coefficients on the unit disc and the square
#      (recursion route vs the 342 pullback route, exact integrals), k = 1..3;
#      the fixed-f scope tooth (naive f_eps substitution into Z is refuted)
#   E  the epsilon-dependent test-function split (term-by-term application)
#   F  correspondence with the recorded 343 div X_eps = 0 identity and flux
#      expansion, and with the 342 inverse map (u_1, u_2 re-verified; u_3 derived)
#   G  integral-helper and determinant-formula teeth

import sys
from itertools import product
from math import factorial

import sympy as sp
from sympy import I, Rational, diff, expand
PI = sp.pi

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
    """the Moyal star product, truncated at the order the degrees allow:
    the n-th term needs n derivatives on EACH factor, so n <= min(deg f, deg g)."""
    d = len(ys)
    nmax = min(nmax, _total_degree(f, ys), _total_degree(g, ys))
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


def ad(f, g, theta, nmax, ys):
    return expand(moyal(f, g, theta, nmax, ys) - moyal(g, f, theta, nmax, ys))


def Dact(f, G, theta, nmax, ys):
    """the draft's D operator: D g = i [g, G]_*."""
    return expand(I * ad(f, G, theta, nmax, ys))


def make_theta(d, pairs):
    th = [[sp.Integer(0)] * d for _ in range(d)]
    for (a, b) in pairs:
        th[a][b] = sp.Integer(1)
        th[b][a] = sp.Integer(-1)
    return th


def theta_grad(f, theta, ys, d):
    return [expand(sum(theta[mu][al] * diff(f, ys[al]) for al in range(d))) for mu in range(d)]


def theta_grad_vec(vec, theta, ys, d):
    return [expand(sum(theta[mu][al] * vec[al] for al in range(d))) for mu in range(d)]


# ---------------------------------------------------------------- eps-series helpers
# a scalar series is a list [c0, c1, ...] of polynomials, c_k = [eps^k];
# a vector series is a list of such lists, one per component mu.
def moyal_series(A, B, theta, nmax, ys, N):
    """star-product of two scalar eps-series, mod eps^N.  Coefficients beyond
    the stored length of A or B count as 0 (short-series safe)."""
    out = [sp.Integer(0)] * N
    for p in range(N):
        a = A[p] if p < len(A) else 0
        if a == 0:
            continue
        for q in range(N - p):
            b = B[q] if q < len(B) else 0
            if b == 0:
                continue
            out[p + q] = expand(out[p + q] + moyal(a, b, theta, nmax, ys))
    return out


def vser_star_mul(V, S, theta, nmax, ys, N):
    """(scalar series S) * (vector series V), mod eps^N: componentwise."""
    out = []
    for mu in range(len(V)):
        out.append(moyal_series([V[mu][k] for k in range(len(V[mu]))], S,
                                theta, nmax, ys, N))
    return out


def vser_add(A, B):
    N = max(len(A), len(B))
    out = []
    for k in range(N):
        out.append([expand((A[k][mu] if k < len(A) else 0)
                           + (B[k][mu] if k < len(B) else 0)) for mu in range(len(A[0]))])
    return out


def vser_neg(A):
    return [[expand(-a) for a in row] for row in A]


def vser_ded(A):
    """d/d eps of a vector series: [c1, c2, ...]."""
    return [list(row) for row in A[1:]]


def vec_series_from_vecs(vecs):
    """vector series with eps^k coefficient vecs[k]."""
    return [list(v) for v in vecs]


def scalar_series_from_poly(p, N):
    return [p] + [sp.Integer(0)] * (N - 1)


def div_vec(Z, ys):
    return expand(sum(diff(Z[mu], ys[mu]) for mu in range(len(Z))))


def dot_vec(A, B):
    return expand(sum(A[i] * B[i] for i in range(len(A))))


def jacobian(vec, ys):
    """J[mu][al] = d vec^mu / d y^al."""
    return [[expand(diff(vec[mu], ys[al])) for al in range(len(ys))] for vec in [vec]
            for mu in range(len(vec))]


def apply_J(J, vec):
    return [expand(sum(J[mu][al] * vec[al] for al in range(len(vec)))) for mu in range(len(vec))]


def second_deriv_form(vec, ys, u, v):
    """(D^2 vec)(u, v): sum_{ij} d_i d_j vec^mu u_i v_j."""
    d = len(ys)
    out = []
    for mu in range(d):
        tot = sp.Integer(0)
        for i in range(d):
            for j in range(d):
                tot = tot + diff(vec[mu], ys[i], ys[j]) * u[i] * v[j]
        out.append(expand(tot))
    return out


# ---------------------------------------------------------------- symbol data
def star_powers(G, theta, nmax, ys, J):
    gp = [sp.Integer(1)]
    for _ in range(J):
        gp.append(expand(moyal(gp[-1], G, theta, nmax, ys)))
    return gp


def E_series(G, theta, nmax, ys, N):
    """E = exp_*(i eps G) mod eps^N:  E_j = i^j/j! G^{*j}."""
    gp = star_powers(G, theta, nmax, ys, N - 1)
    return [expand(I ** j / factorial(j) * gp[j]) for j in range(N)]


def Einv_series(G, theta, nmax, ys, N):
    gp = star_powers(G, theta, nmax, ys, N - 1)
    return [expand((-I) ** j / factorial(j) * gp[j]) for j in range(N)]


def s_closed(n, T, w, theta, nmax, ys, G):
    """closed form (1):  s_n = D^{n-1}(n T - w)/n!  (vector over mu)."""
    d = len(ys)
    base = [expand(n * T[mu] - w[mu]) for mu in range(d)]
    for _ in range(n - 1):
        base = [Dact(base[mu], G, theta, nmax, ys) for mu in range(d)]
    return [expand(b / factorial(n)) for b in base]


def s_list(wit, N):
    """closed-form s_1..s_N."""
    return [s_closed(n, wit.T, wit.w, wit.theta, NMAX, wit.ys, wit.G)
            for n in range(1, N + 1)]


def nested_coeffs(T, w, theta, nmax, ys, G, N):
    """[eps^n] of  sigma = sum_k (eps^k/k!) D^k(y + eps T),  n = 0..N-1.
    [eps^0] = y;  [eps^n] = D^n y / n! + D^{n-1} T / (n-1)!."""
    d = len(ys)
    Dpow_y = [list(ys)]
    for k in range(1, N):
        if k == 1:
            Dpow_y.append([expand(-w[mu]) for mu in range(d)])
        else:
            Dpow_y.append([Dact(Dpow_y[-1][mu], G, theta, nmax, ys) for mu in range(d)])
    DT = [T]
    for _ in range(1, N):
        DT.append([Dact(DT[-1][mu], G, theta, nmax, ys) for mu in range(d)])
    out = [list(ys)]
    for n in range(1, N):
        out.append([expand(Dpow_y[n][mu] / factorial(n) + DT[n - 1][mu] / factorial(n - 1))
                    for mu in range(d)])
    return out


def intertwining_coeffs(T, G, theta, nmax, ys, N):
    """order-by-order solution of the intertwining  E * sigma = X * E  mod eps^N:
    sigma_m = y * E_m + T * E_{m-1} - sum_{j=1}^m E_j * sigma_{m-j},  sigma_0 = y.
    Independent of the conjugation expansion: uses only the defining relation.
    All products are star products (moyal_series); sigma_m is a vector."""
    E = E_series(G, theta, nmax, ys, N)
    d = len(ys)
    sig = [list(ys)]
    for m in range(1, N):
        res = []
        for mu in range(d):
            c = moyal_series([ys[mu]], [E[m]], theta, nmax, ys, m + 1)[0]
            c = expand(c + moyal_series([T[mu]], [E[m - 1]], theta, nmax, ys, m + 1)[0])
            for j in range(1, m + 1):
                c = expand(c - moyal_series([E[j]], [sig[m - j][mu]], theta, nmax, ys, m + 1)[0])
            res.append(expand(c))
        sig.append(res)
    return sig



# ---------------------------------------------------------------- exact integrals
y0, y1 = sp.symbols("y0 y1")
Y2 = [y0, y1]
eps = sp.symbols("eps")


def disc_monomial(m, n):
    """int_{unit disc} y1^m y2^n dA, exact (closed form verified in G1a)."""
    if m % 2 or n % 2:
        return sp.Integer(0)
    p, q = m // 2, n // 2
    num = factorial(2 * p) * factorial(2 * q)
    den = 4 ** (p + q) * factorial(p) * factorial(q) * factorial(p + q) * (p + q + 1)
    return PI * num / den


def circle_monomial(m, n):
    """oint_{unit circle} y1^m y2^n ds = int_0^{2pi} cos^m sin^n dtheta, exact."""
    if m % 2 or n % 2:
        return sp.Integer(0)
    p, q = m // 2, n // 2
    num = factorial(2 * p) * factorial(2 * q)
    den = 4 ** (p + q) * factorial(p) * factorial(q) * factorial(p + q)
    return 2 * PI * num / den


def square_monomial(m, n):
    """int_{[-1,1]^2} y1^m y2^n dA, exact."""
    if m % 2 or n % 2:
        return sp.Integer(0)
    return sp.Integer(4) / ((m + 1) * (n + 1))


def poly_region_int(poly, ys, region):
    p = sp.Poly(poly, *ys)
    tot = sp.Integer(0)
    for monom, coef in p.terms():
        if region == "disc":
            tot += coef * disc_monomial(monom[0], monom[1])
        else:
            tot += coef * square_monomial(monom[0], monom[1])
    return sp.expand(tot)


def poly_circle_int(Z0, Z1):
    """oint_{unit circle} Z . n ds with the outward normal n = y."""
    tot = sp.Integer(0)
    for monom, coef in sp.Poly(Z0, y0, y1).terms():
        tot += coef * circle_monomial(monom[0] + 1, monom[1])
    for monom, coef in sp.Poly(Z1, y0, y1).terms():
        tot += coef * circle_monomial(monom[0], monom[1] + 1)
    return sp.expand(tot)


def poly_square_boundary_int(Z0, Z1):
    """oint_{[-1,1]^2 boundary} Z . n ds, four edges, exact."""
    tot = sp.Integer(0)
    for s in (+1, -1):
        tot += s * sp.integrate(Z0.subs(y0, s), (y1, -1, 1))
        tot += s * sp.integrate(Z1.subs(y1, s), (y0, -1, 1))
    return sp.expand(tot)


# ================================================================ models and witnesses
NMAX = 10

z0, z1, z2, z3 = sp.symbols("z0 z1 z2 z3")
Z4 = [z0, z1, z2, z3]
x0, x1, x2 = sp.symbols("x0 x1 x2")
X3 = [x0, x1, x2]

TH2 = make_theta(2, [(0, 1)])
TH3 = make_theta(3, [(0, 1), (1, 2)])
TH4 = make_theta(4, [(0, 3), (1, 2)])


class Witness:
    def __init__(self, tag, G, A, ys, theta, d, mu):
        self.tag = tag
        self.G = G
        self.A = A
        self.ys = ys
        self.theta = theta
        self.d = d
        self.w = theta_grad(G, theta, ys, d)
        self.T = theta_grad_vec(A, theta, ys, d)
        self.b = [expand(A[al] - diff(G, ys[al])) for al in range(d)]
        self.v1 = theta_grad_vec(self.b, theta, ys, d)
        self.mu = mu


W2C = Witness("2D-C cubic", y0 ** 2 * y1 + y1 ** 3 / 3,
              [y0 ** 3, y0 * y1 ** 2], Y2, TH2, 2, 2 + y0 * y1 + y0 ** 2)
W2Q = Witness("2D-Q quadratic", y0 ** 2 + y0 * y1 + y1 ** 2,
              [y0 + y1, y0 * y1 - y0], Y2, TH2, 2, 2 + y0 * y1 + y0 ** 2)
W4 = Witness("4D off-default", z0 ** 2 * z3 + z1 ** 2 * z2 + z3 ** 3 / 3,
             [z0 ** 3, z1 * z2 ** 2, z3, z0 * z3 ** 2], Z4, TH4, 4, 2 + z0 * z1 + z2 ** 2)
W3 = Witness("3D", x0 ** 2 * x1 + x1 ** 2 * x2 + x2 ** 3 / 3,
             [x0 ** 3, x1 * x2 ** 2, x0 * x2], X3, TH3, 3, 2 + x0 * x1 + x2 ** 2)


def h_formula(wit):
    """340 record: h^mu = i theta_0^{mu alpha}[A_alpha, G]_* - (i/2)[w^mu, G]_*."""
    d = wit.d
    out = []
    for mu in range(d):
        t1 = I * sum(wit.theta[mu][al] * ad(wit.A[al], wit.G, wit.theta, NMAX, wit.ys)
                     for al in range(d))
        t2 = Rational(-1, 2) * I * ad(wit.w[mu], wit.G, wit.theta, NMAX, wit.ys)
        out.append(expand(t1 + t2))
    return out


# ================================================================ Section A
print("=" * 78)
print("A  EVERY-ORDER SYMBOL FORMULA  s_n = D^{n-1}(n theta_0 A - w)/n!")
print("=" * 78)

for wit in (W2C, W2Q, W3, W4):
    ok = all(expand(ad(wit.ys[mu], wit.G, wit.theta, NMAX, wit.ys) - I * wit.w[mu]) == 0
             for mu in range(wit.d))
    check(f"A1[{wit.tag}]  [y^mu,G]_* = i (theta_0 dG)^mu exact (corpus L3713)", ok)

    s1 = s_closed(1, wit.T, wit.w, wit.theta, NMAX, wit.ys, wit.G)
    check(f"A2[{wit.tag}]  s_1 = theta_0 b = v_1 (corpus first-order symbol)",
          all(expand(s1[mu] - wit.v1[mu]) == 0 for mu in range(wit.d)))

    s2 = s_closed(2, wit.T, wit.w, wit.theta, NMAX, wit.ys, wit.G)
    hf = h_formula(wit)
    check(f"A3[{wit.tag}]  s_2 = h = i theta_0[A,G]_* - (i/2)[w,G]_* (appH L3716)",
          all(expand(s2[mu] - hf[mu]) == 0 for mu in range(wit.d)))

for wit, N in ((W2C, 5), (W2Q, 5), (W3, 4), (W4, 4)):
    sl = s_list(wit, N - 1)
    nc = nested_coeffs(wit.T, wit.w, wit.theta, NMAX, wit.ys, wit.G, N)
    ok = all(expand(sl[n - 1][mu] - nc[n][mu]) == 0
             for n in range(1, N) for mu in range(wit.d))
    check(f"A4a[{wit.tag}]  closed form == nested expansion sum_k (eps^k/k!) D^k(y+eps T), n <= {N-1}", ok)

for wit, N in ((W2C, 4), (W2Q, 4), (W3, 3), (W4, 3)):
    sl = s_list(wit, N - 1)
    itc = intertwining_coeffs(wit.T, wit.G, wit.theta, NMAX, wit.ys, N)
    ok = all(expand(sl[n - 1][mu] - itc[n][mu]) == 0
             for n in range(1, N) for mu in range(wit.d))
    check(f"A4b[{wit.tag}]  closed form == intertwining recursion E*sigma = X*E, n <= {N-1}", ok)

# A4 teeth
wit = W2C
hf = h_formula(wit)
wneg = [expand(-x) for x in wit.w]
vp_plus = s_closed(2, wit.T, wneg, wit.theta, NMAX, wit.ys, wit.G)   # (2T + w) variant
check("A4t1  the (2 theta_0 A + w) variant of (1) does NOT give h (teeth fires)",
      any(expand(vp_plus[mu] - hf[mu]) != 0 for mu in range(wit.d)))
s1_bad = [expand(wit.T[mu] + wit.w[mu]) for mu in range(wit.d)]
check("A4t2  the Dy = +w variant gives theta_0(A + dG) != theta_0 b (teeth fires)",
      any(expand(s1_bad[mu] - wit.v1[mu]) != 0 for mu in range(wit.d)))
N = 2
E = E_series(wit.G, wit.theta, NMAX, wit.ys, N)
Ei = Einv_series(wit.G, wit.theta, NMAX, wit.ys, N)
Xser = [[wit.ys[mu], wit.T[mu]] for mu in range(2)]
t1 = [moyal_series(E, Xser[mu], wit.theta, NMAX, wit.ys, N) for mu in range(2)]
sig_alt = [moyal_series(t1[mu], Ei, wit.theta, NMAX, wit.ys, N) for mu in range(2)]
s1_alt = [expand(sig_alt[mu][1]) for mu in range(2)]
b_plus = [expand(wit.A[al] + diff(wit.G, wit.ys[al])) for al in range(2)]
tb_plus = theta_grad_vec(b_plus, wit.theta, wit.ys, 2)
check("A4t3  opposite ordering E*X*E^{-1} gives b = A + dG, refuting the corpus b = A - dG (control)",
      all(expand(s1_alt[mu] - tb_plus[mu]) == 0 for mu in range(2))
      and any(expand(s1_alt[mu] - wit.v1[mu]) != 0 for mu in range(2)))

# ================================================================ Section B
print("-" * 78)
print("B  TRANSPORT RECURSION  (D_y sigma) V = d_eps sigma  and its coefficient form")
print("-" * 78)


def V_recursion(wit, sl, M):
    """V_m = (m+1) s_{m+1} - sum_{k=1}^m (D_y s_k) V_{m-k},  m = 0..M."""
    ys, d = wit.ys, wit.d
    Vs = []
    for m in range(M + 1):
        Vm = [expand((m + 1) * sl[m][mu]) for mu in range(d)]
        for k in range(1, m + 1):
            Jk = jacobian(sl[k - 1], ys)
            Vk = Vs[m - k]
            Vm = [expand(Vm[mu] - sum(Jk[mu][al] * Vk[al] for al in range(d)))
                  for mu in range(d)]
        Vs.append(Vm)
    return Vs


def V_neumann(wit, sl, M):
    """V = (I + X)^{-1} R by the series inverse: N_k from N_k = -sum_p J_p N_{k-p},
    then V_m = sum_{j=0}^m N_j R_{m-j}.  Independent algebraic route."""
    ys, d = wit.ys, wit.d
    Jser = [jacobian(sl[k - 1], ys) for k in range(1, M + 1)]
    Rser = [[expand((m + 1) * sl[m][mu]) for mu in range(d)] for m in range(M + 1)]

    def mat_zero():
        return [[sp.Integer(0)] * d for _ in range(d)]

    def mat_ident():
        return [[sp.Integer(1) if i == j else sp.Integer(0) for j in range(d)]
                for i in range(d)]

    def mat_mul(A, B):
        return [[expand(sum(A[i][k] * B[k][j] for k in range(d))) for j in range(d)]
                for i in range(d)]

    def mat_add(A, B):
        return [[expand(A[i][j] + B[i][j]) for j in range(d)] for i in range(d)]

    def vec_mul(A, v):
        return [expand(sum(A[i][j] * v[j] for j in range(d))) for i in range(d)]

    # N_j = eps^j-coefficient of (I+X)^{-1}: N_0 = I,
    # N_k = - sum_{p=1}^k J_p N_{k-p}
    Ns = [mat_ident()]
    for k in range(1, M + 1):
        acc = mat_zero()
        for p in range(1, k + 1):
            acc = mat_add(acc, mat_mul(Jser[p - 1], Ns[k - p]))
        Ns.append([[-a for a in row] for row in acc])
    Vs = []
    for m in range(M + 1):
        tot = [sp.Integer(0)] * d
        for j in range(0, m + 1):
            tot = [expand(t + c) for t, c in zip(tot, vec_mul(Ns[j], Rser[m - j]))]
        Vs.append([expand(t) for t in tot])
    return Vs


for wit, M in ((W2C, 2), (W2Q, 2), (W3, 1), (W4, 1)):
    sl = s_list(wit, M + 1)
    Vr = V_recursion(wit, sl, M)
    Vn = V_neumann(wit, sl, M)
    ok = all(expand(Vr[m][mu] - Vn[m][mu]) == 0
             for m in range(M + 1) for mu in range(wit.d))
    check(f"B2[{wit.tag}]  recursion == Neumann series inverse of (D_y sigma), m <= {M}", ok)

    hf2 = sl[1]   # s_2 = h
    Jv1 = jacobian(wit.v1, wit.ys)
    V1f = [expand(2 * hf2[mu] - apply_J(Jv1, wit.v1)[mu]) for mu in range(wit.d)]
    check(f"B1[{wit.tag}]  V_0 = v_1 and V_1 = 2h - (v.grad) v (draft B)",
          all(expand(Vr[0][mu] - wit.v1[mu]) == 0 for mu in range(wit.d))
          and all(expand(Vr[1][mu] - V1f[mu]) == 0 for mu in range(wit.d)) if M >= 1 else True)
    if M >= 1:
        V1_bad = [expand(2 * hf2[mu] + apply_J(Jv1, wit.v1)[mu]) for mu in range(wit.d)]
        check(f"B2t[{wit.tag}]  the 2h + (v.grad)v variant fails (teeth fires)",
              any(expand(V1_bad[mu] - Vr[1][mu]) != 0 for mu in range(wit.d)))

# B3: the defining equation itself, coefficient-wise: (I + sum eps^k J_k) V = sum eps^m (m+1) s_{m+1}
wit = W2C
sl = s_list(wit, 4)
Vs = V_recursion(wit, sl, 3)
ok = True
for m in range(4):
    lhs = [expand((m + 1) * sl[m][mu]) for mu in range(2)]
    rhs = list(Vs[m])
    for p in range(1, m + 1):
        Jp = jacobian(sl[p - 1], wit.ys)
        rhs = [expand(rhs[mu] - sum(Jp[mu][al] * Vs[m - p][al] for al in range(2)))
               for mu in range(2)]
    # (I + X) V |_m = V_m + sum_p J_p V_{m-p} must equal (m+1) s_{m+1}
    tot = list(Vs[m])
    for p in range(1, m + 1):
        Jp = jacobian(sl[p - 1], wit.ys)
        tot = [expand(tot[mu] + sum(Jp[mu][al] * Vs[m - p][al] for al in range(2)))
               for mu in range(2)]
    ok = ok and all(expand(tot[mu] - lhs[mu]) == 0 for mu in range(2))
check("B3[2D-C]  (D_y sigma) V_eps = d_eps sigma_eps coefficient-wise, m <= 3 (defining equation)", ok)

# ================================================================ Section C
print("-" * 78)
print("C  CHAIN RULE  d_eps[eta(sigma(y))] = V . grad_y[eta(sigma(y))]  (Q[F] core)")
print("-" * 78)


def chain_rule(wit, Nsig, Ncoef, eta, sign=+1):
    """compare d/d eps of eta(sigma_eps(y)) with sign * V_eps . grad_y of the same,
    coefficients eps^0..eps^{Ncoef-1}; sigma mod eps^{Nsig}, V mod eps^{Nsig-1}."""
    d, ys = wit.d, wit.ys
    sl = s_list(wit, Nsig)
    sig = [[ys[mu]] + [sl[n - 1][mu] for n in range(1, Nsig)] for mu in range(d)]
    Vs = V_recursion(wit, sl, Nsig - 1)

    # eta(sigma(y)) by SIMULTANEOUS substitution y^mu -> sigma^mu(y); sequential
    # .subs would double-substitute the y inside the already-substituted sigma.
    sigmap = {ys[mu]: sig[mu][0]
              + sum(eps ** k * sig[mu][k] for k in range(1, Nsig)) for mu in range(d)}
    val = expand(eta.xreplace(sigmap))

    comp = [sp.Poly(val, eps).coeff_monomial(eps**k) for k in range(Nsig)]
    lhs = [expand((k + 1) * comp[k + 1]) for k in range(Nsig - 1)]
    grad = []
    for al in range(d):
        val_al = expand(diff(val, ys[al]))
        grad.append([sp.Poly(val_al, eps).coeff_monomial(eps**k) for k in range(Nsig - 1)])
    rhs = []
    for k in range(Nsig - 1):
        tot = sp.Integer(0)
        for p in range(k + 1):
            q = k - p
            tot = expand(tot + sign * dot_vec(Vs[p], [grad[al][q] for al in range(d)]))
        rhs.append(tot)
    return all(expand(lhs[k] - rhs[k]) == 0 for k in range(Ncoef))


check("C1[2D-C]  chain rule, coefficients eps^0..eps^2 (sigma mod eps^4, V mod eps^3)",
      chain_rule(W2C, 4, 3, y0 + y0 * y1 + y1 ** 2 / 2))
check("C1[2D-Q]  chain rule, coefficients eps^0..eps^2",
      chain_rule(W2Q, 4, 3, y0 + y0 * y1 + y1 ** 2 / 2))
check("C1[4D]  chain rule, coefficients eps^0..eps^1",
      chain_rule(W4, 3, 2, z0 + z0 * z3 + z1 ** 2 / 2))
check("C1t[2D-C]  the -V chain rule fails at eps^0..eps^1 (teeth fires)",
      not chain_rule(W2C, 4, 2, y0 + y0 * y1 + y1 ** 2 / 2, sign=-1))

# C2: integration-by-parts integrand identity  F V . grad G = div(F V G) - div(F V) G
F = W2C.mu
V0 = W2C.v1
Gw = y0 ** 2 * y1 + 1
lhsC = expand(dot_vec(V0, [diff(Gw, y0), diff(Gw, y1)]) * F)
rhsC = expand(diff(F * V0[0] * Gw, y0) + diff(F * V0[1] * Gw, y1)
              - (diff(F * V0[0], y0) + diff(F * V0[1], y1)) * Gw)
check("C2  product rule  F V.grad G = div(F V G) - div(F V) G  (integration-by-parts core)",
      expand(lhsC - rhsC) == 0)
rhsC_bad = expand(diff(F * V0[0] * Gw, y0) + diff(F * V0[1] * Gw, y1)
                  + (diff(F * V0[0], y0) + diff(F * V0[1], y1)) * Gw)
check("C2t  the +div(FV)G variant fails (teeth fires)", expand(lhsC - rhsC_bad) != 0)

# ================================================================ Section D
print("-" * 78)
print("D  EVERY-ORDER BOUNDARY RECURSION  Z_1 = -f V,  Z_{k+1} = dZ_k - (div Z_k) V")
print("-" * 78)


def ZF_recursions(wit, K, Nser, f=None):
    """Fixed test function f (eps-independent; default f = mu).  Returns
    (Zs, Fs, Vs).  Vs = V_0..V_{Nser} (V_m needs s_1..s_{m+1}, so s_1..s_{Nser+1}
    are computed).  Zs[j] = Z_{j+1}:  Z_1 = -f V  (length Nser+1), and each
    Z_{k+1} = dZ_k - (div Z_k) V  is one order shorter than Z_k -- the length the
    truncated data determines.  Fs[k] = F^{(k)}:  F^{(0)} = [f],
    F^{(1)} = -div(f V)  (length Nser+1), and F^{(k+1)} = dF^{(k)} - div(F^{(k)} V)
    likewise one order shorter per step."""
    d, ys = wit.d, wit.ys
    if f is None:
        f = wit.mu
    sl = s_list(wit, Nser + 1)
    Vs = V_recursion(wit, sl, Nser)

    def step(Zk, scalar):
        """one recursion step: result has length len(Zk)-1 (the determined range)."""
        L = len(Zk)
        out = []
        for j in range(L - 1):
            # d_eps is a LITERAL partial derivative: for G = sum_j eps^j G_j,
            # [eps^j] d_eps G = (j+1) G_{j+1}.  The (j+1) factor is 1 at j=0
            # (so Z_1, Z_2, F^(1), F^(2)(0) are unaffected) but 2 at j=1, which
            # is exactly what makes the k=3 boundary coefficient correct.
            if scalar:
                a = (j + 1) * Zk[j + 1]
                b = sp.Integer(0)
                for p in range(j + 1):
                    q = j - p
                    for mu in range(d):
                        b = expand(b + diff(Zk[p] * Vs[q][mu], ys[mu]))
                out.append(expand(a - b))
            else:
                a = [(j + 1) * Zk[j + 1][mu] for mu in range(d)]
                b = [sp.Integer(0)] * d
                for p in range(j + 1):
                    q = j - p
                    dz = div_vec(Zk[p], ys)
                    b = [expand(b[mu] + dz * Vs[q][mu]) for mu in range(d)]
                out.append([expand(a[mu] - b[mu]) for mu in range(d)])
        return out

    Z1 = [[-expand(f * Vs[k][mu]) for mu in range(d)] for k in range(Nser + 1)]
    Zs = [Z1]
    for k in range(1, K):
        Zs.append(step(Zs[-1], scalar=False))
    F1 = [-expand(div_vec([f * Vs[k][mu] for mu in range(d)], ys))
          for k in range(Nser + 1)]
    Fs = [[f], F1]
    for k in range(2, K + 1):
        Fs.append(step(Fs[-1], scalar=True))
    return Zs, Fs, Vs


for wit, K in ((W2C, 3), (W2Q, 3), (W3, 2), (W4, 2)):
    ys = wit.ys
    Nser = 4
    Zs, Fs, Vs = ZF_recursions(wit, K, Nser)
    # D1: F^{(k)} = div Z_k coefficient-wise over the full determined range:
    # Zs[j] = Z_{j+1} (length Nser+1-j); Fs[k] = F^{(k)} (length Nser+1 for k=1).
    ok1 = all(expand(Fs[1][j] - div_vec(Zs[0][j], ys)) == 0 for j in range(Nser + 1))
    ok2 = (all(expand(Fs[2][j] - div_vec(Zs[1][j], ys)) == 0 for j in range(Nser))
           if K >= 2 else True)
    ok3 = (all(expand(Fs[3][j] - div_vec(Zs[2][j], ys)) == 0 for j in range(Nser - 1))
           if K >= 3 else True)
    check(f"D1[{wit.tag}]  induction F^(k) = div Z_k over the full determined range "
          f"(k=1: eps^0..eps^{Nser}, k=2: ..eps^{Nser-1}, k=3: ..eps^{Nser-2})",
          ok1 and ok2 and ok3)


def inverse_map_u(wit, v_list, K):
    """formal inverse G_eps = z + sum_{k=1}^K eps^k u_k of
    sigma_eps(y) = y + sum_{n>=1} eps^n v_n(y), solving sigma_eps(G_eps(z)) = z
    order by order (substitution solve; no use of the u closed forms).
    Composition uses xreplace (single pass): Gpart contains ys, so .subs would
    cascade and re-substitute inside Gpart."""
    d, ys = wit.d, wit.ys
    us = []
    for m in range(1, K + 1):
        # G_eps truncated at eps^{m-1}: enough for the eps^{m-n} coefficients
        Gpart = [ys[mu] + sum(eps ** j * us[j - 1][mu] for j in range(1, m))
                 for mu in range(d)]
        sub = {ys[al]: Gpart[al] for al in range(d)}
        acc = [sp.Integer(0)] * d
        for n in range(1, m + 1):
            for mu in range(d):
                val = expand(v_list[n - 1][mu].xreplace(sub))
                acc[mu] = expand(acc[mu]
                                 + sp.Poly(val, eps).coeff_monomial(eps**(m - n)))
        us.append([expand(-a) for a in acc])
    return us


def end_to_end(wit, region, K=3):
    d, ys = wit.d, wit.ys
    f = wit.mu
    sl = s_list(wit, K)
    us = inverse_map_u(wit, sl, K)
    # inverse-map residual: sigma(G_eps)^mu - z^mu = O(eps^{K+1}) for each mu,
    # checked by direct substitution (no use of the u closed forms).
    Gpoly = [ys[mu] + sum(eps ** j * us[j - 1][mu] for j in range(1, K + 1))
             for mu in range(d)]
    resid_ok = True
    for mu in range(d):
        smu = Gpoly[mu]
        for n in range(1, K + 1):
            comp = expand(sl[n - 1][mu].xreplace({ys[al]: Gpoly[al] for al in range(d)}))
            smu = expand(smu + eps ** n * comp)
        r = expand(smu - ys[mu])
        for k in range(1, K + 1):
            if expand(sp.Poly(r, eps).coeff_monomial(eps**k)) != 0:
                resid_ok = False
    # pullback coefficients c_k = [eps^k]( f(G_eps) det grad G_eps )
    fG = expand(f.xreplace({ys[mu]: Gpoly[mu] for mu in range(d)}))
    M = sp.eye(d)
    for k in range(1, K + 1):
        M = M + eps ** k * sp.Matrix(d, d, lambda i, j: diff(us[k - 1][i], ys[j]))
    prod = sp.expand(fG * sp.expand(M.det()))
    Zs, Fs, Vs = ZF_recursions(wit, K, Nser=K + 1)
    Ps, Rs = [], []
    for k in range(1, K + 1):
        ck = sp.Poly(prod, eps).coeff_monomial(eps**k)
        Ps.append(poly_region_int(ck, ys, region))
        Zk0 = Zs[k - 1][0]
        if region == "disc":
            Rs.append(sp.expand(poly_circle_int(Zk0[0], Zk0[1]) / factorial(k)))
        else:
            Rs.append(sp.expand(poly_square_boundary_int(Zk0[0], Zk0[1]) / factorial(k)))
    return resid_ok, Ps, Rs, Zs, us, sl


for wit in (W2C, W2Q):
    for region in ("disc", "square"):
        resid_ok, Ps, Rs, Zs, us, sl = end_to_end(wit, region, K=3)
        check(f"D2r[{wit.tag}/{region}]  inverse-map residual sigma(G_eps) = z mod eps^4",
              resid_ok)
        ok = all(sp.simplify(Ps[k] - Rs[k]) == 0 for k in range(3))
        check(f"D2[{wit.tag}/{region}]  end-to-end [eps^k] I = (1/k!) oint Z_k(0).n, k=1..3 (recursion == pullback, exact integrals)",
              ok, "" if ok else f"P={Ps} R={Rs}")

# D3: k=1 reductions: c_1 = -div(mu v_1) (342 L3856); R_1 = -oint mu (v_1.n) (item (ii))
wit = W2C
vl = s_list(wit, 3)
us = inverse_map_u(wit, vl, 3)
# c_1 = [eps^1](f(G_eps) det grad G_eps) = div(f u_1) = grad(f).u_1 + f div(u_1).
c1 = expand(diff(wit.mu, wit.ys[0]) * us[0][0] + diff(wit.mu, wit.ys[1]) * us[0][1]
            + wit.mu * (diff(us[0][0], wit.ys[0]) + diff(us[0][1], wit.ys[1])))
check("D3a  c_1 = -div(mu v_1)  (342 first pullback coefficient, L3856)",
      expand(c1 + div_vec([wit.mu * wit.v1[0], wit.mu * wit.v1[1]], wit.ys)) == 0)
Zs, Fs, Vs = ZF_recursions(wit, 2, Nser=3)
Z10 = Zs[0][0]
R1 = sp.expand(poly_circle_int(Z10[0], Z10[1]))
direct1 = -sp.expand(poly_circle_int(expand(wit.mu * wit.v1[0]),
                                     expand(wit.mu * wit.v1[1])))
check("D3b  R_1 = oint Z_1(0).n = -oint mu (v_1.n)  (item (ii) first-order transport, L3583-3587)",
      sp.simplify(R1 - direct1) == 0)
check("D3t  the sign-flipped variant R_1 = +oint mu (v_1.n) fails (teeth fires)",
      sp.simplify(R1 - sp.expand(poly_circle_int(expand(wit.mu * wit.v1[0]),
                                                 expand(wit.mu * wit.v1[1])))) != 0)

# D4: k=2 reductions: (1/2!) Z_2(0) == W_342 term by term (B == W); c_2 = div W_342.
mu = wit.mu
v1 = wit.v1
v2 = h_formula(wit)
W342 = []
for mui in range(2):
    W342.append(expand(Rational(1, 2) * v1[mui] * dot_vec(v1, [diff(mu, wit.ys[c]) for c in range(2)])
                       + mu * (Rational(1, 2) * sum(v1[c] * diff(v1[mui], wit.ys[c]) for c in range(2))
                               - v2[mui] + Rational(1, 2) * v1[mui] * div_vec(v1, wit.ys))))
Zs, Fs, Vs = ZF_recursions(wit, 3, Nser=4)
Z20 = Zs[1][0]
halfZ2 = [expand(Z20[mu] / 2) for mu in range(2)]
check("D4a  (1/2!) Z_2(0) == W of the recorded second-order cut, term by term (B == W; corroboration of 342, not a re-proposal)",
      all(expand(halfZ2[mu] - W342[mu]) == 0 for mu in range(2)))
Bbad2 = []
for mui in range(2):
    Bbad2.append(expand(Rational(1, 2) * v1[mui] * dot_vec(v1, [diff(mu, wit.ys[c]) for c in range(2)])
                       + mu * (Rational(1, 2) * sum(v1[c] * diff(v1[mui], wit.ys[c]) for c in range(2))
                               + v2[mui] + Rational(1, 2) * v1[mui] * div_vec(v1, wit.ys))))
check("D4t  the v_2-sign-flipped B variant does NOT equal W_342 (difference 2 mu h; teeth fires)",
      any(expand(Bbad2[mu] - W342[mu]) != 0 for mu in range(2)))
resid_ok, Ps, Rs, Zs2, us2, sl2 = end_to_end(wit, "disc", K=3)
c2 = None
# recompute c_2 through the pullback (independent of Z)
Gpoly = [wit.ys[mu] + sum(eps ** j * us2[j - 1][mu] for j in range(1, 4)) for mu in range(2)]
fG = expand(mu.xreplace({wit.ys[mu]: Gpoly[mu] for mu in range(2)}))
M = sp.eye(2)
for k in range(1, 4):
    M = M + eps ** k * sp.Matrix(2, 2, lambda i, j: diff(us2[k - 1][i], wit.ys[j]))
prod = sp.expand(fG * sp.expand(M.det()))
c2 = sp.Poly(prod, eps).coeff_monomial(eps**2)
divW342 = expand(diff(W342[0], wit.ys[0]) + diff(W342[1], wit.ys[1]))
check("D4b  c_2 = div W_342 pointwise (342 divergence identity I_2 = div W)",
      expand(c2 - divW342) == 0)

# D5t: the naive substitution f -> f_eps into the Z boundary extraction is NOT the
# correct split: the Z recursion is fixed-f (its base case needs d_eps f = 0).
f0, f1, f2 = 1 + y0 ** 2, y0 * y1, y1 ** 2
sl = s_list(wit, 4)
Vs = V_recursion(wit, sl, 3)
fser = [f0, f1, f2]
Z1n = []
for k in range(3):
    acc = [sp.Integer(0)] * 2
    for p in range(k + 1):
        q = k - p
        acc = [expand(acc[mu] + fser[p] * Vs[q][mu]) for mu in range(2)]
    Z1n.append([expand(-a) for a in acc])
Z2n0 = [expand(Z1n[1][mu] - div_vec(Z1n[0], wit.ys) * Vs[0][mu]) for mu in range(2)]
naive_R2 = sp.expand(poly_circle_int(Z2n0[0], Z2n0[1]) / 2)
Zs0, _, _ = ZF_recursions(wit, 3, 4, f=f0)
Bf0 = [expand(Zs0[1][0][mu] / 2) for mu in range(2)]
correct_R2 = (poly_region_int(f2, wit.ys, "disc")
              - poly_circle_int(f1 * wit.v1[0], f1 * wit.v1[1])
              + poly_circle_int(Bf0[0], Bf0[1]))
check("D5t  the naive f_eps substitution into the Z extraction gives a DIFFERENT eps^2 coefficient (fixed-f scope tooth fires)",
      sp.simplify(naive_R2 - correct_R2) != 0,
      f"diff = {sp.simplify(naive_R2 - correct_R2)}")

# ================================================================ Section E
print("-" * 78)
print("E  TEST-FUNCTION SPLIT  [eps^2] I(f_eps) = int f_2 - oint f_1 v_1.n + oint B[f_0].n")
print("-" * 78)

for wit, region, ff1, ff2 in ((W2C, "disc", y0 * y1, y1 ** 2),
                              (W2Q, "square", y0 ** 2, y1 ** 2)):
    ys = wit.ys
    f0, f1, f2 = wit.mu, ff1, ff2
    feps = f0 + eps * f1 + eps ** 2 * f2
    sl = s_list(wit, 3)
    us = inverse_map_u(wit, sl, 3)
    Gpoly = [ys[mu] + sum(eps ** j * us[j - 1][mu] for j in range(1, 4)) for mu in range(2)]
    M = sp.eye(2)
    for k in range(1, 4):
        M = M + eps ** k * sp.Matrix(2, 2, lambda i, j: diff(us[k - 1][i], ys[j]))
    fG = expand(feps.xreplace({ys[mu]: Gpoly[mu] for mu in range(2)}))
    prod = sp.expand(fG * sp.expand(M.det()))
    c2 = sp.Poly(prod, eps).coeff_monomial(eps**2)
    lhs = poly_region_int(c2, ys, region)
    Zs0, _, _ = ZF_recursions(wit, 3, Nser=4)
    Bf0 = [expand(Zs0[1][0][mu] / 2) for mu in range(2)]
    if region == "disc":
        t1 = poly_region_int(f2, ys, "disc")
        t2 = poly_circle_int(f1 * wit.v1[0], f1 * wit.v1[1])
        t3 = poly_circle_int(Bf0[0], Bf0[1])
    else:
        t1 = poly_region_int(f2, ys, "square")
        t2 = poly_square_boundary_int(f1 * wit.v1[0], f1 * wit.v1[1])
        t3 = poly_square_boundary_int(Bf0[0], Bf0[1])
    rhs = sp.expand(t1 - t2 + t3)
    check(f"E1[{wit.tag}/{region}]  the split holds (pullback route with f_eps == term-by-term)",
          sp.simplify(lhs - rhs) == 0)
    rhs_bad = sp.expand(t1 + t2 + t3)
    check(f"E1t[{wit.tag}/{region}]  the +oint f_1 v_1.n variant fails (teeth fires)",
          sp.simplify(lhs - rhs_bad) != 0)

# ================================================================ Section F
print("-" * 78)
print("F  CORRESPONDENCE: 343 div X_eps = 0 and flux; 342 inverse map")
print("-" * 78)

for wit, N in ((W2C, 4), (W2Q, 4), (W3, 3), (W4, 4)):
    sl = s_list(wit, N)
    ok = True
    for n in range(1, N + 1):
        for mu in range(wit.d):
            contraction = sum(wit.theta[al][be] * diff(sl[n - 1][mu], wit.ys[al], wit.ys[be])
                              for al in range(wit.d) for be in range(wit.d))
            if expand(contraction) != 0:
                ok = False
    check(f"F1[{wit.tag}]  theta_0^{{ab}} d_a d_b s_n^mu = 0, n <= {N} (343 all-orders identity on the symbol data)", ok)
    # 343 flux correspondence (L3901-3903): the boundary flux of the dressed
    # derivative is X_eps^mu.n = theta_0^{mu b}n_b + eps theta_0^{ab}(d_a v_1^mu)n_b
    # + eps^2 theta_0^{ab}(d_a h^mu)n_b + O(eps^3).  For the symbol produced by
    # eq.(1), sigma = y + eps s_1 + eps^2 s_2 + ..., the eps^1, eps^2 flux
    # coefficients are theta_0^{ab} d_a s_1^mu and theta_0^{ab} d_a s_2^mu.  The
    # correspondence holds because s_1 = v_1 and s_2 = h (the A1/A2 teeth); this
    # check states that equality in 343's flux form (it is implied by, not
    # independent of, A1/A2).  beta is bound explicitly (the earlier draft left it free).
    s1, s2 = sl[0], sl[1]
    hf = h_formula(wit)
    ok1 = all(expand(sum(wit.theta[al][be] * diff(s1[mu], wit.ys[al]) for al in range(wit.d))
                     - sum(wit.theta[al][be] * diff(wit.v1[mu], wit.ys[al]) for al in range(wit.d))) == 0
              for mu in range(wit.d) for be in range(wit.d))
    ok2 = all(expand(sum(wit.theta[al][be] * diff(s2[mu], wit.ys[al]) for al in range(wit.d))
                     - sum(wit.theta[al][be] * diff(hf[mu], wit.ys[al]) for al in range(wit.d))) == 0
              for mu in range(wit.d) for be in range(wit.d))
    check(f"F2[{wit.tag}]  343 flux eps^1, eps^2 coefficients carry v_1 = s_1 and h = s_2 (L3901-3903)",
          ok1 and ok2)

for wit, K in ((W2C, 3), (W2Q, 3), (W3, 2), (W4, 2)):
    d, ys = wit.d, wit.ys
    vl = s_list(wit, K)
    us = inverse_map_u(wit, vl, K)
    ok = all(expand(us[0][mu] + wit.v1[mu]) == 0 for mu in range(d))
    if K >= 2:
        v2 = vl[1]
        Jv1 = jacobian(vl[0], ys)
        u2f = [expand(apply_J(Jv1, vl[0])[mu] - v2[mu]) for mu in range(d)]
        ok = ok and all(expand(us[1][mu] - u2f[mu]) == 0 for mu in range(d))
    if K >= 3:
        v2, v3 = vl[1], vl[2]
        Jv1 = jacobian(vl[0], ys)
        Jv2 = jacobian(v2, ys)
        u2f = [expand(apply_J(Jv1, vl[0])[mu] - v2[mu]) for mu in range(d)]
        u3f = [expand(-apply_J(Jv1, u2f)[mu]
                      - Rational(1, 2) * second_deriv_form(vl[0], ys, vl[0], vl[0])[mu]
                      + apply_J(Jv2, vl[0])[mu] - v3[mu]) for mu in range(d)]
        ok = ok and all(expand(us[2][mu] - u3f[mu]) == 0 for mu in range(d))
    check(f"F3[{wit.tag}]  inverse map: u_1 = -v_1, u_2 = (Dv_1)v_1 - v_2 (342 L3853-3854), u_3 as derived, vs the substitution solve", ok)
    if K >= 2:
        v2 = vl[1]
        Jv1 = jacobian(vl[0], ys)
        u2bad = [expand(v2[mu] - apply_J(Jv1, vl[0])[mu]) for mu in range(d)]
        check(f"F3t[{wit.tag}]  the u_2 sign-flip variant fails (teeth fires)",
              any(expand(u2bad[mu] - us[1][mu]) != 0 for mu in range(d)))

# ================================================================ Section G
print("-" * 78)
print("G  INTEGRAL-HELPER AND DETERMINANT TEETH")
print("-" * 78)

th = sp.symbols("th")
rr = sp.symbols("rr")
ok = True
for (m, n) in [(0, 0), (2, 0), (0, 2), (2, 2), (4, 0), (2, 4), (1, 2), (3, 1), (4, 2)]:
    # boundary integral: oint_{unit circle} y1^m y2^n ds = int_0^{2pi} cos^m sin^n dtheta
    dbound = sp.simplify(sp.integrate(sp.cos(th) ** m * sp.sin(th) ** n, (th, 0, 2 * sp.pi)))
    # area integral: int_{unit disc} y1^m y2^n dA = int_0^{2pi}int_0^1 r^{m+n+1}cos^m sin^n dr dtheta
    darea = sp.simplify(sp.integrate(rr ** (m + n + 1) * sp.cos(th) ** m * sp.sin(th) ** n,
                                     (rr, 0, 1), (th, 0, 2 * sp.pi)))
    if m % 2 or n % 2:
        good = (dbound == 0) and (darea == 0)
    else:
        good = (sp.simplify(dbound - circle_monomial(m, n)) == 0) and \
               (sp.simplify(darea - disc_monomial(m, n)) == 0)
    ok = ok and good
check("G1a  circle AND disc monomial closed forms == sympy polar integrals (teeth on both helpers)", ok)

ok = True
for (m, n) in [(0, 0), (2, 0), (2, 2), (4, 2), (1, 1)]:
    direct = sp.integrate(y0 ** m * y1 ** n, (y0, -1, 1), (y1, -1, 1))
    ok = ok and (sp.simplify(direct - square_monomial(m, n)) == 0)
check("G1b  square monomial closed form == sympy direct integral (teeth on the helper)", ok)

rng_ok = True
for Z0, Z1 in [(y0 ** 2 + y1, y0 * y1 ** 2), (y0 ** 3, 2 * y0 + y1 ** 2),
               (y0 * y1, y0 ** 2 - y1 ** 2)]:
    dZ = expand(diff(Z0, y0) + diff(Z1, y1))
    rng_ok = rng_ok and (sp.simplify(poly_region_int(dZ, Y2, "disc")
                                     - poly_circle_int(Z0, Z1)) == 0)
    rng_ok = rng_ok and (sp.simplify(poly_region_int(dZ, Y2, "square")
                                     - poly_square_boundary_int(Z0, Z1)) == 0)
check("G1c  div theorem: int_R div Z == oint Z.n on disc and square for three polynomial fields", rng_ok)

A1 = sp.Matrix([[y0, y1], [y0 ** 2, y1 * y0]])
A2 = sp.Matrix([[y1 ** 2, y0], [y0, y1]])
A3 = sp.Matrix([[y0 * y1, y0 ** 2], [y1, y0]])
M = sp.eye(2) + eps * A1 + eps ** 2 * A2 + eps ** 3 * A3
det_direct = sp.expand(M.det())
X = eps * A1 + eps ** 2 * A2 + eps ** 3 * A3
trX = expand(X[0, 0] + X[1, 1])
detX = sp.expand(X[0, 0] * X[1, 1] - X[0, 1] * X[1, 0])
manual = sp.expand(1 + trX + detX)
check("G2  2D det(I+X) = 1 + trX + detX matches the direct determinant (series bookkeeping tooth)",
      sp.simplify(det_direct - manual) == 0)

wit = W2C
N = 4
E = E_series(wit.G, wit.theta, NMAX, wit.ys, N)
Ei = Einv_series(wit.G, wit.theta, NMAX, wit.ys, N)
EE = moyal_series(E, Ei, wit.theta, NMAX, wit.ys, N)
check("G3  E * E^{-1} = 1 mod eps^4 (star-exponential normalization tooth)",
      all(expand(EE[k] - (1 if k == 0 else 0)) == 0 for k in range(N)))

# ================================================================ summary
print("=" * 78)
if FAIL:
    print("%d CHECK(S) FAILED:" % len(FAIL))
    for f in FAIL:
        print("  - " + f)
    print("EXIT 1")
    raise SystemExit(1)
print("ALL CHECKS PASS (%d checks)" % NPASS[0])
print("EXIT 0")