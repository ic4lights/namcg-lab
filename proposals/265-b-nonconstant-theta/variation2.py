"""Constant-block control, nonconstant on-shell backgrounds and the K(p)=0 Gauss check of the first-order small-ball curvature (proposal 265).

Background: block w0 (theta1, theta2), omega_bar = w0 + d varpi_bar, exact rational, on shell at p (J = dJ = 0),
optionally symmetric under the slice reflection P (x^1 -> -x^1, 0-based index 1) combined with the frame rotation
O = diag(-1,-1,1,1):  P omega(Px) P = O omega(x)  => G(Px) = P G(x) P, so the slice x^1 = 0 is totally geodesic.
Gradient scale s: varpi_bar = s*(homogeneous degree-2 part) + [particular O(s^2) + s*(homogeneous) degree-3 part].
Perturbation: fixed random vector projected on the null space of the 35 constraints (delta J, d delta J,
delta rho to second order at p).
Prints delta R_Pi(0), -2 delta Ein(n,n)(0), and the ratios to s.
"""
import sys
from fractions import Fraction as F
import numpy as np
import sympy as sp
from jet2 import Basis, Jet, Geo, closed_omega
from onshell2 import MON2, MON3, coeffs_to_varpi, affine_system
import variation as V

PM = np.diag([1, -1, 1, 1])
OM = np.diag([-1, -1, 1, 1])


def sym_conditions(B, w0, v2, v3):
    """Linear conditions P omega(Px) P - O omega(x) = 0 on the jet coefficients of omega (degree <= 2)."""
    W = closed_omega(B, w0, coeffs_to_varpi(v2, v3), exact=True)
    out = []
    for k, m in enumerate(B.mons):
        par = (-1) ** m[1]  # omega(Px) coefficient sign for monomial m
        for a in range(4):
            for b in range(a + 1, 4):
                lhs = PM[a, a] * PM[b, b] * par * W[a][b].c[k]
                rhs = OM[a, a] * W[a][b].c[k]
                out.append(lhs - rhs)
    return out


def solve_params(A, b):
    M = sp.Matrix(A.tolist()); bb = sp.Matrix(b.tolist())
    sol, params = M.gauss_jordan_solve(-bb)
    return sol, params


def to_frac(v):
    v = sp.nsimplify(v)
    n, d = sp.fraction(v)
    return F(int(n), int(d))


def background(seed, s, symmetric):
    import random
    rng = random.Random(seed)
    t1, t2 = F(rng.randint(2, 9), 4), F(rng.randint(2, 9), 4)
    return background_theta(seed, s, symmetric, t1, t2, rng)


def background_theta(seed, s, symmetric, t1, t2, rng=None):
    import random
    if rng is None:
        rng = random.Random(seed)
    w0 = [[F(0)] * 4 for _ in range(4)]
    w0[0][1], w0[1][0] = -1 / t1, 1 / t1
    w0[2][3], w0[3][2] = -1 / t2, 1 / t2
    n2, n3 = 4 * len(MON2), 4 * len(MON3)
    z = F(0)
    # degree-2 varpi: J(0) = 0 (+ symmetry), homogeneous
    def f2(v):
        g = Geo(closed_omega(Basis(1), w0, coeffs_to_varpi(v, [z] * n3), exact=True))
        out = [j.c[0] for j in g.J]
        if symmetric:  # here: totally geodesic slice at p, Gamma^1_{ij}(0) = 0 for i,j in {0,2,3}
            gg = Geo(closed_omega(Basis(2), w0, coeffs_to_varpi(v, [z] * n3), exact=True))
            Gam = gg.christoffel()
            out += [Gam[1][i][j].c[0] for i in (0, 2, 3) for j in (0, 2, 3) if i <= j]
        return out
    A, b = affine_system(f2, n2, z)
    sol, params = solve_params(A, b)
    pv = {p: sp.Rational(rng.randint(-8, 8), 4) for p in params}
    v2h = [to_frac(e.subs(pv)) for e in sol]
    v2 = [x * s for x in v2h]
    def f3(v):
        g = Geo(closed_omega(Basis(2), w0, coeffs_to_varpi(v2, v), exact=True))
        out = [j.c[0] for j in g.J] + [j.d(m).c[0] for j in g.J for m in range(4)]
        return out
    A, b = affine_system(f3, n3, z)
    sol, params = solve_params(A, b)
    pv0 = {p: 0 for p in params}
    pv = {p: sp.Rational(rng.randint(-8, 8), 4) * sp.Rational(s.numerator, s.denominator) for p in params}
    v3 = [to_frac(e.subs(pv)) for e in sol]
    return (w0, v2, v3)


def first_variation(bg, u):
    npert = 4 * len(V.PMONS)
    zero = [0.0] * npert
    cons = lambda v: V.constraints(Geo(V.omega_jets(bg, v, V.PMONS)))
    b = np.array(cons(zero))
    A = np.array([np.array(cons([1.0 if i == k else 0.0 for i in range(npert)])) - b for k in range(npert)]).T
    _, sv, Vt = np.linalg.svd(A)
    r = int((sv > 1e-9 * sv[0]).sum())
    N = Vt[r:].T
    v = N @ (N.T @ u)
    g = Geo(V.omega_jets(bg, list(v), V.PMONS))
    Rpi = V.scalar_curv_slice(g.G, [0, 2, 3])
    ein, _ = V.einstein_nn(g)
    # background extrinsic curvature proxy: d_1 G_{ij} at p for i,j != 1 and G_{1j} at p
    K = max(abs(V.coef(g.G[i][j], (1,), 0)) for i in (0, 2, 3) for j in (0, 2, 3))
    return V.coef(Rpi, (), 1), -2 * V.coef(ein, (), 1), max(abs(x) for x in V.constraints(g)), K


if __name__ == '__main__':
    u = np.random.default_rng(7).normal(size=4 * len(V.PMONS))
    for symmetric in (False, True):
        print('background with K(p)=0 for the slice x^1=0:', symmetric)
        for s in [F(0), F(1, 100), F(1, 20), F(1, 10), F(1, 5)]:
            bg = background(5, s, symmetric)
            dR, m2E, cres, K = first_variation(bg, u)
            rat = '' if s == 0 else f' dRpi/s={dR/float(s):.6f}  -2dEin/s={m2E/float(s):.6f}'
            print(f'  s={float(s):.3f}: dRpi={dR:.3e}  -2dEin_nn={m2E:.3e}  constraint_res={cres:.1e}  |d_1 G_ij|(p)={float(K):.2e}' + rat)
