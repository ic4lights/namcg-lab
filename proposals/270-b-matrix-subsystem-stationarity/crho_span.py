"""Proposal 270: can a configuration-dependent area coefficient c(rho) (matrix-state-density regulator) cancel
the small-ball defect (4 pi/15) l^4 delta S_nn of items 265/266?

Reduction (see proposal-r1.md, Lemma W and Lemma R): for every rho-dependent coefficient c = c0 exp F(ln rho)
and every ball prescription in the family 'geodesic balls of exp(2 psi(ln rho)) G at fixed volume of that metric',
the fixed-volume first variation at order l^4 cancels iff, at p, on all admissible directions,
      delta R_Pi  =  alpha * delta(Delta_Pi) ln rho  +  beta * delta(g_Pi^{ij}) V_i V_j
for constants alpha, beta fixed by F', F'', psi', psi'' at rho(p).
This script tests that span condition on the admissible directions (delta rho = 0 to 2nd order at p,
delta J = 0 to 1st order at p) about exact on-shell nonconstant backgrounds (J = dJ = 0 at p, slice x^1 = 0
totally geodesic at p), using the item-265 jet machinery (copied verbatim, hashes in proposal).

Also: (i) the dilaton part S^rho_nn = -nabla_n nabla_n ln rho + (1/2) Box ln rho of delta S_nn tested separately;
(ii) rank of the map direction -> delta omega(p) restricted to delta Pf = 0 (Lemma R: must be 5);
(iii) positive control (a synthetic functional in the span must give residual ~ 1e-12) and tooth
(a random functional must give residual O(1)); (iv) constant-block control (s = 0: delta R_Pi = 0 identically).
Usage: python crho_span.py [seeds...]   default seeds 5 8 21
"""
import sys
from fractions import Fraction as F
import numpy as np
from jet2 import Jet, mat_mul
import variation as V
import variation2 as V2

E = V.E


def restrict3(j, excl=(1,)):
    out = Jet(V.B5)
    for k, m in enumerate(V.B5.mons):
        if all(m[q] == 0 for q in excl):
            out.c[k] = j.c[k]
    return out


def slice_quantities(g, idx=(0, 2, 3)):
    n = 3
    h = [[restrict3(g.G[idx[i]][idx[j]]) for j in range(n)] for i in range(n)]
    h0 = np.array([[h[i][j].c[0] for j in range(n)] for i in range(n)])
    h0i = np.linalg.inv(h0)
    T0 = [[Jet.const(V.B5, h0i[i][j]) for j in range(n)] for i in range(n)]
    dh = [[h[i][j] - Jet.const(V.B5, h0[i][j]) for j in range(n)] for i in range(n)]
    hi, term = T0, T0
    for _ in range(V.D):
        term = mat_mul(mat_mul(term, dh), T0)
        term = [[-x for x in r] for r in term]
        hi = [[hi[i][j] + term[i][j] for j in range(n)] for i in range(n)]
    z = Jet(V.B5)
    dd = lambda j, a: j.d(idx[a])
    low = [[[(dd(h[l][m], q) + dd(h[l][q], m) - dd(h[m][q], l)) * 0.5 for q in range(n)] for m in range(n)]
           for l in range(n)]
    Gam = [[[sum((hi[a][l] * low[l][m][q] for l in range(n)), z) for q in range(n)] for m in range(n)]
           for a in range(n)]
    f = restrict3(g.lnrho)
    df = [dd(f, i) for i in range(n)]
    lap = z
    grad2 = z
    for i in range(n):
        for j in range(n):
            hess = dd(df[j], i) - sum((Gam[k][i][j] * df[k] for k in range(n)), z)
            lap = lap + hi[i][j] * hess
            grad2 = grad2 + hi[i][j] * df[i] * df[j]
    return lap, grad2


def dilaton_nn(g, k=1):
    """S^rho_nn = -n^m n^n Hess_mn ln rho + (1/2) Box ln rho, unit normal of the slice x^k = 0."""
    _, Gam = g.ricci()
    z = Jet(V.B5)
    f = g.lnrho
    df = [f.d(m) for m in range(4)]
    Hs = [[df[nn].d(m) - sum((Gam[a][m][nn] * df[a] for a in range(4)), z) for nn in range(4)] for m in range(4)]
    Gi = g.Gi
    box = sum((Gi[m][nn] * Hs[m][nn] for m in range(4) for nn in range(4)), z)
    num = sum((Gi[m][k] * Gi[nn][k] * Hs[m][nn] for m in range(4) for nn in range(4)), z)
    return -(num * Gi[k][k].inv()) + box * 0.5


