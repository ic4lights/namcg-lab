#!/usr/bin/env python3
"""Package 295 r1, numerical tier only: first-order change of the entropy of a lattice Gaussian state restricted by
the first-order P_omega, for three cut functions with the same disc R, in the regime |b| >= lattice spacing.

Run from the repository root:  python proposals/295-a-pomega-first-order/lattice_entropy_295.py
Writes nothing.  Grid regulator (NOT B's proper-time scheme); one free scalar of mass M on a periodic square grid of
side L, spacing a, nearest-neighbour Laplacian; the fluctuation space is identified with the grid functions.
dS_cut = d/deps S(e^{eps K} P_0 e^{-eps K}) at 0 with K = [dP, P_0], dP the DK kernel kappa on pairs (y, y+b), so
d/deps P = dP at 0.  The state is held fixed (dS_state, which sees only P_0 = 1_R, is omega-independent).
"""
import sys
import numpy as np
sys.path.insert(0, 'proposals/295-a-pomega-first-order')
from verify_295 import Cut, kappa   # noqa: E402


def entropy(Xp, Pp):
    ev = np.linalg.eigvals(Xp @ Pp).real
    nu = np.sqrt(np.clip(ev, 0.25 + 1e-15, None))
    a, b = nu + 0.5, nu - 0.5
    return float(np.sum(a * np.log(a) - np.where(b > 0, b * np.log(np.where(b > 0, b, 1)), 0.0)))


def run(L, a, r0, bphys, M, theta, kinds, zeta, eps=1e-4, phase=np.pi / 2):
    N = int(round(L / a))
    xs = (np.arange(N) - N / 2 + 0.5) * a
    Y1, Y2 = np.meshgrid(xs, xs, indexing='ij')
    k = 2 * np.pi * np.fft.fftfreq(N, d=a)
    lam = (4 / a ** 2) * (np.sin(k[:, None] * a / 2) ** 2 + np.sin(k[None, :] * a / 2) ** 2) + M ** 2
    n2 = N * N
    # X = (1/2) lam^{-1/2}, Pi = (1/2) lam^{1/2} as dense matrices (FFT columns)
    E = np.eye(n2).reshape(n2, N, N)
    def apply(fac):
        F = np.fft.fft2(E, axes=(1, 2)) * fac[None]
        return np.fft.ifft2(F, axes=(1, 2)).real.reshape(n2, n2)
    X = apply(0.5 / np.sqrt(lam))
    Pi = apply(0.5 * np.sqrt(lam))
    shift = int(round(bphys / a))
    b = np.array([shift * a, 0.0])
    q = np.array([0.0, 2 * b[0] / theta])            # b = theta0 q / 2 with theta0^{12} = theta
    idx = np.arange(n2).reshape(N, N)
    out = {}
    for kind in kinds:
        cut = Cut(r0, r0, kind)
        inside = cut.inR(Y1, Y2).ravel()
        kap = kappa(cut, Y1, Y2, b, zeta, q, phase=phase)   # pair (y, y+b); A = a cos(q.y + phase)
        dP = np.zeros((n2, n2))
        i = idx.ravel()
        j = np.roll(idx, -shift, axis=0).ravel()
        dP[i, j] += kap.ravel()
        dP[j, i] += kap.ravel()
        P0 = np.diag(inside.astype(float))
        K = dP @ P0 - P0 @ dP
        Ein = np.eye(n2)[:, inside]
        dX = Ein.T @ (X @ K - K @ X) @ Ein
        dPi = Ein.T @ (Pi @ K - K @ Pi) @ Ein
        X0, Pi0 = Ein.T @ X @ Ein, Ein.T @ Pi @ Ein
        sp = entropy(X0 + eps * dX, Pi0 + eps * dPi)
        sm = entropy(X0 - eps * dX, Pi0 - eps * dPi)
        out[kind] = ((sp - sm) / (2 * eps), entropy(X0, Pi0), int(inside.sum()))
    return out


if __name__ == '__main__':
    L, r0, bphys, M, theta = 16.0, 4.5, 1.0, 0.5, 4.0
    zeta = np.array([0.0, -theta])                      # transverse: a = (1,0), zeta = theta0 a
    kinds = ('gauss', 'quartic', 'aniso')
    rows = []
    for a in (1.0, 0.5, 1.0 / 3.0):
        o = run(L, a, r0, bphys, M, theta, kinds, zeta)
        d = [o[k][0] for k in kinds]
        spread = (max(d) - min(d)) / abs(np.mean(d))
        rows.append((a, d, spread, o['gauss'][1], o['gauss'][2]))
        print('a=%.4f |b|/a=%d sites_in=%d S0=%.4f  dS_cut: %s  rel.spread %.3e'
              % (a, round(bphys / a), o['gauss'][2], o['gauss'][1], ' '.join('%s=%.6f' % (k, v) for k, v in
                                                                           zip(kinds, d)), spread))
    # gauge-direction control: zeta || b gives an omega-independent cut kernel, so dS_cut must agree exactly
    og = run(L, 0.5, r0, bphys, M, theta, kinds, np.array([1.0, 0.0]))
    dg = [og[k][0] for k in kinds]
    print('gauge control a=0.5: dS_cut %s  max abs diff %.2e'
          % (' '.join('%.6f' % v for v in dg), max(dg) - min(dg)))
    assert max(dg) - min(dg) < 1e-6 * max(1.0, abs(np.mean(dg))), 'gauge control failed'
    # symmetric control: phase 0 makes the first-order length change of the disc vanish; dS_cut must vanish too
    o0 = run(L, 0.5, r0, bphys, M, theta, kinds, zeta, phase=0.0)
    d0 = [o0[k][0] for k in kinds]
    print('reflection control (phase 0) a=0.5: dS_cut %s' % ' '.join('%.2e' % v for v in d0))
    assert max(abs(v) for v in d0) < 1e-6
    print('LATTICE RUN COMPLETE')
