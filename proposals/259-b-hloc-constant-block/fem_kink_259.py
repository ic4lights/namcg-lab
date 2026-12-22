"""Item 259 - FEM check of the first-order kink coefficients on the n-sheeted cover of a disc (2D normal plane).

Operator L = -a^{-1} d_i(A^{ij} d_j) on L^2(a d^2x) on the n-sheeted cover of |x|<1 branched at 0 (Dirichlet at
|x|=1), P1 elements on a polar mesh (mesh and assembly as in proposals/257-b-pa-locality/fem_cone.py).
y = x^2 is the coordinate normal to the slice; kinked data a = 1 + alpha|y|, A = I + |y| B.
First-order prediction (verify_259_moments.py, s-scaling exact):
   dC(s) = -s^{1/2} [ (alpha/pi) m_1 + trB (m_{-1}-m_1)/(2 pi) + (B_yy - B_ww) m_1/(2 pi) ],
   n = 2:  m_1 = -1/(6 sqrt pi), m_{-1} = -1/(2 sqrt pi).
The first-order part is extracted by antisymmetrising in the strength k (d(k) - d(-k))/2, relative to the flat
operator on the same mesh (lattice error cancels to leading order).  Cases:
   ISO  B = k I            pred  -(k/pi)(m_-1 - m_1)
   WGT  alpha = k          pred  -(k/pi) m_1
   BYY  B_yy = k           pred  -(k/(2pi)) m_-1
   DIF  alpha=k, B=k diag(B_ww=1, B_yy=-1)  (isospectral diffeomorphism x -> x + k y|y|/2 yhat)  pred 0
   SMO  TOOTH-free control: smooth odd A = (1 + k y) I  pred 0 at order s^{1/2}
Run: python fem_kink_259.py [--nr 44 --nth 48 --n 2 --k 0.5]
"""
import argparse
import numpy as np
from scipy.linalg import eigh
ap = argparse.ArgumentParser()
ap.add_argument('--nr', type=int, default=44); ap.add_argument('--nth', type=int, default=48)
ap.add_argument('--n', type=int, default=2); ap.add_argument('--k', type=float, default=0.5)
ap.add_argument('--cases', default='ISO,WGT,BYY,DIF,SMO')
o = ap.parse_args()
R, NR, NTH = 1.0, o.nr, o.nth

def mesh(n):
    nodes = [(0.0, 0.0)]; idx = {}
    for j in range(1, NR+1):
        r = R*j/NR
        for k in range(n*NTH):
            idx[(j, k)] = len(nodes); nodes.append((r, 2*np.pi*k/NTH))
    P = np.array([[r*np.cos(c), r*np.sin(c)] for r, c in nodes]); M = n*NTH; tris = []
    for k in range(M): tris.append((0, idx[(1, k)], idx[(1, (k+1) % M)]))
    for j in range(1, NR):
        for k in range(M):
            a_, b_ = idx[(j, k)], idx[(j, (k+1) % M)]; c_, d_ = idx[(j+1, k)], idx[(j+1, (k+1) % M)]
            tris.append((a_, c_, d_)); tris.append((a_, d_, b_))
    return P, np.array(tris), np.array([idx[(NR, k)] for k in range(M)])

MESH = {}
def assemble(n, A_of, a_of):
    if n not in MESH: MESH[n] = mesh(n)
    P, T, bnd = MESH[n]; N = len(P); K = np.zeros((N, N)); m = np.zeros(N)
    for t in T:
        p = P[list(t)]; xc, yc = p.mean(axis=0)
        Bm = np.array([p[1]-p[0], p[2]-p[0]]).T; area = 0.5*abs(np.linalg.det(Bm)); Bi = np.linalg.inv(Bm)
        g = np.array([-Bi.sum(axis=0), Bi[0], Bi[1]]); Kt = area*g @ A_of(xc, yc) @ g.T
        for i in range(3):
            m[t[i]] += a_of(xc, yc)*area/3
            for j in range(3): K[t[i], t[j]] += Kt[i, j]
    keep = np.setdiff1d(np.arange(N), bnd); K = K[np.ix_(keep, keep)]; m = m[keep]; s = 1/np.sqrt(m)
    return eigh(s[:, None]*K*s[None, :], eigvals_only=True)

svals = np.array([0.004, 0.008, 0.016, 0.032])
def C_of(A_of, a_of, n=o.n):
    ln = assemble(n, A_of, a_of); l1 = assemble(1, A_of, a_of)
    return np.array([np.exp(-s*ln).sum() - n*np.exp(-s*l1).sum() for s in svals])

I2 = np.eye(2); one = lambda x, y: 1.0
from scipy.integrate import quad
def mom(p, n):
    h = lambda t: np.sin(np.pi/n)/(np.cosh(t/n) - np.cos(np.pi/n))
    from scipy.special import gamma
    return -(gamma(1+p/2)/(4*np.pi))*quad(lambda t: h(t)*np.cosh(t/2)**(-2-p), 0, 150, limit=400)[0]
m1, mm1 = mom(1, o.n), mom(-1, o.n)
k = o.k
cases = {
 'ISO': (lambda s_: (lambda x, y: (1 + s_*abs(y))*I2), lambda s_: one, -(1/np.pi)*(mm1 - m1)),
 'WGT': (lambda s_: (lambda x, y: I2), lambda s_: (lambda x, y: 1 + s_*abs(y)), -(1/np.pi)*m1),
 'BYY': (lambda s_: (lambda x, y: I2 + s_*abs(y)*np.diag([0.0, 1.0])), lambda s_: one, -(1/(2*np.pi))*mm1),
 'DIF': (lambda s_: (lambda x, y: I2 + s_*abs(y)*np.diag([1.0, -1.0])), lambda s_: (lambda x, y: 1 + s_*abs(y)), 0.0),
 'SMO': (lambda s_: (lambda x, y: (1 + s_*y)*I2), lambda s_: one, 0.0),
}
flat = C_of(lambda x, y: I2, one)
print(f"mesh NR={NR} NTH={NTH}, n={o.n}, k={k}; flat C(s) =", np.round(flat, 5), " exact", round((1/12)*(1/o.n - o.n), 5))
res = {}
for name, (Af, af, pred) in [(c, cases[c]) for c in o.cases.split(',')]:
    dp = C_of(Af(k), af(k)) - flat; dm = C_of(Af(-k), af(-k)) - flat
    first = 0.5*(dp - dm)/k
    coef = first/np.sqrt(svals)
    print(f"{name}: first-order coefficient of k s^(1/2): {np.round(coef, 4)}   prediction {pred:.4f}")
    res[name] = (coef, pred)
v = {}
for name in [c for c in ('ISO', 'WGT', 'BYY') if c in res]:
    coef, pred = res[name]
    v[f'{name} within 15% of prediction at s >= 0.008'] = np.all(abs(coef[1:] - pred) < 0.15*abs(pred))
for name in [c for c in ('DIF', 'SMO') if c in res]:
    coef, _ = res[name]; ref = abs(-(1/np.pi)*(mm1 - m1))
    v[f'{name} coefficient small (< 15% of |ISO|) at s >= 0.008'] = np.all(abs(coef[1:]) < 0.15*ref)
if 'ISO' in res: v['CTRL teeth: ISO coefficient nonzero (> 0.5 |pred|)'] = np.all(abs(res['ISO'][0]) > 0.5*abs(res['ISO'][1]))
for kk, val in v.items(): print(("PASS " if val else "FAIL ") + kk)
print("ALL", "PASS" if all(v.values()) else "FAIL")
