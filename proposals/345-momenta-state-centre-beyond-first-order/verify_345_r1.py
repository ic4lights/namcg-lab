# verify_345_r1.py  --  proposal 345-momenta-state-centre-beyond-first-order, round 1
#
# Target: the momenta, state and centre ingredients of the constant-theta0
# Darboux-class Presentation-A lift beyond first order (Problem A, route (b)
# sub-problem 1; edge A.beyond-first-order-algebra-all-orders, avenue 1 of the
# 344 r2 ranked list: "the momenta/state/centre ingredients beyond first order").
#
# INDEPENDENT machine check of the formal power-series data of the every-order
# continuation package: the slice-height recursion H_k, the inverse-map
# recursion u_n and its two routes (substitution and V-composition
# n u_n = -[eps^{n-1}] V_eps(G_eps)), the H-u reparametrisation relation, the
# induced one-particle density, the inverse-map Jacobian J_eps (two routes),
# the dressed-flux coefficients, the density-weighted adjoint hierarchy (flat /
# cut-Jacobian / graph density), and the state cut-part via the 344 boundary
# recursion on kernel-density models.
#
# Corpus anchors consumed (read live, chapters/appH-microscopic-proofs.tex,
# POST-344 pin sha1 30f44f5f148ff222ca9ffe6156f280194557d798 / 1,847,715 B /
# 11,344 CRLF):
#   L16-17      Problem A ledger label: OPEN / CRITICAL PATH / PROGRAMME CONDITIONAL
#   L3589-3597  item (iii) momenta: constant-block momenta pulled back to the
#               graph; CCR on graph-evaluated data up to the tilt and the induced
#               density; one-particle space = graph restriction with induced density
#   L3598-3604  item (iv) state: restriction of the Gaussian kernel about X,
#               quasi-free with the restricted covariance; first-order split into
#               state-at-fixed-cut plus cut-at-fixed-state, for covariances
#               differentiable in eps
#   L3605-3615  item (v) centre: Gauss operator + background-gradient correction;
#               centre = momenta smeared in the closure of the projection of the
#               range of the dressed derivative onto the relabelled cut
#   L3657       div(theta_0 b) = (1/2) theta_0 F,  F = dA
#   L3713       [x^mu, G]_* = i (theta_0 dG)^mu
#   L3716       h^mu = i theta_0^{mu alpha}[A_alpha, G]_* - (i/2)[w^mu, G]_*
#   L3742       slice height y^s = -eps g|_Pi + eps^2 (g d_s g - h^s)|_Pi + O(eps^3)
#   L3853-3858  342: inverse map G_eps = id + eps u_1 + eps^2 u_2 with
#               u_1 = -v_1, u_2 = (v_1.grad)v_1 - v_2; pullback coefficients
#   L3894-3903  343: div X_eps = 0 every order; flux expansion
#               X_eps^mu . n = theta_0^{mu beta} n_beta
#               + eps theta_0^{ab}(d_a v_1^mu) n_b + eps^2 theta_0^{ab}(d_a h^mu) n_b
#   L3904-3912  343: density-weighted adjoint -i X_eps^mu grad rho/rho; bulk term
#               against J_eps = 1 - eps div v_1 + O(eps^2):
#               i eps theta_0^{mu beta} d_beta (div v_1); graph density O(eps^2)
#   L3943-4000  344: symbol formula s_n = D^{n-1}(n theta_0 A - w)/n!,
#               D g = i[g,G]_*, transport recursion V_m, boundary recursion
#               Z_1 = -f V, Z_{k+1} = dZ_k - (div Z_k) V, cut extraction
#               [eps^k] I = (1/k!) int_{dR} Z_k(0).n d sigma, F^{(k)} = div Z_k
#   L4002-4014  344: eps^2 test-function split and the honest negative
#               partial_eps f = 0 (F^{(k)} != div Z_k for background-dependent f)
#
# Conventions (pinned by the corpus records above and the 344 pack):
#   2D model: theta[0,1] = +1;  3D model: theta[0,1] = theta[1,2] = +1;
#   4D model (off-default): theta[0,3] = theta[1,2] = +1.
#   Moyal product  f * g = sum_n (i/2)^n/n! theta^{a1 b1}...theta^{an bn}
#                    (d_a1...d_an f)(d_b1...d_bn g)
#   slice coordinate s: W2C/W2Q/SYN use s = 1; W3/W4 use s = 2; Pi = {y^s = 0}.
#   g = s_1^s = v_1^s;  h^s = s_2^s.  Graph height Gamma_eps(z) = sum_{k>=1} eps^k H_k(z).
#   Inverse map G_eps = id + sum_{k>=1} eps^k u_k;  J_eps = det grad G_eps.
#   rho_graph = sqrt(1 + |grad Gamma_eps|^2)  (induced one-particle density).
#   X_eps^{mu beta} = theta_0^{alpha beta} d_alpha sigma^mu  (dressed flux vector).
#   eps-series: scalar = list [c0, c1, ...] of polynomials, c_k = [eps^k].
#
# Formal grade: every statement here is a formal power-series identity in eps
# (polynomial symbols: every Moyal term finite). No existence, convergence or
# self-adjointness is established anywhere in this script.
#
# Run:  python -I proposals/345-momenta-state-centre-beyond-first-order/verify_345_r1.py
# Expected: all checks PASS, summary line "ALL CHECKS PASS", exit code 0.

import sys
from itertools import product, permutations
from math import factorial

import sympy as sp
from sympy import I, Rational, diff, expand, Symbol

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
    """Moyal star product; the n-th term needs n derivatives on EACH factor,
    so n <= min(deg f, deg g) (finite for polynomial symbols)."""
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
    """the corpus D operator: D g = i [g, G]_*."""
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


def jac(vek, ys, d):
    """Jacobian matrix of a vector of polynomials; TUPLE indexing only
    (Matrix[i] is flat indexing in this sympy version)."""
    return sp.Matrix(d, d, lambda i, j: diff(vek[i], ys[j]))


# ---------------------------------------------------------------- eps-series helpers
def ser_add(A, B, N):
    return [expand((A[k] if k < len(A) else 0) + (B[k] if k < len(B) else 0)) for k in range(N)]


def ser_neg(A, N):
    return [expand(-(A[k] if k < len(A) else 0)) for k in range(N)]


def ser_coeff(A, k):
    return expand(A[k]) if k < len(A) else sp.Integer(0)


def _ser_mul(A, B, N):
    """Cauchy product; inputs may be SHORTER than N (missing entries = 0).
    NOTE: no sp.Integer() coercion of coefficients -- sp.Integer(Rational)
    TRUNCATES (the S0e tooth below demonstrates this fires)."""
    out = [sp.Integer(0)] * N
    for p in range(N):
        ap = A[p] if p < len(A) else sp.Integer(0)
        if ap == 0:
            continue
        for q in range(N - p):
            bq = B[q] if q < len(B) else sp.Integer(0)
            if bq == 0:
                continue
            out[p + q] = expand(out[p + q] + ap * bq)
    return out


def _pow_series(A, e, N):
    out = [sp.Integer(1)] + [sp.Integer(0)] * (N - 1)
    for _ in range(e):
        out = _ser_mul(out, A, N)
    return out


def compose_series(p, Gser, N, ys):
    """compose polynomial p(y) with vector series Gser (Gser^mu = y^mu + ...),
    truncated mod eps^N.  Gser[mu][0] MUST be y^mu.  PRECONDITION: p must be
    eps-independent -- each monomial coefficient is placed in the eps^0 slot, so an
    explicit eps inside p shifts the order (the H2 fixed-f tooth hit exactly this;
    it composes f_0 and f_1 separately and recombines with an order shift)."""
    out = [sp.Integer(0)] * N
    for monom, cf in sp.Poly(p, *ys).terms():
        term = [sp.Integer(0)] * N
        term[0] = cf
        for mu in range(len(ys)):
            e = monom[mu]
            if e == 0:
                continue
            term = _ser_mul(term, _pow_series(Gser[mu], e, N), N)
        for k in range(N):
            out[k] = expand(out[k] + term[k])
    return out


def perm_sign(perm):
    s = 1
    n = len(perm)
    visited = [False] * n
    for i in range(n):
        if visited[i]:
            continue
        j, ln = i, 0
        while not visited[j]:
            visited[j] = True
            j = perm[j]
            ln += 1
        if ln % 2 == 0:
            s = -s
    return s


def ser_det(M, N):
    """determinant of a d x d matrix of scalar eps-series, mod eps^N (d <= 4),
    Leibniz formula."""
    d = len(M)
    out = [sp.Integer(0)] * N
    for perm in permutations(range(d)):
        sign = perm_sign(perm)
        term = [sp.Integer(sign)] + [sp.Integer(0)] * (N - 1)
        for i in range(d):
            term = _ser_mul(term, M[i][perm[i]], N)
        for k in range(N):
            out[k] = expand(out[k] + term[k])
    return out


