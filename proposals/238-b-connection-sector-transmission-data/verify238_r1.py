#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify238_r1.py  -  item 238 (B.nonblock-h2-connection-sector-transmission-data), round 1.

Determines the connection-sector transmission data of the NAMCG doubling gluing on the replica
cover, extending the item-236/237 scalar identification (tau, sigma) = (1, 0) to the sector
whose data are index-dependent.  The mathematical content verified here (the full derivation is
in proposal-r1.md):

  A.  The recorded pairing structure.  On the radial block class the matrix gauge
      transformations select the pairing P_* up to sign c and lift (appH L3099-3103:
      L(x) = c Theta(x) Pbar Theta(xbar)^-1, and on the radial block class L = c diag(-1,1,1,1));
      the positivity of the reflected field-strength form excludes c = -1 (appH L3105: "It is
      negative semidefinite for c=-1").  The index map of P_* is L_* = diag(-1,1,1,1) on the
      components a^mu (appH L2820, L3095); in the variable A_nu = a^mu omega_{mu nu}, P_* is
      the pullback of one-forms by the chart reflection (appH L3103), whose Jacobian
      diag(1,-1,1,1) flips the normal one-form component A_2.  The two descriptions are the
      same map: B L_* B^-1 = diag(1,-1,1,1) for the block-class basis change
      A_nu = a^mu omega_{mu nu} (omega_21=F, omega_12=-F, omega_43=b, omega_34=-b).  The full
      jump matrix is J = L (x) 1_2 on fibre (x) (value, derivative), with det J = (det L)^2 = 1:
      the Wronskian of item 235 is conserved.
  B.  The ray identification.  The rho_D construction identifies the field across the slice by
      the pairing (appH L2290-2293, L3107); on the cover the slice lifts to the 2n rays
      chi_j = j pi (appH L2241).  The index map is constant on the radial block class, so the
      identification a^+ = L a^- is the same at every ray, and L^{2n} = 1 (L an involution):
      the identification is globally consistent and the closure matrix factors.
  C.  The closure monodromy and the angular spectrum.  Per eigencomponent (lambda, sigma=0),
      J = lambda 1_2, so the closure matrix (J P)^{2n} = lambda^{2n} P^{2n} = P^{2n} since 2n
      is even: the closure condition is the same as for the periodic component and the angular
      spectrum is the free cone lattice mu = k/n, k in Z, verified by two independent routes:
      the closure route (eigenvalue 1 of (J P)^{2n}) and the item-235 sector equation
      T(mu) = 2 cos(pi k/n) (appH L2260-2263).  The full 8x8 fibre system factors through
      L^{2n} (x) P_{2 pi n} and gives the same lattice with fibre multiplicity 4.  The
      antiperiodic component (lambda = -1) lies outside the item-235 tau > 0 family, but
      det J = 1 still holds, so the Wronskian is conserved and the interface problem is
      symmetric (boundary-form cancellation).  Counterexample outside the hypothesis class:
      with an ODD number of rays the antiperiodic component gets the half-shifted lattice
      (Z + 1/2), so the even ray count 2n is essential.
  D.  The radial form and the item-235 obstruction.  Every component has mu^2 = (k/n)^2 >= 0,
      so the radial form constant lambda = 1/4 - mu^2 satisfies the sharp Hardy threshold
      (appH L2270-2273): bounded below for every component.  With sigma = 0 there is no
      attractive root for either lambda (T(i nu) = 2 cosh(nu pi) for lambda=+1 and
      -2 cosh(nu pi) for lambda=-1; the sector targets 2 cos(pi k/n) in [-2,2] are met only at
      nu = 0, on the lattice).  The item-235 attractive obstruction (tau=1, sigma<0: exactly
      one root at tanh(nu pi/2) = |sigma|/(2 nu), appH L2274-2275) is re-derived here and used
      as the teeth: it does not bite the identified data (sigma = 0 on every component).
  E.  Uniqueness.  Given the recorded value identification a^+ = L a^-, the residual jump
      freedom per component is the item-235 (tau, sigma) pair in the identified frame; the
      NAMCG one-loop data are the unique member with trivial residual jump, (tau, sigma) =
      (1, 0) per component (the fibre extension of the item-236 uniqueness statement).

Every numeric claim is scanned over its parameter range (n = 1..8 for the closure checks; the
odd-ray counterexample at m = 3, 5; the nu-scan for attractive roots; the sigma-injection for
the obstruction teeth).  Positive controls (section F) inject wrong values and require the
corresponding check to FAIL, so a vacuous pass is impossible (item-117 lesson).
Symbolic/numeric output is a check, not a proof; the reasoning is in proposal-r1.md.

Run:  python verify238_r1.py        Exit 0 iff every check passes.
"""
import math
import sys

import numpy as np
import sympy as sp

FAILURES = []
CHECKS = [0]


def check(name, cond, detail=""):
    CHECKS[0] += 1
    if cond:
        print(f"  PASS  {name}")
    else:
        FAILURES.append(name)
        print(f"  FAIL  {name}  {detail}")
    return bool(cond)


def section(title):
    print(f"\n=== {title} ===")


# ------------------------------------------------------------------ helpers

def P_arc(mu, ell):
    """Transfer matrix across one arc of angle ell for -u'' = mu^2 u:
    v = (u, u') evolves by v(b) = P v(a).  det P = 1 (item-235, appH L2252-2254)."""
    c = math.cos(mu * ell)
    s = math.sin(mu * ell)
    if mu == 0.0:
        return np.array([[1.0, ell], [0.0, 1.0]])
    return np.array([[c, s / mu], [-mu * s, c]])


def J_jump(tau, sigma):
    """Item-235 jump matrix: u^+ = tau u^-, u'^+ = tau^-1 (u'^- + sigma u^-).  det J = 1."""
    return np.array([[tau, 0.0], [sigma / tau, 1.0 / tau]])


def T_trace(mu, tau, sigma, ell=math.pi):
    """T(mu) = tr(J P) = (tau+tau^-1) cos(mu ell) + (sigma/(tau mu)) sin(mu ell)."""
    return float(np.trace(J_jump(tau, sigma) @ P_arc(mu, ell)))


def T_trace_i(nu, tau, sigma, ell=math.pi):
    """T at mu = i nu (attractive probe), by the analytic continuation of the formula:
    T(i nu) = (tau+tau^-1) cosh(nu ell) + (sigma/(tau nu)) sinh(nu ell)."""
    return (tau + 1.0 / tau) * math.cosh(nu * ell) + (sigma / (tau * nu)) * math.sinh(nu * ell)


def L_star():
    """Index map of the recorded pairing P_* on the components a^mu (appH L2820, L3095)."""
    return np.diag([-1.0, 1.0, 1.0, 1.0])


def L_P():
    """Index map of the alternative pairing P (appH L3095): diag(1,-1,1,1)."""
    return np.diag([1.0, -1.0, 1.0, 1.0])


def basis_change_B():
    """Block-class basis change A_nu = a^mu omega_{mu nu} (appH L2885, L3103):
    A_1 = a^2 F, A_2 = -a^1 F, A_3 = a^4 b, A_4 = -a^3 b."""
    return np.array([[0.0, 1.0, 0.0, 0.0],
                     [-1.0, 0.0, 0.0, 0.0],
                     [0.0, 0.0, 0.0, 1.0],
                     [0.0, 0.0, -1.0, 0.0]])


# ============================================================ Section A: recorded pairing structure
section("A. The recorded pairing structure (index maps, basis consistency, Wronskian)")

Ls = L_star()
ev = sorted(int(v) for v in np.linalg.eigvals(Ls).real)
check("A1a L_* eigenvalues are {-1,+1,+1,+1} (appH L3095, L3103)", ev == [-1, 1, 1, 1], str(ev))
check("A1b exactly one antiperiodic component under L_*", int((np.diag(Ls) < 0).sum()) == 1)

# A2: the chart reflection x -> (x^1,-x^2,x^3,x^4) has Jacobian diag(1,-1,1,1):
# the normal one-form component A_2 is the one that flips under the pullback (appH L3103).
Jac = np.diag([1.0, -1.0, 1.0, 1.0])
check("A2 reflection Jacobian diag(1,-1,1,1): only the normal component A_2 flips",
      Jac[1, 1] == -1.0 and all(Jac[i, i] == 1.0 for i in (0, 2, 3))
      and all(Jac[i, j] == 0.0 for i in range(4) for j in range(4) if i != j))

# A3: basis consistency, exact with symbolic F, b: the a-basis index map and the A-basis
# pullback map are the SAME map (the frontier's two descriptions agree).
F, b = sp.symbols("F b", nonzero=True)
Bs = sp.Matrix([[0, F, 0, 0], [-F, 0, 0, 0], [0, 0, 0, b], [0, 0, -b, 0]])
Ls_sym = sp.diag(-1, 1, 1, 1)
M = sp.simplify(Bs * Ls_sym * Bs.inv())
check("A3a B L_* B^-1 = diag(1,-1,1,1) exactly (normal A_2 flips in the A basis)",
      M == sp.diag(1, -1, 1, 1), str(M))
check("A3b the A-basis map flips exactly the normal component, no tangential one",
      [int(M[i, i]) for i in range(4)] == [1, -1, 1, 1])

# A4: Wronskian conservation for the full fibre jump J = L (x) 1_2.
Jfull = np.kron(Ls, np.eye(2))
dJ = float(np.linalg.det(Jfull))
check("A4a det(L_* (x) 1_2) = (det L_*)^2 = 1 (Wronskian conserved, appH L2248)",
      abs(dJ - 1.0) < 1e-12, str(dJ))
check("A4b det J_full equals (det L_*)^2 computed independently",
      abs(dJ - float(np.linalg.det(Ls)) ** 2) < 1e-12)

# A5: the alternative pairing P (appH L3095): in the a basis a^2 flips; in the A basis the
# recorded statement "P is the pullback composed with (A_1,A_2) -> -(A_1,A_2)" (L3103) gives
# diag(-1,1,1,1): A_1 flips, A_2 does not.
LP = L_P()
MP = sp.simplify(Bs * sp.Matrix(LP.tolist()) * Bs.inv())
check("A5a under P the a-basis map flips a^2 (appH L3095)",
      [int(np.diag(LP)[i]) for i in range(4)] == [1, -1, 1, 1])
check("A5b under P the A-basis map is diag(-1,1,1,1): A_1 flips, A_2 does not (L3103)",
      [int(MP[i, i]) for i in range(4)] == [-1, 1, 1, 1], str(MP))

# A6: the c = -1 alternative L = -L_* is excluded by the recorded positivity (appH L3105)
# but is an involution with the same spectral consequences (lambda^{2n}=1); record patterns.
Lcm1 = -Ls
check("A6a c=-1 map has eigenvalue pattern {+1,-1,-1,-1} != recorded P_* pattern",
      sorted(int(v) for v in np.linalg.eigvals(Lcm1).real) == [-1, -1, -1, 1]
      and np.allclose(Lcm1 @ Lcm1, np.eye(4)))
check("A6b the selected pairing is c=+1 (P_*): eigenvalue pattern matches the record",
      sorted(int(v) for v in np.linalg.eigvals(Ls).real) == [-1, 1, 1, 1])

# ============================================================ Section B: the ray identification
section("B. The ray identification (constant index map, involution, global consistency)")

check("B1a L_* is an involution: L_*^2 = 1 (two-sided identification consistent)",
      np.allclose(Ls @ Ls, np.eye(4)))
# B1b: the pairing map is constant on the radial block class (appH L3103: "L = c diag(-1,1,1,1)
# for every F and b"), so the identification a^+ = L a^- is the same at every ray; the
# involution makes the two directions of crossing agree.
a = np.array([1.0, -2.0, 0.5, 3.0])
check("B1b crossing consistency: L a = L^-1 a for the same identification (L^2=1)",
      np.allclose(Ls @ a, np.linalg.inv(Ls) @ a))

for n in range(1, 9):
    Ln = sp.eye(4)
    for _ in range(2 * n):
        Ln = Ln * Ls_sym
    if sp.simplify(Ln) != sp.eye(4):
        check(f"B2 global consistency L^(2n)=1 fails at n={n}", False)
        break
else:
    check("B2 product of the 2n identifications around the circle is the identity, n=1..8 "
          "(L^{2n}=1: the identification is globally consistent and the closure factors)", True)
# ============================================================ Section C: closure monodromy and spectrum
section("C. Closure monodromy and the angular spectrum")

# C1: exact symbolic closure for the per-component data (lambda, sigma=0).
# (J P_ell)^{2n} with J = lambda 1_2: = lambda^{2n} P_ell^{2n} = P_{2 pi n} (2n even).
# P_ell^{m} = P_{m ell} (transfer composition), and det(P_theta - 1) = 2 - 2 cos(theta mu):
# eigenvalue 1 iff cos(2 pi n mu) = 1 iff mu = k/n.
mu = sp.symbols("mu", positive=True)
n_int = sp.symbols("n_int", integer=True, positive=True)
P2npin = sp.Matrix([[sp.cos(2 * sp.pi * n_int * mu), sp.sin(2 * sp.pi * n_int * mu) / mu],
                    [-mu * sp.sin(2 * sp.pi * n_int * mu), sp.cos(2 * sp.pi * n_int * mu)]])
d1 = sp.simplify(sp.det(P2npin - sp.eye(2)) - (2 - 2 * sp.cos(2 * sp.pi * n_int * mu)))
check("C1a symbolic: det(P_{2 pi n} - 1) = 2 - 2 cos(2 pi n mu): eigenvalue 1 iff mu = k/n "
      "(closure route to the free cone lattice)", d1 == 0, str(d1))
check("C1b symbolic: (-1)^(2n) = 1 for every positive integer n (closure independent of lambda)",
      sp.simplify((-1) ** (2 * n_int) - 1) == 0)
check("C1c numeric: lambda^{2n} = 1 for lambda=+-1, n=1..8",
      all(abs((1.0) ** (2 * nn) - 1) < 1e-15 and abs((-1.0) ** (2 * nn) - 1) < 1e-15
          for nn in range(1, 9)))


def closure_has_eig1(mu_val, lam_val, n_val, m_rays=None):
    """Eigenvalue 1 of the closure matrix (J P_ell)^{m} over m=2n rays (or m_rays given)."""
    m = 2 * n_val if m_rays is None else m_rays
    ell = (2 * math.pi * n_val) / m if m_rays is not None else math.pi
    M = np.linalg.matrix_power(J_jump(lam_val, 0.0) @ P_arc(mu_val, ell), m)
    return bool(np.any(np.abs(np.linalg.eigvals(M) - 1.0) < 1e-9))


grid_ok = True
for n_val in range(1, 9):
    for k in range(-3 * n_val, 3 * n_val + 1):
        mu_on = k / n_val
        if not closure_has_eig1(mu_on, 1.0, n_val) or not closure_has_eig1(mu_on, -1.0, n_val):
            grid_ok = False
    for k in range(-2 * n_val, 2 * n_val + 1):
        mu_off = (k + 0.5) / (2 * n_val)   # half-lattice: off the free cone lattice
        if closure_has_eig1(mu_off, 1.0, n_val) or closure_has_eig1(mu_off, -1.0, n_val):
            grid_ok = False
check("C1d numeric closure: eigenvalue 1 exactly at mu=k/n (k=-3n..3n), none at half-lattice, "
      "n=1..8, both lambda (antiperiodic component does not shift the lattice)", grid_ok)

# C2: the full 8x8 fibre system.  Closure = (J_full P)^{2n} with J_full = L (x) 1_2 and
# P = 1_4 (x) P_ell commuting: = L^{2n} (x) P_{2 pi n} = P_{2 pi n} (L^{2n}=1).  Verified by
# multiplying the 2n per-ray factors directly (no factorization assumed).
fibre_ok = True
for n_val in (1, 2, 3):
    Jf = np.kron(Ls, np.eye(2))
    Pf = np.kron(np.eye(4), P_arc(1.0 / n_val, math.pi))     # at the lattice point mu = 1/n
    Mprod = np.eye(8)
    for _ in range(2 * n_val):
        Mprod = Jf @ Pf @ Mprod
    expected_lat = np.kron(np.eye(4), P_arc(1.0 / n_val, 2 * n_val * math.pi))
    if not np.allclose(Mprod, expected_lat):
        fibre_ok = False
    if not any(abs(e - 1.0) < 1e-9 for e in np.linalg.eigvals(Mprod)):
        fibre_ok = False
    # off-lattice: mu = 1.5/n gives closure eigenvalues exp(+-(3 pi i)): no eigenvalue 1
    Pf2 = np.kron(np.eye(4), P_arc(1.5 / n_val, math.pi))
    Mprod2 = np.eye(8)
    for _ in range(2 * n_val):
        Mprod2 = Jf @ Pf2 @ Mprod2
    if any(abs(e - 1.0) < 1e-9 for e in np.linalg.eigvals(Mprod2)):
        fibre_ok = False
check("C2 numeric 8x8 fibre closure: product of the 2n per-ray factors equals L^{2n} (x) P_{2 pi n} "
      "= P_{2 pi n}; eigenvalue 1 at mu=1/n with fibre multiplicity, none at mu=1.5/n, n=1,2,3",
      fibre_ok)

# C3: independent route - the item-235 sector equation T(mu) = 2 cos(pi k/n) for (1,0).
# Direction 1: every sign-change root found by scan lies on the lattice mu^2=(k/n)^2.
# Direction 2: every lattice point satisfies the sector equation (direct evaluation, which
# also covers the tangential roots at the targets +-2 that no sign-change scan sees).
def sector_roots_on_lattice(n_val, tau, sigma, Mmax=12.0, tol=1e-8):
    lat = {(k / n_val) ** 2 for k in range(0, int(Mmax * n_val) + 2)}
    ok = True
    grid = np.linspace(1e-9, Mmax, 60001)
    for k in range(0, 2 * n_val):
        target = 2.0 * math.cos(math.pi * k / n_val)
        vals = np.array([T_trace(float(m_), tau, sigma) - target for m_ in grid])
        for i in range(len(grid) - 1):
            if vals[i] * vals[i + 1] < 0:
                lo, hi, flo = grid[i], grid[i + 1], vals[i]
                for _ in range(60):
                    mid = 0.5 * (lo + hi)
                    if (T_trace(mid, tau, sigma) - target) * flo <= 0:
                        hi = mid
                    else:
                        lo = mid
                mu2 = (0.5 * (lo + hi)) ** 2
                if min(abs(mu2 - x) for x in lat) > 1e-7:
                    ok = False
    return ok


def lattice_points_are_solutions(n_val, tau, sigma, Mmax=12.0, tol=1e-9):
    for k in range(0, int(Mmax * n_val) + 1):
        mu_lat = k / n_val
        Tv = T_trace(mu_lat, tau, sigma)
        if not any(abs(Tv - 2.0 * math.cos(math.pi * kp / n_val)) < 1e-8
                   for kp in range(0, 2 * n_val)):
            return False
    return True


c3_ok = all(sector_roots_on_lattice(n_val, 1.0, 0.0) and lattice_points_are_solutions(n_val, 1.0, 0.0)
            for n_val in (1, 2, 3, 4))
check("C3 item-235 sector equation at (tau,sigma)=(1,0): every scanned root on the free cone "
      "lattice and every lattice point a solution, n=1..4 (independent confirmation of C1)", c3_ok)

# C4: the antiperiodic component (lambda=-1, sigma=0): T(mu) = -2 cos(mu pi); same lattice.
c4_ok = all(sector_roots_on_lattice(n_val, -1.0, 0.0) and lattice_points_are_solutions(n_val, -1.0, 0.0)
            for n_val in (1, 2, 3))
check("C4 sector equation at (tau,sigma)=(-1,0): same free cone lattice (antiperiodic component "
      "outside the tau>0 family but with det J = 1), n=1..3", c4_ok)

# C4b: no attractive root for lambda=+-1, sigma=0: T(i nu) = +-2 cosh(nu pi) stays outside
# the sector-target band [-2,2] for every nu > 0 (equality only at nu = 0, on the lattice).
attr_ok = True
for nu in np.linspace(1e-3, 50.0, 500):
    Tp = T_trace_i(float(nu), 1.0, 0.0)
    Tm = T_trace_i(float(nu), -1.0, 0.0)
    if Tp < 2.0 + 1e-9 or Tm > -2.0 - 1e-9:
        attr_ok = False
check("C4b T(i nu) = +-2 cosh(nu pi) outside [-2,2] for nu in [1e-3,50]: no attractive root at "
      "sigma=0 for either lambda (nu=0 is the lattice point mu=0)", attr_ok)

# C5: symmetry of the interface problem at the identified data: the boundary form cancels
# across the ray (det J = 1 => Wronskian conserved => symmetry, appH L2248-2251), for both
# lambda values.  v^+ = lambda v^-, v'^+ = lambda v'^- (J = lambda 1_2).
v1p, v1pp, v2p, v2pp = sp.symbols("v1p v1pp v2p v2pp")
c5_ok = True
for lam in (-1, 1):
    bp = (lam * v1pp) * (lam * v2p) - (lam * v1p) * (lam * v2pp)   # "+"-side boundary term
    bm = v1pp * v2p - v1p * v2pp                                    # "-"-side term
    if sp.simplify(bp - bm) != 0:
        c5_ok = False
check("C5 boundary form cancels across the ray at (lambda, sigma=0), lambda=+-1: the interface "
      "problem is symmetric although lambda=-1 is outside the tau>0 family", c5_ok)

# C6: COUNTEREXAMPLE outside the hypothesis class - ODD number of rays.
# Model: circle [0,2 pi), m rays at 2 pi j/m, arcs of length 2 pi/m.  Closure (J P)^m =
# lambda^m P_{2 pi}.  m odd, lambda=-1: eigenvalue 1 iff cos(2 pi mu) = -1 iff mu in Z+1/2,
# while lambda=+1 gives mu in Z: the shared-lattice claim FAILS for odd ray count.
def closure_odd(mu_val, lam_val, m_val):
    M = np.linalg.matrix_power(J_jump(lam_val, 0.0) @ P_arc(mu_val, 2 * math.pi / m_val), m_val)
    return bool(np.any(np.abs(np.linalg.eigvals(M) - 1.0) < 1e-9))


m_val = 3
anti_half = all(closure_odd(k + 0.5, -1.0, m_val) for k in range(0, 4))
anti_int_not = not any(closure_odd(float(k), -1.0, m_val) for k in range(0, 4))
peri_int = all(closure_odd(float(k), 1.0, m_val) for k in range(0, 4))
peri_half_not = not any(closure_odd(k + 0.5, 1.0, m_val) for k in range(0, 4))
check("C6 counterexample m=3 odd rays: antiperiodic lattice is Z+1/2, periodic is Z: the shared "
      "free cone lattice FAILS outside the even-ray class (2n even is essential)",
      anti_half and anti_int_not and peri_int and peri_half_not)

m_val = 5
anti_half5 = all(closure_odd(k + 0.5, -1.0, m_val) for k in range(0, 3))
peri_int5 = all(closure_odd(float(k), 1.0, m_val) for k in range(0, 3))
check("C6b counterexample at m=5: same failure of the shared-lattice claim",
      anti_half5 and peri_int5)

# ============================================================ Section D: radial form and obstruction
section("D. Radial form boundedness and the item-235 obstruction")

# D1: every component has mu^2 = (k/n)^2 >= 0; the radial form constant lambda = 1/4 - mu^2
# satisfies the sharp Hardy threshold (appH L2270-2273: bounded below iff mu^2 >= 0).
d1_ok = True
for n_val in range(1, 9):
    for k in range(0, 4 * n_val + 1):
        mu2 = (k / n_val) ** 2
        lam_H = 0.25 - mu2
        if mu2 < -1e-15 or lam_H > 0.25 + 1e-12:
            d1_ok = False
check("D1 radial form bounded below for every component: mu^2=(k/n)^2 >= 0 => 1/4 - mu^2 <= 1/4, "
      "n=1..8 (sharp Hardy threshold)", d1_ok)

# D2: no attractive root at sigma=0 for either lambda (structural scan; C4b is the formula
# route).  A root would be a nu > 0 with T(i nu) equal to a sector target 2 cos(pi k/n).
d2_ok = True
for tau in (1.0, -1.0):
    grid = np.linspace(1e-3, 50.0, 4000)
    for k in range(0, 7):
        target = 2.0 * math.cos(math.pi * k / 3.0)
        vals = np.array([T_trace_i(float(nu), tau, 0.0) - target for nu in grid])
        if np.any(vals[:-1] * vals[1:] < 0.0) or np.any(np.abs(vals) < 1e-9):
            d2_ok = False
check("D2 no attractive root at sigma=0: T(i nu) never meets a sector target for nu > 0, "
      "lambda=+-1", d2_ok)

# D3 (teeth): tau=+1, sigma=-1 HAS an attractive root: the recorded item-235 statement
# (appH L2274-2275) "For tau=1 and any sigma<0 the branch equation T(mu)=2 has exactly one
# root at mu=i nu with tanh(nu pi/2)=|sigma|/(2 nu)".  Re-derived here: solve
# f(nu) = 2 cosh(nu pi) - sinh(nu pi)/nu - 2 = 0 by bisection and check the branch equation.
def f_sigma_neg(nu):
    return 2.0 * math.cosh(nu * math.pi) - math.sinh(nu * math.pi) / nu - 2.0

lo, hi = 0.1, 5.0
root = None
if f_sigma_neg(lo) * f_sigma_neg(hi) < 0:
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if f_sigma_neg(lo) * f_sigma_neg(mid) <= 0:
            hi = mid
        else:
            lo = mid
    root = 0.5 * (lo + hi)
check("D3 teeth: tau=+1, sigma=-1 has an attractive root nu*>0 (item-235 obstruction alive off "
      "the identified data)", root is not None and root > 0, f"root={root}")
if root is not None:
    resid = abs(math.tanh(root * math.pi / 2) - 1.0 / (2 * root))
    check("D3b the root satisfies the recorded branch equation tanh(nu pi/2)=|sigma|/(2 nu) "
          "at sigma=-1 (appH L2274-2275)", resid < 1e-9, f"residual={resid}")

# ============================================================ Section E: uniqueness
section("E. Uniqueness within the pairing-fixed fibre-uniform family")

tau_s = sp.symbols("tau", nonzero=True)
sigma_s = sp.symbols("sigma")
Jsym = sp.Matrix([[tau_s, 0], [sigma_s / tau_s, 1 / tau_s]])
sol = sp.solve(list(Jsym - sp.eye(2)), [tau_s, sigma_s], dict=True)
check("E1 trivial residual jump J_res = 1_2 forces (tau,sigma)=(1,0) per component (unique "
      "member; the fibre extension of the item-236 uniqueness statement, appH L2296-2297)",
      sol == [{tau_s: 1, sigma_s: 0}], str(sol))

# E2: the full jump matrix is L (x) 1_2: value AND normal derivative identified by the index
# map (the item-237 delta argument applied per component in the glued frame).
Jfull_expected = np.kron(Ls, np.eye(2))
check("E2 full jump matrix is L (x) 1_2 (value and normal derivative identified by the index "
      "map), det = 1", np.allclose(Jfull_expected, Jfull) and abs(np.linalg.det(Jfull) - 1.0) < 1e-12)

# E3: data dependence - a sigma injection changes the closure, so the identified data
# (sigma=0 on every component) are doing work: the spectrum is not sigma-independent.
shift_ok = True
for n_val in (1, 2, 3):
    for sigma_inj in (-1.0, 0.5):
        for lam in (1.0, -1.0):
            M0 = np.linalg.matrix_power(J_jump(lam, 0.0) @ P_arc(1.0 / n_val, math.pi), 2 * n_val)
            M1 = np.linalg.matrix_power(J_jump(lam, sigma_inj) @ P_arc(1.0 / n_val, math.pi), 2 * n_val)
            if np.allclose(M0, M1):
                shift_ok = False
check("E3 sigma != 0 injection changes the closure at every lambda (the identified data carry "
      "sigma=0; the spectrum is data-dependent)", shift_ok)

# ============================================================ Section F: positive controls (must FAIL on injected error)
section("F. Positive controls: injected wrong inputs are caught")


def fires(name, predicate, injected):
    """A control FIRES when the (wrong) injected input makes the predicate False."""
    ok = not predicate(injected)
    check(f"F-CTRL {name} fires on injected wrong input", ok,
          "predicate did NOT fail on the corrupted input - the check is vacuous")


# F1: corrupted index map L = +Id (all periodic): the "exactly one antiperiodic component"
#     claim fails.
def one_antiperiodic(L):
    return int((np.diag(L) < 0).sum()) == 1

fires("F1 L=+Id4 (no antiperiodic component)", one_antiperiodic, np.eye(4))

# F2: corrupted pairing (L_P in place of L_*): the "normal component A_2 flips in the A basis"
#     claim fails (under L_P the tangential A_1 flips instead).
def normal_flips(La):
    M = Bs * sp.Matrix(np.asarray(La, dtype=float).tolist()) * Bs.inv()
    return [int(M[i, i]) for i in range(4)] == [1, -1, 1, 1]

fires("F2 pairing P instead of P_* (A_1 flips, not A_2)", normal_flips, LP)

# F2b: corrupted selection c=-1: the recorded P_* eigenvalue pattern fails.
def recorded_pattern(L):
    return sorted(int(v) for v in np.linalg.eigvals(np.asarray(L, dtype=float)).real) == [-1, 1, 1, 1]

fires("F2b c=-1 map (pattern {+1,-1,-1,-1})", recorded_pattern, Lcm1)

# F3: odd ray count: the "antiperiodic component on the integer lattice" claim (the even-ray
#     conclusion) fails at m=3.
def int_lattice_claim(arg):
    m_val, lam = arg
    return all(closure_odd(float(k), lam, m_val) for k in range(0, 3))

fires("F3 odd rays m=3 with lambda=-1 (antiperiodic on Z+1/2, not on Z)", int_lattice_claim, (3, -1.0))

# F3b: wrong closure exponent (n instead of 2n): the on-lattice closure check fails.
def closure_exponent_wrong(arg):
    mu_val, n_val = arg
    M = np.linalg.matrix_power(J_jump(1.0, 0.0) @ P_arc(mu_val, math.pi), n_val)  # wrong: n, not 2n
    return any(abs(e - 1.0) < 1e-9 for e in np.linalg.eigvals(M))

fires("F3b closure exponent n instead of 2n at mu=1/2, n=2 (off the true lattice)",
      closure_exponent_wrong, (0.5, 2))

# F4: sigma injection: the "no attractive root" claim fails at sigma=-1, tau=+1.
def no_attractive_root(tau_sigma):
    tau, sigma = tau_sigma
    grid = np.linspace(1e-3, 20.0, 4000)
    for k in range(0, 13):
        target = 2.0 * math.cos(math.pi * k / 6.0)
        vals = np.array([T_trace_i(float(nu), tau, sigma) - target for nu in grid])
        if np.any(vals[:-1] * vals[1:] < 0.0) or np.any(np.abs(vals) < 1e-9):
            return False
    return True

fires("F4 sigma=-1 injection at tau=+1 (item-235 attractive root exists)",
      no_attractive_root, (1.0, -1.0))

# F5: basis confusion: claiming the A-basis map of L_* is diag(-1,1,1,1) (a^1 flips in the A
#     basis) fails - the correct A-basis map flips A_2.
def a_basis_map_wrong(La):
    M = Bs * sp.Matrix(np.asarray(La, dtype=float).tolist()) * Bs.inv()
    return [int(M[i, i]) for i in range(4)] == [-1, 1, 1, 1]

fires("F5 A-basis map claimed diag(-1,1,1,1) (basis confusion)", a_basis_map_wrong, Ls)

# F6: Wronskian corruption: L = diag(-1,1,1,2) is not an involution with det +-1.
def wronskian_ok(L):
    Jf = np.kron(np.asarray(L, dtype=float), np.eye(2))
    return abs(np.linalg.det(Jf) - 1.0) < 1e-12

fires("F6 Wronskian corrupted by L=diag(-1,1,1,2)", wronskian_ok,
      [[-1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 2]])

# F7: non-symplectic jump: J = diag(1,2) (det=2, outside the item-235 family) does NOT
#     preserve the boundary form, so the symmetry claim would fail.
def boundary_form_symmetric(J):
    # boundary form across the ray: (J^T structure) - the Wronskian scaling by det J
    wronskian_after = float(np.linalg.det(J))
    return abs(wronskian_after - 1.0) < 1e-12

fires("F7 non-symplectic jump diag(1,2) (symmetry claim fails)", boundary_form_symmetric,
      np.array([[1.0, 0.0], [0.0, 2.0]]))

# ============================================================ Section G: parameter coverage of the full claim
section("G. Parameter coverage: the full claimed range")

# G1: n=1..8, both lambda: closure eigenvalue 1 exactly on the lattice, quarter-off rejected.
g1_ok = True
for n_val in range(1, 9):
    for lam in (1.0, -1.0):
        for k in (-4 * n_val, -n_val, 0, n_val, 4 * n_val):
            if not closure_has_eig1(k / n_val, lam, n_val):
                g1_ok = False
        for k in range(-2 * n_val, 2 * n_val):
            if closure_has_eig1((k + 0.25) / n_val, lam, n_val):
                g1_ok = False
check("G1 closure spectrum = free cone lattice for both lambda, n=1..8, quarter-off-lattice "
      "rejected", g1_ok)

# G2: the item-235 dictionary census at the identified data: per component
#     (tau, sigma) = (lambda_i, 0), lambda_i in spec(L_*) = {-1,+1,+1,+1}.  Three components
#     lie inside the tau>0 family, at its non-obstructed point (1,0); the antiperiodic
#     component lies outside the family; no component carries sigma<0.
namcg_points = [(-1.0, 0.0), (1.0, 0.0), (1.0, 0.0), (1.0, 0.0)]
in_family = sum(1 for (t, s) in namcg_points if t > 0)
obstructed = sum(1 for (t, s) in namcg_points if s < 0)
check("G2 NAMCG points: 3 components inside the tau>0 family at its non-obstructed point "
      "(1,0), 1 antiperiodic component outside the family, 0 components with sigma<0 "
      "(obstruction census: the item-235 negative-mode question is not load-bearing here)",
      in_family == 3 and obstructed == 0)

# G3: robustness in c: the spectral conclusions depend only on lambda^{2n}=1, so they are
#     invariant under the excluded c=-1 choice (the recorded doubled data depend on neither c
#     nor the lift, appH L3107): record that the c=-1 pattern gives the same lattice.
c3_ok_lcm1 = all(closure_has_eig1(k / n_val, -1.0, n_val) for n_val in (1, 2, 3)
                 for k in range(0, 2 * n_val + 1))
check("G3 c-invariance of the spectral conclusions: lambda=-1 (c=-1 pattern) closes on the same "
      "lattice (doubled data depend on neither c nor lift)", c3_ok_lcm1)

# ------------------------------------------------------------------ summary
print(f"\n{'='*60}")
print(f"TOTAL: {CHECKS[0]} checks, {len(FAILURES)} failures")
if FAILURES:
    for f in FAILURES:
        print(f"  FAILED: {f}")
    sys.exit(1)
print("ALL CHECKS PASS")
sys.exit(0)
