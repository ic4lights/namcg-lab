"""Item 244 round 1 - exploration C.

The true per-ray Bessel integrand on the constant-tau vanishing-jump family
    tau_j = e^eta, sigma_j = 0,  rays chi_j = j*pi,  j = 0..2n-1.

Derived structure (proposal-r1.md, "Research and reasoning"):
  A(mu) = P(mu) J,  tr A = 2 cosh(eta) cos(pi mu),  det A = 1,  M = A^{2n}
  elliptic sector  0 < k < n :  tr A = 2cos(pi k/n),  M = I,      d = 2
  parabolic sector k = 0, n  :  tr A = +-2,           M parabolic, d = 1
  certified set   S_eta = u_k +- 2Z,  u_k = arccos(cos(pi k/n) sech eta)/pi
  Bessel integrand  D(x) = sum_{mu >= 0} d_mu e^{-x} I_mu(x)     [appH eq:per-ray-bessel-sum]

Run:  python -I explore244_c.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.special import ive, iv
from scipy.integrate import quad

np.seterr(all='ignore')
ELL = np.pi


# ------------------------------------------------------------------ monodromy
def Pm(mu, ell=ELL):
    mu = float(mu)
    c = np.cos(mu * ell)
    s = ell if abs(mu) < 1e-14 else np.sin(mu * ell) / mu
    return np.array([[c, s], [-mu * mu * s, c]])


def Jm(tau, sigma):
    return np.array([[tau, 0.0], [sigma / tau, 1.0 / tau]])


def M_of(mu, taus, sigmas, ell=ELL):
    M = np.eye(2, dtype=complex)
    for j in range(len(taus)):
        M = Pm(mu, ell) @ Jm(taus[j], sigmas[j]) @ M
    return M


def mult(taus, sigmas, mu, ell=ELL):
    """d_mu = dim ker(M - I), computed from the singular values of M - I."""
    M = M_of(mu, taus, sigmas, ell)
    sv = np.linalg.svd(M - np.eye(2), compute_uv=False)
    # dim ker(M - I) = 2 iff BOTH singular values vanish (M = I); a parabolic
    # M has rank(M - I) = 1, hence a one-dimensional kernel, however large its
    # nilpotent part is.
    return 2 if sv[0] < 1e-8 else 1


def u_k(k, n, eta):
    z = np.cos(np.pi * np.asarray(k, dtype=float) / n) / np.cosh(eta)
    return np.arccos(np.clip(z, -1.0, 1.0)) / np.pi


def roots_and_mults(n, eta, Nper=400):
    """Positive certified roots with multiplicities, from the closed form."""
    us = np.atleast_1d(np.asarray(u_k(np.arange(n + 1), n, eta), dtype=float))
    par = {0, n}                      # parabolic sector: d = 1
    recs = []
    for k in range(n + 1):
        a = float(us[k])
        w = 1.0 if k in par else 2.0
        for mu in a + 2 * np.arange(0, Nper + 1):
            recs.append((float(mu), w))
        for mu in 2 * np.arange(1, Nper + 1) - a:
            recs.append((float(mu), w))
    out = []
    for mu, w in recs:
        out.append((round(mu, 12), w))
    # merge duplicates (happens only when some u_k is 0 or 1, i.e. eta = 0)
    d = {}
    for mu, w in out:
        d[mu] = d.get(mu, 0.0) + w
    return sorted(d.items())


def D_true(x, n, eta, rm=None):
    if rm is None:
        rm = roots_and_mults(n, eta)
    mus = np.array([m for m, _ in rm])
    ws = np.array([w for _, w in rm])
    keep = mus < 60.0 * np.sqrt(max(x, 1.0)) + 60.0
    mus, ws = mus[keep], ws[keep]
    if len(mus) == 0:
        return 0.0
    return float(np.sum(ws * ive(mus, x)))


# ------------------------------------------------------------------ reference
def D_uniform(x, n, rm=None):
    """Uniform cone: mu = m/n, d_0 = 1, d = 2 for m >= 1."""
    if rm is None:
        m = np.arange(0, int(60 * np.sqrt(max(x, 1)) / n) + 60)
        rm = list(zip((m / n).tolist(), [1.0] + [2.0] * (len(m) - 1)))
    mus = np.array([m for m, _ in rm])
    ws = np.array([w for _, w in rm])
    keep = mus < 60.0 * np.sqrt(max(x, 1.0)) + 60.0
    return float(np.sum(ws[keep] * ive(mus[keep], x)))


def C_ray(Dfun, n, X, pts=4000):
    """C_ray(X) = (1/2) int_0^X [D(x) - n] dx."""
    xs = np.linspace(1e-9, X, pts)
    g = np.array([Dfun(float(t), n) for t in xs]) - n
    return float(0.5 * np.trapezoid(g, xs))


def eta_star(n):
    from scipy.optimize import brentq
    return brentq(lambda e: np.cosh(e) * np.cos(np.pi / (2 * n)) - 1.0, 1e-12, 5.0)


if __name__ == '__main__':
    print('=' * 100)
    print('C0  multiplicity rule validated against dim ker(M - I) computed directly')
    print('=' * 100)
    for n, eta in [(2, 0.3), (2, 1.0), (3, 0.5), (3, 1.0), (4, 0.7)]:
        rm = roots_and_mults(n, eta)
        taus = [np.exp(eta)] * (2 * n)
        sig = [0.0] * (2 * n)
        bad = 0
        checked = 0
        for mu, w in rm[:40]:
            d = mult(taus, sig, mu)
            checked += 1
            if abs(d - w) > 0.5:
                bad += 1
                if bad < 4:
                    print(f'   MISMATCH n={n} eta={eta} mu={mu:.6f}: rule d={w} direct d={d}')
        print(f'  n={n} eta={eta}: {checked} roots checked, {bad} mismatches')

    print()
    print('=' * 100)
    print('C1  Bessel integrand D(x) on the constant-tau family, correct multiplicities')
    print('=' * 100)
    for n, eta in [(1, 0.5), (2, 0.3), (2, 1.0), (3, 1.0), (4, 0.5), (5, 0.4)]:
        row = [D_true(x, n, eta) for x in [1.0, 5.0, 20.0, 50.0, 100.0, 300.0]]
        print(f'  n={n} eta={eta:<4} ' + '  '.join(f'{v:.9f}' for v in row)
              + f'   | D(300)-n = {row[-1]-n:+.2e}')

    print()
    print('=' * 100)
    print('C2  the integrand D(x) - n and the growth of C_ray(X)')
    print('=' * 100)
    print('  (appH eq:per-ray-bessel-sum, C_ray(X) = 1/2 int_0^X [D(x) - n] dx)')
    for n, eta in [(1, 0.0), (1, 0.5), (2, 0.0), (2, 0.3), (2, 1.0), (2, 2.0),
                   (3, 0.3), (3, 1.0), (4, 0.5), (5, 0.4)]:
        Xs = [10.0, 50.0, 200.0, 500.0, 1000.0]
        vals = [C_ray(lambda t, nn: D_true(t, nn, eta), n, X, pts=3000) for X in Xs]
        print(f'  n={n} eta={eta:<4} ' + '  '.join(f'X={X}:{v:+.6f}' for X, v in zip(Xs, vals)))
        if len(vals) > 1:
            print(f'            increments X=200->1000: {vals[-1]-vals[-2]:+.3e}   '
                  f'50->200: {vals[2]-vals[1]:+.3e}')

    print()
    print('=' * 100)
    print('C3  reference values: uniform cone (eta = 0) and the item-242 dilation family')
    print('=' * 100)
    for n in [1, 2, 3]:
        print(f'  n={n} uniform (eta=0):  C_ray = '
              f'{C_ray(lambda t, nn: D_uniform(t, nn), n, 2000.0, pts=6000):+.9f}'
              f'    appH flat-cone term (1/12)(1/n - n) = {(1.0/12.0)*(1.0/n - n):+.9f}')