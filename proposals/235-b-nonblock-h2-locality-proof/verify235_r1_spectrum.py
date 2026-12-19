"""verify235_r1_spectrum.py - item 235, round 1.

MODEL-CLASS DERIVATION CHECK 1: the interface-deformed angular spectrum on the
replica cone, by transfer matrix, verified against an independent P1 finite
element solve of the transmission eigenvalue problem.

Geometry (re-derived in proposal-r1.md, "Geometry"):
  the n-sheeted branched cover of the chart is the flat cone of total angle
  2*pi*n; angular coordinate chi in [0, 2 pi n), metric dr^2 + r^2 dchi^2,
  measure r dr dchi.  The slice {x^2 = 0} lifts to the 2n rays
  chi_j = j*pi, j = 0..2n-1, equally spaced by ell = pi.

  Angular operator  L_J = -d^2/dchi^2  with UNIFORM transmission data
  (tau, sigma), tau > 0, sigma real, at every ray:

      u(chi_j^+) = tau u(chi_j^-),
      u'(chi_j^+) = tau^-1 ( u'(chi_j^-) + sigma u(chi_j^-) ).

  Symmetric for the L^2(dchi) pairing: the Wronskian identity W^+ = W^-
  is checked symbolically in CW (symmetry only; self-adjointness would
  require the domain/extension argument).

  Transfer matrix across one arc for -u'' = mu^2 u:
      P = [[cos(mu ell), sin(mu ell)/mu], [-mu sin(mu ell), cos(mu ell)]],
      J = [[tau, 0], [sigma/tau, 1/tau]],     det P = det J = 1.

  BLOCH reduction.  The shift chi -> chi + ell preserves the configuration,
  so L_J decomposes into sectors Phi(chi + ell) = e^{i beta} Phi(chi).  On one
  arc the propagation is P and the matching is J, so the sector condition is
  that e^{i beta} is an eigenvalue of JP; det(JP) = 1 gives

      T(mu) := tr(JP) = (tau + 1/tau) cos(mu ell) + (sigma/(tau mu)) sin(mu ell)
             = 2 cos(beta).                                     (dispersion)

  Well-definedness on the circle of circumference 2 pi n = 2n ell forces
  e^{2 i n beta} = 1, beta = pi k / n, k = 0..2n-1.  Hence

      spec(L_J) = { mu^2 : T(mu) = 2 cos(pi k / n),  k = 0..2n-1 }.   (*)

  Equivalently, with M = (JP)^{2n} in SL(2) and the Frobenius identity
  tr(A^m) = 2 T_m(tr A / 2), the monodromy form is T_{2n}(T(mu)/2) = 1.

  Free case tau = 1, sigma = 0: T(mu) = 2 cos(pi mu) and (*) reduces to
  mu in (1/n) Z_{>=0}, the free cone angular spectrum.

CHECKS
  C1  det P = 1, det J = 1 exactly (sympy).
  C2  tr(J P) equals the closed form (sympy, exact).
  CW  Wronskian identity W^+ = W^- (sympy, exact).
  C3  Frobenius identity, symbolic SL(2) m=1..4 and numerically on A = JP.
  C4  free case: (*) vanishes at mu = k/n (n=1..4) and is bounded away from 0
      off those points (teeth); Chebyshev route == explicit matrix powers.
  C5  POSITIVE CONTROL: the wrong arc length ell = pi/n fails the free case.
  C6  (*) roots vs an independent P1 finite element solve of
      -u'' + sigma sum_j delta(chi - chi_j) on the circle (the tau = 1 member),
      for n = 2 and several sigma, at two mesh refinements (convergence).
  C7  POSITIVE CONTROL: sigma = 0 the FEM spectrum returns mu = k/n and does
      not match the deformed roots.
  C8  deformed roots are OFF mu in Z/n (the new-indicial-root content), for
      sigma != 0 and for tau != 1.

Run:  python proposals/235-b-nonblock-h2-locality-proof/verify235_r1_spectrum.py
"""

from __future__ import annotations

import math
import sys

import numpy as np
import sympy as sp
from scipy.linalg import eigh

RESULTS: list[tuple[bool, str]] = []


def check(ok: bool, label: str, detail: str = "") -> None:
    RESULTS.append((bool(ok), label))
    print(("PASS " if ok else "FAIL ") + label + (("  | " + detail) if detail else ""))


# --------------------------------------------------------------------------
# symbolic transfer matrix
# --------------------------------------------------------------------------

def check_C1_C2():
    mu = sp.symbols("mu", positive=True)
    ell = sp.symbols("ell", positive=True)
    tau = sp.symbols("tau", positive=True)
    sigma = sp.symbols("sigma", real=True)
    c, s = sp.cos(mu * ell), sp.sin(mu * ell)
    P = sp.Matrix([[c, s / mu], [-mu * s, c]])
    J = sp.Matrix([[tau, sp.Integer(0)], [sigma / tau, sp.Integer(1) / tau]])
    detP = sp.simplify(sp.trigsimp(P.det()))
    check(detP == 1, "C1a det P = 1 exactly", f"det P = {detP}")
    check(J.det() == 1, "C1b det J = 1 exactly", f"det J = {J.det()}")
    closed = (tau + 1 / tau) * sp.cos(mu * ell) + (sigma / (tau * mu)) * sp.sin(mu * ell)
    diff = sp.simplify(sp.trigsimp((J * P).trace() - closed))
    check(diff == 0, "C2  tr(J P) = closed form exactly", f"residual = {diff}")


