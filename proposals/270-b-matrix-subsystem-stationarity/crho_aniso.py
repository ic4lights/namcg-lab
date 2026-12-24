"""Proposal 270 r2, EXPLORATORY (record only, not part of the package's claims): avenue (1), orientation-dependent
edge densities.  Density c(omega, N) = cbar(rho) + sum_T lambda_T To(n, n), T in {E E, B B, E B, E C, B C} (symmetrised),
C = E x B, lambda_T functions of the (omega, u) invariants (rho, kappa, sigma = |E|^2 - |B|^2) to second order,
N = u ^ n the binormal of the edge, u the unit normal of the slice x^1 = 0 (0-based), E_i = omega(e_i, u),
B the slice-dual of omega restricted to the slice, To the traceless part on the slice, kappa = tr((G^{-1} omega)^2).
By Lemma W_aniso (aniso_lemma.py) the anisotropic part has no l^2 term and its l^4 term is
(4 pi/15) l^4 X[lambda To], X[S] = nabla^i nabla^j S_ij - (1/3) Ric^{ij} S_ij on the slice.  Stationarity at l^4
then requires  delta R_Pi(p) in span{L1, L2, delta X[phi To]}  with phi in {1, f, k, s, and their 6 products},
f = ln(rho/rho(p)), k = kappa - kappa(p), s = sigma - sigma(p): 2 + 50 columns.  By the moment argument only the
l = 0, 2 harmonics of c in n enter at l^4, so these tensors exhaust the l^4 content of a pointwise c(omega, N) up to
second-order Taylor terms of the coefficient functions.  The coefficients are fixed by (omega(p), u(p)), hence
common to all gradient scales s at fixed (seed, iso), which share omega(p) = w0 and the slice.
Prints, per background: span residuals for the nested column sets, numerical column ranks, a tooth inside the
first jet of delta h_Pi, internal checks (own R_Pi vs scalar_curv_slice, own L1/L2 vs slice_quantities, nabla nabla of
f h vs Laplacian); at s = 0: size of each column; per (seed, iso): joint fit across s in {0, 1/10, 1/2, 1}.
Also prints the singular values of delta omega(p) (F5: rank by SVD gap, no absolute tolerance).
Usage: python crho_aniso.py [seeds...]"""
import sys, random, time
from fractions import Fraction as F
import numpy as np
from jet2 import Jet, Geo, mat_mul, mat_inv_series
import variation as V
import variation2 as V2
from crho_span import slice_quantities

P = (0, 2, 3)
LC = np.zeros((3, 3, 3))
LC[0, 1, 2] = LC[1, 2, 0] = LC[2, 0, 1] = 1
LC[0, 2, 1] = LC[2, 1, 0] = LC[1, 0, 2] = -1


def cf(j, xs, e):
    return V.coef(j, tuple(P[a] for a in xs), e)


def pt0(j):
    return np.array([cf(j, (), 0), cf(j, (), 1)])


def pt1(j):
    return np.array([[cf(j, (a,), 0), cf(j, (a,), 1)] for a in range(3)])


def pt2(j):
    return np.array([[[cf(j, (a, b), e) * (2 if a == b else 1) for e in (0, 1)] for b in range(3)] for a in range(3)])


def dm(sub, *A):
    ins, out = sub.split('->')
    ins = ins.split(',')
    val = np.einsum(sub, *[a[..., 0] for a in A])
    lin = 0
    for k in range(len(A)):
        lin = lin + np.einsum(sub, *[A[q][..., 1] if q == k else A[q][..., 0] for q in range(len(A))])
    return np.stack([val, lin], axis=-1)


def tens_pts(T):
    Tp = np.array([[pt0(T[i][j]) for j in range(3)] for i in range(3)])
    dT = np.transpose(np.array([[pt1(T[i][j]) for j in range(3)] for i in range(3)]), (2, 0, 1, 3))
    ddT = np.transpose(np.array([[pt2(T[i][j]) for j in range(3)] for i in range(3)]), (2, 3, 0, 1, 4))
    return Tp, dT, ddT