def ser_log1p(J, N):
    """log of a scalar series J with J[0] = 1, mod eps^N.
    From L' + X L' = X' with X = J - 1:
    n L_n = n j_n - sum_{m=1}^{n-1} m L_m j_{n-m}
          = n j_n - sum_{k=1}^{n-1} (n-k) L_{n-k} j_k.
    The (n-k) weight is essential (its absence was the original bug; S0g
    compares against a direct sp.series log for this reason)."""
    j = J[:N]
    L = [sp.Integer(0)] * N
    for n in range(1, N):
        s = sp.Integer(0)
        for k in range(1, n):
            s = s + (n - k) * L[n - k] * j[k]
        L[n] = expand((n * j[n] - s) / n)
    return L


def ser_recip(J, N):
    """1/J for a scalar series J with J[0] = 1, mod eps^N.
    (sum R)(sum J) = 1  =>  R_n = -sum_{k=1}^{n} R_{n-k} j_k  (j_0 = 1).
    The k = n term is the -j_n part; dropping it was the original bug."""
    R = [sp.Integer(0)] * N
    R[0] = sp.Integer(1)
    for n in range(1, N):
        s = sp.Integer(0)
        for k in range(1, n + 1):
            if k < len(J):
                s = s + R[n - k] * J[k]
        R[n] = expand(-s)
    return R


def ser_sqrt_series(A, N):
    """sqrt of a scalar series A with A[0] = 1, mod eps^N.
    (sum L)^2 = A  =>  2 L_n + sum_{k=1}^{n-1} L_k L_{n-k} = a_n, L_0 = 1."""
    a = A[:N]
    L = [sp.Integer(0)] * N
    L[0] = sp.Integer(1)
    for n in range(1, N):
        s = sp.Integer(0)
        for k in range(1, n):
            s = s + L[k] * L[n - k]
        L[n] = expand((a[n] - s) / 2)
    return L


def ser_exp(A, N):
    """exp of a scalar series A with A[0] = 0, mod eps^N.
    n E_n = sum_{k=1}^{n} k A_k E_{n-k}, E_0 = 1."""
    E = [sp.Integer(0)] * N
    E[0] = sp.Integer(1)
    for n in range(1, N):
        s = sp.Integer(0)
        for k in range(1, n + 1):
            if k < len(A):
                s = s + k * A[k] * E[n - k]
        E[n] = expand(s / n)
    return E


# ---------------------------------------------------------------- witnesses
NMAX = 9  # Moyal terms cap (degrees make the products finite well below this)

Y2 = sp.symbols("y0:2", real=True)
X3 = sp.symbols("x0:3", real=True)
Z4 = sp.symbols("z0:4", real=True)

TH2 = make_theta(2, [(0, 1)])
TH3 = make_theta(3, [(0, 1), (1, 2)])
TH4 = make_theta(4, [(0, 3), (1, 2)])

y0, y1 = Y2
x0, x1, x2 = X3
z0, z1, z2, z3 = Z4

esym = Symbol("eps")


class Witness:
    """Darboux-class lift data: X^mu = y^mu + eps theta_0^{mu alpha} A_alpha,
    E = exp_*(i eps G), sigma = E^{-1} * X * E; s_n from the 344 symbol formula."""

    def __init__(self, tag, G, A, ys, theta, d, s):
        self.tag = tag
        self.G = G
        self.A = A
        self.ys = ys
        self.theta = theta
        self.d = d
        self.s = s
        self.w = theta_grad(G, theta, ys, d)
        self.T = theta_grad_vec(A, theta, ys, d)
        self.b = [expand(A[al] - diff(G, ys[al])) for al in range(d)]
        self.v1 = theta_grad_vec(self.b, theta, ys, d)
        self._cache = {}

    def s_list(self, N):
        """s_n for n = 1..N via the 344 closed form s_n = D^{n-1}(n T - w)/n!.
        Returns a 1-based list: out[0] = None, out[n] = s_n (vector). Memoized."""
        if N in self._cache:
            return self._cache[N]
        out = [None]
        for n in range(1, N + 1):
            arg = [expand(n * self.T[mu] - self.w[mu]) for mu in range(self.d)]
            for _ in range(n - 1):
                arg = [Dact(arg[mu], self.G, self.theta, NMAX, self.ys) for mu in range(self.d)]
            out.append([expand(arg[mu] / factorial(n)) for mu in range(self.d)])
        self._cache[N] = out
        return out


W2C = Witness("2D-C cubic", y0 ** 2 * y1 + y1 ** 3 / 3,
              [y0 ** 3, y0 * y1 ** 2], Y2, TH2, 2, 1)
W2Q = Witness("2D-Q quadratic", y0 ** 2 + y0 * y1 + y1 ** 2,
              [y0 + y1, y0 * y1 - y0], Y2, TH2, 2, 1)
W3 = Witness("3D", x0 ** 2 * x1 + x1 ** 2 * x2 + x2 ** 3 / 3,
             [x0 ** 3, x1 * x2 ** 2, x0 * x2], X3, TH3, 3, 2)
W4 = Witness("4D off-default", z0 ** 2 * z3 + z1 ** 2 * z2 + z3 ** 3 / 3,
             [z0 ** 3, z1 * z2 ** 2, z3, z0 * z3 ** 2], Z4, TH4, 4, 2)


class SynthWitness:
    """Synthetic symbol data (s_1, s_2, s_3 given as polynomials) for the
    recursion checks and the teeth; no star machinery involved.  Chosen with
    y^s-dependence in s_1 so the all-alpha teeth fire."""

    def __init__(self, tag, s1, s2, s3, ys, d, s):
        self.tag = tag
        self.ys = ys
        self.d = d
        self.s = s
        self.theta = TH2  # constant antisymmetric 2x2 matrix (SYN is 2D on Y2),
                          # needed only by flux_series for the G1[SYN] data check
        self.s_list_data = [None, list(s1), list(s2), list(s3)]

    def s_list(self, N):
        return self.s_list_data[:N + 1]


# s=1: v_1^1 = y0 + y0 y1 (d_1 v_1^1 = y0, v_1^1|_Pi = y0), v_1^0 = y0 y1.
SYN = SynthWitness("synthetic", [y0 * y1, y0 + y0 * y1], [y1, y0],
                   [sp.Integer(0), y0 * y1 ** 2], Y2, 2, 1)


# ---------------------------------------------------------------- exact integrals
def trig_cos_sin(m, n):
    """exact int_0^{2pi} cos^m t sin^n t dt for m, n >= 0 (0 unless both even)."""
    if m % 2 or n % 2:
        return sp.Integer(0)
    a, b = m // 2, n // 2
    num = factorial(2 * a) * factorial(2 * b)
    den = 4 ** (a + b) * factorial(a) * factorial(b) * factorial(a + b)
    return Rational(2 * num, den) * sp.pi


def disc_monomial(m, a=Rational(1)):
    """integral of y0^m0 y1^m1 over the disc of radius a (2D)."""
    m0, m1 = m
    if m0 % 2 or m1 % 2:
        return sp.Integer(0)
    radial = a ** (m0 + m1 + 2) / (m0 + m1 + 2)
    return sp.simplify(radial * trig_cos_sin(m0, m1))


def sq_monomial_1d(m, a):
    """integral of t^m over [-a, a]."""
    if m % 2:
        return sp.Integer(0)
    return Rational(2, m + 1) * a ** (m + 1)


def poly_region_int(poly, ys, region, a=Rational(1)):
    """exact integral of a polynomial over the disc of radius a ('disc')
    or the square [-a,a]^2 ('square')."""
    total = sp.Integer(0)
    for monom, cf in sp.Poly(poly, *ys).terms():
        if region == "disc":
            val = disc_monomial(monom, a)
        else:
            val = sq_monomial_1d(monom[0], a) * sq_monomial_1d(monom[1], a)
        total = expand(total + cf * val)
    return total


def poly_circle_int(Z0, Z1, a=Rational(1)):
    """exact int_{|y|=a} (Z . n) d sigma, n = y/a outward, d sigma = a dt:
    integrand a (Z0 cos t + Z1 sin t), t in [0, 2pi)."""
    t = Symbol("t", real=True)
    sub = {Y2[0]: a * sp.cos(t), Y2[1]: a * sp.sin(t)}
    expr = expand((Z0.subs(sub) * sp.cos(t) + Z1.subs(sub) * sp.sin(t)) * a)
    total = sp.Integer(0)
    for monom, cf in sp.Poly(expr, sp.cos(t), sp.sin(t)).terms():
        total = expand(total + cf * trig_cos_sin(monom[0], monom[1]))
    return total


def poly_square_int(Z0, Z1, a=Rational(1)):
    """exact int_{[-a,a]^2} Z . n d sigma over the square boundary, n outward."""
    total = sp.Integer(0)
    t = Y2[0]
    u = Y2[1]
    total = expand(total + sp.integrate(Z0.subs({Y2[0]: a}), (u, -a, a)))
    total = expand(total - sp.integrate(Z0.subs({Y2[0]: -a}), (u, -a, a)))
    total = expand(total + sp.integrate(Z1.subs({Y2[1]: a}), (t, -a, a)))
    total = expand(total - sp.integrate(Z1.subs({Y2[1]: -a}), (t, -a, a)))
    return total


# ---------------------------------------------------------------- section 0: helper self-checks
print("=" * 78)
print("345 r1 verification pack: momenta/state/centre beyond first order")
print("=" * 78)

import numpy as np
from scipy import integrate as scipy_int

rng = np.random.default_rng(345)

