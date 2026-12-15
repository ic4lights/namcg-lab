"""Item 215: curvature, normal-projection, intrinsic and bundle-curvature jets at the origin of Sigma.

Builds on jet211.py (copied byte-identically from proposals/211-b-nonblock-h2-mixed-firstvar/, sha1 bebefc55...).
All quantities are scalars at the origin (a point of Sigma = {x1 = x2 = 0}), exact at orders t^0 and t^1.
Jets are truncated at x-degree 2; every quantity below uses at most two nested x-derivatives of G, Theta or
omega, so its value at the origin is exact (same argument as jet211.py).

Conventions: Euclidean eta = delta; G_{mn} = sum_A omega_{mA} omega_{nA}; G^{mn} = sum_A Theta^{Am} Theta^{An};
R^a_{bcd} = d_c Gam^a_{db} - d_d Gam^a_{cb} + Gam^a_{ce} Gam^e_{db} - Gam^a_{de} Gam^e_{cb} (so the round sphere
has R > 0); R_{bd} = R^a_{bad}.  Normal projector N^{mn} = G^{mn} - delta^m_a delta^n_b h^{ab} (a, b in {3,4},
h = G restricted to the (3,4) block).  R_ii = R_{mn} N^{mn}; R_ijij = R_{mnpq} N^{mp} N^{nq};
W = R_ijij - R_ii + R/3 (four dimensions, two normal directions).
Connection sector (Presentation A, Poisson limit): (B^s)^m_n = Theta^{rs} d_r Theta^{mn}, B_s = G_{su} B^u,
Omega_{st} = d_s B_t - d_t B_s + [B_s, B_t] (the -1/2 d ln rho part is abelian and exact and drops).
tau_Omega = tr(Jf Omega_12) with Omega_12 = Omega_{st} eps_N^{st}/2, eps_N^{st} the unit normal bivector and
Jf the rotation of the normal plane carried to the fibre by the isometry a^m -> A_n = a^m omega_{mn};
the orientation is fixed by Omega_12 = +K_perp Jf on the product background (K_perp = R_perp/2), which gives
tau_Omega = -R_ijij there, the recorded first-order relation.
"""
import sys
import os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sympy as sp
import jet211 as jt

R4 = range(4)


def christoffel(J, G, Gi):
    h = sp.Rational(1, 2)
    return [[[J.trunc(J.c(h) * sum((J.mul(Gi[a][d], J.D(G[d][b], c) + J.D(G[d][c], b) - J.D(G[b][c], d))
                                     for d in R4), J.Rg.zero)) for c in R4] for b in R4] for a in R4]


def riemann_low(J, G, Gi):
    """R_{abcd} (all lower) as jets (only the x-degree-0 part is used)."""
    Gam = christoffel(J, G, Gi)
    Rup = [[[[None] * 4 for _ in R4] for _ in R4] for _ in R4]
    for a in R4:
        for b in R4:
            for c in R4:
                for d in R4:
                    r = J.D(Gam[a][d][b], c) - J.D(Gam[a][c][b], d)
                    for e in R4:
                        r += J.mul(Gam[a][c][e], Gam[e][d][b]) - J.mul(Gam[a][d][e], Gam[e][c][b])
                    Rup[a][b][c][d] = J.trunc(r)
    Rlo = [[[[J.trunc(sum((J.mul(G[a][e], Rup[e][b][c][d]) for e in R4), J.Rg.zero)) for d in R4] for c in R4]
            for b in R4] for a in R4]
    return Rlo


def at0(J, p):
    """(order t^0, order t^1) values at the origin as sympy numbers/expressions."""
    return (J.K.to_sympy(J.at(p, 0)), J.K.to_sympy(J.at(p, 1)))


