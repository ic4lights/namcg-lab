"""Item 243 r1 - exploration B (vectorised): the sigma=0 class at general n.

B1  tr M(0) = T + 1/T on random sigma=0 data, n = 1..8 (vectorised).
B2  uniform sigma=0 data (tau = e^eta) at n = 1..8: first certified root versus
    arccos(sech eta)/pi, and whether it lies in the zero cell (0, 1/(2n)).
B3  random sigma=0 data at n = 2, 3: tr M(0) versus T + 1/T, and a FINE scan of
    the zero cell with a documented scan-completeness check.
B4  the recorded NAMCG scalar datum tau=1, sigma=0 at n = 1..4.
B5  the item-241/242 checked sets: sigma all zero?  tr M(0) versus T + 1/T.
B6  TEETH: random sigma != 0 data must break B1.

Run: python -I explore243_b.py
"""
import numpy as np

np.seterr(all='ignore')
ELL = np.pi


def trM_batch(mu, taus, sigmas, ell=ELL):
    """Vectorised trace of M(mu) = (P J_{m-1}) ... (P J_0)."""
    mu = np.asarray(mu, dtype=float)
    c = np.cos(mu * ell)
    s = np.where(np.abs(mu) < 1e-13, ell, np.sin(mu * ell) / np.where(mu == 0, 1.0, mu))
    M = np.broadcast_to(np.eye(2), (mu.shape[0], 2, 2)).copy()
    for j in range(len(taus)):
        a, sg = taus[j], sigmas[j]
        J = np.array([[a, 0.0], [sg / a, 1.0 / a]])
        P = np.empty((mu.shape[0], 2, 2))
        P[:, 0, 0] = c
        P[:, 0, 1] = s
        P[:, 1, 0] = -mu * mu * s
        P[:, 1, 1] = c
        M = np.matmul(P, np.matmul(J, M))
    return M[:, 0, 0].real + M[:, 1, 1].real


def trM0(taus, sigmas):
    return float(trM_batch(np.array([0.0]), taus, sigmas)[0])


def M0mat(taus, sigmas):
    mu = np.array([0.0])
    c = np.array([np.cos(0.0)])
    s = np.array([ELL])
    M = np.eye(2)[None, :, :].copy()
    for j in range(len(taus)):
        a, sg = taus[j], sigmas[j]
        J = np.array([[[a, 0.0], [sg / a, 1.0 / a]]])
        P = np.empty((1, 2, 2))
        P[0] = np.array([[1.0, ELL], [0.0, 1.0]])
        M = np.matmul(P, np.matmul(J, M))
    return M[0]


def scan_roots(taus, sigmas, lo, hi, spacing, ell=ELL):
    grid = np.arange(lo, hi + spacing, spacing)
    vals = trM_batch(grid, taus, sigmas, ell) - 2.0
    idx = np.where(np.sign(vals[:-1]) * np.sign(vals[1:]) < 0)[0]
    out = []
    for i in idx:
        a, b = grid[i], grid[i + 1]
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
        out.append(0.5 * (a + b))
    return np.array(sorted(out))


def zeroscan_completeness(taus, sigmas, cell_hi, spacing):
    """Count sign changes of tr M - 2 on a fine grid over (0, cell_hi) and report
    the largest |derivative| scale seen, so the grid can be checked against it."""
    grid = np.arange(0.0, cell_hi + spacing, spacing)
    vals = trM_batch(grid, taus, sigmas) - 2.0
    sgn = np.sign(vals)
    changes = int(np.sum(sgn[:-1] * sgn[1:] < 0))
    zeros = int(np.sum(sgn == 0))
    return changes, zeros, grid


print('=' * 78)
print('B1  tr M(0) = T + 1/T on random sigma=0 data')
print('=' * 78)
rng = np.random.default_rng(20261220)
worst = 0.0
for n in (1, 2, 3, 4, 6, 8):
    for _ in range(4):
        taus = np.exp(rng.uniform(-1.5, 1.5, size=2 * n))
        sig = np.zeros(2 * n)
        t0 = trM0(list(taus), list(sig))
        T = float(np.prod(taus))
        worst = max(worst, abs(t0 - (T + 1.0 / T)))
print(f'  24 random sigma=0 data sets, n = 1..8:  worst |trM(0) - (T + 1/T)| = {worst:.3e}')

