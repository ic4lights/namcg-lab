"""Sharp test of the naive per-ray Bessel-sum representation at n=1 (the plane).

For n=1 the uniform cone IS the plane: sum_{m in Z} e^{-x} I_{|m|}(x) = 1 EXACTLY
(Neumann), so the uniform heat-trace constant C(1,0)=0 and the reference is n=1.
If the certified per-ray root set gave a valid spectral input, the n=1 per-ray
Bessel sum would have to approach the plane identity 1 with an INTEGRABLE tail
(the per-ray data are a small perturbation of the plane, so the true constant is 0).
"""
import numpy as np
from scipy.special import ive

np.seterr(all='ignore')

def Pm_batch(mu, ell=np.pi):
    mu = np.asarray(mu, dtype=float)
    c = np.cos(mu*ell)
    s = np.where(np.abs(mu) < 1e-13, ell, np.sin(mu*ell)/np.where(mu == 0, 1.0, mu))
    G = np.empty((mu.shape[0], 2, 2))
    G[:, 0, 0] = c; G[:, 0, 1] = s; G[:, 1, 0] = -mu*mu*s; G[:, 1, 1] = c
    return G

def Jm(tau, sigma):
    return np.array([[tau, 0.0], [sigma/tau, 1.0/tau]])

def trM_grid(mu, taus, sigmas, ell=np.pi):
    mu = np.asarray(mu, dtype=float)
    P = Pm_batch(mu, ell)
    M = np.broadcast_to(np.eye(2), (mu.shape[0], 2, 2)).copy()
    for j in range(len(taus)):
        M = M @ Jm(taus[j], sigmas[j]); M = np.matmul(P, M)
    return M[:, 0, 0].real + M[:, 1, 1].real

from scipy.optimize import brentq
def scan_roots(taus, sigmas, xlo, xhi, spacing):
    grid = np.arange(xlo, xhi+spacing, spacing)
    vals = trM_grid(grid, taus, sigmas) - 2.0
    idx = np.where(np.sign(vals[:-1])*np.sign(vals[1:]) < 0)[0]
    return np.array(sorted(brentq(lambda x: float(trM_grid([x],taus,sigmas)[0]-2.0),
                   grid[i], grid[i+1], xtol=1e-14, rtol=8.9e-16) for i in idx))

print('=== n=1: uniform (plane) identity sum_{m in Z} ive(|m|,x) ===')
ms = np.arange(-2000, 2001)
nus_u = np.abs(ms).astype(float)
for x in [0.5, 1, 5, 20, 80, 300]:
    print(f'  x={x:6.1f}  sum={np.sum(ive(nus_u, x)):.12f}   (exact plane identity = 1)')

print()
print('=== n=1 per-ray: tau=(1.1,0.9), sigma=(0.1,-0.1) ===')
for (taus, sigmas) in [([1.1, 0.9], [0.1, -0.1]), ([1.05, 0.95], [0.0, 0.2])]:
    r = scan_roots(taus, sigmas, -400, 400, 0.0005)
    pos = np.sort(r[r > 1e-10])
    neg = np.sort(r[r < -1e-10])
    print(f'  data tau={taus} sig={sigmas}: {len(r)} roots in [-400,400], {len(pos)} positive')
    print(f'    smallest positive roots: {np.round(pos[:6],6)}')
    print(f'    positive-root spacing near 1: {np.round(np.diff(pos[(pos>0.8)&(pos<3.0)])[:8],6)}')
    for x in [1, 5, 20, 80, 300, 900]:
        sp = np.sum(ive(pos, x))
        print(f'    x={x:6.1f}  sum_{{pos}} ive = {sp:.10f}   (plane identity target 1)   1-sum={1-sp: .3e}   1/sqrt(2pi x)/2={0.5/np.sqrt(2*np.pi*x):.3e}')
    # tail coefficient: fit (1 - sum) / ive(0,x)
    for x in [300, 900]:
        ratio = (1 - np.sum(ive(pos, x)))/ive(0.0, x)
        print(f'    tail ratio (1-sum)/ive(0,x) at x={x}: {ratio:.6f}')