ok = True
for _ in range(4):
    m0, m1 = int(rng.integers(0, 6)), int(rng.integers(0, 6))
    a = Rational(1, 2) if rng.random() < 0.5 else Rational(1)
    ex = disc_monomial((m0, m1), a)
    num, _ = scipy_int.dblquad(lambda r, t: r ** (m0 + m1) * np.cos(t) ** m0 * np.sin(t) ** m1 * r,
                               0, 2 * np.pi, 0, float(a))
    if abs(complex(ex) - num) > 1e-9 * max(1.0, abs(num)):
        ok = False
check("S0a disc monomial integrals vs scipy", ok)

ok = True
for _ in range(4):
    m0, m1 = int(rng.integers(0, 6)), int(rng.integers(0, 6))
    a = Rational(3, 2)
    ex = sq_monomial_1d(m0, a) * sq_monomial_1d(m1, a)
    num = scipy_int.dblquad(lambda t, r: float(r ** m0 * t ** m1), -float(a), float(a),
                            lambda _: -float(a), lambda _: float(a))[0]
    if abs(complex(ex) - num) > 1e-9 * max(1.0, abs(num)):
        ok = False
check("S0b square monomial integrals vs scipy", ok)

Z0t = y0 ** 2 * y1 + y0 - 3 * y1 ** 3
Z1t = y0 * y1 ** 2 - y0 ** 2 + y1
ex = poly_circle_int(Z0t, Z1t)
num = scipy_int.quad(lambda t: float((Z0t.subs({Y2[0]: np.cos(t), Y2[1]: np.sin(t)})) * np.cos(t)
                                     + (Z1t.subs({Y2[0]: np.cos(t), Y2[1]: np.sin(t)})) * np.sin(t)),
                     0, 2 * np.pi)[0]
check("S0c circle boundary integral vs scipy", abs(complex(ex) - num) < 1e-8 * max(1.0, abs(num)),
      f"exact={sp.nsimplify(ex)}")

ex = poly_square_int(Z0t, Z1t)
num = (scipy_int.quad(lambda u: float(Z0t.subs({Y2[0]: 1.0, Y2[1]: u})), -1, 1)[0]
       - scipy_int.quad(lambda u: float(Z0t.subs({Y2[0]: -1.0, Y2[1]: u})), -1, 1)[0]
       + scipy_int.quad(lambda t: float(Z1t.subs({Y2[0]: t, Y2[1]: 1.0})), -1, 1)[0]
       - scipy_int.quad(lambda t: float(Z1t.subs({Y2[0]: t, Y2[1]: -1.0})), -1, 1)[0])
check("S0d square boundary integral vs scipy", abs(complex(ex) - num) < 1e-8 * max(1.0, abs(num)),
      f"exact={sp.nsimplify(ex)}")

# S0e: compose_series vs direct substitution.  The "direct" side MUST use
# xreplace (single pass): .subs cascades and re-substitutes inside the inserted
# G-part (the 344 documented trap).  The test polynomial carries the constant
# 1/2 so that the sp.Integer(Rational) truncation trap fires if reintroduced.
Gtest_poly = [y0 + Rational(1, 2) * esym * y0 * y1, y1 - esym * y0 ** 2 + esym ** 2 * y0]
Gtest = [[y0, Rational(1, 2) * y0 * y1, sp.Integer(0)], [y1, -y0 ** 2, y0]]
ptest = y0 ** 2 * y1 + y0 - y1 ** 3 + Rational(1, 2)
direct = sp.series(ptest.xreplace({Y2[0]: Gtest_poly[0], Y2[1]: Gtest_poly[1]}),
                   esym, 0, 3).removeO()
vc = compose_series(ptest, Gtest, 3, Y2)
rec = sum(vc[k] * esym ** k for k in range(3))
check("S0e compose_series vs direct xreplace substitution (constant 1/2 retained)",
      sp.simplify(direct - rec) == 0)

# S0e-t: positive control -- the coercion trap fires: sp.Integer(Rational(1,2)) == 0
check("S0e-t tooth: sp.Integer(Rational(1,2)) truncates to 0 (guard rationale)",
      sp.Integer(Rational(1, 2)) == 0)

# S0e-u: positive control -- the .subs cascade trap fires on this test data
cascade = sp.series(ptest.subs({Y2[0]: Gtest_poly[0], Y2[1]: Gtest_poly[1]}), esym, 0, 3).removeO()
check("S0e-u tooth: .subs cascade differs from xreplace (trap is real)",
      sp.simplify(cascade - direct) != 0)

# S0f: ser_det vs direct determinant
Mtest = [[1 + esym * y0, esym * y1, sp.Integer(0)],
         [esym * y0 ** 2, 1 - esym * y0 * y1, esym ** 2],
         [sp.Integer(0), esym ** 2 * y1, 1 + esym * y0]]
Mser = [[[sp.Poly(Mtest[i][j], esym).coeff_monomial(esym ** k) for k in range(3)]
          for j in range(3)] for i in range(3)]
detser = ser_det(Mser, 3)
dirdet = sp.series(Mtest[0][0] * (Mtest[1][1] * Mtest[2][2] - Mtest[1][2] * Mtest[2][1])
                   - Mtest[0][1] * (Mtest[1][0] * Mtest[2][2] - Mtest[1][2] * Mtest[2][0])
                   + Mtest[0][2] * (Mtest[1][0] * Mtest[2][1] - Mtest[1][1] * Mtest[2][0]),
                   esym, 0, 3).removeO()
rec = sum(detser[k] * esym ** k for k in range(3))
check("S0f ser_det vs direct determinant", sp.simplify(dirdet - rec) == 0)

# S0g: ser_log1p / ser_sqrt_series / ser_recip / ser_exp vs direct
Jt = [1, y0, y0 ** 2 - y1, y0 * y1]
Lt = ser_log1p(Jt, 4)
lt = sp.series(sp.log(1 + y0 * esym + (y0 ** 2 - y1) * esym ** 2 + (y0 * y1) * esym ** 3),
               esym, 0, 4).removeO()
okL = all(sp.simplify(Lt[k] - lt.coeff(esym, k)) == 0 for k in range(4))
St = ser_sqrt_series([1, y0, y0 ** 2, y0], 4)
st = sp.series(sp.sqrt(1 + y0 * esym + y0 ** 2 * esym ** 2 + y0 * esym ** 3), esym, 0, 4).removeO()
okS = all(sp.simplify(St[k] - st.coeff(esym, k)) == 0 for k in range(4))
Rt = ser_recip(Jt, 4)
rt = sp.series(1 / (1 + y0 * esym + (y0 ** 2 - y1) * esym ** 2 + (y0 * y1) * esym ** 3),
               esym, 0, 4).removeO()
okR = all(sp.simplify(Rt[k] - rt.coeff(esym, k)) == 0 for k in range(4))
At = [0, y0, y0 ** 2 - y1, y0 * y1]
Et = ser_exp(At, 4)
et = sp.series(sp.exp(y0 * esym + (y0 ** 2 - y1) * esym ** 2 + (y0 * y1) * esym ** 3),
               esym, 0, 4).removeO()
okE = all(sp.simplify(Et[k] - et.coeff(esym, k)) == 0 for k in range(4))
check("S0g ser_log1p/ser_sqrt_series/ser_recip/ser_exp vs direct", okL and okS and okR and okE)


# ---------------------------------------------------------------- core recursions
def H_recursion(wit, K):
    """Graph-height recursion: solve sigma^s(z, Gamma_eps) = 0 order by order,
    Gamma_eps = sum_{k=1}^K eps^k H_k, sigma^s = y^s + sum_k eps^k s_k^s(y).
    H_n = -[eps^n] sum_{k=1}^n eps^k s_k^s(z, Gamma_{n-1}).  Returns H, H[0]=None."""
    ys, s = wit.ys, wit.s
    sl = wit.s_list(K)
    H = [None] + [None] * K
    for n in range(1, K + 1):
        gam = sum(H[j] * esym ** j for j in range(1, n))
        T = sp.Integer(0)
        for k in range(1, n + 1):
            T = T + esym ** k * expand(sl[k][s].subs({ys[s]: gam}))
        H[n] = expand(-sp.Poly(T, esym).coeff_monomial(esym ** n))
    return H


def u_recursion(wit, K):
    """All-orders inverse-map recursion by substitution:
    u_n = -s_n - sum_{k=1}^{n-1} [eps^{n-k}] s_k(G_eps^{(n-1)}),
    G_eps^{(n-1)} = y + sum_{j=1}^{n-1} eps^j u_j.  Composition via
    compose_series (truncated series arithmetic).  Returns u, u[0]=None."""
    ys, d = wit.ys, wit.d
    sl = wit.s_list(K)
    u = [None] * (K + 1)
    for n in range(1, K + 1):
        Gser = [[ys[mu]] + [u[j][mu] for j in range(1, n)] for mu in range(d)]
        un = [sp.Integer(0)] * d
        for k in range(1, n + 1):
            Nk = n - k + 1
            for mu in range(d):
                skG = compose_series(sl[k][mu], Gser, Nk, ys)
                un[mu] = expand(un[mu] + skG[n - k])
        u[n] = [expand(-a) for a in un]
    return u