def check_CW():
    um, ump, vm, vmp = sp.symbols("um ump vm vmp")
    tau = sp.symbols("tau", positive=True)
    sigma = sp.symbols("sigma", real=True)
    ump_exp = (um * sigma + ump) / tau
    vmp_exp = (vm * sigma + vmp) / tau
    W_minus = ump * sp.conjugate(vm) - um * sp.conjugate(vmp)
    W_plus = ump_exp * sp.conjugate(tau * vm) - (tau * um) * sp.conjugate(vmp_exp)
    resid = sp.simplify(sp.expand_complex(W_plus - W_minus))
    check(resid == 0, "CW  Wronskian identity W^+ = W^- (transmission family)",
          f"residual = {resid}")


def cheb_T_expr(m: int) -> sp.Expr:
    x = sp.Symbol("x")
    if m == 0:
        return sp.Integer(1)
    if m == 1:
        return x
    Tprev, Tcur = sp.Integer(1), x
    for _ in range(2, m + 1):
        Tprev, Tcur = Tcur, sp.expand(2 * x * Tcur - Tprev)
    return Tcur


def check_C3():
    a, b, c = sp.symbols("a b c", complex=True)
    d = (1 + b * c) / a
    A = sp.Matrix([[a, b], [c, d]])
    t = sp.simplify(A.trace())
    worst = 0.0
    for m in range(1, 5):
        lhs = sp.simplify(sp.expand((A ** m).trace()))
        rhs = sp.simplify(2 * cheb_T_expr(m).subs(sp.Symbol("x"), t / 2))
        diff = sp.simplify(lhs - rhs)
        if diff != 0:
            worst = max(worst, abs(complex(diff.subs({a: 1.3, b: 0.7, c: -0.4}))))
    check(worst == 0.0, "C3a Frobenius identity tr(A^m)=2T_m(trA/2), symbolic SL(2), m=1..4",
          f"worst symbolic residual {worst:.3e}")

    mu, ell, tau, sigma = sp.symbols("mu ell tau sigma", positive=True)
    P = sp.Matrix([[sp.cos(mu * ell), sp.sin(mu * ell) / mu],
                   [-mu * sp.sin(mu * ell), sp.cos(mu * ell)]])
    Jm = sp.Matrix([[tau, sp.Integer(0)], [sigma / tau, sp.Integer(1) / tau]])
    Afun = sp.lambdify((mu, ell, tau, sigma), Jm * P, "numpy")
    worst2 = 0.0
    grid = [(0.7, 1.3, 2.0, 0.4), (1.9, 0.8, 0.5, -1.2), (0.35, 2.1, 3.0, 0.9),
            (1.13, 0.61, 0.7, 3.3), (2.7, 1.9, 1.6, -0.2)]
    for n in (1, 2, 3):
        for (v1, v2, v3, v4) in grid:
            An = np.array(Afun(v1, v2, v3, v4), dtype=float)
            tr = float(np.trace(An))
            lhs = float(np.trace(np.linalg.matrix_power(An, 2 * n)))
            rhs = (2 * math.cos(2 * n * math.acos(tr / 2)) if abs(tr / 2) <= 1
                   else 2 * math.cosh(2 * n * math.acosh(abs(tr / 2))))
            worst2 = max(worst2, abs(lhs - rhs) / max(1.0, abs(lhs)))
    check(worst2 < 1e-10, "C3b Frobenius identity on A = J P (grid, n=1..3)",
          f"worst rel resid {worst2:.3e}")


# --------------------------------------------------------------------------
# characteristic equation (*)
# --------------------------------------------------------------------------

def T_of_mu(mu: float, ell: float, tau: float, sigma: float) -> float:
    if mu == 0.0:
        return (tau + 1.0 / tau) + (sigma / tau) * ell
    return (tau + 1.0 / tau) * math.cos(mu * ell) + (sigma / (tau * mu)) * math.sin(mu * ell)


def char_eq(mu: float, n: int, ell: float, tau: float, sigma: float) -> float:
    """2 cos(2 n beta) - 2 via Chebyshev; zero on spec(*)."""
    t = T_of_mu(mu, ell, tau, sigma) / 2.0
    val = math.cos(2 * n * math.acos(t)) if abs(t) <= 1.0 else math.cosh(2 * n * math.acosh(abs(t)))
    return 2.0 * val - 2.0


def char_eq_direct(mu: float, n: int, ell: float, tau: float, sigma: float) -> float:
    if mu == 0.0:
        P = np.array([[1.0, ell], [0.0, 1.0]])
    else:
        c, s = math.cos(mu * ell), math.sin(mu * ell)
        P = np.array([[c, s / mu], [-mu * s, c]])
    J = np.array([[tau, 0.0], [sigma / tau, 1.0 / tau]])
    return float(np.trace(np.linalg.matrix_power(J @ P, 2 * n)).real) - 2.0


