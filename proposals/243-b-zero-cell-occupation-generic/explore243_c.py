"""Item 243 r1 - exploration C: does the zero-cell criterion predict the item-241 deficit?

The empirical criterion (appH L2500) says: a certified root occupies the zero cell
(0, 1/(2n)) exactly when tr M(0) > 2, and "it is that root whose radial trace stands
in for the zero angular channel of the uniform cone".  Exploration B produced an exact
counterexample class to the SUFFICIENT direction (uniform sigma=0 data with
tau = e^eta, n >= 2, eta >= arccosh(sec(pi/(2n)))).  This exploration asks whether the
failure has a consequence for the item-241 representation, i.e. whether C_ray is finite
or divergent on data sets on either side of the derived threshold.

C1  the recorded NAMCG scalar datum: root structure at the bottom of the spectrum.
C2  C_ray(X) on four data sets, n=2: uniform tau=1 (NAMCG); uniform tau=e^0.5 (cell
    occupied); uniform tau=e^0.9 (cell EMPTY by the derived threshold); one random
    sigma=0 set with the cell occupied.
C3  root density check on the uniform tau != 1 family (exact root formula vs scan).

Run: python -I explore243_c.py
"""
import numpy as np
from scipy.special import ive
from scipy.integrate import quad

np.seterr(all='ignore')
ELL = np.pi


def P_of(mu, ell=ELL):
    c = np.cos(mu * ell)
    s = np.where(np.abs(mu) < 1e-13, ell, np.sin(mu * ell) / np.where(mu == 0, 1.0, mu))
    P = np.empty(np.shape(mu) + (2, 2))
    P[..., 0, 0] = c
    P[..., 0, 1] = s
    P[..., 1, 0] = -mu * mu * s
    P[..., 1, 1] = c
    return P


def J_of(a, sg):
    return np.array([[a, 0.0], [sg / a, 1.0 / a]])


def trM_batch(mu, taus, sigmas, ell=ELL):
    mu = np.asarray(mu, dtype=float)
    P = P_of(mu, ell)
    M = np.broadcast_to(np.eye(2), (mu.shape[0], 2, 2)).copy()
    for j in range(len(taus)):
        M = np.matmul(P, np.matmul(J_of(taus[j], sigmas[j]), M))
    return M[:, 0, 0].real + M[:, 1, 1].real


def M_batch(mu, taus, sigmas, ell=ELL):
    mu = np.asarray(mu, dtype=float)
    P = P_of(mu, ell)
    M = np.broadcast_to(np.eye(2), (mu.shape[0], 2, 2)).copy()
    for j in range(len(taus)):
        M = np.matmul(P, np.matmul(J_of(taus[j], sigmas[j]), M))
    return M


def refine(taus, sigmas, a, b, ell=ELL):
    fa = float(trM_batch(np.array([a]), taus, sigmas, ell)[0] - 2.0)
    for _ in range(200):
        m = 0.5 * (a + b)
        fm = float(trM_batch(np.array([m]), taus, sigmas, ell)[0] - 2.0)
        if fa * fm <= 0:
            b = m
        else:
            a, fa = m, fm
        if b - a < 1e-15:
            break
    return 0.5 * (a + b)


def scan_roots(taus, sigmas, R, spacing, ell=ELL):
    grid = np.arange(-R, R + spacing, spacing)
    vals = trM_batch(grid, taus, sigmas, ell) - 2.0
    idx = np.where(np.sign(vals[:-1]) * np.sign(vals[1:]) < 0)[0]
    return np.array(sorted(refine(taus, sigmas, grid[i], grid[i + 1], ell) for i in idx))


def mults_at(taus, sigmas, roots, ell=ELL):
    """d_k = dim ker(M(mu_k) - I), computed from the numerical rank of M - I."""
    out = []
    for r in roots:
        Mm = M_batch(np.array([r]), taus, sigmas, ell)[0] - np.eye(2)
        sv = np.linalg.svd(Mm, compute_uv=False)
        out.append(int(np.sum(sv < 1e-9)))
    return np.array(out)


def C_bessel(nus, mults, n, X):
    nus = np.asarray(nus, dtype=float)
    mults = np.asarray(mults, dtype=float)
    order = np.argsort(nus)
    nus, mults = nus[order], mults[order]

    def f(x):
        return 0.5 * (float(np.sum(mults * ive(nus, x))) - n)
    pts = [p for p in (0.05, 0.1, 0.25, 0.5, 1, 2, 4, 8, 16, 32, 64, 128, 256, 512) if p < X]
    edges = [0.0] + pts + [X]
    return float(sum(quad(f, lo, hi, limit=400)[0] for lo, hi in zip(edges[:-1], edges[1:])))