def u_residual(wit, u, K):
    """Independent route: substitute G_eps = y + sum eps^j u_j (j <= K) into
    sigma_eps(G_eps) - y by single-pass xreplace and check the residual is
    O(eps^{K+1}).  Returns True/False."""
    ys, d = wit.ys, wit.d
    sl = wit.s_list(K)
    Gpoly = [ys[mu] + sum(esym ** j * u[j][mu] for j in range(1, K + 1)) for mu in range(d)]
    sub = {ys[al]: Gpoly[al] for al in range(d)}
    for mu in range(d):
        smu = Gpoly[mu]
        for n in range(1, K + 1):
            comp = expand(sl[n][mu].xreplace(sub))
            smu = expand(smu + esym ** n * comp)
        r = expand(smu - ys[mu])
        for k in range(1, K + 1):
            if expand(sp.Poly(r, esym).coeff_monomial(esym ** k)) != 0:
                return False
    return True


def V_recursion(wit, sl, M):
    """344 transport recursion (1-based sl: sl[n] = s_n):
    V_m = (m+1) s_{m+1} - sum_{k=1}^m J(s_k) V_{m-k},  m = 0..M."""
    ys, d = wit.ys, wit.d
    Vs = []
    for m in range(M + 1):
        Vm = [expand((m + 1) * sl[m + 1][mu]) for mu in range(d)]
        for k in range(1, m + 1):
            Jk = jac(sl[k], ys, d)
            Vk = Vs[m - k]
            Vm = [expand(Vm[mu] - sum(Jk[mu, al] * Vk[al] for al in range(d))) for mu in range(d)]
        Vs.append(Vm)
    return Vs


def V_composition_check(wit, u, V, K):
    """V-composition route: n u_n = -[eps^{n-1}] V_eps(G_eps).
    Returns list of residuals (all zero iff the route holds)."""
    ys, d = wit.ys, wit.d
    Gser = [[ys[mu]] + [u[j][mu] for j in range(1, K + 1)] for mu in range(d)]
    coeffs = [[sp.Integer(0)] * d for _ in range(K)]
    for p in range(0, K):
        for mu in range(d):
            VpG = compose_series(V[p][mu], Gser, K, ys)
            for n in range(p, K):
                coeffs[n][mu] = expand(coeffs[n][mu] + VpG[n - p])
    res = []
    for n in range(1, K + 1):
        res.append([expand(n * u[n][mu] + coeffs[n - 1][mu]) for mu in range(d)])
    return res


def Z_recursion(wit, K, f):
    """344 boundary recursion for a fixed (eps-independent) test function f:
    Z_1 = -f V_eps;  Z_{k+1} = d_eps Z_k - (div Z_k) V_eps, with d_eps the
    literal partial derivative ([eps^j] d_eps G = (j+1) G_{j+1}).
    Truncation (344 L3977-3987): with V_0..V_{K-1} (equivalently s_1..s_K),
    Z_k has length K+1-k, and the only coefficient the extraction
    [eps^k] I = (1/k!) oint Z_k(0).n uses is determined for k = 1..K.
    Returns Zs with Zs[j] = Z_{j+1} (length K-j), and Vs = V_0..V_{K-1}."""
    ys, d = wit.ys, wit.d
    sl = wit.s_list(K)
    Vs = V_recursion(wit, sl, K - 1)

    def step(Zk):
        L = len(Zk)
        out = []
        for j in range(L - 1):
            a = [(j + 1) * Zk[j + 1][mu] for mu in range(d)]
            b = [sp.Integer(0)] * d
            for p in range(j + 1):
                q = j - p
                dz = sum(diff(Zk[p][al], ys[al]) for al in range(d))
                b = [expand(b[mu] + dz * Vs[q][mu]) for mu in range(d)]
            out.append([expand(a[mu] - b[mu]) for mu in range(d)])
        return out

    Z1 = [[-expand(f * Vs[k][mu]) for mu in range(d)] for k in range(K)]
    Zs = [Z1]
    for k in range(1, K):
        Zs.append(step(Zs[-1]))
    return Zs, Vs


# ---------------------------------------------------------------- section A
print("-" * 78)
print("A  SYMBOL ANCHORS  (344 closed form vs corpus records vs direct conjugation)")
print("-" * 78)

for wit in (W2C, W2Q, W3, W4):
    ok = all(expand(ad(wit.ys[mu], wit.G, wit.theta, NMAX, wit.ys) - I * wit.w[mu]) == 0
             for mu in range(wit.d))
    check(f"A1[{wit.tag}]  [y^mu,G]_* = i (theta_0 dG)^mu exact (corpus L3713)", ok)

    sl = wit.s_list(2)
    check(f"A2[{wit.tag}]  s_1 = theta_0 b = v_1 (corpus first-order symbol)",
          all(expand(sl[1][mu] - wit.v1[mu]) == 0 for mu in range(wit.d)))

    # 340 record: h^mu = i theta_0^{mu alpha}[A_alpha, G]_* - (i/2)[w^mu, G]_*
    hf = []
    for mu in range(wit.d):
        t1 = I * sum(wit.theta[mu][al] * ad(wit.A[al], wit.G, wit.theta, NMAX, wit.ys)
                     for al in range(wit.d))
        t2 = Rational(-1, 2) * I * ad(wit.w[mu], wit.G, wit.theta, NMAX, wit.ys)
        hf.append(expand(t1 + t2))
    check(f"A3[{wit.tag}]  s_2 = h = i theta_0[A,G]_* - (i/2)[w,G]_* (corpus L3716)",
          all(expand(sl[2][mu] - hf[mu]) == 0 for mu in range(wit.d)))


def star_conjugation_sigma(wit, N):
    """Independent route: sigma_eps = E^{-1} * X * E computed directly as a
    star series to eps^N, with E = exp_*(i eps G), X^mu = y^mu + eps (theta_0 A)^mu.
    Returns the eps-coefficients of sigma^mu - y^mu for n = 1..N."""
    ys, d, theta, G = wit.ys, wit.d, wit.theta, wit.G
    Gs = [G]
    for k in range(2, N + 1):
        Gs.append(moyal(Gs[-1], G, theta, NMAX, ys))
    E = [sp.Integer(1)]
    for k in range(1, N + 1):
        E.append(expand(I ** k / factorial(k) * Gs[k - 1]))
    Einv = [sp.Integer(1)]
    for k in range(1, N + 1):
        acc = -E[k]
        for j in range(1, k):
            # defining relation Einv*E = 1:  Einv_k = -E_k - sum_{j<k} Einv_j*E_{k-j}
            acc = expand(acc - moyal(Einv[j], E[k - j], theta, NMAX, ys))
        Einv.append(expand(acc))
    X = [[wit.ys[mu] if n == 0 else (wit.T[mu] if n == 1 else sp.Integer(0))
          for n in range(N + 1)] for mu in range(d)]
    out = []
    for mu in range(d):
        P = [sp.Integer(0)] * (N + 1)
        for n in range(N + 1):
            acc = sp.Integer(0)
            for j in range(n + 1):
                acc = expand(acc + moyal(Einv[j], X[mu][n - j], theta, NMAX, ys))
            P[n] = acc
        sig = [sp.Integer(0)] * (N + 1)
        for n in range(N + 1):
            acc = sp.Integer(0)
            for j in range(n + 1):
                acc = expand(acc + moyal(P[j], E[n - j], theta, NMAX, ys))
            sig[n] = acc
        out.append([expand(sig[n] - (wit.ys[mu] if n == 0 else sp.Integer(0)))
                    for n in range(1, N + 1)])
    return out


for wit, N in ((W2C, 3), (W2Q, 3)):
    sl = wit.s_list(N)
    sig = star_conjugation_sigma(wit, N)
    ok = all(expand(sig[mu][n - 1] - sl[n][mu]) == 0 for mu in range(wit.d) for n in range(1, N + 1))
    check(f"A4[{wit.tag}]  sigma = E^-1 * X * E direct conjugation: s_1..s_{N} "
          f"independent of the symbol formula", ok)

# ---------------------------------------------------------------- section B
print("-" * 78)
print("B  GRAPH-HEIGHT RECURSION  sigma^s(z, Gamma_eps) = 0")
print("-" * 78)

for wit, K in ((W2C, 3), (W2Q, 3), (W3, 2), (W4, 2), (SYN, 3)):
    H = H_recursion(wit, K)
    sl = wit.s_list(2)
    g = sl[1][wit.s]
    h = sl[2][wit.s]
    Pi = {wit.ys[wit.s]: sp.Integer(0)}
    H1_corpus = expand(-g.subs(Pi))
    H2_corpus = expand((g * diff(g, wit.ys[wit.s]) - h).subs(Pi))
    ok12 = expand(H[1] - H1_corpus) == 0 and expand(H[2] - H2_corpus) == 0
    check(f"B1[{wit.tag}]  H_1 = -g|_Pi, H_2 = (g d_s g - h^s)|_Pi (corpus L3742)", ok12,
          f"H1={H[1]}, H2={H[2]}")

for wit, K in ((W2C, 3), (W2Q, 3), (W3, 2), (W4, 2), (SYN, 3)):
    H = H_recursion(wit, K)
    check(f"B3[{wit.tag}]  H_{K} nonzero (new every-order data)", H[K] != 0, f"H_{K}={H[K]}")

