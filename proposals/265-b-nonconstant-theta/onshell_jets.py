"""Random exact on-shell jets: omega closed, J(0)=0 and dJ(0)=0 (tree-level equation to first order at p=0)."""
import random
import sympy as sp
from jetlib import X, Geo, d_form, monomials, at0, rand_rat, trunc


def random_omega0(rng, block=False):
    while True:
        if block:
            t1, t2 = rand_rat(rng, 1, 3), rand_rat(rng, 1, 3)
            w0 = sp.zeros(4, 4)
            w0[0, 1], w0[1, 0] = -1 / t1, 1 / t1
            w0[2, 3], w0[3, 2] = -1 / t2, 1 / t2
        else:
            w0 = sp.zeros(4, 4)
            for i in range(4):
                for j in range(i + 1, 4):
                    v = rand_rat(rng)
                    w0[i, j], w0[j, i] = v, -v
        if w0.det() != 0:
            return w0


def poly_varpi(prefix, d):
    mons = monomials(d)
    cs = []
    varpi = []
    for mu in range(4):
        row = 0
        for k, m in enumerate(mons):
            c = sp.Symbol(f'{prefix}_{mu}_{k}')
            cs.append(c)
            row += c * m
        varpi.append(row)
    return varpi, cs


def solve_affine(eqs, unknowns, rng):
    sol = sp.linsolve(eqs, unknowns)
    sol = list(sol)
    assert len(sol) == 1, 'inconsistent'
    s = sol[0]
    free = sorted(set().union(*[sp.sympify(e).free_symbols for e in s]) & set(unknowns), key=str)
    vals = {f: rand_rat(rng) for f in free}
    return {u: sp.sympify(e).subs(vals) for u, e in zip(unknowns, s)}


def onshell_omega(seed, block=False, w0=None, scale1=1, scale2=1, impose=True):
    """Return omega (polynomial matrix) with J(0)=dJ(0)=0 if impose."""
    rng = random.Random(seed)
    if w0 is None:
        w0 = random_omega0(rng, block)
    v2, c2 = poly_varpi('a', 2)
    w1 = d_form(v2)
    if impose:
        g = Geo(w0 + w1, deg=1)
        eqs = [at0(j) for j in g.J]
        s2 = solve_affine(eqs, c2, rng)
    else:
        s2 = {c: rand_rat(rng) for c in c2}
    w1n = (w1.subs(s2) * scale1)
    v3, c3 = poly_varpi('b', 3)
    w2 = d_form(v3)
    if impose:
        g = Geo(w0 + w1n + w2, deg=2)
        eqs = [at0(j) for j in g.J] + [at0(sp.diff(j, X[m])) for j in g.J for m in range(4)]
        s3 = solve_affine(eqs, c3, rng)
    else:
        s3 = {c: rand_rat(rng) for c in c3}
    w2n = w2.subs(s3) * scale2
    return sp.Matrix(w0 + w1n + w2n)


if __name__ == '__main__':
    import time
    t = time.time()
    w = onshell_omega(1)
    g = Geo(w)
    print('J(0)', [at0(j) for j in g.J])
    print('dJ(0)', [at0(sp.diff(j, X[m])) for j in g.J for m in range(4)])
    print('time', time.time() - t)