def nabla2(Tp, dT, ddT, Gp, dG, Hi, Ric):
    S = dT - dm('kbi,kj->bij', Gp, Tp) - dm('kbj,ik->bij', Gp, Tp)
    dS = (ddT - dm('akbi,kj->abij', dG, Tp) - dm('kbi,akj->abij', Gp, dT)
          - dm('akbj,ik->abij', dG, Tp) - dm('kbj,aik->abij', Gp, dT))
    NS = dS - dm('kab,kij->abij', Gp, S) - dm('kai,bkj->abij', Gp, S) - dm('kaj,bik->abij', Gp, S)
    X1 = dm('ai,bj,abij->', Hi, Hi, NS)
    X2 = dm('ia,jb,ab,ij->', Hi, Hi, Ric, Tp)
    return X1, X2


def per_direction(g, check=False):
    z = Jet(V.B5)
    w, Gi, G4 = g.w, g.Gi, g.G
    h = [[G4[P[i]][P[j]] for j in range(3)] for i in range(3)]
    hi = mat_inv_series(h)
    low = [[[(h[l][m].d(P[q]) + h[l][q].d(P[m]) - h[m][q].d(P[l])) * 0.5 for q in range(3)] for m in range(3)]
           for l in range(3)]
    Gam = [[[sum((hi[a][l] * low[l][m][q] for l in range(3)), z) for q in range(3)] for m in range(3)] for a in range(3)]
    Gp = np.array([[[pt0(Gam[k][a][b]) for b in range(3)] for a in range(3)] for k in range(3)])
    dG = np.transpose(np.array([[[pt1(Gam[k][a][b]) for b in range(3)] for a in range(3)] for k in range(3)]),
                      (3, 0, 1, 2, 4))
    Hi = np.array([[pt0(hi[i][j]) for j in range(3)] for i in range(3)])
    Ric = (np.einsum('aamqe->mqe', dG) - np.einsum('qamae->mqe', dG)
           + dm('aab,bmq->mq', Gp, Gp) - dm('aqb,bma->mq', Gp, Gp))
    Rs = dm('mq,mq->', Hi, Ric)
    f = g.lnrho
    fp, df, ddf = pt0(f), pt1(f), pt2(f)
    lap = dm('ij,ij->', Hi, ddf) - dm('ij,kij,k->', Hi, Gp, df)
    grad2 = dm('ij,i,j->', Hi, df, df)
    # tensors
    inv11 = Gi[1][1].inv()
    Er = [sum((w[P[i]][m] * Gi[m][1] for m in range(4)), z) for i in range(3)]
    Bc = [sum((h[j][m] * w[P[k]][P[l]] * (0.5 * LC[m, k, l]) for m in range(3) for k in range(3) for l in range(3)
               if LC[m, k, l] != 0), z) for j in range(3)]
    ieb = (Gi[1][1] * g.rho).inv()
    TEE = [[Er[i] * Er[j] * inv11 for j in range(3)] for i in range(3)]
    wh = mat_mul([[w[P[i]][P[k]] for k in range(3)] for i in range(3)], hi)
    TBB = [[sum((wh[i][l] * w[P[l]][P[j]] for l in range(3)), z) for j in range(3)] for i in range(3)]
    TEB = [[(Er[i] * Bc[j] + Er[j] * Bc[i]) * 0.5 * ieb for j in range(3)] for i in range(3)]
    Ehi = [sum((hi[j][k] * Er[k] for k in range(3)), z) for j in range(3)]
    Cr = [sum((w[P[i]][P[j]] * Ehi[j] for j in range(3)), z) for i in range(3)]   # sqrt(G^11) (E x B)
    TEC = [[(Er[i] * Cr[j] + Er[j] * Cr[i]) * 0.5 * inv11 for j in range(3)] for i in range(3)]
    TBC = [[(Bc[i] * Cr[j] + Bc[j] * Cr[i]) * 0.5 * ieb for j in range(3)] for i in range(3)]
    E2 = sum((Er[i] * Ehi[i] for i in range(3)), z) * inv11
    B2 = sum((Bc[i] * hi[i][j] * Bc[j] for i in range(3) for j in range(3)), z) * (Gi[1][1] * g.rho * g.rho).inv()
    sig = E2 - B2
    sp_ = sig - sig.c[0]
    M = mat_mul(Gi, w)
    kap = sum((M[a][c] * M[c][a] for a in range(4) for c in range(4)), z)
    kp = kap - kap.c[0]
    weights = [None, f, kp, sp_, f * f, f * kp, f * sp_, kp * kp, kp * sp_, sp_ * sp_]
    cols = []
    for T in (TEE, TBB, TEB, TEC, TBC):
        tr = sum((hi[i][j] * T[i][j] for i in range(3) for j in range(3)), z)
        To = [[T[i][j] - h[i][j] * tr * (1.0 / 3) for j in range(3)] for i in range(3)]
        for wt in weights:
            S = To if wt is None else [[To[i][j] * wt for j in range(3)] for i in range(3)]
            X1, X2 = nabla2(*tens_pts(S), Gp, dG, Hi, Ric)
            cols.append((X1 - X2 / 3.0)[1])
    jet1 = [pt0(h[i][j])[1] for i in range(3) for j in range(i, 3)] + \
           [pt1(h[i][j])[a, 1] for i in range(3) for j in range(i, 3) for a in range(3)]
    chk = None
    if check:
        Rpi = V.scalar_curv_slice(g.G, [0, 2, 3])
        lapj, grad2j = slice_quantities(g)
        fh = [[h[i][j] * f for j in range(3)] for i in range(3)]
        X1, _ = nabla2(*tens_pts(fh), Gp, dG, Hi, Ric)
        chk = (abs(Rs[1] - V.coef(Rpi, (), 1)) + abs(Rs[0] - V.coef(Rpi, (), 0)),
               abs(lap[1] - V.coef(lapj, (), 1)) + abs(grad2[1] - V.coef(grad2j, (), 1)),
               abs(X1[1] - lap[1]) + abs(X1[0] - lap[0]))
    return Rs[1], lap[1], grad2[1], cols, jet1, chk


