"""Exploratory part 2: validate transfer conventions against the item-240 n=2 closed form,
proper root finding for tr M(mu) = 2, and the eigenvalue-multiplicity structure.

Key structural fact established in part 1: at a uniform lattice point mu = m/n with m != 0 the
monodromy is M = I (two single-valued solutions, eigenvalue multiplicity 2); at mu = 0 it is the
shear [[1, 2 n pi],[0,1]] (multiplicity 1). For non-uniform data the double roots split into
simple pairs and M is parabolic (multiplicity 1). The Bessel sum must therefore count the
EIGENVALUES of L_J with multiplicity, not the roots of the trace equation with equation
multiplicity. This part pins the counting rule numerically.
"""
import numpy as np
from scipy.special import ive

np.seterr(all='ignore')


def Jm(tau, sigma):
    return np.array([[tau, 0.0], [sigma / tau, 1.0 / tau]])


def Pm(mu, ell=np.pi):
    c = np.cos(mu * ell)
    if abs(mu) < 1e-13:
        s = ell
    else:
        s = np.sin(mu * ell) / mu
    return np.array([[c, s], [-mu * mu * s, c]])


def monodromy(mu, taus, sigmas, ell=np.pi):
    M = np.eye(2, dtype=complex)
    for j in range(len(taus)):
        M = Pm(mu, ell) @ Jm(taus[j], sigmas[j]) @ M
    return M


def trQ_closed(mu, taus, sigmas):
    """item-240 C4 closed form for n=2 period-2 data: tr Q, Q=(P J_1)(P J_0), c=cos(pi mu), s=sin(pi mu)."""
    t0, t1, t0b, t1b = taus
    s0, s1, s0b, s1b = sigmas
    assert (t0b, t1b) == (t0, t1) and (s0b, s1b) == (s0, s1), 'period-2 data required'
    c = np.cos(np.pi * mu)
    s = np.sin(np.pi * mu)
    term1 = c ** 2 * (t0 * t1 + 1.0 / (t0 * t1))
    term2 = (c * s / mu) * (s0 * t1 / t0 + s1 * t0 / t1)
    term3 = (s ** 2 * s0 * s1) / (mu ** 2 * t0 * t1)
    term4 = -s ** 2 * (t0 / t1 + t1 / t0)
    term5 = (c * s / (mu * t0 * t1)) * (s0 + s1)
    return term1 + term2 + term3 + term4 + term5


if __name__ == '__main__':
    print('=== check my tr Q against the item-240 C4 closed form (n=2 period-2 data) ===')
    for (t0, t1, s0, s1) in [(1.1, 0.9, 0.1, -0.1), (1.0, 1.0, 0.3, -0.2),
                             (0.8, 1.2, -0.15, 0.25), (1.05, 0.95, 0.0, 0.2)]:
        taus = [t0, t1, t0, t1]
        sigmas = [s0, s1, s0, s1]
        for mu in [0.37, 0.9, 1.3, 2.1]:
            Q = np.eye(2, dtype=complex)
            for j in range(2):
                Q = Pm(mu) @ Jm(taus[j], sigmas[j]) @ Q
            tQ_num = np.trace(Q)
            tQ_cf = trQ_closed(mu, taus, sigmas)
            print(f'  tau=({t0},{t1}) sig=({s0},{s1}) mu={mu}: num={tQ_num.real: .12f} '
                  f'closed={tQ_cf.real: .12f} diff={abs(tQ_num - tQ_cf):.2e}')

    print()
    print('=== M at the uniform lattice points (multiplicity structure) ===')
    n = 2
    taus = [1.0] * 4
    sigmas = [0.0] * 4
    for m in [0, 1, 2, 3]:
        M = monodromy(m / n, taus, sigmas)
        # dim ker(M - I): eigenvalue-1 geometric multiplicity
        ev = np.linalg.eigvals(M)
        ones = np.sum(np.abs(ev - 1.0) < 1e-9)
        print(f'  mu={m/n}: M={np.round(M, 6).tolist()}  tr={M.trace().real: .6f}  #eig=1: {ones}')

    print()
    print('=== proper root scan for tr M(mu) = 2 (n=2, sampled non-uniform data) ===')
    from scipy.optimize import brentq

    def scan_roots(taus, sigmas, lam=12.0, ngrid=24000, ell=np.pi):
        n = len(taus) // 2
        grid = np.linspace(-lam, lam, ngrid)
        vals = np.array([monodromy(x, taus, sigmas, ell).trace().real - 2.0 for x in grid])
        roots = []
        for i in range(len(grid) - 1):
            if vals[i] == 0.0:
                roots.append(grid[i])
            elif vals[i] * vals[i + 1] < 0:
                roots.append(brentq(lambda x: monodromy(x, taus, sigmas, ell).trace().real - 2.0,
                                    grid[i], grid[i + 1], xtol=1e-14, rtol=1e-15))
        # tangential (double) roots: local minima of |vals| near zero
        for i in range(1, len(grid) - 1):
            if abs(vals[i]) < 1e-6 and abs(vals[i]) <= abs(vals[i - 1]) and abs(vals[i]) <= abs(vals[i + 1]):
                if all(abs(roots[-1] - grid[i]) > 1e-3) if roots else True:
                    # refine by minimising |tr-2|
                    from scipy.optimize import minimize_scalar
                    r = minimize_scalar(lambda x: abs(monodromy(x, taus, sigmas, ell).trace().real - 2.0),
                                        bracket=None, bounds=(grid[i] - 2 * (grid[1] - grid[0]),
                                                              grid[i] + 2 * (grid[1] - grid[0])))
                    if abs(r.fun) < 1e-7 and all(abs(rr - r.x) > 1e-4 for rr in roots):
                        roots.append(r.x)
        return np.array(sorted(roots))

    # uniform: roots at m/2, tangential (no sign change)
    r_unif = scan_roots([1.0] * 4, [0.0] * 4, lam=6.0)
    print('uniform n=2 scan roots (expect m/2 tangential):', np.round(r_unif, 8))
    # verify tangential: tr-2 ~ -16 pi^2 (mu - m/2)^2
    for m in [0, 1, 2]:
        eps = 1e-3
        x = m / 2
        v = (monodromy(x + eps, [1.0] * 4, [0.0] * 4).trace().real - 2
             + monodromy(x - eps, [1.0] * 4, [0.0] * 4).trace().real - 2)
        pred = -16 * np.pi ** 2 * eps ** 2 * (1 if m != 0 else 1)
        print(f'  tangency check m={m}: 2nd-diff={v: .3e}  pred(-16pi^2 eps^2)={pred: .3e}')

    # non-uniform: sign-changing simple roots
    for (t0, t1, s0, s1) in [(1.1, 0.9, 0.1, -0.1), (1.05, 0.95, 0.0, 0.2)]:
        taus = [t0, t1, t0, t1]
        sigmas = [s0, s1, s0, s1]
        r = scan_roots(taus, sigmas, lam=6.0)
        print(f'non-uniform tau=({t0},{t1}) sig=({s0},{s1}): {len(r)} roots in [-6,6]')
        print('  roots:', np.round(r, 8))
        res = np.max(np.abs(np.array([monodromy(x, taus, sigmas).trace().real - 2 for x in r])))
        print('  max residual:', res)
        # multiplicity at each root: M parabolic (mult 1) vs M = I (mult 2)
        for x in r:
            M = monodromy(x, taus, sigmas)
            isI = np.max(np.abs(M - np.eye(2))) < 1e-8
            if isI:
                print(f'    root {x: .8f}: M = I  -> multiplicity 2')