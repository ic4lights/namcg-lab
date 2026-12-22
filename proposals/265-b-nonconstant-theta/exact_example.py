"""Exact rational first-order example about a nonconstant on-shell background (proposal 265).

Background: variation2.background(seed, s, symmetric=True): block (theta1,theta2), on shell at p (J = dJ = 0),
slice x^1 = 0 (0-based) with vanishing background extrinsic curvature at p (Gamma^1_ij(p) = 0).
Perturbation: exact rational vector in the null space of the 35 constraints (delta J, d delta J at p;
delta rho through second order at p).  e is a nilpotent fifth jet variable (e^2 terms never reach e^1 coefficients).
Prints exact delta R_Pi(p), delta[Ein(n,n)](p), the check delta R_Pi = -2 delta Ein(n,n), and the
constant-block control (s = 0), which must give 0 (item 256).
Usage: python exact_example.py SEED S_NUM S_DEN [PSEED]
"""
import sys
import random
from fractions import Fraction as F
import sympy as sp
import jet2
from jet2 import Basis, Jet, Geo, mat_mul
from onshell2 import MON2, MON3, affine_system
import variation as V
from variation2 import background

B5 = V.B5
E = 4


def omega_jets_exact(bg, pert_vec, pert_mons):
    w0, v2, v3 = bg
    W = [[Jet.const(B5, F(w0[i][j]), True) for j in range(4)] for i in range(4)]
    def add(nu, m4, val, epow):
        for mu in range(4):
            if m4[mu] == 0:
                continue
            mm = list(m4) + [epow]
            mm[mu] -= 1
            if sum(mm) > V.D:
                continue
            k = B5.idx[tuple(mm)]
            W[mu][nu].c[k] += m4[mu] * val
            W[nu][mu].c[k] -= m4[mu] * val
    for nu in range(4):
        for k, m in enumerate(MON2):
            add(nu, m, F(v2[nu * len(MON2) + k]), 0)
        for k, m in enumerate(MON3):
            add(nu, m, F(v3[nu * len(MON3) + k]), 0)
        for k, m in enumerate(pert_mons):
            add(nu, m, F(pert_vec[nu * len(pert_mons) + k]), 1)
    return W


def scal_slice_exact(Gm, idx):
    excl = [k for k in range(4) if k not in idx]
    def restrict(j):
        out = Jet(B5, exact=True)
        for k, m in enumerate(B5.mons):
            if all(m[q] == 0 for q in excl):
                out.c[k] = j.c[k]
        return out
    n = len(idx)
    h = [[restrict(Gm[idx[i]][idx[j]]) for j in range(n)] for i in range(n)]
    hi = jet2.mat_inv_series(h)
    z = Jet(B5, exact=True)
    half = F(1, 2)
    dd = lambda j, a: j.d(idx[a])
    low = [[[(dd(h[l][m], q) + dd(h[l][q], m) - dd(h[m][q], l)) * half for q in range(n)] for m in range(n)] for l in range(n)]
    Gam = [[[sum((hi[a][l] * low[l][m][q] for l in range(n)), z) for q in range(n)] for m in range(n)] for a in range(n)]
    Rs = z
    for m in range(n):
        for q in range(n):
            e = z
            for a in range(n):
                e = e + dd(Gam[a][m][q], a) - dd(Gam[a][m][a], q)
                for b in range(n):
                    e = e + Gam[a][a][b] * Gam[b][m][q] - Gam[a][q][b] * Gam[b][m][a]
            Rs = Rs + hi[m][q] * e
    return Rs


def ein_nn_exact(g, k=1):
    R, _ = g.ricci()
    Gi = g.Gi
    z = Jet(B5, exact=True)
    Rsc = sum((Gi[m][n] * R[m][n] for m in range(4) for n in range(4)), z)
    num = sum((Gi[m][k] * Gi[n][k] * R[m][n] for m in range(4) for n in range(4)), z)
    return num * Gi[k][k].inv() - Rsc * F(1, 2)


def run(seed, s, pseed=3, nmon=None):
    bg = background(seed, s, True)
    PM = V.PMONS if nmon is None else [m for m in V.PMONS if sum(m) >= 2][:nmon]
    npert = 4 * len(PM)
    z = F(0)
    cons = lambda v: V.constraints(Geo(omega_jets_exact(bg, v, PM)))
    A, b = affine_system(cons, npert, z)
    assert all(x == 0 for x in b)
    M = sp.Matrix(A.tolist())
    ns = M.nullspace()
    rng = random.Random(pseed)
    v = sp.zeros(npert, 1)
    for vec in ns[:3]:
        v += sp.Rational(rng.randint(1, 3), 1) * vec
    v = [F(int(sp.fraction(x)[0]), int(sp.fraction(x)[1])) for x in v]
    g = Geo(omega_jets_exact(bg, v, PM))
    cres = [x for x in V.constraints(g) if x != 0]
    Rpi = scal_slice_exact(g.G, [0, 2, 3])
    ein = ein_nn_exact(g)
    dR = V.coef(Rpi, (), 1)
    dE = V.coef(ein, (), 1)
    return dict(theta=(-1 / bg[0][0][1], -1 / bg[0][2][3]), rank=M.rank(), nullity=len(ns),
                nonzero_constraints=len(cres), dRpi=dR, dEin_nn=dE, gauss_check=(dR == -2 * dE))


if __name__ == '__main__':
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    s = F(int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else F(1, 10)
    pseed = int(sys.argv[4]) if len(sys.argv) > 4 else 3
    nmon = int(sys.argv[5]) if len(sys.argv) > 5 else None
    out = run(seed, s, pseed, nmon)
    for k, v in out.items():
        print(f'{k}: {v}' + (f'  (~{float(v):.6g})' if isinstance(v, F) else ''))
