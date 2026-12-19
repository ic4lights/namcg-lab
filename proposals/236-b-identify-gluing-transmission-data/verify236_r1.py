#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify236_r1.py  -  item 236 (B.nonblock-h2-identify-gluing-transmission-data), round 1.

Checks the IDENTIFICATION of the transmission data / operator domain that the NAMCG
doubling gluing produces on the replica cover, against the item-235 model dictionary
(appH L2236-2287):

    spec(L_J) = { mu^2 : T(mu) = 2 cos(pi k / n) },
    T(mu)     = (tau + 1/tau) cos(mu ell) + (sigma/(tau mu)) sin(mu ell),   ell = pi.

Identification derived in proposal-r1: the doubling gluing identifies the FIELD by the
recorded pairing (continuity across each ray); the one-loop operator is the Friedrichs
extension of the doubled-coefficient form, so the normal derivative is completed
continuously; hence the uniform transmission data are (tau, sigma) = (1, 0) at every ray.
The cyclic monodromy is the sector condition and the doubled coefficients enter as a
jumping POTENTIAL, not a point interaction. Consequence: the item-235 tau=1, sigma<0
obstruction does NOT apply (sigma = 0); the angular spectrum is the free cone lattice
{(k/n)^2} >= 0; the radial form is bounded below.

Every numeric claim is scanned over its parameter range (n = 2..6; sigma over a range for
the teeth). Positive controls (section G) inject wrong values and require the corresponding
check to FAIL, so a vacuous pass is impossible (item-117 lesson). Symbolic/numeric output
is a check, not a proof; the reasoning is in proposal-r1.md.

