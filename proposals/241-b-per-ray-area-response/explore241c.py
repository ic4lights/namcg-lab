"""Exploratory part 3: proper root finding + the per-ray Bessel sum with the eigenvalue
multiplicity rule, the uniform reduction, and the n=2 instance.

Multiplicity rule (established in parts 1-2): the Bessel sum counts the eigenvalues of L_J
with multiplicity. At a root mu >= 0 of tr M(mu) = 2 the eigenspace of the angular eigenvalue
mu^2 is dim ker(M(mu) - I) (the single-valued solution space of -u'' = mu^2 u):
  - uniform lattice mu = m/n, m != 0: M = I, dim 2;
  - mu = 0 (uniform): M = shear [[1,2 n pi],[0,1]], dim 1;
  - non-uniform split roots: M parabolic, dim 1.
Bessel sum(x) = sum_{mu root > 0} dim ker(M(mu)-I) I_mu(x) + [0 root] dim ker(M(0)-I) I_0(x).
C_per-ray = (1/2) int_0^inf dx [ e^{-x} BesselSum(x) - n ].
"""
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
    """dim ker(M(mu)-I): geometric multiplicity of eigenvalue 1."""
    M = monodromy(mu, taus, sigmas, ell)
    r = np.linalg.matrix_rank(M - np.eye(2), tol=1e-8)
    return 2 - r


def scan_simple_roots(taus, sigmas, lam, ngrid, ell=np.pi):
    """Sign-changing (simple) roots of tr M(mu) = 2 in [-lam, lam]."""
    grid = np.linspace(-lam, lam, ngrid)
    vals = np.array([trM(x, taus, sigmas, ell) - 2.0 for x in grid])
    roots = []
    for i in range(len(grid) - 1):
        if vals[i] * vals[i + 1] < 0:
            roots.append(brentq(lambda x: trM(x, taus, sigmas, ell) - 2.0,
                                grid[i], grid[i + 1], xtol=1e-14, rtol=8.9e-16))
    return np.array(sorted(roots))


def bessel_sum(nus, mults, n, X=150.0):
    """(1/2) int_0^inf dx [e^{-x} sum_k mult_k I_{nu_k}(x) - n]."""
    nus = np.asarray(nus, dtype=float)
    mults = np.asarray(mults, dtype=float)

    def f(x):
        if x < 1e-13:
            return 0.5 * (np.sum(mults * ive(nus, x)) - n)
        return 0.5 * (np.sum(mults * ive(nus, x)) - n)

    pts = [0.25, 0.5, 1, 2, 4, 8, 16, 32, 64]
    edges = [0.0] + pts + [X]
    tot = 0.0
    for lo, hi in zip(edges[:-1], edges[1:]):
        v, _ = quad(f, lo, hi, limit=500)
        tot += v
    return tot


def uniform_lattice(n, kmax):
    """the uniform roots mu = m/n with the certified multiplicity (2 for m != 0, 1 for m = 0)."""
    nus, mults = [], []
    for m in range(-kmax, kmax + 1):
        nus.append(abs(m) / n)
        mults.append(2.0 if m != 0 else 1.0)
    # combine duplicates (same |mu|): sum the multiplicities
    from collections import Counter
    cnt = Counter()
    for nu, mu_ in zip(nus, mults):
        cnt[round(nu, 12)] += mu_
    nus = sorted(cnt.keys())
    mults = [cnt[k] for k in nus]
    return np.array(nus), np.array(mults)


if __name__ == '__main__':
    n = 2
    print('=== uniform reduction (item-240 C2 lattice + multiplicity rule) ===')
    nus, mults = uniform_lattice(n, 800)
    C_unif = bessel_sum(nus, mults, n)
    print(f'n=2 uniform: C = {C_unif: .12f}   (1/12)(1/n-n) = {(1/12)*(1/n-n): .12f}   diff = {C_unif - (1/12)*(1/n-n): .2e}')

    print()
    print('=== n=2 non-uniform: roots, multiplicity, C_per-ray ===')
    samples = [
        (1.1, 0.9, 0.1, -0.1),
        (1.05, 0.95, 0.0, 0.2),
        (0.9, 1.1, -0.2, 0.1),
        (1.2, 0.8, 0.3, -0.3),
    ]
    for (t0, t1, s0, s1) in samples:
        taus = [t0, t1, t0, t1]
        sigmas = [s0, s1, s0, s1]
        # roots in a window; the Bessel sum needs roots up to ~X=150 for the integral tail,
        # but I_mu(x) for mu >> x is negligible; roots up to ~200 matter. Use lam=200.
        r = scan_simple_roots(taus, sigmas, lam=200.0, ngrid=400000)
        # multiplicity at each root
        mults = np.array([mult_at_root(x, taus, sigmas) for x in r])
        # keep positive roots (negative roots give the same |mu| and same eigenvalue)
        pos = r > 1e-10
        rp, mp = r[pos], mults[pos]
        # zero-root handling: check if 0 is a root
        zero_root = abs(trM(0.0, taus, sigmas) - 2.0) < 1e-8
        print(f'tau=({t0},{t1}) sig=({s0},{s1}): {len(r)} roots in [-200,200], '
              f'{pos.sum()} positive, mult all 1: {np.all(mults==1)}, zero root: {zero_root}')
        # reality check: all roots real by construction of the scan; check residuals
        res = np.max(np.abs(np.array([trM(x, taus, sigmas) - 2 for x in r])))
        print(f'   max residual {res: .2e}; Weyl density (roots/|mu|): {len(r)/(2*200): .4f} (expect n={n})')
        if zero_root:
            rp = np.concatenate([rp, [1e-12]])
            mp = np.concatenate([mp, [mult_at_root(0.0, taus, sigmas)]])
        Cpr = bessel_sum(np.abs(rp), mp, n)
        print(f'   C_per-ray = {Cpr: .10f}   (uniform would be {(1/12)*(1/n-n): .10f})')

    print()
    print('=== continuity: data -> uniform limit ===')
    for eps in [0.2, 0.1, 0.05, 0.01]:
        taus = [1 + eps, 1 - eps, 1 + eps, 1 - eps]
        sigmas = [0.0, 0.0, 0.0, 0.0]
        r = scan_simple_roots(taus, sigmas, lam=60.0, ngrid=120000)
        pos = r > 1e-10
        rp = r[pos]
        Cpr = bessel_sum(np.abs(rp), np.ones(len(rp)), n)
        print(f'eps={eps}: C_per-ray = {Cpr: .10f}   (uniform {(1/12)*(1/n-n): .10f}, diff {Cpr - (1/12)*(1/n-n): .2e})')