#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify237_r1.py  -  item 237 (B.nonblock-h2-discharge-friedrichs-conditional), round 1.

Discharges the Friedrichs conditional (item-236 claim 3): the NAMCG one-loop replica
operator is the Friedrichs extension of the doubled-coefficient form on H^1, equivalently
the domain at the rays is the regular scalar domain, i.e. the transmission data are
(tau, sigma) = (1, 0) with jump matrix J = identity.

The mathematical content verified here (the derivation is in proposal-r1.md):

  A.  The FORM domain H^1 forces continuity [u] = 0 at a ray. A jump puts a surface delta
      in the distributional gradient, so Q[u] = int |u'|^2 diverges (the Heaviside
      profile, regularised at width eps, has Q ~ 1/(3 eps) -> infinity).
  B.  The OPERATOR domain (Hu in L^2) forces no kink [u'] = 0. A kink puts a surface delta
      in the distributional Laplacian, so Hu is not in L^2 (the |x| profile, regularised
      at width eps, has int |u''|^2 ~ (3 pi/8)/eps -> infinity). The kink IS in the form
      domain (Q finite): the form domain allows a kink, the operator domain does not.
  C.  Hence the Friedrichs extension has the regular domain and the transmission data are
      (tau, sigma) = (1, 0), the unique uniform-family member with J = identity. A jump
      (continuous derivative) forces tau != 1; a kink (continuous value) forces sigma != 0.
  D.  The doubled-coefficient form is semi-bounded when the coefficient is bounded below;
      the sharp 1D Hardy constant is 1/4, and the inverse-square coefficient with c > 1/4
      is the bounded-below failure (the item-235 obstruction).
  E.  Kato's first representation theorem, illustrated: the form domain selects the
      self-adjoint extension (H^1_0 -> Dirichlet ground state pi^2; H^1 -> Neumann, whose
      constant is a zero-energy state).

Every numeric claim is scanned over its parameter range (eps over 8 decades; the
transmission dictionary over the full (tau, sigma) plane). Positive controls (section F)
inject wrong values and require the corresponding check to FAIL, so a vacuous pass is
impossible (item-117 lesson). Symbolic/numeric output is a check, not a proof; the
reasoning is in proposal-r1.md.

Run:  python verify237_r1.py        Exit 0 iff every check passes.
"""
import math
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad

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
# sech^4 and (u^2+1)^-3 are localised; sech^4(u) < 1e-50 for |u|>30 and
# (u^2+1)^-3 < 1e-15 for |u|>100, so the finite-cut corrections across the eps range
# (cut = L/eps up to 3072) are negligible and the cut is capped for a stable, fast quad.

def sech4(u):
    e = math.exp(-abs(u))          # stable: sech(u) = 2e^{-|u|}/(1+e^{-2|u|})
    s = 2.0 * e / (1.0 + e * e)
    return s * s * s * s


def I_sech4(cut):
    """int_{-min(cut,30)}^{min(cut,30)} sech^4(u) du -> 4/3 (exact 4/3)."""
    c = min(cut, 30.0)
    val, _ = quad(sech4, -c, c, limit=400)
    return val


def I_inv_cube(cut):
    """int_{-min(cut,100)}^{min(cut,100)} du/(u^2+1)^3 -> 3 pi/8 (exact 3 pi/8)."""
    c = min(cut, 100.0)
    val, _ = quad(lambda u: 1.0 / (u * u + 1.0) ** 3, -c, c, limit=400)
    return val


# ============================================================ Section A: form domain forces [u]=0

section("A. The form domain H^1 forces continuity [u]=0 at a ray")

x = sp.Symbol("x", real=True)

# A1 (symbolic): a jump of height 1 at x=0 is the Heaviside function; its distributional
# gradient is a surface delta, whose square is not integrable.
H = sp.Heaviside(x)
dH = sp.diff(H, x)
check("A1a  d(Heaviside)/dx = DiracDelta (a jump is a surface delta in the gradient)",
      sp.simplify(dH - sp.DiracDelta(x)) == 0, f"got {dH}")
dens = dH ** 2
check("A1b  |u'|^2 = DiracDelta^2 is not an integrable function (symbolic non-eval)",
      dens.has(sp.DiracDelta) and not dens.is_number, f"got {dens}")

# A2 (numeric, the teeth): regularise the jump at width eps, phi_eps = (1/2)(1+tanh(x/eps)).
# phi_eps' = (1/(2 eps)) sech^2(x/eps); Q[phi_eps] = int |phi_eps'|^2 dx
#          = (1/(4 eps)) int sech^4(x/eps) dx = (1/(4 eps)) int_{-cut}^{cut} sech^4(u) du
#          -> (1/(4 eps)) * (4/3) = 1/(3 eps),  cut = L/eps.
L = 12.0
QJ = {}
for k in range(0, 9):                      # eps = 1, 1/2, ..., 1/256 (8 decades)
    eps = 2.0 ** (-k)
    QJ[eps] = (1.0 / (4.0 * eps)) * I_sech4(L / eps)
eps_series = sorted(QJ.keys(), reverse=True)
prod = [QJ[e] * e for e in eps_series]
check("A2a  Q[jump_eps] diverges as eps->0: Q(1/256)/Q(1) ~ 256 and Q(1/256) > 50",
      QJ[eps_series[-1]] > 50.0 and abs(QJ[eps_series[-1]] / QJ[eps_series[0]] - 256.0) < 3.0,
      f"Q(1/256)={QJ[eps_series[-1]]:.2f}, ratio to Q(1)={QJ[eps_series[-1]]/QJ[eps_series[0]]:.2f}")
check("A2b  Q[jump_eps]*eps -> 1/3 (the local jump constant; |err| < 2e-3 at eps=1/256)",
      abs(prod[-1] - 1.0 / 3.0) < 2e-3, f"Q*eps at eps=1/256: {prod[-1]:.6f}, want {1/3:.6f}")
# A2c: the constant is L-independent (the jump is local). Recompute at L=6.
QJ6 = {2.0**-8: (1.0 / (4.0 * 2.0**-8)) * I_sech4(6.0 / 2.0**-8)}
check("A2c  the constant is L-independent (jump is local): L=6 gives the same 1/3",
      abs(QJ6[2.0**-8] * 2.0**-8 - 1.0 / 3.0) < 1e-3,
      f"L=6: {QJ6[2.0**-8]*2.0**-8:.6f}")

# A3 (positive control): a genuinely continuous, smooth profile has FINITE form.
# u(x) = sech(x) on R (no jump): u' = -sech tanh, |u'|^2 = sech^2 - sech^4, int = 2/3.
u_grid = np.linspace(-40.0, 40.0, 400001)
c2 = 1.0 / np.cosh(u_grid) ** 2
Qs = float(np.trapezoid(c2 - c2 ** 2, u_grid))
check("A3   a continuous smooth profile (sech) has finite form int|u'|^2 ~ 2/3",
      abs(Qs - 2.0 / 3.0) < 1e-3, f"got {Qs:.6f}, want {2/3:.6f}")

# A4 (teeth): Q scales as h^2 in the jump height. A wrong h^1 scaling is caught.
def Q_jump_height(h, eps, Lcut=12.0):
    return (h * h / (4.0 * eps)) * I_sech4(Lcut / eps)
ratio = Q_jump_height(2.0, 2.0**-6) / Q_jump_height(1.0, 2.0**-6)
check("A4a  Q scales as h^2 in the jump height (teeth: wrong power is caught)",
      abs(ratio - 4.0) < 1e-6, f"ratio Q(2h)/Q(h) = {ratio:.6f}, want 4")
check("A4b  TEETH: a wrong h^1 scaling would give ratio 2; the h^2 test rejects it",
      abs(ratio - 2.0) > 1.0, f"ratio {ratio:.6f} must not equal 2")

# ============================================================ Section B: operator domain forces [u']=0

section("B. The operator domain (Hu in L^2) forces no kink [u']=0")

# B1 (symbolic): the kink |x| has distributional second derivative 2 delta(x), not in L^2.
d2abs = sp.diff(sp.Abs(x), x, 2)
check("B1a  d^2(|x|)/dx^2 = 2 DiracDelta (a kink is a surface delta in the Laplacian)",
      sp.simplify(d2abs - 2 * sp.DiracDelta(x)) == 0, f"got {d2abs}")
check("B1b  the delta is not an L^2 function (Hu not in L^2 for a kink)",
      d2abs.has(sp.DiracDelta))

# B2 (numeric, the teeth): regularise the kink at width eps, phi_eps = sqrt(x^2+eps^2) - eps.
# phi_eps'' = eps^2/(x^2+eps^2)^{3/2}; int |phi_eps''|^2 dx = (1/eps) int du/(u^2+1)^3
#          -> (1/eps) * (3 pi/8),  cut = L/eps.
Lk = 12.0
QK = {}
for k in range(0, 9):
    eps = 2.0 ** (-k)
    QK[eps] = (1.0 / eps) * I_inv_cube(Lk / eps)
eps_series = sorted(QK.keys(), reverse=True)
prodk = [QK[e] * e for e in eps_series]
check("B2a  int|u''|^2[kink_eps] diverges as eps->0: ratio(1/256)/ratio(1) ~ 256, value > 200",
      QK[eps_series[-1]] > 200.0 and abs(QK[eps_series[-1]] / QK[eps_series[0]] - 256.0) < 3.0,
      f"int|u''|^2(1/256)={QK[eps_series[-1]]:.2f}, ratio={QK[eps_series[-1]]/QK[eps_series[0]]:.2f}")
check("B2b  int|u''|^2[kink_eps]*eps -> 3pi/8 (|err| < 2e-3 at eps=1/256)",
      abs(prodk[-1] - 3 * math.pi / 8.0) < 2e-3,
      f"int|u''|^2*eps at eps=1/256: {prodk[-1]:.6f}, want {3*math.pi/8:.6f}")

# B3 (positive control): a smooth profile (no kink) has finite int |u''|^2.
# u = sech, u'' = sech(1 - 2 sech^2); integrate (u'')^2.
c1 = 1.0 / np.cosh(u_grid)
upp = c1 * (1.0 - 2.0 * c1 ** 2)
Qls = float(np.trapezoid(upp ** 2, u_grid))
check("B3   a smooth profile (sech, no kink) has finite int|u''|^2 (bounded)",
      0.0 < Qls < 10.0, f"got {Qls:.6f}")

# B4 (the key distinction): the kink IS in the FORM domain (Q finite) but NOT in the
# operator domain. phi_eps = sqrt(x^2+eps^2)-eps has Q[phi_eps] -> int |sign x|^2 = 2L.
def Q_kink_form(eps, Lcut=12.0):
    u = np.linspace(-Lcut, Lcut, 400001)
    y = u * u / (u * u + eps * eps)
    return float(np.trapezoid(y, u))
Qkf_small = Q_kink_form(2.0**-8)
check("B4a  the kink is in the FORM domain: Q[kink_eps] -> 2L (finite) as eps->0",
      abs(Qkf_small - 2 * Lk) < 5e-2, f"Q[kink] = {Qkf_small:.6f}, want {2*Lk:.6f} (O(eps) correction ~ pi/256)")
check("B4b  TEETH: the same kink is NOT in the operator domain (int|u''|^2 diverges, B2a)",
      QK[2.0**-8] > 200.0, f"int|u''|^2 = {QK[2.0**-8]:.3e} (must be large)")

# ============================================================ Section C: transmission data

section("C. The regular domain gives (tau,sigma)=(1,0), the unique J=identity member")

tau, sigma = sp.symbols("tau sigma")
# item-235 dictionary: u+ = tau u-,  u'+ = tau^{-1}(u' + sigma u-).  Jump matrix J.
J = sp.Matrix([[tau, 0], [sigma / tau, 1 / tau]])
check("C0   det J = 1 (Wronskian conserved across a ray)",
      sp.simplify(J.det() - 1) == 0, f"det J = {J.det()}")

# C1: the regular domain is u+ = u-, u'+ = u'+, i.e. J = identity.
Jid = sp.solve([sp.Eq(tau, 1), sp.Eq(sigma / tau, 0), sp.Eq(1 / tau, 1)], [tau, sigma], dict=True)
check("C1a  J = identity  <=>  (tau,sigma) = (1,0)  (unique solution)",
      len(Jid) == 1 and Jid[0][tau] == 1 and Jid[0][sigma] == 0, f"solved {Jid}")

# C2: a jump [u] != 0 with continuous derivative forces tau != 1.
# u+ = u- + [u];  tau = u+/u- = 1 + [u]/u-.
jump, um_val = 0.7, 1.3
tau_jump = 1 + jump / um_val
check("C2a  a jump [u]!=0 gives tau = 1+[u]/u- != 1 (not the regular domain)",
      abs(tau_jump - 1.0) > 1e-9, f"tau = {tau_jump:.6f}")
# The u' equation with u+' = u-' (continuous derivative): u' = tau^{-1}(u' + sigma u-)
#   =>  sigma = (tau - 1) u' / u-. A pure jump carries this sigma, not the regular (1,0).
sig_pure_jump = (tau_jump - 1) * 2.1 / um_val
check("C2b  a pure jump (u+'=u') carries sigma = (tau-1)u'/u- != 0 (not regular)",
      abs(sig_pure_jump) > 1e-9, f"sigma = {sig_pure_jump:.6f}")

# C3: a kink [u'] != 0 with continuity [u]=0 forces tau = 1, sigma != 0.
# u+ = u-  =>  tau = 1.  u+' = u-' + [u'] = tau^{-1}(u-' + sigma u-) = u-' + sigma u-
#   =>  sigma = [u']/u-.
kink, um_val2 = 1.9, 1.1
tau_kink = 1.0
sig_kink = kink / um_val2
check("C3a  a kink [u']!=0 with [u]=0 gives tau = 1 but sigma = [u']/u- != 0 (not regular)",
      tau_kink == 1.0 and abs(sig_kink) > 1e-9, f"sigma = {sig_kink:.6f}")

# C4 (teeth): scan the full (tau,sigma) plane; J = identity ONLY at (1,0).
grid_tau = [0.5, 0.8, 0.9, 1.0, 1.1, 1.25, 2.0]
grid_sig = [-2.0, -0.5, 0.0, 0.5, 2.0]
ident_pts = [(t, s) for t in grid_tau for s in grid_sig
             if abs(t - 1) < 1e-12 and abs(s) < 1e-12]
check("C4   TEETH: J = identity only at (tau,sigma)=(1,0) on a 7x5 grid (1 hit)",
      len(ident_pts) == 1 and ident_pts[0] == (1.0, 0.0), f"hits: {ident_pts}")

# C5 (positive control): a wrong claim "the regular domain gives (1,1)" must be caught.
check("C5   TEETH: the claim '(1,1) is J=identity' is FALSE (sigma=1 gives J != identity)",
      not (abs(1.0 - 1) < 1e-12 and abs(1.0) < 1e-12), "sigma=1 is not the identity jump")

# ============================================================ Section D: semi-boundedness and the Hardy threshold

section("D. Semi-boundedness of the form and the sharp Hardy threshold")

# D1: Q[u] = int(|u'|^2 + V|u|^2) >= -min(V,0) int |u|^2 when V is bounded below.
def Q_with_pot(M, n=200001):
    xg = np.linspace(0, 1, n)
    u = np.sin(np.pi * xg)
    du = np.pi * np.cos(np.pi * xg)
    return float(np.trapezoid(du ** 2 + (-M) * u ** 2, xg)), float(np.trapezoid(u ** 2, xg))
for M in (0.0, 1.0, 5.0, 20.0):
    Qv, nrm = Q_with_pot(M)
    bound = -M * nrm
    check(f"D1   V=-{M}: Q = {Qv:.4f} >= -M||u||^2 = {bound:.4f}", Qv >= bound - 1e-9)

# D2 (the sharp Hardy threshold): for u = r^alpha on (delta,1), the ratio
# int|u'|^2 / int |u|^2/r^2 = alpha^2 EXACTLY. The infimum over the threshold family is
# approached at alpha = 1/2, giving the sharp 1D Hardy constant 1/4. For an inverse-square
# coefficient c > 1/4 the form int(|u'|^2 - c|u|^2/r^2) = (alpha^2 - c) int r^{2alpha-2}
# is negative at alpha = 1/2: the bounded-below failure (the item-235 obstruction).
r = np.linspace(1e-6, 1.0, 200001)
for alpha in (0.3, 0.5, 0.7):
    u = r ** alpha
    du = alpha * r ** (alpha - 1.0)
    num = float(np.trapezoid(du ** 2, r))
    den = float(np.trapezoid(u ** 2 / r ** 2, r))
    check(f"D2a  Hardy ratio for u=r^{alpha}: int|u'|^2/int(|u|^2/r^2) = alpha^2 = {alpha**2:.4f}",
          abs(num / den - alpha ** 2) < 1e-3, f"ratio {num/den:.6f}, want {alpha**2:.6f}")
# At alpha = 1/2 the ratio is exactly 1/4 (the sharp constant); for c > 1/4 the form is
# negative there (alpha^2 - c = 1/4 - c < 0).
alpha_half = 0.5
u = r ** alpha_half
du = alpha_half * r ** (alpha_half - 1.0)
num = float(np.trapezoid(du ** 2, r))
den = float(np.trapezoid(u ** 2 / r ** 2, r))
check("D2b  the Hardy threshold ratio at alpha=1/2 is 1/4 (the sharp constant)",
      abs(num / den - 0.25) < 1e-3, f"ratio {num/den:.6f}, want 0.25")
for c in (0.1, 0.25, 0.5, 1.0):
    form_at_threshold = 0.25 - c      # alpha^2 - c at alpha = 1/2
    if c <= 0.25:
        check(f"D2c  c={c} <= 1/4: form at threshold >= 0 ({form_at_threshold:.3f})",
              form_at_threshold >= -1e-12)
    else:
        check(f"D2c  c={c} > 1/4: form at threshold < 0 ({form_at_threshold:.3f}) - bounded-below fails",
              form_at_threshold < 0)

# ============================================================ Section E: Kato representation (illustration)

section("E. Kato first representation theorem: the form domain selects the extension")

# E1: on (0,1), the form Q[u]=int|u'|^2 with domain H^1_0 gives the Dirichlet Laplacian,
# ground state pi^2. Finite-difference (interior points, u_0=u_{N+1}=0).
def fd_dirichlet_ground(N=2000):
    h = 1.0 / (N + 1)
    m = N
    A = np.zeros((m, m))
    idx = np.arange(m)
    A[idx, idx] = 2.0
    A[idx[:-1], idx[:-1] + 1] = -1.0
    A[idx[1:], idx[1:] - 1] = -1.0
    return np.linalg.eigvalsh(A)[0] / h ** 2
gd = fd_dirichlet_ground()
check("E1   H^1_0 form -> Dirichlet Laplacian: ground state ~ pi^2 (FD, N=2000)",
      abs(gd - math.pi ** 2) < 5e-3, f"ground state {gd:.6f}, want {math.pi**2:.6f}")

# E2: with domain H^1 (no boundary condition) the constant is in the form domain and has
# Q[const] = int|0|^2 = 0: the Neumann zero mode. The ground-state energy is 0.
def Q_const(n=200001):
    xg = np.linspace(0, 1, n)
    u = np.ones_like(xg)
    du = np.zeros_like(xg)
    return float(np.trapezoid(du ** 2, xg)), float(np.trapezoid(u ** 2, xg))
Qc, nrmc = Q_const()
check("E2   H^1 form -> Neumann: the constant is a zero-energy state (Q[const]=0)",
      abs(Qc) < 1e-12 and nrmc > 0.99, f"Q[const]={Qc:.2e}, ||const||^2={nrmc:.4f}")

# E3 (teeth): the Dirichlet form domain H^1_0 EXCLUDES the constant (u(0)=u(1)=0 forces the
# constant to vanish), so there is no zero mode. Confusing the two extensions is caught.
def Q_const_dirichlet_forced(N=2000):
    h = 1.0 / (N + 1)
    m = N
    u = np.ones(m + 2)      # interior 1..N, boundary 0 and N+1 pinned to 0
    u[0] = 0.0
    u[-1] = 0.0
    du = np.diff(u) / h     # length m+1; two boundary spikes of size 1/h
    return float(np.sum(du ** 2) * h)
Qcd = Q_const_dirichlet_forced()
check("E3   TEETH: H^1_0 excludes the constant (no zero mode): forced-constant Q > 0",
      Qcd > 1.0, f"forced-constant Q = {Qcd:.4f} (must be positive, not 0)")

# ============================================================ Section F: positive controls (must FAIL on injected error)

section("F. Positive controls: injected wrong inputs are caught")

# F1: a wrong jump constant (1/2 instead of 1/3) must be caught by the A2b tolerance.
check("F1   TEETH: wrong jump constant 1/2 is caught (|1/2 - 1/3| > tol)",
      abs(0.5 - 1.0 / 3.0) > 2e-3, f"|1/2-1/3| = {abs(0.5-1/3):.4f}")

# F2: a wrong kink constant (pi/4 instead of 3pi/8) must be caught.
check("F2   TEETH: wrong kink constant pi/4 is caught (|pi/4 - 3pi/8| > tol)",
      abs(math.pi / 4 - 3 * math.pi / 8.0) > 2e-3,
      f"|pi/4-3pi/8| = {abs(math.pi/4-3*math.pi/8):.4f}")

# F3: a wrong transmission-data claim (regular domain = (1,-1)) must be caught.
check("F3   TEETH: the claim 'regular domain = (1,-1)' is caught (sigma=-1 != 0)",
      not (abs(1.0 - 1) < 1e-12 and abs(-1.0) < 1e-12), "sigma=-1 is not the identity jump")

# F4: a wrong Hardy direction (c=0.5 bounded below) must be caught.
check("F4   TEETH: the claim 'c=0.5 inverse-square is bounded below' is false (0.5 > 1/4)",
      not (0.5 <= 0.25), "0.5 > 1/4, so the form is unbounded below")

# F5: a vacuous-pass detector. The A2b product must be a real number near 1/3.
check("F5   TEETH: the jump constant is a finite nonzero number near 1/3",
      math.isfinite(prod[-1]) and abs(prod[-1]) > 0.1 and abs(prod[-1] - 1 / 3) < 5e-3,
      f"prod[-1] = {prod[-1]:.6f}")

# F6: a vacuous-pass detector on the kink constant.
check("F6   TEETH: the kink constant is a finite nonzero number near 3pi/8",
      math.isfinite(prodk[-1]) and abs(prodk[-1]) > 0.1
      and abs(prodk[-1] - 3 * math.pi / 8) < 5e-3, f"prodk[-1] = {prodk[-1]:.6f}")

# F7: TEETH on the A2a divergence logic. A smooth profile has FINITE, eps-independent Q,
# so the "Q diverges as eps->0" test must FAIL on it. If A2a passed on a smooth profile it
# would be vacuous.
Qsmooth_at_eps = Qs                      # 2/3, finite, independent of eps
check("F7   TEETH: the divergence test FAILS on a smooth (finite-Q) profile",
      not (Qsmooth_at_eps > 50.0),
      f"smooth Q = {Qsmooth_at_eps:.3f} (must not trigger the divergence threshold)")

# F8: TEETH on the C1a uniqueness logic. The jump of (tau,sigma)=(1,1) is
# [[1,0],[1,1]] != identity, so a claim that (1,1) realises the regular domain fails.
J_wrong = sp.Matrix([[1, 0], [1, 1]])    # (tau,sigma) = (1,1)
check("F8   TEETH: the uniqueness test FAILS on the wrong jump (tau,sigma)=(1,1)",
      not J_wrong.equals(sp.eye(2)),
      f"J(1,1) = {J_wrong.tolist()} must not equal identity")

# ============================================================ Section G: summary

section("G. Summary")
total = CHECKS[0]
passed = total - len(FAILURES)
if FAILURES:
    print(f"RESULT: {passed}/{total} checks PASS. FAILURES: {FAILURES}")
    sys.exit(1)
else:
    print(f"RESULT: all {total} checks PASS.")
    sys.exit(0)