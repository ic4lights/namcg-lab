"""Exploratory: off-shell completion of the on-shell Ricci identity."""
import numpy as np
from onshell2 import onshell
from fit_ricci2 import tensors


def jterms(g, I, T):
    G, Gi, V = I['G'], I['Gi'], I['V']
    R, Gam = g.ricci()
    Jup = np.array([j.c[0] for j in g.J], float)
    dJ = np.array([[g.J[l].d(m).c[0] for l in range(4)] for m in range(4)], float)  # dJ[m][l] = d_m J^l
    w0 = np.array([[g.w[m][n].c[0] for n in range(4)] for m in range(4)], float)
    dG = np.array([[[g.G[a][b].d(m).c[0] for b in range(4)] for a in range(4)] for m in range(4)], float)
    Gam0 = np.array([[[Gam[a][m][n].c[0] for n in range(4)] for m in range(4)] for a in range(4)])
    # covariant derivative of J^l : nabla_m J^l = d_m J^l + Gam^l_{m k} J^k
    nJ = dJ + np.einsum('lmk,k->ml', Gam0, Jup)
    Jlow = G @ Jup
    nJlow = nJ @ G  # nabla_m J_n
    sym = lambda M: (M + M.T) / 2
    out = {}
    out['symnablaJ'] = sym(nJlow)
    out['Gdiv'] = G * np.trace(nJ)
    out['VJ'] = sym(np.outer(V, Jlow))
    out['GVJ'] = G * (V @ Jup)
    out['TJa'] = sym(np.einsum('mnl,l->mn', T, Jup))
    out['TJb'] = sym(np.einsum('lmn,l->mn', T, Jup))
    out['JJ'] = np.outer(Jlow, Jlow)
    out['GJJ'] = G * (Jup @ G @ Jup)
    # omega-based (non-covariant, as in item 256): sym( w_{m a} d_a Jw_n ), Jw_n = w_{a n} J^a
    dw = np.array([[[g.w[a][b].d(m).c[0] for b in range(4)] for a in range(4)] for m in range(4)])
    dJw = np.einsum('man,a->mn', dw, Jup) + np.einsum('an,ma->mn', w0, dJ)  # d_m (w_{a n} J^a)
    out['w_dJw'] = sym(w0 @ dJw)
    return out


if __name__ == '__main__':
    rows, rhs = [], []
    for s in range(300, 340):
        g, _ = onshell(s, impose=False, s2=0.5, s3=0.5)
        I, Q, _ = tensors(g)
        from fit_ricci2 import torsion
        T = np.einsum('lk,kmn->lmn', I['G'], torsion(g))
        L = jterms(g, I, T)
        base = {k: Q[k] for k in ['T1', 'T2', 'T4', 'T5', 'H']}
        allt = {**base, **L}
        names = list(allt)
        iu = np.triu_indices(4)
        rows.append(np.array([allt[k][iu] for k in names]).T)
        rhs.append(I['Ric'][iu])
    A = np.vstack(rows); b = np.concatenate(rhs)
    for sub in [names, ['T1','T2','T4','T5','H','symnablaJ','Gdiv','VJ','GVJ','TJa','TJb','JJ','GJJ'], ['T1','T2','T4','T5','H','w_dJw']]:
        idx = [names.index(k) for k in sub]
        x, *_ = np.linalg.lstsq(A[:, idx], b, rcond=None)
        print(sub); print(np.round(x, 6), 'relres', np.linalg.norm(A[:, idx] @ x - b) / np.linalg.norm(b), 'rank', np.linalg.matrix_rank(A[:, idx]), len(idx))
