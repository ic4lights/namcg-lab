"""Random on-shell jets (float or exact): omega = w0 + d varpi, J(0) = 0, dJ(0) = 0."""
import itertools
from fractions import Fraction
import numpy as np
import sympy as sp
from jet2 import Basis, Jet, Geo, closed_omega

MON2 = [m for m in Basis(3).mons if sum(m) == 2]
MON3 = [m for m in Basis(3).mons if sum(m) == 3]
MON4 = [m for m in Basis(4).mons if sum(m) == 4]


def coeffs_to_varpi(vec2, vec3, vec4=None):
    vp = [dict() for _ in range(4)]
    for mu in range(4):
        for k, m in enumerate(MON2):
            vp[mu][m] = vec2[mu * len(MON2) + k]
        for k, m in enumerate(MON3):
            vp[mu][m] = vec3[mu * len(MON3) + k]
        if vec4 is not None:
            for k, m in enumerate(MON4):
                vp[mu][m] = vec4[mu * len(MON4) + k]
    return vp


def J_jets(B, w0, vec2, vec3, exact=False, vec4=None):
    g = Geo(closed_omega(B, w0, coeffs_to_varpi(vec2, vec3, vec4), exact))
    return g


def affine_system(fun, nvar, zero):
    """fun(vec)->list of values, affine in vec. Return (A, b) with fun(v)=A v + b."""
    b = np.array(fun([zero] * nvar), dtype=object)
    cols = []
    for i in range(nvar):
        e = [zero] * nvar
        e[i] = zero + 1
        cols.append(np.array(fun(e), dtype=object) - b)
    A = np.array(cols, dtype=object).T
    return A, b


def exact_solve(A, b, rng):
    M = sp.Matrix(A.tolist())
    bb = sp.Matrix(b.tolist())
    sol, params = M.gauss_jordan_solve(-bb)
    vals = {p: sp.Rational(rng.randint(-8, 8), 4) for p in params}
    s = sol.subs(vals)
    return [Fraction(int(sp.fraction(v)[0]), int(sp.fraction(v)[1])) for v in s]


def float_solve(A, b, rng):
    A = np.array(A, dtype=float)
    b = np.array(b, dtype=float)
    x0, *_ = np.linalg.lstsq(A, -b, rcond=None)
    _, s, Vt = np.linalg.svd(A)
    r = int((s > 1e-10 * s[0]).sum())
    N = Vt[r:].T
    return list(x0 + N @ rng.normal(size=N.shape[1]))


def onshell(seed, exact=False, w0=None, s2=1.0, s3=1.0, impose=True, D=2):
    """Return Geo at degree D (D>=2) with J(0)=dJ(0)=0 (if impose). s2,s3 scale the free jets."""
    B = Basis(D)
    if exact:
        import random
        rng = random.Random(seed)
        zero = Fraction(0)
        if w0 is None:
            while True:
                w0 = [[Fraction(0)] * 4 for _ in range(4)]
                for i in range(4):
                    for j in range(i + 1, 4):
                        v = Fraction(rng.randint(-12, 12), 4)
                        w0[i][j], w0[j][i] = v, -v
                if sp.Matrix(w0).det() != 0:
                    break
        n2, n3 = 4 * len(MON2), 4 * len(MON3)
        if impose:
            f2 = lambda v: [j.c[0] for j in J_jets(Basis(1), w0, v, [zero] * n3, True).J]
            A, b = affine_system(f2, n2, zero)
            v2 = exact_solve(A, b, rng)
            v2 = [x * Fraction(s2) for x in v2]
            def f3(v):
                g = J_jets(Basis(2), w0, v2, v, True)
                out = [j.c[0] for j in g.J]
                for j in g.J:
                    for m in range(4):
                        out.append(j.d(m).c[0])
                return out
            A, b = affine_system(f3, n3, zero)
            v3 = exact_solve(A, b, rng)
        else:
            v2 = [Fraction(rng.randint(-8, 8), 4) * Fraction(s2) for _ in range(n2)]
            v3 = [Fraction(rng.randint(-8, 8), 4) for _ in range(n3)]
        return J_jets(B, w0, v2, v3, True), (w0, v2, v3)
    rng = np.random.default_rng(seed)
    if w0 is None:
        a = rng.normal(size=(4, 4))
        w0 = (a - a.T).tolist()
    n2, n3 = 4 * len(MON2), 4 * len(MON3)
    if impose:
        f2 = lambda v: [j.c[0] for j in J_jets(Basis(1), w0, v, [0.0] * n3).J]
        A, b = affine_system(f2, n2, 0.0)
        v2 = [x * s2 for x in float_solve(A, b, rng)]
        def f3(v):
            g = J_jets(Basis(2), w0, v2, v)
            out = [j.c[0] for j in g.J]
            for j in g.J:
                for m in range(4):
                    out.append(j.d(m).c[0])
            return out
        A, b = affine_system(f3, n3, 0.0)
        v3 = [x * s3 for x in float_solve(A, b, rng)]
    else:
        v2 = list(rng.normal(size=n2) * s2)
        v3 = list(rng.normal(size=n3) * s3)
    return J_jets(B, w0, v2, v3), (w0, v2, v3)


if __name__ == '__main__':
    import time
    t = time.time()
    g, _ = onshell(1)
    print('J0', [round(j.c[0], 14) for j in g.J])
    print('dJ0', max(abs(j.d(m).c[0]) for j in g.J for m in range(4)))
    print('t', time.time() - t)
