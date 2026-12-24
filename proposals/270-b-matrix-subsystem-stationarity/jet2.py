"""Fast truncated Taylor arithmetic in 4 variables (proposal 265).

A Jet is a dense coefficient vector over monomials of total degree <= D.
Coefficients may be floats (numpy float64) or exact Fractions (dtype=object).

Geometry conventions (appH, paragraph on Moser variables; item 256):
  omega closed 2-form, Theta = omega^{-1}, G^{mu nu} = Theta^{a mu} Theta^{a nu} (eta = delta),
  G = omega^T omega, rho = Pf(omega), J^nu = rho^{-1} d_mu(rho G^{mu nu}),
  vartheta = rho*b, b = -sgn(Pf Theta) Theta^{ab}Theta^{ab}/8,
  V = d ln rho.
"""
import itertools
from fractions import Fraction
import numpy as np


class Basis:
    def __init__(self, D, n=4):
        self.D, self.n = D, n
        mons = []
        for d in range(D + 1):
            for c in itertools.combinations_with_replacement(range(n), d):
                e = [0] * n
                for i in c:
                    e[i] += 1
                mons.append(tuple(e))
        self.mons = mons
        self.idx = {m: k for k, m in enumerate(mons)}
        self.N = len(mons)
        self.mul = []
        for i, a in enumerate(mons):
            for j, b in enumerate(mons):
                s = tuple(x + y for x, y in zip(a, b))
                if sum(s) <= D:
                    self.mul.append((i, j, self.idx[s]))
        self.der = []
        for v in range(n):
            lst = []
            for k, m in enumerate(mons):
                if m[v] > 0:
                    mm = list(m)
                    mm[v] -= 1
                    lst.append((k, self.idx[tuple(mm)], m[v]))
            self.der.append(lst)


FIELD = None  # None: fractions.Fraction; else a sympy field (e.g. QQ.frac_field(t)) for exact coefficients


def conv(v):
    if FIELD is None:
        return Fraction(v)
    return FIELD.convert(v) if not isinstance(v, Fraction) else FIELD.convert(v.numerator) / FIELD.convert(v.denominator)


class Jet:
    def __init__(self, B, c=None, exact=False):
        self.B = B
        self.exact = exact
        if c is None:
            c = np.array([conv(0) for _ in range(B.N)], dtype=object) if exact else np.zeros(B.N)
        self.c = c

    @classmethod
    def const(cls, B, v, exact=False):
        j = cls(B, exact=exact)
        j.c[0] = (v if (FIELD is not None and not isinstance(v, (int, Fraction))) else conv(v)) if exact else float(v)
        return j

    @classmethod
    def var(cls, B, i, exact=False):
        j = cls(B, exact=exact)
        e = [0] * B.n
        e[i] = 1
        j.c[B.idx[tuple(e)]] = conv(1) if exact else 1.0
        return j

    def _wrap(self, o):
        if isinstance(o, Jet):
            return o
        return Jet.const(self.B, o, self.exact)

    def __add__(self, o):
        o = self._wrap(o)
        return Jet(self.B, self.c + o.c, self.exact)

    __radd__ = __add__

    def __neg__(self):
        return Jet(self.B, -self.c, self.exact)

    def __sub__(self, o):
        return self + (-self._wrap(o))

    def __rsub__(self, o):
        return self._wrap(o) - self

    def __mul__(self, o):
        if not isinstance(o, Jet):
            return Jet(self.B, self.c * (conv(o) if (self.exact and isinstance(o, (int, Fraction))) else o), self.exact)
        out = Jet(self.B, exact=self.exact)
        a, b, c = self.c, o.c, out.c
        for i, j, k in self.B.mul:
            if a[i] != 0 and b[j] != 0:
                c[k] = c[k] + a[i] * b[j]
        return out

    __rmul__ = __mul__

    def d(self, v):
        out = Jet(self.B, exact=self.exact)
        for k, kk, p in self.B.der[v]:
            out.c[kk] = out.c[kk] + p * self.c[k]
        return out

    def val(self):
        return self.c[0]

    def inv(self):
        a0 = self.c[0]
        u = self * (1 / a0 if not self.exact else conv(1) / a0) - 1
        out = Jet.const(self.B, 1, self.exact)
        pw = Jet.const(self.B, 1, self.exact)
        for _ in range(self.B.D):
            pw = pw * (-u)
            out = out + pw
        return out * (1 / a0 if not self.exact else conv(1) / a0)

    def log_rel(self):
        """log(f/f(0)) as a jet."""
        a0 = self.c[0]
        u = self * (1 / a0 if not self.exact else conv(1) / a0) - 1
        out = Jet(self.B, exact=self.exact)
        pw = Jet.const(self.B, 1, self.exact)
        for k in range(1, self.B.D + 1):
            pw = pw * u
            out = out + pw * ((1 if k % 2 else -1) * (conv(1) / conv(k) if self.exact else 1.0 / k))
        return out


def mat_mul(A, Bm):
    n = len(A)
    m = len(Bm[0])
    K = len(Bm)
    return [[sum((A[i][k] * Bm[k][j] for k in range(K)), A[0][0] * 0) for j in range(m)] for i in range(n)]


