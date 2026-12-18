"""Exploration: null spaces of the P and P_* systems, Method A (pointwise)."""
import sympy as sp

x1, x2, x3, x4 = sp.symbols('x1 x2 x3 x4', real=True)
X = [x1, x2, x3, x4]
P4 = [1, -1, 1, 1]
L4 = [-1, 1, 1, 1]


def blockTh(t1, t2):
    T = sp.zeros(4)
    T[0, 1] = t1; T[1, 0] = -t1; T[2, 3] = t2; T[3, 2] = -t2
    return T


def build(t1, t2, prof):
    A, C, B3, B4 = prof
    varpi = [-A * x2 + C * x1, A * x1 + C * x2, B3, B4]
    D = lambda e, i: sp.expand(sp.diff(e, X[i]))
    Thb = blockTh(t1, t2)
    omb = Thb.inv()
    dal = sp.Matrix(4, 4, lambda i, j: sp.expand(D(varpi[j], i) - D(varpi[i], j)))
    Th1 = (-(Thb * dal * Thb)).applyfunc(sp.expand)
    drho = sp.expand(omb[0, 1] * dal[2, 3] + omb[2, 3] * dal[0, 1])
    dG = (Th1.T * Thb + Thb.T * Th1).applyfunc(sp.expand)
    N = [[[sp.expand(sum(Thb[a, c] * D(Th1[n, m], a) for a in range(4))) for m in range(4)]
          for n in range(4)] for c in range(4)]
    return drho, dG, N, dal


def residuals(t1, t2, prof, Lvec):
    drho, dG, N, dal = build(t1, t2, prof)
    out = [drho]
    for a in range(4):
        for b in range(4):
            out.append(sp.expand(dG[a, b] - sp.Integer(P4[a] * P4[b]) * dG[a, b].subs(x2, -x2)))
    for c in range(4):
        for n in range(4):
            for m in range(4):
                out.append(sp.expand(N[c][n][m]
                                     - sp.Integer(P4[c] * Lvec[n] * Lvec[m]) * N[c][n][m].subs(x2, -x2)))
    return out


def system(t1, t2, deg, Lvec):
    mons = [ (x1**2+x2**2)**i * x3**j * x4**k
             for i in range(deg+1) for j in range(deg+1) for k in range(deg+1) if i+j+k <= deg ]
    unk = []
    profs = []
    for nm in ('a', 'c', 'b3', 'b4'):
        cs = [sp.Symbol('%s_%d' % (nm, i)) for i in range(len(mons))]
        unk.extend(cs)
        profs.append(sum(c * m for c, m in zip(cs, mons)))
    eqs = residuals(t1, t2, profs, Lvec)
    rows = []
    for e in eqs:
        e = sp.expand(e)
        if e == 0:
            continue
        p = sp.Poly(e, *X)
        for mono, cf in p.terms():
            rows.append([cf.coeff(c, 1) for c in unk])
    M = sp.Matrix(rows)
    return M, unk, mons, profs


for Lvec, tag in [(P4, 'P'), (L4, 'P*')]:
    for deg in (2, 3):
        for (t1, t2) in [(1, 3), (1, 1)]:
            t1 = sp.nsimplify(t1); t2 = sp.nsimplify(t2)
            M, unk, mons, profs = system(t1, t2, deg, Lvec)
            ns = M.nullspace()
            print('%s deg=%d (t1,t2)=(%s,%s): unknowns=%d rank=%d nullity=%d' %
                  (tag, deg, t1, t2, len(unk), M.rank(), len(ns)))
            # show the null space basis profiles compactly
            for j, v in enumerate(ns):
                pA = sum(v[i] * m for i, m in enumerate(mons))
                pC = sum(v[len(mons)+i] * m for i, m in enumerate(mons))
                pB3 = sum(v[2*len(mons)+i] * m for i, m in enumerate(mons))
                pB4 = sum(v[3*len(mons)+i] * m for i, m in enumerate(mons))
                print('   basis[%d]: A=%s C=%s B3=%s B4=%s' % (j, pA, pC, pB3, pB4))