print('=' * 78)
print('C1  the recorded NAMCG scalar datum tau=1, sigma=0: bottom of the spectrum')
print('=' * 78)
for n in (1, 2):
    taus = [1.0] * (2 * n)
    sig = [0.0] * (2 * n)
    M0 = M_batch(np.array([0.0]), taus, sig)[0]
    print(f'  n={n}: tr M(0) = {float(np.trace(M0)):.12f};  M(0) = '
          f'[[{M0[0,0]:.4f}, {M0[0,1]:.6f}], [{M0[1,0]:.4f}, {M0[1,1]:.4f}]]'
          f'  -> a non-trivial shear, so mu=0 is a certified root with d=1')
    # exact uniform-cone root set: mu = m/n, d=1 at m=0 and d=2 at m>=1
    ms = np.arange(0, 40 * n + 1)
    nus = ms / n
    mults = np.where(ms == 0, 1, 2).astype(float)
    p = scan_roots(taus, sig, 40.0, 1e-4)
    pos = p[p > 1e-12]
    print(f'        roots below 1/n from a 1e-4 scan: {int(np.sum(pos < 1.0/n - 1e-9))}; '
          f'the scan returns no positive root at all near 0 (the root is at mu=0): '
          f'{len(pos) == 0 or pos[0] > 1.0/n - 1e-6}')
    for X in (100.0, 200.0):
        print(f'        C_ray(X={X:.0f}) = {C_bessel(nus, mults, float(n), X): .10f}'
              f'   (flat-cone term (1/12)(1/n-n) = {(1/12)*(1/n-n): .10f})')

print()
print('=' * 78)
print('C2  C_ray on data sets either side of the derived zero-cell threshold (n=2)')
print('=' * 78)
eta_thr = np.arccosh(1.0 / np.cos(np.pi / 4))
print(f'  derived threshold for n=2: eta < arccosh(sec(pi/4)) = {eta_thr:.6f}')
sets = [
    ('uniform tau=1 (NAMCG)', [1.0, 1.0, 1.0, 1.0], [0.0, 0.0, 0.0, 0.0], 'lattice'),
    ('uniform tau=e^0.5', [np.exp(0.5)] * 4, [0.0] * 4, 'scan'),
    ('uniform tau=e^0.9', [np.exp(0.9)] * 4, [0.0] * 4, 'scan'),
    ('uniform tau=e^1.5', [np.exp(1.5)] * 4, [0.0] * 4, 'scan'),
    ('random sigma=0', [1.35, 0.72, 1.11, 0.88], [0.0] * 4, 'scan'),
]
for (tag, taus, sig, kind) in sets:
    n = 2
    T = float(np.prod(taus))
    t0 = float(trM_batch(np.array([0.0]), taus, sig)[0])
    if kind == 'lattice':
        ms = np.arange(0, 41)
        nus = ms / n
        mults = np.where(ms == 0, 1, 2).astype(float)
        mu1 = 0.0
    else:
        p = scan_roots(taus, sig, 30.0, 1e-4)
        pos = np.sort(p[p > 1e-12])
        nus = pos
        mults = np.ones(len(pos))
        mu1 = pos[0] if len(pos) else float('nan')
    cell = 1.0 / (2 * n)
    occ = 'OCCUPIED' if (mu1 > 0 and mu1 < cell) else 'EMPTY'
    print(f'  {tag:24s} T={T:9.4f}  trM(0)={t0:12.4f}  mu_1={mu1:.6f}  cell={cell:.4f} {occ}')
    for X in (100.0, 200.0, 400.0):
        R = 2.2 * X + 30.0
        if kind == 'scan':
            p = scan_roots(taus, sig, R, 5e-4)
            pos = np.sort(p[p > 1e-12])
            nus, mults = pos, np.ones(len(pos))
        C = C_bessel(nus, mults, float(n), X)
        pred = -np.sqrt(X / (2 * np.pi))
        print(f'       X={X:6.0f}:  C_ray = {C: .6f}   -sqrt(X/2pi) = {pred: .6f}   '
              f'C - pred = {C - pred: .6f}')

print()
print('=' * 78)
print('C3  exact root formula for uniform sigma=0 data versus the scan (n=2, eta=0.9)')
print('=' * 78)
eta = 0.9
n = 2
ch = np.cosh(eta)
ks = np.arange(0, 2 * n)
vs = np.cos(np.pi * ks / n) / ch
exact = []
for v in vs:
    th = np.arccos(np.clip(v, -1, 1))
    exact.extend([th / np.pi, -th / np.pi])
exact = np.array(sorted(set(np.round(exact, 12))))
exact = np.array([e for e in exact if -6 < e < 6])
p = scan_roots([np.exp(eta)] * 4, [0.0] * 4, 6.0, 1e-5)
print('  exact (|mu|<6):', np.array2string(np.sort(exact), precision=6))
print('  scan   (|mu|<6):', np.array2string(p, precision=6))
print(f'  max |exact - nearest scan| = '
      f'{max(min(abs(x - p)) for x in exact):.2e}')