# B4 tooth: the naive formula H_2 = -h^s|_Pi (no reparametrisation) differs from
# the true H_2 exactly by -g d_s g|_Pi; fires wherever g d_s g|_Pi != 0.
tooth_fired = False
for wit in (W2C, W2Q, W3, W4, SYN):
    H = H_recursion(wit, 2)
    sl = wit.s_list(2)
    g = sl[1][wit.s]
    h = sl[2][wit.s]
    Pi = {wit.ys[wit.s]: sp.Integer(0)}
    naive = expand(-h.subs(Pi))
    diffv = expand(naive - H[2])
    expect = expand(-(g * diff(g, wit.ys[wit.s])).subs(Pi))
    if expand(diffv - expect) != 0:
        check(f"B4t[{wit.tag}]  tooth identity naive - H_2 = -g d_s g|_Pi", False)
    if diffv != 0:
        tooth_fired = True
check("B4t  tooth fires: naive H_2 = -h^s|_Pi differs from the recursion "
      "(reparametrisation term g d_s g|_Pi is nonzero somewhere)", tooth_fired)

# B2: numerical oracle, two scales, plus the symbolic first-undetermined order.
#   (a) coarse pair eps = 0.08, 0.04: the true root t* of the truncated symbol
#       exists near Gamma_3 and |t* - Gamma_3| = O(eps^4) (ratio ~ 16).
#   (b) fine pair eps = 0.01, 0.005: the sharp first-order residual
#       (t* - Gamma_3) d_t sigma|_Gamma3 + eps^4 rho_4 = O(eps^5) (ratio ~ 32).
#       At the coarse eps the eps^6 term is NOT yet negligible (the s_3, s_4
#       coefficients are large at the test point: observed coarse sharp ratio
#       ~ 8), so the O(eps^5) identity is tested only at fine eps.
#   (c) symbolic: sigma_eps(Gamma_K) = 0 mod eps^K with nonzero [eps^{K+1}]
#       coefficient rho_{K+1}: the recursion error is first-order determined.

for wit in (W2C, W2Q):
    K = 3
    sl = wit.s_list(K)
    H = H_recursion(wit, K)
    ys, s = wit.ys, wit.s
    zsym = ys[0]
    y0v = Rational(2, 5)

    def sigma_trunc(t, ev):
        val = t
        for k in range(1, K + 1):
            val += ev ** k * float(sl[k][s].subs({zsym: float(y0v), ys[s]: t}))
        return val

    gam3 = sum(H[k] * esym ** k for k in range(1, K + 1))
    sigK = gam3
    for k in range(1, K + 1):
        sigK = expand(sigK + esym ** k * sl[k][s].subs({ys[s]: gam3}))
    polyK = sp.Poly(expand(sigK), esym)
    rhoK = polyK.coeff_monomial(esym ** (K + 1))

    ok_sym = (all(expand(polyK.coeff_monomial(esym ** n)) == 0 for n in range(0, K + 1))
              and rhoK != 0)
    check(f"B2s[{wit.tag}]  sigma_eps(Gamma_K) = 0 mod eps^{K} and [eps^{K+1}] = rho_4 "
          f"nonzero (first undetermined order)", ok_sym, f"rho_4={rhoK}")

    Hvals = [float(H[k].subs({zsym: float(y0v)})) for k in range(1, K + 1)]
    rho4v = float(rhoK.subs({zsym: float(y0v)}))

    def root_and_sharp(ev):
        Gser_v = sum(Hvals[k - 1] * ev ** k for k in range(1, K + 1))
        ts = [Gser_v + i * 0.002 - 0.06 for i in range(61)]
        roots = []
        prev = sigma_trunc(ts[0], ev)
        for a, b in zip(ts[:-1], ts[1:]):
            cur = sigma_trunc(b, ev)
            if prev == 0 or prev * cur < 0:
                lo, hi = a, b
                for _ in range(80):
                    mid = (lo + hi) / 2
                    if sigma_trunc(lo, ev) * sigma_trunc(mid, ev) <= 0:
                        hi = mid
                    else:
                        lo = mid
                roots.append((lo + hi) / 2)
            prev = cur
        if not roots:
            return None
        tstar = min(roots, key=lambda r: abs(r - Gser_v))
        d_t = tstar - Gser_v
        h = 1e-6
        ds = (sigma_trunc(Gser_v + h, ev) - sigma_trunc(Gser_v - h, ev)) / (2 * h)
        return abs(d_t), abs(d_t * ds + ev ** (K + 1) * rho4v)

    coarse = {ev: root_and_sharp(ev) for ev in (0.08, 0.04)}
    ok_a = (all(v is not None for v in coarse.values())
            and coarse[0.04][0] < 1e-3
            and 8 < coarse[0.08][0] / coarse[0.04][0] < 32)
    ratio_a = coarse[0.08][0] / coarse[0.04][0] if ok_a else float("nan")
    check(f"B2a[{wit.tag}]  oracle: true root of the truncated symbol exists near "
          f"Gamma_3 with |t*-Gamma_3| = O(eps^4) (ratio {ratio_a:.1f} ~ 16)", ok_a,
          f"diff(0.08)={coarse[0.08][0]:.2e} diff(0.04)={coarse[0.04][0]:.2e}")

    fine = {ev: root_and_sharp(ev) for ev in (0.01, 0.005)}
    ok_b = (all(v is not None for v in fine.values())
            and fine[0.01][1] < 1e4 * 0.01 ** 5
            and fine[0.005][1] < 1e4 * 0.005 ** 5
            and 20 < fine[0.01][1] / fine[0.005][1] < 60)
    ratio_b = fine[0.01][1] / fine[0.005][1] if ok_b else float("nan")
    check(f"B2b[{wit.tag}]  sharp residual (t*-Gamma_3) d_t sigma|_Gamma3 + eps^4 rho_4 "
          f"= O(eps^5) at fine eps (ratio {ratio_b:.1f} ~ 32)", ok_b,
          f"sharp(0.01)={fine[0.01][1]:.2e} sharp(0.005)={fine[0.005][1]:.2e}")

# ---------------------------------------------------------------- section C
print("-" * 78)
print("C  INVERSE-MAP RECURSION  sigma_eps(G_eps) = z, two routes")
print("-" * 78)

for wit, K in ((W2C, 3), (W2Q, 3), (W3, 2), (W4, 2), (SYN, 3)):
    u = u_recursion(wit, K)
    sl = wit.s_list(2)
    v1 = sl[1]
    ok1 = all(expand(u[1][mu] + v1[mu]) == 0 for mu in range(wit.d))
    conv = [expand(sum(v1[al] * diff(v1[mu], wit.ys[al]) for al in range(wit.d)) - sl[2][mu])
            for mu in range(wit.d)]
    ok2 = all(expand(u[2][mu] - conv[mu]) == 0 for mu in range(wit.d))
    check(f"C1[{wit.tag}]  u_1 = -v_1, u_2 = (v_1.grad)v_1 - s_2 (corpus 342 L3853-3858)",
          ok1 and ok2)

for wit, K in ((W2C, 3), (W2Q, 3), (W3, 2), (W4, 2), (SYN, 3)):
    u = u_recursion(wit, K)
    check(f"C2[{wit.tag}]  substitution residual sigma_eps(G_eps) - z = O(eps^{K+1}) "
          f"(independent xreplace route)", u_residual(wit, u, K))

for wit, K in ((W2C, 3), (W2Q, 3), (W3, 2), (W4, 2), (SYN, 3)):
    u = u_recursion(wit, K)
    sl = wit.s_list(K)
    V = V_recursion(wit, sl, K - 1)
    res = V_composition_check(wit, u, V, K)
    ok = all(expand(x) == 0 for row in res for x in row)
    check(f"C3[{wit.tag}]  V-composition route: n u_n = -[eps^(n-1)] V_eps(G_eps), "
          f"n = 1..{K}", ok)

# C3 explicit low orders (Taylor form of the composition route), W2C, K=3
u = u_recursion(W2C, 3)
sl = W2C.s_list(3)
V = V_recursion(W2C, sl, 2)
r2 = [expand(2 * u[2][mu] + V[1][mu] + sum(jac(V[0], Y2, 2)[mu, al] * u[1][al] for al in range(2)))
      for mu in range(2)]
check("C3x[2D-C]  explicit n=2: 2u_2 = -V_1 - J(V_0)u_1", all(x == 0 for x in r2))
r3 = []
for mu in range(2):
    hv = sp.Integer(0)
    for i in range(2):
        for j in range(2):
            hv = hv + u[1][i] * u[1][j] * diff(V[0][mu], Y2[i], Y2[j])
    term = (-V[2][mu] - sum(jac(V[1], Y2, 2)[mu, al] * u[1][al] for al in range(2))
            - Rational(1, 2) * hv - sum(jac(V[0], Y2, 2)[mu, al] * u[2][al] for al in range(2)))
    r3.append(expand(3 * u[3][mu] - term))
check("C3x[2D-C]  explicit n=3: 3u_3 = -V_2 - J(V_1)u_1 - (1/2)Hess(V_0)(u_1,u_1) - J(V_0)u_2",
      all(x == 0 for x in r3))

