# -*- coding: utf-8 -*-
"""
Item 169 r2 -- corrected A_{4,12} chart / Moyal machinery (supersedes r2/moy169.py).

Why superseded (settled empirically, see verify169r2_machinery.py):
  (a) moy169.py's moyal() NEVER EXECUTES: `sp.Permutation` does not exist in
      sympy (permutations live in sympy.combinatorics), so the module-level
      import check passed vacuously and the permutation body was never run.
  (b) Its permutation semantics (sum over S_n pairing theta^{a,perm[a]} with
      d_{perm[a]}f and d_a g, using only the first n theta indices) do not
      implement the Moyal series even if the import were fixed: at n=1 it
      yields 0 (theta^{00}=0), missing the Poisson term entirely.
  (c) Its structure-constant dictionary C omits the lower-triangular
      (antisymmetric) entries, so its theta_matrix() is NOT antisymmetric.
  (d) The predecessor's proposed replacement (sp.itertools.product) would also
      not run (itertools is stdlib, not a sympy attribute).

This module replaces moyal() with the direct nonzero-pair expansion of the
Moyal series, fixes C to be antisymmetric in (k,l), and adds the inverse chart
map and pullback/pushforward helpers. Everything is rebuilt from the integrated
manuscript conventions ONLY:

  appH L146  A_{4,12}: [E0,E2]=E2, [E0,E3]=E3, [E1,E2]=E3, [E1,E3]=-E2, rest 0
  appH L150  Theta_kl = ell c_kl^m x_m ;  Pf Theta = ell^2 (x_2^2 + x_3^2)
  appH L156  chart x(zeta,p): x0 = -ell zeta.p, x1 = ell(z1 p2 - z2 p1),
            x2 = -ell z1, x3 = -ell z2 ;  Moyal and Poisson brackets agree
  appH L158  Jacobian det = -ell^4 |zeta|^2 = -PfTheta ; bijection zeta!=0 -> Omega
  appH L162  x_k star x_l = x_k x_l + (i/2) Theta_kl + S_kl,
            S = ell^2 diag(1/2, -1/2, 0, 0)
  appH L176  constant (zeta,p) bivector has Pfaffian of modulus one (-1 in the
            (z1,z2,p1,p2) ordering) ; Tr Q(f) = (2 pi)^-2 int_Omega rho f d^4x
  appH L210-218  exact [X_k, Q(f)] = i Q(Theta_kl d_l f), zero remainder

All prints are ASCII-only (review-r1 finding 3).
"""

import itertools
import sympy as sp

# ---------------------------------------------------------------- symbols
ell = sp.symbols('ell', positive=True)
# phase-space coordinates on the (zeta,p) plane, ordering (z1, z2, p1, p2)
z1, z2, p1, p2 = sp.symbols('z1 z2 p1 p2', real=True)
# leaf / one-point coordinates
x0, x1, x2, x3 = sp.symbols('x0 x1 x2 x3', real=True)

Z = sp.Matrix([z1, z2, p1, p2])
X = sp.Matrix([x0, x1, x2, x3])

# ------------------------------------------------- A_{4,12} structure (appH L146)
# [E0,E2]=E2, [E0,E3]=E3, [E1,E2]=E3, [E1,E3]=-E2, all other brackets zero.
# c[k][l][m] defined by [E_k,E_l] = c_kl^m E_m ; antisymmetric in (k,l).
C = {}
for a in range(4):
    for b in range(4):
        for c in range(4):
            C[(a, b, c)] = sp.Integer(0)
_CSET = {((0, 2, 2), 1), ((0, 3, 3), 1), ((1, 2, 3), 1), ((1, 3, 2), -1)}
for (a, b, c), v in _CSET:
    C[(a, b, c)] = v
    C[(b, a, c)] = -v          # [E_a,E_b] = -[E_b,E_a]


def theta_leaf(k, l):
    """Theta_kl = ell c_kl^m x_m  (appH L150), as a symbol in the x-labels."""
    s = sp.Integer(0)
    for m in range(4):
        s = s + C[(k, l, m)] * X[m]
    return ell * s


def theta_matrix():
    """4x4 antisymmetric Theta_kl(x) in the coordinate basis.  NOT a matrix inverse."""
    M = sp.zeros(4, 4)
    for k in range(4):
        for l in range(4):
            M[k, l] = theta_leaf(k, l)
    return M


# ------------------------------------------------- chart map (appH L156)
def chart():
    """x(zeta,p) = (x_0,x_1,x_2,x_3) of appH L156."""
    return sp.Matrix([
        -ell * (z1 * p1 + z2 * p2),
        ell * (z1 * p2 - z2 * p1),
        -ell * z1,
        -ell * z2,
    ])


XCH = chart()          # chart image, in the x-labels
JACO = XCH.jacobian(Z)  # 4x4 Jacobian


def chart_jacobian_det():
    """appH L158: det Dx = -ell^4 |zeta|^2 = -PfTheta."""
    return sp.factor(sp.simplify(JACO.det()))


