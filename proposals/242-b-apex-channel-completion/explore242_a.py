"""Item 242 r1 - exploration A: per-ray root density and the Bessel-sum deficit.

Question 1: what is the certified root DENSITY of tr M(mu)=2 for generic per-ray
data, counted over positive mu with multiplicity d=1, versus the uniform lattice?
Question 2: what exactly does sum_k ive(mu_k,x) converge to, and how fast?
Question 3: is the item-241 deficit identity (positive-root sum = uniform sum minus
its mu=0 term) an asymptotic statement with a computable error?

Run: python -I explore242_a.py
"""
import numpy as np
from scipy.special import ive, i0e, i1e
from scipy.optimize import brentq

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


def ker_dim(mu, taus, sigmas, ell=ELL):
    return 2 if np.linalg.norm(M_of(mu, taus, sigmas, ell) - np.eye(2)) < 1e-7 else 1


print('=' * 78)
print('A1  root counting: N_pos(R) = # certified roots in (0,R] with d=1, vs n*R and 2n*R')
print('=' * 78)
sets = [('G1', [1.1, 0.9, 1.1, 0.9], [0.1, -0.1, 0.1, -0.1]),
        ('G2', [1.1, 0.9], [0.1, -0.1]),
        ('G3', [0.9, 1.1], [-0.2, 0.1]),
        ('S1', [1.05, 0.95], [0.0, 0.2]),
        ('U2', [1.0, 1.0, 1.0, 1.0], [0.0, 0.0, 0.0, 0.0])]
for (tag, taus, sigmas) in sets:
    nn = len(taus) / 2.0
    for R in [10.0, 40.0, 160.0]:
        r = scan_roots(taus, sigmas, R, 0.002)
        pos = r[r > 1e-9]
        neg = r[r < -1e-9]
        dk = np.array([ker_dim(x, taus, sigmas) for x in pos]) if len(pos) else np.array([])
        print(f'  {tag} n={nn:.0f} R={R:6.1f}: #pos={len(pos):5d} #neg={len(neg):5d} '
              f'sum_d={dk.sum():7.0f}  n*R={nn*R:7.1f} 2n*R={2*nn*R:7.1f} '
              f'#pos/(nR)={len(pos)/(nn*R):.4f}')
    print()

print('=' * 78)
print('A2  deficit: sum_k ive(mu_k,x) - (n - ive(0,x)) at several x, generic sets')
print('=' * 78)
for (tag, taus, sigmas) in sets[:3]:
    nn = len(taus) / 2.0
    p = scan_roots(taus, sigmas, 1400.0, 0.002)
    p = p[p > 1e-9]
    for x in [50.0, 100.0, 200.0, 400.0]:
        s = float(np.sum(ive(p, x)))
        tgt = nn - float(ive(0.0, x))
        print(f'  {tag} x={x:6.1f}: sum={s:.8f}  n-ive0={tgt:.8f}  diff={s-tgt:+.3e}')
    print()

print('=' * 78)
print('A3  local root structure near the uniform lattice (n=2 data G1)')
print('=' * 78)
tag, taus, sigmas = sets[0]
r = scan_roots(taus, sigmas, 12.0, 0.0005)
pos = np.sort(r[r > 1e-9])
lat = np.arange(1, 25) / 2.0
print('   mu        nearest lattice m/2   |mu - lat|   separation to next root')
for i in range(min(24, len(pos))):
    j = int(np.argmin(np.abs(lat - pos[i])))
    sep = pos[i + 1] - pos[i] if i + 1 < len(pos) else float('nan')
    print(f'  {pos[i]:9.5f}   {lat[j]:9.5f}        {abs(pos[i]-lat[j]):9.5f}   {sep:9.5f}')
print()
gaps = np.diff(pos)
print('  gap statistics: min=%.5f  median=%.5f  max=%.5f' % (gaps.min(), np.median(gaps), gaps.max()))
print('  1/sqrt(mu) at the first 12 roots:', np.round(1.0 / np.sqrt(pos[:12]), 5).tolist())
print('  gaps  at the first 12 roots     :', np.round(gaps[:12], 5).tolist())