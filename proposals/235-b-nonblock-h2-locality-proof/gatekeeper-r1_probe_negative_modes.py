"""Gatekeeper probe (read-only verification of item 235 claims).

Negative angular modes = branch-equation roots at mu = i*nu, nu > 0:
    T(i nu) = (tau+1/tau) cosh(nu ell) + (sigma/(tau nu)) sinh(nu ell)
must equal 2 cos(pi k / n) for some k = 0..2n-1.
Counts via dense sign-change scan + bisection, independent code path.
Also: tau=1 FEM (script's own function, imported) for cross-check.
"""
import math
import numpy as np
import sys
sys.path.insert(0, r"C:\Users\redgi\Projects\namcg-lab@gpu\proposals\235-b-nonblock-h2-locality-proof")
from verify235_r1_spectrum import fem_delta_spectrum_eig, T_of_mu  # reuse only FEM + T

ELL = math.pi

def T_imag_axis(mu_abs, tau, sigma):
    """T at mu = i*nu (nu = mu_abs > 0), real-valued."""
    nu = mu_abs
    return (tau + 1.0/tau)*math.cosh(nu*ELL) + (sigma/(tau*nu))*math.sinh(nu*ELL)

def count_negatives(n, tau, sigma, nu_max=200.0, nsamp=400000):
    targets = [2.0*math.cos(math.pi*k/n) for k in range(2*n)]
    xs = np.linspace(1e-9, nu_max, nsamp)
    counts = {}
    total = 0
    for t in targets:
        f = (tau + 1.0/tau)*np.cosh(xs*ELL) + (sigma/(tau*xs))*np.sinh(xs*ELL) - t
        sgn = np.sign(f)
        idx = np.where(np.diff(sgn) != 0)[0]
        # dedupe roots shared by duplicate targets
        roots = []
        for i in idx:
            lo, hi = xs[i], xs[i+1]
            flo = f[i]
            for _ in range(100):
                mid = 0.5*(lo+hi)
                if (f[lo_idx:=i]*0 + ( (tau+1.0/tau)*math.cosh(mid*ELL) + (sigma/(tau*mid))*math.sinh(mid*ELL) - t )) * flo <= 0:
                    hi = mid
                else:
                    lo = mid
            roots.append(0.5*(lo+hi))
        # merge duplicates within a target list
        merged = []
        for r in roots:
            if not merged or abs(r-merged[-1]) > 1e-6:
                merged.append(r)
        counts[round(t,6)] = len(merged)
        total += len(merged)
    # NOTE: duplicate targets (k and 2n-k give same value) would double-count;
    # instead count distinct eigenvalue roots: union over targets with dedupe
    return counts, total

def count_negatives_dedup(n, tau, sigma, nu_max=200.0, nsamp=600000):
    """Count distinct nu>0 with T(i nu) in targets (dedupe across equal targets)."""
    targets = sorted(set(round(2.0*math.cos(math.pi*k/n), 12) for k in range(2*n)))
    xs = np.linspace(1e-9, nu_max, nsamp)
    T = (tau + 1.0/tau)*np.cosh(xs*ELL) + (sigma/(tau*xs))*np.sinh(xs*ELL)
    found = []
    for t in targets:
        f = T - t
        sgn = np.sign(f)
        idx = np.where(np.diff(sgn) != 0)[0]
        for i in idx:
            lo, hi = xs[i+1], xs[i+1+1]
            flo = f[i+1] if i+1 < len(f) else f[i]
            # bisection on exact function
            fn = lambda x: (tau+1.0/tau)*math.cosh(x*ELL) + (sigma/(tau*x))*math.sinh(x*ELL) - t
            flo = fn(lo)
            for _ in range(100):
                mid = 0.5*(lo+hi)
                if fn(lo)*fn(mid) <= 0:
                    hi = mid
                else:
                    lo = mid
            r = 0.5*(lo+hi)
            if not found or min(abs(r-x) for x in found) > 1e-6:
                found.append(r)
    return sorted(found)

if __name__ == "__main__":
    print("=== negative-mode census via branch equations on the imaginary axis (independent path) ===")
    cases = [
        (2, 1.0, -2.0),   # pack case: expect 4 = 2n
        (2, 1.0, -6.0),   # pack case: expect 4
        (3, 1.0, -3.0),   # pack case: expect 6
        (2, 1.0, -0.01),  # OFF-PACK: tiny |sigma|
        (2, 1.0, -0.5),
        (2, 1.0, -1.0),
        (4, 1.0, -2.0),   # off-pack n
        (5, 1.0, -1.0),
        (2, 1.7, -2.0),   # tau != 1, large |sigma|
        (2, 1.7, -0.5),
        (2, 1.7, -0.01),  # tau != 1, tiny |sigma|
        (3, 1.5, -0.1),
    ]
    for (n, tau, sigma) in cases:
        roots = count_negatives_dedup(n, tau, sigma)
        print(f"n={n} tau={tau} sigma={sigma}: {len(roots)} negative modes at nu = {['%.4f'%r for r in roots]}  (2n={2*n})")
