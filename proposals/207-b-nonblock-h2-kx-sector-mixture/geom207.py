"""Item 207 geometry on jets: Theta, omega, G, rho, E_s, B^sigma, tr(B B), X, tr E_v (direct), Schouten."""
from jet207 import Rg, K, mul, inv, D, at, trunc

R = range(4)
HALF, QUART = Rg(K(1)/2), Rg(K(1)/4)


def fields(f, bb):
    Th = [[Rg.zero]*4 for _ in R]
    Th[0][1], Th[1][0] = inv(f), -inv(f)
    Th[2][3], Th[3][2] = inv(bb), -inv(bb)
    om = [[Rg.zero]*4 for _ in R]
    om[0][1], om[1][0] = -f, f
    om[2][3], om[3][2] = -bb, bb
    for a in R:
        for c in R:
            s = sum((mul(om[a][k], Th[k][c]) for k in R), Rg.zero)
            assert s == (Rg.one if a == c else Rg.zero), 'omega Theta != 1'
    G = [[sum((mul(om[a][k], om[c][k]) for k in R), Rg.zero) for c in R] for a in R]
    for a in R:
        for c in R:
            if a != c:
                assert G[a][c] == Rg.zero, 'G not block diagonal'
    Gi = [[inv(G[a][a]) if a == c else Rg.zero for c in R] for a in R]
    rho = mul(f, bb)
    sqrtG = mul(rho, rho)
    assert sqrtG == mul(f, f, bb, bb), 'sqrt G != f^2 b^2'
    return Th, G, Gi, rho, sqrtG


def dlog(rho):
    ir = inv(rho)
    return [mul(D(rho, m), ir) for m in R]


def E_scalar(G, Gi, rho, sqrtG):
    """E_s = -1/2 Box_G ln rho + 1/4 |d ln rho|_G^2."""
    g = dlog(rho)
    box = mul(inv(sqrtG), sum((D(mul(sqrtG, Gi[m][n], g[n]), m) for m in R for n in R), Rg.zero))
    grad2 = sum((mul(Gi[m][n], g[m], g[n]) for m in R for n in R), Rg.zero)
    return trunc(-HALF*box + QUART*grad2)


def Bup(Th):
    """(B^sigma)^mu_nu = Theta^{r sigma} d_r Theta^{mu nu} (eta = delta)."""
    return [[[sum((mul(Th[r][s], D(Th[m][n], r)) for r in R), Rg.zero) for n in R] for m in R] for s in R]


def trBB(Th, G):
    B = Bup(Th)
    return sum((mul(G[s][u], B[s][m][n], B[u][n][m]) for s in R for u in R for m in R for n in R), Rg.zero)


def Xeta(Th):
    return sum((mul(D(Th[m][n], r), D(Th[m][n], r)) for r in R for m in R for n in R), Rg.zero)


def trEv_direct(Th, G, Gi, rho, sqrtG):
    """tr E_v, E = nabla_s w^s + w_s w^s, w_s = -1/2 d_s ln rho 1 + B_s; fibre index internal."""
    g = dlog(rho)
    B = Bup(Th)
    I4 = [[Rg.one if m == n else Rg.zero for n in R] for m in R]
    wup = [[[trunc(-HALF*sum((mul(Gi[s][u], g[u]) for u in R), Rg.zero)*I4[m][n]) + B[s][m][n]
             for n in R] for m in R] for s in R]
    wdn = [[[sum((mul(G[s][u], wup[u][m][n]) for u in R), Rg.zero) for n in R] for m in R] for s in R]
    div = mul(inv(sqrtG), sum((D(mul(sqrtG, wup[s][m][m]), s) for s in R for m in R), Rg.zero))
    quad = sum((mul(wdn[s][m][n], wup[s][n][m]) for s in R for m in R for n in R), Rg.zero)
    trB = [sum((B[s][m][m] for m in R), Rg.zero) for s in R]
    return trunc(div + quad), trB


def schouten(Th):
    out = {}
    for a in R:
        for b in R:
            for c in R:
                out[(a, b, c)] = sum((mul(Th[a][r], D(Th[b][c], r)) + mul(Th[b][r], D(Th[c][a], r))
                                      + mul(Th[c][r], D(Th[a][b], r)) for r in R), Rg.zero)
    return out
