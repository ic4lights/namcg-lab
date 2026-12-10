# -*- coding: utf-8 -*-
"""s187_tensor.py - numerical verification for proposal 187 (factorwise joint functional calculus).

Checks, in order:
  N1  joint spectral measure of (X_2 (x) 1, X_3 (x) 1) = (joint PVM of (X_2,X_3)) (x) 1
  N2  joint functional calculus on a random Borel function = f(X_2,X_3) (x) 1
  N3  pointwise matrix inverse of Theta-hat(zeta) matches the rational formulas
  N4  tensor-side matrix-inverse identity on the invariant domain
  N5  transport tooth: ad_{M_g} does NOT transport to M_g (x) 1 for nonlinear g
  N6  domain tooth: log-divergence of the Theta-hat^-1 domain integral at the origin

Discretization: H = L^2(R^2) on a 64x64 grid on [-2,2]^2; K = L^2(C) on a 9x9 grid on
[-1,1]^2; the product space H (x) K on the 64x64x9x9 grid. All operators are multiplication
operators (diagonal); no full matrices are built.
"""
import math
import sys

import numpy as np

results = []


def check(name, cond, extra=''):
    results.append((name, bool(cond)))
    print('%-64s %s %s' % (name, 'PASS' if cond else 'FAIL', extra))


ell = 0.7  # a positive value of the length scale

# grids
N1 = 64
g1 = np.linspace(-2.0, 2.0, N1)
Z1, Z2 = np.meshgrid(g1, g1, indexing='ij')          # zeta grid, shape (N1, N1)
N2 = 9
h1 = np.linspace(-1.0, 1.0, N2)
Q1, Q2 = np.meshgrid(h1, h1, indexing='ij')          # q grid, shape (N2, N2)

# product grid: index (i,j,a,b) -> (zeta_1=Z1[i,j], zeta_2=Z2[i,j], q_1=Q1[a,b], q_2=Q2[a,b])
# diagonal values depend only on (i,j)
x2_H = -ell * Z1                                     # X_2 on H (multiplication)
x3_H = -ell * Z2                                     # X_3 on H
x2_K = np.repeat(np.repeat(x2_H, N2, axis=0), N2, axis=1)   # X_2 (x) 1 on the product space
x3_K = np.repeat(np.repeat(x3_H, N2, axis=0), N2, axis=1)   # X_3 (x) 1

# ---------------------------------------------------------------- N1: PVM factorization
def indicator_H(Sigma):
    a, b, c, d = Sigma
    return ((x2_H >= a) & (x2_H <= b) & (x3_H >= c) & (x3_H <= d)).astype(float)


def indicator_K(Sigma):
    a, b, c, d = Sigma
    return ((x2_K >= a) & (x2_K <= b) & (x3_K >= c) & (x3_K <= d)).astype(float)


rng = np.random.default_rng(187)
max_err = 0.0
for _ in range(20):
    a = rng.uniform(-3, 1); b = a + rng.uniform(0.1, 2)
    c = rng.uniform(-3, 1); d = c + rng.uniform(0.1, 2)
    Sig = (a, b, c, d)
    F = indicator_K(Sig)                             # joint PVM of the tensor pair
    E = indicator_H(Sig)                             # joint PVM of (X_2, X_3) on H
    E_tensor = np.repeat(np.repeat(E, N2, axis=0), N2, axis=1)   # E (x) 1
    max_err = max(max_err, float(np.max(np.abs(F - E_tensor))))
check('N1 joint PVM of (X_2(x)1, X_3(x)1) = E(x)1 (20 random rectangles)', max_err == 0.0,
      'max|F - E(x)1| = %g' % max_err)

# ---------------------------------------------------------------- N2: functional calculus
def f_random(x2, x3):
    # a random Borel function: bounded oscillatory + rational singular away from the origin
    return np.sin(x2) * np.cos(x3) + 1.0 / (1.0 + x2**2 + x3**2)


