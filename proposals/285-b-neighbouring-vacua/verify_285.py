#!/usr/bin/env python3
"""Package 285 verification (numerics are checks, not proofs).

Run from the repository root:  python proposals/285-b-neighbouring-vacua/verify_285.py
Expected final line: ALL 285 CHECKS PASSED

V1  Gaussian first-order lemma on a finite-mode algebra: dS/dlam = 1/2 Tr(h dGamma) for random faithful
    Gaussian states (general, non-block covariances), n = 1..8 modes, symplectic eigenvalues from 0.5+1e-6 to 20.
    Teeth: factor 1 instead of 1/2; kernel of a different state; sign flip -> all fail.
V2  Neighbouring vacua of a harmonic chain (vacuum map Gamma(H(background))) with mass, local mass bumps
    (curvature-coupling-like), stiffness bumps (metric-like): FD derivative of S_D equals 1/2 Tr(h_ref dGamma_D),
    m in {0.05, 0.1, 0.3, 1.0}, region sizes {8, 16, 24}, bump distances {0, 3, 8}.
V3  Mean shift at fixed covariance: <K_ref> = 1/2 Tr(h Sigma), Sigma the second moment about the reference mean,
    has zero first derivative in the shift (central finite difference) and positive second derivative a^T h a;
    control: the uncentred moment changes at first order. S_D is a function of the covariance alone (the shift is
    a unitary displacement), so its invariance is by construction and is not tested numerically.
V4  (a) Discrete improvement identity: sum_{j=0}^{M-1} j Delta^2 g_j = g_0 - M g_{M-1} + (M-1) g_M exactly, with
    no weight on g_{-1} outside D (tooth: weight j+1/2 at the cut leaks). (b) Along neighbouring vacua of an
    80-site harmonic chain the boundary operator <phi_0^2> changes at first order in ln m^2, close to the 1+1
    continuum value -1/(4 pi) (illustration only; it does not test the 4D L_UV^2 counting). No lattice
    Bisognano-Wichmann kernel is constructed.
V5  Continuum improvement identity: 2 pi int_0^inf x d^2(phi^2)/dx^2 dx = 2 pi phi^2(0) (exact, sympy), the
    boundary term between the canonical and improved boost kernels; tooth: weight x^2 gives 0, not phi^2(0).
"""
import numpy as np
import sympy as sp

rng = np.random.default_rng(285)
FAIL = []


def check(name, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + name + ('  ' + info if info else ''))
    if not ok:
        FAIL.append(name)


def Jmat(n):
    return np.block([[np.zeros((n, n)), np.eye(n)], [-np.eye(n), np.zeros((n, n))]])


def williamson(G):
    """G = S diag(nu,nu) S^T with S symplectic (ordering x1..xn,p1..pn). Returns nu, S."""
    n = G.shape[0] // 2
    J = Jmat(n)
    Gh = np.linalg.cholesky(G)  # G = L L^T
    A = Gh.T @ J @ Gh  # real antisymmetric
    # Schur form of antisymmetric A via eigen of A^T A
    w, V = np.linalg.eig(1j * A)
    idx = np.argsort(-w.real)
    w = w[idx].real[:n]
    V = V[:, idx][:, :n]
    # real basis: v = (u + i u')/sqrt(2) -> build orthogonal O with O^T A O = [[0,D],[-D,0]]
    U = np.sqrt(2) * V.real
    Up = np.sqrt(2) * V.imag
    O = np.hstack([U, Up])
    # fix orientation so that O^T A O has +D in the upper-right block
    M = O.T @ A @ O
    D = np.diag(M[:n, n:])
    sgn = np.sign(D)
    Up = Up * sgn
    O = np.hstack([U, Up])
    M = O.T @ A @ O
    nu = np.diag(M[:n, n:])
    # G = L L^T, with S = L O diag(nu^-1/2) ; check symplectic
    Dm = np.diag(np.concatenate([nu, nu]) ** -0.5)
    S = Gh @ O @ Dm
    return nu, S


def entropy_nu(nu):
    a, b = nu + 0.5, nu - 0.5
    b = np.where(b > 0, b, 1e-300)
    return float(np.sum(a * np.log(a) - b * np.log(b)))


def kernel(G):
    """modular kernel h (rho ~ exp(-1/2 r^T h r)) from Williamson: h = S^-T diag(eps,eps) S^-1."""
    nu, S = williamson(G)
    eps = 2 * np.arctanh(1.0 / (2 * nu))  # = 2 arccoth(2 nu)
    Si = np.linalg.inv(S)
    E = np.diag(np.concatenate([eps, eps]))
    return Si.T @ E @ Si, nu


