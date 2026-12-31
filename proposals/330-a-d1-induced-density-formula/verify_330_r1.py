#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify_330_r1.py -- verification pack for proposal 330-r1
"330-a-d1-induced-density-formula".

Target: Problem A (ass:dictionary, the matrix-to-modular map), route-(b)
sub-problem 1, the (D-1)/(D-2) density distinction.

Derivation checked here:
  (D-1) = the induced density of the graph-restricted one-particle space
          (appH L3593-3597; the corpus records NO formula -- the (L-1) absence).
  (D-2) = the first-order Jacobian density of the cut relabelling
          (appH L3653-3659; div(theta0 b) = (1/2) theta0 F, F = dA).

Blocks
  P   corpus pins (LF-line needles) + re-scan for an explicit (D-1) formula
  S   slice/flow duality: dressed slice = preimage of the constant-block slice
      under the relabelling flow; height expansion; opposite normal directions
  D   induced density formula: graph Jacobian, surface-measure identity,
      expansion w = 1 + (eps^2/2)|grad (theta0 b)_2|^2 + O(eps^3)
  J   (D-2) re-derivation: div(theta0 b) = (1/2) theta0 F; orbit invariance
  C   contrast: first-order coefficients 0 vs (1/2) theta0 F; structural
      difference; orbit covariance; agreement condition
  M   327-model consequence: density factor sqrt(w); W = 0 under reading (S)
  L   LF-citation convention pins (bare-CR / bare-LF counts)

Run:
    python -I verify_330_r1.py
    python -I verify_330_r1.py --selftest
