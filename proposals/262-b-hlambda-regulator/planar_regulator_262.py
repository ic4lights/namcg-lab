#!/usr/bin/env python3
"""Item 262: planar shell, 3+1 free scalar, two different UV regulators.
The entropy of a half-space per unit area depends on the regulator at order 1/a^2 (the coefficient of the
Lambda^2 term is regulator-dependent: the content of the proper-time-limit hypothesis), whereas the mutual
information of the two half-spaces separated by delta >> a agrees between regulators and scales as delta^-2.

Reduction (Casini-Mazzitelli-Teste sec. 2, dimensional reduction): per transverse momentum p a 1+1 chain of mass^2
w_perp(p)^2 + mu^2.  Regulator R1: nearest-neighbour chain, transverse momenta in the disc |p| < pi with p^2.
Regulator R2: next-nearest (O(a^4)) chain, transverse lattice dispersion 4 sin^2(px/2) + 4 sin^2(py/2) on the
Brillouin zone.  Chain sites 0..2L+d-1 (Dirichlet ends); A = [0, L), B = [L+d, 2L+d); entangling points at
L - 1/2 and L + d - 1/2, effective separation d - c (c ~ 1 site, as in mi_radial_262.py).
Usage: python planar_regulator_262.py [--quick]
"""
import sys
import numpy as np

QUICK = '--quick' in sys.argv
mu2 = 1e-4
L = 200 if QUICK else 250


def S_sub(X, P, idx):
    ev = np.linalg.eigvals(X[np.ix_(idx, idx)] @ P[np.ix_(idx, idx)]).real
    nu = np.sqrt(np.clip(ev, 0.25, None))
    a, b = nu + 0.5, nu - 0.5
    bl = np.where(b > 1e-14, b * np.log(np.where(b > 1e-14, b, 1.0)), 0.0)
    return float((a * np.log(a) - bl).sum())


def chain_K(N, m2, reg):
    if reg == 1:
        K = np.diag(np.full(N, 2.0 + m2)) - np.diag(np.ones(N - 1), 1) - np.diag(np.ones(N - 1), -1)
    else:
        K = (np.diag(np.full(N, 30.0)) - 16 * (np.diag(np.ones(N - 1), 1) + np.diag(np.ones(N - 1), -1))
             + (np.diag(np.ones(N - 2), 2) + np.diag(np.ones(N - 2), -2))) / 12.0 + m2 * np.eye(N)
    return K


def per_mode(m2, d, reg):
    N = 2 * L + d
    w, U = np.linalg.eigh(chain_K(N, m2, reg))
    X = 0.5 * (U / np.sqrt(w)) @ U.T
    P = 0.5 * (U * np.sqrt(w)) @ U.T
    A = list(range(L))
    B = list(range(L + d, N))
    sA = S_sub(X, P, A)
    return sA, sA + S_sub(X, P, B) - S_sub(X, P, A + B)


def entropy_area(reg, n_p, d=8):
    """half-space entropy per unit area: UV dominated, full transverse zone (R1 disc |p|<pi, R2 Brillouin zone)"""
    if reg == 1:
        x, wq = np.polynomial.legendre.leggauss(n_p)
        p = 0.5 * np.pi * (x + 1)
        wts = 0.5 * np.pi * wq * p / (2 * np.pi)  # d^2p/(2pi)^2 = p dp / (2 pi)
        w2 = p ** 2
    else:
        q = (np.arange(n_p) + 0.5) * np.pi / n_p  # midpoint grid on [0, pi], quarter zone, times 4
        PX, PY = np.meshgrid(q, q)
        w2 = (4 * np.sin(PX / 2) ** 2 + 4 * np.sin(PY / 2) ** 2).ravel()
        wts = np.full(w2.shape, 4 * (np.pi / n_p) ** 2 / (2 * np.pi) ** 2)
    S, cache = 0.0, {}
    for wi, m in zip(wts, w2):
        key = round(m, 12)
        if key not in cache:
            cache[key] = per_mode(m + mu2, d, reg)[0]
        S += wi * cache[key]
    return S


