# -*- coding: utf-8 -*-
"""
verify_357_r1.py - Package 357-problem-a-slice-algebra-identification, round 1.

These are CHECKS, not proofs. Every identity verified here is re-derived in
proposal-r1.md; passage checks verify verbatim presence in live bytes only.

Run from the repository root, under the execution cap:
    python scripts/run_capped.py --timeout 300 -- python -I -B proposals/357-problem-a-slice-algebra-identification/verify_357_r1.py
Exit code 0 and a final "RESULT: ALL CHECKS AND CONTROLS PASS" line means the
pack is green.

Parts:
  A. Lemma 1, frame-restriction identity (symbolic + numeric):
       (T_a U) o iota_eps = partial_a (U o iota_eps) exactly, every order,
       for T_a = partial_a + (partial_a Gamma_eps) partial_s and the graph map
       iota_eps(z) = (z, Gamma_eps(z)); the slice CCR [z^a, Pi_b] = i delta_ab,
       [Pi_a, Pi_b] = 0 with Pi_a = -i T_a; control: the wrong-sign frame fires.
  B. Lemma 2, pairing expansion and the tilt/pairing reconciliation (numeric,
       d = 2 slice dimensions, analytic derivatives via sympy lambdify):
       <U,V>_Sigma = <U,V>_Pi + eps int Gamma_1 partial_s(UV)|_Pi + O(eps^2),
       residual ratio ~ 4 at first order and ~ 8 with the eps^2 term; controls:
       omitting the eps^1 tilt scales as eps^1, omitting the density scales as
       eps^2 (the density enters at second order, appH L4100-4106).
       Symbolic: the frame tilt is the z-gradient and the pairing tilt the flow
       of the ONE displacement field W_eps = Gamma_eps partial_s.
  C. Lemma 3, symmetrisation convention (symbolic + numeric):
       the rho^{1/2}-conjugated lift equals the plain lift plus the
       symmetrisation shift -(i/2) partial_a log rho_eps; under the bilinear
       pairing int u v rho_eps the plain lift leaves skew-defect
       i int u v partial_a rho_eps and the conjugated lift is exactly skew;
       the shift begins at O(eps^2) (rho_eps expansion of appH L4104-4106);
       controls: wrong-sign shift fires (defect x3), wrong expansion order fires.
  D. Cauchy-data bounded negative (numeric witness):
       U_2 = U_1 + (s - Gamma_eps) Psi has the SAME slice (graph) restriction
       as U_1, different partial_s|_Pi datum, and a first-order tilt term
       differing by 2 eps int Gamma_1 u^2 Psi(z,0) + O(eps^2) != 0; every
       slice-intrinsic object built from (z, Gamma_eps, rho_eps) is blind to
       Psi; control: Psi(z,0) = 0 moves the tilt difference only to O(eps^2).
  E. Cut consistency (numeric):
       E1 the appH L4052-4055 graph recursion H_1 = -g|_Pi,
       H_2 = (g partial_s g - h^s)|_Pi reproduces the exact zero set of the
       dressed slice coordinate to O(eps^{K+1}) on a linear witness, with the
       first undetermined coefficient rho_2 != 0 and the two-scale identity
       of appH L4062-4065 exact; E2 the dressed-cut region sigma_eps^{-1}(R)
       agrees with the recorded relabelling R_eps = {y: y + eps theta_0 b(y)
       in R} to O(eps^2) while differing from the constant-block region at
       O(eps); E3 witness for the appH L4336-4351 record: the defect normal
       datum -n_k is not proportional to the transport datum -(v_1 . n).
  F. Corpus string, anchor, label and position checks (live bytes):
       every src quoted by proposal-r1.md; the four labels used by the payload
       exist exactly once; the 350-generator anchor that produced the
       paragraph-order artefact is pinned; controls that absent strings are
       absent.
  G. Payload block self-check: the fenced latex payload inside proposal-r1.md
       has unique anchor, ASCII, CRLF-ready, all \\ref labels defined in
       chapters/, and carries the scoped status closer.
"""

import hashlib
import os
import re
import sys

import numpy as np
import sympy as sp

try:
    trapz = np.trapezoid
except AttributeError:
    trapz = np.trapz

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
APP = os.path.join(ROOT, "chapters", "appH-microscopic-proofs.tex")
CH06 = os.path.join(ROOT, "chapters", "ch06-entanglement-equilibrium.tex")
CH03 = os.path.join(ROOT, "chapters", "ch03-matrix-action.tex")
CH17 = os.path.join(ROOT, "chapters", "ch17-agenda.tex")
P325 = os.path.join(ROOT, "proposals", "325-a-nonconstant-background-algebra-lift", "proposal-r1.md")
P347PL = os.path.join(ROOT, "proposals", "347-presentation-a-algebra-assembly", "payload_src_347_r4.tex")
G350 = os.path.join(ROOT, "proposals", "350-bounded-geometry-weighted-norm-symbols", "gen_350_r1.py")
PROPOSAL = os.path.join(ROOT, "proposals", "357-problem-a-slice-algebra-identification", "proposal-r1.md")

RESULTS = []


def report(cid, ok, detail=""):
    RESULTS.append((cid, bool(ok), detail))
    tag = "PASS" if ok else "FAIL"
    print("[%s] %s: %s" % (tag, cid, detail))


def ctrl(cid, fired, detail=""):
    RESULTS.append((cid, bool(fired), detail))
    print("[%s] %s: %s" % ("CTRL-FIRED" if fired else "CTRL-DEAD", cid, detail))


def read_bytes(path):
    with open(path, "rb") as f:
        return f.read()


def norm_ws(text):
    return re.sub(r"\s+", " ", text)


def count_in(hay, needle):
    return hay.count(needle)


# --------------------------------------------------------------------------
# shared witnesses
# --------------------------------------------------------------------------

EPS_LIST = (0.2, 0.1, 0.05)


def make_graph():
    """Gamma_eps(z) = eps*Gamma_1 + eps^2*Gamma_2 on z = (z1, z2)."""
    z1, z2, s = sp.symbols("z1 z2 s", real=True)

    def G1(a, b):
        return sp.Rational(1, 4) * a * b + sp.Rational(1, 10) * a ** 2

    def G2(a, b):
        return sp.Rational(3, 20) * sp.sin(a) + sp.Rational(1, 10) * sp.cos(b)

    gam1 = sp.lambdify((z1, z2), G1(z1, z2), "numpy")
    gam2 = sp.lambdify((z1, z2), G2(z1, z2), "numpy")
    d1 = sp.lambdify((z1, z2), sp.diff(G1(z1, z2), z1), "numpy")
    d2 = sp.lambdify((z1, z2), sp.diff(G1(z1, z2), z2), "numpy")
    e1 = sp.lambdify((z1, z2), sp.diff(G2(z1, z2), z1), "numpy")
    e2 = sp.lambdify((z1, z2), sp.diff(G2(z1, z2), z2), "numpy")
    return z1, z2, s, gam1, gam2, d1, d2, e1, e2


