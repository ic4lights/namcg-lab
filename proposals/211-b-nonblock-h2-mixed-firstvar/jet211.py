"""Item 211: exact jet arithmetic for first-order closed directions about the radial block background.

Background (Euclidean eta = delta): omega_bar_{12} = -F(r^2), omega_bar_{34} = -b(x^3,x^4), so
Theta_bar^{12} = 1/F, Theta_bar^{34} = 1/b, rho = Pf(omega) = F b (the convention of geom207.py).
Direction: omega_t = omega_bar + t d(varpi), varpi a polynomial one-form; d(varpi) is closed, so
Theta_t = omega_t^{-1} is a Poisson bivector for every t (no block-diagonal path is used).

Jets: polynomials in (x1..x4, t) over a coefficient field, truncated to x-degree <= 2 and t-degree <= 1.
Every density below uses at most two nested x-derivatives of fields accurate to x-degree 2, so its value
at the origin (a point of Sigma = {x1 = x2 = 0}) is exact.  The t-truncation is exact for first-order data.
"""
import sympy as sp
from sympy import QQ
from sympy.polys.rings import ring

R4 = range(4)


class Jets:
    def __init__(self, params):
        self.params = tuple(params)
        self.K = QQ.frac_field(*self.params) if self.params else QQ
        self.Rg, *gens = ring('x1 x2 x3 x4 t', self.K)
        self.x = tuple(gens[:4])
        self.t = gens[4]

    def k(self, s):
        return self.K.from_sympy(sp.sympify(s))

    def c(self, s):
        return self.Rg(self.k(s))

    def trunc(self, p):
        return self.Rg({m: v for m, v in p.items() if sum(m[:4]) <= 2 and m[4] <= 1})

    def mul(self, *ps):
        out = self.Rg.one
        for p in ps:
            out = self.trunc(out * p)
        return out

    def inv(self, p):
        c0 = dict(p.items()).get((0, 0, 0, 0, 0), self.K.zero)
        assert c0 != self.K.zero, 'jet inverse needs a nonzero constant term'
        d = p - self.Rg(c0)
        out, term = self.Rg.zero, self.Rg(1 / c0)
        for _ in range(10):
            out = out + term
            term = self.trunc(-term * d * self.Rg(1 / c0))
            if term == self.Rg.zero:
                break
        assert term == self.Rg.zero, 'nilpotency failed'
        return out

    def D(self, p, i):
        return p.diff(self.x[i])

    def at(self, p, order=0):
        return dict(p.items()).get((0, 0, 0, 0, order), self.K.zero)

    def jet_x(self, p, mono, order=0):
        """coefficient of x^mono t^order."""
        return dict(p.items()).get(tuple(mono) + (order,), self.K.zero)


def sym_from_poly(J, expr):
    """sympy polynomial expression in x1..x4 (coefficients in K) -> ring element (exact)."""
    X = sp.symbols('x1 x2 x3 x4')
    P = sp.Poly(sp.expand(expr), *X)
    out = J.Rg.zero
    for mono, coeff in P.terms():
        term = J.Rg(J.k(coeff))
        for i, e in enumerate(mono):
            term = term * J.x[i] ** e
        out = out + term
    return out


def background(J, Fexpr, bexpr):
    f = J.trunc(sym_from_poly(J, Fexpr))
    bb = J.trunc(sym_from_poly(J, bexpr))
    om = [[J.Rg.zero] * 4 for _ in R4]
    om[0][1], om[1][0] = -f, f
    om[2][3], om[3][2] = -bb, bb
    return f, bb, om


def d_of_oneform(J, varpi_sym):
    """d varpi for a sympy one-form (list of 4 polynomial expressions); returns 4x4 ring matrix."""
    X = sp.symbols('x1 x2 x3 x4')
    dw = [[J.Rg.zero] * 4 for _ in R4]
    for m in R4:
        for n in R4:
            if m != n:
                dw[m][n] = J.trunc(sym_from_poly(J, sp.diff(varpi_sym[n], X[m]) - sp.diff(varpi_sym[m], X[n])))
    return dw


def fields(J, om_bar, dom):
    """omega_t, Theta_t (first-order exact), G, G^{-1}, rho = Pf omega."""
    t = J.t
    om = [[J.trunc(om_bar[a][c] + t * dom[a][c]) for c in R4] for a in R4]
    # Theta_bar = omega_bar^{-1} (block): Theta^{12} = 1/F, Theta^{34} = 1/b
    Thb = [[J.Rg.zero] * 4 for _ in R4]
    iF, ib = J.inv(om_bar[1][0]), J.inv(om_bar[3][2])
    Thb[0][1], Thb[1][0] = iF, -iF
    Thb[2][3], Thb[3][2] = ib, -ib
    # Theta_t = Thb - t Thb dom Thb (exact at first order in t)
    corr = [[sum((J.mul(Thb[a][k], dom[k][l], Thb[l][c]) for k in R4 for l in R4), J.Rg.zero)
             for c in R4] for a in R4]
    Th = [[J.trunc(Thb[a][c] - t * corr[a][c]) for c in R4] for a in R4]
    for a in R4:
        for c in R4:
            s = sum((J.mul(om[a][k], Th[k][c]) for k in R4), J.Rg.zero)
            assert s == (J.Rg.one if a == c else J.Rg.zero), 'omega Theta != 1'
    G = [[sum((J.mul(om[a][k], om[c][k]) for k in R4), J.Rg.zero) for c in R4] for a in R4]
    Gi = [[sum((J.mul(Th[k][a], Th[k][c]) for k in R4), J.Rg.zero) for c in R4] for a in R4]
    for a in R4:
        for c in R4:
            s = sum((J.mul(G[a][k], Gi[k][c]) for k in R4), J.Rg.zero)
            assert s == (J.Rg.one if a == c else J.Rg.zero), 'G Gi != 1'
    rho = J.trunc(J.mul(om[0][1], om[2][3]) - J.mul(om[0][2], om[1][3]) + J.mul(om[0][3], om[1][2]))
    return om, Th, G, Gi, rho


