"""Exact (Fraction) verification of the nonlinear Ricci identity at random rational jets (proposal 265).

Identity (I2-cov), Poisson limit, any closed nondegenerate omega, Euclidean, eta = delta:
  R_{mn} = -nabla_m nabla_n ln rho
           + 1/4 T_{m a b} T_n^{a b} - 1/2 T_{a b m} T^{a b}_n
           - 1/2 sym( T_{a m b} T^{b}_n^{a} ) - sym( T_m^{a b} T_{a n b} )
           + sym( T_{m n l} J^l ) - sym( omega_{m a} d_a ( omega_{b n} J^b ) )
with T^lam_{mn} = Theta^{A lam} T^A_{mn}, T^A_{mn} = -d_A omega_{mn} (Weitzenboeck torsion of e^A_m = omega_{m A}),
J^n = rho^{-1} d_m (rho G^{mn}).  Indices raised/lowered with G except where delta is written (a in omega_{m a} d_a).
"""
import random
import sys
from fractions import Fraction as F
import sympy as sp
from jet2 import Basis, Jet, Geo, closed_omega
from onshell2 import MON2, MON3, coeffs_to_varpi

R4 = range(4)


def mat_inv(M):
    Mi = sp.Matrix(M).inv()
    return [[F(int(sp.fraction(Mi[i, j])[0]), int(sp.fraction(Mi[i, j])[1])) for j in R4] for i in R4]


def check(seed, pert=None, verbose=False):
    rng = random.Random(seed)
    while True:
        w0 = [[F(0)] * 4 for _ in R4]
        for i in R4:
            for j in range(i + 1, 4):
                v = F(rng.randint(-20, 20), rng.randint(1, 6))
                w0[i][j], w0[j][i] = v, -v
        if sp.Matrix(w0).det() != 0:
            break
    v2 = [F(rng.randint(-20, 20), rng.randint(1, 6)) for _ in range(4 * len(MON2))]
    v3 = [F(rng.randint(-20, 20), rng.randint(1, 6)) for _ in range(4 * len(MON3))]
    B = Basis(2)
    g = Geo(closed_omega(B, w0, coeffs_to_varpi(v2, v3), exact=True))
    Ric, Gam = g.ricci()
    Ric = [[Ric[m][n].c[0] for n in R4] for m in R4]
    G = [[g.G[m][n].c[0] for n in R4] for m in R4]
    Gi = [[g.Gi[m][n].c[0] for n in R4] for m in R4]
    Th = [[g.T[a][m].c[0] for m in R4] for a in R4]
    w = [[g.w[m][n].c[0] for n in R4] for m in R4]
    dw = [[[g.w[m][n].d(a).c[0] for n in R4] for m in R4] for a in R4]  # dw[a][m][n] = d_a w_mn
    G0 = [[[Gam[a][m][n].c[0] for n in R4] for m in R4] for a in R4]
    V = [g.lnrho.d(m).c[0] for m in R4]
    H = [[g.lnrho.d(m).d(n).c[0] - sum(G0[a][m][n] * V[a] for a in R4) for n in R4] for m in R4]
    J = [g.J[l].c[0] for l in R4]
    dJ = [[g.J[l].d(m).c[0] for l in R4] for m in R4]  # d_m J^l
    # torsion
    Tup = [[[sum(Th[A][l] * (-dw[A][m][n]) for A in R4) for n in R4] for m in R4] for l in R4]
    T = [[[sum(G[l][k] * Tup[k][m][n] for k in R4) for n in R4] for m in R4] for l in R4]
    # T with indices raised: Tr[l][m][n] = G^{la}G^{mb}G^{nc} T_abc
    def raise_idx(T3, pos):
        out = [[[F(0)] * 4 for _ in R4] for _ in R4]
        for i in R4:
            for j in R4:
                for k in R4:
                    s = F(0)
                    for q in R4:
                        if pos == 0:
                            s += Gi[i][q] * T3[q][j][k]
                        elif pos == 1:
                            s += Gi[j][q] * T3[i][q][k]
                        else:
                            s += Gi[k][q] * T3[i][j][q]
                    out[i][j][k] = s
        return out
    Tu_bc = raise_idx(raise_idx(T, 1), 2)   # T_m^{ab}
    Tu_ab = raise_idx(raise_idx(T, 0), 1)   # T^{ab}_m
    Tu_ac = raise_idx(raise_idx(T, 0), 2)   # T^{a}_m^{c}
    S = [[F(0)] * 4 for _ in R4]
    for m in R4:
        for n in R4:
            t1 = sum(T[m][a][b] * Tu_bc[n][a][b] for a in R4 for b in R4)
            t2 = sum(T[a][b][m] * Tu_ab[a][b][n] for a in R4 for b in R4)
            t4 = sum(T[a][m][b] * Tu_ac[b][n][a] + T[a][n][b] * Tu_ac[b][m][a] for a in R4 for b in R4) / 2
            t5 = sum(Tu_bc[m][a][b] * T[a][n][b] + Tu_bc[n][a][b] * T[a][m][b] for a in R4 for b in R4) / 2
            tj = sum(T[m][n][l] * J[l] + T[n][m][l] * J[l] for l in R4) / 2
            # d_a (w_{b n} J^b) = dw[a][b][n] J^b + w_{b n} d_a J^b
            def dJw(a, n_):
                return sum(dw[a][b][n_] * J[b] + w[b][n_] * dJ[a][b] for b in R4)
            wj = sum(w[m][a] * dJw(a, n) + w[n][a] * dJw(a, m) for a in R4) / 2
            S[m][n] = -H[m][n] + F(1, 4) * t1 - F(1, 2) * t2 - F(1, 2) * t4 - t5 + tj - wj
    diff = max(abs(Ric[m][n] - S[m][n]) for m in R4 for n in R4)
    size = max(abs(Ric[m][n]) for m in R4 for n in R4)
    return diff, size, S, Ric


if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    for s in range(n):
        d, size, _, _ = check(1000 + s)
        print(f'seed {1000+s}: max|Ric - RHS| = {d}  (max|Ric| ~ {float(size):.3e})')