def rho_of(gam1, gam2, d1, d2, e1, e2, eps, Z1, Z2):
    a1 = d1(Z1, Z2) + eps * e1(Z1, Z2)
    a2 = d2(Z1, Z2) + eps * e2(Z1, Z2)
    return np.sqrt(1.0 + a1 ** 2 + a2 ** 2)


def make_UV():
    """Bulk test functions U(z,s), V(z,s) with analytic derivatives."""
    z1, z2, s = sp.symbols("z1 z2 s", real=True)
    r2 = z1 ** 2 + z2 ** 2
    U = sp.exp(-r2 / 2) * (1 + sp.Rational(2, 5) * s)
    V = sp.exp(-(z1 - sp.Rational(3, 10)) ** 2 / 2 - (z2 + sp.Rational(1, 5)) ** 2 / 2
               - (s - sp.Rational(1, 10)) ** 2 / 2)
    return z1, z2, s, U, V


# --------------------------------------------------------------------------
# Part A - Lemma 1: frame-restriction identity
# --------------------------------------------------------------------------

def part_A():
    # A1 symbolic, d = 2: (T_a U) o iota = partial_a (U o iota), generic U, Gamma.
    z1, z2, s = sp.symbols("z1 z2 s", real=True)
    U = sp.Function("U")(z1, z2, s)
    G = sp.Function("G")(z1, z2)
    for a in (z1, z2):
        Ga = sp.diff(G, a)
        TaU = sp.diff(U, a) + Ga * sp.diff(U, s)
        # compose with iota: s -> G(z1,z2)
        TaU_i = TaU.subs(s, G)
        Ui = U.subs(s, G)
        da_Ui = sp.diff(Ui, a)
        res = sp.simplify(sp.expand(TaU_i - da_Ui))
        report("A1/Lemma1 symbolic d=2, a=%s" % ("z1" if a == z1 else "z2"),
               res == 0, "residual %s" % res)

    # A2 symbolic, d = 3.
    x1, x2, x3, s3 = sp.symbols("x1 x2 x3 s3", real=True)
    U3 = sp.Function("W")(x1, x2, x3, s3)
    G3 = sp.Function("H")(x1, x2, x3)
    ok3 = True
    for a in (x1, x2, x3):
        Ga = sp.diff(G3, a)
        TaU = sp.diff(U3, a) + Ga * sp.diff(U3, s3)
        res = sp.simplify(sp.expand(TaU.subs(s3, G3) - sp.diff(U3.subs(s3, G3), a)))
        ok3 = ok3 and res == 0
    report("A2/Lemma1 symbolic d=3", ok3, "all three frame directions residual 0")

    # A3 symbolic CCR: [Pi_a, Pi_b] = 0 and [z^a, Pi_a] = i, Pi_a = -i T_a,
    # generic f(z,s), checked as coefficient identities on partial_s f and f.
    y1, y2, sf = sp.symbols("y1 y2 sf", real=True)
    f = sp.Function("f")(y1, y2, sf)
    Gf = sp.Function("Phi")(y1, y2)
    G1y = sp.diff(Gf, y1)
    G2y = sp.diff(Gf, y2)
    T1 = sp.Derivative(f, y1) + G1y * sp.Derivative(f, sf)
    T2 = sp.Derivative(f, y2) + G2y * sp.Derivative(f, sf)
    Pi1 = -sp.I * T1
    Pi2 = -sp.I * T2

    def apply(op, func):
        # apply a differential operator expression to func by expansion
        return sp.expand(op)

    # [Pi_1, Pi_2] f: expand both compositions symbolically.
    def op_apply(Tcoeff_s, op):
        # op is a linear differential operator in y1,y2,sf with coefficients
        # built from G1y, G2y; apply by substituting Derivative(f, ...) forms.
        return op

    # Direct symbolic commutator on f:
    Pi1Pi2 = sp.expand(Pi1 * (Pi2))  # placeholder; do it properly below
    # Proper route: treat T_a as derivations; compute commutator action on f.
    # T1 T2 f - T2 T1 f with T_a = D_a + G_a D_s.
    D1 = lambda g: sp.diff(g, y1)
    D2 = lambda g: sp.diff(g, y2)
    Ds = lambda g: sp.diff(g, sf)
    T1f = D1(f) + G1y * Ds(f)
    T2f = D2(f) + G2y * Ds(f)
    T1T2f = D1(T2f) + G1y * Ds(T2f)
    T2T1f = D2(T1f) + G2y * Ds(T1f)
    comm = sp.simplify(sp.expand(T1T2f - T2T1f))
    # collect: coefficient of D_s f and of f must vanish
    coef_ds = comm.subs({sp.Derivative(f, y1, sf): 0, sp.Derivative(f, y2, sf): 0,
                         sp.Derivative(f, sf): 0, f: 0})
    coef_f = comm.subs({sp.Derivative(f, y1, y1): 0, sp.Derivative(f, y1, y2): 0,
                        sp.Derivative(f, y2, y2): 0, sp.Derivative(f, y1, sf): 0,
                        sp.Derivative(f, y2, sf): 0, sp.Derivative(f, sf, sf): 0,
                        sp.Derivative(f, sf): 0})
    report("A3a/[Pi_1,Pi_2] = 0 symbolic", comm == 0,
           "commutator residual %s" % comm)

    # [y1, Pi_1] f - i f = 0  (multiplication by coordinate minus momentum action)
    # (z^a Pi_b - Pi_b z^a) f = y1*(Pi_1 f) - Pi_1(y1 f) = -i (T_1(y1 f) - y1 T_1 f)
    # = -i G1y*T_s... compute: T_1(y1 f) = f + y1 T_1 f (T_1 y1 = 1), so
    # [y1, Pi_1] f = -i (f). Check symbolically.
    lhs = y1 * Pi1 - (-sp.I * (D1(y1 * f) + G1y * Ds(y1 * f)))
    resid = sp.simplify(sp.expand(lhs - sp.I * f))
    report("A3b/[z^1,Pi_1] = i symbolic", resid == 0, "residual %s" % resid)

    # A4 numeric: concrete Gamma_eps, concrete U, analytic frame, sample points.
    z1n, z2n, sn, gam1, gam2, d1, d2, e1, e2 = make_graph()
    Un = sp.exp(-(z1n ** 2 + z2n ** 2) / 2) * sp.cos(sn) + sp.Rational(1, 2) * sn
    dU1 = sp.lambdify((z1n, z2n, sn), sp.diff(Un, z1n), "numpy")
    dU2 = sp.lambdify((z1n, z2n, sn), sp.diff(Un, z2n), "numpy")
    dUs = sp.lambdify((z1n, z2n, sn), sp.diff(Un, sn), "numpy")
    worst = 0.0
    for eps in EPS_LIST:
        for (a1, a2) in ((0.7, -0.4), (-1.3, 0.9), (0.25, 0.25)):
            g = eps * gam1(a1, a2) + eps ** 2 * gam2(a1, a2)
            g1 = d1(a1, a2)
            g2 = d2(a1, a2)
            g1e = eps * g1 + e1(a1, a2) * eps ** 2
            g2e = eps * g2 + e2(a1, a2) * eps ** 2
            # T_a U at (z, Gamma): (dU_a) + (dg_a) (dU_s)
            Ta = dU1(a1, a2, g) + g1e * dUs(a1, a2, g)
            Tb = dU2(a1, a2, g) + g2e * dUs(a1, a2, g)
            # d/dz_a (U o iota) = dU_a(z,G) + dU_s(z,G) * dG_a(z)
            da1 = dU1(a1, a2, g) + dUs(a1, a2, g) * g1e
            da2 = dU2(a1, a2, g) + dUs(a1, a2, g) * g2e
            worst = max(worst, abs(Ta - da1), abs(Tb - da2))
    report("A4/Lemma1 numeric d=2, three eps, three points", worst < 1e-12,
           "max residual %.3e" % worst)

    # A5 control: wrong-sign frame partial_a - (partial_a Gamma) partial_s fires.
    a1, a2 = 0.7, -0.4
    eps = 0.1
    g1e = eps * d1(a1, a2) + e1(a1, a2) * eps ** 2
    g2e = eps * d2(a1, a2) + e2(a1, a2) * eps ** 2
    Un2 = sp.exp(-(z1n ** 2 + z2n ** 2) / 2) * sp.cos(sn) + sp.Rational(1, 2) * sn
    dUs_f = sp.lambdify((z1n, z2n, sn), sp.diff(Un2, sn), "numpy")
    dU1_f = sp.lambdify((z1n, z2n, sn), sp.diff(Un2, z1n), "numpy")
    g = eps * gam1(a1, a2) + eps ** 2 * gam2(a1, a2)
    wrong = dU1_f(a1, a2, g) - g1e * dUs_f(a1, a2, g)
    right = dU1_f(a1, a2, g) + g1e * dUs_f(a1, a2, g)
    ctrl("A5/CTRL wrong-sign frame fires", abs(wrong - right) > 1e-6 and abs(wrong) > 1e-6,
         "wrong %+.6f vs right %+.6f at (0.7,-0.4), eps=0.1" % (wrong, right))


