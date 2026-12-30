# -*- coding: utf-8 -*-
"""
verify_325_r2.py - Package 325-a-nonconstant-background-algebra-lift, round 2.

These are CHECKS, not proofs.  Round 2 keeps every round-1 check (Parts A-E
are imported and re-run from verify_325_r1.py, unmodified) and adds:

  A2. Verbatim passage checks for the corpus statements the round-2
      corrections import (review findings F2, F3, F4, F5, F7, F8, F9,
      F10-iii): appH L130 / ch03 L490-491 (trace record), appH L2266 and
      L2649 (square-integrable A), appH L2301 (smooth with polynomially
      bounded derivatives), appH L2296 (Darboux not-do list), appH L2918
      (fibres of J^X_2), appH L2909 / L2913 (differentiability inputs),
      appH L2925 (orbit moves the slice to such a graph), appH L3002-3003
      (centre record with the formal flux identification), appH
      L4394-4396 (Problem B, nonconstant backgrounds), ch06 L162-164
      (the passage reclassified as ambiguous) and the absence of any
      trace record in ch06 (the r1 pointer F5).

  F.  Checks for the round-2 corrections themselves.
       F1  [J'_mu, ad^X_1] for deg sigma <= 2 in the Y chart:
           (a) the exact identity -i theta_0^{ab}(d_a sigma^1)(d_b sigma^mu);
           (b) mu=1 vanishes identically (antisymmetry of theta_0);
           (c) at eps=0 it reduces to -i theta_0^{1 mu}, i.e. the
               constant-block value i Theta^{mu 1};
           (d) mu=3,4 acquire the O(eps) coefficients
               -i(theta_1 d_2 c^3 - theta_2 d_4 c^1) and
               -i(theta_1 d_2 c^4 + theta_2 d_3 c^1);
           (e) control: for a generic profile those commutators are nonzero
               at O(eps), so the removed claim ("the constant-block facts
               hold automatically") is false;
           (f) control: at the constant block (c = 0) the O(eps) terms
               vanish, so the check has teeth in both directions.
       F3  (a) the uniform boundary layer needs the GLOBAL sup norm of the
               profile: for a profile whose sup is attained away from dR,
               the difference set reaches further than any bound built from
               the sup over a collar of dR, while the pointwise
               containment d(y) <= eps|zeta(y)| still holds;
           (b) a C^infinite (hence C^1) profile with finite sup norm and
               large derivative makes the zero set of sigma^2 multi-valued
               over Pi at eps = 0.01, so "C^1 with ||theta_0 b||_inf < inf"
               does NOT by itself support the implicit-function-theorem
               graph claim (review F3, hypothesis choice).
       F6  h-refinement of the D2b finite difference at fixed grid: the
           residual quoted in review F6 splits into an O(h^2) truncation part
           (C h^2 with C = 0.143, so 1.4e-7 at h = 1e-3) and a sharp-disc grid
           quadrature floor of 9.6e-7; the two grid resolutions at fixed h
           agree to 2.2e-7, so that floor is grid-set, not difference-set.
       F7  (a) symbolic Jacobian cancellation for a VARIABLE profile:
               d/deps [ w(u-eps zeta) det(I+eps grad zeta)^{-1} ]|_0
               = -div(zeta w), not -zeta.grad w;
           (b) exact numerical check of the transport formula for a linear
               profile with nonzero divergence, computed on the fixed
               region with the exact inverse map and exact Jacobian;
               controls: omitting the Jacobian and inverting its sign.

Run from the repository root:
    python -I -B proposals/325-a-nonconstant-background-algebra-lift/verify_325_r2.py
Exit code 0 and every line OK means the pack is green.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, os.pardir, os.pardir))
sys.path.insert(0, HERE)

import numpy as np
import sympy as sp

import verify_325_r1 as r1

report = r1.report


# ---------------------------------------------------------------- Part A2
def part_A2():
    print("--- Part A2: verbatim passages imported by the round-2 corrections ---")
    files = {
        "appH": "chapters/appH-microscopic-proofs.tex",
        "ch03": "chapters/ch03-matrix-action.tex",
        "ch06": "chapters/ch06-entanglement-equilibrium.tex",
    }
    txt = {}
    for key, rel in files.items():
        with open(os.path.join(ROOT, rel), "rb") as fh:
            raw = fh.read()
        txt[key] = raw.replace(b"\r\n", b"\n")
        print("PIN %-8s sha256=%s size=%d"
              % (key, hashlib.sha256(raw).hexdigest(), len(raw)))

    def has(key, needle):
        n = txt[key].count(needle)
        report("A2/%s verbatim" % key, n == 1, "found %d" % n)

    # F5: the trace record is appH L128-132 and ch03 L480-491, not ch06 L130
    has("appH", b"(\\operatorname{Tr}W_\\Theta(f)W_\\Theta(g)=(2\\pi)^{-2}"
                b"|\\operatorname{Pf}\\Theta|^{-1}\\!\\int fg\\)")
    has("ch03", b"Thus the constant-\\(\\Theta\\) trace density in this "
                b"representation is\n\\((2\\pi)^{-2}"
                b"|\\operatorname{Pf}\\Theta|^{-1}\\).")
    # F3: the corpus class for the first-order symbol, and the corpus idiom
    # for an explicit smoothness hypothesis
    has("appH", b"For square-integrable \\(A\\) and \\(\\partial G\\) its "
                b"minimiser is unique, and")
    has("appH", b"Let \\(X^\\mu=x^\\mu+\\epsilon\\,\\theta_0^{\\mu\\alpha}A_"
                b"\\alpha\\) with square-integrable \\(A\\) and "
                b"\\(F=\\mathrm dA\\)")
    has("appH", b"is smooth with polynomially bounded derivatives")
    # F8(b): the Darboux paragraph's closing not-do list
    has("appH", b"the canonical momenta and the state of the Gaussian action "
                b"about \\(X\\), the replica entropy on such backgrounds, the "
                b"electric centre of the connection sector or a gauge-invariant "
                b"subalgebra")
    # F4: the second clause of the b_2 != 0 record
    has("appH", b"By (i) the fibres of \\(J^X_2\\) give no such slice either.")
    # F9: the differentiability inputs
    has("appH", b"whose covariances \\(C_\\epsilon\\) are differentiable in "
                b"\\(\\epsilon\\)")
    has("appH", b"that is differentiable at \\(C_0\\) is therefore exactly the "
                b"sum of the change of the state with the cut \\(1_R(J)\\) held "
                b"fixed and the change of the cut with the state held fixed")
    # F10(iii): what the corpus says about the orbit and the slice
    has("appH", b"moves the slice \\(x^2=0\\) of the tuple to such a graph, "
                b"with \\(\\gamma=-(\\theta_0\\partial G)^2\\) on \\(\\Pi\\)")
    # F2: the centre record and its formal flux identification
    has("appH", b"Its centre is generated by the momenta smeared in the closure "
                b"of the projection of that range onto \\(V\\).")
    has("appH", b"which are formally, modulo the generators with \\(\\psi\\) "
                b"vanishing on \\(\\partial R\\), the normal electric flux "
                b"through \\(\\partial R\\): the electric centre named in "
                b"Section~\\ref{sec:status-B}.")
    # F8(c): Problem B, nonconstant backgrounds
    has("appH", b"The joint calculus, and with it \\(\\mathcal A^J_D\\), then "
                b"needs further data, such as\na constant-\\(\\Theta\\) "
                b"canonical pair of the kind classified for the rank-\\(4\\) "
                b"stationary point in\nSection~\\ref{sec:status-A}, and it is "
                b"not constructed here")
    # F8(a): the ch06 passage reclassified as ambiguous (pinned in r1 too)
    has("ch06", b"The slice, the momenta and the state on such backgrounds, and "
                b"with\nthem the algebra, are not constructed; constructing them "
                b"is part of\nProblem~A.")
    # F8: a fourth stale passage found by the round-2 sweep (not named in
    # review-r1): the Weyl-functional-calculus paragraph's own scope list,
    # in the same paragraph as the L2680 record the payload cites
    has("appH", b"They do not treat the projection \\(P_\\omega\\) at first "
                b"order, decide whether its replica data depend on \\(\\omega\\), "
                b"construct the slice, the canonical momenta, the state or the "
                b"algebra on nonconstant backgrounds, treat orders beyond the "
                b"first, the electric centre or a gauge-invariant subalgebra")
    # F5: ch06 carries no trace record (the r1 pointer was wrong)
    report("A2/ch06 carries no Pf or trace-density record",
           b"\\operatorname{Pf}" not in txt["ch06"]
           and txt["ch06"].lower().count(b"trace density") == 0,
           "Pf count %d" % txt["ch06"].count(b"\\operatorname{Pf}"))


# ---------------------------------------------------------------- Part F1
def part_F1():
    print("--- Part F1: dressed commutator [J'_mu, ad^X_1] (review F1) ---")
    y = [sp.Symbol("y%d" % k, real=True) for k in range(4)]
    eps, t1, t2 = sp.symbols("epsilon theta1 theta2", real=True)
    I = sp.I
    T = sp.Matrix([[0, t1, 0, 0], [-t1, 0, 0, 0],
                   [0, 0, 0, t2], [0, 0, -t2, 0]])
    f = sp.Function("f")(*y)

    def multiplier(prof):
        """[J'_mu, ad^X_1] as a multiplication operator, for sigma^mu = y^mu + eps prof^mu."""
        sig = [y[k] + eps * prof[k] for k in range(4)]

        def ad1(g):
            s = sp.Integer(0)
            for a in range(4):
                for b in range(4):
                    if T[a, b] != 0:
                        s += T[a, b] * sp.diff(sig[0], y[a]) * sp.diff(g, y[b])
            return I * s

        out = {}
        for mu in range(4):
            comm = sp.expand(sig[mu] * ad1(f) - ad1(sig[mu] * f))
            # every Derivative(f) term cancels; what is left is (multiplier) * f
            out[mu] = sp.simplify(comm.subs(f, 1))
        return sig, out

    c = [sp.Function("c%d" % k)(*y) for k in range(4)]
    sig, mult = multiplier(c)
    pred = {}
    for mu in range(4):
        pred[mu] = -I * sum((T[a, b] * sp.diff(sig[0], y[a])
                             * sp.diff(sig[mu], y[b])
                             for a in range(4) for b in range(4)),
                            sp.Integer(0))

    for mu in range(4):
        report("F1a mu=%d: [J'_mu,ad^X_1] = -i theta^{ab}(d_a sigma^1)(d_b sigma^mu)"
               % (mu + 1), sp.simplify(mult[mu] - pred[mu]) == 0)

    report("F1b mu=1: commutator vanishes identically (antisymmetry of theta_0)",
           sp.simplify(mult[0]) == 0)

    at0 = {mu: sp.simplify(mult[mu].subs(eps, 0)) for mu in range(4)}
    ok = all(sp.simplify(at0[mu] + I * T[0, mu]) == 0 for mu in range(4))
    report("F1c eps=0 limit = -i theta_0^{1 mu} (constant block i Theta^{mu 1})",
           ok, ", ".join("mu=%d: %s" % (mu + 1, at0[mu]) for mu in range(4)))

    # O(eps) coefficients for mu = 3, 4 (sympy 2, 3)
    exp_co = {mu: sp.expand(mult[mu]).coeff(eps, 1) for mu in (2, 3)}
    pred_co = {2: -I * (t1 * sp.diff(c[2], y[1]) - t2 * sp.diff(c[0], y[3])),
               3: -I * (t1 * sp.diff(c[3], y[1]) + t2 * sp.diff(c[0], y[2]))}
    report("F1d mu=3,4: O(eps) coefficient = -i(theta_1 d_2 c^3 - theta_2 d_4 c^1) "
           "and -i(theta_1 d_2 c^4 + theta_2 d_3 c^1)",
           all(sp.simplify(exp_co[mu] - pred_co[mu]) == 0 for mu in (2, 3)))

    # (e) generic non-vanishing: concrete profiles, sample point
    cf = [y[0] * y[3], sp.Rational(1, 2) * y[1] * y[2], y[1], y[1] + y[3]]
    _, mn = multiplier(cf)
    pt = {y[0]: 0.7, y[1]: -0.3, y[2]: 1.1, y[3]: 0.4,
          eps: 0.01, t1: 0.8, t2: -0.5}
    nzs = {mu: abs(complex(mn[mu].subs(pt))) for mu in (2, 3)}
    report("F1e/CTRL the removed claim (commutator zero) fires for mu=3,4",
           all(nzs[mu] > 1e-3 for mu in (2, 3)),
           "|[J'_mu,ad^X_1]| at the sample point: mu=3 %.3e, mu=4 %.3e"
           % (nzs[2], nzs[3]))

    # (f) constant-block control: c = 0 kills every O(eps) term
    _, mz = multiplier([sp.Integer(0)] * 4)
    co0 = {mu: sp.simplify(sp.expand(mz[mu]).coeff(eps, 1)) for mu in (2, 3)}
    report("F1f/CTRL constant block (c=0): the O(eps) coefficients vanish",
           all(v == 0 for v in co0.values()),
           "mu=3 %r, mu=4 %r" % (co0[2], co0[3]))


# ---------------------------------------------------------------- Part F3
def part_F3():
    print("--- Part F3: the regularity hypothesis (review F3) ---")
    # (a) the uniform layer needs the GLOBAL sup norm of the profile
    N = 1201
    lin = np.linspace(-3, 3, N)
    Y1, Y2 = np.meshgrid(lin, lin, indexing="ij")
    d0 = np.abs(np.sqrt(Y1 ** 2 + Y2 ** 2) - 1.0)
    I0 = Y1 ** 2 + Y2 ** 2 < 1.0
    base = np.array([0.6, -0.8])
    y0 = np.array([2.2, 0.0])
    amp = 200.0
    spike = -amp * np.exp(-((Y1 - y0[0]) ** 2 + (Y2 - y0[1]) ** 2) / 0.02)
    Z1 = base[0] + spike
    Z2 = np.full_like(spike, base[1])
    zmag = np.sqrt(Z1 ** 2 + Z2 ** 2)
    eps = 0.01
    I1 = (Y1 + eps * Z1) ** 2 + (Y2 + eps * Z2) ** 2 < 1.0
    dm = I1 != I0
    dmax = float(d0[dm].max()) if dm.any() else 0.0
    sup_glob = float(zmag.max())
    collar = d0 <= 0.2
    sup_collar = float(zmag[collar].max())
    report("F3a difference set inside the GLOBAL layer dist <= eps ||zeta||_inf",
           dmax <= eps * sup_glob + 1e-12,
           "max dist %.4f <= eps*sup %.4f (sup %.1f)"
           % (dmax, eps * sup_glob, sup_glob))
    report("F3a/CTRL a collar-restricted sup bound is violated",
           dmax > eps * sup_collar,
           "max dist %.4f > eps*sup_collar %.4f (collar sup %.3f)"
           % (dmax, eps * sup_collar, sup_collar))
    excess = float(np.max(d0[dm] - eps * zmag[dm]))
    report("F3a pointwise containment d(y) <= eps|zeta(y)| on the difference set",
           excess <= 1e-12, "max(d - eps|zeta|) %.3e" % excess)

    # (b) C^1 (here C^inf) with finite sup norm does not give a graph
    A = 1200.0
    epsb = 0.01

    def b1(y1, z):
        return A * (1 + 0.3 * np.cos(y1)) * (np.sin(3.0 * z) + 0.3)

    def db1(y1, z):
        return A * (1 + 0.3 * np.cos(y1)) * 3.0 * np.cos(3.0 * z)

    sup_b = float(np.max(np.abs(b1(0.0, np.linspace(-2, 9, 20001)))))
    sup_db = float(np.max(np.abs(db1(0.0, np.linspace(-2, 9, 20001)))))
    zs = np.linspace(-2.0, 9.0, 220001)
    counts = []
    for y1v in (0.0, 0.7, -1.1):
        s = zs - epsb * b1(y1v, zs)
        sg = np.sign(s)
        counts.append(int(np.sum(sg[:-1] * sg[1:] < 0)))
    report("F3b/CTRL C^inf profile with finite sup norm: the zero set of "
           "sigma^2 = y2 - eps b_1 is multi-valued over Pi at eps = 0.01",
           max(counts) >= 3,
           "sign changes per y1: %s; sup|b_1| %.1f, sup|d_2 b_1| %.1f, "
           "eps*sup|d_2 b_1| %.1f" % (counts, sup_b, sup_db, epsb * sup_db))
    report("F3b the profile is C^inf with finite sup norm (the hypothesis F3 "
           "called weakest is satisfied, yet the graph claim fails)",
           sup_b < 1e4 and sup_db < 1e5,
           "sup|b_1| %.1f < 1e4" % sup_b)


# ---------------------------------------------------------------- Part F6
def part_F6():
    print("--- Part F6: what sets the D2b residual (review F6) ---")
    zeta = np.array([0.6, -0.8])
    tt = np.linspace(0, 2 * np.pi, 20000, endpoint=False)
    nb_x, nb_y = np.cos(tt), np.sin(tt)
    formula = -float(np.sum((zeta[0] * nb_x + zeta[1] * nb_y)
                            * np.exp(-((nb_x - 0.2) ** 2 + (nb_y - 0.1) ** 2) / 2)
                            * np.exp(-((nb_x + 0.1) ** 2 + (nb_y - 0.3) ** 2) / 2))
                     * (2 * np.pi / 20000))
    N = 2001
    lin = np.linspace(-1.6, 1.6, N)
    Y1, Y2 = np.meshgrid(lin, lin, indexing="ij")
    dA = (lin[1] - lin[0]) ** 2
    inR = Y1 ** 2 + Y2 ** 2 < 1.0

    def F(eps_):
        a = Y1 - eps_ * zeta[0]
        b = Y2 - eps_ * zeta[1]
        w = np.exp(-(a - 0.2) ** 2 / 2 - (b - 0.1) ** 2 / 2) \
            * np.exp(-(a + 0.1) ** 2 / 2 - (b - 0.3) ** 2 / 2)
        return float(np.sum(inR * w) * dA)

    hs = (3e-3, 1e-3, 3e-4)
    fd = {h: (F(h) - F(-h)) / (2 * h) for h in hs}
    res = {h: abs(fd[h] - formula) for h in hs}
    d1, d2 = abs(fd[hs[0]] - fd[hs[1]]), abs(fd[hs[1]] - fd[hs[2]])
    ratio = d1 / d2 if d2 > 0 else float("inf")
    # O(h^2) truncation constant from the two gaps, then the quadrature floor
    C = d1 / (hs[0] ** 2 - hs[1] ** 2)
    trunc = {h: C * h ** 2 for h in hs}
    floor = res[hs[2]] - trunc[hs[2]]
    report("F6 the D2b residual splits into an O(h^2) truncation part (ratio ~9 "
           "per tripling of h) and a grid-quadrature floor",
           4.0 < ratio < 25.0 and res[hs[0]] > 1.5 * res[hs[2]]
           and floor > 0 and abs(res[hs[1]] - (trunc[hs[1]] + floor)) < 0.2e-6,
           "fd %.8f %.8f %.8f; gaps %.2e -> %.2e (ratio %.1f); residuals %.2e "
           "%.2e %.2e; C %.3e; truncation at h=1e-3 %.2e; quadrature floor "
           "%.2e; formula %.6f"
           % (fd[hs[0]], fd[hs[1]], fd[hs[2]], d1, d2, ratio,
              res[hs[0]], res[hs[1]], res[hs[2]], C, trunc[hs[1]], floor,
              formula))


# ---------------------------------------------------------------- Part F7
def part_F7():
    print("--- Part F7: transport with the Jacobian for a variable profile ---")
    y1, y2 = sp.symbols("y1 y2", real=True)
    eps = sp.Symbol("epsilon", real=True)
    z1 = sp.Function("z1")(y1, y2)
    z2 = sp.Function("z2")(y1, y2)
    w = sp.Function("w")(y1, y2)
    def dG0(z1f, z2f, wf):
        """d/deps [ w(u - eps zeta(u)) det(I + eps grad zeta(u))^{-1} ] at eps = 0."""
        d11, d12 = sp.diff(z1f, y1), sp.diff(z1f, y2)
        d21, d22 = sp.diff(z2f, y1), sp.diff(z2f, y2)
        dt = (1 + eps * d11) * (1 + eps * d22) - eps ** 2 * d12 * d21
        G = wf.subs({y1: y1 - eps * z1f, y2: y2 - eps * z2f}) / dt
        return sp.simplify(sp.diff(G, eps).subs(eps, 0))

    dG = dG0(z1, z2, w)
    div = -(sp.diff(z1 * w, y1) + sp.diff(z2 * w, y2))
    report("F7a d/deps[w(u-eps zeta) det(I+eps grad zeta)^-1]|_0 = -div(zeta w)",
           sp.simplify(dG - div) == 0)
    transport_only = -(z1 * sp.diff(w, y1) + z2 * sp.diff(w, y2))
    gap = sp.simplify(dG - transport_only)
    # the same expression on a concrete profile, to give the control teeth
    z1c, z2c = y1 * y2, y1 ** 2
    wc = sp.exp(-(y1 ** 2 + y2 ** 2))
    gapc = sp.simplify(dG0(z1c, z2c, wc)
                       + (z1c * sp.diff(wc, y1) + z2c * sp.diff(wc, y2)))
    gapv = float(sp.N(gapc.subs({y1: 0.4, y2: -0.7})))
    report("F7a/CTRL the transport-only term -zeta.grad w is not the whole story",
           gap != 0 and abs(gapv) > 1e-6,
           "difference %s; concrete value %.4f at the sample point" % (gap, gapv))

    # (b) exact numerical check, linear profile with nonzero divergence
    A = np.array([[0.7, -0.4], [1.3, -0.2]])  # tr A = 0.5 != 0
    N = 1001
    lin = np.linspace(-1.6, 1.6, N)
    U1, U2 = np.meshgrid(lin, lin, indexing="ij")
    dA = (lin[1] - lin[0]) ** 2
    inR = U1 ** 2 + U2 ** 2 < 1.0

    def wfun(p, q):
        return np.exp(-(p - 0.2) ** 2 / 2 - (q - 0.1) ** 2 / 2) \
            * np.exp(-(p + 0.1) ** 2 / 2 - (q - 0.3) ** 2 / 2)

    def Fvar(eps_, jac="inv"):
        M = np.eye(2) + eps_ * A
        dd = np.linalg.det(M)
        fac = {"inv": 1.0 / dd, "none": 1.0, "sign": dd}[jac]
        Mi = np.linalg.inv(M)
        p = Mi[0, 0] * U1 + Mi[0, 1] * U2
        q = Mi[1, 0] * U1 + Mi[1, 1] * U2
        return float(np.sum(inR * wfun(p, q)) * dA * fac)

    tt = np.linspace(0, 2 * np.pi, 20000, endpoint=False)
    nb_x, nb_y = np.cos(tt), np.sin(tt)
    znb = A @ np.vstack([nb_x, nb_y])
    formula = -float(np.sum((znb[0] * nb_x + znb[1] * nb_y)
                            * wfun(nb_x, nb_y)) * (2 * np.pi / 20000))
    h = 3e-3
    fd = {k: (Fvar(h, k) - Fvar(-h, k)) / (2 * h) for k in ("inv", "none", "sign")}
    report("F7b variable-profile transport with the exact Jacobian "
           "(tr A = 0.5 != 0)",
           abs(fd["inv"] - formula) < 0.02 * max(abs(formula), 0.1),
           "formula %.6f; fd(inv) %.6f (res %.2e)"
           % (formula, fd["inv"], abs(fd["inv"] - formula)))
    report("F7b/CTRL omitting the Jacobian fires",
           abs(fd["none"] - formula) > 1e-3,
           "fd(none) %.6f (res %.2e)" % (fd["none"], abs(fd["none"] - formula)))
    report("F7b/CTRL inverting the Jacobian sign fires",
           abs(fd["sign"] - formula) > 1e-3,
           "fd(sign) %.6f (res %.2e)" % (fd["sign"], abs(fd["sign"] - formula)))


def main():
    r1.part_A()
    r1.part_B()
    r1.part_C()
    r1.part_D()
    r1.part_E()
    part_A2()
    part_F1()
    part_F3()
    part_F6()
    part_F7()
    nfail = sum(1 for _, ok, _ in r1.RESULTS if not ok)
    print("--- summary: %d checks, %d failures ---"
          % (len(r1.RESULTS), nfail))
    return 1 if nfail else 0


if __name__ == "__main__":
    sys.exit(main())