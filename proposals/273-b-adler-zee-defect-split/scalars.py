"""Pointwise scalar invariants at x = 0 of a closed-omega jet (proposal 273).

Conventions are those of jet2.py / identity_core.py (proposal 265, byte-identical copies):
  T^A_{mu nu} = -d_A omega_{mu nu},  T_{l mu nu} = G_{l k} Theta^{A k} T^A_{mu nu},
  X = T_{lmn} T^{lmn},  Y = T_{lmn} T^{mln},  V_m = d_m ln rho,  V2 = G^{mn} V_m V_n,
  box = G^{mn}(d_m d_n ln rho - Gamma^a_{mn} V_a),  R = G^{mn} Ric_{mn},
  Vt_m = G^{ln} T_{l m n} (torsion trace),  W2 = |d vartheta - vartheta V|^2_G (Moser paragraph).
"""
import jet2
from jet2 import conv

R4 = range(4)


def invariants(g):
    Ric, Gam = g.ricci()
    zero = conv(0) if g.ex else 0.0
    S = lambda it: sum(it, zero)
    Ric = [[Ric[m][n].c[0] for n in R4] for m in R4]
    G = [[g.G[m][n].c[0] for n in R4] for m in R4]
    Gi = [[g.Gi[m][n].c[0] for n in R4] for m in R4]
    Th = [[g.T[a][m].c[0] for m in R4] for a in R4]
    dw = [[[g.w[m][n].d(a).c[0] for n in R4] for m in R4] for a in R4]
    G0 = [[[Gam[a][m][n].c[0] for n in R4] for m in R4] for a in R4]
    V = [g.lnrho.d(m).c[0] for m in R4]
    H = [[g.lnrho.d(m).d(n).c[0] - S(G0[a][m][n] * V[a] for a in R4) for n in R4] for m in R4]
    Tup = [[[S(Th[A][l] * (-dw[A][m][n]) for A in R4) for n in R4] for m in R4] for l in R4]
    T = [[[S(G[l][k] * Tup[k][m][n] for k in R4) for n in R4] for m in R4] for l in R4]
    # fully raised
    TU = [[[S(Gi[a][i] * Gi[b][j] * Gi[c][k] * T[i][j][k] for i in R4 for j in R4 for k in R4)
            for c in R4] for b in R4] for a in R4]
    X = S(T[a][b][c] * TU[a][b][c] for a in R4 for b in R4 for c in R4)
    Y = S(T[a][b][c] * TU[b][a][c] for a in R4 for b in R4 for c in R4)
    R = S(Gi[m][n] * Ric[m][n] for m in R4 for n in R4)
    V2 = S(Gi[m][n] * V[m] * V[n] for m in R4 for n in R4)
    box = S(Gi[m][n] * H[m][n] for m in R4 for n in R4)
    Vt = [S(Gi[l][n] * T[l][m][n] for l in R4 for n in R4) for m in R4]
    Vt2 = S(Gi[m][n] * Vt[m] * Vt[n] for m in R4 for n in R4)
    VtV = S(Gi[m][n] * Vt[m] * V[n] for m in R4 for n in R4)
    th = g.vartheta
    th0 = th.c[0]
    dth = [th.d(m).c[0] for m in R4]
    u = [dth[m] - th0 * V[m] for m in R4]
    W2 = S(Gi[m][n] * u[m] * u[n] for m in R4 for n in R4)
    J = [g.J[l].c[0] for l in R4]
    return dict(R=R, X=X, Y=Y, V2=V2, box=box, Vt2=Vt2, VtV=VtV, W2=W2, J=J,
                Ric=Ric, G=G, Gi=Gi, T=T, TU=TU, V=V, H=H)
