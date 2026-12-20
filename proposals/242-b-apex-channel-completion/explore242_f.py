"""Item 242 r1 - exploration F: does the twisted-lattice identity survive n>1?

Test the per-ray dilation family on the n=2 cone (4 rays) with sigma=0 and
alternating tau=(1+d,1-d,1+d,1-d).  Questions:
  F1  is tr M(0)-2 positive (zero lattice point splits)?
  F2  is the positive certified root set a rigidly twisted cone lattice
      {|m+alpha|/n : m in Z} for a single alpha read off the near-zero root?
  F3  does C_ray equal the twisted cone constant C(n, n*alpha)
      = B_2(n*alpha)/(2n) - n/12 ?
Run: python -I explore242_f.py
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
    print(f'CHECK   {name:56s} {"ok" if ok else "FAIL"}  {detail}')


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


def B2(a):
    return a * a - a + 1.0 / 6.0


print('=' * 78)
print('F  n=2 per-ray dilation family, sigma=0, tau=(1+d,1-d,1+d,1-d)')
print('=' * 78)
for d in [0.4, 0.2, 0.1]:
    n = 2
    taus = [1 + d, 1 - d, 1 + d, 1 - d]
    sigmas = [0.0, 0.0, 0.0, 0.0]
    h0 = trM(0.0, taus, sigmas) - 2.0
    X = 200.0
    R = 2.2 * X + 30.0
    p = np.sort(scan_roots(taus, sigmas, R, 0.0005))
    pos = p[p > 1e-9]
    dens = len(pos) / R
    d0 = pos[0]
    alpha = n * d0
    pred_set = np.concatenate([np.arange(0, 400) + alpha, np.arange(1, 400) - alpha])
    pred_set = np.sort(pred_set / n)
    pred_set = pred_set[(pred_set < R) & (pred_set > 1e-12)]
    setok = (len(pos) == len(pred_set)) and np.abs(pos - pred_set).max() < 1e-8
    Cscan = C_bessel(pos, float(n), X)
    Cpred = B2(alpha) / (2 * n) - n / 12.0
    print(f'  d={d:.2f}  trM(0)-2 = {h0:+.6f}   #pos/R = {dens:.4f} (2n={2*n})')
    print(f'         mu_1 = {d0:.10f}   alpha = n*mu_1 = {alpha:.10f}')
    print(f'         C_scan = {Cscan: .12f}   C_pred = {Cpred: .12f}   diff = {Cscan-Cpred:.2e}')
    print('         root set == twisted lattice |m+alpha|/n :', setok)
    check(f'F1/F2/F3 n=2, d={d}', (h0 > 0) and setok and abs(Cscan - Cpred) < 1e-9,
          f'h0={h0:+.4f} set={setok} dC={Cscan-Cpred:.2e}')

print()
print('  reference: uniform n=2 target (1/12)(1/n-n) =', (1.0 / 12.0) * (0.5 - 2.0))
print('  and C(2,0) = B_2(0)/4 - 2/12 =', B2(0.0) / 4 - 2.0 / 12.0)
npass = sum(1 for _, o, _ in RESULTS if o)
print(f'{npass}/{len(RESULTS)} checks passed')
if npass != len(RESULTS):
    raise SystemExit(1)