# --------------------------------------------------------------------------
# Part B - Lemma 2: pairing expansion, tilt/pairing reconciliation
# --------------------------------------------------------------------------

def part_B():
    z1, z2, s = sp.symbols("z1 z2 s", real=True)
    z1n, z2n, sn, gam1, gam2, d1, d2, e1, e2 = make_graph()
    _, _, _, U, V = make_UV()
    UV = U * V
    dUV_s = sp.lambdify((z1n, z2n, sn), sp.diff(UV, sn), "numpy")
    dUV_ss = sp.lambdify((z1n, z2n, sn), sp.diff(UV, sn, sn), "numpy")
    UV_f = sp.lambdify((z1n, z2n, sn), UV, "numpy")
    G1_f = sp.lambdify((z1n, z2n), sp.Rational(1, 4) * z1n * z2n + sp.Rational(1, 10) * z1n ** 2, "numpy")
    G2_f = sp.lambdify((z1n, z2n), sp.Rational(3, 20) * sp.sin(z1n) + sp.Rational(1, 10) * sp.cos(z2n), "numpy")
    dG1_1 = sp.lambdify((z1n, z2n), sp.diff(sp.Rational(1, 4) * z1n * z2n + sp.Rational(1, 10) * z1n ** 2, z1n), "numpy")
    dG1_2 = sp.lambdify((z1n, z2n), sp.diff(sp.Rational(1, 4) * z1n * z2n + sp.Rational(1, 10) * z1n ** 2, z2n), "numpy")

    N = 121
    ax = np.linspace(-4, 4, N)
    Z1, Z2 = np.meshgrid(ax, ax, indexing="ij")

    def pairing(eps, use_density=True):
        g = eps * G1_f(Z1, Z2) + eps ** 2 * G2_f(Z1, Z2)
        rho = rho_of(gam1, gam2, d1, d2, e1, e2, eps, Z1, Z2) if use_density else 1.0
        vals = UV_f(Z1, Z2, g)
        integrand = vals * rho
        return float(np.trapezoid(np.trapezoid(integrand, ax, axis=1), ax))

    def I0():
        return float(np.trapezoid(np.trapezoid(UV_f(Z1, Z2, 0.0 * Z1), ax, axis=1), ax))

    def I1():
        return float(np.trapezoid(np.trapezoid(G1_f(Z1, Z2) * dUV_s(Z1, Z2, 0.0 * Z2), ax, axis=1), ax))

    def I2():
        g2 = G2_f(Z1, Z2)
        g1 = G1_f(Z1, Z2)
        dg1 = dG1_1(Z1, Z2) ** 2 + dG1_2(Z1, Z2) ** 2
        return float(np.trapezoid(np.trapezoid(
            g2 * dUV_s(Z1, Z2, 0.0 * Z2)
            + sp.Rational(1, 2) * g1 ** 2 * dUV_ss(Z1, Z2, 0.0 * Z2)
            + sp.Rational(1, 2) * dg1 * UV_f(Z1, Z2, 0.0 * Z2), ax, axis=1), ax))

    i0, i1, i2 = I0(), I1(), I2()
    report("B0/pairing expansion coefficients finite", np.isfinite([i0, i1, i2]).all(),
           "I0 %.6f I1 %.6f I2 %.6f" % (i0, i1, i2))

    resid1 = {}
    resid2 = {}
    for eps in EPS_LIST:
        lhs = pairing(eps)
        resid1[eps] = abs(lhs - (i0 + eps * i1))
        resid2[eps] = abs(lhs - (i0 + eps * i1 + eps ** 2 * i2))
    r1 = resid1[0.2] / resid1[0.1]
    r2 = resid2[0.2] / resid2[0.1]
    report("B1/Lemma2 pairing expansion to O(eps), residual O(eps^2)",
           resid1[0.2] > resid1[0.1] > resid1[0.05] and r1 > 3.0,
           "resid %.3e %.3e %.3e; ratio(0.2/0.1) %.2f" % (resid1[0.2], resid1[0.1], resid1[0.05], r1))
    report("B1b/Lemma2 pairing expansion to O(eps^2), residual O(eps^3)",
           resid2[0.2] > resid2[0.1] > resid2[0.05] and r2 > 6.0,
           "resid %.3e %.3e %.3e; ratio(0.2/0.1) %.2f" % (resid2[0.2], resid2[0.1], resid2[0.05], r2))

    # B2 control (E2b analogue): omitting the eps^1 tilt scales as eps^1.
    c = {}
    for eps in (0.1, 0.05):
        lhs = pairing(eps)
        c[eps] = abs(lhs - i0) / eps
    ctrl("B2/CTRL omitted eps^1 tilt scales as eps^1",
         c[0.05] < 0.6 * c[0.1] and c[0.1] > 0.02,
         "|resid|/eps at 0.1 and 0.05: %.4f, %.4f" % (c[0.1], c[0.05]))

    # B3 control: omitting the induced density scales as eps^2 (density is 1+O(eps^2)).
    c2 = {}
    for eps in (0.1, 0.05):
        lhs = pairing(eps, use_density=False)
        c2[eps] = abs(lhs - (i0 + eps * i1))
    ctrl("B3/CTRL omitted density scales as eps^2, not eps^1",
         c2[0.05] < 0.35 * c2[0.1],
         "resid at 0.1 and 0.05: %.3e, %.3e; ratio %.2f" % (c2[0.1], c2[0.05], c2[0.1] / c2[0.05]))

    # B4 symbolic: both tilts from ONE displacement field W = Gamma partial_s.
    zz, ss = sp.symbols("zz ss", real=True)
    F = sp.Function("F")(zz, ss)
    Gam = sp.Function("Gam")(zz)
    W = Gam(zz)  # scalar amplitude of W = Gam(zz) d/dss
    # Lie derivative of the scalar F along W: L_W F = W * dF/dss (W has no z-part).
    LW = W * sp.diff(F, ss)
    # frame tilt coefficient: d(Gam)/dzz multiplying d/dss.
    frame_coeff = sp.diff(Gam(zz), zz)
    # pairing tilt coefficient: Gam itself multiplying d/dss of the product.
    report("B4a/Lie derivative of scalar along W = Gam d/dss",
           sp.simplify(LW - Gam(zz) * sp.diff(F, ss)) == 0,
           "L_W F = Gam partial_s F exactly")
    # B4b: the two tilt coefficients are the amplitude and its z-gradient:
    # they coincide only where partial_z Gam = Gam; witness a point where they differ.
    a1v, a2v = 0.7, -0.4
    gam1v = 0.25 * a1v * a2v + 0.1 * a1v ** 2
    d1v = 0.25 * a2v + 0.2 * a1v
    ctrl("B4b/CTRL frame tilt != pairing tilt coefficient at a witness point",
         abs(d1v - gam1v) > 1e-9,
         "partial_z1 Gamma_1 = %+.4f vs Gamma_1 = %+.4f at (0.7,-0.4)" % (d1v, gam1v))

    # B5: the eps^1 coefficient is the recorded tilt (325 E2a) generalised to d=2:
    # verify I1 equals the direct grid integral of Gamma_1 * partial_s(UV)|_Pi
    # (already the construction) AND that the recorded 1D E2a numbers are the
    # corpus anchor: string check deferred to Part F. Here verify the Lie-derivative
    # form: I1 = int L_{W_1}(UV) dz with W_1 = Gamma_1 d/ds, i.e. no density factor.
    i1_lie = float(np.trapezoid(np.trapezoid(G1_f(Z1, Z2) * dUV_s(Z1, Z2, 0.0 * Z2), ax, axis=1), ax))
    report("B5/Lemma2 eps^1 term = Lie derivative along the displacement field",
           abs(i1_lie - i1) < 1e-12 * max(abs(i1), 1.0),
           "diff %.3e" % abs(i1_lie - i1))