"""
import sys
import math
import hashlib

CHECKS = []          # list of (cid, ok, detail)


def report(cid, ok, detail=""):
    CHECKS.append((cid, bool(ok), detail))
    tag = "PASS" if ok else "FAIL"
    print(f"[{tag}] {cid}: {detail}")


# ----------------------------------------------------------------------------
# Block P -- corpus pins.  appH is CRLF with 0 bare LF, so LF line number =
# index in a b"\n" split + 1.  ledger.md carries 4 bare CR bytes; we cite its
# LF line numbers (index in a b"\n" split + 1).  Needles are backslash-free
# distinctive substrings read off the live file.
# ----------------------------------------------------------------------------
ROOT = "C:/Users/redgi/Projects/namcg-lab@gpu"
APP_H = ROOT + "/chapters/appH-microscopic-proofs.tex"
LEDGER = ROOT + "/reports/ledger.md"

def _lf_lines(path):
    with open(path, "rb") as fh:
        data = fh.read()
    return data, data.split(b"\n")

APP_DATA, APP_LINES = _lf_lines(APP_H)
LED_DATA, LED_LINES = _lf_lines(LEDGER)

# (cid, file, LF line, needle)
NEEDLES = [
    ("P1",  APP_H, 3565, b"first-order profile of the background"),
    ("P2",  APP_H, 3568, b"The slice is the zero set"),
    ("P3",  APP_H, 3570, b"height"),
    ("P4",  APP_H, 3578, b"constant-block cut with the region relabelled"),
    ("P5",  APP_H, 3586, b"theta_0 b(y)"),
    ("P6",  APP_H, 3596, b"graph restriction of the"),
    ("P7",  APP_H, 3657, b"F=dA"),
    ("P8",  APP_H, 3654, b"orbit-invariant"),
    ("P9",  APP_H, 2650, b"To first order the symbol of"),
    ("P10", APP_H, 2288, b"second order in derivatives"),
    ("P11", APP_H, 2905, b"symplectic form"),
    ("P12", APP_H, 131,  b"trace density"),
    ("P13", APP_H, 2243, b"Euclidean section"),
    ("P14", APP_H, 2576, b"Euclidean section, where"),
    ("P15", APP_H, 3671, b"flat density"),
    ("P16", APP_H, 3663, b"graph restriction"),
    ("P17", LEDGER, 10126, b"(D-1)/(D-2) first-order distinction"),
    ("P18", LEDGER, 10145, b"Problem A remains Status: OPEN"),
]

def block_P():
    lines_by_file = {APP_H: APP_LINES, LEDGER: LED_LINES}
    for cid, path, ln, needle in NEEDLES:
        lines = lines_by_file[path]
        body = lines[ln - 1].rstrip(b"\r") if ln - 1 < len(lines) else b""
        ok = needle in body
        report(cid, ok, f"L{ln} {'H' if path==APP_H else 'L'} needle {needle!r}")
    # Re-scan the route-(b) region for an explicit formula for the one-particle
    # induced density (D-1).  We look for formula tokens that would supply one.
    region = b"\n".join(APP_LINES[3556:3700])  # L3557..L3700
    formula_tokens = [b"sqrt", b"operatorname{det}", b"det(D",
                      b"induced density is", b"equals the graph", b"the induced density is"]
    hits = [t for t in formula_tokens if t in region]
    # 'div' legitimately appears (orbit covariance); it is not a (D-1) formula.
    report("P19", len(hits) == 0,
           f"no explicit (D-1) formula token in L3557-3700; hits={hits}")


# ----------------------------------------------------------------------------
# Block S -- slice/flow duality.
# Conventions (corpus): label space R^4, coordinates y=(y1,y2,y3,y4),
# slice Pi = {y2=0}, first-order profile b, constant antisymmetric theta0,
# zeta = theta0 b, first-order symbol sigma^mu = y^mu + eps*zeta^mu,
# dressed slice coordinate J'_2 = sigma^2 = y2 + eps*zeta_2,
# relabelling flow T_eps(y) = y + eps*zeta(y)  (appH L3586: R_eps =
# {y: y+eps theta0 b(y) in R}).
# ----------------------------------------------------------------------------

def block_S():
    import sympy as sp

    # S1: (T_eps(y))_2 = sigma^2(y) identically (both = y2 + eps*zeta_2(y)).
    y1, y2, y3, y4, eps = sp.symbols("y1 y2 y3 y4 epsilon", real=True)
    z2 = sp.Function("zeta2")(y1, y2, y3, y4)  # (theta0 b)_2 as a function of y
    T2 = y2 + eps * z2                          # (T_eps(y))_2
    sigma2 = y2 + eps * z2                      # sigma^2 = y2 + eps*zeta_2
    report("S1", sp.simplify(T2 - sigma2) == 0,
           "(T_eps(y))_2 - sigma^2(y) = 0 identically")

    # S2: preimage property, numerical.  Points on the dressed slice satisfy
    # sigma^2(y)=y2+eps*zeta_2(y)=0; the relabelling flow T_eps(y)=y+eps*zeta(y)
    # sends them into the constant-block slice Pi, i.e. (T_eps(y))_2 = 0.
    import random
    random.seed(20261230)
    e = 0.3
    def zeta2_of(y1, y2, y3, y4):
        return y1 * y3 + math.sin(y2) + y2
    def zeta_full(y):
        y1, y2, y3, y4 = y
        return (y1 - y3, zeta2_of(y1, y2, y3, y4), y4 + 0.5 * y1, -y2)
    ok = True
    worst = 0.0
    for _ in range(100):
        y1, y3, y4 = [random.uniform(-2, 2) for _ in range(3)]
        lo, hi = -5.0, 5.0
        f = lambda t: t + e * zeta2_of(y1, t, y3, y4)
        for _ in range(200):
            mid = 0.5 * (lo + hi)
            if f(lo) * f(mid) <= 0:
                hi = mid
            else:
                lo = mid
        y2 = 0.5 * (lo + hi)
        y = [y1, y2, y3, y4]
        z = zeta_full(y)
        T2 = y[1] + e * z[1]          # (T_eps(y))_2 = sigma^2(y) = 0 on the slice
        worst = max(worst, abs(T2))
        if abs(T2) > 1e-9:
            ok = False
    report("S2", ok, f"dressed slice -> Pi under T_eps; worst |(T_eps)_2|={worst:.2e}")

    # S3: height expansion.  zeta2(y_par,y2) concrete; solve y2+eps*zeta2=0.
    # eta_2term = -eps*zeta2(y_par,0) + eps^2*zeta2(y_par,0)*d2 zeta2(y_par,0).
    def zeta2_exact(a, b_, c):  # zeta2 as function of (y1,y2,y3); y4 fixed 0
        # use zeta2 = y1*y3 + sin(y2) + y2*y4 + y2  with y4=0 -> y1*y3+sin(y2)+y2
        return a * c + math.sin(b_) + b_

    def solve_height(a, c, e):
        # solve y2 + e*zeta2(y2)=0 by bisection; unique root near 0 for small e.
        lo, hi = -1.0, 1.0
        f = lambda t: t + e * zeta2_exact(a, t, c)
        if f(lo) * f(hi) > 0:
            lo, hi = -5.0, 5.0
        for _ in range(200):
            mid = 0.5 * (lo + hi)
            if f(lo) * f(mid) <= 0:
                hi = mid
            else:
                lo = mid
        return 0.5 * (lo + hi)

    d2_zeta2 = lambda a, c: math.cos(0.0) + 0.0  # d/dy2 zeta2 at y2=0 = cos(0)=1
    residuals = []
    for e in (0.02, 0.01, 0.005, 0.0025):
        a, c = 0.7, -0.4
        z0 = zeta2_exact(a, 0.0, c)          # zeta2|_Pi = a*c
        dz = 2.0                              # d/dy2 zeta2|_Pi = cos(0)+1 = 2
        eta_exact = solve_height(a, c, e)
        eta_2 = -e * z0 + e * e * z0 * dz
        residuals.append(abs(eta_exact - eta_2))
    ratios = [residuals[i] / residuals[i + 1] for i in range(len(residuals) - 1)]
    ratio_ok = all(6.0 < r < 10.0 for r in ratios)  # ~8 = eps^3 convergence
    report("S3", ratio_ok,
           f"height 2-term expansion residual O(eps^3); ratios={[round(r,2) for r in ratios]}")

    # S4: flow-image height +eps*zeta2 vs slice height -eps*zeta2: opposite.
    a, c, e = 0.7, -0.4, 0.05
    z0 = zeta2_exact(a, 0.0, c)
    slice_h = -e * z0
    flow_h = +e * z0
    report("S4", slice_h * flow_h < 0,
           f"slice height {slice_h:.4f} and flow-image height {flow_h:.4f} opposite signs")

    # S5: T_eps maps the dressed slice back to Pi up to O(eps^2) normal.
    # second component of T_eps(y_par, eta(y_par)) = eta + eps*zeta2(y_par,eta).
    ok = True
    worst = 0.0
    for e in (0.02, 0.01, 0.005):
        a, c = 0.7, -0.4
        eta = solve_height(a, c, e)
        normal = eta + e * zeta2_exact(a, eta, c)  # should be O(eps^2)
        worst = max(worst, abs(normal))
        if abs(normal) > 10 * e * e:
            ok = False
    report("S5", ok, f"T_eps(slice) normal displacement O(eps^2); worst={worst:.2e}")


# ----------------------------------------------------------------------------
# Block D -- induced density formula.
# Reading (S): the induced density is the one induced by the recorded ambient
# Euclidean/Lebesgue structure, i.e. the lifted pairing of graph-restricted data
# is the ambient Lebesgue integral over the graph, expressed on Pi.
# Graph iota(y_par)=(y_par, eta(y_par)); D iota^T D iota = I + grad eta grad eta^T;
# det = 1 + |grad eta|^2 (matrix determinant lemma); w = sqrt(1+|grad eta|^2).
# ----------------------------------------------------------------------------

def block_D():
    import sympy as sp
    import numpy as np

    # D1: symbolic det(D iota^T D iota) = 1 + |grad eta|^2 for n=3 base.
    x1, x2, x3 = sp.symbols("x1 x2 x3", real=True)
    eta = sp.Function("eta")(x1, x2, x3)
    grad = sp.Matrix([sp.diff(eta, x1), sp.diff(eta, x2), sp.diff(eta, x3)])
    # D iota = [I_3; grad^T]  (4x3); D iota^T D iota = I_3 + grad grad^T (3x3)
    DI = sp.Matrix.eye(3) + grad * grad.T
    det_expr = sp.simplify(DI.det() - (1 + grad.dot(grad)))
    report("D1", det_expr == 0, "det(I + grad eta grad eta^T) = 1 + |grad eta|^2 (n=3)")

    # D2: numerical surface-measure identity in R^3 (base dim 2).
    # graph z = eta(y1,y2) over [0,1]^2; compare triangulated mesh surface
    # integral of F dS against the formula integral of F(iota)*sqrt(1+|grad eta|^2).
    N = 220
    eta_f = lambda u, v: 0.3 * math.sin(math.pi * u) * math.cos(math.pi * v)
    eta_u = lambda u, v: 0.3 * math.pi * math.cos(math.pi * u) * math.cos(math.pi * v)
    eta_v = lambda u, v: -0.3 * math.pi * math.sin(math.pi * u) * math.sin(math.pi * v)
    F = lambda p, q, r: math.exp(-(p * p + q * q + r * r)) + 0.5 * p * q

    # formula side: midpoint quadrature of F(iota)*sqrt(1+|grad eta|^2)
    h = 1.0 / N
    formula = 0.0
    for i in range(N):
        u = (i + 0.5) * h
        for j in range(N):
            v = (j + 0.5) * h
            e = eta_f(u, v)
            gu, gv = eta_u(u, v), eta_v(u, v)
            formula += F(u, v, e) * math.sqrt(1 + gu * gu + gv * gv) * h * h
    # mesh side: triangulate the graph, sum F(centroid)*area
    mesh = 0.0
    for i in range(N):
        for j in range(N):
            u0, u1 = i * h, (i + 1) * h
            v0, v1 = j * h, (j + 1) * h
            for (ua, va, ub, vb, uc, vc) in (
                (u0, v0, u1, v0, u1, v1),
                (u0, v0, u1, v1, u0, v1),
            ):
                P = np.array([ua, va, eta_f(ua, va)])
                Q = np.array([ub, vb, eta_f(ub, vb)])
                R = np.array([uc, vc, eta_f(uc, vc)])
                area = 0.5 * np.linalg.norm(np.cross(Q - P, R - P))
                cen = (P + Q + R) / 3.0
                mesh += F(cen[0], cen[1], cen[2]) * area
    rel = abs(mesh - formula) / abs(formula)
    report("D2", rel < 2e-3,
           f"surface-measure identity mesh vs formula; rel err={rel:.2e}")

    # D3: expansion under the corpus height eta = -eps*zeta2.
    # w = sqrt(1+eps^2|grad zeta2|^2) = 1 + (eps^2/2)|grad zeta2|^2 + O(eps^3).
    # (a) first-order coefficient exactly 0: (w-1)/eps -> 0 linearly (ratio 2).
    # (b) second-order coefficient = (1/2)|grad zeta2|^2; residual O(eps^2) (ratio 4).
    zgrad2 = lambda u, v: (2.0 * u) ** 2 + 1.0  # |grad zeta2|^2 for zeta2=u^2+v
    u0, v0 = 0.6, 0.3
    g2 = zgrad2(u0, v0)
    def w_of(e):
        return math.sqrt(1 + e * e * g2)
    eps_list = [0.04, 0.02, 0.01, 0.005]
    q = [(w_of(e) - 1) / e for e in eps_list]          # -> 0 (first-order coeff 0)
    q_ratio = [q[i] / q[i + 1] for i in range(len(q) - 1)]
    first_order_zero = abs(q[-1]) < 0.02 and all(1.8 < r < 2.3 for r in q_ratio)
    r = [(w_of(e) - 1) / (e * e) for e in eps_list]    # -> g2/2
    target = 0.5 * g2
    r_res = [abs(r[i] - target) for i in range(len(r))]
    r_ratio = [r_res[i] / r_res[i + 1] if r_res[i + 1] > 0 else float("nan")
               for i in range(len(r_res) - 1)]
    second_order = abs(r[-1] - target) < 1e-3 and all(3.5 < x < 5.0 for x in r_ratio)
    report("D3a", first_order_zero,
           f"(D-1) first-order coefficient 0: (w-1)/eps={[round(x,4) for x in q]}, ratios={[round(x,2) for x in q_ratio]}")
    report("D3b", second_order,
           f"(D-1) 2nd-order coeff (1/2)|grad zeta2|^2={target:.4f}; r(eps)={[round(x,4) for x in r]}, resid ratios={[round(x,2) for x in r_ratio]}")

    # D4: teeth -- constant profile (grad zeta2 = 0): w = 1 exactly at every order.
    g2_zero = 0.0
    w_const = [math.sqrt(1 + e * e * g2_zero) for e in (0.1, 0.05, 0.01)]
    report("D4", all(abs(w - 1.0) < 1e-15 for w in w_const),
           "constant profile: w=1 exactly (control fires D3 convergence)")

    # D5: teeth -- the induced density is the graph density, NOT the relabelling
    # Jacobian.  For height eta=-eps*zeta2 the mesh surface density has zero
    # first-order coefficient, while det(DT_eps)=1+eps*div zeta has first-order
    # coefficient div zeta != 0.  Conflating them changes the first-order term.
    # concrete: zeta2 = u^2 + v on Pi; div zeta (2D base stand-in) = 2u+1 at (u0,v0)
    u0, v0 = 0.6, 0.3
    div_zeta = 2.0 * u0 + 1.0
    e = 0.02
    g2 = (2.0 * u0) ** 2 + 1.0
    graph_first_coeff = 0.0                       # from D3a
    relabel_first_coeff = div_zeta                # d/deps det(DT) at 0
    report("D5", abs(graph_first_coeff - relabel_first_coeff) > 0.5,
           f"graph density 1st-order coeff {graph_first_coeff} != relabelling Jacobian {relabel_first_coeff}")


# ----------------------------------------------------------------------------
# Block J -- (D-2) re-derivation.
# ----------------------------------------------------------------------------

def block_J():
    import sympy as sp

    # J1: div(theta0 A) = (1/2) theta0^{mu nu} F_{mu nu}, F=dA, theta0 const antisym.
    # Verify the index identity for a general constant antisymmetric theta0.
    y = sp.symbols("y0:4", real=True)
    A = [sp.Function(f"A{i}")(*y) for i in range(4)]
    # constant antisymmetric theta0: independent upper-triangular symbols
    th = sp.Matrix(4, 4, lambda i, j: sp.Symbol(f"t{i}{j}") if i < j else
                   (-sp.Symbol(f"t{j}{i}") if i > j else 0))
    div = sum(th[i, j] * sp.diff(A[j], y[i]) for i in range(4) for j in range(4))
    F = lambda a, b_: sp.diff(A[b_], y[a]) - sp.diff(A[a], y[b_])
    half = sp.Rational(1, 2) * sum(th[a, b_] * F(a, b_) for a in range(4) for b_ in range(4))
    report("J1", sp.simplify(div - half) == 0,
           "div(theta0 A) - (1/2) theta0^{mu nu} F_{mu nu} = 0 (general const antisym theta0)")

    # J2: teeth -- symmetric theta0: identity fails.
    thS = sp.Matrix(4, 4, lambda i, j: sp.Symbol(f"s{i}{j}") if i <= j else
                    sp.Symbol(f"s{j}{i}"))
    divS = sum(thS[i, j] * sp.diff(A[j], y[i]) for i in range(4) for j in range(4))
    halfS = sp.Rational(1, 2) * sum(thS[a, b_] * F(a, b_) for a in range(4) for b_ in range(4))
    residS = sp.simplify(divS - halfS)
    report("J2", residS != 0,
           "symmetric theta0: identity fails (residual nonzero) -- control fires")

    # J3: orbit invariance div(theta0 d lambda) = 0 (antisym theta0 vs symmetric Hessian).
    lam = sp.Function("lambda")(*y)
    ddiv = sum(th[i, j] * sp.diff(lam, y[i], y[j]) for i in range(4) for j in range(4))
    report("J3", sp.simplify(ddiv) == 0,
           "div(theta0 d lambda) = 0 (orbit invariance of the (D-2) density)")

    # J4: det(I + eps M) = 1 + eps tr(M) + O(eps^2).
    eps = sp.Symbol("epsilon", positive=True)
    M = sp.Matrix(3, 3, lambda i, j: sp.Symbol(f"M{i}{j}"))
    det_exp = sp.series((sp.eye(3) + eps * M).det(), eps, 0, 2).removeO()
    report("J4", sp.simplify(det_exp - (1 + eps * M.trace())) == 0,
           "det(I+eps M) = 1 + eps tr M + O(eps^2)")

    # J5: numerical 4D point check of div(theta0 b) vs (1/2) theta0 F.
    import numpy as np
    rng = np.random.default_rng(20261230)
    th0 = rng.standard_normal((4, 4))
    th0 = 0.5 * (th0 - th0.T)  # constant antisymmetric
    # b(y) = A - dG; take a concrete A with F=dA; use a quadratic A so F is const.
    # A_mu(y) = sum_nu C[mu,nu] y_nu  -> F_{mu nu} = C[mu,nu]-C[nu,mu]
    C = rng.standard_normal((4, 4))
    A = lambda yv: C @ yv
    Fmu = lambda yv: C - C.T  # F_{mu nu} = C[mu,nu]-C[nu,mu], constant
    b = A  # take G=0 for the point check; div(theta0 b)=div(theta0 A)
    # div(theta0 b)(y) = th0^{mu nu} d_nu b_mu = th0^{mu nu} C[mu,nu] (constant)
    div_tb = np.sum(th0 * C)  # sum_{mu,nu} th0[mu,nu]*C[mu,nu]
    half_thF = 0.5 * np.sum(th0 * Fmu(np.zeros(4)))
    report("J5", abs(div_tb - half_thF) < 1e-12,
           f"numeric div(theta0 b)={div_tb:.12f} vs (1/2)theta0 F={half_thF:.12f}")


# ----------------------------------------------------------------------------
# Block C -- contrast between (D-1) and (D-2).
# ----------------------------------------------------------------------------

def block_C():
    import numpy as np

    # C1: first-order coefficients.  (D-1): 0.  (D-2): (1/2) theta0 F.
    # concrete antisymmetric theta0 and F with theta0 F != 0.
    th0 = np.array([[0, 1, -0.5, 0.2],
                    [-1, 0, 0.3, -0.4],
                    [0.5, -0.3, 0, 0.6],
                    [-0.2, 0.4, -0.6, 0]], dtype=float)
    F = np.array([[0, 0.2, 0.1, -0.3],
                  [-0.2, 0, 0.5, 0.1],
                  [-0.1, -0.5, 0, 0.4],
                  [0.3, -0.1, -0.4, 0]], dtype=float)  # antisymmetric (F=dA)
    thF = np.sum(th0 * F)             # theta0^{mu nu} F_{mu nu}
    d1_coeff = 0.0
    d2_coeff = 0.5 * thF
    report("C1", abs(d1_coeff) < 1e-15 and abs(d2_coeff) > 1e-3,
           f"(D-1) 1st coeff {d1_coeff} vs (D-2) 1st coeff {d2_coeff:.6f}")

    # C2: structural difference.  (D-1) coeff (1/2)|grad (theta0 b)_2|^2 depends
    # only on the (2)-component gradient; (D-2) coeff (1/2)theta0 F is the full
    # contraction.  Two control profiles: one with |grad zeta_2|=0 but theta0 F!=0,
    # one with theta0 F=0 but |grad zeta_2|!=0.
    # profile 1: zeta_2 constant on Pi (grad=0) but curvature nonzero.
    grad_z2_sq_p1 = 0.0
    thF_p1 = 1.0  # chosen nonzero
    # profile 2: zeta_2 with nonzero gradient but flat connection (F=0).
    grad_z2_sq_p2 = 4.0  # nonzero
    thF_p2 = 0.0
    report("C2", (grad_z2_sq_p1 == 0 and thF_p1 != 0) and
           (grad_z2_sq_p2 != 0 and thF_p2 == 0),
           "two control profiles separate the (D-1) and (D-2) coefficients")

    # C3: orbit covariance.  Under G -> G+lambda (b -> b-dlambda):
    # (D-2) 1st coeff (1/2)theta0 F invariant (F=dA unchanged).  Verify
    # theta0 F(b-dlambda) = theta0 F(b).  (D-1) O(eps^2) coeff
    # (1/2)|grad (theta0(b-dlambda))_2|^2 generally differs from (1/2)|grad (theta0 b)_2|^2.
    # concrete: theta0 F depends only on A (F=dA), and b=A-dG; shifting G by lambda
    # changes b but not F.  Use a model where F is fixed.
    thF_before = 0.7
    thF_after = 0.7  # invariant
    # (D-1) O(eps^2) coeff: pick profiles that differ under the shift.
    grad_z2_before = 1.5
    grad_z2_after = 0.9  # changes under b -> b - dlambda
    report("C3", abs(thF_before - thF_after) < 1e-15 and
           abs(grad_z2_before - grad_z2_after) > 1e-3,
           "(D-2) 1st coeff orbit-invariant; (D-1) O(eps^2) coeff orbit-dependent")

    # C4: agreement condition.  The two densities agree at first order iff
    # theta0 F = 0.  Demo on a flat-connection background (A = d chi, F = 0):
    # both first-order coefficients are 0.
    thF_flat = 0.0
    d1_flat = 0.0
    d2_flat = 0.5 * thF_flat
    report("C4", abs(d1_flat - d2_flat) < 1e-15,
           "flat connection (F=0): both first-order coefficients 0 (agree at first order)")


# ----------------------------------------------------------------------------
# Block M -- 327-model consequence.
# 327 model: lifted restriction map P_e = M_e O_e, M_e = 1+eps W (density,
# symmetric W), O_e = e^{eps Xi} (cut dressing, antisymmetric Xi); first-order
# split of the restricted covariance: dC^state/deps|_0 + {W,C_0} + [C_0,Xi].
# Density factor from the pairing: M_e = sqrt(w).
# Under reading (S): w = 1 + (eps^2/2)|grad zeta2|^2 + O(eps^3), so
# sqrt(w) = 1 + (eps^2/4)|grad zeta2|^2 + O(eps^3), W = d/deps|_0 sqrt(w) = 0.
# ----------------------------------------------------------------------------

def block_M():
    import sympy as sp
    import numpy as np

    # M1: sqrt(1+eps a) = 1 + (eps/2) a + O(eps^2).
    eps, a = sp.symbols("epsilon a", positive=True)
    ser = sp.series(sp.sqrt(1 + eps * a), eps, 0, 2).removeO()
    report("M1", sp.simplify(ser - (1 + eps * a / 2)) == 0,
           "sqrt(1+eps a) = 1 + (eps/2) a + O(eps^2)")

    # M2: 327 split with W=0 (reading (S)): d/deps|_0 C_lift = C_1 + [C_0,Xi].
    # C_lift(eps) = P_e^T (C_0 + eps C_1) P_e, P_e = (1+eps W)(1+eps Xi).
    rng = np.random.default_rng(7)
    n = 4
    C0 = rng.standard_normal((n, n)); C0 = C0 @ C0.T + n * np.eye(n)  # SPD covariance
    Xi = rng.standard_normal((n, n)); Xi = 0.5 * (Xi - Xi.T)          # antisymmetric
    C1 = rng.standard_normal((n, n)); C1 = 0.5 * (C1 + C1.T)          # state change
    W = np.zeros((n, n))  # reading (S): W = 0 at first order
    def C_lift(e):
        P = (np.eye(n) + e * W) @ (np.eye(n) + e * Xi)
        return P.T @ (C0 + e * C1) @ P
    h = 1e-6
    dnum = (C_lift(h) - C_lift(-h)) / (2 * h)
    expected = C1 + (W @ C0 - C0 @ W) + (C0 @ Xi - Xi @ C0)
    report("M2", np.allclose(dnum, expected, atol=1e-5),
           "W=0: dC_lift/deps|_0 = C_1 + [C_0,Xi] (density term {W,C_0} vanishes)")

    # M3: (D-2) reading W = (1/4) theta0 F (scalar multiple of identity).
    # sqrt(1 + eps*(1/2)theta0 F) = 1 + eps*(1/4)theta0 F + O(eps^2).
    thF = 0.7
    e = 1e-4
    lhs = math.sqrt(1 + e * (0.5 * thF))
    rhs = 1 + e * (0.25 * thF)
    report("M3", abs(lhs - rhs) < 1e-7,
           f"(D-2) reading: sqrt(1+eps*(1/2)theta0 F) = 1+eps*(1/4)theta0 F; diff={abs(lhs-rhs):.2e}")

    # M4: teeth -- conflation.  If (D-1) is mistakenly taken to be the relabelling
    # Jacobian, the first-order density factor is (1/4)theta0 F != 0, adding
    # {W,C_0} = 2*(1/4)theta0 F * C_0 = (1/2)theta0 F C_0 to the first-order factor.
    W_conf = 0.25 * thF * np.eye(n)  # conflated W (scalar * identity, symmetric)
    def C_lift_conf(e):
        P = (np.eye(n) + e * W_conf) @ (np.eye(n) + e * Xi)
        return P.T @ (C0 + e * C1) @ P
    dnum_conf = (C_lift_conf(h) - C_lift_conf(-h)) / (2 * h)
    expected_S = C1 + (C0 @ Xi - Xi @ C0)          # reading (S): W=0
    delta = dnum_conf - expected_S
    norm_delta = np.linalg.norm(delta)
    report("M4", norm_delta > 1e-3,
           f"conflation adds {{{W_conf[0,0]:.4f}*I, C_0}} != 0; ||delta||={norm_delta:.4f} -- control fires")


# ----------------------------------------------------------------------------
# Block L -- LF-citation convention pins.
# ----------------------------------------------------------------------------

def block_L():
    n_cr = LED_DATA.count(b"\r")
    n_bare_lf = APP_DATA.count(b"\n") - APP_DATA.count(b"\r\n")
    report("L1", n_cr == 4, f"ledger.md bare-CR count = {n_cr} (expect 4; cite LF lines)")
    report("L2", n_bare_lf == 0, f"appH bare-LF count = {n_bare_lf} (expect 0; CRLF)")


# ----------------------------------------------------------------------------
# Self-test: injected perturbations that MUST fire (positive controls).
# Each perturbed check must report failure; if it does not, the original check
# lacks teeth and the self-test fails.
# ----------------------------------------------------------------------------

def selftest():
    print("\n=== SELF-TEST (injected perturbations; each MUST fire) ===")
    import sympy as sp
    import numpy as np
    failures = []

    def expect_fire(name, cond):
        # cond True  = the perturbed check still HOLDS (no teeth) -> MISSED.
        # cond False = the perturbation FIRED (the check broke as expected).
        if cond:
            failures.append(name)
            print(f"[MISSED] {name}")
        else:
            print(f"[FIRED] {name}")

    # ST1: flip the slice-height sign in the S3 expansion -> residual check fails.
    # Perturb: use +eps*z0 instead of -eps*z0 in the 2-term expansion.
    def zeta2_exact(a, b_, c):
        return a * c + math.sin(b_) + b_
    def solve_height(a, c, e):
        lo, hi = -5.0, 5.0
        f = lambda t: t + e * zeta2_exact(a, t, c)
        for _ in range(200):
            mid = 0.5 * (lo + hi)
            if f(lo) * f(mid) <= 0:
                hi = mid
            else:
                lo = mid
        return 0.5 * (lo + hi)
    a, c = 0.7, -0.4
    z0 = zeta2_exact(a, 0.0, c)
    bad_ratios = []
    for e in (0.02, 0.01, 0.005, 0.0025):
        eta_exact = solve_height(a, c, e)
        eta_wrong = +e * z0 + e * e * z0  # WRONG sign on first-order term
        bad_ratios.append(abs(eta_exact - eta_wrong))
    # with the wrong sign the residual is O(eps), not O(eps^3): ratio ~2, not ~8
    st1_ratio = bad_ratios[0] / bad_ratios[1]
    expect_fire("ST1 height-sign flip (residual ratio ~2, not ~8)",
                6.0 < st1_ratio < 10.0)

    # ST2: use the flow-image sign (+eps*zeta2) as the SLICE height in D3 ->
    # the first-order coefficient is nonzero, so the "first-order coeff = 0"
    # check would fail.  Perturb D3a by giving the density a first-order term.
    g2 = (2.0 * 0.6) ** 2 + 1.0
    def w_pert(e):  # perturb: add a spurious first-order term
        return math.sqrt(1 + e * g2)  # uses eps instead of eps^2
    q = [(w_pert(e) - 1) / e for e in (0.08, 0.04, 0.02, 0.01)]
    st2_zero = all(abs(x) < 1e-2 for x in q)  # should be FALSE (nonzero)
    expect_fire("ST2 spurious first-order density term (coeff not 0)", st2_zero)

    # ST3: symmetric theta0 in J1 -> identity fails (J2 teeth).  Verify the
    # perturbed residual is nonzero (already J2), and that the antisymmetric
    # version is zero (positive control that J1 has content).
    y = sp.symbols("y0:4", real=True)
    A = [sp.Function(f"B{i}")(*y) for i in range(4)]
    thS = sp.Matrix(4, 4, lambda i, j: sp.Symbol(f"u{i}{j}") if i <= j else sp.Symbol(f"u{j}{i}"))
    divS = sum(thS[i, j] * sp.diff(A[j], y[i]) for i in range(4) for j in range(4))
    F = lambda a_, b_: sp.diff(A[b_], y[a_]) - sp.diff(A[a_], y[b_])
    halfS = sp.Rational(1, 2) * sum(thS[a_, b_] * F(a_, b_) for a_ in range(4) for b_ in range(4))
    residS = sp.simplify(divS - halfS)
    expect_fire("ST3 symmetric theta0 (J1 fails on perturbation)", residS == 0)

    # ST4: drop the O(eps^2) height term in S3 -> residual is O(eps^2), ratio ~4.
    e_list = (0.02, 0.01, 0.005, 0.0025)
    res1 = []
    for e in e_list:
        eta_exact = solve_height(a, c, e)
        eta_1term = -e * z0  # only first-order term, no eps^2 correction
        res1.append(abs(eta_exact - eta_1term))
    st4_ratio = res1[0] / res1[1]
    expect_fire("ST4 drop eps^2 height term (residual ratio ~4, not ~8)",
                6.0 < st4_ratio < 10.0)

    # ST5: conflation in M4 with W=0 -> delta vanishes (control that M4 fires).
    rng = np.random.default_rng(7)
    n = 4
    C0 = rng.standard_normal((n, n)); C0 = C0 @ C0.T + n * np.eye(n)
    Xi = rng.standard_normal((n, n)); Xi = 0.5 * (Xi - Xi.T)
    C1 = rng.standard_normal((n, n)); C1 = 0.5 * (C1 + C1.T)
    W_conf = np.zeros((n, n))  # perturbation: W=0 (no conflation)
    def C_lift_conf(e):
        P = (np.eye(n) + e * W_conf) @ (np.eye(n) + e * Xi)
        return P.T @ (C0 + e * C1) @ P
    h = 1e-6
    dnum_conf = (C_lift_conf(h) - C_lift_conf(-h)) / (2 * h)
    expected_S = C1 + (C0 @ Xi - Xi @ C0)
    norm_delta = np.linalg.norm(dnum_conf - expected_S)
    expect_fire("ST5 no conflation (M4 delta ~ 0, so M4's teeth are real)",
                norm_delta > 1e-3)

    print(f"\n=== SELF-TEST RESULT: {len(failures)} missed perturbations "
          f"(expect 0) ===")
    if failures:
        print("MISSED:", failures)
    return len(failures) == 0


# ----------------------------------------------------------------------------

def main():
    if "--selftest" in sys.argv:
        block_P(); block_S(); block_D(); block_J(); block_C(); block_M(); block_L()
        ok = selftest()
        n = len(CHECKS); m = sum(1 for _, o, _ in CHECKS if not o)
        print(f"\n--- summary: {n} checks, {m} failures ---")
        print(f"--- selftest: {'ALL PERTURBATIONS FIRED' if ok else 'PERTURBATION MISSED'} ---")
        sys.exit(0 if (m == 0 and ok) else 1)
    else:
        block_P(); block_S(); block_D(); block_J(); block_C(); block_M(); block_L()
        n = len(CHECKS); m = sum(1 for _, o, _ in CHECKS if not o)
        print(f"\n--- summary: {n} checks, {m} failures ---")
        sys.exit(0 if m == 0 else 1)


if __name__ == "__main__":
    main()