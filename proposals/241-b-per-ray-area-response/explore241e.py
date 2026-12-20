"""Exploratory part 5: correct Bessel-sum convergence (ive already carries e^{-x}), the fixed
uniform counting, lattice-guided root finding, and convergence/stability of C_per-ray."""
import numpy as np
from scipy.special import ive
from scipy.integrate import quad
from scipy.optimize import brentq

np.seterr(all='ignore')


def Jm(tau, sigma):
    return np.array([[tau, 0.0], [sigma / tau, 1.0 / tau]])


def Pm(mu, ell=np.pi):
    c = np.cos(mu * ell)
    s = ell if abs(mu) < 1e-13 else np.sin(mu * ell) / mu
    return np.array([[c, s], [-mu * mu * s, c]])


def monodromy(mu, taus, sigmas, ell=np.pi):
    M = np.eye(2, dtype=complex)
    for j in range(len(taus)):
        M = Pm(mu, ell) @ Jm(taus[j], sigmas[j]) @ M
    return M


def trM(mu, taus, sigmas, ell=np.pi):
    return monodromy(mu, taus, sigmas, ell).trace().real


def mult_at_root(mu, taus, sigmas, ell=np.pi):
    M = monodromy(mu, taus, sigmas, ell)
    return 2 - np.linalg.matrix_rank(M - np.eye(2), tol=1e-8)


def roots_lattice_guided(taus, sigmas, kmax, n, ell=np.pi):
    """Roots near each uniform lattice point m/n, m=-kmax..kmax: two per point via local scanning."""
    out = []
    for m in range(-kmax, kmax + 1):
        lo = m / n - 0.45 / n
        hi = m / n + 0.45 / n
        grid = np.linspace(lo, hi, 4001)
        vals = np.array([trM(x, taus, sigmas, ell) - 2.0 for x in grid])
        for i in range(len(grid) - 1):
            if vals[i] * vals[i + 1] < 0:
                out.append(brentq(lambda x: trM(x, taus, sigmas, ell) - 2.0,
                                  grid[i], grid[i + 1], xtol=1e-14, rtol=8.9e-16))
        # tangential root at the lattice point itself (double root): check the value
        if abs(vals[2000]) < 1e-12:
            out.append(m / n)
    return np.array(sorted(out))


def bessel_sum(nus, mults, n, X):
    nus = np.asarray(nus, dtype=float)
    mults = np.asarray(mults, dtype=float)

    def f(x):
        return 0.5 * (np.sum(mults * ive(nus, x)) - n)

    pts = [0.25, 0.5, 1, 2, 4, 8, 16, 32, 64]
    edges = [0.0] + [p for p in pts if p < X] + [X]
    tot = 0.0
    for lo, hi in zip(edges[:-1], edges[1:]):
        v, _ = quad(f, lo, hi, limit=500)
        tot += v
    return tot


print('=== integrand tail with correct ive (expect sum -> n) ===')
n = 2
ms = np.arange(-1200, 1201)
nus = np.abs(ms) / n
for x in [5.0, 20.0, 60.0, 150.0, 400.0, 1000.0]:
    s = np.sum(ive(nus, x))
    print(f'  uniform n=2: x={x:7.1f}  sum_m ive(|m|/2, x) = {s: .8f}   (n=2)')

print()
print('=== uniform reduction, fixed counting (sum over m in Z, mult 1) ===')
for n, kmax in [(1.0, 1200), (2.0, 1200), (0.5, 1200), (3.0, 1200)]:
    ms = np.arange(-kmax, kmax + 1)
    nus = np.abs(ms) / n
    mults = np.ones(len(ms))
    for X in [80.0, 150.0, 300.0]:
        C = bessel_sum(nus, mults, n, X)
        pred = (1 / 12) * (1 / n - n)
        if X == 150.0:
            print(f'  n={n}: C(X=80)={bessel_sum(nus, mults, n, 80.0): .10f}  C(X=150)={C: .10f}  '
                  f'C(X=300)={bessel_sum(nus, mults, n, 300.0): .10f}  pred={pred: .10f}')

print()
print('=== n=2 non-uniform samples: lattice-guided roots + convergence ===')
samples = [
    (1.1, 0.9, 0.1, -0.1),
    (1.05, 0.95, 0.0, 0.2),
    (0.9, 1.1, -0.2, 0.1),
    (1.2, 0.8, 0.3, -0.3),
]
for (t0, t1, s0, s1) in samples:
    taus = [t0, t1, t0, t1]
    sigmas = [s0, s1, s0, s1]
    r = roots_lattice_guided(taus, sigmas, kmax=600, n=2)
    pos = r[r > 1e-10]
    mults = np.array([mult_at_root(x, taus, sigmas) for x in pos])
    C80 = bessel_sum(np.abs(pos), mults, 2, 80.0)
    C150 = bessel_sum(np.abs(pos), mults, 2, 150.0)
    C300 = bessel_sum(np.abs(pos), mults, 2, 300.0)
    res = np.max(np.abs(np.array([trM(x, taus, sigmas) - 2 for x in r])))
    print(f'  tau=({t0},{t1}) sig=({s0},{s1}): {len(r)} roots, {len(pos)} pos, all mult1: {np.all(mults==1)}, '
          f'residual {res: .1e}')
    print(f'     C(80)={C80: .8f}  C(150)={C150: .8f}  C(300)={C300: .8f}  (uniform -0.125)')

print()
print('=== continuity to uniform, sigma != 0 data, eps-scaling ===')
for eps in [0.2, 0.1, 0.05]:
    taus = [1 + eps, 1 - eps, 1 + eps, 1 - eps]
    sigmas = [0.1 * eps / 0.1, -0.1 * eps / 0.1, 0.1 * eps / 0.1, -0.1 * eps / 0.1]  # fixed sigma
    sigmas = [0.1, -0.1, 0.1, -0.1]
    taus = [1 + eps, 1 - eps, 1 + eps, 1 - eps]
    r = roots_lattice_guided(taus, sigmas, kmax=300, n=2)
    pos = r[r > 1e-10]
    mults = np.array([mult_at_root(x, taus, sigmas) for x in pos])
    C150 = bessel_sum(np.abs(pos), mults, 2, 150.0)
    print(f'  eps={eps}: C={C150: .10f}  (uniform -0.125, diff {C150 + 0.125: .2e})')