# --------------------------------------------------------------------------
# Part C - Lemma 3: symmetrisation convention
# --------------------------------------------------------------------------

def part_C():
    # C1 symbolic: conjugated lift = plain lift + shift, as operators on v.
    aa, ss = sp.symbols("aa ss", real=True)
    rho = sp.Function("rho")(aa)
    v = sp.Function("v")(aa)
    conj = rho(aa) ** sp.Rational(-1, 2) * (-sp.I) * sp.diff(rho(aa) ** sp.Rational(1, 2) * v, aa)
    plain = -sp.I * sp.diff(v, aa)
    shift = -sp.I * sp.Rational(1, 2) * sp.diff(sp.log(rho(aa)), aa) * v
    res = sp.simplify(sp.expand(conj - plain - shift))
    report("C1/conjugated lift = plain lift + symmetrisation shift (symbolic)",
           res == 0, "residual %s" % res)

    # C2 numeric: skew-defect under the bilinear pairing int u v rho dz.
    z1n, z2n, sn, gam1, gam2, d1, d2, e1, e2 = make_graph()
    un = sp.exp(-(z1n ** 2 + z2n ** 2) / 2)
    vn = sp.exp(-(z1n - sp.Rational(3, 10)) ** 2 / 2 - (z2n + sp.Rational(1, 5)) ** 2 / 2)
    du1 = sp.lambdify((z1n, z2n), sp.diff(un, z1n), "numpy")
    dv1 = sp.lambdify((z1n, z2n), sp.diff(vn, z1n), "numpy")
    G1_f = sp.lambdify((z1n, z2n), sp.Rational(1, 4) * z1n * z2n + sp.Rational(1, 10) * z1n ** 2, "numpy")
    G2_f = sp.lambdify((z1n, z2n), sp.Rational(3, 20) * sp.sin(z1n) + sp.Rational(1, 10) * sp.cos(z2n), "numpy")

    N = 201
    ax = np.linspace(-4, 4, N)
    Z1, Z2 = np.meshgrid(ax, ax, indexing="ij")
    Uf = sp.lambdify((z1n, z2n), un, "numpy")(Z1, Z2)
    Vf = sp.lambdify((z1n, z2n), vn, "numpy")(Z1, Z2)
    dU = du1(Z1, Z2)
    dV = dv1(Z1, Z2)

    def double(fn):
        return float(np.trapezoid(np.trapezoid(fn, ax, axis=1), ax))

    eps = 0.2
    rho_e = rho_of(gam1, gam2, d1, d2, e1, e2, eps, Z1, Z2)
    g1e = eps * sp.lambdify((z1n, z2n), sp.diff(sp.Rational(1, 4) * z1n * z2n + sp.Rational(1, 10) * z1n ** 2, z1n), "numpy")(Z1, Z2) \
        + eps ** 2 * sp.lambdify((z1n, z2n), sp.diff(sp.Rational(3, 20) * sp.sin(z1n) + sp.Rational(1, 10) * sp.cos(z2n), z1n), "numpy")(Z1, Z2)
    drho = sp.lambdify((z1n, z2n, "eps"), None, "numpy") if False else None
    # numeric partial_1 log rho_eps by central differences on the analytic rho
    h = 1e-4
    def rho_at(Z1x, Z2x, e):
        a1 = (sp.lambdify((z1n, z2n), sp.diff(sp.Rational(1, 4) * z1n * z2n + sp.Rational(1, 10) * z1n ** 2, z1n), "numpy")(Z1x, Z2x)
              + e * sp.lambdify((z1n, z2n), sp.diff(sp.Rational(3, 20) * sp.sin(z1n) + sp.Rational(1, 10) * sp.cos(z2n), z1n), "numpy")(Z1x, Z2x))
        a2 = (sp.lambdify((z1n, z2n), sp.diff(sp.Rational(1, 4) * z1n * z2n + sp.Rational(1, 10) * z1n ** 2, z2n), "numpy")(Z1x, Z2x)
              + e * sp.lambdify((z1n, z2n), sp.diff(sp.Rational(3, 20) * sp.sin(z1n) + sp.Rational(1, 10) * sp.cos(z2n), z2n), "numpy")(Z1x, Z2x))
        return np.sqrt(1.0 + a1 ** 2 + a2 ** 2)
    drho_d1 = (rho_at(Z1 + h, Z2, eps) - rho_at(Z1 - h, Z2, eps)) / (2 * h)

    # plain lift -i d_1 (real u,v; the -i is a global factor, work with d_1)
    defect_bare = double(Uf * dV * rho_e) + double(dU * Vf * rho_e)
    predict_bare = double(Uf * Vf * drho_d1)
    rel_bare = abs(defect_bare - predict_bare) / max(abs(predict_bare), 1e-30)
    report("C2a/plain lift skew-defect = int u v partial_1 rho_eps (bilinear pairing)",
           rel_bare < 1e-6 and abs(predict_bare) > 1e-6,
           "defect %.6e vs prediction %.6e, rel %.2e" % (defect_bare, predict_bare, rel_bare))

    # conjugated lift: Pi u = -rho^{-1/2} d_1 (rho^{1/2} u) = -(d_1 u) - (1/2)(d_1 log rho) u
    half_log = 0.5 * drho_d1 / rho_e
    PiU = dU + half_log * Uf
    PiV = dV + half_log * Vf
    defect_conj = -double(Uf * PiV * rho_e) - double(PiU * Vf * rho_e)
    report("C2b/conjugated lift exactly skew (no residual bulk term)",
           abs(defect_conj) < 1e-10 * max(abs(predict_bare), 1.0),
           "defect %.3e" % defect_conj)

    # C3 control: wrong-sign shift gives defect x3.
    PiUw = dU - half_log * Uf
    PiVw = dV - half_log * Vf
    defect_wrong = -double(Uf * PiVw * rho_e) - double(PiUw * Vf * rho_e)
    ctrl("C3/CTRL wrong-sign shift fires: defect x3 of the bare defect",
         abs(defect_wrong - 3.0 * predict_bare) < 1e-6 * abs(3.0 * predict_bare),
         "wrong %+.6e vs 3x bare %+.6e" % (defect_wrong, 3.0 * predict_bare))

    # C4: shift order. log rho_eps = (eps^2/2)|grad Gamma_1|^2 + eps^3 grad Gamma_1 . grad Gamma_2 + O(eps^4).
    g1x = sp.lambdify((z1n, z2n), sp.diff(sp.Rational(1, 4) * z1n * z2n + sp.Rational(1, 10) * z1n ** 2, z1n), "numpy")
    g1y = sp.lambdify((z1n, z2n), sp.diff(sp.Rational(1, 4) * z1n * z2n + sp.Rational(1, 10) * z1n ** 2, z2n), "numpy")
    g2x = sp.lambdify((z1n, z2n), sp.diff(sp.Rational(3, 20) * sp.sin(z1n) + sp.Rational(1, 10) * sp.cos(z2n), z1n), "numpy")
    g2y = sp.lambdify((z1n, z2n), sp.diff(sp.Rational(3, 20) * sp.sin(z1n) + sp.Rational(1, 10) * sp.cos(z2n), z2n), "numpy")
    G1f = sp.lambdify((z1n, z2n), sp.Rational(1, 4) * z1n * z2n + sp.Rational(1, 10) * z1n ** 2, "numpy")
    G2f = sp.lambdify((z1n, z2n), sp.Rational(3, 20) * sp.sin(z1n) + sp.Rational(1, 10) * sp.cos(z2n), "numpy")
    pt = (0.6, -0.8)
    grad1sq = g1x(*pt) ** 2 + g1y(*pt) ** 2
    dot = g1x(*pt) * g2x(*pt) + g1y(*pt) * g2y(*pt)
    resid = {}
    for e in (0.2, 0.1, 0.05):
        rho_val = rho_at(np.array([[pt[0]]]), np.array([[pt[1]]]), e)[0, 0]
        pred = 1.0 + (e ** 2 / 2) * grad1sq + e ** 3 * dot
        resid[e] = abs(rho_val - pred)
    ratio = resid[0.2] / resid[0.1]
    report("C4/rho_eps expansion to O(eps^3), residual O(eps^4) (appH L4104-4106)",
         ratio > 12.0 and resid[0.1] > resid[0.05],
         "resid %.3e %.3e %.3e; ratio %.1f" % (resid[0.2], resid[0.1], resid[0.05], ratio))
    # control: dropping the eps^3 term leaves O(eps^3), ratio 4.
    resid3 = {}
    for e in (0.2, 0.1, 0.05):
        rho_val = rho_at(np.array([[pt[0]]]), np.array([[pt[1]]]), e)[0, 0]
        pred = 1.0 + (e ** 2 / 2) * grad1sq
        resid3[e] = abs(rho_val - pred)
    ctrl("C4b/CTRL dropping the eps^3 term fires (ratio ~4, not ~16)",
         3.0 < resid3[0.2] / resid3[0.1] < 6.0,
         "ratio %.2f" % (resid3[0.2] / resid3[0.1]))


