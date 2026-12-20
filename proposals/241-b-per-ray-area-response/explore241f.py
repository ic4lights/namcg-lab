"""Exploratory part 6 (vectorized): uniform counting fix, convergence, n=2 samples, continuity.
trM evaluated over grids by batched 2x2 matrix products."""
import numpy as np
from scipy.special import ive
from scipy.integrate import quad
from scipy.optimize import brentq

np.seterr(all='ignore')


def Pm_batch(mu, ell=np.pi):
    """(G,) -> (G,2,2) arc transfer matrices."""
    mu = np.asarray(mu, dtype=float)
    c = np.cos(mu * ell)
    s = np.where(np.abs(mu) < 1e-13, ell, np.sin(mu * ell) / np.where(mu == 0, 1.0, mu))
    G = np.empty((mu.shape[0], 2, 2))
    G[:, 0, 0] = c
    G[:, 0, 1] = s
    G[:, 1, 0] = -mu * mu * s
    G[:, 1, 1] = c
    return G


def Jm(tau, sigma):
    return np.array([[tau, 0.0], [sigma / tau, 1.0 / tau]])


def trM_grid(mu, taus, sigmas, ell=np.pi):
    """trace of M = (P J_{2n-1}) ... (P J_0) over a grid of mu."""
    mu = np.asarray(mu, dtype=float)
    P = Pm_batch(mu, ell)
    M = np.broadcast_to(np.eye(2), (mu.shape[0], 2, 2)).copy()
    for j in range(len(taus)):
        M = M @ Jm(taus[j], sigmas[j])
        M = np.matmul(P, M)
    return M[:, 0, 0].real + M[:, 1, 1].real


def mult_at_root(mu, taus, sigmas, ell=np.pi):
    mu = float(mu)
    P = Pm_batch([mu], ell)[0]
    M = np.eye(2)
    for j in range(len(taus)):
        M = Jm(taus[j], sigmas[j]) @ M
        M = P @ M
    return 2 - np.linalg.matrix_rank(M - np.eye(2), tol=1e-8)


def scan_roots(taus, sigmas, xlo, xhi, spacing, ell=np.pi):
    grid = np.arange(xlo, xhi + spacing, spacing)
    vals = trM_grid(grid, taus, sigmas, ell) - 2.0
    out = []
    sgn = np.sign(vals)
    idx = np.where(sgn[:-1] * sgn[1:] < 0)[0]
    for i in idx:
        out.append(brentq(lambda x: float(trM_grid([x], taus, sigmas, ell)[0] - 2.0),
                          grid[i], grid[i + 1], xtol=1e-14, rtol=8.9e-16))
    return np.array(sorted(out))


def bessel_sum(nus, mults, n, X):
    nus = np.asarray(nus, dtype=float)
    mults = np.asarray(mults, dtype=float)

    def f(x):
        return 0.5 * (np.sum(mults * ive(nus, x)) - n)

    pts = [0.25, 0.5, 1, 2, 4, 8, 16, 32, 64, 128]
    edges = [0.0] + [p for p in pts if p < X] + [X]
    tot = 0.0
    for lo, hi in zip(edges[:-1], edges[1:]):
        v, _ = quad(f, lo, hi, limit=800)
        tot += v
    return tot


print('=== integrand tail, correct ive (expect sum -> n) ===')
n = 2
ms = np.arange(-1200, 1201)
nus = np.abs(ms) / n
for x in [5.0, 20.0, 60.0, 150.0, 400.0, 1000.0]:
    s = np.sum(ive(nus, x))
    print(f'  uniform n=2: x={x:7.1f}  sum_m ive(|m|/2,x) = {s: .8f}   (n=2)')

