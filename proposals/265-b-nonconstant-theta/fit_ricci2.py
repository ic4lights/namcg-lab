"""Exploratory: on-shell Ricci vs quadratic torsion tensors (Weitzenboeck torsion of e^A_mu = omega_{mu A})."""
import numpy as np
from onshell2 import onshell
from fit_ricci import invariants


def torsion(g):
    Th = np.array([[g.T[a][m].c[0] for m in range(4)] for a in range(4)], float)
    dW = np.array([[[g.w[m][n].d(a).c[0] for n in range(4)] for m in range(4)] for a in range(4)], float)
    TA = -dW  # T^A_{mu nu} = - d_A omega_{mu nu}
    Tup = np.einsum('al,amn->lmn', Th, TA)  # T^lambda_{mu nu}
    return Tup


def tensors(g):
    I = invariants(g)
    G, Gi, V, H, W = I['G'], I['Gi'], I['V'], I['H'], I['W']
    Tu = torsion(g)
    T = np.einsum('lk,kmn->lmn', G, Tu)  # T_{lambda mu nu}
    Tr = np.einsum('ab,cd,ef,bdf->ace', Gi, Gi, Gi, T)  # all up
    Vt = np.einsum('lml->m', np.einsum('lk,kmn->lmn', np.eye(4), Tu)) if False else np.einsum('mlm->l', np.einsum('lk,kmn->lmn', Gi, T))
    sym = lambda M: (M + M.T) / 2
    Q = {}
    Q['T1'] = np.einsum('mab,ncd,ac,bd->mn', T, T, Gi, Gi)
    Q['T2'] = np.einsum('abm,cdn,ac,bd->mn', T, T, Gi, Gi)
    Q['T3'] = np.einsum('amb,cnd,ac,bd->mn', T, T, Gi, Gi)
    Q['T4'] = sym(np.einsum('amb,dnc,ac,bd->mn', T, T, Gi, Gi))
    Q['T5'] = sym(np.einsum('mab,cnd,ac,bd->mn', T, T, Gi, Gi))
    s1 = np.einsum('lmn,lmn->', T, Tr)
    s2 = np.einsum('lmn,mln->', T, Tr)
    Q['Gs1'] = G * s1
    Q['Gs2'] = G * s2
    Q['VtT'] = sym(np.einsum('a,amn->mn', Gi @ V, T))
    Q['VtT2'] = sym(np.einsum('a,man->mn', Gi @ V, T))
    Q['H'] = H
    Q['VV'] = np.outer(V, V)
    Q['GV2'] = G * (V @ Gi @ V)
    Q['Gbox'] = G * np.trace(Gi @ H)
    Q['WW'] = np.outer(W, W)
    Q['GW2'] = G * (W @ Gi @ W)
    return I, Q, Vt


if __name__ == '__main__':
    rows, rhs = [], []
    for s in range(200, 230):
        g, _ = onshell(s)
        I, Q, Vt = tensors(g)
        if s == 200:
            print('trace-vector of torsion vs V', np.round(Vt, 6), np.round(I['V'], 6))
        names = list(Q)
        iu = np.triu_indices(4)
        rows.append(np.array([Q[k][iu] for k in names]).T)
        rhs.append(I['Ric'][iu])
    A = np.vstack(rows); b = np.concatenate(rhs)
    for sub in [names, [k for k in names if k not in ('WW', 'GW2')]]:
        idx = [names.index(k) for k in sub]
        x, *_ = np.linalg.lstsq(A[:, idx], b, rcond=None)
        print(sub)
        print(np.round(x, 6), 'relres', np.linalg.norm(A[:, idx] @ x - b) / np.linalg.norm(b), 'rank', np.linalg.matrix_rank(A[:, idx]))