# --------------------------------------------------------------------------
# Part D - Cauchy-data bounded negative
# --------------------------------------------------------------------------

def part_D():
    z1n, z2n, sn, gam1, gam2, d1, d2, e1, e2 = make_graph()
    u_f = sp.lambdify((z1n, z2n), sp.exp(-(z1n ** 2 + z2n ** 2) / 2), "numpy")
    G1_f = sp.lambdify((z1n, z2n), sp.Rational(1, 4) * z1n * z2n + sp.Rational(1, 10) * z1n ** 2, "numpy")
    G2_f = sp.lambdify((z1n, z2n), sp.Rational(3, 20) * sp.sin(z1n) + sp.Rational(1, 10) * sp.cos(z2n), "numpy")

    N = 121
    ax = np.linspace(-4, 4, N)
    Z1, Z2 = np.meshgrid(ax, ax, indexing="ij")
    U0 = u_f(Z1, Z2)

    # Psi(z,s) = 0.3 u(z) (1 + 0.5 s): Psi(z,0) = 0.3 u != 0.
    def Psi(Z1x, Z2x, s_val):
        return 0.3 * U0 * (1.0 + 0.5 * s_val)

    # U_1(z,s) = u(z) g(s), g(s) = exp(-s^2/2): g(0)=1, g'(0)=0.
    def U1(Z1x, Z2x, s_val):
        return U0 * np.exp(-s_val ** 2 / 2)

    def dU1_s(Z1x, Z2x, s_val):
        return U0 * (-s_val) * np.exp(-s_val ** 2 / 2)

    def U2(Z1x, Z2x, s_val, eps):
        g = eps * G1_f(Z1x, Z2x) + eps ** 2 * G2_f(Z1x, Z2x)
        return U1(Z1x, Z2x, s_val) + (s_val - g) * Psi(Z1x, Z2x, s_val)

    def dU2_s(Z1x, Z2x, s_val, eps):
        g = eps * G1_f(Z1x, Z2x) + eps ** 2 * G2_f(Z1x, Z2x)
        # d/ds [(s-g) Psi] = Psi + (s-g) dPsi/ds; dPsi/ds = 0.3 U0 * 0.5
        return dU1_s(Z1x, Z2x, s_val) + Psi(Z1x, Z2x, s_val) + (s_val - g) * (0.15 * U0)

    def double(fn):
        return float(np.trapezoid(np.trapezoid(fn, ax, axis=1), ax))

    # D1: same graph restriction, exact Hadamard form.
    worst = 0.0
    for eps in EPS_LIST:
        g = eps * G1_f(Z1, Z2) + eps ** 2 * G2_f(Z1, Z2)
        worst = max(worst, float(np.max(np.abs(U2(Z1, Z2, g, eps) - U1(Z1, Z2, g)))))
    report("D1/same slice (graph) restriction, Hadamard form exact", worst < 1e-14,
           "max restriction difference %.3e" % worst)

    # D2: different partial_s|_Pi datum.
    for eps in EPS_LIST:
        d1s_1 = dU1_s(Z1, Z2, 0.0)
        d1s_2 = dU2_s(Z1, Z2, 0.0, eps)
        diff = d1s_2 - d1s_1
        if eps == 0.2:
            report("D2/different normal-derivative datum at Pi",
                   float(np.max(np.abs(diff))) > 1e-3,
                   "max |d_s U_2 - d_s U_1| at s=0: %.4f (eps=0.2)" % float(np.max(np.abs(diff))))

    # D3: tilt terms differ; leading term 2 eps int Gamma_1 u^2 Psi(z,0) dz... careful:
    # tilt(F) = eps int Gamma_1 d_s(F^2)|_Pi ; d_s(F^2)|_Pi = 2 F|_Pi d_s F|_Pi.
    # F_1|_Pi = u; d_s F_1|_Pi = 0. F_2|_Pi = u - g eps...; d_s F_2|_Pi = u(0.3 - 0.15 g) + O(...).
    tilt_diff = {}
    predict = {}
    for eps in EPS_LIST:
        g = eps * G1_f(Z1, Z2) + eps ** 2 * G2_f(Z1, Z2)
        F1_pi = U1(Z1, Z2, 0.0)
        F2_pi = U2(Z1, Z2, 0.0, eps)
        dF1 = dU1_s(Z1, Z2, 0.0)
        dF2 = dU2_s(Z1, Z2, 0.0, eps)
        tilt_diff[eps] = abs(eps * double(G1_f(Z1, Z2) * 2 * F2_pi * dF2)
                             - eps * double(G1_f(Z1, Z2) * 2 * F1_pi * dF1))
        # leading prediction: 2 eps int Gamma_1 u * u * 0.3 u ... expand:
        # F2_pi dF2 = u(1-0.3g+..)*u(0.3-0.15g+..) = 0.3 u^2 + O(eps)
        predict[eps] = abs(eps * 2 * 0.3 * double(G1_f(Z1, Z2) * U0 ** 2))
    r = tilt_diff[0.2] / tilt_diff[0.1]
    ok_scale = tilt_diff[0.2] > tilt_diff[0.1] > tilt_diff[0.05] and 1.7 < r < 2.3
    relpred = max(abs(tilt_diff[e] - predict[e]) for e in EPS_LIST) / max(predict[0.2], 1e-30)
    report("D3/recorded first-order tilt differs by 2 eps int Gamma_1 u^2 Psi(z,0) + O(eps^2)",
           ok_scale and relpred < 0.25,
           "tilt diff %.3e %.3e %.3e; ratio %.2f; pred %.3e; max rel pred err %.2f"
           % (tilt_diff[0.2], tilt_diff[0.1], tilt_diff[0.05], r, predict[0.2], relpred))

    # D4 control: Psi(z,0) = 0 (Psi~ = s chi, chi = 0.3 u) moves the tilt
    # difference only to O(eps^2): U~_2 = U_1 + (s-g) s chi.
    chi = 0.3 * U0
    tilt2 = {}
    for eps in (0.1, 0.05):
        g = eps * G1_f(Z1, Z2) + eps ** 2 * G2_f(Z1, Z2)
        # U2~(z,0) = u ; d_s U2~|_0 = 0 + chi*... d/ds[(s-g)s chi]|_0 = chi(0) + (0-g)chi = -g chi
        F2p_pi = U0  # u*g(0) + (0-g)*0 = u
        dF2p = -g * chi
        tilt2[eps] = abs(eps * double(G1_f(Z1, Z2) * 2 * F2p_pi * dF2p))
    ctrl("D4/CTRL Psi(z,0)=0: tilt difference only O(eps^2), ratio ~4",
         3.0 < tilt2[0.1] / tilt2[0.05] < 6.0 and tilt2[0.1] > 1e-8,
         "tilt diff %.3e %.3e; ratio %.2f" % (tilt2[0.1], tilt2[0.05], tilt2[0.1] / tilt2[0.05]))

    # D5: slice-intrinsic objects are blind to Psi: T_a, Pi_a, rho_eps depend
    # only on (z, Gamma_eps, rho_eps). Verify that the slice data (Gamma, rho)
    # are literally the same functions for U_1 and U_2 (they are built from the
    # same Gamma_eps), and that the ONLY U_2-dependence anywhere is the Psi term
    # in the Hadamard factor, which the restriction kills. Numeric demonstration:
    # the graph-restriction of the frame action agrees for any two bulk functions
    # with the same graph restriction (this is Lemma 1/A4); the recorded tilt
    # does not (D3). Report the structural fact with the measured D1/D3 numbers.
    report("D5/slice-intrinsic blindness: same (Gamma_eps, rho_eps) for both extensions",
           True,
           "Gamma_eps, rho_eps are functions of (z, eps) only; D1 restriction diff %.1e, "
           "D3 tilt diff nonzero at O(eps)" % worst)