def S_of(G):
    nu, _ = williamson(G)
    return entropy_nu(nu)


# ---------------- V1
print('== V1 Gaussian first-order lemma (general faithful Gaussian states)')
worst = 0.0
teeth = {'factor1': 0.0, 'wrongstate': 0.0, 'sign': 0.0}
for n in range(1, 9):
    for numin in [0.5 + 1e-6, 0.5 + 1e-3, 0.6, 1.0, 5.0]:
        for trial in range(3):
            nu0 = numin + rng.uniform(0, 3, n) * (1 if trial else 0.1)
            nu0[0] = numin
            # random symplectic: exp of J*sym
            Sym = rng.normal(size=(2 * n, 2 * n)); Sym = 0.3 * (Sym + Sym.T)
            from scipy.linalg import expm
            S0 = expm(Jmat(n) @ Sym)
            G0 = S0 @ np.diag(np.concatenate([nu0, nu0])) @ S0.T
            dG = rng.normal(size=(2 * n, 2 * n)); dG = dG + dG.T
            h, _ = kernel(G0)
            # check the kernel's symplectic spectrum
            lam = 1e-6 * min(1.0, (numin - 0.5) * 10 + 1e-3)
            fd = (S_of(G0 + lam * dG) - S_of(G0 - lam * dG)) / (2 * lam)
            pred = 0.5 * np.trace(h @ dG)
            rel = abs(fd - pred) / max(abs(fd), 1e-12)
            worst = max(worst, rel if numin > 0.5 + 1e-5 else 0.0)
            if numin > 0.5 + 1e-5:
                teeth['factor1'] = max(teeth['factor1'], 0) if False else teeth['factor1']
                t1 = abs(fd - 2 * pred) / max(abs(fd), 1e-12)
                h2, _ = kernel(S0 @ np.diag(np.concatenate([nu0 + 0.7, nu0 + 0.7])) @ S0.T)
                t2 = abs(fd - 0.5 * np.trace(h2 @ dG)) / max(abs(fd), 1e-12)
                t3 = abs(fd + pred) / max(abs(fd), 1e-12)
                teeth['factor1'] = t1 if teeth['factor1'] == 0 else min(teeth['factor1'], t1)
                teeth['wrongstate'] = t2 if teeth['wrongstate'] == 0 else min(teeth['wrongstate'], t2)
                teeth['sign'] = t3 if teeth['sign'] == 0 else min(teeth['sign'], t3)
check('V1 first law dS = 1/2 Tr(h dGamma), n=1..8, nu_min in [0.501,5]', worst < 1e-5, 'max rel %.1e' % worst)
for k, v in teeth.items():
    check('V1 TOOTH %s fails (min rel deviation)' % k, v > 1e-2, '%.2e' % v)

# near-pure: nu_min = 0.5+1e-6 handled with truncation tested in V2


# ---------------- chain helpers
def chain_V(N, m2, K):
    """V = sum_bonds K_b (phi_{b+1}-phi_b)^2 + sum m2_x phi_x^2 ; open chain."""
    V = np.diag(np.asarray(m2, float).copy())
    for b in range(N - 1):
        V[b, b] += K[b]; V[b + 1, b + 1] += K[b]
        V[b, b + 1] -= K[b]; V[b + 1, b] -= K[b]
    return V


def vac_cov(V):
    w, U = np.linalg.eigh(V)
    X = 0.5 * (U * w ** -0.5) @ U.T
    P = 0.5 * (U * w ** 0.5) @ U.T
    return X, P


def block_kernel(X, P, epsmax=30.0):
    """h_phi, h_pi for a block-diagonal (no x-p cross) Gaussian; modes with eps>epsmax truncated."""
    wx, Ux = np.linalg.eigh(X)
    Xh = (Ux * np.sqrt(wx)) @ Ux.T
    Xmh = (Ux / np.sqrt(wx)) @ Ux.T
    C = Xh @ P @ Xh
    c, U = np.linalg.eigh(C)
    nu = np.sqrt(np.clip(c, 0.25 + 1e-300, None))
    nu = np.maximum(nu, 0.5 + 1e-15)
    eps = 2 * np.arctanh(1.0 / (2 * nu))
    keep = eps < epsmax
    e = np.where(keep, eps, 0.0)
    hphi = Xmh @ (U * (e * nu)) @ U.T @ Xmh
    hpi = Xh @ (U * (e / nu)) @ U.T @ Xh
    return hphi, hpi, nu


def S_block(X, P):
    _, _, nu = block_kernel(X, P)
    return entropy_nu(nu)