# C4 tooth: flipping the sign of s_2 in u_2 changes it (corpus sign is pinned)
u = u_recursion(W2C, 2)
sl = W2C.s_list(2)
conv = [expand(sum(sl[1][al] * diff(sl[1][mu], Y2[al]) for al in range(2)) + sl[2][mu])
        for mu in range(2)]
check("C4t[2D-C]  tooth: u_2 with +s_2 differs from the recursion by 2 s_2",
      all(expand(conv[mu] - u[2][mu] - 2 * sl[2][mu]) == 0 for mu in range(2))
      and any(sl[2][mu] != 0 for mu in range(2)))


# ---------------------------------------------------------------- section D
print("-" * 78)
print("D  H-u REPARAMETRICISATION  (same dressed slice, two parameters)")
print("-" * 78)

for wit, K in ((W2C, 3), (W2Q, 3), (W3, 2), (W4, 2), (SYN, 3)):
    H = H_recursion(wit, K)
    u = u_recursion(wit, K)
    ys, s, d = wit.ys, wit.s, wit.d
    Pi = {ys[s]: sp.Integer(0)}
    ok1 = expand(H[1] - u[1][s].subs(Pi)) == 0
    corr = sp.Integer(0)
    for al in range(d):
        if al == s:
            continue
        corr = expand(corr + diff(u[1][s], ys[al]).subs(Pi) * u[1][al].subs(Pi) * (-1))
    # H_2 = u_2^s|_Pi + sum_{al != s} (d_al u_1^s)|_Pi * (-u_1^al|_Pi)
    #     = u_2^s|_Pi + sum_{al != s} (d_al u_1^s)|_Pi * v_1^al|_Pi
    # (the s-slot of the argument is pinned to 0, so al runs over != s only)
    H2u = expand(u[2][s].subs(Pi) + corr)
    ok2 = expand(H[2] - H2u) == 0
    check(f"D1[{wit.tag}]  H_1 = u_1^s|_Pi; H_2 = u_2^s|_Pi - sum_(al!=s)(d_al u_1^s)|_Pi v_1^al|_Pi",
          ok1 and ok2)

# D2: all-orders composition identity (chart equivalence of the dressed slice).
#   The graph point p(z) = (z, Gamma_eps(z)) lies in {sigma^s = 0}; pushing it
#   forward, q(z) = sigma_eps(p(z)) = (zeta(z), 0) with
#   zeta^al = y^al + sum_{k<=K} eps^k s_k^al(y, Gamma_eps(y))  (al != s),
#   and G_eps o sigma_eps = id gives Gamma_eps(z) = u_eps^s(zeta(z), 0), i.e.
#   coefficient-wise   H_n = sum_{m=1}^{n} [eps^{n-m}] u_m^s(zeta(z), 0).
#   Order 1: H_1 = u_1^s|_Pi.  Order 2: the D1 reparametrisation formula.
for wit, K in ((W2C, 3), (W2Q, 3), (W3, 2), (W4, 2), (SYN, 3)):
    H = H_recursion(wit, K)
    u = u_recursion(wit, K)
    sl = wit.s_list(K)
    ys, s, d = wit.ys, wit.s, wit.d
    gam = sum(H[n] * esym ** n for n in range(1, K + 1))
    Gser_z = []
    for al in range(d):
        if al == s:
            Gser_z.append([sp.Integer(0)] * (K + 1))
        else:
            dev = [sp.Integer(0)] * (K + 1)
            for n in range(1, K + 1):
                acc = sp.Integer(0)
                for k in range(1, n + 1):
                    skz = sl[k][al].subs({ys[s]: gam})
                    acc = expand(acc + sp.Poly(skz, esym).coeff_monomial(esym ** (n - k)))
                dev[n] = acc
            Gser_z.append([ys[al]] + dev[1:])
    ok = True
    for n in range(1, K + 1):
        rhs = sp.Integer(0)
        for m in range(1, n + 1):
            rhs = expand(rhs + compose_series(u[m][s], Gser_z, K + 1, ys)[n - m])
        if expand(H[n] - rhs) != 0:
            ok = False
    check(f"D2[{wit.tag}]  composition identity H_n = sum_(m<=n) [eps^(n-m)] u_m^s(zeta,0) "
          f"(Gamma_eps = u_eps^s(zeta,0)), n = 1..{K}", ok)

# D3 tooth: contracting over ALL al (including s) adds (d_s u_1^s)|_Pi v_1^s|_Pi
# and differs from the true H_2 wherever that product is nonzero.
tooth_fired = False
for wit in (W2C, W2Q, SYN):
    H = H_recursion(wit, 2)
    u = u_recursion(wit, 2)
    ys, s, d = wit.ys, wit.s, wit.d
    Pi = {ys[s]: sp.Integer(0)}
    corr_all = sp.Integer(0)
    for al in range(d):
        corr_all = expand(corr_all - diff(u[1][s], ys[al]).subs(Pi) * u[1][al].subs(Pi))
    H2_wrong = expand(u[2][s].subs(Pi) + corr_all)
    extra = expand(H2_wrong - H[2])
    expect = expand(-diff(u[1][s], ys[s]).subs(Pi) * u[1][s].subs(Pi))
    if expand(extra - expect) != 0:
        check(f"D3t[{wit.tag}]  tooth identity extra = -(d_s u_1^s)|_Pi v_1^s|_Pi", False)
    if extra != 0:
        tooth_fired = True
check("D3t  tooth fires: all-alpha contraction (s-slot NOT pinned) differs from H_2",
      tooth_fired)


# ---------------------------------------------------------------- section E
print("-" * 78)
print("E  INDUCED ONE-PARTICLE DENSITY  rho_eps = sqrt(1 + |grad Gamma_eps|^2)")
print("-" * 78)

for wit, K in ((W2C, 3), (W2Q, 3), (W3, 2), (W4, 2), (SYN, 3)):
    H = H_recursion(wit, K)
    ys, s, d = wit.ys, wit.s, wit.d
    N = K + 1
    U = [sp.Integer(0)] * N
    for al in range(d):
        if al == s:
            continue
        dser = [sp.Integer(0)] + [diff(H[k], ys[al]) for k in range(1, K + 1)]
        prod = _ser_mul(dser, dser, N)
        U = [expand(U[k] + prod[k]) for k in range(N)]
    A = [sp.Integer(1)] + U[1:]
    rho_ser = ser_sqrt_series(A, N)
    u_poly = sum(U[k] * esym ** k for k in range(1, N))
    rho_direct = sp.series(sp.sqrt(1 + u_poly), esym, 0, N).removeO()
    ok = all(sp.simplify(rho_ser[k] - rho_direct.coeff(esym, k)) == 0 for k in range(N))
    # manual low orders
    ok2 = rho_ser[0] == 1 and expand(rho_ser[1]) == 0
    if K >= 2:
        ok2 = ok2 and expand(rho_ser[2] - Rational(1, 2) * U[2]) == 0
    if K >= 3:
        ok2 = ok2 and expand(rho_ser[3] - sum(diff(H[1], ys[al]) * diff(H[2], ys[al])
                                              for al in range(d) if al != s)) == 0
    check(f"E1[{wit.tag}]  rho_eps expansion: rho_0 = 1, rho_1 = 0, rho_2 = (1/2)|grad H_1|^2, "
          f"rho_3 = grad H_1 . grad H_2 (vs direct sqrt series)", ok and ok2)
    ok2t = expand(rho_ser[1]) == 0
    if H[1] != 0:
        ok2t = ok2t and rho_ser[2] != 0
    else:
        ok2t = ok2t and expand(rho_ser[2]) == 0
    h1lab = "nonzero" if H[1] != 0 else "vanishes identically, so rho_2 = 0 is forced"
    check(f"E2t[{wit.tag}]  tooth: rho_1 = 0 structurally; rho_2 = (1/2)|grad H_1|^2 "
          f"nonzero here (H_1 {h1lab})", ok2t)


# ---------------------------------------------------------------- section F
print("-" * 78)
print("F  INVERSE-MAP JACOBIAN  J_eps = det grad G_eps")
print("-" * 78)


def jacobian_series(wit, u, K):
    """J_eps = det grad G_eps, grad G_eps^mu_al = delta + sum_k eps^k d_al u_k^mu;
    ser_det (Leibniz) route.  Returns the eps-series of length K+1."""
    ys, d = wit.ys, wit.d
    Mser = [[[(sp.Integer(1) if (k == 0 and mu == al) else sp.Integer(0))
             + (diff(u[k][mu], ys[al]) if k >= 1 else sp.Integer(0))
             for k in range(K + 1)] for al in range(d)] for mu in range(d)]
    return ser_det(Mser, K + 1)


def _mat_mul_series(A, B, N):
    """matrix product of d x d matrices of eps-series, mod eps^N."""
    d = len(A)
    C = [[[sp.Integer(0)] * N for _ in range(d)] for _ in range(d)]
    for i in range(d):
        for j in range(d):
            for k in range(d):
                for p in range(N):
                    ap = A[i][k][p]
                    if ap == 0:
                        continue
                    for q in range(N - p):
                        C[i][j][p + q] = expand(C[i][j][p + q] + ap * B[k][j][q])
    return C


