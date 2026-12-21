"""Item 243 r1 - exploration A: the apex monodromy trace on the sigma=0 class.

Question under test (frontier edge B.nonblock-h2-zero-cell-occupation-generic):
does the NAMCG doubling gluing produce data with tr M(0) > 2, i.e. a certified
root in the zero cell (0, 1/(2n))?

A1  exact value of tr M(0) for sigma=0 data: is it T + 1/T with T = prod tau_j?
A2  n=1 closed form of tr M(mu) and of the certified roots.
A3  uniform sigma=0 data at general n: first root vs arccos(sech eta)/pi, and
    whether it lies in the zero cell (0, 1/(2n)).
A4  the recorded NAMCG scalar datum (tau=1, sigma=0): tr M(0), M(0), first root.
A5  the item-241/242 generic sets: are they all sigma != 0?

Run: python -I explore243_a.py
"""
import numpy as np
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


def scan_roots(taus, sigmas, R, spacing, ell=ELL):
    grid = np.arange(-R, R + spacing, spacing)
    vals = np.array([trM(x, taus, sigmas, ell) - 2.0 for x in grid])
    idx = np.where(np.sign(vals[:-1]) * np.sign(vals[1:]) < 0)[0]
    out = []
    for i in idx:
        out.append(brentq(lambda x: trM(x, taus, sigmas, ell) - 2.0,
                          grid[i], grid[i + 1], xtol=1e-14, rtol=8.9e-16))
    return np.array(sorted(out))


print('=' * 78)
print('A1  tr M(0) for sigma=0 data versus T + 1/T, T = prod tau_j')
print('=' * 78)
rng = np.random.default_rng(20261220)
print('  n   taus                                   trM(0)          T+1/T          diff')
worst = 0.0
for n in (1, 2, 3, 4, 6):
    for trial in range(3):
        taus = np.exp(rng.uniform(-1.2, 1.2, size=2 * n))
        sig = np.zeros(2 * n)
        t0 = trM(0.0, list(taus), list(sig))
        T = float(np.prod(taus))
        pred = T + 1.0 / T
        worst = max(worst, abs(t0 - pred))
        print(f'  {n}   [{", ".join(f"{v:.4f}" for v in taus)}]  {t0: .10f}  {pred: .10f}  {t0-pred: .2e}')
print(f'  worst |trM(0) - (T+1/T)| over the sampled sigma=0 data: {worst:.3e}')

print()
print('=' * 78)
print('A2  n=1 sigma=0: tr M(mu) closed form and the root formula')
print('=' * 78)
print('  tr M(mu) = (T+1/T) cos^2(pi mu) - (t0/t1+t1/t0) sin^2(pi mu)')
print('  root:  sin^2(pi mu_1) = (T-1)^2 / ((t0^2+1)(t1^2+1))')
print('  equivalently  cos(pi mu_1) = (t0+t1)/sqrt((t0^2+1)(t1^2+1))')
print('  t0      t1       trM(0)      T+1/T      mu_1 (scan)   mu_1 (formula)   in (0,1/2)?')
for (a, b) in [(1.0, 1.0), (1.2, 0.8), (1.4, 0.6), (2.0, 0.5), (3.0, 0.3),
               (1.0, 2.5), (0.7, 2.2), (1.05, 0.95), (5.0, 5.0), (10.0, 0.1)]:
    taus, sig = [a, b], [0.0, 0.0]
    t0 = trM(0.0, taus, sig)
    T = a * b
    p = scan_roots(taus, sig, 6.0, 2e-4)
    pos = p[p > 1e-12]
    mu1 = pos[0] if len(pos) else float('nan')
    cosv = (a + b) / np.sqrt((a * a + 1) * (b * b + 1))
    muf = np.arccos(cosv) / np.pi
    print(f'  {a:5.2f}  {b:5.2f}  {t0: .8f}  {T+1/T: .8f}  {mu1: .8f}     {muf: .8f}'
          f'     {"YES" if 0 < muf < 0.5 else "no"}')

print()
print('=' * 78)
print('A3  uniform sigma=0 data at general n: first root vs arccos(sech eta)/pi')
print('=' * 78)
print('  n    tau      T=tau^2n   trM(0)      first root   arccos(sech eta)/pi   1/(2n)   in cell?')
for n in (1, 2, 3, 4, 6, 8):
    for eta in (0.2, 0.5, 0.9, 1.5, 3.0):
        tau = np.exp(eta)
        taus = [tau] * (2 * n)
        sig = [0.0] * (2 * n)
        t0 = trM(0.0, taus, sig)
        p = scan_roots(taus, sig, 40.0, 1e-4)
        pos = p[p > 1e-12]
        mu1 = pos[0] if len(pos) else float('nan')
        pred = np.arccos(1.0 / np.cosh(eta)) / np.pi
        cell = 1.0 / (2 * n)
        print(f'  {n}   {tau:7.4f}  {tau**(2*n):10.4f} {t0: .6f}   {mu1: .6f}      {pred: .6f}'
              f'          {cell:.4f}   {"YES" if mu1 < cell else "NO "}')

print()
print('=' * 78)
print('A4  the recorded NAMCG scalar datum: tau_j = 1, sigma_j = 0 (appH L2296)')
print('=' * 78)
for n in (1, 2, 3):
    taus = [1.0] * (2 * n)
    sig = [0.0] * (2 * n)
    M0 = M_of(0.0, taus, sig)
    t0 = trM(0.0, taus, sig)
    p = scan_roots(taus, sig, 30.0, 1e-4)
    pos = p[p > 1e-12]
    print(f'  n={n}: trM(0)={t0: .12f}  (T=1 -> T+1/T=2)   M(0)=  '
          f'[[{M0[0,0]:.6f}, {M0[0,1]:.6f}], [{M0[1,0]:.6f}, {M0[1,1]:.6f}]]')
    print(f'        first positive root {pos[0]:.10f}  (free lattice 1/n = {1.0/n:.6f}); '
          f'roots below 1/n: {int(np.sum(pos < 1.0/n - 1e-9))}')

print()
print('=' * 78)
print('A5  sigma of the item-241/242 checked data sets')
print('=' * 78)
sets = [('G1', [1.1, 0.9, 1.1, 0.9], [0.1, -0.1, 0.1, -0.1]),
        ('G2', [1.1, 0.9], [0.1, -0.1]),
        ('G3', [0.9, 1.1], [-0.2, 0.1]),
        ('dilation d=0.2', [1.2, 0.8], [0.0, 0.0]),
        ('dilation n=2', [1.2, 0.8, 1.2, 0.8], [0.0, 0.0, 0.0, 0.0]),
        ('alt 1.2 sig 0.3', [1.2, 0.8], [0.3, -0.3])]
print('  family            sigma all zero?   trM(0)         T+1/T (if sigma=0)   T')
for (tag, taus, sig) in sets:
    t0 = trM(0.0, taus, sig)
    T = float(np.prod(taus))
    allzero = all(abs(s) < 1e-15 for s in sig)
    print(f'  {tag:16s} {str(allzero):14s}   {t0: .8f}   {T+1/T: .8f}          {T: .6f}')