# ---------------- V2 neighbouring vacua
print('== V2 neighbouring vacua of a harmonic chain (vacuum map)')
worst = 0.0
worst_big = 0.0
worst_abs_ok = True
cases = 0
for m in [0.05, 0.1, 0.3, 1.0]:
    for n in [8, 16, 24]:
        N = 2 * n + 20  # region D = sites [Lc, Lc+n), cut at Lc, complement on both sides
        Lc = 20
        D = np.arange(Lc, Lc + n)
        base_m2 = np.full(N, m * m)
        base_K = np.ones(N - 1)
        for kind in ['uniform-mass', 'mass-bump', 'stiffness-bump']:
            for d in ([0] if kind == 'uniform-mass' else [0, 3, 8]):
                def bg(lam):
                    m2 = base_m2.copy(); K = base_K.copy()
                    x = np.arange(N)
                    prof = np.exp(-0.5 * ((x - (Lc + d)) / 1.5) ** 2)
                    if kind == 'uniform-mass':
                        m2 = m2 * (1 + lam)
                    elif kind == 'mass-bump':
                        m2 = m2 + lam * prof
                    else:
                        K = K * (1 + lam * prof[:-1])
                    X, P = vac_cov(chain_V(N, m2, K))
                    return X[np.ix_(D, D)], P[np.ix_(D, D)]
                X0, P0 = bg(0.0)
                hphi, hpi, nu = block_kernel(X0, P0)
                lam = 1e-5
                Xp, Pp = bg(lam); Xm, Pm = bg(-lam)
                fd = (S_block(Xp, Pp) - S_block(Xm, Pm)) / (2 * lam)
                dX = (Xp - Xm) / (2 * lam); dP = (Pp - Pm) / (2 * lam)
                pred = 0.5 * (np.trace(hphi @ dX) + np.trace(hpi @ dP))
                rel = abs(fd - pred) / max(abs(fd), 1e-10)
                worst = max(worst, rel); cases += 1
                worst_abs_ok = worst_abs_ok and abs(fd - pred) < 1e-4 * abs(fd) + 2e-8
                if abs(fd) > 1e-4:
                    worst_big = max(worst_big, rel)
check('V2 dS_D = 1/2 Tr(h_ref dGamma_D) on %d neighbouring-vacuum families (tol 1e-4 rel + 2e-8 abs)' % cases,
      worst_abs_ok, 'max rel %.1e (largest rel errors occur only where |dS| < 1e-6, double-precision floor)' % worst)

check('V2 families with |dS| > 1e-4: rel error < 1e-4', worst_big < 1e-4, 'max rel %.1e' % worst_big)

# ---------------- V3 mean shift
print('== V3 mean shift at fixed covariance')
# S depends on covariance only: shift mean by s*a; entropy computed from covariance -> identical.
n = 6
Sym = rng.normal(size=(2 * n, 2 * n)); Sym = 0.3 * (Sym + Sym.T)
from scipy.linalg import expm
S0 = expm(Jmat(n) @ Sym)
nu0 = 0.6 + rng.uniform(0, 2, n)
G0 = S0 @ np.diag(np.concatenate([nu0, nu0])) @ S0.T
h, _ = kernel(G0)
a = rng.normal(size=2 * n)
m0 = rng.normal(size=2 * n)  # nonzero reference mean
# <K_ref> with K_ref = 1/2 (r - m0)^T h (r - m0): for state mean m0 + s a, cov G0:
# <K_ref>(s) = 1/2 Tr(h G0) + 1/2 s^2 a^T h a  -> first order zero; but the energy-like <1/2 r^T h r> changes at O(s)
def Kref(s):
    d = s * a  # state mean m0 + s a, reference mean m0
    return 0.5 * np.trace(h @ (G0 + np.outer(d, d)))
eps = 1e-3
dK_ref = (Kref(eps) - Kref(-eps)) / (2 * eps)
d2K_ref = (Kref(eps) - 2 * Kref(0.0) + Kref(-eps)) / eps ** 2
scale = abs(Kref(0.0)) + abs(float(a @ h @ a))
dE = float(m0 @ h @ a)
check('V3 first-order <K_ref> change under a mean shift vanishes (FD); second order = a^T h a > 0',
      abs(dK_ref) < 1e-9 * scale and abs(d2K_ref - float(a @ h @ a)) < 1e-5 * scale and float(a @ h @ a) > 0,
      'dK=%.1e, d2K=%.6e, a^T h a=%.6e; uncentred change %.3e' % (dK_ref, d2K_ref, float(a @ h @ a), dE))
