"""Exact jet machinery for the Poisson-limit block geometry (proposal 265).

Conventions (appH, paragraph on Moser variables and item 256):
  omega closed 2-form, Theta = omega^{-1} (Theta^{mu a} omega_{a nu} = delta),
  G^{mu nu} = Theta^{a mu} Theta^{a nu} (eta = delta, Euclidean), G = omega^T omega,
  rho = Pf(omega) (sign kept; |.| only changes ln rho by a constant),
  tree current J^nu = rho^{-1} d_mu (rho G^{mu nu}),
  axion vartheta = rho*b, b = -sgn(Pf Theta) Theta^{ab}Theta^{ab}/8.
All series are polynomials in x truncated at total degree DEG, exact rationals.
"""
import itertools
import random
import sympy as sp

X = sp.symbols('x0:4')
DEG = 2


def trunc(e, deg=None):
    deg = DEG if deg is None else deg
    e = sp.expand(e)
    if e == 0:
        return sp.Integer(0)
    p = sp.Poly(e, *X)
    out = 0
    for mon, c in p.terms():
        if sum(mon) <= deg:
            out += c * sp.prod([X[i] ** mon[i] for i in range(4)])
    return sp.expand(out)


def mtrunc(M, deg=None):
    return M.applyfunc(lambda e: trunc(e, deg))


def monomials(d):
    out = []
    for c in itertools.combinations_with_replacement(range(4), d):
        out.append(sp.prod([X[i] for i in c]))
    return out


def d_form(varpi):
    """omega = d varpi, omega_{mu nu} = d_mu varpi_nu - d_nu varpi_mu."""
    return sp.Matrix(4, 4, lambda m, n: sp.diff(varpi[n], X[m]) - sp.diff(varpi[m], X[n]))


def pf(w):
    return w[0, 1] * w[2, 3] - w[0, 2] * w[1, 3] + w[0, 3] * w[1, 2]


def at0(e):
    return sp.expand(e).subs({x: 0 for x in X})


def series_inverse(w, deg=None):
    deg = DEG if deg is None else deg
    w0 = w.applyfunc(at0)
    T0 = w0.inv()
    dw = w - w0
    T = T0
    term = T0
    for _ in range(deg):
        term = mtrunc(-term * dw * T0, deg)
        T = T + term
    return mtrunc(T, deg)


def series_log(f, deg=None):
    deg = DEG if deg is None else deg
    f0 = at0(f)
    u = trunc(f / f0 - 1, deg)
    out = sp.log(sp.Abs(f0))
    pw = sp.Integer(1)
    for k in range(1, deg + 1):
        pw = trunc(pw * u, deg)
        out += sp.Rational((-1) ** (k + 1), k) * pw
    return sp.expand(out)


class Geo:
    """Geometry built from a polynomial closed omega (series to degree DEG at x=0)."""

    def __init__(self, w, deg=None):
        self.deg = DEG if deg is None else deg
        self.w = mtrunc(w, self.deg + 1)
        self.T = series_inverse(self.w, self.deg)
        self.Gi = mtrunc(self.T.T * self.T, self.deg)  # G^{mu nu} = Theta^{a mu} Theta^{a nu}
        self.G = mtrunc(self.w.T * self.w, self.deg)
        self.rho = trunc(pf(self.w), self.deg)
        self.lnrho = series_log(self.rho, self.deg)
        r0 = at0(self.rho)
        # J^nu = d_mu G^{mu nu} + G^{mu nu} d_mu ln rho
        self.J = [trunc(sum(sp.diff(self.Gi[m, n], X[m]) + self.Gi[m, n] * sp.diff(self.lnrho, X[m])
                            for m in range(4)), self.deg - 1) for n in range(4)]
        sgnPfT = sp.sign(at0(pf(self.T)))
        b = -sgnPfT * trunc(sum(self.T[a, c] ** 2 for a in range(4) for c in range(4)), self.deg) / 8
        self.vartheta = trunc(self.rho * b, self.deg)

    def christoffel(self):
        G, Gi = self.G, self.Gi
        Gam = [[[0] * 4 for _ in range(4)] for _ in range(4)]
        for a in range(4):
            for m in range(4):
                for n in range(4):
                    Gam[a][m][n] = trunc(sum(Gi[a, l] * (sp.diff(G[l, m], X[n]) + sp.diff(G[l, n], X[m])
                                                         - sp.diff(G[m, n], X[l])) for l in range(4)) / 2,
                                         self.deg - 1)
        return Gam

    def ricci0(self):
        Gam = self.christoffel()
        R = sp.zeros(4, 4)
        for m in range(4):
            for n in range(4):
                e = 0
                for a in range(4):
                    e += sp.diff(Gam[a][m][n], X[a]) - sp.diff(Gam[a][m][a], X[n])
                    for b in range(4):
                        e += Gam[a][a][b] * Gam[b][m][n] - Gam[a][n][b] * Gam[b][m][a]
                R[m, n] = at0(e)
        return R


def ricci3_0(h, idx):
    """Scalar curvature at 0 of the metric h restricted to coordinate indices idx (others set to 0).
    h: 4x4 matrix series; the slice is x_k = 0 for k not in idx."""
    sub = {X[k]: 0 for k in range(4) if k not in idx}
    Y = [X[i] for i in idx]
    hs = sp.Matrix(3, 3, lambda i, j: sp.expand(h[idx[i], idx[j]].subs(sub)))
    h0 = hs.applyfunc(at0)
    h0i = h0.inv()
    dh = hs - h0
    hi = h0i
    term = h0i
    for _ in range(2):
        term = (-term * dh * h0i).applyfunc(lambda e: trunc(e, 2))
        hi = hi + term
    hi = hi.applyfunc(lambda e: trunc(e, 2))
    Gam = [[[0] * 3 for _ in range(3)] for _ in range(3)]
    for a in range(3):
        for m in range(3):
            for n in range(3):
                Gam[a][m][n] = trunc(sum(hi[a, l] * (sp.diff(hs[l, m], Y[n]) + sp.diff(hs[l, n], Y[m])
                                                     - sp.diff(hs[m, n], Y[l])) for l in range(3)) / 2, 1)
    Ric = sp.zeros(3, 3)
    for m in range(3):
        for n in range(3):
            e = 0
            for a in range(3):
                e += sp.diff(Gam[a][m][n], Y[a]) - sp.diff(Gam[a][m][a], Y[n])
                for b in range(3):
                    e += Gam[a][a][b] * Gam[b][m][n] - Gam[a][n][b] * Gam[b][m][a]
            Ric[m, n] = at0(e)
    return sp.expand(sum(h0i[m, n] * Ric[m, n] for m in range(3) for n in range(3)))


def rand_rat(rng, lo=-3, hi=3, den=4):
    return sp.Rational(rng.randint(lo * den, hi * den), den)