def _norm(cols):
    return [c / max(np.linalg.norm(c), 1e-300) for c in cols]


def res(y, cols):
    M = np.array(_norm(cols)).T
    c, *_ = np.linalg.lstsq(M, y, rcond=None)
    return np.linalg.norm(y - M @ c) / max(np.linalg.norm(y), 1e-300), c


def nrank(cols):
    s = np.linalg.svd(np.array(_norm(cols)).T, compute_uv=False)
    return int((s > 1e-8 * s[0]).sum())


WN = ('', '*f', '*k', '*s', '*ff', '*fk', '*fs', '*kk', '*ks', '*ss')
NAMES = [f'{t}{w}' for t in ('EE', 'BB', 'EB', 'EC', 'BC') for w in WN]
NC = len(NAMES)
T0 = [10 * t for t in range(5)]


SETS = [('r1{L1,L2}', ()),
        ('+EE,BB,EB const(3)', (0, 10, 20)),
        ('+EE,BB,EB rho(9)', tuple(t + k for t in (0, 10, 20) for k in (0, 1, 4))),
        ('+EE,BB,EB rho,kappa(18)', tuple(t + k for t in (0, 10, 20) for k in (0, 1, 2, 4, 5, 7))),
        ('+5T rho,kappa,sigma(50)', tuple(range(50)))]


def background(seed, iso, s):
    if iso:
        t = F(random.Random(seed).randint(2, 9), 4)
        return V2.background_theta(seed, s, True, t, t)
    return V2.background(seed, s, True)


