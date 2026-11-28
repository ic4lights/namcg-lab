# Item 134, script A: dimension of the infinitesimal holonomy algebra
#   hol'(x) = span{ R(d_r,d_s), (nabla_l R)(d_r,d_s), (nabla_k nabla_l R)(d_r,d_s) }
# as endomorphisms of T_x, for Levi-Civita connections in the conventions
# eq:christoffel / eq:riemann (R^p_{s m n}, endomorphism (R_{mn})^p_s).
# Also the rank of the bivector map R_{[ab][cd]} (6x6), and a check that every
# generator is eta/g-antisymmetric (lies in so(g)).
# Exact arithmetic at the evaluation point. Usage:
#   python verify_134A_holonomy_rank.py [background] [order]
# background in {schw, kasner, ds, flrw, flrw2, s2r2, s2r2e, ppwave, flat, all}
# order = highest derivative order of R kept (default 2).
# Optional third argument: an expected dimension overriding the recorded one
# (mutation tooth: e.g. 'ppwave 2 6' or 'schw 2 2' must print SOME-FAIL).
import sys
import itertools
import sympy as sp

t, x, y, z = sp.symbols('t x y z', real=True)
X = [t, x, y, z]


def backgrounds():
    r, th, ph = sp.symbols('r theta phi', positive=True)
    M = sp.Integer(1)
    B = {}
    # Schwarzschild exterior, coordinates (t, r, theta, phi)
    f = 1 - 2 * M / r
    B['schw'] = ([t, r, th, ph], sp.diag(-f, 1 / f, r**2, r**2 * sp.sin(th)**2),
                 {t: 0, r: 3, th: sp.pi / 3, ph: 0}, 6)
    # Kasner, generic exponents u=2: (-2/7, 3/7, 6/7)
    p1, p2, p3 = sp.Rational(-2, 7), sp.Rational(3, 7), sp.Rational(6, 7)
    assert p1 + p2 + p3 == 1 and p1**2 + p2**2 + p3**2 == 1
    B['kasner'] = (X, sp.diag(-1, t**(2 * p1), t**(2 * p2), t**(2 * p3)),
                   {t: 2, x: 0, y: 0, z: 0}, 6)
    # de Sitter, flat slicing a = exp(t)
    a = sp.exp(t)
    B['ds'] = (X, sp.diag(-1, a**2, a**2, a**2), {t: 0, x: 0, y: 0, z: 0}, 6)
    # flat-sliced Friedmann, a = 2 + t^3/3 (off-default of item 133) at t = 1
    a2 = 2 + t**3 / 3
    B['flrw'] = (X, sp.diag(-1, a2**2, a2**2, a2**2), {t: 1, x: 0, y: 0, z: 0}, 6)
    # Friedmann a = t^(2/3) (dust) at t = 1
    a3 = t**sp.Rational(2, 3)
    B['flrw2'] = (X, sp.diag(-1, a3**2, a3**2, a3**2), {t: 1, x: 0, y: 0, z: 0}, 6)
    # S^2 x R^{1,1} (Lorentzian) and S^2 x R^2 (Euclidean); holonomy so(2)
    B['s2r2'] = ([t, z, th, ph], sp.diag(-1, 1, 1, sp.sin(th)**2),
                 {t: 0, z: 0, th: sp.pi / 3, ph: 0}, 1)
    B['s2r2e'] = ([t, z, th, ph], sp.diag(1, 1, 1, sp.sin(th)**2),
                  {t: 0, z: 0, th: sp.pi / 3, ph: 0}, 1)
    # Ricci-flat pp-wave ds^2 = 2 du dv + H du^2 + dx^2 + dy^2, H = x^2 - y^2 + x^3 - 3 x y^2
    u, v = sp.symbols('u v', real=True)
    H = x**2 - y**2 + x**3 - 3 * x * y**2
    g = sp.zeros(4)
    g[0, 1] = g[1, 0] = 1
    g[0, 0] = H
    g[2, 2] = g[3, 3] = 1
    B['ppwave'] = ([u, v, x, y], g, {u: 0, v: 0, x: sp.Rational(1, 2), y: sp.Rational(1, 3)}, 2)
    B['flat'] = (X, sp.diag(-1, 1, 1, 1), {t: 0, x: 0, y: 0, z: 0}, 0)
    return B