def normal_data(J, G, Gi, Rlo):
    """R, R_ii, R_ijij, W at the origin as jets (x-degree 0, t-degree <= 1)."""
    # h^{ab}: inverse of the (3,4) block of G
    g33, g44, g34 = G[2][2], G[3][3], G[2][3]
    det = J.trunc(J.mul(g33, g44) - J.mul(g34, g34))
    idet = J.inv(det)
    hinv = {(2, 2): J.mul(g44, idet), (3, 3): J.mul(g33, idet), (2, 3): J.mul(-g34, idet), (3, 2): J.mul(-g34, idet)}
    N = [[J.trunc(Gi[m][n] - hinv.get((m, n), J.Rg.zero)) for n in R4] for m in R4]
    Ric = [[J.trunc(sum((J.mul(Gi[a][c], Rlo[a][b][c][d]) for a in R4 for c in R4), J.Rg.zero)) for d in R4]
           for b in R4]
    Rs = J.trunc(sum((J.mul(Gi[b][d], Ric[b][d]) for b in R4 for d in R4), J.Rg.zero))
    Rii = J.trunc(sum((J.mul(N[m][n], Ric[m][n]) for m in R4 for n in R4), J.Rg.zero))
    Rijij = J.Rg.zero
    for m in R4:
        for n in R4:
            for p in R4:
                for q in R4:
                    if Rlo[m][n][p][q] != J.Rg.zero:
                        Rijij += J.mul(Rlo[m][n][p][q], N[m][p], N[n][q])
    Rijij = J.trunc(Rijij)
    W = J.trunc(Rijij - Rii + J.mul(J.c(sp.Rational(1, 3)), Rs))
    return dict(R=Rs, Rii=Rii, Rijij=Rijij, W=W, N=N)


def sigma_curvature(J, G):
    """intrinsic scalar curvature of h = G_ab(x1 = x2 = 0), a, b in {3,4}: (t^0, t^1) values at the origin and
    the same for sqrt(h) R_Sigma."""
    def restrict(p):
        return J.Rg({m: v for m, v in p.items() if m[0] == 0 and m[1] == 0})
    h = [[restrict(G[a][b]) for b in (2, 3)] for a in (2, 3)]
    det = J.trunc(J.mul(h[0][0], h[1][1]) - J.mul(h[0][1], h[0][1]))
    idet = J.inv(det)
    hi = [[J.mul(h[1][1], idet), J.mul(-h[0][1], idet)], [J.mul(-h[1][0], idet), J.mul(h[0][0], idet)]]
    I2 = range(2)
    D = lambda p, a: J.D(p, a + 2)
    half = J.c(sp.Rational(1, 2))
    Gam = [[[J.trunc(half * sum((J.mul(hi[a][d], D(h[d][b], c) + D(h[d][c], b) - D(h[b][c], d)) for d in I2),
                                J.Rg.zero)) for c in I2] for b in I2] for a in I2]
    Rs = J.Rg.zero
    for b in I2:
        for d in I2:
            r = J.Rg.zero
            for a in I2:
                r += D(Gam[a][b][d], a) - D(Gam[a][b][a], d)
                for e in I2:
                    r += J.mul(Gam[a][a][e], Gam[e][b][d]) - J.mul(Gam[a][d][e], Gam[e][b][a])
            Rs += J.mul(hi[b][d], r)
    return J.trunc(Rs)


