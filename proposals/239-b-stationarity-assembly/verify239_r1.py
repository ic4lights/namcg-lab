r"""verify239_r1.py - item 239 (Problem B, stationarity assembly, bounded analysis).

Verifies the recorded identities on which the assembly decomposition of
proposals/239-b-stationarity-assembly/proposal-r1.md relies, plus the
structural state-independence / state-dependence witness that localises the
obstruction.  Every check is a check, not a proof; the reasoning is in the
proposal.

Sections
  A  replica insertion identity (appH L2395-2435)
  B  area-coefficient relation (appH L2445-2449, L2854-2858)
  C  first-law decomposition and the stationarity equivalence (ch06 L219-247)
  D  localisation witness: heat-trace data are state-independent, the
     stationarity residual Tr(delta rho H_D) is state-dependent
  E  positive controls (injected-error teeth); each CTRL-* must FIRE

Exit code 0 iff every check passes.  Dependencies: sympy (no scipy, no numpy).

Usage:  cd proposals/239-b-stationarity-assembly && python verify239_r1.py
"""
import sys
import sympy as sp

PASS = []
FAIL = []


def check(name, cond, detail=""):
    if cond:
        PASS.append(name)
        print(f"PASS  {name}  {detail}")
    else:
        FAIL.append(name)
        print(f"FAIL  {name}  {detail}")


def expect_fire(name, fn):
    """Positive control: fn() must return False (the check must fire)."""
    fired = not fn()
    if fired:
        PASS.append(name)
        print(f"FIRE  {name}  (injected-error control fired as required)")
    else:
        FAIL.append(name)
        print(f"DEAD  {name}  (injected-error control did NOT fire)")


# --------------------------------------------------------------------------
# Section A: replica insertion identity
# --------------------------------------------------------------------------
# Recorded (appH L2404-2426):
#   W_n(eps) = ln Z_n(eps) - n ln Z_1(eps)
#   S_D(eps) = (1 - n d/dn) W_n(eps) |_{n=1}
#   I_n := d_eps S_{E,n};  d_eps ln Z_n = -<I_n>_n
#   =>  d_eps S_D = d_n <I_n>_n |_{n=1} - <I_1>_1
# We verify this from the definitions with <I_n>_n an arbitrary function
# f(n,eps) and <I_1>_1 an arbitrary function g(eps), using the consistency
# f(1,eps) = g(eps) (the n=1 insertion is the n=1 expectation).

n, eps = sp.symbols("n epsilon", positive=True)
# f(n,eps) = <I_n>_n, an arbitrary smooth function of the replica number and
# the deformation parameter.  <I_1>_1 is the n=1 restriction f(1,eps) (the
# n=1 insertion is the n=1 expectation of the same family).
f = sp.Function("f")(n, eps)
g = f.subs(n, 1)                      # <I_1>_1 = f(1,eps)

# d_eps ln Z_n = -f(n,eps);  d_eps ln Z_1 = -f(1,eps).
# W(n,eps) = ln Z_n - n ln Z_1  =>  d_eps W = -f(n,eps) + n f(1,eps).
h = -f + n * g
# S_D(eps) = (1 - n d/dn) W |_{n=1};  d_eps S_D = (1 - n d/dn) d_eps W |_{n=1}
# (1 - n d/dn) h(n) |_{n=1} = h(1) - h'(1)
d_eps_SD = sp.simplify(h.subs(n, 1) - sp.diff(h, n).subs(n, 1))

# target: d_n <I_n>_n|_{n=1} - <I_1>_1 = f_n(1,eps) - f(1,eps)
target = sp.simplify(sp.diff(f, n).subs(n, 1) - g)
check("A1", sp.simplify(d_eps_SD - target) == 0,
      f"d_eps S_D = {d_eps_SD}; target = {target}")

# the n=1 value h(1) vanishes identically (a structural check of the derivation)
check("A1b", sp.simplify(h.subs(n, 1)) == 0, "h(1) = -f(1,eps)+f(1,eps) = 0")

# equivalence: d_eps S_D = 0  <=>  d_n<I_n>_n|_1 = <I_1>_1
check("A2", sp.simplify(d_eps_SD - target) == 0 and sp.simplify(target) == target,
      "equivalence is the same identity read at zero (A1)")

# a concrete instance: f(n,eps) = a + b n + c(eps) n^2
a, b = sp.symbols("a b", real=True)
c = sp.Function("c")(eps)
f_inst = a + b * n + c * n**2
g_inst = f_inst.subs(n, 1)
h_inst = -f_inst + n * g_inst
lhs = sp.simplify(h_inst.subs(n, 1) - sp.diff(h_inst, n).subs(n, 1))
rhs = sp.simplify(sp.diff(f_inst, n).subs(n, 1) - g_inst)
check("A3", sp.simplify(lhs - rhs) == 0, f"concrete instance: lhs={lhs}, rhs={rhs}")