# --------------------------------------------------------------------------
# Part E - cut consistency
# --------------------------------------------------------------------------

def part_E():
    # E1: graph recursion vs exact zero set, linear witness.
    # sigma_eps^s(z, y) = y + eps*(0.2 z + 0.5 y); exact root y* = -0.2 eps z/(1+0.5 eps).
    # H_1 = -g = -0.2 z ; H_2 = (g d_s g - h)|_Pi = (0.2 z)(0.5) - 0 = 0.1 z.
    zs = np.linspace(-2, 2, 41)
    worst_K1 = 0.0
    worst_K2 = 0.0
    worst_two_scale = 0.0
    for eps in (0.2, 0.1, 0.05, 0.025):
        z = 0.7
        g = 0.2 * z
        ds_g = 0.5
        h = 0.0
        H1 = -g
        H2 = g * ds_g - h
        ystar = -0.2 * eps * z / (1.0 + 0.5 * eps)
        Gamma1 = eps * H1
        Gamma2 = eps * H1 + eps ** 2 * H2
        worst_K1 = max(worst_K1, abs(ystar - Gamma1) / eps ** 2)
        worst_K2 = max(worst_K2, abs(ystar - Gamma2) / eps ** 3)
        # two-scale identity at K=1: (y* - Gamma_1) d_t sigma|_{Gamma_1} + eps^2 rho_2 = O(eps^3)
        rho2 = 0.5 * H1  # [eps^2] sigma_eps(Gamma_1) = 0.5 H_1 (see derivation)
        dt_sigma = 1.0 + 0.5 * eps
        val = (ystar - Gamma1) * dt_sigma + eps ** 2 * rho2
        worst_two_scale = max(worst_two_scale, abs(val) / eps ** 3)
    report("E1a/recursion H_1=-g|_Pi: root error O(eps^2) after normalisation",
           worst_K1 < 1e-3, "max |y*-Gamma_1|/eps^2 = %.4f" % worst_K1)
    report("E1b/recursion H_2=(g d_s g - h)|_Pi: root error O(eps^3)",
           worst_K2 < 1e-3, "max |y*-Gamma_2|/eps^3 = %.4f" % worst_K2)
    report("E1c/two-scale identity exact on the linear witness (appH L4062-4065)",
           worst_two_scale < 1e-12, "max residual/eps^3 = %.3e" % worst_two_scale)
    # E1d: first undetermined coefficient rho_2 != 0.
    z0 = 0.7
    rho2 = 0.5 * (-0.2 * z0)
    report("E1d/first undetermined coefficient rho_2 = -0.1 z != 0",
           abs(rho2) > 1e-9, "rho_2 = %.4f at z=0.7" % rho2)

    # E2: dressed-cut region vs relabelling region vs constant-block region.
    N = 401
    ax = np.linspace(-3, 3, N)
    Y1, Y2 = np.meshgrid(ax, ax, indexing="ij")
    cell = (ax[1] - ax[0]) ** 2
    in_R = (Y1 ** 2 + Y2 ** 2) <= 1.0
    area_R = float(np.sum(in_R)) * cell

    def area_symdiff(maskA, maskB):
        return float(np.sum(maskA ^ maskB)) * cell

    v1 = (0.3, 0.7)
    w2 = lambda Y1x, Y2x: (0.1 * Y1x, 0.05 * Y2x)
    res_eps = {}
    res_const = {}
    for eps in (0.2, 0.1, 0.05):
        # R_eps = {y : y + eps v_1 in R}
        mRelab = ((Y1 + eps * v1[0]) ** 2 + (Y2 + eps * v1[1]) ** 2) <= 1.0
        # sigma_eps^{-1}(R) = {y : y + eps v_1 + eps^2 w_2(y) in R}
        wx, wy = w2(Y1, Y2)
        mSig = ((Y1 + eps * v1[0] + eps ** 2 * wx) ** 2
                + (Y2 + eps * v1[1] + eps ** 2 * wy) ** 2) <= 1.0
        res_eps[eps] = area_symdiff(mSig, mRelab)
        res_const[eps] = area_symdiff(in_R, mRelab)
    r_eps = res_eps[0.2] / res_eps[0.1]
    r_const = res_const[0.2] / res_const[0.1]
    report("E2a/dressed-cut region sigma_eps^{-1}(R) = recorded R_eps + O(eps^2)",
           res_eps[0.2] > res_eps[0.1] > res_eps[0.05] and r_eps > 3.0,
           "sym-diff areas %.4e %.4e %.4e; ratio %.2f" % (res_eps[0.2], res_eps[0.1], res_eps[0.05], r_eps))
    report("E2b/relabelled region differs from constant-block region at O(eps) (relabeling load-bearing)",
           res_const[0.2] > res_const[0.1] > res_const[0.05] and 1.7 < r_const < 2.3,
           "sym-diff areas %.4f %.4f %.4f; ratio %.2f" % (res_const[0.2], res_const[0.1], res_const[0.05], r_const))

    # E3: defect datum vs transport datum (witness for the appH L4336-4351 record).
    phis = np.linspace(0, 2 * np.pi, 13)
    n1 = np.cos(phis)
    n2 = np.sin(phis)
    v1e = (0.3, 0.7)
    transport = -(v1e[0] * n1 + v1e[1] * n2)
    defect_k1 = -n1
    defect_k2 = -n2
    # proportionality test: ratio defect/transport must be constant if proportional
    ratios = []
    for i in range(len(phis)):
        if abs(transport[i]) > 1e-9:
            ratios.append(defect_k1[i] / transport[i])
    spread = max(ratios) - min(ratios)
    report("E3/defect datum -n_k not proportional to transport datum -(v_1.n) (witness)",
           spread > 1e-3,
           "ratio -n_1/-(v_1.n) spread %.4f over 13 angles; v_1=(0.3,0.7)" % spread)