def christoffel(co, g):
    n = 4
    gi = sp.simplify(g.inv())
    G = [[[sp.simplify(sum(gi[p, s] * (sp.diff(g[m, s], co[nn]) + sp.diff(g[nn, s], co[m])
                                        - sp.diff(g[m, nn], co[s])) for s in range(n)) / 2)
           for nn in range(n)] for m in range(n)] for p in range(n)]
    return G  # G[p][m][n] = Gamma^p_{mn}


def riemann(co, G):
    n = 4
    R = {}
    for p, s, m, nn in itertools.product(range(n), repeat=4):
        R[p, s, m, nn] = sp.simplify(sp.diff(G[p][nn][s], co[m]) - sp.diff(G[p][m][s], co[nn])
                                     + sum(G[p][m][l] * G[l][nn][s] - G[p][nn][l] * G[l][m][s]
                                           for l in range(n)))
    return R


def cov_deriv(co, G, T, rank_up, rank_down):
    # T: dict index tuple (up..., down...) -> expr; returns nabla_l T with l appended last
    n = 4
    out = {}
    for idx in T:
        for l in range(n):
            e = sp.diff(T[idx], co[l])
            for k in range(rank_up):
                e += sum(G[idx[k]][l][q] * T[idx[:k] + (q,) + idx[k + 1:]] for q in range(n))
            for k in range(rank_up, rank_up + rank_down):
                e -= sum(G[q][l][idx[k]] * T[idx[:k] + (q,) + idx[k + 1:]] for q in range(n))
            out[idx + (l,)] = e
    return out


def hol_dim(name, co, g, pt, expect, order):
    G = christoffel(co, g)
    R = riemann(co, G)
    T = R
    mats = []
    gens = []
    levels = [R]
    up, down = 1, 3
    for k in range(order):
        T = cov_deriv(co, G, T, up, down)
        down += 1
        levels.append(T)
    gp = g.subs(pt)
    dims = []
    for lev, Tk in enumerate(levels):
        for idx in Tk:
            pass
        # endomorphism (p, s) for each choice of the remaining slots
        nslots = 2 + lev
        for rest in itertools.product(range(4), repeat=nslots):
            Mx = sp.Matrix(4, 4, lambda p, s: sp.nsimplify(sp.simplify(Tk[(p, s) + rest].subs(pt))))
            if Mx != sp.zeros(4):
                mats.append(Mx)
        if mats:
            A = sp.Matrix([list(m) for m in mats])
            dims.append(A.rank(simplify=True))
        else:
            dims.append(0)
    # metric compatibility: g_{pq} M^q_s antisymmetric
    anti = all(sp.simplify(gp * m + (gp * m).T) == sp.zeros(4) for m in mats)
    # bivector map rank: R_{[pq][mn]} lowered with g
    pairs = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    Rl = sp.Matrix(6, 6, lambda i, j: sp.simplify(sum(gp[pairs[i][0], q] *
                   R[q, pairs[i][1], pairs[j][0], pairs[j][1]].subs(pt) for q in range(4))))
    brank = Rl.rank(simplify=True)
    ok = (dims[-1] == expect) and anti
    print("%-7s bivector-map rank=%d  hol' dims by derivative order %s  so(g)-valued=%s  expected=%d  %s"
          % (name, brank, dims, anti, expect, "PASS" if ok else "FAIL"))
    return ok


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'
    order = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    B = backgrounds()
    names = list(B) if which == 'all' else [which]
    override = int(sys.argv[3]) if len(sys.argv) > 3 else None
    res = [hol_dim(nm, *B[nm][:3], B[nm][3] if override is None else override, order) for nm in names]
    print("ALL-PASS" if all(res) else "SOME-FAIL")


if __name__ == '__main__':
    main()
