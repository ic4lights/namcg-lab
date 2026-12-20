"""Item 242 r1 - exploration D: convergence and the finite part.

D1  sigma=0, tau=(1+-d) family with a root range adequate for X up to 800:
    is C(d) finite, and what is lim C(d)?  Test C(d) = -kappa d^2 + O(d^4).
D2  generic sets: the two-term asymptotic
        C(X) = -sqrt(X/(2 pi)) + (c/2) log X + b + o(1),
    fitted on X = 200..800; is b stable?
D3  the discriminant criterion for the splitting of the zero lattice point.
D4  pair separations of the certified roots at large mu (the "~1/sqrt(mu)" claim).

Run: python -I explore242_d.py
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


def trM(mu, taus, sigmas, ell=ELL):
    return float(np.real(np.trace(_M(mu, taus, sigmas, ell))))


def _M(mu, taus, sigmas, ell=ELL):
    M = np.eye(2)
    for j in range(len(taus)):
        M = Pm(mu, ell) @ Jm(taus[j], sigmas[j]) @ M
    return M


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
                          grid[i], grid[i + 1], xtol=1e-12, rtol=8.9e-16))
    return np.array(sorted(out))


def C_bessel(nus, n, X, chunk=64):
    nus = np.asarray(nus, dtype=float)
    order = np.argsort(nus)
    nus = nus[order]

    def f(x):
        lo, hi = 0, len(nus)
        acc = 0.0
        while lo < hi:
            m = min(chunk, hi - lo)
            acc += float(np.sum(ive(nus[lo:lo + m], x)))
            lo += m
        return 0.5 * (acc - n)
    pts = [p for p in (0.1, 0.25, 0.5, 1, 2, 4, 8, 16, 32, 64, 128, 256, 512) if p < X]
    edges = [0.0] + pts + [X]
    return float(sum(quad(f, lo, hi, limit=800)[0] for lo, hi in zip(edges[:-1], edges[1:])))


print('=' * 78)
print('D1  sigma=0 family: C(d) with an adequate root range (R = 2.2X+30)')
print('=' * 78)
print('    d      X=200        X=400        X=600        X=800      C(800)/d^2')
for d in [0.4, 0.3, 0.2, 0.1, 0.05]:
    taus, sigmas = [1 + d, 1 - d], [0.0, 0.0]
    row = []
    for X in [200.0, 400.0, 600.0, 800.0]:
        R = 2.2 * X + 30.0
        p = scan_roots(taus, sigmas, R, 0.0005)
        pos = np.sort(p[p > 1e-9])
        row.append(C_bessel(pos, 1.0, X))
    print(f'  {d:.3f}  ' + '  '.join(f'{v: .8f}' for v in row) +
          f'   {row[-1]/d**2: .6f}')

print()
print('=' * 78)
print('D2  generic sets: C(X) = -sqrt(X/2pi) + (c/2) log X + b')
print('=' * 78)
sets = [('G1', [1.1, 0.9, 1.1, 0.9], [0.1, -0.1, 0.1, -0.1]),
        ('G2', [1.1, 0.9], [0.1, -0.1]),
        ('G3', [0.9, 1.1], [-0.2, 0.1])]
for (tag, taus, sigmas) in sets:
    nn = len(taus) / 2.0
    print(f'  --- {tag} (n={nn:.0f}) ---')
    print('       X      C(X)         C+sqrt(X/2pi)   (C+sq)/logX')
    rows = []
    for X in [200.0, 300.0, 400.0, 600.0, 800.0]:
        R = 2.2 * X + 30.0
        p = scan_roots(taus, sigmas, R, 0.0005)
        pos = np.sort(p[p > 1e-9])
        C = C_bessel(pos, nn, X)
        rows.append((X, C))
        print(f'   {X:7.0f}  {C: .8f}   {C+np.sqrt(X/(2*np.pi)): .8f}')
    # fit b and (c/2) on the last three points
    import numpy.linalg as la
    A = np.array([[1.0, np.log(X)] for (X, C) in rows[-3:]])
    y = np.array([C + np.sqrt(X / (2 * np.pi)) for (X, C) in rows[-3:]])
    sol, res, *_ = la.lstsq(A, y)
    print(f'      fit: b = {sol[0]: .8f}   c/2 = {sol[1]: .8f}   (log X coefficient)')
    print(f'      residual of the 3-point fit: {np.abs(A@sol-y).max():.3e}')

print()
print('=' * 78)
print('D3  discriminant at mu=0: h(mu) = trM(mu)-2+4 sin^2(n pi mu)')
print('=' * 78)
print('  family                    h(0)        h\'(0)      disc=h\'^2+16(n pi)^2 h(0)   roots near 0?')
def hfun(mu, taus, sigmas, n):
    return trM(mu, taus, sigmas) - 2.0 + 4.0 * np.sin(n * np.pi * mu) ** 2
for (tag, taus, sigmas, n) in [('sigma0 d=0.2', [1.2, 0.8], [0.0, 0.0], 1.0),
                               ('sigma0 d=0.4', [1.4, 0.6], [0.0, 0.0], 1.0),
                               ('alt 1.1 sig0.1', [1.1, 0.9], [0.1, -0.1], 1.0),
                               ('alt 1.2 sig0.3', [1.2, 0.8], [0.3, -0.3], 1.0),
                               ('G1', [1.1, 0.9, 1.1, 0.9], [0.1, -0.1, 0.1, -0.1], 2.0),
                               ('G2', [1.1, 0.9], [0.1, -0.1], 1.0)]:
    eps = 1e-5
    h0 = hfun(0.0, taus, sigmas, n)
    hp = (hfun(eps, taus, sigmas, n) - hfun(-eps, taus, sigmas, n)) / (2 * eps)
    disc = hp * hp + 16.0 * (n * np.pi) ** 2 * h0
    r = scan_roots(taus, sigmas, 3.0, 0.0002)
    pos = np.sort(r[r > 1e-9])
    has = 'yes' if pos[0] < 0.5 / n else 'NO'
    print(f'  {tag:18s} {h0:+11.6f} {hp:+11.6f}   {disc:+14.6f}                 {has}')

print()
print('=' * 78)
print('D4  pair separations for G1 at large mu (lattice m/2, n=2)')
print('=' * 78)
taus, sigmas = [1.1, 0.9, 1.1, 0.9], [0.1, -0.1, 0.1, -0.1]
p = np.sort(scan_roots(taus, sigmas, 300.0, 0.0002))
p = p[p > 1e-9]
lat = np.arange(1, 601) / 2.0
rows = []
for L in lat:
    near = p[np.abs(p - L) < 0.35]
    if len(near) == 2:
        rows.append((L, near[1] - near[0], near[0] + near[1] - 2 * L))
rows = np.array(rows)
print('   lattice   sep        sep*sqrt(L)    sep*L      centre offset')
for i in list(range(0, 20, 2)) + list(range(len(rows) - 6, len(rows))):
    L, s, off = rows[i]
    print(f'  {L:7.2f}  {s:.6f}   {s*np.sqrt(L):.6f}   {s*L:.6f}   {off:+.6f}')
print()
print('  mean sep for integer lattice points (L in Z):  %.6f' % rows[np.abs(rows[:,0]-np.round(rows[:,0]))<1e-9,1].mean())
print('  mean sep for half-integer lattice points:      %.6f' % rows[np.abs((rows[:,0]*2)%2-1)<1e-9,1].mean())
print('  ratio (integer/half-integer): %.4f' %
      (rows[np.abs(rows[:,0]-np.round(rows[:,0]))<1e-9,1].mean() /
       rows[np.abs((rows[:,0]*2)%2-1)<1e-9,1].mean()))