def dlog(J, rho):
    ir = J.inv(rho)
    return [J.mul(J.D(rho, m), ir) for m in R4]


def E_scalar(J, G, Gi, rho):
    """E_s = -1/2 Box_G ln rho + 1/4 |d ln rho|_G^2 with sqrt G = rho^2."""
    g = dlog(J, rho)
    sqrtG = J.mul(rho, rho)
    box = J.mul(J.inv(sqrtG), sum((J.D(J.mul(sqrtG, Gi[m][n], g[n]), m) for m in R4 for n in R4), J.Rg.zero))
    grad2 = sum((J.mul(Gi[m][n], g[m], g[n]) for m in R4 for n in R4), J.Rg.zero)
    return J.trunc(J.c(sp.Rational(-1, 2)) * box + J.c(sp.Rational(1, 4)) * grad2)


def Xeta(J, Th):
    return sum((J.mul(J.D(Th[m][n], r), J.D(Th[m][n], r)) for r in R4 for m in R4 for n in R4), J.Rg.zero)


def trBB(J, Th, G):
    B = [[[sum((J.mul(Th[r][s], J.D(Th[m][n], r)) for r in R4), J.Rg.zero) for n in R4] for m in R4] for s in R4]
    return sum((J.mul(G[s][u], B[s][m][n], B[u][n][m]) for s in R4 for u in R4 for m in R4 for n in R4), J.Rg.zero)


def ricci_scalar(J, G, Gi):
    Gam = [[[J.trunc(J.c(sp.Rational(1, 2)) * sum((J.mul(Gi[a][d], J.D(G[d][b], c) + J.D(G[d][c], b) - J.D(G[b][c], d))
                                                    for d in R4), J.Rg.zero)) for c in R4] for b in R4] for a in R4]
    Rs = J.Rg.zero
    for b in R4:
        for d in R4:
            r = J.Rg.zero
            for a in R4:
                r += J.D(Gam[a][b][d], a) - J.D(Gam[a][b][a], d)
                for e in R4:
                    r += J.mul(Gam[a][a][e], Gam[e][b][d]) - J.mul(Gam[a][d][e], Gam[e][b][a])
            Rs += J.mul(Gi[b][d], r)
    return J.trunc(Rs)


def torsion_invariants(J, om, Th, G, Gi):
    """e^A_mu = omega_{mu A}, E_A^mu = Theta^{A mu}; T^l_{mn} = E_A^l (d_m e^A_n - d_n e^A_m)."""
    Tu = [[[sum((J.mul(Th[A][l], J.D(om[n][A], m) - J.D(om[m][A], n)) for A in R4), J.Rg.zero)
            for n in R4] for m in R4] for l in R4]
    Td = [[[sum((J.mul(G[l][k], Tu[k][m][n]) for k in R4), J.Rg.zero) for n in R4] for m in R4] for l in R4]
    TU = [[[sum((J.mul(Gi[m][p], Gi[n][q], Tu[l][p][q]) for p in R4 for q in R4), J.Rg.zero)
            for n in R4] for m in R4] for l in R4]
    TT = sum((J.mul(Td[l][m][n], TU[l][m][n]) for l in R4 for m in R4 for n in R4), J.Rg.zero)
    TTp = sum((J.mul(Td[l][m][n], TU[m][l][n]) for l in R4 for m in R4 for n in R4), J.Rg.zero)
    return J.trunc(TT), J.trunc(TTp)


def sigma_density(J, G):
    """value and first t-derivative of sqrt(det G_Sigma) at the origin ((3,4)-block of G)."""
    g33, g44, g34 = G[2][2], G[3][3], G[2][3]
    det = J.trunc(J.mul(g33, g44) - J.mul(g34, g34))
    d0, d1 = J.at(det, 0), J.at(det, 1)
    s0 = sp.sqrt(J.K.to_sympy(d0))
    s0 = sp.factor(s0)
    return s0, sp.factor(J.K.to_sympy(d1) / (2 * s0))


def Dof(J, s0, s1, Q):
    """D[Q] = d/dt [ sqrt(G_Sigma) Q ] at t = 0, at the origin."""
    return sp.factor(s0 * J.K.to_sympy(J.at(Q, 1)) + s1 * J.K.to_sympy(J.at(Q, 0)))
