# -*- coding: utf-8 -*-
"""
Item 169 r2 -- shared A_{4,12} chart / Moyal machinery.

Rebuilt from the live manuscript conventions ONLY (chapters/appH-microscopic-proofs.tex):
  L146-150  A_{4,12} brackets, realization, X_k = i*ell*E_k, Theta_kl = ell*c_kl^m x_m,
            Pf Theta = ell^2 (x_2^2 + x_3^2)
  L156      chart symbols  x_0 = -ell zeta.p, x_1 = ell(z1 p2 - z2 p1),
            x_2 = -ell zeta_1, x_3 = -ell zeta_2
  L158      Jacobian of (zeta,p) -> x is -ell^4 |zeta|^2
  L162      x_k star x_l = x_k x_l + (i/2) Theta_kl + S_kl,  S = ell^2 diag(1/2,-1/2,0,0)
  L176-181  constant bivector of the (zeta,p) pair has Pfaffian of modulus one;
            Tr Q(f) = (2 pi)^-2 int_Omega rho f d^4x,  rho = 1/PfTheta
  L210-218  exact identity [X_k, Q(f)] = i Q(Theta_kl d_l f), zero remainder

All prints are ASCII-only (review-r1 finding 3).
No non-ASCII characters are emitted by any function in this module.
"""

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
# c[k][l][m] defined by [E_k,E_l] = c_kl^m E_m
C = {}
for a in range(4):
    for b in range(4):
        for c in range(4):
            C[(a, b, c)] = sp.Integer(0)
C[(0, 2, 2)] = 1
C[(0, 3, 3)] = 1
C[(1, 2, 3)] = 1
C[(1, 3, 2)] = -1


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


# ------------------------------------------------- canonical constant bivector
def theta_abc():
    """Constant Poisson tensor of the canonical (zeta,p) pair, ordering (z1,z2,p1,p2).

    [zeta_a, p_b] = i delta_ab  =>  theta^{z_a p_b} = delta_ab.
    Ordering (z1,z2,p1,p2) = (1,2,3,4):  theta^{13} = theta^{24} = 1.
    Pfaffian = A12 A34 - A13 A24 + A14 A23 = 0 - 1 + 0 = -1  (modulus one, appH L176).
    """
    T = sp.zeros(4, 4)
    T[0, 2] = 1
    T[2, 0] = -1
    T[1,  3] = 1
    T[3,  1] = -1
    return T


THETA_ABC = theta_abc()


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


def moyal(f, g, nmax=8):
    """Constant-theta Moyal product on the (zeta,p) plane, truncated at order nmax.

    f star g = sum_n (i/2)^n / n!  theta^{a1 b1} ... theta^{an bn}
                (d_{a1}...d_{an} f) (d_{b1}...d_{bn} g)
    Exact (the series terminates) for polynomial symbols of total degree <= nmax.
    """
    i = sp.I
    out = sp.Integer(0)
    for n in range(0, nmax + 1):
        if n == 0:
            out = out + f * g
            continue
        term = sp.Integer(0)
        for perm in sp.Permutation(range(n)).generate_all(False):
            # perm is a tuple: slot a_i takes derivative index perm(a_i)
            prod_theta = sp.Integer(1)
            for a in range(n):
                prod_theta = prod_theta * THETA_ABC[a, perm[a]]
            if prod_theta == 0:
                continue
            dfa = sp.Integer(1)
            for a in range(n):
                dfa = dfa * sp.diff(f, Z[perm[a]])
            dgb = sp.Integer(1)
            for b in range(n):
                dgb = dgb * sp.diff(g, Z[b])
            term = term + prod_theta * dfa * dgb
        out = out + (i / 2) ** n / sp.factorial(n) * sp.simplify(term)
    return sp.simplify(sp.expand(out))


def moyal_bracket(f, g, nmax=8):
    i = sp.I
    return sp.simplify(sp.expand((moyal(f, g, nmax) - moyal(g, f, nmax)) / i))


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