def check_C4_C5():
    worst = 0.0
    for n in range(1, 5):
        for k in range(0, 6 * n + 1):
            worst = max(worst, abs(char_eq(k / n, n, math.pi, 1.0, 0.0)))
    check(worst < 1e-9, "C4a free case: monodromy char eq vanishes at mu = k/n (n=1..4)",
          f"worst |resid| {worst:.3e}")

    worst_off = 1e9
    for n in (1, 2, 3):
        for i in range(1, 3000):
            mu = (i + 0.5) * 1e-3
            if min(abs(mu - k / n) for k in range(0, 300)) > 1e-6:
                worst_off = min(worst_off, abs(char_eq(mu, n, math.pi, 1.0, 0.0)))
    check(worst_off > 1e-6, "C4b free case teeth: char eq bounded away from 0 off Z/n",
          f"smallest |resid| off-root {worst_off:.3e}")

    bad = max(abs(char_eq(k / n, n, math.pi / n, 1.0, 0.0))
              for n in (2, 3) for k in range(0, 6 * n + 1))
    check(bad > 1e-3, "C5 POSITIVE CONTROL: wrong arc length ell = pi/n FAILS",
          f"worst |resid| with wrong ell {bad:.3e} (must be > 1e-3)")

    worst_x = 0.0
    for n in (1, 2, 3):
        for tau, sigma in [(1.0, 0.0), (1.0, 2.0), (2.0, 0.0), (0.5, -1.5), (1.3, 0.7)]:
            for mu in [0.13, 0.41, 0.77, 1.05, 1.9]:
                a = char_eq(mu, n, math.pi, tau, sigma)
                b = char_eq_direct(mu, n, math.pi, tau, sigma)
                worst_x = max(worst_x, abs(a - b) / max(1.0, abs(b)))
    check(worst_x < 1e-9, "C4c Chebyshev route == explicit matrix powers (grid)",
          f"worst rel resid {worst_x:.3e}")


def branch_roots(n: int, ell: float, tau: float, sigma: float, kmax: int = 12,
                 mu_max_mult: float = 4.0, step: float = 5.0e-4):
    """Root locations of the branch equations T(mu) = 2 cos(pi k / n),
    k = 0..2n-1, scanned branch by branch over (0, mu_max_mult*n].

    Every branch is scanned SEPARATELY.  This is essential: the monodromy
    polynomial T_{2n}(T/2) - 1 factors (at n = 2) as T^2 (T^2 - 4)/const, so
    its roots at T = 0 are DOUBLE and carry no sign change; a root finder
    applied to the monodromy polynomial misses them entirely.  An earlier
    revision of this script did exactly that and returned what looked like the
    free spectrum.  A second earlier revision scanned only the first branch.

    Returns the sorted list of root LOCATIONS (multiplicities are read off the
    independent finite element spectrum, not counted here: at a root where
    JP = +/- I the branch condition is degenerate and the branch count
    over-counts).
    """
    found: list[float] = []
    mu_max = mu_max_mult * n
    for k in range(2 * n):
        target = 2.0 * math.cos(math.pi * k / n)
        g = lambda mu: T_of_mu(mu, ell, tau, sigma) - target
        mu = step
        prev = g(mu)
        for _ in range(int(mu_max / step)):
            mu += step
            cur = g(mu)
            if prev * cur < 0:
                lo, hi = mu - step, mu
                for _ in range(100):
                    mid = 0.5 * (lo + hi)
                    if g(lo) * g(mid) <= 0:
                        hi = mid
                    else:
                        lo = mid
                found.append(0.5 * (lo + hi))
            prev = cur
    found.sort()
    merged: list[float] = []
    for r in found:
        if not merged or abs(r - merged[-1]) > 1e-6:
            merged.append(r)
    return merged[:kmax]


def fem_delta_spectrum(n: int, sigma: float, K: int):
    """Nonnegative eigenvalues mu of the P1 transmission problem (sigma >= 0)."""
    return np.abs(fem_delta_spectrum_eig(n, sigma, K))


def fem_delta_spectrum_eig(n: int, sigma: float, K: int):
    """Signed eigenvalues mu of the P1 problem (negative for sigma < 0)."""
    L = 2.0 * math.pi * n
    Nel = 2 * n * K
    h = L / Nel
    N = Nel
    Kh = np.zeros((N, N)); M = np.zeros((N, N))
    ke = (1.0 / h) * np.array([[1.0, -1.0], [-1.0, 1.0]])
    me = (h / 6.0) * np.array([[2.0, 1.0], [1.0, 2.0]])
    for e in range(Nel):
        idx = [e, (e + 1) % N]
        for a in range(2):
            for b in range(2):
                Kh[idx[a], idx[b]] += ke[a, b]
                M[idx[a], idx[b]] += me[a, b]
    for j in range(2 * n):
        Kh[j * K, j * K] += sigma
    w = eigh(Kh, M, eigvals_only=True)
    return np.sign(w) * np.sqrt(np.abs(w))


def multiplicity_near(spec: np.ndarray, mu0: float, tol: float = 5e-2) -> int:
    return int(np.sum(np.abs(spec - mu0) < tol))


