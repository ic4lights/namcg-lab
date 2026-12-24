"""Proposal 270 r2 (exploratory, record only): Lemma W_aniso.  For geodesic spheres of a smooth 3-metric and a
smooth symmetric 2-tensor field T with traceless part To = T - (1/3) g tr_g T, and N the unit normal of the sphere,
    int_{dB_r} To(N,N) dA = (4 pi/15) r^4 [ nabla^i nabla^j To_ij - (1/3) Ric^{ij} To_ij ](p) + O(r^6),
with no r^2 term.  Exact sympy check in Riemann normal coordinates, g_ij = delta_ij - (1/3) R_ikjl x^k x^l + O(x^3)
(cubic metric terms do not enter at r^4), random rational Ricci (3D Riemann from Ricci), random polynomial T,
dA computed from sqrt(det g) |nu|_g (nu = Euclidean unit normal), N^i = g^{ij} nu_j / |nu|_g, covariant derivatives
from the Christoffels of g.  Tooth: Ricci coefficient 1/6 in place of 1/3.
Usage: python aniso_lemma.py [seeds...]"""
import sys, random
import sympy as sp
from ball_lemma import riemann3, sphere_int

r = sp.symbols('r', positive=True)
X = sp.symbols('X Y Z')
x = sp.symbols('x0 x1 x2')


def run(seed, tooth=False):
    rng = random.Random(seed)
    q = lambda: sp.Rational(rng.randint(-9, 9), rng.randint(1, 5))
    Ric = sp.zeros(3)
    for i in range(3):
        for j in range(i, 3):
            Ric[i, j] = Ric[j, i] = q()
    Rm = riemann3(Ric)
    g = sp.Matrix(3, 3, lambda i, j: sp.KroneckerDelta(i, j) - sp.Rational(1, 3) * sum(
        Rm[i][k][j][l] * x[k] * x[l] for k in range(3) for l in range(3)))
    # random symmetric T(x), polynomial of degree 2 in RNC
    T = sp.zeros(3)
    for i in range(3):
        for j in range(i, 3):
            e = q() + sum(q() * x[k] for k in range(3)) + sum(q() * x[k] * x[l] for k in range(3) for l in range(k, 3))
            T[i, j] = T[j, i] = e
    def tr_r(e, n):
        P = sp.Poly(sp.expand(e), r)
        return sum(c * r**k[0] for k, c in P.terms() if k[0] <= n)
    sub = {x[k]: r * X[k] for k in range(3)}
    Am = sp.eye(3) - g                       # g = 1 - A, A = O(x^2)
    gi = sp.eye(3) + Am                      # exact to O(x^4)
    trT = sum(gi[i, j] * T[i, j] for i in range(3) for j in range(3))
    To = T - g * trT / 3
    As = Am.subs(sub); gis = gi.subs(sub)
    nu = sp.Matrix(X)                         # Euclidean unit normal on the unit sphere (X^2+Y^2+Z^2 = 1)
    u = sp.expand((nu.T * As * nu)[0])        # |nu|_g^2 = 1 + u, u = O(r^2)
    sq_det = 1 - sp.expand(As.trace()) / 2    # sqrt(det g) = 1 - tr A/2 + O(r^4)
    sq_nn = 1 + u / 2                         # sqrt(1+u) to O(r^2)
    inv_nn = 1 - u                            # 1/(1+u) to O(r^2)
    dA = tr_r(sq_det * sq_nn, 2)
    Nraw = gis * nu
    TN = tr_r(sum(To.subs(sub)[i, j] * Nraw[i] * Nraw[j] for i in range(3) for j in range(3)) * inv_nn, 2)
    integrand = tr_r(r**2 * dA * TN, 4)
    lhs = {n: sphere_int(integrand.coeff(r, n)) for n in (2, 3, 4)}
    # covariant RHS at p
    Gam = [[[sum(gi[a, l] * (sp.diff(g[l, b], x[c]) + sp.diff(g[l, c], x[b]) - sp.diff(g[b, c], x[l])) / 2
                 for l in range(3)) for c in range(3)] for b in range(3)] for a in range(3)]
    S = [[[sp.diff(To[i, j], x[b]) - sum(Gam[k][b][i] * To[k, j] + Gam[k][b][j] * To[i, k] for k in range(3))
           for j in range(3)] for i in range(3)] for b in range(3)]
    DDT = 0
    for a in range(3):
        for b in range(3):
            # nabla_a S_b i j with i=a, j=b contracted (g^{ai} g^{bj} at p = delta)
            i, j = a, b
            e = sp.diff(S[b][i][j], x[a]) - sum(Gam[k][a][b] * S[k][i][j] + Gam[k][a][i] * S[b][k][j]
                                                 + Gam[k][a][j] * S[b][i][k] for k in range(3))
            DDT += e
    z0 = {xx: 0 for xx in x}
    DDT = sp.nsimplify(DDT.subs(z0))
    RicT = sum(Ric[i, j] * To.subs(z0)[i, j] for i in range(3) for j in range(3))
    k = sp.Rational(1, 3) if not tooth else sp.Rational(1, 6)
    rhs4 = sp.Rational(4, 15) * sp.pi * (DDT - k * RicT)
    return sp.simplify(lhs[2]), sp.simplify(lhs[3]), sp.simplify(lhs[4] - rhs4)


if __name__ == '__main__':
    seeds = [int(a) for a in sys.argv[1:]] or [1, 2, 7]
    for s in seeds:
        a2, a3, res = run(s)
        print(f'seed {s}: r^2 coefficient = {a2}, r^3 coefficient = {a3}, r^4 residual = {res}')
    a2, a3, res = run(seeds[0], tooth=True)
    print(f'TOOTH (Ricci coefficient 1/6 in place of 1/3), seed {seeds[0]}: r^4 residual = {res} (must be nonzero)')
