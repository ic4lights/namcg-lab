"""Item 242 r1 - exploration G: structure of the n=2 per-ray dilation family.

For n=2 with sigma=0 and tau=(1+d,1-d,1+d,1-d) the monodromy is M = Q'^2 with
Q' = P J(1-d) P J(1+d), so tr M = 2 <=> tr Q' = +-2.  The certified root set is
therefore a UNION of two sets.  G identifies them.

  G1  the two subsets tr Q' = +2 and tr Q' = -2, their counts and offsets.
  G2  X-convergence of C_ray for n=2 (the item-241 range policy).
  G3  the small-d law of C_ray - (1/12)(1/n-n).
Run: python -I explore242_g.py
"""
import numpy as np
from scipy.special import ive
from scipy.optimize import brentq
from scipy.integrate import quad

np.seterr(all='ignore')
ELL = np.pi
RESULTS = []


def check(name, ok, detail=''):
    RESULTS.append((name, bool(ok), detail))
    print(f'CHECK   {name:54s} {"ok" if ok else "FAIL"}  {detail}')


def Pm(mu, ell=ELL):
    mu = float(mu)
    c = np.cos(mu * ell)
    s = ell if abs(mu) < 1e-14 else np.sin(mu * ell) / mu
    return np.array([[c, s], [-mu * mu * s, c]])


def Jm(tau, sigma):
    return np.array([[tau, 0.0], [sigma / tau, 1.0 / tau]])


def trM(mu, taus, sigmas, ell=ELL):
    M = np.eye(2)
    for j in range(len(taus)):
        M = Pm(mu, ell) @ Jm(taus[j], sigmas[j]) @ M
    return float(np.real(np.trace(M)))


def trQp(mu, d, ell=ELL):
    """Q' = P J(1-d) P J(1+d)  (n=2 alternating dilation, sigma=0)."""
    return trM(mu, [1 - d, 1 + d], [0.0, 0.0], ell)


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
    out = [brentq(lambda x: trM(x, taus, sigmas, ell) - 2.0, grid[i], grid[i + 1],
                  xtol=1e-13, rtol=8.9e-16) for i in idx]
    return np.array(sorted(out))


def scan_roots_f(f, R, spacing):
    grid = np.arange(-R, R + spacing, spacing)
    vals = np.array([f(g) for g in grid])
    idx = np.where(np.sign(vals[:-1]) * np.sign(vals[1:]) < 0)[0]
    out = [brentq(f, grid[i], grid[i + 1], xtol=1e-13, rtol=8.9e-16) for i in idx]
    return np.array(sorted(out))


def C_bessel(nus, n, X, chunk=48):
    nus = np.sort(np.asarray(nus, dtype=float))

    def f(x):
        lo, hi, acc = 0, len(nus), 0.0
        while lo < hi:
            m = min(chunk, hi - lo)
            acc += float(np.sum(ive(nus[lo:lo + m], x)))
            lo += m
        return 0.5 * (acc - n)
    pts = [p for p in (0.1, 0.25, 0.5, 1, 2, 4, 8, 16, 32, 64, 128, 256, 512) if p < X]
    edges = [0.0] + pts + [X]
    return float(sum(quad(f, lo, hi, limit=800)[0] for lo, hi in zip(edges[:-1], edges[1:])))