def check_C6_C7_C8_C9_C10():
    n = 2

    # ---- C7 positive control: sigma = 0 returns the free cone spectrum ----
    fem0 = fem_delta_spectrum(n, 0.0, K=800)
    free_w = np.sort(np.array([k / n for k in range(0, 8)] +
                              [k / n for k in range(1, 8)]))
    err0 = float(np.max(np.abs(fem0[:len(free_w)] - free_w)))
    check(err0 < 1e-3, "C7a POSITIVE CONTROL: sigma=0 FEM spectrum == free cone mu = k/n",
          f"worst abs err over the first {len(free_w)} modes {err0:.3e}; "
          f"FEM {np.round(fem0[:6], 5)} vs exact {free_w[:6]}")

    # ---- C6: deformed spectrum vs the branch equations, sigma >= 0 ----
    for sigma in (2.0, 6.0, 12.0):
        r1 = fem_delta_spectrum(n, sigma, K=100)
        r2 = fem_delta_spectrum(n, sigma, K=400)
        roots = np.array(branch_roots(n, math.pi, 1.0, sigma, kmax=14))
        conv = float(np.max(np.abs(r1[:len(roots)] - r2[:len(roots)])))
        # every FEM eigenvalue must sit on a branch root and vice versa
        d1 = float(np.max(np.min(np.abs(r2[:, None] - roots[None, :]), axis=1)[:14]))
        d2 = float(np.max(np.min(np.abs(roots[:, None] - r2[None, :]), axis=1)))
        check(conv < 5e-3 and d1 < 5e-3 and d2 < 5e-3,
              f"C6a n=2 sigma={sigma}: FEM spectrum == branch-equation roots",
              f"refinement drift {conv:.3e}; FEM->roots {d1:.3e}; roots->FEM {d2:.3e}")

    # ---- C6b: attractive interface creates negative modes AT THE TESTED POINT ----
    # Delimited per review F1: "exactly 2n" holds at the strong-coupling test points
    # checked in check_C_negmodes, NOT for every sigma < 0.  The general statement is
    # the tau=1 single-negative-mode property (C6c) plus the census (C6d).
    w_neg = fem_delta_spectrum_eig(n, -2.0, K=200)
    nneg = int(np.sum(w_neg < -1e-9))
    check(nneg == 2 * n, "C6b n=2 sigma=-2 (strong coupling): 2n=4 negative modes at the tested point",
          f"n=2 sigma=-2: {nneg} negative (2n = {2 * n}); lowest {np.round(w_neg[:3], 4)}; "
          f"NOT a general-sigma claim (see C6c/C6d/C6e)")

    # ---- C8a: tau = 1 keeps every integer mu (interface-transparent) ----
    for sigma in (3.0, 7.0, -2.0):
        ints = [m for m in range(1, 9)
                if min(abs(T_of_mu(float(m), math.pi, 1.0, sigma) - 2 * math.cos(math.pi * k / n))
                       for k in range(2 * n)) < 1e-9]
        check(len(ints) == 8, f"C8a tau=1 sigma={sigma}: every integer 1..8 stays a branch root",
              f"{len(ints)}/8 integers are roots (T(m) = 2 cos(pi m) = +/-2 exactly, sin(pi m) = 0); "
              f"m = 0 is lifted (T(0) = 2 + sigma pi is not a branch target)")
        z = abs(T_of_mu(0.0, math.pi, 1.0, sigma))
        check(min(abs(z - 2 * math.cos(math.pi * k / n)) for k in range(2 * n)) > 1e-6,
              f"C8a2 tau=1 sigma={sigma}: the zero mode is lifted off the branch targets",
              f"T(0) = {z:.5f}")

    # ---- C8a3 (review R5): the F3 zero-mode exceptions INSIDE the pack.
    #      At n=2, tau=1: sigma=-2/pi gives T(0)=0, a DOUBLE branch target
    #      (k=1 and k=3 both give 2cos(pi k/2)=0), so the FEM has TWO eigenvalues
    #      at zero; sigma=-4/pi gives T(0)=-2 (single target k=2), so ONE;
    #      generic sigma=-0.5 gives T(0)=0.4292, not a target, so NONE.
    #      Independently confirmed by the gatekeeper's P9 probe.
    n2 = n
    z1 = T_of_mu(0.0, math.pi, 1.0, -2.0 / math.pi)
    z2 = T_of_mu(0.0, math.pi, 1.0, -4.0 / math.pi)
    z3 = T_of_mu(0.0, math.pi, 1.0, -0.5)
    tgt0 = 2.0 * math.cos(math.pi * 1 / n2)      # 0  (k=1; k=3 gives the same)
    tgt2 = 2.0 * math.cos(math.pi * 2 / n2)      # -2 (k=2)
    w1 = fem_delta_spectrum_eig(n2, -2.0 / math.pi, K=400)
    w2 = fem_delta_spectrum_eig(n2, -4.0 / math.pi, K=400)
    w3 = fem_delta_spectrum_eig(n2, -0.5, K=400)
    nz1 = int(np.sum(np.abs(w1) < 1e-3))
    nz2 = int(np.sum(np.abs(w2) < 1e-3))
    nz3 = int(np.sum(np.abs(w3) < 1e-3))
    check(abs(z1 - tgt0) < 1e-12 and nz1 == 2,
          "C8a3 tau=1 sigma=-2/pi: T(0)=0 (double target k=1,3) -> TWO FEM zero eigenvalues",
          f"T(0)={z1:.2e}; |mu|<1e-3 count {nz1} (expected 2); "
          f"two nearest |mu| {np.round(np.sort(np.abs(w1))[:2], 6).tolist()}")
    check(abs(z2 - tgt2) < 1e-12 and nz2 == 1,
          "C8a3 tau=1 sigma=-4/pi: T(0)=-2 (target k=2) -> ONE FEM zero eigenvalue",
          f"T(0)={z2:.2e}; |mu|<1e-3 count {nz2} (expected 1); "
          f"nearest |mu| {np.round(np.sort(np.abs(w2))[:1], 6).tolist()}")
    check(abs(z3 - 0.4292036732) < 1e-9 and nz3 == 0,
          "C8a3 tau=1 sigma=-0.5 (generic): T(0) not a branch target -> NO FEM zero eigenvalue",
          f"T(0)={z3:.10f}; |mu|<1e-3 count {nz3} (expected 0)")

    # ---- C8b: tau != 1 moves EVERY integer off ----
    for tau in (1.7, 0.6):
        bad = [m for m in range(0, 9)
               if min(abs(T_of_mu(float(m), math.pi, tau, 4.0) - 2 * math.cos(math.pi * k / n))
                      for k in range(2 * n)) < 1e-6]
        check(len(bad) == 0, f"C8b tau={tau} != 1: NO integer 0..8 is a branch root",
              f"integers that stay: {bad} (T(m) = +/- (tau+1/tau), |tau+1/tau| > 2)")

    # ---- C8c: at sigma = 0 the branch spectrum is exactly the free cone
    # spectrum Z/n; the interface pushes roots OFF that lattice, and the number
    # of lattice-resonant roots drops.  (The earlier formulation "every non-integer
    # root is off Z/n" is FALSE at n=2, sigma=3: mu = 3/2 is a root and lies on Z/2.)
    r0 = np.array(branch_roots(n, math.pi, 1.0, 0.0, kmax=14))
    r3 = np.array(branch_roots(n, math.pi, 1.0, 3.0, kmax=14))
    zn = np.arange(0, 29) / float(n)
    d0 = min(float(np.min(np.abs(x - zn))) for x in r0) if len(r0) else 0.0
    check(d0 < 1e-6, "C8c-i sigma=0: every branch root lies on the free cone lattice Z/n",
          f"worst distance of a root to Z/n is {d0:.3e} over {len(r0)} roots")
    # NB: the min distance is 0 because the integer momenta m >= 1 stay resonant
    # (C8a); the positive content is that SOME roots leave the lattice.
    d3max = max(float(np.min(np.abs(x - zn))) for x in r3) if len(r3) else 0.0
    check(d3max > 1e-3, "C8c-II POSITIVE CONTROL: sigma=3 creates roots OFF the lattice Z/n",
          f"farthest root sits {d3max:.3e} off Z/n (must be > 1e-3); "
          f"sigma=3 roots {np.round(r3, 4)}")
    resonant = lambda a: len([x for x in a if float(np.min(np.abs(x - zn))) < 1e-6])
    check(resonant(r3) < resonant(r0),
          "C8c-III the number of Z/n-resonant roots drops when sigma turns on",
          f"{resonant(r0)} resonant at sigma=0 vs {resonant(r3)} at sigma=3 (n={n})")

    # ---- C9: explicit eigenfunction construction (the structural content) ----
    # For tau = 1 and any sigma, phi_m(chi) = sin(m chi) solves -phi'' = m^2 phi,
    # is continuous at every ray with continuous derivative, and vanishes there,
    # so the transmission conditions u^+ = u^-, u'^+ - u'^- = sigma u hold for
    # EVERY sigma.  cos(m chi) fails (it does not vanish at the rays).
    # Real check: on the P1 mesh, v_i = sin(m chi_i) must satisfy K v = m^2 M v
    # for every sigma, while w_i = cos(m chi_i) must not.
    def resid_norm(fun, m, sigma, K):
        L = 2.0 * math.pi * n
        Nel = 2 * n * K
        h = L / Nel
        N = Nel
        Kh = np.zeros((N, N)); Mm = np.zeros((N, N))
        ke = (1.0 / h) * np.array([[1.0, -1.0], [-1.0, 1.0]])
        me = (h / 6.0) * np.array([[2.0, 1.0], [1.0, 2.0]])
        for e in range(Nel):
            idx = [e, (e + 1) % N]
            for a in range(2):
                for b in range(2):
                    Kh[idx[a], idx[b]] += ke[a, b]
                    Mm[idx[a], idx[b]] += me[a, b]
        for j in range(2 * n):
            Kh[j * K, j * K] += sigma
        chi = np.arange(N) * h
        v = fun(m * chi)
        r = Kh @ v - m * m * (Mm @ v)
        return float(np.linalg.norm(r) / max(1e-300, np.linalg.norm(Kh @ v)))

    # The nodal P1 interpolant of sin(m chi) is an APPROXIMATE eigenvector: the
    # residual is the P1 quadrature error, O(h^2), not zero.  The check is
    # (i) it converges under refinement and (ii) it is parametrically smaller than
    # the cos residual, which never converges to an eigenpair.
    def worst(fun, K, ms=(1, 2, 3, 4), sigs=(0.0, 2.0, 5.0, -3.0)):
        return max(resid_norm(fun, m, sg, K) for m in ms for sg in sigs)

    s200, s400 = worst(np.sin, 200), worst(np.sin, 400)
    c200, c400 = worst(np.cos, 200), worst(np.cos, 400)
    check(s400 < 0.6 * s200,
          "C9a sin(m chi) residual CONVERGES under mesh refinement (it is an eigenpair)",
          f"worst residual {s200:.3e} at K=200 -> {s400:.3e} at K=400 "
          f"(ratio {s400 / s200:.3f} < 0.6)")
    check(s400 < 1e-3 * c400,
          "C9b POSITIVE CONTROL: cos(m chi) is NOT an eigenvector (parametrically worse)",
          f"sin residual {s400:.3e} vs cos residual {c400:.3e}: ratio "
          f"{s400 / c400:.3e} (must be < 1e-3)")

    # ---- C10: the interface halves the degeneracy of the integer momenta ----
    spec0 = fem_delta_spectrum(n, 0.0, K=400)
    spec3 = fem_delta_spectrum(n, 3.0, K=400)
    mult0 = multiplicity_near(spec0, 1.0)
    mult3 = multiplicity_near(spec3, 1.0)
    check(mult0 == 2 and mult3 == 1,
          "C10 the interface drops the integer-momenta multiplicity 2 -> 1",
          f"n=2: multiplicity of mu=1 is {mult0} at sigma=0 and {mult3} at sigma=3")