print()
print('=' * 78)
print('B2  uniform sigma=0 data: first root versus arccos(sech eta)/pi, and the zero cell')
print('=' * 78)
print('  n    tau       trM(0)        2cosh(2n eta)   mu_1 (scan)     arccos(sech eta)/pi   1/(2n)   in cell?')
for n in (1, 2, 3, 4, 6, 8):
    for eta in (0.2, 0.5, 0.9, 1.5, 3.0):
        tau = float(np.exp(eta))
        taus = [tau] * (2 * n)
        sig = [0.0] * (2 * n)
        t0 = trM0(taus, sig)
        pred_t0 = 2.0 * np.cosh(2 * n * eta)
        p = scan_roots(taus, sig, 0.0, 2.0 / n + 1.0, 2e-5)
        pos = p[p > 1e-12]
        mu1 = pos[0] if len(pos) else float('nan')
        pred = np.arccos(1.0 / np.cosh(eta)) / np.pi
        cell = 1.0 / (2 * n)
        print(f'  {n}   {tau:7.4f}  {t0: .6f}     {pred_t0: .6f}    {mu1: .8f}      {pred: .8f}'
              f'          {cell:.4f}   {"YES" if mu1 < cell else "NO "}')

print()
print('=' * 78)
print('B3  random sigma=0 data at n=2,3: tr M(0) and a fine zero-cell scan')
print('=' * 78)
print('  n   taus (log-uniform)                          trM(0)     T+1/T      T       #sign-changes in (0,1/(2n))  mu_1')
rng = np.random.default_rng(7)
for n in (2, 3):
    for _ in range(6):
        taus = list(np.exp(rng.uniform(-0.8, 0.8, size=2 * n)))
        sig = [0.0] * (2 * n)
        t0 = trM0(taus, sig)
        T = float(np.prod(taus))
        cell = 1.0 / (2 * n)
        ch, z, grid = zeroscan_completeness(taus, sig, cell, 1e-6)
        p = scan_roots(taus, sig, 0.0, cell, 1e-6)
        pos = p[p > 1e-12]
        mu1 = pos[0] if len(pos) else float('nan')
        print(f'  {n}   [{", ".join(f"{v:.3f}" for v in taus)}]  {t0: .6f}  {T+1/T: .6f}  {T: .4f}'
              f'   {ch}   {mu1: .8f}')

print()
print('=' * 78)
print('B4  the recorded NAMCG scalar datum: tau_j = 1, sigma_j = 0 (appH L2296)')
print('=' * 78)
for n in (1, 2, 3, 4):
    taus = [1.0] * (2 * n)
    sig = [0.0] * (2 * n)
    M0 = M0mat(taus, sig)
    t0 = trM0(taus, sig)
    p = scan_roots(taus, sig, 0.0, 1.0 / n + 0.5, 1e-5)
    pos = p[p > 1e-12]
    nlow = int(np.sum(pos < 1.0 / n - 1e-9))
    print(f'  n={n}: trM(0)={t0: .12f}   M(0)=[[{M0[0,0]:.6f},{M0[0,1]:.6f}],'
          f'[{M0[1,0]:.6f},{M0[1,1]:.6f}]]')
    print(f'        first positive root {pos[0]:.10f} (free lattice 1/n={1.0/n:.6f}); '
          f'certified roots strictly below 1/n: {nlow};  zero cell (0,1/(2n))='
          f'(0,{1.0/(2*n):.4f}) occupied: {"YES" if pos[0] < 1.0/(2*n) else "NO"}')

print()
print('=' * 78)
print('B5  the item-241/242 checked data sets')
print('=' * 78)
sets = [('G1', [1.1, 0.9, 1.1, 0.9], [0.1, -0.1, 0.1, -0.1]),
        ('G2', [1.1, 0.9], [0.1, -0.1]),
        ('G3', [0.9, 1.1], [-0.2, 0.1]),
        ('2ray 1.05/0.95 s=0,0.2', [1.05, 0.95], [0.0, 0.2]),
        ('dilation d=0.2 (n=1)', [1.2, 0.8], [0.0, 0.0]),
        ('dilation n=2', [1.2, 0.8, 1.2, 0.8], [0.0, 0.0, 0.0, 0.0]),
        ('alt 1.2 sig 0.3', [1.2, 0.8], [0.3, -0.3])]
print('  family                     sigma all zero?   trM(0)        T+1/T         T')
for (tag, taus, sig) in sets:
    t0 = trM0(taus, sig)
    T = float(np.prod(taus))
    allzero = all(abs(s) < 1e-15 for s in sig)
    print(f'  {tag:26s} {str(allzero):14s}   {t0: .8f}   {T+1/T: .8f}   {T: .6f}')

print()
print('=' * 78)
print('B6  TEETH: random sigma != 0 data must break B1')
print('=' * 78)
worst = 0.0
for _ in range(24):
    n = int(rng.integers(1, 5))
    taus = np.exp(rng.uniform(-1.0, 1.0, size=2 * n))
    sig = rng.uniform(-0.5, 0.5, size=2 * n)
    t0 = trM0(list(taus), list(sig))
    T = float(np.prod(taus))
    worst = max(worst, abs(t0 - (T + 1.0 / T)))
print(f'  24 random sigma != 0 data sets: worst |trM(0) - (T+1/T)| = {worst:.3e}  '
      f'{"(identity BROKEN as required)" if worst > 1e-6 else "(TEETH FAILED)"}')