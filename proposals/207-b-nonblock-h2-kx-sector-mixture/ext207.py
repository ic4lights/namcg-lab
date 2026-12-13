"""Item 207 extensions on jets: spinor lift trace, Ricci scalar of a diagonal metric."""
import sympy as sp
from jet207 import Rg, K, mul, inv, D, trunc
from geom207 import Bup

R = range(4)


def gamma_trace_table():
    """T[m][n][a][b] = tr(gamma^{mn} gamma^{ab}), gamma^{mn} = [gamma^m, gamma^n]/2, Euclidean
    Hermitian gammas {gamma^m, gamma^n} = 2 delta (chiral basis built from Pauli matrices)."""
    s1 = sp.Matrix([[0, 1], [1, 0]]); s2 = sp.Matrix([[0, -sp.I], [sp.I, 0]])
    s3 = sp.Matrix([[1, 0], [0, -1]]); I2 = sp.eye(2)
    kron = lambda A, B: sp.Matrix(sp.BlockMatrix([[A[i, j]*B for j in range(2)] for i in range(2)]))
    g = [kron(s1, s1), kron(s1, s2), kron(s1, s3), kron(s2, I2)]
    for a in R:
        for b in R:
            assert g[a]*g[b] + g[b]*g[a] == (2*sp.eye(4) if a == b else sp.zeros(4, 4)), 'Clifford'
    gmn = [[(g[a]*g[b] - g[b]*g[a])/2 for b in R] for a in R]
    T = [[[[sp.nsimplify((gmn[m][n]*gmn[a][b]).trace()) for b in R] for a in R] for n in R] for m in R]
    return T


def trbetabeta(Th, G, T):
    """tr(beta_s beta^s), beta^s = 1/4 gamma^{mn} Theta^{rs} d_r Theta_{mn} (eta = delta)."""
    B = Bup(Th)
    out = Rg.zero
    for s in R:
        for u in R:
            for m in R:
                for n in R:
                    for a in R:
                        for b in R:
                            c = T[m][n][a][b]
                            if c != 0:
                                out += Rg(K(sp.Rational(c)/16))*mul(G[s][u], B[s][m][n], B[u][a][b])
    return trunc(out)


def ricci_scalar_diag(G, Gi):
    """R for a diagonal metric G on jets; Gamma^a_{bc} from first derivatives."""
    Gam = [[[trunc(Rg(K(1)/2)*mul(Gi[a][a], D(G[a][b], c) + D(G[a][c], b)
                                      - (D(G[b][c], a)))) for c in R] for b in R] for a in R]
    Ric = 0
    for b in R:
        for d in R:
            if b != d:
                continue
            r = Rg.zero
            for a in R:
                r += D(Gam[a][b][d], a) - D(Gam[a][b][a], d)
                for e in R:
                    r += mul(Gam[a][a][e], Gam[e][b][d]) - mul(Gam[a][d][e], Gam[e][b][a])
            Ric += mul(Gi[b][b], r)
    return trunc(Ric)


def torsion_invariants(f, bb, G, Gi):
    """Coframe e^A_mu = omega_{mu A} (eta = delta), Weitzenboeck torsion
    T^l_{mn} = e_A^l (d_m e^A_n - d_n e^A_m); returns (T_{lmn}T^{lmn}, T_{lmn}T^{mln})."""
    om = [[Rg.zero]*4 for _ in R]
    om[0][1], om[1][0] = -f, f
    om[2][3], om[3][2] = -bb, bb
    e = [[om[m][A] for m in R] for A in R]           # e[A][m] = e^A_m
    # inverse frame E[A][l] = e_A^l : (om^{-1})[A][l]; om is block antisymmetric
    ein = [[Rg.zero]*4 for _ in R]
    ein[0][1], ein[1][0] = inv(f), -inv(f)
    ein[2][3], ein[3][2] = inv(bb), -inv(bb)
    for A in R:
        for B_ in R:
            s = sum((mul(e[A][m], ein[B_][m]) for m in R), Rg.zero)
            assert s == (Rg.one if A == B_ else Rg.zero), 'frame inverse'
    Tu = [[[sum((mul(ein[A][l], D(e[A][n], m) - D(e[A][m], n)) for A in R), Rg.zero)
            for n in R] for m in R] for l in R]       # T^l_{mn}
    Td = [[[sum((mul(G[l][k], Tu[k][m][n]) for k in R), Rg.zero) for n in R] for m in R] for l in R]
    TU = [[[mul(Gi[m][m], Gi[n][n], Tu[l][m][n]) for n in R] for m in R] for l in R]  # T^{l m n}
    TT = sum((mul(Td[l][m][n], TU[l][m][n]) for l in R for m in R for n in R), Rg.zero)
    TTp = sum((mul(Td[l][m][n], TU[m][l][n]) for l in R for m in R for n in R), Rg.zero)
    return trunc(TT), trunc(TTp)