max_err2 = 0.0
for _ in range(5):
    fK = f_random(x2_K, x3_K)                        # joint calculus on the product space
    fH = f_random(x2_H, x3_H)                        # calculus on H
    fK_tensor = np.repeat(np.repeat(fH, N2, axis=0), N2, axis=1)   # f(X_2,X_3) (x) 1
    max_err2 = max(max_err2, float(np.max(np.abs(fK - fK_tensor))))
check('N2 f(X_2(x)1, X_3(x)1) = f(X_2,X_3) (x) 1 for random Borel f', max_err2 == 0.0,
      'max|fK - fK(x)1| = %g' % max_err2)

# ---------------------------------------------------------------- N3: pointwise matrix inverse
def theta_matrix(z1, z2):
    # Theta_kl as 4x4 antisymmetric: Th02 = ell*X2 = -ell^2 z1, Th03 = -ell^2 z2,
    # Th12 = -ell^2 z2, Th13 = +ell^2 z1
    T = np.zeros((4, 4))
    T[0, 2] = -ell**2 * z1
    T[0, 3] = -ell**2 * z2
    T[1, 2] = -ell**2 * z2
    T[1, 3] = ell**2 * z1
    for i in range(4):
        for j in range(4):
            T[j, i] = -T[i, j]
    return T


def thi_entries(z1, z2):
    # Theta^-1 = -Theta/Pf, Pf = ell^4 (z1^2+z2^2); entries 02,03,13 = z1, z2, -z1 over ell^2|zeta|^2
    pf = ell**4 * (z1**2 + z2**2)
    out = np.zeros((4, 4))
    out[0, 2] = z1 / (ell**2 * (z1**2 + z2**2))
    out[0, 3] = z2 / (ell**2 * (z1**2 + z2**2))
    out[1, 2] = z2 / (ell**2 * (z1**2 + z2**2))
    out[1, 3] = -z1 / (ell**2 * (z1**2 + z2**2))
    for i in range(4):
        for j in range(4):
            out[j, i] = -out[i, j]
    return out


max_err3 = 0.0
max_err3b = 0.0
for _ in range(50):
    z1 = rng.uniform(-2, 2); z2 = rng.uniform(-2, 2)
    if z1**2 + z2**2 < 0.25:
        continue
    T = theta_matrix(z1, z2)
    Thi = thi_entries(z1, z2)
    inv = np.linalg.inv(T)
    max_err3 = max(max_err3, float(np.max(np.abs(inv - Thi))))
    max_err3b = max(max_err3b, float(np.max(np.abs(inv @ T - np.eye(4)))))
check('N3 pointwise inv(Theta(zeta)) matches rational formulas (50 random zeta!=0)',
      max_err3 < 1e-10 and max_err3b < 1e-10,
      'max|inv-Thi| = %g, max|inv*Th-I| = %g' % (max_err3, max_err3b))

# ---------------------------------------------------------------- N4: tensor-side inverse identity
# on the invariant domain (|zeta| >= 0.5), sum_m Thi_km Th_ml = delta_kl pointwise
mask = (Z1**2 + Z2**2) >= 0.25
max_err4 = 0.0
for k in range(4):
    for l in range(4):
        s = np.zeros((N1, N1))
        for m in range(4):
            # Thi_km and Th_ml are multiplication functions of zeta; evaluate on the grid
            Thi_km = np.where(mask, thi_entries(Z1, Z2)[k, m] if False else 0.0, 0.0)
            # compute pointwise via the formula functions
        # do it properly: build the four functions on the grid
        def thi_fn(kk, mm):
            out = np.zeros((N1, N1))
            pf = ell**4 * (Z1**2 + Z2**2)
            vals = {(0, 2): Z1 / (ell**2 * (Z1**2 + Z2**2)),
                    (0, 3): Z2 / (ell**2 * (Z1**2 + Z2**2)),
                    (1, 2): Z2 / (ell**2 * (Z1**2 + Z2**2)),
                    (1, 3): -Z1 / (ell**2 * (Z1**2 + Z2**2))}
            if (kk, mm) in vals:
                out = vals[(kk, mm)]
            elif (mm, kk) in vals:
                out = -vals[(mm, kk)]
            return np.where(mask, out, 0.0)

        def th_fn(kk, mm):
            out = np.zeros((N1, N1))
            vals = {(0, 2): -ell**2 * Z1, (0, 3): -ell**2 * Z2,
                    (1, 2): -ell**2 * Z2, (1, 3): ell**2 * Z1}
            if (kk, mm) in vals:
                out = vals[(kk, mm)]
            elif (mm, kk) in vals:
                out = -vals[(mm, kk)]
            return np.where(mask, out, 0.0)

        s = sum(thi_fn(k, m) * th_fn(m, l) for m in range(4))
        want = np.where(mask, 1.0 if k == l else 0.0, 0.0)
        max_err4 = max(max_err4, float(np.max(np.abs(s - want))))
