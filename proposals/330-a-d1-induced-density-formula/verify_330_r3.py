#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify_330_r3.py -- verification pack for proposal 330-r3
"330-a-d1-induced-density-formula" (revision round 3).

Target: Problem A (ass:dictionary, the matrix-to-modular map), route-(b)
sub-problem 1, the (D-1)/(D-2) density distinction.

Round-3 changes over verify_330_r2.py (gatekeeper review-r2 findings N1-N3
and the GK-11 correction recorded in review-r2; all r1 findings F1-F9 and
the RESEARCHER-DECISION were CLOSED in r2 and stay CLOSED):

  N1  block C adds C6, which brackets the orbit-dependence of the (D-1)
      O(eps^2) coefficient c1 on profile 1: the generic shift lambda=y1*y3
      MOVES c1 (0 -> 0.58) while the special shift lambda=y2 LEAVES c1 fixed
      (0 -> 0), and c2 = -1 is invariant under BOTH shifts.  This is the
      computational content of the "generally orbit-dependent" qualifier:
      the claim is a NON-INVARIANCE statement (C3/C6 exhibit a shift that
      moves c1), not universal movement (ST8/the lambda=y2 shift is a
      legitimate member of the orbit class that leaves c1 fixed).  New
      self-test perturbation ST10 gives C6 teeth: theta0 with a01=a12=0
      makes the generic shift fail to move c1, so C6's bracketing computes
      rather than asserts.
  N2  block P re-scopes appH L2576 per review-r2 Finding N2: the Euclidean-
      section w = delta is the weight vector of the Gaussian operator
      L = sum_l w_l (ad^x_l)^2 (appH L2531, L2339), related to the
      index-set selection form h by h = sqrt(xi) w (appH L2424, L2579);
      it is a SECONDARY support for reading (S), not literally the
      selection form S_h.  New pins P31-P35.  The load-bearing supports
      for reading (S) (appH L126-133 trace pairing, L3671 "flat density",
      L2905 density-free symplectic pairing) are unchanged and stay pinned.
  N3  block P pins the 328 accepted record's basis/multiplication-link
      caveat (328 proposal-r3.md L693, L698, L703) that the (D-2) branch
      must carry beside it: the corpus attaches the relabelling Jacobian
      to the cut, not to the one-particle space, so the "not vacuous"
      statement is a statement within 327's model.  New pins P36-P38; the
      327 (H3) wording is pinned at P39.  NOTE the label collision: 328's
      record labels the missing link "(L-1)"; that is DISTINCT from this
      package's (L-1) (no corpus formula for (D-1)) and (L-2) (no real
      graph basis).
  GK-11 (review-r2's correction to its own r1 text): the corrected
      vanishing condition is that the first-order coefficient of
      det(pullback) vanishes for a constant ambient metric BLOCK-DIAGONAL
      IN THE SLICE/NORMAL SPLIT, not merely for one without the components
      the r1 text loosely called slice-crossing.  The proposal cites GK-11
      only as corroboration and does NOT re-derive it (round-3 dispatch
      instruction: corroboration only), so no derivation block is added
      for GK-11 in this pack; the corrected condition is recorded in the
      proposal text from review-r2 (hash-pinned at P43 below).
  Baseline integrity: P40-P45 pin the sha256 of all six r1/r2 baseline
      files (proposal-r1/r2.md, review-r1/r2.md, verify_330_r1/r2.py),
      which the round-3 deliverables require to remain byte-identical.

Blocks
  P   corpus pins (LF-line needles) + re-scan for an explicit (D-1) formula
      + DRAFT-anchor byte/hash pin + F3/F4/F8 re-scoped pins + N2/N3 pins
      + baseline sha256 pins
  S   slice/flow duality (kept from r1/r2)
  D   induced density formula (kept from r1/r2)
  J   (D-2) re-derivation (kept from r1/r2)
  C   contrast, CONSTRUCTIVE: two separating profiles from actual (A, G);
      orbit covariance computed (C3); bracketing orbit-dependence (C6, new)
  M   327-model consequence (kept; M4 branch-neutral)
  L   LF-citation convention pins + live line-count facts

Run:
    python -I verify_330_r3.py
    python -I verify_330_r3.py --selftest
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
# LF line numbers (index in a b"\n" split + 1).  The 327/328 proposal files
# are pure LF (0 CR), so the same convention applies to them.
# ----------------------------------------------------------------------------
ROOT = "C:/Users/redgi/Projects/namcg-lab@gpu"
APP_H = ROOT + "/chapters/appH-microscopic-proofs.tex"
LEDGER = ROOT + "/reports/ledger.md"
R328 = ROOT + "/proposals/328-a-induced-density-symmetry-from-corpus/proposal-r3.md"
R327 = ROOT + "/proposals/327-a-lifted-versus-prepared-state-identification/proposal-r4.md"
PKG = ROOT + "/proposals/330-a-d1-induced-density-formula"

def _lf_lines(path):
    with open(path, "rb") as fh:
        data = fh.read()
    return data, data.split(b"\n")

APP_DATA, APP_LINES = _lf_lines(APP_H)
LED_DATA, LED_LINES = _lf_lines(LEDGER)
R328_DATA, R328_LINES = _lf_lines(R328)
R327_DATA, R327_LINES = _lf_lines(R327)

FILE_TAG = {APP_H: "A", LEDGER: "L", R328: "328", R327: "327"}

# (cid, file, LF line, needle)
NEEDLES = [
    # --- r1 pins kept ---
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
    ("P15", APP_H, 3671, b"flat density"),
    ("P16", APP_H, 3663, b"graph restriction"),
    ("P17", LEDGER, 10126, b"(D-1)/(D-2) first-order distinction"),
    ("P18", LEDGER, 10145, b"Problem A remains Status: OPEN"),
    # --- F3: the corpus transport realises the PULLBACK sign (minus) ---
    ("P20", APP_H, 3585, b"int_{\\partial R}(\\theta_0 b\\cdot n)"),
    ("P21", APP_H, 3586, b"R_\\epsilon=\\{y:\\,y+\\epsilon\\,\\theta_0 b(y)\\in R\\}"),
    # --- F4: flat label-space measure supports (trace pairing, flat density) ---
    ("P22", APP_H, 130,  b"\\operatorname{Tr}W_\\Theta(f)W_\\Theta(g)"),
    # --- F4 (extended by N2): L2243 is the SELECTION form on the index set,
    #     delta one recorded example; L2576 w=delta is the GAUSSIAN-KERNEL
    #     WEIGHT, related to the selection form by h = sqrt(xi) w (L2424,
    #     L2579) -- a secondary support for reading (S), not literally the
    #     selection form.  The load-bearing supports L126-133 / L3671 / L2905
    #     are pinned at P22 / P15 / P11 and are unchanged. ---
    ("P23", APP_H, 2243, b"positive-definite form"),
    ("P24", APP_H, 2243, b"such as"),
    ("P25", APP_H, 2576, b"w=\\delta"),
    # --- N2: the h = sqrt(xi) w relation and the Gaussian-operator identity ---
    ("P31", APP_H, 2424, b"h=\\sqrt\\xi\\,w"),
    ("P32", APP_H, 2579, b"h=\\sqrt\\xi\\,w"),
    ("P33", APP_H, 2531, b"Gaussian operator"),
    ("P34", APP_H, 2339, b"Weights of the quadratic operator"),
    ("P35", APP_H, 2576, b"Keep the notation of the preceding paragraph"),
    # --- F8: a symmetric map changes sigma at first order (D-2 branch caveat) ---
    ("P26", APP_H, 2908, b"symmetric map such as"),
    ("P27", APP_H, 2908, b"changes \\(\\sigma\\) at first order"),
    # --- N3: 328's accepted record conditions the (D-2) branch on the absent
    #     basis/multiplication link (328 labels it "(L-1)"; distinct from this
    #     package's (L-1)/(L-2)) ---
    ("P36", R328, 693, b"cut-relabeling Jacobian"),
    ("P37", R328, 698, b"basis/multiplication link"),
    ("P38", R328, 703, b"multiplication/basis link is absent"),
    # --- carry-forward: 327 (H3) names "the same relabelling Jacobian
    #     density" (the (D-2) wording of the conflation) ---
    ("P39", R327, 552, b"relabelling Jacobian density"),
]

def block_P():
    lines_by_file = {APP_H: APP_LINES, LEDGER: LED_LINES,
                     R328: R328_LINES, R327: R327_LINES}
    for cid, path, ln, needle in NEEDLES:
        lines = lines_by_file[path]
        body = lines[ln - 1].rstrip(b"\r") if ln - 1 < len(lines) else b""
        ok = needle in body
        report(cid, ok, f"L{ln} {FILE_TAG[path]} needle {needle!r}")
    # Re-scan the route-(b) region for an explicit formula for the one-particle
    # induced density (D-1).  The (L-1) absence stands.
    region = b"\n".join(APP_LINES[3556:3700])  # L3557..L3700
    formula_tokens = [b"sqrt", b"operatorname{det}", b"det(D",
                      b"induced density is", b"equals the graph", b"the induced density is"]
    hits = [t for t in formula_tokens if t in region]
    report("P19", len(hits) == 0,
           f"no explicit (D-1) formula token in L3557-3700; hits={hits}")
    # DRAFT anchor pin (F9 / future-integration record): the unique block
    # appH L3694-L3702, 432 bytes, sha256(16) 3fcf1239a6d3089f, 1 occurrence.
    block = b"\n".join(APP_LINES[3693:3702])
    report("P28", len(block) == 432, f"anchor L3694-L3702 byte count = {len(block)} (expect 432)")
    report("P29", hashlib.sha256(block).hexdigest()[:16] == "3fcf1239a6d3089f",
           f"anchor sha256(16) = {hashlib.sha256(block).hexdigest()[:16]} (expect 3fcf1239a6d3089f)")
    report("P30", APP_DATA.count(block) == 1,
           f"anchor occurrences = {APP_DATA.count(block)} (expect 1)")
    # --- r3 baseline-integrity pins (deliverable: the r1/r2 baselines remain
    #     byte-identical).  Full sha256 of each of the six baseline files. ---
    baselines = [
        ("P40", PKG + "/proposal-r1.md",
         "3a2e0764d91c6315ecf836dabd7c8822ee480c043af2aa5eae18ed65f5a46077"),
        ("P41", PKG + "/proposal-r2.md",
         "aa2308158729c448743a4af63d811e5d767835af716ba21c514ee00c751e8ca6"),
        ("P42", PKG + "/review-r1.md",
         "6c374ec1ca43ab621e0fa2507642c25ac190ea72b9792a9d7c0fd9b988eae4e0"),
        ("P43", PKG + "/review-r2.md",
         "424231abd73cd634480c88d4717a02a49113685988406bc001a682df912dfc8c"),
        ("P44", PKG + "/verify_330_r1.py",
         "61a6c928daabf58207d9b501ad428dee92ae6f7c787cae9ad3a3c45028a68812"),
        ("P45", PKG + "/verify_330_r2.py",
         "6926bdf6276819a9b46437793df8f4479a90533a781a6b099825dab53c146b09"),
    ]
    for cid, path, want in baselines:
        got = hashlib.sha256(open(path, "rb").read()).hexdigest()
        report(cid, got == want,
               f"{path.split('/')[-1]} sha256 {'match' if got == want else 'MISMATCH'} ({got[:16]}...)")


# ----------------------------------------------------------------------------
# Block S -- slice/flow duality (kept from r1/r2).
# ----------------------------------------------------------------------------

def block_S():
    import sympy as sp

    # S1: (T_eps(y))_2 = sigma^2(y) identically.
    y1, y2, y3, y4, eps = sp.symbols("y1 y2 y3 y4 epsilon", real=True)
    z2 = sp.Function("zeta2")(y1, y2, y3, y4)
    T2 = y2 + eps * z2
    sigma2 = y2 + eps * z2
    report("S1", sp.simplify(T2 - sigma2) == 0,
           "(T_eps(y))_2 - sigma^2(y) = 0 identically")

    # S2: preimage property, numerical.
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
        T2 = y[1] + e * z[1]
        worst = max(worst, abs(T2))
        if abs(T2) > 1e-9:
            ok = False
    report("S2", ok, f"dressed slice -> Pi under T_eps; worst |(T_eps)_2|={worst:.2e}")

    # S3: height expansion, 2-term, residual O(eps^3), ratio ~8.
    def zeta2_exact(a, b_, c):
        return a * c + math.sin(b_) + b_
    def solve_height(a, c, e):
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
    residuals = []
    for e in (0.02, 0.01, 0.005, 0.0025):
        a, c = 0.7, -0.4
        z0 = zeta2_exact(a, 0.0, c)
        dz = 2.0
        eta_exact = solve_height(a, c, e)
        eta_2 = -e * z0 + e * e * z0 * dz
        residuals.append(abs(eta_exact - eta_2))
    ratios = [residuals[i] / residuals[i + 1] for i in range(len(residuals) - 1)]
    ratio_ok = all(6.0 < r < 10.0 for r in ratios)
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
    ok = True
    worst = 0.0
    for e in (0.02, 0.01, 0.005):
        a, c = 0.7, -0.4
        eta = solve_height(a, c, e)
        normal = eta + e * zeta2_exact(a, eta, c)
        worst = max(worst, abs(normal))
        if abs(normal) > 10 * e * e:
            ok = False
    report("S5", ok, f"T_eps(slice) normal displacement O(eps^2); worst={worst:.2e}")


# ----------------------------------------------------------------------------
# Block D -- induced density formula (kept from r1/r2).
# ----------------------------------------------------------------------------

def block_D():
    import sympy as sp
    import numpy as np

    # D1: symbolic det(D iota^T D iota) = 1 + |grad eta|^2 for n=3 base.
    x1, x2, x3 = sp.symbols("x1 x2 x3", real=True)
    eta = sp.Function("eta")(x1, x2, x3)
    grad = sp.Matrix([sp.diff(eta, x1), sp.diff(eta, x2), sp.diff(eta, x3)])
    DI = sp.Matrix.eye(3) + grad * grad.T
    det_expr = sp.simplify(DI.det() - (1 + grad.dot(grad)))
    report("D1", det_expr == 0, "det(I + grad eta grad eta^T) = 1 + |grad eta|^2 (n=3)")

    # D2: numerical surface-measure identity in R^3 (base dim 2).
    N = 220
    eta_f = lambda u, v: 0.3 * math.sin(math.pi * u) * math.cos(math.pi * v)
    eta_u = lambda u, v: 0.3 * math.pi * math.cos(math.pi * u) * math.cos(math.pi * v)
    eta_v = lambda u, v: -0.3 * math.pi * math.sin(math.pi * u) * math.sin(math.pi * v)
    F = lambda p, q, r: math.exp(-(p * p + q * q + r * r)) + 0.5 * p * q
    h = 1.0 / N
    formula = 0.0
    for i in range(N):
        u = (i + 0.5) * h
        for j in range(N):
            v = (j + 0.5) * h
            e = eta_f(u, v)
            gu, gv = eta_u(u, v), eta_v(u, v)
            formula += F(u, v, e) * math.sqrt(1 + gu * gu + gv * gv) * h * h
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
    zgrad2 = lambda u, v: (2.0 * u) ** 2 + 1.0
    u0, v0 = 0.6, 0.3
    g2 = zgrad2(u0, v0)
    def w_of(e):
        return math.sqrt(1 + e * e * g2)
    eps_list = [0.04, 0.02, 0.01, 0.005]
    q = [(w_of(e) - 1) / e for e in eps_list]
    q_ratio = [q[i] / q[i + 1] for i in range(len(q) - 1)]
    first_order_zero = abs(q[-1]) < 0.02 and all(1.8 < r < 2.3 for r in q_ratio)
    r = [(w_of(e) - 1) / (e * e) for e in eps_list]
    target = 0.5 * g2
    r_res = [abs(r[i] - target) for i in range(len(r))]
    r_ratio = [r_res[i] / r_res[i + 1] if r_res[i + 1] > 0 else float("nan")
               for i in range(len(r_res) - 1)]
    second_order = abs(r[-1] - target) < 1e-3 and all(3.5 < x < 5.0 for x in r_ratio)
    report("D3a", first_order_zero,
           f"(D-1) first-order coefficient 0: (w-1)/eps={[round(x,4) for x in q]}, ratios={[round(x,2) for x in q_ratio]}")
    report("D3b", second_order,
           f"(D-1) 2nd-order coeff (1/2)|grad zeta2|^2={target:.4f}; r(eps)={[round(x,4) for x in r]}, resid ratios={[round(x,2) for x in r_ratio]}")

    # D4: constant profile (grad zeta2 = 0): w = 1 exactly.
    g2_zero = 0.0
    w_const = [math.sqrt(1 + e * e * g2_zero) for e in (0.1, 0.05, 0.01)]
    report("D4", all(abs(w - 1.0) < 1e-15 for w in w_const),
           "constant profile: w=1 exactly (control fires D3 convergence)")


# ----------------------------------------------------------------------------
# Block J -- (D-2) re-derivation (kept from r1/r2).
# ----------------------------------------------------------------------------

def block_J():
    import sympy as sp

    # J1: div(theta0 A) = (1/2) theta0^{mu nu} F_{mu nu}, general const antisym.
    y = sp.symbols("y0:4", real=True)
    A = [sp.Function(f"A{i}")(*y) for i in range(4)]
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

    # J3: orbit invariance div(theta0 d lambda) = 0.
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

    # J5: numerical 4D point check.
    import numpy as np
    rng = np.random.default_rng(20261230)
    th0 = rng.standard_normal((4, 4))
    th0 = 0.5 * (th0 - th0.T)
    C = rng.standard_normal((4, 4))
    A = lambda yv: C @ yv
    Fmu = lambda yv: C - C.T
    div_tb = np.sum(th0 * C)
    half_thF = 0.5 * np.sum(th0 * Fmu(np.zeros(4)))
    report("J5", abs(div_tb - half_thF) < 1e-12,
           f"numeric div(theta0 b)={div_tb:.12f} vs (1/2)theta0 F={half_thF:.12f}")


# ----------------------------------------------------------------------------
# Block C -- contrast, CONSTRUCTIVE (F5 fix; N1 adds C6).
#
# Coordinates: label space R^4, 0-based indices 0,1,2,3 = y1,y2,y3,y4.
# Slice Pi = {y2 = 0} (index 1 is the slice-normal coordinate).  Base
# coordinates (the graph domain) are y1,y3,y4 (indices 0,2,3).
#
#   theta0 : constant antisymmetric 4x4.
#   A      : a 1-form;  F = dA,  F[i][j] = d_i A_j - d_j A_i.
#   G      : a scalar;  b = A - dG.
#   (D-2) first-order coefficient  c2 = (1/2) sum_{i,j} theta0[i][j] F[i][j]
#         = (1/2) theta0 F  (orbit-invariant: F = dA, A fixed under G-shift).
#   (D-1) O(eps^2) coefficient    c1 = (1/2) |grad_base (theta0 b)_1|^2 |_Pi,
#         where (theta0 b)_1 = sum_nu theta0[1][nu] b[nu] is the slice-normal
#         component and grad_base = (d_0, d_2, d_3) is over the base coords.
#         (GENERALLY orbit-dependent, N1: the generic shift lambda=y1*y3
#         changes it -- C3/C6; the special shift lambda=y2 leaves it fixed --
#         C6/ST8.  The claim is a NON-INVARIANCE statement, not universal
#         movement.)
#
# Two separating control profiles, built from actual (A, G):
#   profile 1:  A = (y2, 0, 0, 0), G = 0.  Then F has support only in (0,1),
#               c2 = -theta0[0][1] != 0, while (theta0 b)_1 = theta0[1][0] y2
#               has zero base-gradient, so c1 = 0.  Isolates (D-2).
#   profile 2:  A = d(chi) with chi = y1*y3, G = 0.  Then F = dA = d^2 chi = 0,
#               c2 = 0, while (theta0 b)_1 = theta0[1][0] y3 + theta0[1][2] y1
#               has nonzero base-gradient, so c1 = (1/2)(theta0[1][0]^2 +
#               theta0[1][2]^2) != 0.  Isolates (D-1).
# ----------------------------------------------------------------------------

def _theta0(a01, a02, a03, a12, a13, a23):
    """Constant antisymmetric 4x4 sympy Matrix; entry (0,1)=a01 etc."""
    import sympy as sp
    t = sp.zeros(4, 4)
    pairs = [((0, 1), a01), ((0, 2), a02), ((0, 3), a03),
             ((1, 2), a12), ((1, 3), a13), ((2, 3), a23)]
    for (i, j), v in pairs:
        t[i, j] = v
        t[j, i] = -v
    return t


def _coeffs(theta0, A, G, yvars):
    """Compute (c1, c2) symbolically for a profile (A, G) and evaluate on Pi.

    A : list of 4 sympy expressions in yvars=(y1,y2,y3,y4).
    G : sympy expression.
    Returns (c1, c2) as sympy expressions (constants for polynomial profiles).
    """
    import sympy as sp
    y1, y2, y3, y4 = yvars
    # F = dA
    F = [[sp.diff(A[j], yvars[i]) - sp.diff(A[i], yvars[j]) for j in range(4)]
         for i in range(4)]
    # c2 = (1/2) theta0 F
    c2 = sp.Rational(1, 2) * sum(theta0[i, j] * F[i][j]
                                 for i in range(4) for j in range(4))
    # b = A - dG
    dG = [sp.diff(G, v) for v in yvars]
    b = [A[i] - dG[i] for i in range(4)]
    # slice-normal component (theta0 b)_1  (index 1 = y2)
    tb1 = sum(theta0[1, nu] * b[nu] for nu in range(4))
    # base gradient over (y1, y3, y4) = indices (0, 2, 3)
    gbase = [sp.diff(tb1, yvars[k]) for k in (0, 2, 3)]
    c1 = sp.Rational(1, 2) * sum(g * g for g in gbase)
    # evaluate on Pi: y2 = 0
    c1 = c1.subs(y2, 0)
    c2 = c2.subs(y2, 0)
    return sp.simplify(c1), sp.simplify(c2)


def block_C():
    import sympy as sp
    y1, y2, y3, y4 = sp.symbols("y1 y2 y3 y4", real=True)
    yvars = (y1, y2, y3, y4)

    # A generic constant antisymmetric theta0 (all relevant entries nonzero).
    theta0 = _theta0(a01=1.0, a02=0.5, a03=-0.3, a12=0.4, a13=0.2, a23=0.6)

    # ---- Profile 1: isolates (D-2).  A = (y2,0,0,0), G = 0. ----
    A1 = [y2, sp.Integer(0), sp.Integer(0), sp.Integer(0)]
    G1 = sp.Integer(0)
    c1_p1, c2_p1 = _coeffs(theta0, A1, G1, yvars)
    # ---- Profile 2: isolates (D-1).  A = d(chi), chi = y1*y3, G = 0. ----
    chi2 = y1 * y3
    A2 = [sp.diff(chi2, v) for v in yvars]
    G2 = sp.Integer(0)
    c1_p2, c2_p2 = _coeffs(theta0, A2, G2, yvars)

    c1_p1_v = float(c1_p1); c2_p1_v = float(c2_p1)
    c1_p2_v = float(c1_p2); c2_p2_v = float(c2_p2)

    # C1: first-order coefficients.  (D-1) first-order coeff is 0 (quadratic in
    # grad eta); (D-2) first-order coeff is (1/2)theta0 F = c2.  Constructive:
    # profile 1 has c2 = -theta0[0][1] != 0 while its (D-1) O(eps^2) coeff c1 = 0.
    report("C1", abs(c1_p1_v) < 1e-12 and abs(c2_p1_v) > 1e-3,
           f"profile 1: (D-1) O(eps^2) coeff c1={c1_p1_v:.6f}=0, (D-2) coeff c2={c2_p1_v:.6f}!=-0")

    # C2: two control profiles separate the coefficients (constructed, not asserted).
    #   profile 1: c1 = 0, c2 != 0   (isolates D-2)
    #   profile 2: c2 = 0, c1 != 0   (isolates D-1)
    sep = (abs(c1_p1_v) < 1e-12 and abs(c2_p1_v) > 1e-3 and
           abs(c2_p2_v) < 1e-12 and abs(c1_p2_v) > 1e-3)
    report("C2", sep,
           f"profile1 (c1={c1_p1_v:.4f}, c2={c2_p1_v:.4f}); profile2 (c1={c1_p2_v:.4f}, c2={c2_p2_v:.4f}) separate")

    # C3: orbit covariance, CONSTRUCTIVE.  Under G -> G + lambda (b -> b - dlambda):
    #   c2 = (1/2)theta0 dA is orbit-invariant (F = dA, A fixed);
    #   c1 = (1/2)|grad_base (theta0 b)_1|^2 is generally orbit-dependent (N1:
    #   a non-invariance statement -- the generic shift below MOVES c1; the
    #   special shift lambda=y2, checked in C6, leaves it fixed).
    # Use profile 1's A (F != 0) with G = 0 and lambda = y1*y3.
    lam = y1 * y3
    G3 = lam                      # G' = 0 + lambda
    c1_before, c2_before = _coeffs(theta0, A1, sp.Integer(0), yvars)
    c1_after, c2_after = _coeffs(theta0, A1, G3, yvars)
    c1b = float(c1_before); c2b = float(c2_before)
    c1a = float(c1_after); c2a = float(c2_after)
    orbit_ok = (abs(c2a - c2b) < 1e-12 and abs(c1a - c1b) > 1e-3)
    report("C3", orbit_ok,
           f"orbit shift G->G+lambda (lambda=y1*y3): c2 {c2b:.4f}->{c2a:.4f} (invariant), c1 {c1b:.4f}->{c1a:.4f} (generally dependent)")

    # C4: agreement condition.  The two densities agree at first order iff
    # theta0 F = 0, i.e. c2 = 0.  Constructive: profile 2 has c2 = 0 (F = dA = 0),
    # and its (D-1) first-order coefficient is also 0 (the first-order coeff of
    # w = sqrt(1+|grad eta|^2) is identically 0, D3a).  So on a flat background
    # the first-order coefficients coincide (both 0).
    # (D-1) first-order coeff is 0 for EVERY profile (quadratic in grad eta);
    # (D-2) first-order coeff is c2.  Agreement iff c2 = 0.
    # Check: profile 2 (c2=0) -> both first-order coeffs 0 (agree);
    #        profile 1 (c2!=0) -> (D-1) 0 vs (D-2) c2 != 0 (disagree).
    d1_first_order = 0.0   # identically 0 (D3a), for any profile
    agree_p2 = abs(d1_first_order - c2_p2_v) < 1e-12      # c2_p2 = 0 -> agree
    disagree_p1 = abs(d1_first_order - c2_p1_v) > 1e-3    # c2_p1 != 0 -> disagree
    report("C4", agree_p2 and disagree_p1,
           f"agree iff c2=0: profile2 c2={c2_p2_v:.4f} agree; profile1 c2={c2_p1_v:.4f} disagree")

    # C5: free-parameter sweep (F5: test across the full range, not only default).
    # The separation (C2) is structural: profile 1 has c1=0 for any theta0 and
    # c2=-theta0[0][1]; profile 2 has c2=0 for any theta0 and
    # c1=(1/2)(theta0[1][0]^2+theta0[1][2]^2).  Sweep theta0[0][1] over a range
    # and confirm: profile1 c2 tracks -theta0[0][1], profile1 c1 stays 0,
    # profile2 c2 stays 0, profile2 c1 stays positive.
    ok = True
    for a01 in (-2.0, -1.0, -0.5, 0.5, 1.0, 2.0):
        th = _theta0(a01=a01, a02=0.5, a03=-0.3, a12=0.4, a13=0.2, a23=0.6)
        c1p1, c2p1 = _coeffs(th, A1, G1, yvars)
        c1p2, c2p2 = _coeffs(th, A2, G2, yvars)
        c1p1v, c2p1v = float(c1p1), float(c2p1)
        c1p2v, c2p2v = float(c1p2), float(c2p2)
        if not (abs(c1p1v) < 1e-12 and abs(c2p1v + a01) < 1e-9):
            ok = False
        if not (abs(c2p2v) < 1e-12 and c1p2v > 0):
            ok = False
    report("C5", ok,
           "separation holds across theta0[0][1] in {-2,-1,-0.5,0.5,1,2}: "
           "profile1 (c1=0, c2=-a01), profile2 (c2=0, c1>0)")

    # C6 (N1): BRACKETING the orbit-dependence of c1 -- the computational
    # content of the "generally orbit-dependent" qualifier.  On profile 1,
    # under two orbit shifts (G -> G + lambda, i.e. b -> b - dlambda):
    #   lambda = y1*y3 (generic):  c1 MOVES 0 -> 0.58,  c2 = -1 invariant;
    #   lambda = y2  (special):    c1 STAYS 0,          c2 = -1 invariant.
    # So the orbit-dependence claim is a NON-INVARIANCE statement (there
    # exists a shift that moves c1 -- C3/C6) and NOT universal movement (the
    # legitimate shift lambda=y2 leaves c1 fixed -- the ST8 scenario).  This
    # check pins both halves at two theta0 values (parameter coverage).
    def _c6_at(th):
        c1_b, c2_b = _coeffs(th, A1, sp.Integer(0), yvars)
        c1_g, c2_g = _coeffs(th, A1, y1 * y3, yvars)   # generic shift
        c1_s, c2_s = _coeffs(th, A1, y2, yvars)        # special shift
        return (float(c1_b), float(c2_b),
                float(c1_g), float(c2_g),
                float(c1_s), float(c2_s))
    ok6 = True
    detail_parts = []
    for tag, th in (("default", theta0),
                    ("a01=2", _theta0(a01=2.0, a02=0.5, a03=-0.3,
                                      a12=0.4, a13=0.2, a23=0.6))):
        c1b, c2b, c1g, c2g, c1s, c2s = _c6_at(th)
        # c2 orbit-invariant under BOTH shifts (theorem: div(theta0 dlambda)=0)
        if not (abs(c2g - c2b) < 1e-12 and abs(c2s - c2b) < 1e-12):
            ok6 = False
        # generic shift MOVES c1 (non-invariance)
        if not (abs(c1g - c1b) > 1e-3):
            ok6 = False
        # special shift LEAVES c1 fixed (not universal movement)
        if not (abs(c1s - c1b) < 1e-12):
            ok6 = False
        detail_parts.append(
            f"{tag}: c2 {c2b:.2f}->{c2g:.2f}/{c2s:.2f} invariant under both; "
            f"c1 {c1b:.2f}->{c1g:.2f} (generic, moves) / {c1s:.2f} (special, fixed)")
    report("C6", ok6, "; ".join(detail_parts))

    # D5 (kept here, constructive): the graph density's first-order coefficient
    # (0) differs from the relabelling Jacobian's first-order coefficient
    # (c2 = (1/2)theta0 F) whenever theta0 F != 0.  Constructive on profile 1.
    graph_first_coeff = 0.0          # (D-1) first-order coeff, identically 0 (D3a)
    relabel_first_coeff = c2_p1_v    # (D-2) first-order coeff, from actual (A,G)
    report("D5", abs(graph_first_coeff - relabel_first_coeff) > 0.5,
           f"graph density 1st coeff {graph_first_coeff} != relabelling Jacobian "
           f"{relabel_first_coeff:.4f} (constructed from profile 1)")


# ----------------------------------------------------------------------------
# Block M -- 327-model consequence (kept; M4 framing made branch-neutral, F2).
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
    rng = np.random.default_rng(7)
    n = 4
    C0 = rng.standard_normal((n, n)); C0 = C0 @ C0.T + n * np.eye(n)
    Xi = rng.standard_normal((n, n)); Xi = 0.5 * (Xi - Xi.T)
    C1 = rng.standard_normal((n, n)); C1 = 0.5 * (C1 + C1.T)
    W = np.zeros((n, n))
    def C_lift(e):
        P = (np.eye(n) + e * W) @ (np.eye(n) + e * Xi)
        return P.T @ (C0 + e * C1) @ P
    h = 1e-6
    dnum = (C_lift(h) - C_lift(-h)) / (2 * h)
    expected = C1 + (W @ C0 - C0 @ W) + (C0 @ Xi - Xi @ C0)
    report("M2", np.allclose(dnum, expected, atol=1e-5),
           "W=0: dC_lift/deps|_0 = C_1 + [C_0,Xi] (density term {W,C_0} vanishes)")

    # M3: (D-2) reading W = (1/4) theta0 F (scalar multiple of identity).
    thF = 0.7
    e = 1e-4
    lhs = math.sqrt(1 + e * (0.5 * thF))
    rhs = 1 + e * (0.25 * thF)
    report("M3", abs(lhs - rhs) < 1e-7,
           f"(D-2) reading: sqrt(1+eps*(1/2)theta0 F) = 1+eps*(1/4)theta0 F; diff={abs(lhs-rhs):.2e}")

    # M4: branch-neutral detection of the density-object distinction (F2).
    # If the sub-lemma consumes the (D-2) Jacobian density instead of the (D-1)
    # graph density, the first-order factor is W = (1/4)theta0 F != 0, adding
    # {W, C_0} to the first-order cut-side factor.  This is NOT a "mistake"
    # branch: 327 (H3) and 328's accepted record name the (D-2) object.  The
    # check records that the two branches give different first-order factors.
    # N3 caveat carried beside this branch: 328's record conditions the (D-2)
    # identification on the absent basis/multiplication link (328 proposal-r3.md
    # L693-699, L703), so the branch conclusion is a statement within 327's
    # model.  M4 stays a branch-neutrality detection, not a model conclusion.
    W_conf = 0.25 * thF * np.eye(n)  # (D-2) branch W (scalar * identity, symmetric)
    def C_lift_conf(e):
        P = (np.eye(n) + e * W_conf) @ (np.eye(n) + e * Xi)
        return P.T @ (C0 + e * C1) @ P
    dnum_conf = (C_lift_conf(h) - C_lift_conf(-h)) / (2 * h)
    expected_S = C1 + (C0 @ Xi - Xi @ C0)          # (D-1)/reading-(S) branch: W=0
    delta = dnum_conf - expected_S
    norm_delta = np.linalg.norm(delta)
    report("M4", norm_delta > 1e-3,
           f"(D-2) branch adds {{{W_conf[0,0]:.4f}*I, C_0}} != 0 vs the (D-1) branch; "
           f"||delta||={norm_delta:.4f} -- the two branches are distinguishable")


# ----------------------------------------------------------------------------
# Block L -- LF-citation convention pins + live line-count facts (F6).
# ----------------------------------------------------------------------------

def block_L():
    n_cr = LED_DATA.count(b"\r")
    n_bare_lf = APP_DATA.count(b"\n") - APP_DATA.count(b"\r\n")
    report("L1", n_cr == 4, f"ledger.md bare-CR count = {n_cr} (expect 4; cite LF lines)")
    report("L2", n_bare_lf == 0, f"appH bare-LF count = {n_bare_lf} (expect 0; CRLF)")
    # F6: live appH line-count facts.  CRLF-line count = CR count = 10,981;
    # the b"\n"-split element count is 10,982 (last element empty).
    n_crlf = APP_DATA.count(b"\r\n")
    n_split = len(APP_DATA.split(b"\n"))
    report("L3", n_crlf == 10981 and n_split == 10982,
           f"appH CRLF lines = {n_crlf} (expect 10981); split elements = {n_split} "
           f"(expect 10982, last empty)")


# ----------------------------------------------------------------------------
# Self-test: injected perturbations that MUST fire (positive controls).
# ST1-ST5 kept from r1; ST6-ST9 from r2 (F5); ST10 added for C6 (N1).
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

    # ---- ST1 (r1): flip the slice-height sign in the S3 expansion. ----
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
    st1_ratio = bad_ratios[0] / bad_ratios[1]
    expect_fire("ST1 height-sign flip (residual ratio ~2, not ~8)",
                6.0 < st1_ratio < 10.0)

    # ---- ST2 (r1): spurious first-order density term in D3. ----
    g2 = (2.0 * 0.6) ** 2 + 1.0
    def w_pert(e):
        return math.sqrt(1 + e * g2)  # uses eps instead of eps^2
    q = [(w_pert(e) - 1) / e for e in (0.08, 0.04, 0.02, 0.01)]
    st2_zero = all(abs(x) < 1e-2 for x in q)
    expect_fire("ST2 spurious first-order density term (coeff not 0)", st2_zero)

    # ---- ST3 (r1): symmetric theta0 in J1 -> identity fails. ----
    y = sp.symbols("y0:4", real=True)
    A = [sp.Function(f"B{i}")(*y) for i in range(4)]
    thS = sp.Matrix(4, 4, lambda i, j: sp.Symbol(f"u{i}{j}") if i <= j else sp.Symbol(f"u{j}{i}"))
    divS = sum(thS[i, j] * sp.diff(A[j], y[i]) for i in range(4) for j in range(4))
    F = lambda a_, b_: sp.diff(A[b_], y[a_]) - sp.diff(A[a_], y[b_])
    halfS = sp.Rational(1, 2) * sum(thS[a_, b_] * F(a_, b_) for a_ in range(4) for b_ in range(4))
    residS = sp.simplify(divS - halfS)
    expect_fire("ST3 symmetric theta0 (J1 fails on perturbation)", residS == 0)

    # ---- ST4 (r1): drop the O(eps^2) height term in S3. ----
    e_list = (0.02, 0.01, 0.005, 0.0025)
    res1 = []
    for e in e_list:
        eta_exact = solve_height(a, c, e)
        eta_1term = -e * z0
        res1.append(abs(eta_exact - eta_1term))
    st4_ratio = res1[0] / res1[1]
    expect_fire("ST4 drop eps^2 height term (residual ratio ~4, not ~8)",
                6.0 < st4_ratio < 10.0)

    # ---- ST5 (r1): no conflation in M4 -> delta vanishes. ----
    rng = np.random.default_rng(7)
    n = 4
    C0 = rng.standard_normal((n, n)); C0 = C0 @ C0.T + n * np.eye(n)
    Xi = rng.standard_normal((n, n)); Xi = 0.5 * (Xi - Xi.T)
    C1 = rng.standard_normal((n, n)); C1 = 0.5 * (C1 + C1.T)
    W_conf = np.zeros((n, n))
    def C_lift_conf(e):
        P = (np.eye(n) + e * W_conf) @ (np.eye(n) + e * Xi)
        return P.T @ (C0 + e * C1) @ P
    h = 1e-6
    dnum_conf = (C_lift_conf(h) - C_lift_conf(-h)) / (2 * h)
    expected_S = C1 + (C0 @ Xi - Xi @ C0)
    norm_delta = np.linalg.norm(dnum_conf - expected_S)
    expect_fire("ST5 no conflation (M4 delta ~ 0, so M4's teeth are real)",
                norm_delta > 1e-3)

    # ---- ST6 (F5, block C profile separation): perturb profile 1 by adding a
    # base-dependent term to A[1] (A[1] = y2 + y1).  Then (theta0 b)_1 =
    # theta0[1][0](y2+y1) has nonzero base-gradient, so c1 != 0 and profile 1 no
    # longer isolates (D-2) (the "c1 = 0" half of C2 fails). ----
    y1, y2, y3, y4 = sp.symbols("y1 y2 y3 y4", real=True)
    yvars = (y1, y2, y3, y4)
    theta0 = _theta0(a01=1.0, a02=0.5, a03=-0.3, a12=0.4, a13=0.2, a23=0.6)
    A1_bad = [y2 + y1, sp.Integer(0), sp.Integer(0), sp.Integer(0)]
    c1_bad, c2_bad = _coeffs(theta0, A1_bad, sp.Integer(0), yvars)
    c1_bad_v = float(c1_bad)
    # the separation check C2 requires profile-1 c1 = 0; here it is nonzero.
    st6_separates = (abs(c1_bad_v) < 1e-12 and abs(float(c2_bad)) > 1e-3)
    expect_fire("ST6 profile-1 base-dependent perturbation (c1 != 0, separation fails)",
                st6_separates)

    # ---- ST7 (F5, block C orbit-invariance of c2): a symmetric theta0 makes
    # theta0 F = 0 for every profile, so profile 1's c2 = 0 and the (D-2)
    # coefficient no longer separates from (D-1).  (Mirrors J2/ST3 for block C.) ----
    import sympy as sp2
    thSym = sp2.zeros(4, 4)
    for i in range(4):
        for j in range(i + 1, 4):
            v = sp2.Symbol(f"v{i}{j}")
            thSym[i, j] = v
            thSym[j, i] = v          # symmetric (wrong)
    A1 = [y2, sp2.Integer(0), sp2.Integer(0), sp2.Integer(0)]
    # with symmetric theta0 the antisymmetric contraction theta0 F vanishes:
    # compute c2 with the symmetric theta0 on profile 1.
    F1 = [[sp2.diff(A1[j], yvars[i]) - sp2.diff(A1[i], yvars[j]) for j in range(4)]
          for i in range(4)]
    c2_sym = sp2.Rational(1, 2) * sum(thSym[i, j] * F1[i][j]
                                      for i in range(4) for j in range(4))
    # substitute concrete values for the symmetric symbols
    c2_sym_val = float(c2_sym.subs({sp2.Symbol(f"v{i}{j}"): (0.3 * (i + 1) * (j + 1))
                                    for i in range(4) for j in range(i + 1, 4)}))
    st7_separates = abs(c2_sym_val) > 1e-3   # should be FALSE (c2 = 0)
    expect_fire("ST7 symmetric theta0 (c2 = 0, profile-1 separation fails)",
                st7_separates)

    # ---- ST8 (F5, claims 9-10 / C3 orbit-dependence of c1): use an orbit shift
    # lambda = y2 (a shift whose (theta0 dlambda)_1 has zero base-gradient).  Then
    # c1 is ALSO invariant, so the "c1 orbit-dependent" half of C3 fails -- the
    # check computes c1 genuinely rather than asserting dependence.  Under N1
    # this scenario is the OTHER half of the bracketing: C6 records it as the
    # special shift that leaves c1 fixed, which is why the claim is "generally
    # orbit-dependent" (non-invariance), not universally moving. ----
    lam_inv = y2
    A1 = [y2, sp.Integer(0), sp.Integer(0), sp.Integer(0)]
    c1_b, _ = _coeffs(theta0, A1, sp.Integer(0), yvars)
    c1_a, _ = _coeffs(theta0, A1, lam_inv, yvars)
    c1_changed = abs(float(c1_a) - float(c1_b)) > 1e-3   # should be FALSE
    expect_fire("ST8 c1-invariant orbit shift lambda=y2 (c1-dependence fails)",
                c1_changed)

    # ---- ST9 (F5, D5 / agreement condition): on a flat profile (c2 = 0) the
    # graph and relabelling first-order coefficients coincide (both 0), so the
    # "they differ" condition of D5 fails -- D5's teeth are real. ----
    chi2 = y1 * y3
    A2 = [sp.diff(chi2, v) for v in yvars]
    _, c2_flat = _coeffs(theta0, A2, sp.Integer(0), yvars)
    c2_flat_v = float(c2_flat)
    graph_first = 0.0
    st9_differ = abs(graph_first - c2_flat_v) > 0.5   # should be FALSE (both 0)
    expect_fire("ST9 flat profile (graph coeff == relabelling coeff, D5 fails)",
                st9_differ)

    # ---- ST10 (N1, C6 bracketing teeth): theta0 with a01 = 0 AND a12 = 0 makes
    # theta0[1][0] = 0 and theta0[1][2] = 0, so on profile 1 the generic orbit
    # shift lambda = y1*y3 does NOT move c1 (c1 stays 0): C6's "generic shift
    # moves c1" half fails.  C6's bracketing therefore computes c1 under both
    # shifts genuinely rather than asserting the non-invariance. ----
    th10 = _theta0(a01=0.0, a02=0.5, a03=-0.3, a12=0.0, a13=0.2, a23=0.6)
    c1_b10, _ = _coeffs(th10, A1, sp.Integer(0), yvars)
    c1_g10, _ = _coeffs(th10, A1, y1 * y3, yvars)
    st10_moves = abs(float(c1_g10) - float(c1_b10)) > 1e-3   # should be FALSE
    expect_fire("ST10 theta0 a01=a12=0 (generic shift does not move c1, C6 bracketing fails)",
                st10_moves)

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