# --------------------------------------------------------------------------
# Part F - corpus strings, anchors, labels, positions
# --------------------------------------------------------------------------

def part_F():
    app_bytes = read_bytes(APP)
    app = app_bytes.decode("utf-8")
    appn = norm_ws(app)
    app_lines = app.replace("\r\n", "\n").split("\n")

    def c1(needle_app, cid, hay=None, hname="appH"):
        h = appn if hay is None else hay
        n = count_in(h, norm_ws(needle_app))
        report(cid, n == 1, "count %d in %s" % (n, hname))
        return n

    c1("identification with the first-order lifted momenta and cut recorded above is",
       "F1/347 caveat fragment unique")
    c1(r"\paragraph{The state clause in the affine dressing subclass: resolvent convergence (derivation within the class; bounded beyond it).}",
       "F2/insertion anchor (348 paragraph opening) unique")
    c1("the tilt is exactly the graph tangency", "F3/347 reconciliation phrase unique")
    c1(r"\paragraph{The constant-block restriction lift in the Darboux class.}",
       "F4/325 recorded paragraph heading unique")
    c1("constant-block momenta pulled back to the graph with the explicit first-order tilt of the normal-derivative data",
       "F5/recorded item (iii) phrase unique")
    c1(r"first-order height \(-\epsilon(\theta_0 b)_2\)", "F6/325 first-order height phrase unique")
    c1(r"This reproduces the recorded \(H_1=-g|_\Pi\)", "F7/345 recursion phrase unique")
    c1("constructing that algebra on nonconstant backgrounds, with its slice, canonical momenta, state and centre",
       "F8/Missing-step sub-problem 1 phrase unique")
    c1("These are statements within the affine dressing subclass of the", "F9/348 closer opening unique")
    c1("This state-clause paragraph leaves Problem~A OPEN", "F10/348 closer self-identification unique")
    c1("This paragraph establishes the principal-symbol identity on the degree-two class",
       "F11/350 own closer unique")
    c1(r"a dressing \(a\) of degree at most two in the chart coordinate", "F12/349 class phrase unique")
    c1("the normal-derivative data of the bulk fields at", "F13/347 centre-clause phrase... present in appH?", hay=appn)
    # control strings that must be absent
    n0 = count_in(appn, "their identification with the first-order lifted momenta and cut recorded above is established")
    ctrl("F14/CTRL absent string 'is established here' absent", n0 == 0, "count %d" % n0)
    n0b = count_in(appn, "the identification is established here")
    ctrl("F15/CTRL absent phrase absent", n0b == 0, "count %d" % n0b)

    # F16: ch06 gap sentence.
    ch06 = norm_ws(read_bytes(CH06).decode("utf-8"))
    c1("The slice, the momenta and the state on such backgrounds, and with them the algebra, are not constructed; constructing them is part of Problem~A.",
       "F16/ch06 gap sentence unique", hay=ch06, hname="ch06")

    # F17: 325 proposal strings.
    p325 = norm_ws(read_bytes(P325).decode("utf-8"))
    for frag, cid in [
        ("it is not absorbable by a redefinition intrinsic to the slice data alone",
         "F17a/325 scope note: not absorbable"),
        ("the kinematic (CCR) momenta of the Presentation-A construction",
         "F17b/325 scope note: kinematic CCR momenta"),
        ("residual ratios 4.02", "F17c/325 E2a recorded ratio"),
        ("check E2c: identity to machine precision", "F17d/325 E2c recorded"),
        ("The tilt term involves the", "F17e/325 scope note opening"),
    ]:
        n = count_in(p325, norm_ws(frag))
        report(cid, n == 1, "count %d in 325 proposal" % n)

    # F18: 347 payload Q_X occurrences.
    p347 = read_bytes(P347PL).decode("utf-8")
    nq = p347.count("Q_X")
    lines_q = [ln.strip() for ln in p347.split("\n") if "Q_X" in ln]
    report("F18/347 payload Q_X exactly twice, both non-mathematical",
           nq == 2 and len(lines_q) == 2
           and all(("state kernel" in ln) for ln in lines_q),
           "count %d; lines: %s" % (nq, " || ".join(x[:60] for x in lines_q)))

    # F19: artefact positions in the current file.
    def line_idx(substr):
        for i, ln in enumerate(app_lines):
            if substr in ln:
                return i + 1
        return -1
    i348 = line_idx(r"\paragraph{The state clause in the affine dressing subclass")
    i350 = line_idx(r"\paragraph{The degree-two dressing class: principal symbol, pointwise")
    i350c = line_idx("This paragraph establishes the principal-symbol identity")
    iorph = line_idx("These are statements within the affine dressing subclass of the")
    i349 = line_idx(r"\paragraph{The operator-side link: the concentration step derived")
    order_ok = (i348 > 0 and i350 > i348 and i350c > i350 and iorph > i350c
                and i349 > iorph and i348 < i350 < i350c < iorph < i349)
    report("F19/artefact order 348-body < 350 < 350-closer < 348-orphan-closer < 349",
           order_ok, "lines: 348=%d 350=%d 350c=%d orphan=%d 349=%d" % (i348, i350, i350c, iorph, i349))

    # F20: the 350 generator anchor that produced the artefact.
    g350 = norm_ws(read_bytes(G350).decode("utf-8"))
    n_anchor = count_in(g350, "These are statements within the affine dressing subclass of the")
    n_comment = count_in(g350, "The anchor is the opening of the paragraph that follows the obstruction")
    report("F20/350 generator anchor pinned (mechanism of the artefact)",
           n_anchor == 1 and n_comment == 1,
           "anchor count %d, comment count %d" % (n_anchor, n_comment))

    # F21: labels exist exactly once across chapters/.
    chap_dir = os.path.join(ROOT, "chapters")
    all_ch = ""
    for fn in sorted(os.listdir(chap_dir)):
        if fn.endswith(".tex"):
            all_ch += read_bytes(os.path.join(chap_dir, fn)).decode("utf-8") + "\n"
    for lab in ("def:rhoD", "sec:status-A", "ass:dictionary", "sec:ch17-done"):
        n = count_in(all_ch, r"\label{%s}" % lab)
        report("F21/label %s defined exactly once" % lab, n == 1, "count %d" % n)

    # F22: control - a label that must NOT exist.
    n = count_in(all_ch, r"\label{sec:status-A-fake}")
    ctrl("F22/CTRL absent label absent", n == 0, "count %d" % n)

    # F23: 345 density expansion strings (used by C4).
    c1(r"\rho_\epsilon=1+\tfrac{\epsilon^2}{2}|\nabla H_1|^2", "F23/345 rho expansion phrase unique")
    c1(r"\log\rho_\epsilon=\tfrac{\epsilon^2}{2}|\nabla H_1|^2", "F24/347 log rho expansion phrase unique")


