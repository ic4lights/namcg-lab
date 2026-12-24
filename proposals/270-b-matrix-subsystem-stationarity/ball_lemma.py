"""Proposal 270, Lemma W (weighted small-ball expansion) and the fixed-volume variation, plus the 3D conformal
curvature formula used in the reduction. Exact sympy.

W1: for a smooth 3-metric in Riemann normal coordinates at p and a smooth weight c,
    int_{dB_r} c dA = 4 pi r^2 c(p) + r^4 [ (2 pi/3) Lap c(p) - (2 pi/9) c(p) R(p) ] + O(r^6),
    Vol(B_r) = (4 pi/3) r^3 - (2 pi/45) R(p) r^5 + O(r^7).
W2: at fixed volume, first variation with delta c = 0 near p:
    delta int c dA |_V = -(2 pi/15) c(p) delta R r^4 + (2 pi/3) delta(Lap) c r^4 + O(r^6).
C3: g~ = e^{2 phi} g in 3D: R~ = e^{-2 phi} (R - 4 Lap phi - 2 |d phi|^2).
Checks are done at several random rational curvature tensors / weights (off-default seeds via argv).
"""
import sys
import random
import sympy as sp

r, u, v = sp.symbols('r u v', positive=True)


def riemann3(Ric):
    g = sp.eye(3)
    R = sp.trace(Ric)
    Rm = [[[[0] * 3 for _ in range(3)] for _ in range(3)] for _ in range(3)]
    for a in range(3):
        for b in range(3):
            for c in range(3):
                for d in range(3):
                    Rm[a][b][c][d] = (g[a, c] * Ric[b, d] - g[a, d] * Ric[b, c] + g[b, d] * Ric[a, c]
                                      - g[b, c] * Ric[a, d] - R / 2 * (g[a, c] * g[b, d] - g[a, d] * g[b, c]))
    return Rm


def sphere_int(expr):
    """integrate a polynomial in (x,y,z)=theta over the unit sphere via moments."""
    x, y, z = sp.symbols('X Y Z')
    p = sp.Poly(sp.expand(expr), x, y, z)
    tot = 0
    for (a, b, c), co in p.terms():
        if a % 2 or b % 2 or c % 2:
            continue
        # int x^a y^b z^c dOmega = 2 Gamma((a+1)/2)Gamma((b+1)/2)Gamma((c+1)/2)/Gamma((a+b+c+3)/2)
        tot += co * 2 * sp.gamma(sp.Rational(a + 1, 2)) * sp.gamma(sp.Rational(b + 1, 2)) * sp.gamma(
            sp.Rational(c + 1, 2)) / sp.gamma(sp.Rational(a + b + c + 3, 2))
    return sp.nsimplify(sp.simplify(tot))


def check(seed, fac=sp.Rational(1, 6)):
    rng = random.Random(seed)
    q = lambda: sp.Rational(rng.randint(-9, 9), rng.randint(1, 5))
    Ric = sp.Matrix(3, 3, lambda i, j: 0)
    for i in range(3):
        for j in range(i, 3):
            Ric[i, j] = Ric[j, i] = q()
    Rm = riemann3(Ric)
    R = sp.trace(Ric)
    X = sp.symbols('X Y Z')
    th = sp.Matrix(X)
    # RNC metric to second order: g_ij = delta_ij - 1/3 R_ikjl x^k x^l, x = r theta
    # area element of the geodesic sphere: dA = r^2 sqrt(det(P g P)) on the tangent plane; for RNC,
    # g(theta,theta)=1 exactly (Gauss lemma) and the tangential block is delta - (r^2/3) Rm(.,theta,.,theta)
    M = sp.Matrix(3, 3, lambda i, j: sum(Rm[i][k][j][l] * th[k] * th[l] for k in range(3) for l in range(3)))
    # det restricted to the tangent plane: = 1 - (r^2/3) tr_T(M) + O(r^4); tr_T M = tr M - theta.M.theta = Ric(th,th)
    trM = sp.expand(M.trace() - (th.T * M * th)[0])
    ricth = sp.expand((th.T * Ric * th)[0])
    assert sp.expand(trM - ricth) == 0, 'tangential trace of Rm(.,th,.,th) must equal Ric(th,th)'
    dA = r ** 2 * (1 - r ** 2 * fac * ricth)  # sqrt(1 - r^2/3 * Ric) to O(r^4)
    c0 = q(); c1 = [q() for _ in range(3)]
    c2 = sp.Matrix(3, 3, lambda i, j: 0)
    for i in range(3):
        for j in range(i, 3):
            c2[i, j] = c2[j, i] = q()
    cw = c0 + r * sum(c1[i] * th[i] for i in range(3)) + r ** 2 / 2 * (th.T * c2 * th)[0]
    integrand = sp.expand(cw * dA)
    Fr = sum(sphere_int(integrand.coeff(r, k).subs(dict(zip(X, X)))) * r ** k for k in range(2, 5))
    target = 4 * sp.pi * r ** 2 * c0 + r ** 4 * (sp.Rational(2, 3) * sp.pi * c2.trace() - sp.Rational(2, 9) * sp.pi * c0 * R)
    w1 = sp.simplify(sp.expand(Fr - target))
    # volume: sqrt g = 1 - 1/6 Ric_kl x^k x^l in RNC; Vol = int_0^r s^2 ds int dOmega (1 - s^2/6 Ric(th,th))
    s = sp.symbols('s', positive=True)
    vol = sp.integrate(s ** 2 * (4 * sp.pi - s ** 2 / 6 * sphere_int(ricth)), (s, 0, r))
    w1v = sp.simplify(vol - (sp.Rational(4, 3) * sp.pi * r ** 3 - sp.Rational(2, 45) * sp.pi * R * r ** 5))
    return w1, w1v


