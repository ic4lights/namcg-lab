"""Dichotomy test: does the naive per-ray Bessel-sum integral converge?

Prediction from the tail diagnosis: the integral
    C(X) = (1/2) int_0^X dx [ sum_{mu_k>0} ive(mu_k,x) - n ]
converges iff the certified root set contains a SUB-UNIT channel (a root
mu_1 < 1); otherwise it diverges like -sqrt(X)/sqrt(2 pi), the deficit being
the missing e^{-x} I_0(x) zero-channel trace of the uniform cone.

Test at n=1 (uniform answer C(1,0)=0, plane identity sum_m ive(|m|,x)=1) with
data that do and do not carry a sub-unit root.
"""
import numpy as np
from scipy.special import ive
from scipy.optimize import brentq
from scipy.integrate import quad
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

def scan_roots(taus, sigmas, xlo, xhi, spacing):
    grid = np.arange(xlo, xhi+spacing, spacing)
    vals = trM_grid(grid, taus, sigmas) - 2.0
    idx = np.where(np.sign(vals[:-1])*np.sign(vals[1:]) < 0)[0]
    return np.array(sorted(brentq(lambda x: float(trM_grid([x],taus,sigmas)[0]-2.0),
                   grid[i], grid[i+1], xtol=1e-14, rtol=8.9e-16) for i in idx))

def C_of(pos, n, X):
    def f(x):
        return 0.5*(np.sum(ive(pos, x)) - n)
    pts = [p for p in [0.1,0.25,0.5,1,2,4,8,16,32,64,128,256,512] if p < X]
    edges = [0.0]+pts+[X]
    return sum(quad(f, lo, hi, limit=400)[0] for lo, hi in zip(edges[:-1], edges[1:]))

cases = [
    ('sub-unit root present  tau=(1.05,0.95) sig=(0.0,0.2)', [1.05,0.95], [0.0,0.2]),
    ('sub-unit root present  tau=(1.2,0.8)  sig=(0.3,-0.3)', [1.2,0.8],  [0.3,-0.3]),
    ('no sub-unit root       tau=(1.1,0.9)  sig=(0.1,-0.1)', [1.1,0.9],  [0.1,-0.1]),
    ('no sub-unit root       tau=(0.9,1.1)  sig=(-0.2,0.1)', [0.9,1.1],  [-0.2,0.1]),
]
print(f'{"case":58} {"mu_min":>9} {"C(50)":>12} {"C(150)":>12} {"C(400)":>12} {"-sqrt(X/2pi)@400":>16}')
for (lab, taus, sigmas) in cases:
    r = scan_roots(taus, sigmas, -400, 400, 0.0005)
    pos = np.sort(r[r > 1e-10])
    c50, c150, c400 = C_of(pos, 1, 50.0), C_of(pos, 1, 150.0), C_of(pos, 1, 400.0)
    print(f'{lab:58} {pos[0]:9.5f} {c50:12.6f} {c150:12.6f} {c400:12.6f} {-np.sqrt(400/(2*np.pi)):16.6f}')

print()
print('uniform n=1 control (exact plane identity, C must be 0):')
ms = np.arange(-2000, 2001)
nus = np.abs(ms).astype(float)
def fu(x): return 0.5*(np.sum(ive(nus, x)) - 1.0)
pts = [0.1,0.25,0.5,1,2,4,8,16,32,64,128,256]
tot = sum(quad(fu, lo, hi, limit=400)[0] for lo, hi in zip([0.0]+pts, pts+[400.0]))
print(f'  C_unif(1,0; X=400) = {tot:.3e}   (expected 0)')