def mi_area(reg, d, n_p=40, n_phi=6):
    """MI per unit area: the integrand is exponentially small for p >> 1/d, so integrate |p| < pmax = min(12/d, 3)
    in polar coordinates (Gauss-Legendre in p and, for the lattice dispersion of R2, in the angle on [0, pi/4]
    doubled by the symmetry px <-> py)"""
    pmax = min(12.0 / d, 3.0)
    x, wq = np.polynomial.legendre.leggauss(n_p)
    p = 0.5 * pmax * (x + 1)
    wp = 0.5 * pmax * wq
    I = 0.0
    if reg == 1:
        for pi_, wi in zip(p, wp):
            I += wi * pi_ / (2 * np.pi) * per_mode(pi_ ** 2 + mu2, d, reg)[1]
    else:
        y, wy = np.polynomial.legendre.leggauss(n_phi)
        ph = 0.125 * np.pi * (y + 1)
        wph = 0.125 * np.pi * wy
        for pi_, wi in zip(p, wp):
            for f, wf in zip(ph, wph):
                w2 = 4 * np.sin(pi_ * np.cos(f) / 2) ** 2 + 4 * np.sin(pi_ * np.sin(f) / 2) ** 2
                I += wi * wf * 2 * 4 * pi_ / (2 * np.pi) ** 2 * per_mode(w2 + mu2, d, reg)[1]
    return I


def main():
    ds = [8, 16]
    n1 = 40 if QUICK else 64
    n2 = 12 if QUICK else 18
    S = {1: entropy_area(1, n1), 2: entropy_area(2, n2)}
    I = {(reg, d): mi_area(reg, d) for reg in (1, 2) for d in ds}
    for reg in (1, 2):
        for d in ds:
            print('reg R%d d=%2d  S_A/area = %.5f   I/area = %.6e   d^2 I/area = %.5f' % (reg, d, S[reg], I[(reg, d)], d * d * I[(reg, d)]))
    relS = abs(S[1] - S[2]) / max(S[1], S[2])
    print('half-space entropy per area differs between regulators by %.1f%%' % (100 * relS))
    rel = {d: abs(I[(1, d)] - I[(2, d)]) / I[(1, d)] for d in ds}
    for d in ds:
        print('d=%d: MI per area differs between regulators by %.2f%%' % (d, 100 * rel[d]))
    print('P1 entropy area coefficient is regulator-dependent (> 10%%): %s' % ('PASS' if relS > 0.10 else 'FAIL'))
    print('P2 MI per area agrees between regulators at d=%d (< 2%%) and the gap shrinks with d: %s'
          % (ds[-1], 'PASS' if rel[ds[-1]] < 0.02 and rel[ds[-1]] < rel[ds[0]] else 'FAIL'))
    # P3 cross-check against the radial lattice of mi_radial_262.py: its shell {j <= R-d/2}, {j >= R+d/2} leaves
    # d-1 sites between the regions, this chain leaves d; so radial d_r <-> planar d_r - 1, and the radial
    # area coefficient per unit area is kappa_{d_r}/d_r^2 (alpha/(4 pi)).  The value of kappa itself is not quoted:
    # the infrared mass mu enters at relative order (mu delta)^2 ln(mu delta) [CMT eq. (12), d = 4].
    import re as _re
    rad = open('mi_radial_262.out', encoding='utf-8').read()
    kr = {int(m.group(1)): float(m.group(2)) for m in _re.finditer(r'd=\s*(\d+)  sym: kappa_d=(\d\.\d+)', rad)}
    ok3 = True
    for dr in (8, 10):
        dp = dr - 1
        Ip = mi_area(1, dp)
        Ir = kr[dr] / dr ** 2
        dev = abs(Ip - Ir) / Ir
        ok3 &= dev < 0.03
        print('planar d=%d I/area = %.5e ; radial d=%d (same site gap) kappa_d/d^2 = %.5e ; relative difference %.2f%%'
              % (dp, Ip, dr, Ir, 100 * dev))
    print('P3 planar dimensional reduction agrees with the radial l-sum at equal site gap (< 3%%): %s' % ('PASS' if ok3 else 'FAIL'))

if __name__ == '__main__':
    main()