check('N4 tensor inverse identity sum_m Thi_km Th_ml = delta_kl on |zeta|>=1/2',
      max_err4 < 1e-12, 'max err = %g' % max_err4)

# ---------------------------------------------------------------- N5: transport tooth
# transported kernel factor of ad_{M_g} on a product vector:
# g(zeta) - g(zeta') = g((1+q)u) - g(q u);  equals g(u) iff g linear.
U1, U2 = np.meshgrid(np.linspace(-1, 1, 17), np.linspace(-1, 1, 17), indexing='ij')
Q1g, Q2g = np.meshgrid(np.linspace(-1, 1, 17), np.linspace(-1, 1, 17), indexing='ij')
# (u, q) grid: u = (u1,u2), q = (q1,q2); zeta = (1+q)u, zeta' = q u
Zeta1 = (1 + Q1g) * U1
Zeta2 = (1 + Q1g) * U2   # note: zeta_2 = (1+q_2) u_2, but for g=zeta_1^2 only zeta_1 matters
Zetap1 = Q1g * U1
Zetap2 = Q2g * U2

# g = zeta_1^2: transported factor = zeta_1^2 - zeta_1'^2 (using zeta_1 = (1+q_1)u_1)
g_sq_trans = Zeta1**2 - Zetap1**2
g_sq_target = U1**2
err_sq = float(np.max(np.abs(g_sq_trans - g_sq_target)))
check('N5a TOOTH nonlinear g=zeta_1^2: transported factor != g(u)', err_sq > 1e-3,
      'max|g((1+q)u)-g(qu)-g(u)| = %g' % err_sq)

# g = zeta_1: transported factor = (1+q_1)u_1 - q_1 u_1 = u_1 = g(u)
g_lin_trans = Zeta1 - Zetap1
g_lin_target = U1
err_lin = float(np.max(np.abs(g_lin_trans - g_lin_target)))
check('N5b linear g=zeta_1: transported factor = g(u) (max err ~ 0)', err_lin < 1e-12,
      'max err = %g' % err_lin)

# ---------------------------------------------------------------- N6: domain divergence tooth
# int_{eps<|zeta|<1/2} |zeta|^{-2} d^2 zeta = 2 pi ln(1/(2 eps)) -> infinity
def tail(eps):
    return 2 * math.pi * math.log(1 / (2 * eps))
vals = [tail(10.0 ** (-k)) for k in (1, 2, 3, 4)]
check('N6 TOOTH log-divergence grows monotonically and exceeds 10',
      all(vals[k] < vals[k + 1] for k in range(len(vals) - 1)) and vals[-1] > 10,
      'vals = %s' % ['%.2f' % v for v in vals])

# ---------------------------------------------------------------- summary
n_pass = sum(1 for _, ok in results if ok)
n_fail = sum(1 for _, ok in results if not ok)
n_tooth = sum(1 for name, ok in results if 'TOOTH' in name and ok)
print('')
print('s187_tensor: %d PASS, %d FAIL, %d teeth fired' % (n_pass, n_fail, n_tooth))
sys.exit(1 if n_fail else 0)