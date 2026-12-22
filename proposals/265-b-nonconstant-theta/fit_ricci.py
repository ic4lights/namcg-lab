"""Fit the on-shell Ricci tensor of G to dilaton/axion tensors at random on-shell jets (exploratory)."""
import sys
import numpy as np
from onshell2 import onshell


def invariants(g):
    R, Gam = g.ricci()
    Ric = np.array([[R[m][n].c[0] for n in range(4)] for m in range(4)], dtype=float)
    G = np.array([[g.G[m][n].c[0] for n in range(4)] for m in range(4)], dtype=float)
    Gi = np.linalg.inv(G)
    V = np.array([g.lnrho.d(m).c[0] for m in range(4)], dtype=float)
    H = np.array([[g.lnrho.d(m).d(n).c[0] - sum(Gam[a][m][n].c[0] * V[a] for a in range(4))
                   for n in range(4)] for m in range(4)], dtype=float)
    th = float(g.vartheta.c[0])
    dth = np.array([g.vartheta.d(m).c[0] for m in range(4)], dtype=float)
    W = dth - th * V
    return dict(Ric=Ric, G=G, Gi=Gi, V=V, H=H, W=W, th=th, dth=dth)


def basis_tensors(I):
    G, Gi, V, H, W = I['G'], I['Gi'], I['V'], I['H'], I['W']
    sq = lambda a, b: a @ Gi @ b
    boxl = np.trace(Gi @ H)
    return {
        'H': H, 'VV': np.outer(V, V), 'G|V|2': G * sq(V, V), 'Gbox': G * boxl,
        'WW': np.outer(W, W), 'G|W|2': G * sq(W, W),
        'VW': np.outer(V, W) + np.outer(W, V), 'G(VW)': G * sq(V, W),
    }


def run(nj=12, keys=None, seed0=100):
    rows, rhs = [], []
    names = None
    for s in range(seed0, seed0 + nj):
        g, _ = onshell(s)
        I = invariants(g)
        bt = basis_tensors(I)
        names = keys or list(bt)
        iu = np.triu_indices(4)
        rows.append(np.array([bt[k][iu] for k in names]).T)
        rhs.append(I['Ric'][iu])
    A = np.vstack(rows)
    b = np.concatenate(rhs)
    x, res, rk, sv = np.linalg.lstsq(A, b, rcond=None)
    r = np.linalg.norm(A @ x - b) / np.linalg.norm(b)
    return names, x, r, rk


if __name__ == '__main__':
    # scalar identity of the Moser paragraph: |W|^2 = -R/2 + |V|^2 - 3/2 box ln rho
    errs = []
    for s in range(10):
        g, _ = onshell(s)
        I = invariants(g)
        Gi = I['Gi']
        R = np.trace(Gi @ I['Ric'])
        lhs = I['W'] @ Gi @ I['W']
        rhs = -R / 2 + I['V'] @ Gi @ I['V'] - 1.5 * np.trace(Gi @ I['H'])
        errs.append(abs(lhs - rhs) / (abs(lhs) + abs(rhs)))
    print('scalar identity rel err max', max(errs))
    for keys in [None, ['H', 'VV', 'G|V|2', 'Gbox', 'WW', 'G|W|2']]:
        names, x, r, rk = run(keys=keys)
        print(names)
        print('coef', np.round(x, 6), 'relres', r, 'rank', rk)