for wit, K in ((W2C, 3), (W2Q, 3), (W3, 2), (W4, 2), (SYN, 3)):
    u = u_recursion(wit, K)
    Jser = jacobian_series(wit, u, K)
    sl = wit.s_list(1)
    v1 = sl[1]
    divv1 = expand(sum(diff(v1[al], wit.ys[al]) for al in range(wit.d)))
    check(f"F1[{wit.tag}]  J_1 = -div v_1 (corpus L3907: J_eps = 1 - eps div v_1 + ...)",
          expand(Jser[1] + divv1) == 0, f"J_1={Jser[1]}")

    # F2: second route, J = exp(tr log(id + N)), N = grad G_eps - id
    d = wit.d
    Mser = [[[(sp.Integer(1) if (k == 0 and mu == al) else sp.Integer(0))
             + (diff(u[k][mu], wit.ys[al]) if k >= 1 else sp.Integer(0))
             for k in range(K + 1)] for al in range(d)] for mu in range(d)]
    Nser = [[[sp.Integer(0) if k == 0 else Mser[mu][al][k]
              for k in range(K + 1)] for al in range(d)] for mu in range(d)]
    # identity SERIES: Id[i][j] = [delta_ij, 0, 0, ...]  (the variant
    # "[delta repeated in every coefficient]" is a constant series, not the
    # identity for eps-series products -- the F2 two-route check is what pins it)
    Id = [[[sp.Integer(1) if (i == j and k == 0) else sp.Integer(0)
            for k in range(K + 1)] for j in range(d)] for i in range(d)]
    P = Id
    trN = []
    for m in range(1, K + 1):
        P = _mat_mul_series(P, Nser, K + 1)
        trN.append([expand(sum(P[mu][mu][k] for mu in range(d))) for k in range(K + 1)])
    Ld = [sp.Integer(0)] + [expand(sum((-1) ** (m + 1) / m * trN[m - 1][k]
                                       for m in range(1, k + 1)))
                            for k in range(1, K + 1)]
    J2 = ser_exp(Ld, K + 1)
    ok = all(sp.simplify(Jser[k] - J2[k]) == 0 for k in range(K + 1))
    check(f"F2[{wit.tag}]  J_eps two routes: ser_det vs exp(tr log(id+N)), k = 0..{K}", ok)

# F3 teeth: (a) the corpus sign of j_1 is pinned (+div v_1 differs);
# (b) the off-diagonal determinant terms are real (diagonal-only product differs).
tooth_sign = False
tooth_diag = False
for wit, K in ((W2C, 2), (W2Q, 2), (SYN, 2)):
    u = u_recursion(wit, K)
    Jser = jacobian_series(wit, u, K)
    sl = wit.s_list(1)
    v1 = sl[1]
    divv1 = expand(sum(diff(v1[al], wit.ys[al]) for al in range(wit.d)))
    if expand(Jser[1] - divv1) != 0:
        tooth_sign = True
    d = wit.d
    # diagonal-only product of the diagonal entry series
    dg = [[sp.Integer(1) if k == 0 else diff(u[k][mu], wit.ys[mu])
           for k in range(K + 1)] for mu in range(d)]
    dser = dg[0]
    for mu in range(1, d):
        dser = _ser_mul(dser, dg[mu], K + 1)
    if any(expand(dser[k] - Jser[k]) != 0 for k in range(1, K + 1)):
        tooth_diag = True
check("F3t teeth: J_1 = -div v_1 sign pinned (+div v_1 differs) AND diagonal-only "
      "product differs from det (off-diagonal terms real)", tooth_sign and tooth_diag)


# ---------------------------------------------------------------- section G
print("-" * 78)
print("G  DRESSED FLUX, div X_eps = 0, DENSITY-WEIGHTED ADJOINT BULK TERMS")
print("-" * 78)


def flux_series(wit, sl, K):
    """X_eps^{mu beta} = theta_0^{alpha beta} d_alpha sigma^mu,
    sigma^mu = y^mu + sum_{n>=1} eps^n s_n^mu.  Returns Xs[mu][beta] =
    eps-series of length K+1 (Xs[mu][beta][0] = theta_0^{mu beta})."""
    ys, d, theta = wit.ys, wit.d, wit.theta
    Xs = [[[sp.Integer(0)] * (K + 1) for _ in range(d)] for _ in range(d)]
    for mu in range(d):
        for beta in range(d):
            Xs[mu][beta][0] = theta[mu][beta]
            for n in range(1, K + 1):
                Xs[mu][beta][n] = expand(sum(theta[al][beta] * diff(sl[n][mu], ys[al])
                                             for al in range(d)))
    return Xs


def h_formula(wit):
    """corpus L3716: h^mu = i theta_0^{mu alpha}[A_alpha, G]_* - (i/2)[w^mu, G]_*."""
    hf = []
    for mu in range(wit.d):
        t1 = I * sum(wit.theta[mu][al] * ad(wit.A[al], wit.G, wit.theta, NMAX, wit.ys)
                     for al in range(wit.d))
        t2 = Rational(-1, 2) * I * ad(wit.w[mu], wit.G, wit.theta, NMAX, wit.ys)
        hf.append(expand(t1 + t2))
    return hf


# G1 / G2 / G4a: the star-data witnesses (SYN has no A, G; it gets a data check below)
for wit, K in ((W2C, 3), (W2Q, 3), (W3, 2), (W4, 2)):
    sl = wit.s_list(K)
    Xs = flux_series(wit, sl, K)
    d = wit.d
    nvects = [[1] + [0] * (d - 1), [0] * (d - 1) + [1]]
    hf = h_formula(wit)
    ok = True
    for nvec in nvects:
        for mu in range(d):
            c0 = expand(sum(Xs[mu][beta][0] * nvec[beta] for beta in range(d)))
            cor0 = expand(sum(wit.theta[mu][beta] * nvec[beta] for beta in range(d)))
            c1 = expand(sum(Xs[mu][beta][1] * nvec[beta] for beta in range(d)))
            cor1 = expand(sum(wit.theta[al][beta] * diff(wit.v1[mu], wit.ys[al]) * nvec[beta]
                              for al in range(d) for beta in range(d)))
            c2 = expand(sum(Xs[mu][beta][2] * nvec[beta] for beta in range(d)))
            cor2 = expand(sum(wit.theta[al][beta] * diff(hf[mu], wit.ys[al]) * nvec[beta]
                              for al in range(d) for beta in range(d)))
            if expand(c0 - cor0) != 0 or expand(c1 - cor1) != 0 or expand(c2 - cor2) != 0:
                ok = False
    check(f"G1[{wit.tag}]  boundary flux X_eps^mu.n reproduces the 343 corpus expansion "
          f"theta_0^mubeta n_beta + eps theta_0^ab(d_a v_1^mu)n_b + eps^2 ...(d_a h^mu)n_b "
          f"(two constant n-vectors; witness v_1, h from the star data, not from s_1, s_2)", ok)

    ok2 = True
    for mu in range(d):
        for n in range(0, K + 1):
            dv = expand(sum(diff(Xs[mu][beta][n], wit.ys[beta]) for beta in range(d)))
            if dv != 0:
                ok2 = False
    check(f"G2[{wit.tag}]  div X_eps^mu = theta_0^ab d_a d_b sigma^mu = 0 coefficient-wise, "
          f"n = 0..{K} (antisymmetric theta against the symmetric Hessian; structural 343 "
          f"record L3894 confirmed on this data)", ok2)

    Fcontr = sp.Integer(0)
    for mu in range(d):
        for al in range(d):
            Fcontr = expand(Fcontr + wit.theta[mu][al]
                            * (diff(wit.A[al], wit.ys[mu]) - diff(wit.A[mu], wit.ys[al])))
    divv1 = expand(sum(diff(wit.v1[al], wit.ys[al]) for al in range(d)))
    check(f"G4a[{wit.tag}]  div v_1 = (1/2) theta_0 F, F = dA (corpus L3657, L3908)",
          expand(divv1 - Rational(1, 2) * Fcontr) == 0,
          f"div v_1={divv1}, (1/2)theta_0F={sp.nsimplify(Rational(1, 2) * Fcontr)}")

# SYN: no star data; check the flux n=3 coefficient is nonzero new data
slS = SYN.s_list(3)
XsS = flux_series(SYN, slS, 3)
anyS = any(XsS[mu][beta][3] != 0 for mu in range(2) for beta in range(2))
check("G1[SYN]  flux n=3 coefficient theta_0^ab(d_a s_3^mu) nonzero (new every-order data; "
      "SYN has no star data to cross-check against)", anyS)