# a second instance with an essential n-dependence: f = eps*n + sin(n)*eps^2
f_inst2 = eps * n + sp.sin(n) * eps**2
g_inst2 = f_inst2.subs(n, 1)
h_inst2 = -f_inst2 + n * g_inst2
lhs2 = sp.simplify(h_inst2.subs(n, 1) - sp.diff(h_inst2, n).subs(n, 1))
rhs2 = sp.simplify(sp.diff(f_inst2, n).subs(n, 1) - g_inst2)
check("A4", sp.simplify(lhs2 - rhs2) == 0, f"second instance: lhs={lhs2}, rhs={rhs2}")


# injected-error control for A: misapply (1 - n d/dn) as (1 + n d/dn)
def ctrl_A():
    d_bad = sp.simplify(h.subs(n, 1) + sp.diff(h, n).subs(n, 1))   # wrong sign
    return sp.simplify(d_bad - target) == 0
expect_fire("A-CTRL", ctrl_A)

# second control: wrong target sign
def ctrl_A2():
    h_bad = -f + n * g
    d_bad = sp.simplify(h_bad.subs(n, 1) - sp.diff(h_bad, n).subs(n, 1))
    bad_target = sp.simplify(sp.diff(f, n).subs(n, 1) + g)   # wrong sign on <I_1>
    return sp.simplify(d_bad - bad_target) == 0
expect_fire("A-CTRL2", ctrl_A2)

# --------------------------------------------------------------------------
# Section B: area-coefficient relation
# --------------------------------------------------------------------------
# Recorded (appH L2445-2449):
#   S = A_G/(48 pi) * sum_s w_s tr I_s LUV_s^2
#   1/(16 pi G) = sum_s w_s tr I_s LUV_s^2 / (192 pi^2)
#   => S = A_G/(4G).
# And (L2854-2858) the first-order form
#   delta S_D|_{LUV^2} = (1/48 pi) sum_s w_s tr I_s LUV_s^2 delta A_G
#                       = delta A_G/(4G).
X = sp.symbols("X", positive=True)          # X = sum_s w_s tr I_s LUV_s^2
dA = sp.symbols("deltaA", real=True)        # delta A_G(Sigma)

# Einstein coefficient: 1/(16 pi G) = X/(192 pi^2)  =>  G = 12 pi / X
G = sp.symbols("G", positive=True)
G_sol = sp.solve(sp.Eq(1 / (16 * sp.pi * G), X / (192 * sp.pi**2)), G)[0]
check("B1", sp.simplify(G_sol - 12 * sp.pi / X) == 0, f"G = {G_sol}")

# area coefficient: 1/(4G) = X/(48 pi)
check("B2", sp.simplify(1 / (4 * G_sol) - X / (48 * sp.pi)) == 0,
      "1/(4G) = X/(48 pi)")

# first-order area response: (1/48pi) X dA = dA/(4G)
lhsB = X * dA / (48 * sp.pi)
rhsB = dA / (4 * G_sol)
check("B3", sp.simplify(lhsB - rhsB) == 0,
      "delta S_D|_{LUV^2} = delta A_G/(4G)")

# the zeroth-order form S = A_G X/(48 pi) = A_G/(4G)
AG = sp.symbols("A_G", positive=True)
check("B4", sp.simplify(AG * X / (48 * sp.pi) - AG / (4 * G_sol)) == 0,
      "S = A_G/(4G)")


def ctrl_B():
    # wrong factor 1/24 pi instead of 1/48 pi
    return sp.simplify(X * dA / (24 * sp.pi) - dA / (4 * G_sol)) == 0
expect_fire("B-CTRL", ctrl_B)


# --------------------------------------------------------------------------
# Section C: first-law decomposition and the stationarity equivalence
# --------------------------------------------------------------------------
# Recorded (ch06 L219-247):
#   delta S_D = delta<H_D> = (2 pi/kappa) int delta<T> + delta A/(4 G_A)
#   ass:EE (eq:first-law-zero): the RHS = 0.
# Stationarity delta S_D = 0  <=>  (2 pi/kappa) int delta<T> = - delta A/(4 G_A).
kap, GA = sp.symbols("kappa G_A", positive=True)
intdT = sp.symbols("intdeltaT", real=True)   # (2 pi/kappa) int delta<T>  (combined)
dA2 = sp.symbols("deltaA2", real=True)
dSD = intdT + dA2 / (4 * GA)
check("C1", sp.simplify(dSD) == intdT + dA2 / (4 * GA), "first-law structure")
# equivalence dSD = 0 <=> intdT = -dA2/(4 GA)
check("C2", sp.simplify(sp.solve(sp.Eq(dSD, 0), intdT)[0] + dA2 / (4 * GA)) == 0,
      "delta S_D=0 <=> modular response = -area response")


