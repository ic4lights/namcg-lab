"""Exploratory part 4: debug (a) the uniform-lattice multiplicity bookkeeping, (b) the small-eps
continuity failure, (c) the integrand tail behaviour that decides convergence of C_per-ray."""
import numpy as np
from scipy.special import ive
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


def scan_simple_roots(taus, sigmas, lam, ngrid, ell=np.pi):
    grid = np.linspace(-lam, lam, ngrid)
    vals = np.array([trM(x, taus, sigmas, ell) - 2.0 for x in grid])
    roots = []
    for i in range(len(grid) - 1):
        if vals[i] * vals[i + 1] < 0:
            roots.append(brentq(lambda x: trM(x, taus, sigmas, ell) - 2.0,
                                grid[i], grid[i + 1], xtol=1e-14, rtol=8.9e-16))
    return np.array(sorted(roots))


print('=== (a) uniform lattice: the correct Bessel sum ===')
# sum over m in Z of I_{|m|/n}(x), multiplicity 1 each: gives I_0 + 2 sum_{m>=1} I_{m/n}
n = 2
ms = np.arange(-800, 801)
nus = np.abs(ms) / n
print('count of nus:', len(nus), ' (m in Z, no combining)')


def tail_probe(taus, sigmas, nus_list, xs):
    for x in xs:
        s = np.sum(ive(np.asarray(nus_list), x))
        print(f'   x={x:6.1f}: e^-x * sum = {np.exp(-x) * s: .8f}   (reference n={len(taus)//2})')


print('uniform n=2 integrand tail (e^{-x} sum_m I_{|m|/2}(x), expect -> 2):')
tail_probe([1.0] * 4, [0.0] * 4, nus, [5.0, 20.0, 60.0, 150.0, 400.0])

print()
print('=== (b) eps-continuity debug: tau-only data ===')
for eps in [0.2, 0.05]:
    taus = [1 + eps, 1 - eps, 1 + eps, 1 - eps]
    sigmas = [0.0] * 4
    r = scan_simple_roots(taus, sigmas, lam=30.0, ngrid=60000)
    print(f'eps={eps}: {len(r)} roots in [-30,30], density {len(r)/60:.3f} (expect 2n=4)')
    near0 = r[np.abs(r) < 2.0]
    print(f'   roots in [-2,2]: {np.round(near0, 6)}')
    # integrand tail with these roots
    pos = r[r > 1e-10]
    tail_probe(taus, sigmas, pos, [5.0, 20.0, 60.0, 150.0])

print()
print('=== (c) the sigma!=0 samples: integrand tail ===')
for (t0, t1, s0, s1) in [(1.1, 0.9, 0.1, -0.1), (1.05, 0.95, 0.0, 0.2)]:
    taus = [t0, t1, t0, t1]
    sigmas = [s0, s1, s0, s1]
    r = scan_simple_roots(taus, sigmas, lam=30.0, ngrid=60000)
    pos = r[r > 1e-10]
    print(f'tau=({t0},{t1}) sig=({s0},{s1}): {len(r)} roots, {len(pos)} positive')
    tail_probe(taus, sigmas, pos, [5.0, 20.0, 60.0, 150.0])

print()
print('=== (d) root structure near a uniform lattice point for small perturbation ===')
# theory: near mu = m/n the double root splits as m/n +- sqrt(eps h(m/n))/(2 pi n)
# check with eps-scaled data: mu = m/2 +- delta
n = 2
for eps in [0.2, 0.05]:
    taus = [1 + eps, 1 - eps, 1 + eps, 1 - eps]
    sigmas = [0.1, -0.1, 0.1, -0.1]
    r = scan_simple_roots(taus, sigmas, lam=8.0, ngrid=16000)
    print(f'eps={eps}: roots in [-8,8]:')
    print('  ', np.round(r, 6))
    # compare to lattice m/2
    for m in range(-4, 5):
        lattice = m / n
        nearby = r[np.abs(r - lattice) < 0.3]
        if len(nearby):
            print(f'   near {lattice: .1f}: {np.round(nearby, 6)}  split={np.round(nearby - lattice, 6)}')