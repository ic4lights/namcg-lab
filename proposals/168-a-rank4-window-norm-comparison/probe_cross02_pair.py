# probe_cross02_pair.py -- item 168: verify the r02 split residual over the coordinate
# window equals exactly the pair cross term 2 r_* <W(x20), W(u1 x20)> (drift orthogonal
# to both real summands), hence equals the closed residual quoted in the payload.
# The w-integral is exact: int_{|w|<=t} (gL w1 - r beta w2)^2 d2w = pi t^4 (gL^2+r^2 beta^2)/4.
# The u-integral is done by Gauss-Legendre in rho and trapezoid in phi (smooth periodic).
# Run: python -I -u scripts/run_capped.py --timeout 300 -- python -I -u proposals/168-a-rank4-window-norm-comparison/probe_cross02_pair.py
import math

def pair_cross(r, s, ell, t, nrho=400, nphi=2000):
    # nodes
    xg, wg = [], []
    # Gauss-Legendre on [0,s] via numpy
    import numpy as np
    xn, wn = np.polynomial.legendre.leggauss(nrho)
    rho = 0.5 * s * (xn + 1.0)
    wrho = 0.5 * s * wn
    phi = (np.arange(nphi) + 0.5) * (2 * math.pi / nphi)
    R, P = np.meshgrid(rho, phi, indexing='ij')
    U1 = R * np.cos(P)
    U2 = R * np.sin(P)
    al = r + U1
    D = al * al + U2 * U2
    gL = r * U1 + U1 * U1 + U2 * U2
    integ = R * U1 * (gL * gL + r * r * U2 * U2) / D**3
    Iu = float((integ * wrho[:, None] * (2 * math.pi / nphi)).sum())
    return 2 * r * (math.pi * t**4 / 4) * Iu / (4 * math.pi**2 * ell**2)

def closed(r, s, ell, t):
    L = math.log(r * r / (r * r - s * s))
    return r * r * t**4 * (s * s * (2 * r * r - 3 * s * s) - 2 * (r * r - s * s)**2 * L) / (8 * ell**2 * (r * r - s * s)**2)

worst = 0.0
for (r, s, ell, t) in [(7.0, 7/3, 2.5, 0.4), (5.0, 2.0, 0.05, 0.1),
                       (10.0, 3.0, 1.5, 5.0), (3.0, 1.0, 0.25, 0.75)]:
    a, b = pair_cross(r, s, ell, t), closed(r, s, ell, t)
    rel = abs(a - b) / max(abs(b), 1e-300)
    worst = max(worst, rel)
    print(f'r={r} s={s} ell={ell} t={t}: pair={a:.15e} closed={b:.15e} rel={rel:.3e}')
print('worst rel =', worst)
print('PROBE RESULT:', 'PASS' if worst < 1e-12 else 'FAIL')
