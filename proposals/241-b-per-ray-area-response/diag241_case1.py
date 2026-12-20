"""Does the sub-unit-root case converge, or diverge with a small coefficient?

Case 1: n=1, tau=(1.05,0.95), sigma=(0.0,0.2), smallest root mu_min=0.16978.
Track C(X) for X up to 6400 and compare against the candidate asymptotics
  (a) finite limit, (b) -c sqrt(X), (c) -c log X.
Also track the integrand tail 0.5*(sum - 1) at large x against ive(0,x).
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

taus, sigmas = [1.05, 0.95], [0.0, 0.2]
r = scan_roots(taus, sigmas, -600, 600, 0.0002)
pos = np.sort(r[r > 1e-10])
print(f'roots in [-600,600]: {len(r)}, positive: {len(pos)}, mu_min={pos[0]:.6f}')
print(f'first 8 positive roots: {np.round(pos[:8],6)}')

def C_of(X):
    def f(x): return 0.5*(np.sum(ive(pos, x)) - 1.0)
    pts = [p for p in [0.1,0.25,0.5,1,2,4,8,16,32,64,128,256,512,1024,2048] if p < X]
    edges = [0.0]+pts+[X]
    return sum(quad(f, lo, hi, limit=600)[0] for lo, hi in zip(edges[:-1], edges[1:]))

print()
print(f'{"X":>7} {"C(X)":>13} {"C-prev":>11} {"dSqrt":>10} {"dlog":>10} {"tail 0.5(sum-1)":>16} {"-0.5*ive(0,x)":>14}')
prevX, prevC = None, None
for X in [50.0, 150.0, 400.0, 1000.0, 2500.0, 6400.0]:
    c = C_of(X)
    if prevC is None:
        print(f'{X:7.0f} {c:13.7f}')
    else:
        dC = c - prevC
        dS = np.sqrt(X) - np.sqrt(prevX)
        dL = np.log(X) - np.log(prevX)
        print(f'{X:7.0f} {c:13.7f}   dC={dC: .6f}   dC/dSqrtX={dC/dS: .6f}   dC/dlogX={dC/dL: .6f}')
    prevX, prevC = X, c

print()
for x in [400.0, 1600.0, 6400.0]:
    s = np.sum(ive(pos, x))
    print(f'x={x:7.0f}  sum={s:.10f}  0.5*(sum-1)={0.5*(s-1): .3e}  -0.5*ive(0,x)={-0.5*ive(0.0,x): .3e}  ratio={0.5*(s-1)/(-0.5*ive(0.0,x)):.5f}')
