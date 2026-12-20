"""Exploratory computation for item 241 (per-ray area-response coefficient).

Settles, before the proposal is written:
  (E1) the uniform Bessel-sum identity  C(n,a) = (1/2) int_0^inf dx [e^{-x} sum_m I_{|m+a|/n}(x) - n]
       = B_2(a)/(2n) - n/12  (the manuscript's verified constant-term formula, reproduced independently);
  (E2) the per-ray monodromy roots: for sampled Wronskian-conserving ray data, the roots mu of
       tr M(mu) = 2, M = (P J_{2n-1})...(P J_0), P the arc transfer across one gap of length ell=pi;
       check (i) the uniform reduction mu = m/n (item-240 C2), (ii) root reality (self-adjointness:
       roots on the real or imaginary axes), (iii) the n=2 period-2 half-circle reduction
       tr M = (tr Q)^2 - 2 with Q = (P J_1)(P J_0) (item-240 C4);
  (E3) the per-ray cone constant C_per-ray = (1/2) int dx [e^{-x} sum_k I_{|mu_k|}(x) - n] and its
       uniform reduction to (1/12)(1/n - n).

Conventions (item-240 certified class): flat cone of total angle 2 pi n, rays chi_j = j*pi,
j = 0..2n-1, ell = pi; jumps u+ = tau_j u-, u'+ = tau_j^{-1}(u' + sigma_j u);
J_j = [[tau_j, 0],[sigma_j/tau_j, 1/tau_j]] (det 1); the ODE on each arc is -u'' = mu^2 u,
so the arc transfer (data (u,u') at chi_j^+ -> chi_{j+1}^-) is
P = [[cos(mu ell), sin(mu ell)/mu],[-mu sin(mu ell), cos(mu ell)]] (det 1).
Single-valued solutions <=> 1 is an eigenvalue of M <=> tr M = 2 (det M = 1).
"""
import numpy as np
from scipy.special import ive
from scipy.integrate import quad

np.seterr(all='ignore')


def J(tau, sigma):
    return np.array([[tau, 0.0], [sigma / tau, 1.0 / tau]])


def P(mu, ell=np.pi):
    if abs(mu) < 1e-14:
        c = 1.0
        s = ell
    else:
        c = np.cos(mu * ell)
        s = np.sin(mu * ell) / mu
    return np.array([[c, s], [-mu * mu * s, c]])


def monodromy_trace(mu, taus, sigmas, ell=np.pi):
    """tr M(mu), M = (P J_{2n-1})...(P J_0), applied to the data vector (u, u')."""
    n2 = len(taus)  # = 2n rays
    M = np.eye(2, dtype=complex)
    for j in range(n2):
        M = P(mu, ell) @ J(taus[j], sigmas[j]) @ M
    return np.trace(M)


def monodromy_Q(mu, taus, sigmas, ell=np.pi):
    """half-circle product Q = (P J_{n-1})...(P J_0) for period-n data (n = n2//2)."""
    n = len(taus) // 2
    Q = np.eye(2, dtype=complex)
    for j in range(n):
        Q = P(mu, ell) @ J(taus[j], sigmas[j]) @ Q
    return Q


def roots_trace2(taus, sigmas, kmax=40, ell=np.pi):
    """Roots mu of tr M(mu) = 2 near the free lattice m/n, m = -kmax..kmax, by Newton."""
    n = len(taus) // 2
    out = []
    for m in range(-kmax, kmax + 1):
        x = m / n + 1e-9
        for _ in range(200):
            f = monodromy_trace(x, taus, sigmas, ell) - 2.0
            h = 1e-6
            fp = (monodromy_trace(x + h, taus, sigmas, ell)
                  - monodromy_trace(x - h, taus, sigmas, ell)) / (2 * h)
            if abs(fp) < 1e-15:
                break
            step = f / fp
            x = x - step
            if abs(step) < 1e-13:
                break
        out.append(x)
    return np.array(out)