def connection_curvature_tau(J, om, Th, G, Gi, N, mode='frame'):
    """tau_Omega = tr(Jf Omega_12) at the origin (jet, x-degree 0)."""
    Bup = [[[sum((J.mul(Th[r][s], J.D(Th[m][n], r)) for r in R4), J.Rg.zero) for n in R4] for m in R4] for s in R4]
    Blo = [[[J.trunc(sum((J.mul(G[s][u], Bup[u][m][n]) for u in R4), J.Rg.zero)) for n in R4] for m in R4]
           for s in R4]
    Om = [[None] * 4 for _ in R4]
    for s in R4:
        for t in R4:
            M = [[J.trunc(J.D(Blo[t][m][n], s) - J.D(Blo[s][m][n], t)
                          + sum((J.mul(Blo[s][m][k], Blo[t][k][n]) - J.mul(Blo[t][m][k], Blo[s][k][n]) for k in R4),
                                J.Rg.zero)) for n in R4] for m in R4]
            Om[s][t] = M
    # unit normal bivector eps_N^{st}: N^{s m} built from normal covectors dx^1, dx^2.
    # Normal vectors v_i^s = G^{s i} (i = 0, 1 as indices); Gram gamma_{ij} = G^{ij}; eps_N^{st} = (v_1^s v_2^t -
    # v_2^s v_1^t) / sqrt(det gamma)  -- orientation (dx^1, dx^2).
    gam = J.trunc(J.mul(Gi[0][0], Gi[1][1]) - J.mul(Gi[0][1], Gi[0][1]))
    g0 = J.K.to_sympy(J.at(gam, 0))
    g1 = J.K.to_sympy(J.at(gam, 1))
    sq0 = sp.sqrt(g0)
    # 1/sqrt(gam) to first order in t at the origin: sq0^-1 (1 - t g1/(2 g0))
    eps = [[J.trunc(J.mul(Gi[s][0], Gi[t][1]) - J.mul(Gi[s][1], Gi[t][0])) for t in R4] for s in R4]
    # Omega_12 (fibre matrix) = (1/2) Omega_{st} eps^{st} / sqrt(gam); handle 1/sqrt(gam) at the end
    O12 = [[J.trunc(J.c(sp.Rational(1, 2)) * sum((J.mul(Om[s][t][m][n], eps[s][t]) for s in R4 for t in R4),
                                                   J.Rg.zero)) for n in R4] for m in R4]
    # J on covectors: (J A)_n = (eps_N)_n^l A_l, (eps_N)_n^l = G_{nk} eps^{kl} / sqrt(gam)
    epsmix = [[J.trunc(sum((J.mul(G[n][k], eps[k][l]) for k in R4), J.Rg.zero)) for l in R4] for n in R4]
    # fibre: Jf^k_m = Theta^{n k} (eps_N)_n^l omega_{m l}
    Jf = [[J.trunc(sum((J.mul(Th[n][k], epsmix[n][l], om[m][l]) for n in R4 for l in R4), J.Rg.zero))
           for m in R4] for k in R4]
    # first-order values at the origin; both eps-carrying objects get one factor 1/sqrt(gam)
    isq = (1 / sq0, -g1 / (2 * g0 * sq0))          # (t^0, t^1) parts of 1/sqrt(gam)

    def norm(M):
        out = []
        for row in M:
            r = []
            for e in row:
                a0, a1 = J.K.to_sympy(J.at(e, 0)), J.K.to_sympy(J.at(e, 1))
                r.append((a0 * isq[0], a1 * isq[0] + a0 * isq[1]))
            out.append(r)
        return out
    Jn, On = norm(Jf), norm(O12)
    Jfix = [[(0, 0)] * 4 for _ in R4]
    Jfix[0][1], Jfix[1][0] = (1, 0), (-1, 0)       # matrix-index rotation of the (1,2) plane, same orientation

    def trace(A, B):
        t0 = sum(A[k][m][0] * B[m][k][0] for k in R4 for m in R4)
        t1 = sum(A[k][m][1] * B[m][k][0] + A[k][m][0] * B[m][k][1] for k in R4 for m in R4)
        return sp.simplify(t0), sp.simplify(t1)
    tau = trace(Jn, On) if mode == 'frame' else trace(Jfix, On)
    Jf0 = [[Jn[k][m][0] for m in R4] for k in R4]
    O120 = [[On[m][n][0] for n in R4] for m in R4]
    return tau, Jf0, O120


def all_data(Fexpr, bexpr, varpi, dom_extra=None, want_tau=True, tau_mode='frame'):
    J = jt.Jets([])
    f, bb, omb = jt.background(J, Fexpr, bexpr)
    dom = jt.d_of_oneform(J, varpi)
    if dom_extra is not None:
        for (a, c), e in dom_extra.items():
            p = jt.sym_from_poly(J, e)
            dom[a][c] = J.trunc(dom[a][c] + p)
            dom[c][a] = J.trunc(dom[c][a] - p)
    om, Th, G, Gi, rho = jt.fields(J, omb, dom)
    s0, s1 = jt.sigma_density(J, G)
    Rlo = riemann_low(J, G, Gi)
    nd = normal_data(J, G, Gi, Rlo)
    RS = sigma_curvature(J, G)
    Es, Xe = jt.E_scalar(J, G, Gi, rho), jt.Xeta(J, Th)
    out = dict(J=J, dom=dom, s0=s0, da=s1, drho=[m for m in rho.monoms() if m[4] == 1])
    vals = dict(R=nd['R'], Rii=nd['Rii'], Rijij=nd['Rijij'], W=nd['W'], RS=RS, Es=Es, X=Xe)
    for k, v in vals.items():
        out[k] = at0(J, v)
        out['D' + k] = jt.Dof(J, s0, s1, v)
    if want_tau:
        (t0, t1), Jf0, O120 = connection_curvature_tau(J, om, Th, G, Gi, nd['N'], tau_mode)
        out['tau'] = (t0, t1)
        out['Dtau'] = sp.factor(s0 * t1 + s1 * t0)
        out['Jf0'], out['O120'] = Jf0, O120
    return out