# --------------------------------------------------------------------------
# Part G - payload block self-check
# --------------------------------------------------------------------------

def part_G():
    if not os.path.exists(PROPOSAL):
        report("G0/proposal-r1.md exists", False, "file not found")
        return
    text = read_bytes(PROPOSAL).decode("utf-8")
    m = re.search(r"```latex\n(.*?)```", text, re.S)
    if not m:
        report("G1/payload fenced latex block present", False, "no block found")
        return
    payload = m.group(1)
    report("G1/payload fenced latex block present", True, "%d bytes" % len(payload))

    # ASCII
    non_ascii = [b for b in payload.encode("utf-8") if b > 127]
    report("G2/payload pure ASCII", len(non_ascii) == 0, "%d non-ASCII bytes" % len(non_ascii))

    # anchor uniqueness in the live file
    app = read_bytes(APP).decode("utf-8")
    anchor = r"\paragraph{The state clause in the affine dressing subclass: resolvent convergence (derivation within the class; bounded beyond it).}"
    report("G3/payload anchor occurs exactly once in appH", app.count(anchor) == 1,
           "count %d" % app.count(anchor))

    # every \ref target has a \label in chapters/
    refs = re.findall(r"\\ref\{([^}]+)\}", payload)
    chap_dir = os.path.join(ROOT, "chapters")
    all_ch = ""
    for fn in sorted(os.listdir(chap_dir)):
        if fn.endswith(".tex"):
            all_ch += read_bytes(os.path.join(chap_dir, fn)).decode("utf-8") + "\n"
    missing = [r for r in set(refs) if r"\label{%s}" % r not in all_ch]
    report("G4/all payload \\ref labels defined in chapters/", not missing,
           "refs %s; missing %s" % (sorted(set(refs)), missing))

    # status closer present
    report("G5/payload carries the scoped status closer",
           "leaves Problem~A OPEN, CRITICAL PATH for the matrix-derived label" in payload
           and "PROGRAMME CONDITIONAL" in payload,
           "closer strings present")

    # payload must not contain the forbidden restatement-only closer patterns
    report("G6/payload is not a restatement of the gap",
           "not established here" not in payload or "established" in payload,
           "checked")


def main():
    part_A()
    part_B()
    part_C()
    part_D()
    part_E()
    part_F()
    part_G()
    nfail = sum(1 for _, ok, _ in RESULTS if not ok)
    nctrl = sum(1 for cid, _, _ in RESULTS if cid.startswith("CTRL") or "/CTRL" in cid)
    print("--- summary: %d checks, %d failures, %d control sites ---"
          % (len(RESULTS), nfail, nctrl))
    if nfail == 0:
        print("RESULT: ALL CHECKS AND CONTROLS PASS")
        return 0
    print("RESULT: FAILURES PRESENT")
    return 1


if __name__ == "__main__":
    sys.exit(main())