def fixed_volume_variation():
    """W2: symbolic first variation at fixed volume."""
    ell, c0, dR, dLc, R0, Lc, eps = sp.symbols('ell c0 dR dLc R0 Lc eps')
    rr = sp.symbols('rr', positive=True)
    Rv = R0 + eps * dR
    Lv = Lc + eps * dLc
    Fv = 4 * sp.pi * rr ** 2 * c0 + rr ** 4 * (sp.Rational(2, 3) * sp.pi * Lv - sp.Rational(2, 9) * sp.pi * c0 * Rv)
    Vv = sp.Rational(4, 3) * sp.pi * rr ** 3 - sp.Rational(2, 45) * sp.pi * Rv * rr ** 5
    # radius rr = ell + eps*dr fixing volume at first order
    dr = sp.symbols('dr')
    Vexp = sp.series(Vv.subs(rr, ell + eps * dr), eps, 0, 2).removeO()
    V0 = Vv.subs({rr: ell, eps: 0})
    sol = sp.solve(sp.expand(Vexp - V0).coeff(eps, 1), dr)[0]
    Fexp = sp.series(Fv.subs(rr, ell + eps * sol), eps, 0, 2).removeO().coeff(eps, 1)
    Fexp = sp.series(sp.expand(Fexp), ell, 0, 6).removeO()
    target = -sp.Rational(2, 15) * sp.pi * c0 * dR * ell ** 4 + sp.Rational(2, 3) * sp.pi * dLc * ell ** 4
    return sp.simplify(sp.expand(Fexp - target))


def conformal3(seed):
    rng = random.Random(seed)
    x = sp.symbols('x0:3')
    q = lambda: sp.Rational(rng.randint(-6, 6), rng.randint(2, 7))

    def trunc(e, deg=2):
        e = sp.expand(e)
        if e == 0:
            return sp.Integer(0)
        P = sp.Poly(e, *x)
        return sp.expand(sum(c * sp.prod([x[i] ** m[i] for i in range(3)]) for m, c in P.terms() if sum(m) <= deg))
    g = sp.Matrix(3, 3, lambda i, j: 0)
    for i in range(3):
        for j in range(i, 3):
            g[i, j] = g[j, i] = (1 if i == j else 0) + sum(q() * x[k] for k in range(3)) + q() * x[0] * x[1] + q() * x[2] ** 2
    phi = sum(q() * x[k] for k in range(3)) + q() * x[0] ** 2 + q() * x[1] * x[2]
    e2phi = trunc(1 + 2 * phi + 2 * phi ** 2)  # exp(2 phi) to degree 2 (phi(0)=0)
    at0 = {xx: 0 for xx in x}

    def inv_series(gm):
        g0 = gm.subs(at0)
        g0i = g0.inv()
        d = gm - g0
        t1 = -g0i * d * g0i
        t2 = g0i * d * g0i * d * g0i
        return (g0i + t1 + t2).applyfunc(trunc)

    def scal(gm):
        gi = inv_series(gm)
        Gam = [[[trunc(sum(gi[a, l] * (sp.diff(gm[l, m], x[n]) + sp.diff(gm[l, n], x[m]) - sp.diff(gm[m, n], x[l]))
                     for l in range(3)) / 2, 1) for n in range(3)] for m in range(3)] for a in range(3)]
        Rs = 0
        for m in range(3):
            for n in range(3):
                e = 0
                for a in range(3):
                    e += sp.diff(Gam[a][m][n], x[a]) - sp.diff(Gam[a][m][a], x[n])
                    for b in range(3):
                        e += Gam[a][a][b] * Gam[b][m][n] - Gam[a][n][b] * Gam[b][m][a]
                Rs += gi[m, n].subs(at0) * sp.expand(e).subs(at0)
        return Rs, gi, Gam
    R, gi, Gam = scal(g)
    Rt, _, _ = scal((e2phi * g).applyfunc(trunc))
    lap = sum(gi[i, j].subs(at0) * (sp.diff(phi, x[i], x[j]) - sum(Gam[k][i][j] * sp.diff(phi, x[k]) for k in range(3))).subs(at0)
              for i in range(3) for j in range(3))
    grad2 = sum(gi[i, j].subs(at0) * (sp.diff(phi, x[i]) * sp.diff(phi, x[j])).subs(at0) for i in range(3) for j in range(3))
    good = sp.simplify(Rt - (R - 4 * lap - 2 * grad2))
    bad = sp.simplify(Rt - (R - 2 * lap - 2 * grad2))  # tooth: wrong Laplacian coefficient
    return good, bad


if __name__ == '__main__':
    seeds = [int(a) for a in sys.argv[1:]] or [1, 2, 3]
    for sd in seeds:
        w1, w1v = check(sd)
        print(f'seed {sd}: W1 area residual = {w1}, W1 volume residual = {w1v}')
    print('W2 fixed-volume residual =', fixed_volume_variation())
    for sd in seeds[:2]:
        good, bad = conformal3(sd)
        print(f'C3 conformal residual (seed {sd}) = {good}; TOOTH (coefficient 2 in place of 4) = {bad} (must be nonzero)')
    # tooth: a wrong area element (1/3 in place of 1/6) must make the W1 residual nonzero
    w1t, _ = check(seeds[0], sp.Rational(1, 3))
    print('TOOTH W1 residual with wrong area element =', w1t, '(must be nonzero)')