print()
print('=== uniform reduction, counting sum_{m in Z} mult 1 ===')
for nn, kmax in [(1.0, 1200), (2.0, 1200), (0.5, 1200), (3.0, 1200)]:
    ms = np.arange(-kmax, kmax + 1)
    nus = np.abs(ms) / nn
    mults = np.ones(len(ms))
    Cs = [bessel_sum(nus, mults, nn, X) for X in [80.0, 150.0, 300.0]]
    pred = (1 / 12) * (1 / nn - nn)
    print(f'  n={nn}: C(80)={Cs[0]: .10f}  C(150)={Cs[1]: .10f}  C(300)={Cs[2]: .10f}  pred={pred: .10f}')

print()
print('=== n=2 non-uniform samples: plain scan (sigma != 0) ===')
samples = [
    (1.1, 0.9, 0.1, -0.1),
    (1.05, 0.95, 0.0, 0.2),
    (0.9, 1.1, -0.2, 0.1),
    (1.2, 0.8, 0.3, -0.3),
]
for (t0, t1, s0, s1) in samples:
    taus = [t0, t1, t0, t1]
    sigmas = [s0, s1, s0, s1]
    r = scan_roots(taus, sigmas, -300.0, 300.0, 0.001)
    pos = r[r > 1e-10]
    mults = np.array([mult_at_root(x, taus, sigmas) for x in pos])
    C150 = bessel_sum(np.abs(pos), mults, 2, 150.0)
    C300 = bessel_sum(np.abs(pos), mults, 2, 300.0)
    res = np.max(np.abs(trM_grid(r, taus, sigmas) - 2.0))
    dens = len(r) / 600.0
    print(f'  tau=({t0},{t1}) sig=({s0},{s1}): {len(r)} roots (density {dens: .3f}), '
          f'pos {len(pos)}, all mult1 {np.all(mults == 1)}, residual {res: .1e}')
    print(f'     C(150)={C150: .8f}  C(300)={C300: .8f}   (uniform -0.125)')

print()
print('=== continuity to uniform: tau=(1+e,1-e), sig=(0.1,-0.1) fixed ===')
for eps in [0.2, 0.1, 0.05, 0.02]:
    taus = [1 + eps, 1 - eps, 1 + eps, 1 - eps]
    sigmas = [0.1, -0.1, 0.1, -0.1]
    r = scan_roots(taus, sigmas, -300.0, 300.0, 0.001)
    pos = r[r > 1e-10]
    mults = np.array([mult_at_root(x, taus, sigmas) for x in pos])
    C150 = bessel_sum(np.abs(pos), mults, 2, 150.0)
    print(f'  eps={eps}: {len(r)} roots (density {len(r)/600.0: .3f}), C={C150: .10f}  '
          f'(uniform -0.125, diff {C150 + 0.125: .2e})')

print()
print('=== tau-only (sigma=0) small-eps: lattice-guided local scan ===')
for eps in [0.05, 0.02, 0.01]:
    taus = [1 + eps, 1 - eps, 1 + eps, 1 - eps]
    sigmas = [0.0, 0.0, 0.0, 0.0]
    # local windows of half-width 0.45/n around each lattice point m/n, m=0..300
    out = []
    for m in range(-300, 301):
        lo = m / 2.0 - 0.225
        hi = m / 2.0 + 0.225
        grid = np.arange(lo, hi + 1e-12, 0.0005)
        vals = trM_grid(grid, taus, sigmas) - 2.0
        sgn = np.sign(vals)
        idx = np.where(sgn[:-1] * sgn[1:] < 0)[0]
        for i in idx:
            out.append(brentq(lambda x: float(trM_grid([x], taus, sigmas)[0] - 2.0),
                              grid[i], grid[i + 1], xtol=1e-14, rtol=8.9e-16))
    r = np.array(sorted(out))
    pos = r[r > 1e-10]
    mults = np.array([mult_at_root(x, taus, sigmas) for x in pos])
    C150 = bessel_sum(np.abs(pos), mults, 2, 150.0)
    print(f'  eps={eps}: {len(r)} roots (expect ~2402), C={C150: .10f}  '
          f'(uniform -0.125, diff {C150 + 0.125: .2e})')