def jet_data(out, Fexpr, bexpr):
    """first-order perturbation data at the origin used by the formulas."""
    J, dom = out['J'], out['dom']
    X = sp.symbols('x1 x2 x3 x4')
    x1, x2, x3, x4 = X
    jx = lambda i, j, mono: J.K.to_sympy(J.jet_x(dom[i][j], mono, 0))
    F0 = sp.Poly(Fexpr, *X).coeff_monomial(1)
    F1 = sp.Poly(Fexpr, *X).coeff_monomial(x1**2)
    bp = sp.Poly(bexpr, *X)
    b0, b3, b4 = bp.coeff_monomial(1), bp.coeff_monomial(x3), bp.coeff_monomial(x4)
    b33, b34, b44 = 2 * bp.coeff_monomial(x3**2), bp.coeff_monomial(x3 * x4), 2 * bp.coeff_monomial(x4**2)
    w = jx(2, 3, (0, 0, 0, 0))
    w3, w4 = jx(2, 3, (0, 0, 1, 0)), jx(2, 3, (0, 0, 0, 1))
    w33, w34, w44 = 2 * jx(2, 3, (0, 0, 2, 0)), jx(2, 3, (0, 0, 1, 1)), 2 * jx(2, 3, (0, 0, 0, 2))
    lap_perp_w = 2 * jx(2, 3, (2, 0, 0, 0)) + 2 * jx(2, 3, (0, 2, 0, 0))
    d3 = jx(0, 2, (1, 0, 0, 0)) + jx(1, 2, (0, 1, 0, 0))
    d4 = jx(0, 3, (1, 0, 0, 0)) + jx(1, 3, (0, 1, 0, 0))
    # tangential derivatives of d_gamma at the origin
    d3_3 = jx(0, 2, (1, 0, 1, 0)) + jx(1, 2, (0, 1, 1, 0))
    d3_4 = jx(0, 2, (1, 0, 0, 1)) + jx(1, 2, (0, 1, 0, 1))
    d4_3 = jx(0, 3, (1, 0, 1, 0)) + jx(1, 3, (0, 1, 1, 0))
    d4_4 = jx(0, 3, (1, 0, 0, 1)) + jx(1, 3, (0, 1, 0, 1))
    da = -2 * b0 * w
    g3 = -2 * (w3 / b0 - w * b3 / b0**2)
    g4 = -2 * (w4 / b0 - w * b4 / b0**2)
    tang = (b3 * g3 + b4 * g4) / b0
    Jt = d4 * b3 - d3 * b4
    # R_Sigma of b^2 delta at the origin: -2 b^-2 lap ln b
    lap_lnb = (b33 + b44) / b0 - (b3**2 + b4**2) / b0**2
    RSig = -2 * lap_lnb / b0**2
    # lap_par of (delta a / b^2) = lap_par(-2 w / b) at the origin
    def d_wb(i):  # first derivative of w/b
        wi = (w3, w4)[i]
        bi = (b3, b4)[i]
        return wi / b0 - w * bi / b0**2
    lap_wb = ((w33 + w44) / b0 - 2 * (w3 * b3 + w4 * b4) / b0**2 - w * (b33 + b44) / b0**2
              + 2 * w * (b3**2 + b4**2) / b0**3)
    return dict(F0=F0, F1=F1, b0=b0, b3=b3, b4=b4, b33=b33, b34=b34, b44=b44, w=w, w3=w3, w4=w4, w33=w33,
                w34=w34, w44=w44, lap_perp_w=lap_perp_w, d3=d3, d4=d4, d3_3=d3_3, d3_4=d3_4, d4_3=d4_3, d4_4=d4_4,
                da=da, tang=tang, Jt=Jt, RSig=RSig, lap_da_b2=-2 * lap_wb, curl_d=d4_3 - d3_4,
                div_d=d3_3 + d4_4)
