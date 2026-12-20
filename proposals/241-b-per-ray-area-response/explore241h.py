"""Exploratory part 8: two-sided regularization of the per-ray heat-trace constant.

The per-ray Bessel sum Sigma_{mu_k>0} ive(mu_k,x) approaches n like n - I_0(x)
(the uniform cone has a root at mu=0 -- the constant angular mode -- which the
generic per-ray data does not).  The bare integral diverges like -sqrt(X)/sqrt(2pi).
Regularization: keep the I_0(x) term (the 2D half-line/Dirichlet heat-trace log
divergence that the uniform cone's 0-mode supplies) as an explicit reference, i.e.
compute the finite difference

    C_reg = (1/2) * int_0^X dx [ e^{-x} ( I_0(x) + Sigma_{mu_k>0} ive(mu_k,x) ) - (n+1) ]

whose X -> infinity limit exists, because I_0(x) ~ 1/sqrt(2 pi x) cancels the
1/sqrt(x) tail of the per-ray sum.  Equivalently: the per-ray constant minus the
cone constant equals the finite difference of the two convergent integrals.

Also checks: (a) the uniform case reduces to (1/12)(1/n - n) with the same
regularization; (b) eps-continuity to the uniform cone; (c) the leading
sqrt(X)/sqrt(2pi) divergence coefficient is exactly 1/sqrt(2pi) * (number of
missing I_0 terms), confirming the mechanism.
"""
import numpy as np
from scipy.special import ive
from scipy.integrate import quad
from scipy.optimize import brentq

np.seterr(all='ignore')


def Pm_batch(mu, ell=np.pi):
    mu = np.asarray(mu, dtype=float)
    c = np.cos(mu * ell)
    s = np.where(np.abs(mu) < 1e-13, ell, np.sin(mu * ell) / np.where(mu == 0, 1.0, mu))
    G = np.empty((mu.shape[0], 2, 2))
    G[:, 0, 0] = c
    G[:, 0, 1] = s
    G[:, 1, 0] = -mu * mu * s
    G[:, 1, 1] = c
    return G


def Jm(tau, sigma):
    return np.array([[tau, 0.0], [sigma / tau, 1.0 / tau]])


def trM_grid(mu, taus, sigmas, ell=np.pi):
    mu = np.asarray(mu, dtype=float)
    P = Pm_batch(mu, ell)
    M = np.broadcast_to(np.eye(2), (mu.shape[0], 2, 2)).copy()
    for j in range(len(taus)):
        M = M @ Jm(taus[j], sigmas[j])
        M = np.matmul(P, M)
    return M[:, 0, 0].real + M[:, 1, 1].real


def scan_roots(taus, sigmas, xlo, xhi, spacing):
    grid = np.arange(xlo, xhi + spacing, spacing)
    vals = trM_grid(grid, taus, sigmas) - 2.0
    idx = np.where(np.sign(vals[:-1]) * np.sign(vals[1:]) < 0)[0]
    out = []
    for i in idx:
        out.append(brentq(lambda x: float(trM_grid([x], taus, sigmas)[0] - 2.0),
                          grid[i], grid[i + 1], xtol=1e-14, rtol=8.9e-16))
    return np.array(sorted(out))


def bessel_sum_reg(nus, mults, n, X, add_I0=False, add_ref=0.0):
    """(1/2) int_0^X [ sum_k mult_k*ive(nu_k,x) + (I0(x) if add_I0) - n - add_ref ] dx."""
    nus = np.asarray(nus, dtype=float)
    mults = np.asarray(mults, dtype=float)

    def f(x):
        val = np.sum(mults * ive(nus, x)) - n - add_ref
        if add_I0:
            val += ive(0.0, x)
        return 0.5 * val

    pts = [0.25, 0.5, 1, 2, 4, 8, 16, 32, 64, 128, 256]
    edges = [0.0] + [p for p in pts if p < X] + [X]
    tot = 0.0
    for lo, hi in zip(edges[:-1], edges[1:]):
        v, _ = quad(f, lo, hi, limit=800)
        tot += v
    return tot


