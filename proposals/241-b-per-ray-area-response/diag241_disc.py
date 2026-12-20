"""Discontinuity of the naive representation AT the uniform point.

The per-ray data are a smooth perturbation of the uniform cone, whose constant
term is finite.  If the naive Bessel-sum output is divergent for every
non-uniform perturbation however small, the representation cannot be the
correct spectral input (its X->inf output is discontinuous in the data).

Family: n=1, tau=(1+d, 1-d), sigma=(0,0), d -> 0.  Uniform limit d=0 is the
plane, C=0 exactly.
"""
import numpy as np
from scipy.special import ive
from scipy.optimize import brentq
from scipy.integrate import quad
np.seterr(all='ignore')

def Pm_batch(mu, ell=np.pi):
    mu = np.asarray(mu, dtype=float)
    c = np.cos(mu*ell); s = np.where(np.abs(mu) < 1e-13, ell, np.sin(mu*ell)/np.where(mu == 0, 1.0, mu))
    G = np.empty((mu.shape[0], 2, 2)); G[:,0,0]=c; G[:,0,1]=s; G[:,1,0]=-mu*mu*s; G[:,1,1]=c
    return G
def Jm(tau, sigma): return np.array([[tau, 0.0], [sigma/tau, 1.0/tau]])
def trM_grid(mu, taus, sigmas, ell=np.pi):
    mu = np.asarray(mu, dtype=float); P = Pm_batch(mu, ell)
    M = np.broadcast_to(np.eye(2), (mu.shape[0],2,2)).copy()
    for j in range(len(taus)):
        M = M @ Jm(taus[j], sigmas[j]); M = np.matmul(P, M)
    return M[:,0,0].real + M[:,1,1].real
def scan_roots(taus, sigmas, xlo, xhi, spacing):
    grid = np.arange(xlo, xhi+spacing, spacing)
    vals = trM_grid(grid, taus, sigmas) - 2.0
    idx = np.where(np.sign(vals[:-1])*np.sign(vals[1:]) < 0)[0]
    return np.array(sorted(brentq(lambda x: float(trM_grid([x],taus,sigmas)[0]-2.0),
                   grid[i], grid[i+1], xtol=1e-14, rtol=8.9e-16) for i in idx))
def C_of(pos, n, X):
    def f(x): return 0.5*(np.sum(ive(pos, x)) - n)
    pts = [p for p in [0.1,0.25,0.5,1,2,4,8,16,32,64,128,256,512,1024] if p < X]
    edges = [0.0]+pts+[X]
    return sum(quad(f, lo, hi, limit=500)[0] for lo, hi in zip(edges[:-1], edges[1:]))

print(f'{"d":>8} {"mu_min":>10} {"C(100)":>12} {"C(400)":>12} {"C(1600)":>12} {"C(400)-C(100)":>14} {"-1/sqrt(2pi)*(s4-s1)":>22}')
for d in [0.2, 0.1, 0.05, 0.02, 0.01, 0.005, 0.002, 0.001]:
    taus = [1+d, 1-d]; sigmas = [0.0, 0.0]
    r = scan_roots(taus, sigmas, -400, 400, 0.0005)
    pos = np.sort(r[r > 1e-10])
    c1, c4, c16 = C_of(pos, 1, 100.0), C_of(pos, 1, 400.0), C_of(pos, 1, 1600.0)
    pred = -(np.sqrt(400)-np.sqrt(100))/np.sqrt(2*np.pi)
    print(f'{d:8.4f} {pos[0]:10.6f} {c1:12.6f} {c4:12.6f} {c16:12.6f} {c4-c1:14.6f} {pred:22.6f}')

print()
print('uniform control d=0 (plane identity, C=0):')
ms = np.arange(-2000,2001); nus = np.abs(ms).astype(float)
def fu(x): return 0.5*(np.sum(ive(nus,x))-1.0)
pts=[0.1,0.25,0.5,1,2,4,8,16,32,64,128,256]
print(f'  C = {sum(quad(fu,lo,hi,limit=400)[0] for lo,hi in zip([0.0]+pts,pts+[400.0])):.3e}')
