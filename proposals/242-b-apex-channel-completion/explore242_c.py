"""Item 242 r1 - exploration C: the zero-lattice-point criterion.

Finding under test: the item-241 deficit -ive(0,x) is the ABSENCE of a channel at
the uniform lattice point mu=0.  For the sigma=0, tau=(1+-d) family the lattice
point 0 is SPLIT into the pair {+-delta} with delta = d^2/(2 pi), and the radial
trace ive(delta,x) of that root replaces ive(0,x) - the deficit cancels and C is
finite.  For the three generic sets checked the lattice point 0 has NO certified
root.  Test the criterion that separates the two:

  hypothesis H:  tr M(0) > 2  <=>  a certified root exists in (0, first lattice
                 point) i.e. the zero lattice point is split, and the deficit
                 cancels;   tr M(0) < 2  <=>  no root near 0 and the deficit
                 does not cancel.

Run: python -I explore242_c.py
"""
import numpy as np
from scipy.special import ive
from scipy.optimize import brentq
from scipy.integrate import quad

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


def C_bessel(nus, n, X):
    nus = np.asarray(nus, dtype=float)

    def f(x):
        return 0.5 * (float(np.sum(ive(nus, x))) - n)
    pts = [p for p in (0.1, 0.25, 0.5, 1, 2, 4, 8, 16, 32, 64, 128, 256, 512) if p < X]
    edges = [0.0] + pts + [X]
    return float(sum(quad(f, lo, hi, limit=800)[0] for lo, hi in zip(edges[:-1], edges[1:])))


print('=' * 78)
print('C1  tr M(0) - 2 and the first certified root, over many data sets')
print('=' * 78)
print('  family                            trM(0)      trM(0)-2    mu_1     #roots in (0,mu_1)')
fam = []
for d in [0.6, 0.4, 0.3, 0.2, 0.1, 0.05]:
    fam.append((f'sigma0 d={d}', [1 + d, 1 - d], [0.0, 0.0]))
for t in [1.1, 1.2, 1.3]:
    for s in [0.1, 0.3]:
        fam.append((f'alt tau={t} sig={s}', [t, 2 - t], [s, -s]))
fam.append(('alt 1.1/0.9 s=+-0.1', [1.1, 0.9, 1.1, 0.9], [0.1, -0.1, 0.1, -0.1]))
fam.append(('alt 0.9/1.1 s=-0.2,0.1', [0.9, 1.1], [-0.2, 0.1]))
fam.append(('2ray t=1.05/0.95 s=0,0.2', [1.05, 0.95], [0.0, 0.2]))
for (tag, taus, sigmas) in fam:
    t0 = trM(0.0, taus, sigmas)
    r = scan_roots(taus, sigmas, 6.0, 0.0005)
    pos = np.sort(r[r > 1e-9])
    n1 = len(pos)
    print(f'  {tag:30s} {t0:11.6f}  {t0-2:+10.6f}  {pos[0]:8.5f}   {n1}')

print()
print('=' * 78)
print('C2  sigma=0 family: the splitting delta(d) and the value of C(d)')
print('=' * 78)
print('    d      delta=d^2/(2pi)   mu_min      ratio     C(X=300)    C/d^2      C(X=600)/d^2')
for d in [0.6, 0.4, 0.3, 0.2, 0.1, 0.05]:
    taus, sigmas = [1 + d, 1 - d], [0.0, 0.0]
    r = scan_roots(taus, sigmas, 40.0, 0.00002)
    pos = np.sort(r[r > 1e-9])
    delta = pos[0]
    pred = d * d / (2 * np.pi)
    C3 = C_bessel(pos, 1.0, 300.0)
    C6 = C_bessel(pos, 1.0, 600.0)
    print(f'  {d:.3f}   {pred:.8f}   {delta:.8f}  {delta/pred:.6f}  {C3: .8f}  {C3/d**2: .6f}  {C6/d**2: .6f}')

print()
print('  higher order: delta/(d^2/2pi) - 1 vs d^2')
for d in [0.6, 0.4, 0.3, 0.2, 0.1, 0.05, 0.02]:
    taus, sigmas = [1 + d, 1 - d], [0.0, 0.0]
    r = scan_roots(taus, sigmas, 40.0, 0.00002)
    pos = np.sort(r[r > 1e-9])
    delta = pos[0]
    pred = d * d / (2 * np.pi)
    print(f'    d={d:.3f}  delta/pred-1 = {(delta/pred-1):+.3e}   vs d^2={d*d:.1e}')

print()
print('=' * 78)
print('C3  does the sigma=0 family reduce to the uniform value as d->0?')
print('=' * 78)
for d in [0.2, 0.1, 0.05, 0.02, 0.01]:
    taus, sigmas = [1 + d, 1 - d], [0.0, 0.0]
    r = scan_roots(taus, sigmas, 200.0, 0.0002)
    pos = np.sort(r[r > 1e-9])
    print(f'    d={d:.3f}  C(X=300)={C_bessel(pos,1.0,300.0): .8f}   '
          f'C(X=600)={C_bessel(pos,1.0,600.0): .8f}')
print('    uniform C(1,0) = 0  (target)')

print()
print('=' * 78)
print('C4  generic sets: is the deficit cancelled by a near-zero root?')
print('=' * 78)
for (tag, taus, sigmas) in [('G1', [1.1, 0.9, 1.1, 0.9], [0.1, -0.1, 0.1, -0.1]),
                            ('G2', [1.1, 0.9], [0.1, -0.1]),
                            ('G3', [0.9, 1.1], [-0.2, 0.1])]:
    t0 = trM(0.0, taus, sigmas)
    r = scan_roots(taus, sigmas, 400.0, 0.001)
    pos = np.sort(r[r > 1e-9])
    s200 = float(np.sum(ive(pos, 200.0)))
    s400 = float(np.sum(ive(pos, 400.0)))
    nn = len(taus) / 2.0
    print(f'  {tag}: trM(0)-2 = {t0-2:+.6f}   mu_1={pos[0]:.5f}   '
          f'sum(200)-(n-ive0)={s200-(nn-float(ive(0.,200.))):+.3e}   '
          f'sum(400)-(n-ive0)={s400-(nn-float(ive(0.,400.))):+.3e}')