print('=== divergence coefficient check: C(X) ~ -sqrt(X)/sqrt(2 pi) ===')
taus = [1.1, 0.9, 1.1, 0.9]
sigmas = [0.1, -0.1, 0.1, -0.1]
r = scan_roots(taus, sigmas, -300, 300, 0.001)
pos = np.sort(r[r > 1e-10])
for X in [100.0, 400.0, 900.0, 1600.0]:
    C = bessel_sum_reg(pos, np.ones(len(pos)), 2, X)
    pred = -np.sqrt(X) / np.sqrt(2 * np.pi)
    print(f'  X={X:6.1f}: C(X)={C: .6f}   -sqrt(X)/sqrt(2pi)={pred: .6f}   diff={C - pred: .6f}')

print()
print('=== regularized C_reg with I_0 reference (n=2 samples) ===')
samples = [
    (1.1, 0.9, 0.1, -0.1),
    (1.05, 0.95, 0.0, 0.2),
    (0.9, 1.1, -0.2, 0.1),
    (1.2, 0.8, 0.3, -0.3),
]
for (t0, t1, s0, s1) in samples:
    taus = [t0, t1, t0, t1]
    sigmas = [s0, s1, s0, s1]
    r = scan_roots(taus, sigmas, -300, 300, 0.001)
    pos = np.sort(r[r > 1e-10])
    C80 = bessel_sum_reg(pos, np.ones(len(pos)), 2, 80.0, add_I0=True)
    C150 = bessel_sum_reg(pos, np.ones(len(pos)), 2, 150.0, add_I0=True)
    C300 = bessel_sum_reg(pos, np.ones(len(pos)), 2, 300.0, add_I0=True)
    print(f'  tau=({t0},{t1}) sig=({s0},{s1}): C_reg(80)={C80: .8f} C_reg(150)={C150: .8f} '
          f'C_reg(300)={C300: .8f}  (stable to {abs(C300 - C150):.1e})')

print()
print('=== uniform reduction with the SAME regularization ===')
for nn in [1.0, 2.0, 3.0]:
    ms = np.arange(-1200, 1201)
    nus = np.abs(ms) / nn
    mults = np.ones(len(ms))
    # uniform: roots include 0 (mult 1).  add_I0 would double-count it, so use
    # add_I0=False but the 0 root is already in the lattice; the uniform sum -> n
    # exponentially, so no regularization needed.  Use plain integral:
    C150 = bessel_sum_reg(nus, mults, nn, 150.0, add_I0=False)
    pred = (1 / 12) * (1 / nn - nn)
    print(f'  n={nn}: C(150)={C150: .10f}  pred={pred: .10f}  diff={C150 - pred: .2e}')

print()
print('=== eps-continuity to uniform cone, regularized, sigma scaled with eps ===')
for eps in [0.2, 0.1, 0.05]:
    taus = [1 + eps, 1 - eps, 1 + eps, 1 - eps]
    sigmas = [0.1 * eps / 0.1, -0.1 * eps / 0.1, 0.1 * eps / 0.1, -0.1 * eps / 0.1]
    sigmas = [0.1, -0.1, 0.1, -0.1]
    taus = [1 + eps, 1 - eps, 1 + eps, 1 - eps]
    r = scan_roots(taus, sigmas, -300, 300, 0.001)
    pos = np.sort(r[r > 1e-10])
    C150 = bessel_sum_reg(pos, np.ones(len(pos)), 2, 150.0, add_I0=True)
    print(f'  eps={eps}: C_reg={C150: .8f}')

print()
print('=== eps-continuity with sigma -> 0 too (true uniform limit) ===')
for eps in [0.2, 0.1, 0.05]:
    taus = [1 + eps, 1 - eps, 1 + eps, 1 - eps]
    sigmas = [0.1 * eps, -0.1 * eps, 0.1 * eps, -0.1 * eps]
    r = scan_roots(taus, sigmas, -300, 300, 0.001)
    pos = np.sort(r[r > 1e-10])
    C150 = bessel_sum_reg(pos, np.ones(len(pos)), 2, 150.0, add_I0=True)
    print(f'  eps={eps}: C_reg={C150: .10f}  (uniform -0.125, diff {C150 + 0.125: .2e})')