# --------------------------------------------------------------------------
# negative angular modes (mu = i nu, nu > 0): the review-F1 pack strengthening
# --------------------------------------------------------------------------

def T_imag(nu: float, tau: float, sigma: float) -> float:
    """T at mu = i*nu (nu > 0), real-valued:
    T(i nu) = (tau + 1/tau) cosh(nu*ell) + (sigma/(tau*nu)) sinh(nu*ell),  ell = pi."""
    return ((tau + 1.0 / tau) * math.cosh(nu * math.pi)
            + (sigma / (tau * nu)) * math.sinh(nu * math.pi))


def count_negatives_full(n: int, tau: float, sigma: float,
                         nu_max: float = 80.0, nsamp: int = 300000):
    """Distinct nu > 0 with T(i nu) = 2 cos(pi k / n), via sign changes AND touching
    (double-root) minima.  A naive sign-change scan can undercount touching (double)
    roots of T(i nu) = target.  At (2,1,-2) the distinct-root census is 3 while the
    FEM has 4 negative modes: the 4th is an eigenvalue DEGENERACY from the monodromy
    double root at T=0 (JP has distinct eigenvalues +/-i there, so both target-0
    Bloch sectors k=1 and k=3 contribute at the same mu^2), not a touching root.
    See C6f.  The branch-scan root count must not be read as the mode count.
    Returns the sorted list of root locations."""
    targets = sorted(set(round(2.0 * math.cos(math.pi * k / n), 12) for k in range(2 * n)))
    xs = np.linspace(1e-9, nu_max, nsamp)
    T = ((tau + 1.0 / tau) * np.cosh(xs * math.pi)
         + (sigma / (tau * xs)) * np.sinh(xs * math.pi))
    found: list[float] = []

    def add(r):
        if not found or min(abs(r - x) for x in found) > 1e-6:
            found.append(r)

    for t in targets:
        f = T - t
        fn = lambda x: T_imag(float(x), tau, sigma) - t
        # (i) sign changes
        sgn = np.sign(f)
        for i in np.where(np.diff(sgn) != 0)[0]:
            lo, hi = xs[i], xs[i + 1]
            flo = fn(lo)
            for _ in range(100):
                mid = 0.5 * (lo + hi)
                if fn(lo) * fn(mid) <= 0:
                    hi = mid
                else:
                    lo = mid
            add(0.5 * (lo + hi))
        # (ii) touching roots: strict local minima of |f| below 1e-9, refined by
        # golden section and accepted only if |f| < 1e-8 there.
        a = np.abs(f)
        loc = np.where((a[1:-1] < a[:-2]) & (a[1:-1] <= a[2:]) & (a[1:-1] < 1e-9))[0]
        for i in loc:
            lo, hi = xs[i], xs[i + 2]
            for _ in range(200):
                m1 = lo + 0.382 * (hi - lo)
                m2 = lo + 0.618 * (hi - lo)
                if abs(fn(m1)) < abs(fn(m2)):
                    hi = m2
                else:
                    lo = m1
            r = 0.5 * (lo + hi)
            if abs(fn(r)) < 1e-8:
                add(r)
    return sorted(found)