# ------------------------------------------------- inverse chart map
def inv_chart():
    """(zeta,p) = x^{-1}(x) on Omega (r2 = x_2^2 + x_3^2 > 0), zeta != 0.

    From appH L156: x_2 = -ell zeta_1, x_3 = -ell zeta_2 give zeta directly;
    x_0 = -ell zeta.p and x_1 = ell(z1 p2 - z2 p1) give
        zeta_1 p_1 + zeta_2 p_2 = -x_0/ell,   -zeta_2 p_1 + zeta_1 p_2 = x_1/ell,
    whose solution (det = |zeta|^2 = r2/ell^2) is
        p_1 = (x_0 x_2 + x_1 x_3)/r2,   p_2 = (x_0 x_3 - x_1 x_2)/r2.
    Cross-checked against appH L158-161 (|zeta|^2 p_1 = zeta_1 A + zeta_2 L with
    A = i - X_0/ell, L = -X_1/ell) by the round-trip checks in the verify script.
    """
    r2 = x2 ** 2 + x3 ** 2
    return sp.Matrix([
        -x2 / ell,
        -x3 / ell,
        (x0 * x2 + x1 * x3) / r2,
        (x0 * x3 - x1 * x2) / r2,
    ])


INVX = inv_chart()


# ------------------------------------------------- canonical constant bivector
def theta_abc():
    """Constant Poisson tensor of the canonical (zeta,p) pair, ordering (z1,z2,p1,p2).

    [zeta_a, p_b] = i delta_ab  =>  theta^{z_a p_b} = delta_ab.
    Ordering (z1,z2,p1,p2) = (0,1,2,3):  theta^{02} = theta^{13} = 1.
    Pfaffian = A01 A23 - A02 A13 + A03 A12 = 0 - 1 + 0 = -1  (modulus one, appH L176).
    """
    T = sp.zeros(4, 4)
    T[0, 2] = 1
    T[2, 0] = -1
    T[1, 3] = 1
    T[3, 1] = -1
    return T


THETA_ABC = theta_abc()
# the four nonzero (a,b) entries of THETA_ABC, with values +1,+1,-1,-1
PAIRS = [(0, 2), (1, 3), (2, 0), (3, 1)]


def pfaffian4(A):
    """Pfaffian of a 4x4 antisymmetric matrix."""
    return (A[0, 1] * A[2, 3] - A[0, 2] * A[1, 3]
            + A[0, 3] * A[1, 2])


# ------------------------------------------------- Poisson / Moyal on (zeta,p)
def pb(f, g):
    """Canonical Poisson bracket on the (zeta,p) plane."""
    s = sp.Integer(0)
    for a in range(4):
        for b in range(4):
            if THETA_ABC[a, b] != 0:
                s = s + THETA_ABC[a, b] * sp.diff(f, Z[a]) * sp.diff(g, Z[b])
    return sp.simplify(s)


def _deriv_table(h, nmax):
    """levels[n]: dict {sorted index tuple -> iterated partial derivative of h}.

    Mixed partials commute, so each multiset of derivative indices has a unique
    value; entries with value 0 are omitted.
    """
    levels = [{(): h}]
    for n in range(1, nmax + 1):
        nxt = {}
        for tup, val in levels[-1].items():
            for a in range(4):
                d = sp.diff(val, Z[a])
                if d != 0:
                    key = tuple(sorted(tup + (a,)))
                    nxt[key] = d
        levels.append(nxt)
    return levels


def _moyal_term(f, g, n, df, dg):
    """The n-th Moyal term (i/2)^n/n! theta^{a1b1}...theta^{anbn}
    (d_{a1}...d_{an} f)(d_{b1}...d_{bn} g), summed over assignments of the n
    theta-pairs to the four nonzero entries of THETA_ABC."""
    i = sp.I
    term = sp.Integer(0)
    for combo in itertools.product(PAIRS, repeat=n):
        key_a = tuple(sorted(a for (a, b) in combo))
        key_b = tuple(sorted(b for (a, b) in combo))
        if key_a not in df[n] or key_b not in dg[n]:
            continue
        pth = sp.Integer(1)
        for (a, b) in combo:
            pth = pth * THETA_ABC[a, b]
        term = term + pth * df[n][key_a] * dg[n][key_b]
    return sp.expand((i / 2) ** n / sp.factorial(n) * term)


def moyal(f, g, nmax=8):
    """Constant-theta Moyal product on the (zeta,p) plane, truncated at order nmax.

    f star g = sum_n (i/2)^n / n!  theta^{a1 b1} ... theta^{an bn}
                (d_{a1}...d_{an} f) (d_{b1}...d_{bn} g)

    Exact (the series terminates) for polynomial symbols of total degree <= nmax.
    """
    df = _deriv_table(f, nmax)
    dg = _deriv_table(g, nmax)
    out = sp.Integer(0)
    for n in range(0, nmax + 1):
        if n == 0:
            out = out + f * g
        else:
            out = out + _moyal_term(f, g, n, df, dg)
    return sp.simplify(sp.expand(out))


