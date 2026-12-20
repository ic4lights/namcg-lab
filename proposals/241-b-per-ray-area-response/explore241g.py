"""Exploratory part 7: integrand-tail diagnostic for the per-ray Bessel sum."""
import numpy as np
from scipy.special import ive

np.seterr(all='ignore')


def Pm_batch(mu, ell=np.pi):
    mu = np.asarray(mu, dtype=float)
    c = np.cos(mu * ell)
    s = np.where(np.abs(mu) < 1e-13, ell, np.sin(mu * ell) / np.where(mu == 0, 1.0, mu))
    G = np.empty((mu.shape[0], 2, 2))
    G[:, 0, 0] = c
    G[:, 0, 1] = s
    G[:, 0, 1] = s
    G[:, 1, 0] = -mu * mu * s
    G[:, 1, 1] = c
    return G


def Jm(tau, sigma):
    return np.array([[tau, 0.0], [sigma / tau, 1.0 / tau]])


def trM_grid(mu, taus, sigmas, ell=np.pi):
    mu = np.asarray(mu, dtype=float)
    P = Pm_batch(mu, ell)
    M = np.broadcast_to(np.eye(2), (mu.shape[0], 2, 2)).copy()
    for j in range(len(taus)):
        M = M @ Jm(taus[j], sigmas[j])
        M = np.matmul(P, M)
    return M[:, 0, 0].real + M[:, 1, 1].real


def scan_roots(taus, sigmas, xlo, xhi, spacing):
    from scipy.optimize import brentq
    grid = np.arange(xlo, xhi + spacing, spacing)
    vals = trM_grid(grid, taus, sigmas) - 2.0
    idx = np.where(np.sign(vals[:-1]) * np.sign(vals[1:]) < 0)[0]
    out = []
    for i in idx:
        out.append(brentq(lambda x: float(trM_grid([x], taus, sigmas)[0] - 2.0),
                          grid[i], grid[i + 1], xtol=1e-14, rtol=8.9e-16))
    return np.array(sorted(out))


# first sample
taus = [1.1, 0.9, 1.1, 0.9]
sigmas = [0.1, -0.1, 0.1, -0.1]
r = scan_roots(taus, sigmas, -300, 300, 0.001)
pos = np.sort(r[r > 1e-10])
print(f'roots: {len(r)}, positive: {len(pos)}')
print(f'smallest positive roots: {pos[:8]}')
print(f'largest positive roots: {pos[-4:]}')

# uniform n=2 reference lattice
ms = np.arange(-1200, 1201)
nus_u = np.abs(ms) / 2.0

print()
print('x        per-ray sum_{pos} ive(mu,x)      uniform sum_{m in Z} ive(|m|/2,x)')
for x in [0.25, 1, 5, 20, 50, 100, 200, 400, 800, 1600]:
    sp = np.sum(ive(pos, x))
    su = np.sum(ive(nus_u, x))
    print(f'{x:7.1f}   {sp: .10f}                          {su: .10f}')

print()
print('integrand 0.5*(sum - n), n=2:')
for x in [0.25, 1, 5, 20, 50, 100, 200, 400, 800, 1600]:
    sp = np.sum(ive(pos, x))
    su = np.sum(ive(nus_u, x))
    print(f'{x:7.1f}   per-ray {0.5*(sp-2): .10f}   uniform {0.5*(su-2): .10f}')