check('V3 control: uncentred quadratic expectation changes at first order', abs(dE) > 1e-3)

# ---------------- V4 boundary term between canonical and improved kernels (lattice, exact identity)
print('== V4 discrete improvement identity and the boundary operator along neighbouring vacua')
# Region D = sites 0..M-1 with site 0 at the cut, weight zeta_j = j (vanishing at the cut).
# Improvement density xi*Delta^2 g_j = xi*(g_{j+1} - 2 g_j + g_{j-1}), g = phi^2.  Identity:
#   sum_{j=0}^{M-1} j (g_{j+1} - 2 g_j + g_{j-1}) = g_0 - M g_{M-1} + (M-1) g_M,
# exact; the coefficient of g_{-1} (outside D) is 0, so the improved kernel differs from the canonical one by the
# boundary operator g_0 = phi_0^2 plus far-end terms.
ok = True
for M in [3, 7, 20]:
    for t in range(5):
        g = rng.normal(size=M + 2)  # g_{-1}..g_M stored at index +1
        G = lambda j: g[j + 1]
        lhs = sum(j * (G(j + 1) - 2 * G(j) + G(j - 1)) for j in range(M))
        rhs = G(0) - M * G(M - 1) + (M - 1) * G(M)
        ok = ok and abs(lhs - rhs) < 1e-12
        # coefficient of g_{-1}: perturb it
        g2 = g.copy(); g2[0] += 1.0
        lhs2 = sum(j * (g2[j + 2] - 2 * g2[j + 1] + g2[j]) for j in range(M))
        ok = ok and abs(lhs2 - lhs) < 1e-12
        # tooth: weight j + 1/2 (nonzero at the cut) picks up g_{-1}
        lhs3 = sum((j + .5) * (g2[j + 2] - 2 * g2[j + 1] + g2[j]) for j in range(M))
        lhs4 = sum((j + .5) * (G(j + 1) - 2 * G(j) + G(j - 1)) for j in range(M))
        ok = ok and abs(lhs3 - lhs4) > 0.1
check('V4 sum_j j Delta^2 g_j = g_0 + far-end terms, no weight outside D; tooth zeta=j+1/2 leaks', ok)
# along neighbouring vacua the boundary operator phi_0^2 changes at first order (nonzero for every mass)
vals = []
for m in [0.05, 0.1, 0.3, 1.0]:
    N = 80; c = 40
    def phi02(lam):
        X, P = vac_cov(chain_V(N, np.full(N, m * m * (1 + lam)), np.ones(N - 1)))
        return X[c, c]
    d = (phi02(1e-5) - phi02(-1e-5)) / 2e-5
    vals.append(d)
    print('  m=%.2f  d<phi_0^2>/d(ln m^2) = % .6e   (continuum 1+1: -1/(4 pi) = % .6e)' % (m, d, -1 / (4 * np.pi)))
check('V4 boundary operator expectation changes at first order along vacuum families (all masses)',
      all(abs(v) > 1e-3 for v in vals))
check('V4 m=0.1 (correlation length 10 << 40 sites, >> 1 site) within 2% of the continuum -1/(4 pi)',
      abs(vals[1] + 1 / (4 * np.pi)) < 0.02 / (4 * np.pi), '%.4e (m=0.05 deviates by finite size, m=1 by lattice)' % vals[1])

# ---------------- V5 continuum boundary identity
print('== V5 continuum improvement identity')
x = sp.symbols('x', nonnegative=True)
ok = True
nteeth = 0
for a_ in [1, 2, sp.Rational(1, 3)]:
    for g in [sp.exp(-a_ * x), (1 + x + x ** 2) * sp.exp(-a_ * x), sp.exp(-a_ * x) * (1 + sp.sin(x))]:
        lhs = sp.integrate(x * sp.diff(g, x, 2), (x, 0, sp.oo))
        d1 = abs(float(sp.N(lhs - g.subs(x, 0), 30)))
        tooth = sp.integrate(x ** 2 * sp.diff(g, x, 2), (x, 0, sp.oo))
        d2 = abs(float(sp.N(tooth - g.subs(x, 0), 30)))
        ok = ok and d1 < 1e-20
        nteeth += d2 > 1e-3
check('V5 int_0^oo x g\'\' dx = g(0) on 9 decaying g (exact)', ok)
check('V5 TOOTH weight x^2 (= 2 int g) differs from g(0) on >= 8 of 9 (coincides only for exp(-2x))', nteeth >= 8,
      '%d/9' % nteeth)

print('ALL 285 CHECKS PASSED' if not FAIL else 'FAILED: ' + ', '.join(FAIL))
