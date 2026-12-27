"""Proposal 287 r1, EXPLORATORY (record only; not a claim of the payload): relax joint O(4) covariance.
W(omega) = Weyl_{G(omega)}(Z(omega)) with Z an arbitrary smooth function of the value of omega with values in algebraic
curvature tensors (20-dim).  Unknowns at the constant block omega0: Z(omega0) (20) and dZ/d omega_A (20 x 6).
Reports the nullity of the order-l^4 constant-block functional delta X[E_W](p) on the admissible two-jets, i.e. how
many first-order data of a covariance-breaking Weyl-type density survive the constant-block test.
Usage: python explore_noncov_287.py [seed]
"""
import sys, random, itertools, time
from fractions import Fraction as Fr
import numpy as np
import sympy as sp
import verify_287 as V

T0 = time.time()
R4 = V.R4


def acurv_basis():
    """basis of algebraic curvature tensors in 4D: S^2(Lambda^2) minus the totally antisymmetric part."""
    out = []
    P = V.PAIRS
    for a in range(6):
        for b in range(a, 6):
            Y = {k: V.D(0) for k in itertools.product(R4, repeat=4)}
            for (I, Jn) in ((a, b), (b, a)):
                m, n = P[I]; r, s = P[Jn]
                for (mm, nn, sg1) in ((m, n, 1), (n, m, -1)):
                    for (rr, ss, sg2) in ((r, s, 1), (s, r, -1)):
                        Y[(mm, nn, rr, ss)] = Y[(mm, nn, rr, ss)] + Fr(sg1 * sg2, 1 if a != b else 2)
            out.append(Y)
    return out


def weyl_E(Z, w):
    G, Gi, rho = V.geom(w)
    W = V.weyl_part(Z, G, Gi)
    return V.electric(W, Gi)


if __name__ == '__main__':
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    w0 = V.random_omega(random.Random(seed))
    bg = V.background(w0)
    cols, hi, trE, dtrE, _ = V.functionals(bg)
    basis = V.admissible(bg)
    Zs = acurv_basis()
    R3 = range(3)
    # reuse the machinery of V.functionals by temporarily substituting E-bar and dE
    B = np.array([[float(b[p]) for p in range(V.NPAR)] for b in basis])      # admissible basis (float)
    def fcol(col):
        v = np.zeros(V.NPAR)
        for p, x in col.items():
            v[p] = float(x)
        return B @ v
    colvecs = []
    for zi, Z in enumerate(Zs):
        Eb = [[e.a for e in row] for row in weyl_E(Z, V.wmat(w0))]
        dE = [[[e.b for e in row] for row in weyl_E(Z, V.wmat(w0, A, 1))] for A in range(6)]
        bg2 = dict(bg); bg2['Ep'] = Eb; bg2['dE'] = {'+': dE, '-': bg['dE']['-']}
        c2 = V.functionals(bg2)[0]
        colvecs.append(fcol(c2['f+']))
        for A in range(6):
            colvecs.append(fcol(c2[f'g+{A}']))
    M = np.array(colvecs).T
    sv = np.linalg.svd(M, compute_uv=False)
    sv = sv / sv[0]
    rk = int(np.sum(sv > 1e-9))
    print(f'seed {seed}: admissible potentials = {len(basis)}; unknowns = {M.shape[1]} (Z: 20, dZ: 120); '
          f'numerical rank = {rk} (sv gap {sv[rk-1]:.1e} -> {sv[rk] if rk < len(sv) else 0:.1e}); '
          f'nullity = {M.shape[1] - rk} [{time.time()-T0:.0f}s]')
    _, _, Vt = np.linalg.svd(M)
    N = Vt[rk:].T                                   # null space basis (140 x nullity)
    zrows = [7 * zi for zi in range(len(Zs))]
    Zpart = N[zrows, :]
    # map Z(omega0) components to their Weyl parts (10-dim): rank of Weyl image over the null space
    G, Gi, rho = V.geom(V.wmat(w0))
    Wimg = []
    for zi, Z in enumerate(Zs):
        W = V.weyl_part(Z, G, Gi)
        Wimg.append([float(W[k].a) for k in sorted(W)])
    Wimg = np.array(Wimg).T                          # 256 x 20
    WN = Wimg @ Zpart
    s2 = np.linalg.svd(WN, compute_uv=False) if WN.size else np.zeros(1)
    r2 = int(np.sum(s2 > 1e-9 * max(1.0, s2[0])))
    print(f'        rank of the Weyl parts of Z(omega0) over the null space = {r2} '
          f'(Weyl tensors at omega0: 10 dims; >0 means covariance-breaking Weyl data survive the constant block)')
