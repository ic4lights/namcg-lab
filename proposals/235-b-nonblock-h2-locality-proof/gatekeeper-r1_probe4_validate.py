"""Probe 4: (a) validate my tau!=1 FEM against branch-equation roots (positive modes);
(b) zero-mode-lifted edge cases: sigma = -2/pi, -4/pi at n=2 (T(0) hits a target)."""
import math, sys
import numpy as np
sys.path.insert(0, r"C:\Users\redgi\Projects\namcg-lab@gpu\proposals\235-b-nonblock-h2-locality-proof")
from verify235_r1_spectrum import branch_roots, fem_delta_spectrum_eig
sys.path.insert(0, r"C:\Users\redgi\Projects\namcg-lab@gpu\scratch\gk235")
from probe3_tau_ne_1_fem import fem_tau_ne_1

print("=== (a) tau!=1: my FEM positive spectrum vs branch-equation roots ===")
for (n, tau, sigma) in [(2, 1.7, 0.0), (2, 1.7, 3.0), (2, 1.7, -2.0), (3, 1.7, 3.0)]:
    roots = branch_roots(n, math.pi, tau, sigma, kmax=20)
    fem = fem_tau_ne_1(n, tau, sigma, K=600)
    fem_pos = fem[fem > 1e-8]
    m = min(len(fem_pos), len(roots))
    d1 = float(np.max(np.min(np.abs(fem_pos[:m, None] - np.array(roots)[None, :]), axis=1))) if m else 9e9
    d2 = float(np.max(np.min(np.abs(np.array(roots)[:m, None] - fem_pos[None, :]), axis=1))) if m else 9e9
    print(f"n={n} tau={tau} sigma={sigma}: FEM {len(fem_pos)} pos vs {len(roots)} roots; "
          f"FEM->roots {d1:.2e}; roots->FEM {d2:.2e}; FEM[:6]={np.round(fem_pos[:6],4).tolist()}")

print()
print("=== (b) zero-mode edge cases (tau=1 FEM, n=2) ===")
for sigma in [-2.0/math.pi, -4.0/math.pi, -2/np.pi+1e-3, -0.63]:
    w = fem_delta_spectrum_eig(2, sigma, K=1200)
    near0 = w[np.abs(w) < 1e-3]
    T0 = 2.0 + sigma*math.pi
    print(f"sigma={sigma:.6f}: T(0)={T0:.6f}; FEM eigenvalues within 1e-3 of 0: {np.round(near0,5).tolist()}; "
          f"lowest 6: {np.round(w[:6],4).tolist()}")
print()
print("targets for n=2: 2cos(pi k/2) =", [2*math.cos(math.pi*k/2) for k in range(4)])
print("T(0)=2+sigma*pi = 0  <=> sigma = -2/pi =", -2/math.pi)
print("T(0)=2+sigma*pi = -2 <=> sigma = -4/pi =", -4/math.pi)
