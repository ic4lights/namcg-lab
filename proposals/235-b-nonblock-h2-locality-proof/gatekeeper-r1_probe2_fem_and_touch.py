"""Gatekeeper probe 2: (a) tau=1 FEM negative-mode census at off-pack sigma;
(b) branch-scan with touching-root detection (dense |f| minima) to catch degeneracy."""
import math, sys
import numpy as np
sys.path.insert(0, r"C:\Users\redgi\Projects\namcg-lab@gpu\proposals\235-b-nonblock-h2-locality-proof")
from verify235_r1_spectrum import fem_delta_spectrum_eig

ELL = math.pi

def T_img(nu, tau, sigma):
    return (tau + 1.0/tau)*math.cosh(nu*ELL) + (sigma/(tau*nu))*math.sinh(nu*ELL)

def count_negatives_full(n, tau, sigma, nu_max=300.0, nsamp=1200000):
    """Count distinct nu>0 with T(i nu) = target, via sign changes AND touching minima."""
    targets = sorted(set(round(2.0*math.cos(math.pi*k/n), 12) for k in range(2*n)))
    xs = np.linspace(1e-9, nu_max, nsamp)
    T = (tau + 1.0/tau)*np.cosh(xs*ELL) + (sigma/(tau*xs))*np.sinh(xs*ELL)
    found = []
    for t in targets:
        f = T - t
        sgn = np.sign(f)
        # sign changes
        idx = np.where(np.diff(sgn) != 0)[0]
        fn = lambda x: T_img(float(x), tau, sigma) - t
        for i in idx:
            lo, hi = xs[i+1], xs[i+2] if i+2 < len(xs) else xs[i+1]*1.0000001
            flo = fn(lo)
            for _ in range(100):
                mid = 0.5*(lo+hi)
                if fn(lo)*fn(mid) <= 0: hi = mid
                else: lo = mid
            r = 0.5*(lo+hi)
            if not found or min(abs(r-x) for x in found) > 1e-6:
                found.append(r)
        # touching roots: local minima of |f| below 1e-8 with f not changing sign
        a = np.abs(f)
        loc = np.where((a[1:-1] < a[:-2]) & (a[1:-1] <= a[2:]) & (a[1:-1] < 1e-9))[0]
        for i in loc:
            # refine by golden-section on |f|
            lo, hi = xs[i], xs[i+2]
            for _ in range(200):
                m1 = lo + 0.382*(hi-lo); m2 = lo + 0.618*(hi-lo)
                if abs(fn(m1)) < abs(fn(m2)): hi = m2
                else: lo = m1
            r = 0.5*(lo+hi)
            if abs(fn(r)) < 1e-8 and (not found or min(abs(r-x) for x in found) > 1e-6):
                found.append(r)
    return sorted(found)

print("=== (a) tau=1 FEM census (script's own FEM, signed eigenvalues) ===")
for (n, sigma, K) in [(2,-0.01,800),(2,-0.5,800),(2,-1.0,800),(2,-2.0,800),
                      (4,-2.0,600),(5,-1.0,600),(2,-0.1,1200),(3,-0.3,800)]:
    w = fem_delta_spectrum_eig(n, sigma, K=K)
    nneg = int(np.sum(w < -1e-9))
    print(f"FEM n={n} sigma={sigma} K={K}: {nneg} negative (2n={2*n}); lowest {np.round(w[:6],4).tolist()}")

print()
print("=== (b) branch-scan with touching-root detection ===")
for (n, tau, sigma) in [(2,1.0,-2.0),(2,1.0,-6.0),(3,1.0,-3.0),(2,1.0,-0.01),
                        (2,1.0,-0.5),(2,1.0,-1.0),(2,1.7,-2.0),(2,1.7,-0.5),(2,1.7,-0.01),(3,1.5,-0.1)]:
    roots = count_negatives_full(n, tau, sigma)
    print(f"branch n={n} tau={tau} sigma={sigma}: {len(roots)} at nu={['%.4f'%r for r in roots]} (2n={2*n})")