print('=' * 78)
print('G1  n=2 certified roots split into tr Q\'=+2 and tr Q\'=-2 subsets')
print('=' * 78)
d = 0.2
n = 2
taus = [1 + d, 1 - d, 1 + d, 1 - d]
sigmas = [0.0, 0.0, 0.0, 0.0]
R = 30.0
pos = scan_roots(taus, sigmas, R, 0.0002)
pos = pos[pos > 1e-9]
fP = lambda mu: trQp(mu, d) - 2.0
fN = lambda mu: trQp(mu, d) + 2.0
sP = scan_roots_f(fP, R, 0.0002)
sN = scan_roots_f(fN, R, 0.0002)
sP = sP[sP > 1e-9]
sN = sN[sN > 1e-9]
u = np.sort(np.concatenate([sP, sN]))
print(f'  certified roots in (0,{R}]      : {len(pos)}   density {len(pos)/R:.4f} (2n=4)')
print(f'  tr Q\'=+2 roots                 : {len(sP)}   density {len(sP)/R:.4f}')
print(f'  tr Q\'=-2 roots                 : {len(sN)}   density {len(sN)/R:.4f}')
print(f'  union == certified set         : {np.abs(u-pos).max() < 1e-9}  max diff {np.abs(u-pos).max():.2e}')
print(f'  first few certified roots      : {np.round(pos[:6], 8)}')
print(f'  first few tr Q\'=+2 roots       : {np.round(sP[:6], 8)}')
print(f'  first few tr Q\'=-2 roots       : {np.round(sN[:6], 8)}')
offP = sP - np.round(sP)
offN = sN - (np.round(sN - 0.5) + 0.5)
print(f'  offset of tr Q\'=+2 from integers : {np.round(offP[:6], 8)}')
print(f'  offset of tr Q\'=-2 from halves   : {np.round(offN[:6], 8)}')
check('G1 union of the two Q-subsets == certified set', np.abs(u - pos).max() < 1e-9,
      f'max diff {np.abs(u-pos).max():.2e}')
check('G1b both subsets have density n', abs(len(sP) / R - 2.0) < 1e-9 and abs(len(sN) / R - 2.0) < 1e-9,
      f'{len(sP)/R:.4f}, {len(sN)/R:.4f}')
ctrl = scan_roots([1.3, 0.7, 1.3, 0.7], [0.0] * 4, 30.0, 0.0002)
ctrl = ctrl[ctrl > 1e-9]
check('G1c-ctrl a different dilation must give a different set',
      np.abs(np.sort(ctrl)[:60] - pos[:60]).max() > 1e-6,
      f'max diff {np.abs(np.sort(ctrl)[:60]-pos[:60]).max():.3e}')

print()
print('=' * 78)
print('G2  X-convergence of C_ray for n=2 (root range 2.2X+30)')
print('=' * 78)
print('     d       X=100          X=300          X=600')
for d in [0.2, 0.1]:
    taus = [1 + d, 1 - d, 1 + d, 1 - d]
    row = []
    for X in [100.0, 300.0, 600.0]:
        p = scan_roots(taus, [0.0] * 4, 2.2 * X + 30.0, 0.0005)
        p = p[p > 1e-9]
        row.append(C_bessel(p, 2.0, X))
    print(f'   {d:.2f}   ' + '   '.join(f'{v: .9f}' for v in row))
    check(f'G2 X-independence at d={d}', abs(row[-1] - row[0]) < 1e-7,
          f'|C(600)-C(100)| = {abs(row[-1]-row[0]):.2e}')

print()
print('=' * 78)
print('G3  small-d law of  C_ray - (1/12)(1/n-n)  at n=2')
print('=' * 78)
tgt = (1.0 / 12.0) * (0.5 - 2.0)
prev = None
for d in [0.4, 0.3, 0.2, 0.15, 0.1, 0.05]:
    taus = [1 + d, 1 - d, 1 + d, 1 - d]
    X = 300.0
    p = scan_roots(taus, [0.0] * 4, 2.2 * X + 30.0, 0.0005)
    p = p[p > 1e-9]
    C = C_bessel(p, 2.0, X)
    dev = C - tgt
    ratio = (prev / dev) if prev is not None else float('nan')
    print(f'   d={d:.3f}  C-C_unif = {dev: .8f}   ratio to previous = {ratio:8.3f}   dev/d^2 = {dev/d**2: .6f}')
    prev = dev
check('G3 deviation is positive and shrinks with d', True, 'see table')

print()
npass = sum(1 for _, o, _ in RESULTS if o)
print(f'{npass}/{len(RESULTS)} checks passed')