"""First-order variation about a NONCONSTANT on-shell background (proposal 265).

Background: omega_bar = w0 + d varpi_bar with J(0)=dJ(0)=0 at p=0 (exact rational jets, onshell2.onshell(exact=True)).
Perturbation: omega = omega_bar + e d varpi', e nilpotent (5th jet variable, only e^1 read off).
Constraints on varpi' at p: dJ = d(dJ) = 0 (20), d rho = d(d rho) = d(dd rho) = 0 (15)  [delta rho = 0 to 2nd order].
Output: delta R_Pi(0) for the slice x^1 = 0 (0-based index 1, i.e. the manuscript's x^2 = 0), with the
background extrinsic curvature of the slice at p, and the Gauss split delta R_Pi = -2 delta Ein(n,n) + delta(K^2-|K|^2).
Float arithmetic for the perturbation solve (least-norm + random null vector); exact background.
"""
import itertools
import sys
import numpy as np
from fractions import Fraction
from jet2 import Basis, Jet, Geo
from onshell2 import onshell, MON2, MON3

NV = 5          # x0..x3, e
D = 3
B5 = Basis(D, NV)
E = 4


def mono(*pw):
    return tuple(pw)


def coef(j, xs=(), epow=0):
    e = [0] * NV
    for i in xs:
        e[i] += 1
    e[E] = epow
    return j.c[B5.idx[tuple(e)]]


def omega_jets(bg, pert_vec, pert_mons):
    """bg = (w0, v2, v3) exact background; pert on monomials pert_mons (4-var tuples), times e."""
    w0, v2, v3 = bg
    W = [[Jet.const(B5, float(w0[i][j])) for j in range(4)] for i in range(4)]
    def add_varpi(nu, m4, val, epow):
        for mu in range(4):
            if m4[mu] == 0:
                continue
            mm = list(m4) + [epow]
            mm[mu] -= 1
            if sum(mm) > D:
                continue
            k = B5.idx[tuple(mm)]
            W[mu][nu].c[k] += m4[mu] * val
            W[nu][mu].c[k] -= m4[mu] * val
    for nu in range(4):
        for k, m in enumerate(MON2):
            add_varpi(nu, m, float(v2[nu * len(MON2) + k]), 0)
        for k, m in enumerate(MON3):
            add_varpi(nu, m, float(v3[nu * len(MON3) + k]), 0)
        for k, m in enumerate(pert_mons):
            add_varpi(nu, m, pert_vec[nu * len(pert_mons) + k], 1)
    return W


PMONS = [m for m in Basis(3).mons if 1 <= sum(m) <= 3]


def constraints(g):
    out = []
    for j in g.J:
        out.append(coef(j, (), 1))
        for m in range(4):
            out.append(coef(j, (m,), 1))
    r = g.rho
    out.append(coef(r, (), 1))
    for m in range(4):
        out.append(coef(r, (m,), 1))
    for m in range(4):
        for n in range(m, 4):
            out.append(coef(r, (m, n), 1))
    return out


def scalar_curv_slice(Gm, idx):
    """Scalar curvature (as 5-var jet, valid at x=0) of metric Gm restricted to coordinates idx (slice x_k=0 others).
    Restriction: drop monomials containing excluded coordinates."""
    excl = [k for k in range(4) if k not in idx]
    def restrict(j):
        out = Jet(B5)
        for k, m in enumerate(B5.mons):
            if all(m[q] == 0 for q in excl):
                out.c[k] = j.c[k]
        return out
    n = len(idx)
    h = [[restrict(Gm[idx[i]][idx[j]]) for j in range(n)] for i in range(n)]
    # inverse via Neumann about value at 0 (constant part, e-free)
    from jet2 import mat_mul
    h0 = np.array([[h[i][j].c[0] for j in range(n)] for i in range(n)])
    h0i = np.linalg.inv(h0)
    T0 = [[Jet.const(B5, h0i[i][j]) for j in range(n)] for i in range(n)]
    dh = [[h[i][j] - Jet.const(B5, h0[i][j]) for j in range(n)] for i in range(n)]
    hi, term = T0, T0
    for _ in range(D):
        term = mat_mul(mat_mul(term, dh), T0)
        term = [[-x for x in r] for r in term]
        hi = [[hi[i][j] + term[i][j] for j in range(n)] for i in range(n)]
    z = Jet(B5)
    dd = lambda j, a: j.d(idx[a])
    low = [[[(dd(h[l][m], q) + dd(h[l][q], m) - dd(h[m][q], l)) * 0.5 for q in range(n)] for m in range(n)] for l in range(n)]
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


def einstein_nn(g, normal_idx=1):
    R, _ = g.ricci()
    Gi = g.Gi
    z = Jet(B5)
    Rsc = sum((Gi[m][n] * R[m][n] for m in range(4) for n in range(4)), z)
    # unit normal covector n_mu = delta_mu^k / sqrt(G^{kk}); Ein(n,n) = n^mu n^nu Ein_mu_nu with n^mu = G^{mu k}/sqrt(G^{kk})
    k = normal_idx
    num = sum((Gi[m][k] * Gi[n][k] * R[m][n] for m in range(4) for n in range(4)), z)
    gkk = Gi[k][k]
    # Ein(n,n) = num/gkk - Rsc/2
    return num * gkk.inv() - Rsc * 0.5, Rsc


def run(seed_bg, seed_p, s2=Fraction(1), verbose=True):
    g4, bg = onshell(seed_bg, exact=True, s2=s2)
    rng = np.random.default_rng(seed_p)
    npert = 4 * len(PMONS)
    zero = [0.0] * npert
    def cons(v):
        return constraints(Geo(omega_jets(bg, v, PMONS)))
    b = np.array(cons(zero))
    A = np.array([np.array(cons([1.0 if i == k else 0.0 for i in range(npert)])) - b for k in range(npert)]).T
    _, s, Vt = np.linalg.svd(A)
    r = int((s > 1e-9 * s[0]).sum())
    N = Vt[r:].T
    v = N @ rng.normal(size=N.shape[1])
    g = Geo(omega_jets(bg, list(v), PMONS))
    cres = max(abs(x) for x in constraints(g))
    Rpi = scalar_curv_slice(g.G, [0, 2, 3])
    dRpi = coef(Rpi, (), 1)
    Rpi0 = coef(Rpi, (), 0)
    ein, Rsc = einstein_nn(g)
    dEin = coef(ein, (), 1)
    return dict(dRpi=dRpi, Rpi0=Rpi0, dEin_nn=dEin, cres=cres, nullity=N.shape[1], rank=r,
                bg_grad=max(abs(float(x)) for x in bg[1]))


if __name__ == '__main__':
    for sb, sp_ in [(11, 1), (11, 2), (12, 3), (13, 4)]:
        out = run(sb, sp_)
        print(sb, sp_, {k: (round(v, 10) if isinstance(v, float) else v) for k, v in out.items()})