def functionals(bg):
    npert = 4 * len(V.PMONS)
    zero = [0.0] * npert
    cons = lambda v: V.constraints(Geo(V.omega_jets(bg, v, V.PMONS)))
    b = np.array(cons(zero))
    A = np.array([np.array(cons([1.0 if i == k else 0.0 for i in range(npert)])) - b for k in range(npert)]).T
    _, sv, Vt = np.linalg.svd(A)
    r = int((sv > 1e-9 * sv[0]).sum())
    N = Vt[r:].T
    rows = []
    domega0 = []
    cres = 0.0
    for col in range(N.shape[1]):
        v = N[:, col]
        g = Geo(V.omega_jets(bg, list(v), V.PMONS))
        cres = max(cres, max(abs(x) for x in V.constraints(g)))
        Rpi = V.scalar_curv_slice(g.G, [0, 2, 3])
        ein, _ = V.einstein_nn(g)
        lap, grad2 = slice_quantities(g)
        srho = dilaton_nn(g)
        rows.append([V.coef(Rpi, (), 1), -2 * V.coef(ein, (), 1), V.coef(lap, (), 1), V.coef(grad2, (), 1),
                     V.coef(srho, (), 1), V.coef(ein, (), 1)])
        domega0.append([V.coef(g.w[a][c], (), 1) for a in range(4) for c in range(a + 1, 4)])
    return np.array(rows), np.array(domega0), cres, N.shape[1]


Geo = V.Geo


def span_residual(y, cols):
    M = np.array(cols).T
    coef, *_ = np.linalg.lstsq(M, y, rcond=None)
    res = y - M @ coef
    return np.linalg.norm(res) / max(np.linalg.norm(y), 1e-300), coef


def run(seeds):
    print('columns: dR_Pi, -2 dEin_nn, d(Lap_Pi) ln rho, d(g^ij) V_i V_j, dS^rho_nn, dS_nn(=dEin_nn on shell)')
    summary = []
    for seed in seeds:
        for iso in (False, True):
            for s in (F(0), F(1, 10), F(1, 2), F(1)):
                if iso:
                    import random
                    t = F(random.Random(seed).randint(2, 9), 4)
                    bg = V2.background_theta(seed, s, True, t, t)
                else:
                    bg = V2.background(seed, s, True)
                Fm, W0, cres, nul = functionals(bg)
                dR, m2E, L1, L2, Srho, Snn = Fm.T
                gauss = np.linalg.norm(dR - m2E) / max(np.linalg.norm(dR), 1e-300)
                rank_w0 = np.linalg.matrix_rank(W0, tol=1e-9 * max(np.abs(W0).max(), 1e-300))
                tag = f'seed={seed} iso={iso} s={float(s):.2f} nullity={nul} cres={cres:.1e}'
                if s == 0:
                    print(f'{tag}  CONTROL |dR_Pi|max={np.abs(dR).max():.1e} |dS_nn|max={np.abs(Snn).max():.1e} '
                          f'rank(domega(p))={rank_w0}', flush=True)
                    summary.append(('ctrl', np.abs(dR).max()))
                    continue
                res_full, cf = span_residual(dR, [L1, L2])
                res_rho, cr = span_residual(-2 * Srho, [L1, L2])
                res_tors, _ = span_residual(-2 * (Snn - Srho), [L1, L2])
                # positive control: synthetic functional inside the span
                synth = 1.7 * L1 - 0.4 * L2
                res_pc, cpc = span_residual(synth, [L1, L2])
                # tooth: random functional
                rnd = np.random.default_rng(seed + 1000).normal(size=len(dR))
                res_tooth, _ = span_residual(rnd, [L1, L2])
                print(f'{tag} gauss={gauss:.1e} rank(domega(p))={rank_w0} |dR|={np.linalg.norm(dR):.3e} '
                      f'RES_full={res_full:.4f} (alpha,beta)=({cf[0]:+.3f},{cf[1]:+.3f}) RES_dilaton={res_rho:.4f} '
                      f'RES_torsion={res_tors:.4f} PC={res_pc:.1e} coef=({cpc[0]:.3f},{cpc[1]:.3f}) TOOTH={res_tooth:.3f}',
                      flush=True)
                summary.append(('nc', res_full, res_rho, res_tors, res_pc, res_tooth, gauss, rank_w0))
    nc = [x for x in summary if x[0] == 'nc']
    ct = [x for x in summary if x[0] == 'ctrl']
    print(f'SUMMARY nonconstant cases {len(nc)}: min RES_full={min(x[1] for x in nc):.4f}, '
          f'min RES_dilaton={min(x[2] for x in nc):.4f}, min RES_torsion={min(x[3] for x in nc):.4f}, '
          f'max PC={max(x[4] for x in nc):.1e}, min TOOTH={min(x[5] for x in nc):.3f}, '
          f'max gauss={max(x[6] for x in nc):.1e}, rank(domega(p)) set={sorted(set(x[7] for x in nc))}')
    print(f'SUMMARY constant-block controls {len(ct)}: max|dR_Pi|={max(x[1] for x in ct):.1e}')


if __name__ == '__main__':
    seeds = [int(a) for a in sys.argv[1:]] or [5, 8, 21]
    run(seeds)