def count_negatives_signchange_only(n: int, tau: float, sigma: float,
                                    nu_max: float = 80.0, nsamp: int = 300000):
    """The NAIVE census (sign changes only), kept as the C6f comparison baseline.
    At (2,1,-2) it AGREES with the touching-aware census (both 3 distinct roots);
    the 4th FEM negative mode there is an eigenvalue DEGENERACY from the monodromy
    double root at T=0, not a touching root (see count_negatives_full and C6f).
    The branch-scan root count must not be read as the mode count."""
    targets = sorted(set(round(2.0 * math.cos(math.pi * k / n), 12) for k in range(2 * n)))
    xs = np.linspace(1e-9, nu_max, nsamp)
    T = ((tau + 1.0 / tau) * np.cosh(xs * math.pi)
         + (sigma / (tau * xs)) * np.sinh(xs * math.pi))
    found: list[float] = []
    for t in targets:
        f = T - t
        sgn = np.sign(f)
        for i in np.where(np.diff(sgn) != 0)[0]:
            lo, hi = xs[i], xs[i + 1]
            fn = lambda x: T_imag(float(x), tau, sigma) - t
            flo = fn(lo)
            for _ in range(100):
                mid = 0.5 * (lo + hi)
                if fn(lo) * fn(mid) <= 0:
                    hi = mid
                else:
                    lo = mid
            r = 0.5 * (lo + hi)
            if not found or min(abs(r - x) for x in found) > 1e-6:
                found.append(r)
    return sorted(found)