def C_bessel_sum(nus, n, X=120.0, M=4000):
    """(1/2) int_0^inf dx [e^{-x} sum I_{nu}(x) - n] for a list of Bessel orders nus (|mu|)."""
    nus = np.abs(np.asarray(nus, dtype=float))

    def f(x):
        if x < 1e-12:
            return 0.5 * (np.sum(ive(nus, x)) - n)
        return 0.5 * (np.sum(ive(nus, x)) - n)

    pts = [0.25, 0.5, 1, 2, 4, 8, 16, 32]
    edges = [0.0] + pts + [X]
    tot = 0.0
    for lo, hi in zip(edges[:-1], edges[1:]):
        v, _ = quad(f, lo, hi, limit=400)
        tot += v
    return tot


def B2(a):
    return a * a - a + 1.0 / 6.0


if __name__ == '__main__':
    print('=== E1: uniform Bessel-sum identity (independent reproduction) ===')
    for n, a in [(1.0, 0.0), (2.0, 0.0), (0.5, 0.0), (2.0, 0.3), (1.0, 0.5), (3.0, 0.25)]:
        ms = np.arange(-800, 801)
        nus = np.abs(ms + a) / n
        Cnum = C_bessel_sum(nus, n)
        Cpred = B2(a % 1.0) / (2 * n) - n / 12.0
        print(f'n={n:4.1f} a={a:4.2f}  numeric={Cnum: .10f}  predicted={Cpred: .10f}  diff={Cnum-Cpred: .2e}')

    print()
    print('=== E2: per-ray monodromy roots ===')
    # uniform data: roots must be the free lattice m/n
    n = 2
    taus = [1.0] * (2 * n)
    sigmas = [0.0] * (2 * n)
    r = roots_trace2(taus, sigmas, kmax=8)
    print('uniform n=2 roots (should be m/2):')
    print(np.round(r.real, 10))
    print('max |Im|:', np.max(np.abs(r.imag)))

    # non-uniform period-2 data, small perturbation
    for (t0, t1, s0, s1) in [(1.1, 0.9, 0.1, -0.1), (1.05, 0.95, 0.0, 0.2), (0.9, 1.1, -0.2, 0.1)]:
        taus = [t0, t1, t0, t1]
        sigmas = [s0, s1, s0, s1]
        r = roots_trace2(taus, sigmas, kmax=6)
        print(f'data tau=({t0},{t1}) sigma=({s0},{s1}): roots')
        print(np.round(r.real, 8))
        print('  max|Im|:', np.max(np.abs(r.imag)), ' tr M check (residual):',
              np.max(np.abs(np.array([monodromy_trace(x, taus, sigmas) - 2 for x in r]))))

    print()
    print('=== E2b: n=2 half-circle reduction tr M = (tr Q)^2 - 2 ===')
    for (t0, t1, s0, s1) in [(1.1, 0.9, 0.1, -0.1), (1.0, 1.0, 0.3, -0.2)]:
        taus = [t0, t1, t0, t1]
        sigmas = [s0, s1, s0, s1]
        for mu in [0.37, 0.9, 1.3]:
            M = monodromy_trace(mu, taus, sigmas)
            Q = monodromy_Q(mu, taus, sigmas)
            tQ = np.trace(Q)
            print(f'mu={mu}: tr M={M.real: .10f}  (tr Q)^2-2={(tQ**2-2).real: .10f}  diff={abs(M-(tQ**2-2)):.2e}')

    print()
    print('=== E3: per-ray cone constant and uniform reduction ===')
    n = 2
    # uniform: roots m/2
    ms = np.arange(-800, 801)
    nus = np.abs(ms) / n
    C_unif = C_bessel_sum(nus, n)
    print(f'uniform n=2: C = {C_unif: .10f}   predicted (1/12)(1/n-n) = {(1/12)*(1/n-n): .10f}')
    # non-uniform: roots of tr M = 2
    taus = [1.1, 0.9, 1.1, 0.9]
    sigmas = [0.1, -0.1, 0.1, -0.1]
    r = roots_trace2(taus, sigmas, kmax=300)
    # keep roots with small |Im|
    rr = r[np.abs(r.imag) < 1e-8]
    print(f'non-uniform n=2: {len(rr)} real roots in [-150,150]; C_per-ray = {C_bessel_sum(rr.real, n): .10f}')