def run(seeds):
    worst_chk = 0.0
    for seed in seeds:
        for iso in (False, True):
            stack = []
            for s in (F(0), F(1, 10), F(1, 2), F(1)):
                t0 = time.time()
                bg = background(seed, iso, s)
                npert = 4 * len(V.PMONS)
                cons = lambda v: V.constraints(Geo(V.omega_jets(bg, v, V.PMONS)))
                b = np.array(cons([0.0] * npert))
                A = np.array([np.array(cons([1.0 if i == k else 0.0 for i in range(npert)])) - b
                              for k in range(npert)]).T
                _, sv, Vt = np.linalg.svd(A)
                r = int((sv > 1e-9 * sv[0]).sum())
                N = Vt[r:].T
                rows, W0 = [], []
                for c in range(N.shape[1]):
                    g = Geo(V.omega_jets(bg, list(N[:, c]), V.PMONS))
                    dR, L1, L2, X, j1, chk = per_direction(g, check=(c < 2))
                    if chk:
                        worst_chk = max(worst_chk, max(chk))
                    rows.append([dR, L1, L2] + X + j1)
                    W0.append([V.coef(g.w[a][d], (), 1) for a in range(4) for d in range(a + 1, 4)])
                R = np.array(rows)
                dR, L1, L2, X, J1 = R[:, 0], R[:, 1], R[:, 2], R[:, 3:3 + NC], R[:, 3 + NC:]
                sw = np.linalg.svd(np.array(W0), compute_uv=False)
                tag = f'seed={seed} iso={iso} s={float(s):.2f} nullity={N.shape[1]}'
                swtxt = np.array2string(sw / sw[0], precision=1)
                stack.append((s, dR, L1, L2, X, J1))
                if s == 0:
                    print(f'{tag} CONTROL |dR|max={np.abs(dR).max():.1e} |L1|,|L2|max={np.abs(L1).max():.1e},'
                          f'{np.abs(L2).max():.1e} column norms: ' +
                          ' '.join(f'{n}={np.linalg.norm(X[:, k]):.1e}' for k, n in enumerate(NAMES)) +
                          f' sv(domega(p))={swtxt} [{time.time()-t0:.0f}s]', flush=True)
                    continue
                base = [L1, L2]
                sets = {nm: base + [X[:, k] for k in ks] for nm, ks in SETS}
                out = []
                for nm, cs in sets.items():
                    rr, _ = res(dR, cs)
                    out.append(f'{nm}:{rr:.2e}/rk{nrank(cs)}')
                full = sets[SETS[-1][0]]
                rng = np.random.default_rng(seed + 7)
                t1j = J1 @ rng.normal(size=J1.shape[1])
                rt, _ = res(t1j, full)
                rj, _ = res(dR, list(J1.T))
                pc = np.array(full).T @ rng.normal(size=len(full))
                rpc, _ = res(pc, full)
                print(f'{tag} RES ' + ' '.join(out) + f' | dR in 1jet(dh): {rj:.1e} rk1jet={nrank(list(J1.T))}'
                      f' TOOTH-1jet={rt:.3f} PC={rpc:.1e} sv(domega(p))={swtxt} [{time.time()-t0:.0f}s]', flush=True)
            # joint fit across s (common coefficients; s = 0 rows have target ~0)
            for nm, ks in SETS[1:]:
                y = np.concatenate([st[1] for st in stack])
                M = np.vstack([np.column_stack([st[2], st[3]] + [st[4][:, k] for k in ks]) for st in stack])
                sc = np.linalg.norm(M, axis=0)
                M = M / sc
                c, *_ = np.linalg.lstsq(M, y, rcond=None)
                rr = np.linalg.norm(y - M @ c) / np.linalg.norm(y)
                c = c / sc
                sres = [np.linalg.norm(st[1] - np.column_stack([st[2], st[3]] + [st[4][:, k] for k in ks]) @ c)
                        / max(np.linalg.norm(st[1]), 1e-300) for st in stack[1:]]
                cst = np.linalg.norm(np.column_stack([stack[0][2], stack[0][3]] + [stack[0][4][:, k] for k in ks]) @ c)
                print(f'JOINT seed={seed} iso={iso} {nm}: RES={rr:.3e} per-s(0.1,0.5,1)=' +
                      ','.join(f'{x:.2e}' for x in sres) + f' |fit at s=0|={cst:.1e}', flush=True)
    print(f'CHECKS max (own R_Pi vs scalar_curv_slice; own L1,L2 vs slice_quantities; nabla^2(f h) vs Lap f) = '
          f'{worst_chk:.1e}')


if __name__ == '__main__':
    run([int(a) for a in sys.argv[1:]] or [5, 8, 21])