def fem_tau_ne_1(n: int, tau: float, sigma: float, K: int):
    """Independent constrained P1 FEM for tau != 1 (review-F1 witness).  Form
    Q[u] = int |u'|^2 + sigma sum_j |u(chi_j^-)|^2 on {piecewise P1, u(chi_j^+) =
    tau u(chi_j^-)}; the constraint is imposed by elimination b_j = tau a_j.  Returns
    signed mu (negative for negative eigenvalues of L_J)."""
    L = 2.0 * math.pi * n
    Nel = 2 * n * K
    h = L / Nel
    N = Nel
    nd = N + 2 * n

    def dof(node, side):
        if side == '-':
            return node
        if node % K == 0:
            return N + (node // K)
        return node

    Kmat = np.zeros((nd, nd)); Mmat = np.zeros((nd, nd))
    ke = (1.0 / h) * np.array([[1.0, -1.0], [-1.0, 1.0]])
    me = (h / 6.0) * np.array([[2.0, 1.0], [1.0, 2.0]])
    for e in range(Nel):
        i = e % N
        j = (e + 1) % N
        idx = [dof(i, '+'), dof(j, '-')]
        for a in range(2):
            for b in range(2):
                Kmat[idx[a], idx[b]] += ke[a, b]
                Mmat[idx[a], idx[b]] += me[a, b]
    for j in range(2 * n):
        Kmat[j * K, j * K] += sigma
    E = np.zeros((nd, N))
    for i in range(N):
        E[i, i] = 1.0
    for j in range(2 * n):
        E[N + j, j * K] = tau
    Kr = E.T @ Kmat @ E
    Mr = E.T @ Mmat @ E
    w = eigh(Kr, Mr, eigvals_only=True)
    return np.sign(w) * np.sqrt(np.abs(w))


def check_C_negmodes():
    """Review-F1 pack strengthening.  The negative-mode count is the FEM eigenvalue
    count WITH MULTIPLICITY; it is NOT the number of branch-scan sign changes or of
    distinct branch roots.  (i) C6c: the provable tau=1 lower bound -- the k=0 branch
    equation has exactly one root, so at least one negative angular mode for every
    sigma<0.  (ii) C6d: "exactly 2n" holds ONLY at strong-coupling test points and
    FAILS in weak coupling.  (iii) C6e: tau!=1 can give ZERO negative modes (form
    bounded below).  (iv) C6f: the branch-scan undercount (3 roots) vs the FEM count
    (4 modes) at (2,1,-2), traced to the monodromy double root at T=0.  The pack must
    not claim more than it tests."""
    # ---- C6c: tau=1, k=0 branch: tanh(nu pi/2) = |sigma|/(2 nu) has EXACTLY one
    #      root nu>0 for every sigma<0 (LHS increasing 0->1, RHS decreasing
    #      inf->0).  Hence at least one negative angular mode for any tau=1,
    #      sigma<0.  This is the PROVABLE lower bound (review F1), NOT "exactly 2n".
    for sigma in (-0.01, -0.1, -0.5, -1.0, -2.0, -6.0):
        g = lambda nu: math.tanh(nu * math.pi / 2.0) - abs(sigma) / (2.0 * nu)
        gp = lambda nu: (math.pi / 2.0) / math.cosh(nu * math.pi / 2.0) ** 2 + abs(sigma) / (2.0 * nu ** 2)
        nus = np.linspace(1e-6, 60.0, 20000)
        mono = bool(np.all(np.array([gp(x) for x in nus[::200]]) > 0))
        vals = np.array([g(x) for x in nus])
        nsign = int(np.sum(np.diff(np.sign(vals)) != 0))
        root = None
        for i in np.where(np.diff(np.sign(vals)) != 0)[0]:
            lo, hi = nus[i], nus[i + 1]
            for _ in range(100):
                mid = 0.5 * (lo + hi)
                if g(lo) * g(mid) <= 0:
                    hi = mid
                else:
                    lo = mid
            root = 0.5 * (lo + hi)
        tres = abs(T_imag(root, 1.0, sigma) - 2.0) if root is not None else 9e9
        check(mono and nsign == 1 and tres < 1e-9,
              f"C6c tau=1 sigma={sigma}: k=0 branch tanh(nu pi/2)=|sigma|/(2 nu) has exactly one root",
              f"monotone={mono}; sign changes={nsign}; nu={root:.6f}; |T(i nu)-2|={tres:.2e} "
              f"(>= 1 negative angular mode; not a claim of exactly 2n)")

    # ---- C6d: FEM negative-mode count.  "exactly 2n" holds ONLY at the
    #      strong-coupling test points (review F1 delimitation) and FAILS in weak
    #      coupling.  Counts are the FEM eigenvalue count with multiplicity.
    strong = {(2, -6.0): 4, (3, -3.0): 6, (4, -2.0): 8}   # (2,-2)->4 is C6b
    weak = {(2, -0.01): 1, (2, -0.1): 1, (2, -0.5): 1, (2, -1.0): 3, (3, -0.3): 1}
    bad = []
    for (n_, sig), exp in strong.items():
        got = int(np.sum(fem_delta_spectrum_eig(n_, sig, K=400) < -1e-9))
        if got != exp:
            bad.append(("strong", n_, sig, exp, got))
    for (n_, sig), exp in weak.items():
        got = int(np.sum(fem_delta_spectrum_eig(n_, sig, K=400) < -1e-9))
        if got != exp:
            bad.append(("weak", n_, sig, exp, got))
    check(not bad,
          "C6d FEM: 'exactly 2n' holds at strong-coupling points (4,6,8) and FAILS in weak coupling (1,1,1,3,1 < 2n)",
          f"mismatches {bad}" if bad else
          "strong (2,-6)->4,(3,-3)->6,(4,-2)->8 == 2n; weak (2,-.01)->1,(2,-.1)->1,(2,-.5)->1,"
          "(2,-1)->3,(3,-.3)->1 < 2n; the general count is NOT 2n")

    # ---- C6e: tau != 1 zero-witness (2, 1.7, -0.01): census 0 AND the independent
    #      constrained FEM is bounded below (lowest mu^2 > 0).
    cens = len(count_negatives_full(2, 1.7, -0.01))
    femw = fem_tau_ne_1(2, 1.7, -0.01, K=400)
    lowest = float(np.min(femw))
    check(cens == 0 and lowest > 0.0,
          "C6e POSITIVE CONTROL tau=1.7 sigma=-0.01: NO negative mode; form bounded below",
          f"census {cens}; constrained-FEM lowest mu = {lowest:.4f} (> 0); "
          f"gatekeeper independent FEM lowest 0.1563")

    # ---- C6f: branch-scan undercount / monodromy double-root lesson.  At (2,1,-2)
    #      the naive sign-change branch-scan finds 3 distinct roots and the
    #      touching-aware census also finds 3, but the FEM has 4 negative
    #      eigenvalues (mu=-0.9962 is doubly degenerate).  The gap is the monodromy
    #      double root at T=0: p(T)=T_4(T/2)-1 has a T^2 factor (no sign change at
    #      T=0), so the target-0 branch carries multiplicity 2.  The pack must not
    #      equate the branch-scan root count with the negative-mode count.
    naive = len(count_negatives_signchange_only(2, 1.0, -2.0))
    full = len(count_negatives_full(2, 1.0, -2.0))
    w = fem_delta_spectrum_eig(2, -2.0, K=400)
    fneg = w[w < -1e-9]
    degenerate = len(fneg) > len(set(np.round(np.abs(fneg), 4)))
    Ts = sp.Symbol('T')
    p = sp.expand((8 * (Ts / 2) ** 4 - 8 * (Ts / 2) ** 2 + 1) - 1)   # T_4(T/2) - 1
    dbl = (p.subs(Ts, 0) == 0 and sp.diff(p, Ts).subs(Ts, 0) == 0
           and sp.diff(p, Ts, 2).subs(Ts, 0) != 0)
    check(naive == 3 and full == 3 and len(fneg) == 4 and degenerate and dbl,
          "C6f POSITIVE CONTROL: branch-scan undercounts (3 roots) vs FEM (4 modes); cause = monodromy double root at T=0",
          f"naive sign-change {naive}; touching-aware {full}; FEM {len(fneg)} with degenerate |mu|={degenerate}; "
          f"monodromy p(T)=T_4(T/2)-1={sp.simplify(p)} has double root at T=0: {dbl}")


def main() -> int:
    check_C1_C2()
    check_CW()
    check_C3()
    check_C4_C5()
    check_C6_C7_C8_C9_C10()
    check_C_negmodes()
    npass = sum(1 for ok, _ in RESULTS if ok)
    print(f"\nVERIFY235-R1-SPECTRUM: {npass}/{len(RESULTS)}")
    return 0 if npass == len(RESULTS) else 1


if __name__ == "__main__":
    sys.exit(main())
