"""Item 242 r1 - exploration B: exact structure of the Bessel-sum deficit.

Q1: is the uniform channel sum sum_m ive(|m+a|/n, x) exactly n, or does it carry
    a computable non-zero tail f(x)?  What is int_0^inf f?
Q2: the per-ray deficit: sum_k ive(mu_k,x) - (n - ive(0,x)) ~ c/x.  What is c?
Q3: the sigma=0, tau=(1+-d) family: root structure near mu=0 and the value of C.
Q4: the pair-split structure: separation of the two certified roots straddling
    each uniform lattice point, as a function of mu.

Run: python -I explore242_b.py
"""
import numpy as np
from scipy.special import ive, gamma as Gamma
from scipy.optimize import brentq
from mpmath import mp, mpf, besseli, nsum, exp as mexp

mp.dps = 90
np.seterr(all='ignore')
ELL = np.pi


def Pm(mu, ell=ELL):
    mu = float(mu)
    c = np.cos(mu * ell)
    s = ell if abs(mu) < 1e-14 else np.sin(mu * ell) / mu
    return np.array([[c, s], [-mu * mu * s, c]])


def Jm(tau, sigma):
    return np.array([[tau, 0.0], [sigma / tau, 1.0 / tau]])


def M_of(mu, taus, sigmas, ell=ELL):
    M = np.eye(2)
    for j in range(len(taus)):
        M = Pm(mu, ell) @ Jm(taus[j], sigmas[j]) @ M
    return M


def trM(mu, taus, sigmas, ell=ELL):
    return float(np.real(np.trace(M_of(mu, taus, sigmas, ell))))


def trM_batch(mu, taus, sigmas, ell=ELL):
    mu = np.asarray(mu, dtype=float)
    c = np.cos(mu * ell)
    s = np.where(np.abs(mu) < 1e-13, ell, np.sin(mu * ell) / np.where(mu == 0, 1.0, mu))
    P = np.empty((mu.shape[0], 2, 2))
    P[:, 0, 0] = c
    P[:, 0, 1] = s
    P[:, 0, 1] = s
    P[:, 1, 0] = -mu * mu * s
    P[:, 1, 1] = c
    M = np.broadcast_to(np.eye(2), (mu.shape[0], 2, 2)).copy()
    for j in range(len(taus)):
        M = np.matmul(P, np.matmul(Jm(taus[j], sigmas[j]), M))
    return M[:, 0, 0].real + M[:, 1, 1].real


def scan_roots(taus, sigmas, R, spacing, ell=ELL):
    grid = np.arange(-R, R + spacing, spacing)
    vals = trM_batch(grid, taus, sigmas, ell) - 2.0
    idx = np.where(np.sign(vals[:-1]) * np.sign(vals[1:]) < 0)[0]
    out = []
    for i in idx:
        out.append(brentq(lambda x: trM(x, taus, sigmas, ell) - 2.0,
                          grid[i], grid[i + 1], xtol=1e-13, rtol=8.9e-16))
    return np.array(sorted(out))


def C_bessel(nus, n, X):
    """(1/2) int_0^X dx [ sum_k ive(nu_k,x) - n ]."""
    from scipy.integrate import quad
    nus = np.asarray(nus, dtype=float)

    def f(x):
        return 0.5 * (float(np.sum(ive(nus, x))) - n)
    pts = [p for p in (0.1, 0.25, 0.5, 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024) if p < X]
    edges = [0.0] + pts + [X]
    return float(sum(quad(f, lo, hi, limit=800)[0] for lo, hi in zip(edges[:-1], edges[1:])))


print('=' * 78)
print('B1  uniform channel tail f(x) = sum_m ive(|m|/n,x) - n   (mpmath, 40 digits)')
print('=' * 78)
for n in [1, 2, 3]:
    for x in [mpf(1), mpf(5), mpf(20), mpf(100)]:
        s = nsum(lambda m: mexp(-x) * besseli(abs(mpf(m)) / n, x), [-mp.inf, mp.inf])
        print(f'  n={n} x={x}: sum={mp.nstr(s,20)}  sum-n={mp.nstr(s-n,6)}')
    print()

print('=' * 78)
print('B2  per-ray deficit coefficient c in  sum_k ive(mu_k,x) = n - ive(0,x) + c/x')
print('=' * 78)
sets = [('G1', [1.1, 0.9, 1.1, 0.9], [0.1, -0.1, 0.1, -0.1]),
        ('G2', [1.1, 0.9], [0.1, -0.1]),
        ('G3', [0.9, 1.1], [-0.2, 0.1])]
for (tag, taus, sigmas) in sets:
    nn = len(taus) / 2.0
    p = scan_roots(taus, sigmas, 1400.0, 0.001)
    p = p[p > 1e-9]
    for x in [200.0, 400.0, 800.0]:
        s = float(np.sum(ive(p, x)))
        resid = (s - (nn - float(ive(0.0, x)))) * x
        print(f'  {tag} n={nn:.0f} x={x:6.0f}: (sum-(n-ive0))*x = {resid:+.6e}')
    print()

print('=' * 78)
print('B3  sigma=0, tau=(1+-d): roots near 0 and C(d)')
print('=' * 78)
for d in [0.4, 0.2, 0.1, 0.05, 0.02]:
    taus, sigmas = [1 + d, 1 - d], [0.0, 0.0]
    r = scan_roots(taus, sigmas, 30.0, 0.0005)
    pos = np.sort(r[r > 1e-9])
    tr0 = trM(0.0, taus, sigmas)
    print(f'  d={d:.3f}: trM(0)={tr0:.8f}  mu_min={pos[0]:.6f}  #pos(R=30)={len(pos)} '
          f'  first 6 roots={np.round(pos[:6],5).tolist()}')
print()

print('=' * 78)
print('B4  pair-split separations for G1 (n=2), straddling m/2')
print('=' * 78)
taus, sigmas = [1.1, 0.9, 1.1, 0.9], [0.1, -0.1, 0.1, -0.1]
p = np.sort(scan_roots(taus, sigmas, 200.0, 0.0002)[lambda m: m > 1e-9])
lat = np.arange(1, 401) / 2.0
rows = []
for L in lat:
    near = p[np.abs(p - L) < 0.3]
    if len(near) == 2:
        rows.append((L, near[0], near[1], near[1] - near[0]))
rows = np.array(rows)
print('   lattice  root-    root+    sep        sep*sqrt(mu)   sep*mu')
for i in range(0, min(len(rows), 40), 2):
    L, a, b, s = rows[i]
    print(f'  {L:7.2f}  {a:8.5f} {b:8.5f}  {s:.6f}   {s*np.sqrt(L):.6f}   {s*L:.6f}')
print('  ...')
for i in range(len(rows) - 8, len(rows)):
    L, a, b, s = rows[i]
    print(f'  {L:7.2f}  {a:8.5f} {b:8.5f}  {s:.6f}   {s*np.sqrt(L):.6f}   {s*L:.6f}')
print()
half = rows[np.abs(rows[:, 0] * 2 - np.round(rows[:, 0] * 2)) < 1e-9]
print('  integer lattice points : n=%d  mean sep=%.6f' % (len(half), half[:, 3].mean()))
odd = rows[~np.isin(np.round(rows[:, 0] * 2).astype(int) % 2, [0])]
print('  half-integer lattice   : n=%d  mean sep=%.6f' % (len(odd), odd[:, 3].mean()))