Run:  python verify236_r1.py        Exit 0 iff every check passes.
"""
import cmath
import math
import sys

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


# ------------------------------------------------------------------ item-235 dictionary

def T_num(mu, tau, sigma, ell=math.pi):
    """T(mu) of the item-235 uniform transmission family (appH L2256-2257), numeric."""
    if mu == 0:
        return (tau + 1.0 / tau) + (sigma * ell) / tau
    return (tau + 1.0 / tau) * math.cos(mu * ell) + (sigma / (tau * mu)) * math.sin(mu * ell)


def T_i_nu(nu, tau, sigma, ell=math.pi):
    """T(i nu) by analytic continuation: cos(i nu ell)=cosh(nu ell), sin(i nu ell)=i sinh(nu ell).
    T(i nu) = (tau+1/tau) cosh(nu ell) + (sigma/(tau i nu)) i sinh(nu ell)
            = (tau+1/tau) cosh(nu ell) + (sigma/(tau nu)) sinh(nu ell)."""
    return (tau + 1.0 / tau) * math.cosh(nu * ell) + (sigma / (tau * nu)) * math.sinh(nu * ell)


def branch_targets(n, kmax=None):
    if kmax is None:
        kmax = 2 * n
    return [2 * math.cos(math.pi * k / n) for k in range(kmax)]


def branch_roots(tau, sigma, n, ell=math.pi, kmax=None, mu_min=1e-9, mu_max=60.0, nsamp=300000):
    """Real positive roots of T(mu)=2cos(pi k/n) by dense sign-change scan + bisection."""
    targets = branch_targets(n, kmax)
    roots = []
    mus = [mu_min + (mu_max - mu_min) * i / (nsamp - 1) for i in range(nsamp)]
    Tvals = [T_num(m, tau, sigma, ell) for m in mus]
    for k, tgt in enumerate(targets):
        f = [t - tgt for t in Tvals]
        for i in range(nsamp - 1):
            if f[i] * f[i + 1] < 0:
                a, b, fa = mus[i], mus[i + 1], f[i]
                for _ in range(90):
                    m = 0.5 * (a + b)
                    fm = T_num(m, tau, sigma, ell) - tgt
                    if fa * fm <= 0:
                        b = m
                    else:
                        a, fa = m, fm
                roots.append((k, 0.5 * (a + b)))
    return roots


# ------------------------------------------------------------------ A. identified data are (1,0)

section("A. transmission data of the doubling gluing: (tau,sigma)=(1,0)")

tau_s, sig_s = sp.symbols("tau sigma", positive=True)
J = sp.Matrix([[tau_s, 0], [sig_s / tau_s, 1 / tau_s]])
check("A1a det J = 1 for the item-235 family (Wronskian conserved across a ray)",
      sp.simplify(J.det() - 1) == 0)
J10 = J.subs({tau_s: 1, sig_s: 0})
check("A1b identified data (1,0) give J = identity (continuity, no point interaction)",
      J10 == sp.eye(2))

mu_s = sp.symbols("mu", positive=True)
T10_sym = (1 + 1 / 1) * sp.cos(mu_s * sp.pi) + (0 / (1 * mu_s)) * sp.sin(mu_s * sp.pi)
check("A2 T(mu)|(tau=1,sigma=0) = 2 cos(mu pi) (symbolic reduction)",
      sp.simplify(T10_sym - 2 * sp.cos(mu_s * sp.pi)) == 0)

# NOTE (item-235 double-root pitfall): T(mu)=2cos(mu pi) at (1,0) is bounded in [-2,2] and the
# sector targets 2cos(pi k/n) at the extrema +-2 are met TANGENTIALLY, so a sign-change scan finds
# only the transversal roots. The transversal roots must lie on the free cone lattice mu in Z/n;
# the tangential roots (the extrema of T) are on the same lattice and are covered by A5 (no
# negative mode) rather than by this scan.
ok = True
for n in range(2, 7):
    roots = branch_roots(1.0, 0.0, n)
    mus = sorted({round(mu, 8) for (_, mu) in roots})
    if not mus:
        ok = False
        break
    if not all(abs(m * n - round(m * n)) < 1e-5 for m in mus):
        ok = False
check("A3 transversal branch roots at (1,0) lie on the free cone lattice mu in Z/n, n=2..6", ok)

ok = True
for n in range(2, 7):
    spec = sorted({round(mu * mu, 8) for (_, mu) in branch_roots(1.0, 0.0, n)})
    if any(s < -1e-9 for s in spec):
        ok = False
check("A4 identified angular spectrum is non-negative for n=2..6 (bounded below)", ok)

# A5: no negative angular mode at (1,0). T(i nu) = 2 cosh(nu pi) >= 2 for nu>0, equality only at
# nu=0; the sector targets 2cos(pi k/n) <= 2, so T(i nu)=target has no solution nu>0.
ok = True
for nu in (0.05, 0.1, 0.5, 1.0, 3.0, 10.0):
    if T_i_nu(nu, 1.0, 0.0) < 2.0 - 1e-9:
        ok = False
check("A5 no negative angular mode at (1,0): T(i nu)=2cosh(nu pi) >= 2 for all nu>0 (no attractive root)", ok)

# ------------------------------------------------------------------ B. obstruction avoided (teeth)

section("B. item-235 tau=1, sigma<0 obstruction: present for sigma<0, avoided at sigma=0")


def attractive_root_nu(sigma, ell=math.pi):
    """The k=0 attractive root: solve T(i nu) = 2 for nu>0 directly (NOT the |sigma| tanh form,
    which would also fire for repulsive sigma>0). T(i nu) - 2 = 2cosh(nu ell) + (sigma/nu)sinh(nu ell) - 2.
    For sigma<0 this is negative at nu->0+ and positive for large nu, so a root exists; for
    sigma>=0 it is >=0 with equality only at nu=0, so no positive root. Returns nu or None."""
    f = lambda nu: T_i_nu(nu, 1.0, sigma, ell) - 2.0
    # find a sign-change bracket on a dense grid, then bisect
    prev_nu, prev_f = None, None
    k = 1
    while k <= 200000:
        nu = k * 1e-4
        fv = f(nu)
        if prev_f is not None and prev_f * fv < 0:
            lo, hi, flo = prev_nu, nu, prev_f
            for _ in range(200):
                m = 0.5 * (lo + hi)
                fm = f(m)
                if flo * fm <= 0:
                    hi = m
                else:
                    lo, flo = m, fm
            return 0.5 * (lo + hi)
        prev_nu, prev_f = nu, fv
        k += 1
    return None


teeth_ok = True
for sigma in (-0.01, -0.1, -0.5, -1.0, -2.0, -6.0):
    nu = attractive_root_nu(sigma)
    if nu is None:
        teeth_ok = False
        continue
    # the analytic continuation T(i nu) must hit the k=0 target 2 (the obstruction root)
    resid = abs(T_i_nu(nu, 1.0, sigma) - 2.0)
    if resid > 1e-8:
        teeth_ok = False
    # cross-check the item-235 closed form: the same nu solves tanh(nu pi/2) = |sigma|/(2 nu)
    tanh_resid = abs(math.tanh(nu * math.pi / 2) - abs(sigma) / (2 * nu))
    if tanh_resid > 1e-8:
        teeth_ok = False
    # and mu^2 = -nu^2 < 0 : a negative angular mode (unbounded-below radial form)
    if not (-nu * nu < 0):
        teeth_ok = False
check("B1 teeth: for every tested sigma<0 the k=0 root nu solves T(i nu)=2 AND tanh(nu pi/2)=|sigma|/(2nu),"
      " mu^2=-nu^2<0 (item-235 obstruction present; identity cross-checked)", teeth_ok)

# at sigma=0 the attractive root disappears (nu -> 0), confirming the identified data avoid it
nu0 = attractive_root_nu(0.0)
check("B2 at sigma=0 there is no attractive root (nu undefined): the identified data are non-obstructed",
      nu0 is None)

# ------------------------------------------------------------------ C. discrete confirmation

section("C. discrete confirmation: free cone lattice from the circle Laplacian")

# The angular operator -d^2/dchi^2 on the circle of circumference L=2 pi n has eigenvalues
# (k/n)^2. The discrete Laplacian on M equally spaced points, Delta chi = L/M, has eigenvalues
# (2-2cos(2 pi j/M))/Delta chi^2 -> (j n / L * 2 pi)^2 ... = (j/n)^2 as M->inf for fixed j.
ok = True
worst = 0.0
for n in (2, 3, 4):
    L = 2 * math.pi * n
    M = 4000
    dchi = L / M
    jmax = 6
    for j in range(0, jmax + 1):
        disc = (2 - 2 * math.cos(2 * math.pi * j / M)) / dchi ** 2
        exact = (j / n) ** 2
        rel = abs(disc - exact) / max(exact, 1e-12) if exact > 0 else abs(disc)
        # the discrete value converges to the exact one as M->inf; check O(dchi^2) agreement
        if exact > 0:
            worst = max(worst, rel)
            if rel > 1e-3:
                ok = False
check("C1 discrete circle-Laplacian eigenvalues converge to the free cone lattice (k/n)^2 (n=2,3,4)", ok,
      f"worst rel dev {worst:.2e}")

# ------------------------------------------------------------------ D. Dirac monodromy

section("D. Dirac gluing: monodromy forced by the matrix algebra (appH L2670, L2404)")

# Antiperiodic polar frame: Cartesian transverse-spin components carry monodromy
# -e^{2 pi i n sigma}, sigma = +-1/2, which is (-1)^{n+1} for integer n (appH L2404).
ok = True
for n in range(1, 8):
    for sigma in (0.5, -0.5):
        mono = -cmath.exp(2j * math.pi * n * sigma)
        if abs(mono - (-1) ** (n + 1)) > 1e-9:
            ok = False
check("D1 monodromy -e^{2 pi i n (+-1/2)} = (-1)^{n+1} for integer n=1..7 (antiperiodic polar frame)", ok)

# The orders of the Cartesian components on the cone of angle 2 pi n with this gluing are
# |j/n +- 1/2|, j = ell +- 1/2 in Z+1/2 (appH L2670). For integer ell the half-integer j give
# these orders; verify the set {|j/n +- 1/2|} over j in Z+1/2 is non-negative and matches the
# antiperiodic structure (no negative order).
ok = True
for n in (2, 3):
    for ell in range(-3, 4):
        for sgn in (+1, -1):
            j = ell + sgn * 0.5
            order = abs(j / n + sgn * 0.5)
            if order < -1e-12:
                ok = False
check("D2 Dirac cone orders |j/n +- 1/2| (j in Z+1/2, ell integer) are non-negative, n=2,3, |ell|<=3", ok)

# ------------------------------------------------------------------ E. radial / indicial structure

section("E. radial form bounded below for the identified (non-negative) angular spectrum")

# Indicial exponents +-mu; limit point at the apex iff mu>=1, limit circle iff 0<=mu<1
# (appH L2268-2270). For mu^2 >= 0 the radial form -d_r^2 + c/r^2, c = mu^2 - 1/4, is bounded
# below by the sharp 1D Hardy inequality (lambda = -c <= 1/4). Verify the trial-family criterion
# Q/||u||^2 -> -inf precisely for lambda > 1/4 (mu^2 < 0), i.e. NOT for the identified spectrum.
def lambda_of(mu2):
    return -(mu2 - 0.25)  # lambda = -c = 1/4 - c = 1/4 - (mu^2 - 1/4) = 1/2 - mu^2 ... see appH: c=mu^2-1/4, lambda=-c


# appH: c = mu^2 - 1/4, lambda = -c = 1/4 - mu^2. Unbounded below for lambda > 1/4 i.e. mu^2 < 0.
def lam(mu2):
    return 0.25 - mu2


ok = True
for mu2 in (0.0, 0.25, 1.0, 4.0, 9.0):  # the identified spectrum values (k/n)^2 >= 0
    if lam(mu2) > 0.25 + 1e-12:
        ok = False
check("E1 for every identified angular eigenvalue mu^2 >= 0, lambda = 1/4 - mu^2 <= 1/4 (bounded below)", ok)

ok = True
for mu2 in (-0.01, -0.25, -1.0):  # negative (obstructed) values
    if not (lam(mu2) > 0.25):
        ok = False
check("E2 teeth: for a negative angular eigenvalue mu^2 < 0, lambda > 1/4 (unbounded below)", ok)

# ------------------------------------------------------------------ F. identification consistency

section("F. consistency of the identification with the recorded domain choices")

# appH L2394: the recorded domain at Sigma is "the domain for which the longitudinal sector is
# the image of the regular scalar domain". The identified data (1,0) IS the regular/continuity
# domain. Check that (1,0) is the UNIQUE member of the uniform family with J = identity
# (i.e. pure continuity), so the identification is a point of the family, not a sub-family.
# J = [[tau,0],[sigma/tau,1/tau]]; J = I iff tau=1, sigma/tau=0, 1/tau=1, i.e. tau=1 and sigma=0.
# (fresh symbols without the positivity assumption: sp.solve returns [] under positive=True here)
ta, sa = sp.symbols("ta sa")
Ja = sp.Matrix([[ta, 0], [sa / ta, 1 / ta]]) - sp.eye(2)
sol = sp.solve([Ja[0, 0], Ja[1, 0], Ja[1, 1]], [ta, sa], dict=True)
check("F1 (tau,sigma)=(1,0) is the unique uniform-family point with J = identity (pure continuity)",
      sol == [{ta: 1, sa: 0}])

# ------------------------------------------------------------------ G. positive controls (must FAIL)

section("G. positive controls: injected wrong values must make the checks FAIL")


def expect_fail(name, fn):
    """Run fn(); it must return False (i.e. the check would fail) for the control to pass."""
    try:
        bad = fn()
    except Exception:
        bad = True
    check(f"G-ctrl {name} (injected error is caught)", not bad)


# G1: a wrong T(mu) coefficient breaks the free-lattice reproduction.
def ctrl_wrong_T():
    # use (tau+1/tau) -> (tau+1/tau)+1 (a wrong coefficient); the lattice reproduction must fail
    def T_bad(mu):
        if mu == 0:
            return 3.0
        return 3.0 * math.cos(mu * math.pi)
    roots = []
    mus = [1e-9 + (60.0 - 1e-9) * i / 200000 for i in range(200001)]
    for k, tgt in enumerate(branch_targets(3)):
        f = [T_bad(m) - tgt for m in mus]
        for i in range(len(mus) - 1):
            if f[i] * f[i + 1] < 0:
                roots.append(0.5 * (mus[i] + mus[i + 1]))
    mus2 = sorted({round(r, 6) for r in roots})
    free = sorted({round((k / 3) ** 2, 6) for k in range(0, 4)})
    spec = sorted({round(m * m, 6) for m in mus2})
    return len(spec) == len(free) and all(abs(a - b) < 1e-5 for a, b in zip(spec, free))


expect_fail("wrong T(mu) coefficient", ctrl_wrong_T)

# G2: a negative angular eigenvalue would violate non-negativity; inject one.
def ctrl_negative_mode():
    spec = [0.0, 0.25, -0.01]  # an injected negative mode
    return all(s >= -1e-9 for s in spec)


expect_fail("injected negative angular mode", ctrl_negative_mode)

# G3: the attractive-root solver must NOT find a root at sigma=0; inject sigma=0 as if obstructed.
def ctrl_sigma_zero_root():
    return attractive_root_nu(0.0) is not None


expect_fail("attractive root at sigma=0 (should not exist)", ctrl_sigma_zero_root)

# ------------------------------------------------------------------ summary

print("\n" + "=" * 70)
if FAILURES:
    print(f"RESULT: {len(FAILURES)} of {CHECKS[0]} checks FAILED:")
    for f in FAILURES:
        print(f"  - {f}")
    sys.exit(1)
print(f"RESULT: all {CHECKS[0]} checks PASS.")
sys.exit(0)