# G3 / G4b / G6: all five witnesses (need only s-data, H, J, rho_graph)
tooth_nonzero = False
for wit, K in ((W2C, 3), (W2Q, 3), (W3, 2), (W4, 2), (SYN, 3)):
    u = u_recursion(wit, K)
    Jser = jacobian_series(wit, u, K)
    sl = wit.s_list(K)
    Xs = flux_series(wit, sl, K)
    d = wit.d
    H = H_recursion(wit, K)
    ys, s = wit.ys, wit.s
    N = K + 1
    U = [sp.Integer(0)] * N
    for al in range(d):
        if al == s:
            continue
        dser = [sp.Integer(0)] + [diff(H[k], ys[al]) for k in range(1, K + 1)]
        prod = _ser_mul(dser, dser, N)
        U = [expand(U[k] + prod[k]) for k in range(N)]
    rho_ser = ser_sqrt_series([sp.Integer(1)] + U[1:], N)

    def bulk_series(logrho):
        """B^mu_n = -i sum_beta sum_{p+q=n} X^{mu beta}_p d_beta logrho_q."""
        out = [[sp.Integer(0)] * d for _ in range(N)]
        for beta in range(d):
            dl = [expand(diff(logrho[q], ys[beta])) for q in range(N)]
            for mu in range(d):
                for p in range(N):
                    if Xs[mu][beta][p] == 0:
                        continue
                    for q in range(N - p):
                        out[p + q][mu] = expand(out[p + q][mu]
                                                + (-I) * Xs[mu][beta][p] * dl[q])
        return out

    logJ = ser_log1p(Jser, N)
    BJ = bulk_series(logJ)
    v1 = sl[1]
    divv1 = expand(sum(diff(v1[al], ys[al]) for al in range(d)))
    corB1 = [expand(I * sum(wit.theta[mu][beta] * diff(divv1, ys[beta])
                            for beta in range(d))) for mu in range(d)]
    j1, j2 = Jser[1], Jser[2]
    corB2 = [expand(-I * sum(wit.theta[mu][beta] * diff(j2, ys[beta]) for beta in range(d))
                    + Rational(1, 2) * I * sum(wit.theta[mu][beta] * diff(j1 ** 2, ys[beta])
                                               for beta in range(d))
                    - I * sum(wit.theta[al][beta] * diff(v1[mu], ys[al]) * diff(j1, ys[beta])
                              for al in range(d) for beta in range(d)))
             for mu in range(d)]
    okJ = all(sp.simplify(BJ[1][mu] - corB1[mu]) == 0 for mu in range(d)) and \
        all(sp.simplify(BJ[2][mu] - corB2[mu]) == 0 for mu in range(d))
    check(f"G4b-J[{wit.tag}]  bulk vs J_eps: B_1 = i theta_0^mubeta d_beta(div v_1) "
          f"(corpus L3908) and B_2 explicit from j_1, j_2", okJ)

    logr = ser_log1p(rho_ser, N)
    BG = bulk_series(logr)
    rho2 = expand(Rational(1, 2) * sum(diff(H[1], ys[al]) ** 2 for al in range(d) if al != s))
    corG2 = [expand(-I * sum(wit.theta[mu][beta] * diff(rho2, ys[beta]) for beta in range(d)))
             for mu in range(d)]
    okG = all(expand(BG[1][mu]) == 0 for mu in range(d)) and \
        all(sp.simplify(BG[2][mu] - corG2[mu]) == 0 for mu in range(d))
    check(f"G4b-graph[{wit.tag}]  bulk vs graph density: B_1 = 0 (graph density starts at "
          f"eps^2, corpus L3911) and B_2 = -(i/2) theta_0^mubeta d_beta|grad H_1|^2", okG)

    Bflat = bulk_series([sp.Integer(1)] + [sp.Integer(0)] * (N - 1))
    check(f"G6[{wit.tag}]  flat density rho = 1: bulk term identically zero",
          all(expand(Bflat[n][mu]) == 0 for n in range(N) for mu in range(d)))

    ok3 = True
    for rho in (Jser, rho_ser):
        for mu in range(d):
            for n in range(N):
                acc = sp.Integer(0)
                for beta in range(d):
                    for p in range(n + 1):
                        acc = expand(acc + rho[p] * diff(Xs[mu][beta][n - p], ys[beta]))
                if acc != 0:
                    ok3 = False
    check(f"G3[{wit.tag}]  product rule sum_beta rho d_beta X^mubeta = X^mubeta d_beta rho "
          f"coefficient-wise n = 0..{K} for rho in {{J_eps, rho_graph}} "
          f"(equivalent to div X_eps = 0; the bulk-term mechanism)", ok3)

    if any(corB1[mu] != 0 for mu in range(d)):
        tooth_nonzero = True
check("G4t tooth: B_1(J) = i theta_0^mubeta d_beta(div v_1) is nonzero for at least one "
      "witness (the bulk term is real data, not vacuous)", tooth_nonzero)


# ---------------------------------------------------------------- section H
print("-" * 78)
print("H  STATE CUT PART: 344 EXTRACTION ON KERNEL-DENSITY MODELS + FIXED-f TOOTH")
print("-" * 78)

MUS = [("mu=1", sp.Integer(1)),
       ("mu=1-(y0^2+y1^2)/2", 1 - (y0 ** 2 + y1 ** 2) / 2),
       ("mu=y0*y1^2+y0", y0 * y1 ** 2 + y0)]

for wit, K in ((W2C, 3), (W2Q, 3), (SYN, 3)):
    u = u_recursion(wit, K)
    ys, d = wit.ys, wit.d
    Gser = [[ys[mu]] + [u[j][mu] for j in range(1, K + 1)] for mu in range(d)]
    Jser = jacobian_series(wit, u, K)
    for mname, muf in MUS:
        fser = compose_series(muf, Gser, K + 1, ys)
        cser = _ser_mul(fser, Jser, K + 1)
        Zs, Vs = Z_recursion(wit, K, muf)
        for region in ("disc", "square"):
            ok = True
            det = ""
            for k in range(1, K + 1):
                I_k = poly_region_int(cser[k], ys, region)
                if region == "disc":
                    Z_k = poly_circle_int(Zs[k - 1][0][0], Zs[k - 1][0][1]) / factorial(k)
                else:
                    Z_k = poly_square_int(Zs[k - 1][0][0], Zs[k - 1][0][1]) / factorial(k)
                r = expand(I_k - Z_k)
                if r != 0:
                    ok = False
                    det = f"k={k}: pullback={sp.nsimplify(I_k)} Zroute={sp.nsimplify(Z_k)}"
            check(f"H1[{wit.tag}/{mname}/{region}]  [eps^k]I = (1/k!)oint Z_k(0).n d sigma, "
                  f"k=1..{K} (direct pullback f(G_eps)J_eps with exact region integrals "
                  f"vs 344 boundary recursion)", ok, det)

# H2: fixed-f tooth.  [eps^2] I(f_0 + eps f_1) = Zroute_2(f_0) - oint f_1 v_1.n d sigma.
f0, f1 = sp.Integer(1), y0
tooth_vals = {}
for wit, K in ((W2C, 3), (W2Q, 3), (SYN, 3)):
    u = u_recursion(wit, K)
    ys, d = wit.ys, wit.d
    Gser = [[ys[mu]] + [u[j][mu] for j in range(1, K + 1)] for mu in range(d)]
    Jser = jacobian_series(wit, u, K)
    # (f_0 + eps f_1) o G_eps = f_0 o G_eps + eps (f_1 o G_eps).  compose_series
    # needs an eps-independent input (its monomial coefficients sit in the eps^0
    # slot), so compose f_0 and f_1 separately and recombine with the explicit eps
    # as an order shift:  fEser[k] = f0ser[k] + f1ser[k-1].
    f0ser = compose_series(f0, Gser, K + 1, ys)
    f1ser = compose_series(f1, Gser, K + 1, ys)
    fEser = [expand(f0ser[k] + (f1ser[k - 1] if k >= 1 else sp.Integer(0)))
             for k in range(K + 1)]
    cEser = _ser_mul(fEser, Jser, K + 1)
    Zs0, Vs0 = Z_recursion(wit, K, f0)
    v1 = wit.s_list(1)[1]
    for region in ("disc", "square"):
        I2 = poly_region_int(cEser[2], ys, region)
        if region == "disc":
            Z2 = poly_circle_int(Zs0[1][0][0], Zs0[1][0][1]) / 2
            corr = poly_circle_int(f1 * v1[0], f1 * v1[1])
        else:
            Z2 = poly_square_int(Zs0[1][0][0], Zs0[1][0][1]) / 2
            corr = poly_square_int(f1 * v1[0], f1 * v1[1])
        ok = expand(I2 - Z2 + corr) == 0
        check(f"H2[{wit.tag}/{region}]  fixed-f tooth: [eps^2]I(f_0+eps f_1) - Zroute_2(f_0) "
              f"= -oint f_1 v_1.n d sigma exactly (f_0 = 1, f_1 = y0): the 344 honest "
              f"negative partial_eps f = 0 is quantified", ok, f"corr=oint f_1 v_1.n={sp.nsimplify(corr)}")
        tooth_vals[(wit.tag, region)] = corr
fired = any(v != 0 for v in tooth_vals.values())
check("H2t tooth fires: the missed fixed-f term oint f_1 v_1.n d sigma is nonzero for at "
      "least one witness/region", fired)

# ---------------------------------------------------------------- summary
print("=" * 78)
if FAIL:
    print(f"SUMMARY: {NPASS[0]} passed, {len(FAIL)} FAILED")
    for f_ in FAIL:
        print("  FAILED:", f_)
    print("CHECKS FAILED")
else:
    print(f"SUMMARY: ALL CHECKS PASS ({NPASS[0]} checks)")
raise SystemExit(1 if FAIL else 0)