def mat_T(A):
    return [list(r) for r in zip(*A)]


def mat_inv_series(W):
    """Inverse of a matrix of jets via Neumann series about the value at 0."""
    Bs = W[0][0].B
    ex = W[0][0].exact
    n = len(W)
    W0 = np.array([[W[i][j].c[0] for j in range(n)] for i in range(n)], dtype=object if ex else float)
    if ex and FIELD is not None:
        import sympy as sp
        M = sp.Matrix([[FIELD.to_sympy(W0[i][j]) for j in range(n)] for i in range(n)]).inv()
        W0i = [[FIELD.from_sympy(sp.cancel(M[i, j])) for j in range(n)] for i in range(n)]
    elif ex:
        import sympy as sp
        W0i = sp.Matrix(W0.tolist()).inv()
        W0i = [[Fraction(int(sp.fraction(W0i[i, j])[0]), int(sp.fraction(W0i[i, j])[1])) for j in range(n)] for i in range(n)]
    else:
        W0i = np.linalg.inv(W0).tolist()
    T0 = [[Jet.const(Bs, W0i[i][j], ex) for j in range(n)] for i in range(n)]
    dW = [[W[i][j] - Jet.const(Bs, W0[i][j], ex) for j in range(n)] for i in range(n)]
    T = T0
    term = T0
    for _ in range(Bs.D):
        term = mat_mul(mat_mul(term, dW), T0)
        term = [[-e for e in r] for r in term]
        T = [[T[i][j] + term[i][j] for j in range(n)] for i in range(n)]
    return T


def pf(w):
    return w[0][1] * w[2][3] - w[0][2] * w[1][3] + w[0][3] * w[1][2]


class Geo:
    def __init__(self, w):
        self.w = w
        B = w[0][0].B
        self.B = B
        self.ex = w[0][0].exact
        self.T = mat_inv_series(w)
        self.Gi = mat_mul(mat_T(self.T), self.T)
        self.G = mat_mul(mat_T(w), w)
        self.rho = pf(w)
        self.lnrho = self.rho.log_rel()
        self.J = [sum((self.Gi[m][n].d(m) + self.Gi[m][n] * self.lnrho.d(m) for m in range(4)), Jet(B, exact=self.ex))
                  for n in range(4)]
        if FIELD is None:
            sg = 1 if pf(self.T).c[0] > 0 else -1
        else:
            sg = 1  # symbolic block with theta1, theta2 > 0: Pf Theta = theta1 theta2 > 0
        b = sum((self.T[a][c] * self.T[a][c] for a in range(4) for c in range(4)), Jet(B, exact=self.ex)) * (
            conv(-sg) / conv(8) if self.ex else -sg / 8.0)
        self.vartheta = self.rho * b

    def christoffel(self):
        G, Gi = self.G, self.Gi
        z = Jet(self.B, exact=self.ex)
        half = conv(1) / conv(2) if self.ex else 0.5
        dG = [[[G[l][m].d(n) for n in range(4)] for m in range(4)] for l in range(4)]
        low = [[[(dG[l][m][n] + dG[l][n][m] - dG[m][n][l]) * half for n in range(4)] for m in range(4)] for l in range(4)]
        return [[[sum((Gi[a][l] * low[l][m][n] for l in range(4)), z) for n in range(4)] for m in range(4)] for a in range(4)]

    def ricci(self):
        """Ricci tensor as jets (valid to degree D-2)."""
        Gam = self.christoffel()
        z = Jet(self.B, exact=self.ex)
        R = [[None] * 4 for _ in range(4)]
        for m in range(4):
            for n in range(4):
                e = z
                for a in range(4):
                    e = e + Gam[a][m][n].d(a) - Gam[a][m][a].d(n)
                    for b in range(4):
                        e = e + Gam[a][a][b] * Gam[b][m][n] - Gam[a][n][b] * Gam[b][m][a]
                R[m][n] = e
        return R, Gam


def closed_omega(B, w0, varpi_coeffs, exact=False):
    """omega = w0 + d varpi, varpi_mu = sum_k coeff[mu][k] * monomial_k (degree>=2 monomials allowed).
    varpi_coeffs: list of 4 dicts {monomial tuple: value}."""
    def mono_jet(m, v):
        j = Jet(B, exact=exact)
        if sum(m) <= B.D + 1:
            pass
        return j
    # build d varpi directly: d_mu varpi_nu
    W = [[Jet.const(B, w0[i][j], exact) for j in range(4)] for i in range(4)]
    for nu in range(4):
        for m, v in varpi_coeffs[nu].items():
            for mu in range(4):
                if m[mu] == 0:
                    continue
                mm = list(m)
                mm[mu] -= 1
                mm = tuple(mm)
                if sum(mm) > B.D:
                    continue
                k = B.idx[mm]
                W[mu][nu].c[k] = W[mu][nu].c[k] + (conv(m[mu]) if exact else m[mu]) * v
                W[nu][mu].c[k] = W[nu][mu].c[k] - (conv(m[mu]) if exact else m[mu]) * v
    return W