def ctrl_C():
    # wrong: stationarity <=> intdT = +dA2/(4 GA)
    return sp.simplify(sp.solve(sp.Eq(dSD, 0), intdT)[0] - dA2 / (4 * GA)) == 0
expect_fire("C-CTRL", ctrl_C)


# --------------------------------------------------------------------------
# Section D: localisation witness
# --------------------------------------------------------------------------
# Structural claim of the proposal: the item-235..238 transmission data are
# operator-domain / heat-trace data (state-independent), while the
# stationarity residual Tr(delta rho H_D), H_D = -ln rho_D, is a functional
# of the state.  Witness on a fixed two-level algebra with a fixed
# Hamiltonian H (hence a fixed one-loop operator O = f(H) and fixed heat
# trace): two states rho_p = diag(p, 1-p), p != 1/2, share the operator data
# but have different stationarity residuals.

import math

s = sp.symbols("s", positive=True)
h0, h1 = sp.symbols("h0 h1", real=True)
# heat trace of the fixed operator H = diag(h0,h1): Tr e^{-sH} = e^{-s h0}+e^{-s h1}
heat_trace = sp.exp(-s * h0) + sp.exp(-s * h1)

# state-independence: the heat trace does not involve any state variable.
state_vars = set(heat_trace.free_symbols)
check("D1", state_vars == {s, h0, h1},
      f"heat-trace free symbols = {sorted(map(str, state_vars))} (no state variable)")

# stationarity residual for rho_p = diag(p,1-p): H_D = -ln rho_p,
# delta rho = diag(t,-t) traceless;  Tr(delta rho H_D) = t ln((1-p)/p).
t = sp.symbols("t", real=True)
p = sp.symbols("p", positive=True)
residual = sp.simplify(t * (sp.log(1 - p) - sp.log(p)))
check("D2", sp.simplify(residual - t * sp.log((1 - p) / p)) == 0,
      "Tr(delta rho H_D) = t ln((1-p)/p)")

# residual vanishes exactly at the maximally mixed state p = 1/2
check("D3", sp.simplify(residual.subs(p, sp.Rational(1, 2))) == 0,
      "residual = 0 at p = 1/2 (H_D proportional to identity)")

# two states with the same operator data (same H, same heat trace) but
# different residuals: p1 != p2, both != 1/2
p1, p2 = sp.Rational(3, 10), sp.Rational(2, 5)
r1 = float(residual.subs({p: p1, t: 1}))
r2 = float(residual.subs({p: p2, t: 1}))
check("D4", abs(r1 - r2) > 1e-3,
      f"residuals p=3/10: {r1:.6f}, p=2/5: {r2:.6f} (differ; same H, same heat trace)")

# parameter-range coverage: residual nonzero for every p in (0,1)\{1/2},
# zero only at p=1/2; sign flips across p=1/2
grid = [0.05, 0.1, 0.2, 0.3, 0.4, 0.45, 0.49, 0.51, 0.55, 0.6, 0.7, 0.8, 0.9, 0.95]
nz = all(abs(float(residual.subs({p: pv, t: 1}))) > 1e-9 for pv in grid if pv != 0.5)
sign_flip = (float(residual.subs({p: 0.4, t: 1})) > 0) and (float(residual.subs({p: 0.6, t: 1})) < 0)
check("D5", nz and sign_flip,
      "residual nonzero off p=1/2 over the sampled range and sign-flips across it")

# the area-response formula (Section B) contains no state variable:
# delta S_D|_{LUV^2} = X dA/(48 pi) depends only on the operator data X and the geometry dA.
area_formula_vars = set((X * dA / (48 * sp.pi)).free_symbols)
check("D6", area_formula_vars == {X, dA},
      f"area-formula free symbols = {sorted(map(str, area_formula_vars))} (operator + geometry only)")


def ctrl_D():
    # corrupted witness: claim the residual is state-independent (equal for p1,p2)
    return abs(float(residual.subs({p: p1, t: 1})) - float(residual.subs({p: p2, t: 1}))) < 1e-9
expect_fire("D-CTRL", ctrl_D)


# --------------------------------------------------------------------------
# Section E: summary
# --------------------------------------------------------------------------
print()
print(f"TOTAL: {len(PASS) + len(FAIL)} checks, {len(FAIL)} failures")
if FAIL:
    print("FAILURES:", FAIL)
    sys.exit(1)
print("ALL CHECKS PASS")
sys.exit(0)