def moyal_orders(f, g, nmax=8):
    """Return [t_0, ..., t_nmax]: the order-n Moyal terms of f star g on the
    (zeta,p) plane, so that f star g = sum_n t_n exactly for polynomial symbols
    of total degree <= nmax."""
    df = _deriv_table(f, nmax)
    dg = _deriv_table(g, nmax)
    outs = [sp.expand(f * g)]
    for n in range(1, nmax + 1):
        outs.append(_moyal_term(f, g, n, df, dg))
    return outs


def moyal_bracket(f, g, nmax=8):
    i = sp.I
    return sp.simplify(sp.expand((moyal(f, g, nmax) - moyal(g, f, nmax)) / i))


# ------------------------------------------------- pullback / pushforward
def pullback(f):
    """f as a function of (zeta,p): substitute x_k -> x_k(zeta,p) (appH L156)."""
    return sp.expand(f.subs({x0: XCH[0], x1: XCH[1], x2: XCH[2], x3: XCH[3]}))


def pushforward(F):
    """F(zeta,p) as a function of x: substitute zeta,p -> x^{-1}(x) (INVX)."""
    return sp.cancel(F.subs({z1: INVX[0], z2: INVX[1], p1: INVX[2], p2: INVX[3]}))


def leaf_star(f, g, nmax=8):
    """The pullback (leaf) star product f star g = [(f o x) star (g o x)] o x^{-1},
    truncated at chart order nmax.  Q(f)Q(g) = Q(f star g) exactly (Weyl
    homomorphism), so this is the symbol-side product of the chart operators."""
    return sp.simplify(sp.expand(pushforward(moyal(pullback(f), pullback(g), nmax))))


def leaf_star_orders(f, g, nmax=8):
    """Order-by-order chart-side Moyal terms transported to the leaf:
    leaf order n = chart order n (each theta factor becomes one power of the
    leaf bivector through the pushforward).  For polynomial symbols of
    x-degree d the list is exact beyond chart order 2d (all later terms 0)."""
    return [pushforward(t) for t in moyal_orders(pullback(f), pullback(g), nmax)]


def leaf_poisson(f, g):
    """The leaf Poisson bracket {f,g} = Theta_kl d_k f d_l g with the
    structure-function bivector (appH L150; NOT the matrix inverse -- review-r1)."""
    T = theta_matrix()
    s = sp.Integer(0)
    for k in range(4):
        for l in range(4):
            if T[k, l] != 0:
                s = s + T[k, l] * sp.diff(f, X[k]) * sp.diff(g, X[l])
    return sp.simplify(s)


# ------------------------------------------------- quadratic-chart deviation
def x2_part():
    """x^(2)(v) = the exact quadratic part of x(y_*+v) - x_* - Dx(y_*)v.

    Since x is exactly quadratic in (zeta,p), x(y) = x^(lin) + x^(2) with
      x^(lin) = (0, 0, -ell z1, -ell z2),   x^(2) = (x_0, x_1, 0, 0).
    Independent of the base point y_*.
    """
    return sp.Matrix([
        -ell * (z1 * p1 + z2 * p2),      # x^(2)_0
        ell * (z1 * p2 - z2 * p1),       # x^(2)_1
        sp.Integer(0),
        sp.Integer(0),
    ])


X2 = x2_part()


def affine_symbol(v=None, zstar=None, pstar=None, xstar=None):
    """a(v) = x_* + Dx(y_*) v, with v = (v_z1,v_z2,v_p1,v_p2)."""
    if v is None:
        v = sp.Matrix(sp.symbols('v1 v2 v3 v4', real=True))
    if zstar is None:
        zstar = sp.Matrix(sp.symbols('zs1 zs2', real=True))
    if pstar is None:
        pstar = sp.Matrix(sp.symbols('ps1 ps2', real=True))
    if xstar is None:
        xstar = XCH.subs({z1: zstar[0], z2: zstar[1],
                          p1: pstar[0], p2: pstar[1]})
    D = XCH.jacobian(Z).subs({z1: zstar[0], z2: zstar[1],
                              p1: pstar[0], p2: pstar[1]})
    return xstar + D * v, xstar, D


# ------------------------------------------------- checks bookkeeping
class Checker(object):
    def __init__(self, name):
        self.name = name
        self.npass = 0
        self.nfail = 0
        self.teeth = 0

    def ok(self, label, cond):
        if cond:
            self.npass += 1
            print('  PASS  %s' % label)
        else:
            self.nfail += 1
            print('  FAIL  %s' % label)
        return bool(cond)

    def tooth(self, label, fired):
        """A positive control: `fired=True` means the control detected the
        injected wrong value (i.e. the guard has teeth)."""
        if fired:
            self.teeth += 1
            print('  TEETH FIRED  %s' % label)
        else:
            self.nfail += 1
            print('  TEETH DID NOT FIRE  %s' % label)
        return bool(fired)

    def report(self):
        print('%s PASS=%d FAIL=%d TEETH_FIRED=%d'
              % (self.name, self.npass, self.nfail, self.teeth))
        return self.nfail == 0 and self.teeth >= 1