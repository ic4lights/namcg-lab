"""Deterministic proof of two off-shell scalar identities over Q(theta1) (proposal 273).

For every closed nondegenerate omega (Poisson class, eta = delta, four matrix coordinates), at every point:

  (I1)  Box_G ln rho - |d ln rho|_G^2 - T_{lmn} T^{mln} + d_nu J^nu = 0
  (I2)  X + 4 R_G - 6 |d ln rho|_G^2 + 10 Box_G ln rho + 2 d_nu J^nu = 0,     X = T_{lmn} T^{lmn}

with J^nu = rho^{-1} d_mu(rho G^{mu nu}) the tree-level current and d_nu J^nu its coordinate divergence in the
matrix chart (conventions of jet2.py / identity_core.py, byte-identical copies from proposal 265).

Reduction (as in proposal 265): every term is a scalar under constant O(4) acting on chart and matrix index together,
and every term is homogeneous of weight -2 under omega -> c omega, so omega(p) = block(theta1, 1).  Every term carries
exactly two derivatives, so the residual at p is L(j2) + Q(j1) with L linear in the second jet and Q quadratic in the
first jet, with no mixed term.  Check L(e_k) = 0 on the 80 degree-3 varpi monomials (j1 = 0) and Q on the 40 degree-2
varpi monomials and all 780 pair sums (j2 = 0); Q = 0 follows by polarization.  Exact arithmetic in Q(theta1).
Teeth (one random integer direction, seed 3, with j1 and j2 both nonzero, where the residual of the true identities is still zero):
(I1) with the Y weight -1 -> -1/2, (I2) with 4R -> 3R and (I2) without the 2 dJ term must fail.

Usage: python prove_scalar_identities.py {L | Q i0 i1 | teeth | all}
"""
import sys
import time
import sympy as sp
from sympy import QQ
import jet2
t = sp.Symbol('theta1', positive=True)
K = QQ.frac_field(t)
jet2.FIELD = K
from jet2 import Basis, Geo, closed_omega, conv
from onshell2 import MON2, MON3, coeffs_to_varpi

R4 = range(4)
B = Basis(2)
th1 = K.from_sympy(t)
w0 = [[conv(0)] * 4 for _ in range(4)]
w0[0][1] = -conv(1) / th1
w0[1][0] = conv(1) / th1
w0[2][3] = -conv(1)
w0[3][2] = conv(1)
n2, n3 = 4 * len(MON2), 4 * len(MON3)
Z = conv(0)


def geo(v2, v3):
    return Geo(closed_omega(B, w0, coeffs_to_varpi(v2, v3), exact=True))


def residuals(g, need_ricci=True, wY=(-1, 1), wR=(4, 1), wdJ2=(2, 1)):
    S = lambda it: sum(it, Z)
    G = [[g.G[m][n].c[0] for n in R4] for m in R4]
    Gi = [[g.Gi[m][n].c[0] for n in R4] for m in R4]
    Th = [[g.T[a][m].c[0] for m in R4] for a in R4]
    dw = [[[g.w[m][n].d(a).c[0] for n in R4] for m in R4] for a in R4]
    Gam = g.christoffel()
    G0 = [[[Gam[a][m][n].c[0] for n in R4] for m in R4] for a in R4]
    V = [g.lnrho.d(m).c[0] for m in R4]
    H = [[g.lnrho.d(m).d(n).c[0] - S(G0[a][m][n] * V[a] for a in R4) for n in R4] for m in R4]
    Tup = [[[S(Th[A][l] * (-dw[A][m][n]) for A in R4) for n in R4] for m in R4] for l in R4]
    T = [[[S(G[l][k] * Tup[k][m][n] for k in R4) for n in R4] for m in R4] for l in R4]
    TU = [[[S(Gi[a][i] * Gi[b][j] * Gi[c][k] * T[i][j][k] for i in R4 for j in R4 for k in R4)
            for c in R4] for b in R4] for a in R4]
    X = S(T[a][b][c] * TU[a][b][c] for a in R4 for b in R4 for c in R4)
    Y = S(T[a][b][c] * TU[b][a][c] for a in R4 for b in R4 for c in R4)
    V2 = S(Gi[m][n] * V[m] * V[n] for m in R4 for n in R4)
    box = S(Gi[m][n] * H[m][n] for m in R4 for n in R4)
    divJ = S(g.J[l].d(l).c[0] for l in R4)
    r1 = box - V2 + conv(wY[0]) / conv(wY[1]) * Y + divJ
    if not need_ricci:
        return r1, None
    Ric, _ = g.ricci()
    R = S(Gi[m][n] * Ric[m][n].c[0] for m in R4 for n in R4)
    r2 = X + conv(wR[0]) / conv(wR[1]) * R - 6 * V2 + 10 * box + conv(wdJ2[0]) / conv(wdJ2[1]) * divJ
    return r1, r2


def unit(n, i):
    v = [Z] * n
    v[i] = conv(1)
    return v


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'all'
    t0 = time.time()
    bad1 = bad2 = cnt = 0
    if mode in ('all', 'L'):
        for k in range(n3):
            r1, r2 = residuals(geo([Z] * n2, unit(n3, k)))
            bad1 += (r1 != Z)
            bad2 += (r2 != Z)
            cnt += 1
        print(f'L: {cnt} linear directions; nonzero (I1) {bad1}, nonzero (I2) {bad2}  ({time.time()-t0:.0f}s)')
    if mode in ('all', 'Q'):
        i0 = int(sys.argv[2]) if len(sys.argv) > 2 else 0
        i1 = int(sys.argv[3]) if len(sys.argv) > 3 else n2
        c = b1 = b2 = 0
        for i in range(i0, i1):
            for j in range(i, n2):
                v = unit(n2, i)
                if j != i:
                    v[j] = conv(1)
                r1, r2 = residuals(geo(v, [Z] * n3))
                b1 += (r1 != Z)
                b2 += (r2 != Z)
                c += 1
        print(f'Q (i in [{i0},{i1})): {c} polarization directions; nonzero (I1) {b1}, nonzero (I2) {b2}  ({time.time()-t0:.0f}s)')
        bad1 += b1
        bad2 += b2
    if mode in ('all', 'teeth'):
        import random
        rng = random.Random(3)
        v = [conv(rng.randint(-3, 3)) for _ in range(n2)]
        v3 = [conv(rng.randint(-3, 3)) for _ in range(n3)]
        g = geo(v, v3)
        rY, _ = residuals(g, need_ricci=False, wY=(-1, 2))
        _, rR = residuals(g, wR=(3, 1))
        _, rJ = residuals(g, wdJ2=(0, 1))
        r1c, r2c = residuals(g)
        print('TEETH (I1) Y weight -1/2 residual nonzero:', rY != Z, '| (I2) 4R->3R nonzero:', rR != Z,
              '| (I2) without 2 dJ nonzero:', rJ != Z, '| controls (true weights) zero:', r1c == Z and r2c == Z)
        print('  sample tooth residual (I2, 3R):', K.to_sympy(rR))
    print(f'bad1={bad1} bad2={bad2}')
