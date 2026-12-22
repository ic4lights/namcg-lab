"""Generic residual Ric - RHS of the identity (I2-cov) at x = 0, for Fraction or sympy-field jets (proposal 265)."""
import jet2
from jet2 import conv

R4 = range(4)


def residual(g, coeffs=(1, 4, -1, 2, -1, 2, -1, 1, 1, 1, -1, 1)):
    """coeffs = (n1,d1, n2,d2, n4,d4, n5,d5, nj,dj, nw,dw): rational weights of T1, T2, T4, T5, T J, omega dJ terms.
    Default is the identity: +1/4, -1/2, -1/2, -1, +1, -1.  Returns the 4x4 matrix Ric - RHS at 0."""
    c1, c2, c4, c5, cj, cw = [conv(coeffs[2 * i]) / conv(coeffs[2 * i + 1]) for i in range(6)]
    Ric, Gam = g.ricci()
    Ric = [[Ric[m][n].c[0] for n in R4] for m in R4]
    G = [[g.G[m][n].c[0] for n in R4] for m in R4]
    Gi = [[g.Gi[m][n].c[0] for n in R4] for m in R4]
    Th = [[g.T[a][m].c[0] for m in R4] for a in R4]
    w = [[g.w[m][n].c[0] for n in R4] for m in R4]
    dw = [[[g.w[m][n].d(a).c[0] for n in R4] for m in R4] for a in R4]
    G0 = [[[Gam[a][m][n].c[0] for n in R4] for m in R4] for a in R4]
    V = [g.lnrho.d(m).c[0] for m in R4]
    zero = conv(0)
    H = [[g.lnrho.d(m).d(n).c[0] - sum((G0[a][m][n] * V[a] for a in R4), zero) for n in R4] for m in R4]
    J = [g.J[l].c[0] for l in R4]
    dJ = [[g.J[l].d(m).c[0] for l in R4] for m in R4]
    S = lambda it: sum(it, zero)
    Tup = [[[S(Th[A][l] * (-dw[A][m][n]) for A in R4) for n in R4] for m in R4] for l in R4]
    T = [[[S(G[l][k] * Tup[k][m][n] for k in R4) for n in R4] for m in R4] for l in R4]

    def raise_idx(T3, pos):
        out = [[[zero] * 4 for _ in R4] for _ in R4]
        for i in R4:
            for j in R4:
                for k in R4:
                    if pos == 0:
                        out[i][j][k] = S(Gi[i][q] * T3[q][j][k] for q in R4)
                    elif pos == 1:
                        out[i][j][k] = S(Gi[j][q] * T3[i][q][k] for q in R4)
                    else:
                        out[i][j][k] = S(Gi[k][q] * T3[i][j][q] for q in R4)
        return out
    Tu_bc = raise_idx(raise_idx(T, 1), 2)
    Tu_ab = raise_idx(raise_idx(T, 0), 1)
    Tu_ac = raise_idx(raise_idx(T, 0), 2)
    half = conv(1) / conv(2)

    def dJw(a, n_):
        return S(dw[a][b][n_] * J[b] + w[b][n_] * dJ[a][b] for b in R4)
    out = [[zero] * 4 for _ in R4]
    for m in R4:
        for n in R4:
            t1 = S(T[m][a][b] * Tu_bc[n][a][b] for a in R4 for b in R4)
            t2 = S(T[a][b][m] * Tu_ab[a][b][n] for a in R4 for b in R4)
            t4 = S(T[a][m][b] * Tu_ac[b][n][a] + T[a][n][b] * Tu_ac[b][m][a] for a in R4 for b in R4) * half
            t5 = S(Tu_bc[m][a][b] * T[a][n][b] + Tu_bc[n][a][b] * T[a][m][b] for a in R4 for b in R4) * half
            tj = S(T[m][n][l] * J[l] + T[n][m][l] * J[l] for l in R4) * half
            wj = S(w[m][a] * dJw(a, n) + w[n][a] * dJw(a, m) for a in R4) * half
            rhs = -H[m][n] + c1 * t1 + c2 * t2 + c4 * t4 + c5 * t5 + cj * tj + cw * wj
            out[m][n] = Ric[m][n] - rhs
    return out
