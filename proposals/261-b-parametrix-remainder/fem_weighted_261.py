"""Item 261 - weighted relative heat traces and the first-order derivative on the n-sheeted cover of R^4 branched
along a round 2-sphere Sigma = dD (D the unit ball of the hyperplane Pi = {t = 0}), constant block (flat metric).

Reduction (as in item 260's fem_sphere_260.py): SO(3) modes Y_lm, meridian half plane (u, t), u = rho - R, P1 FEM on
the n-sheeted cover of the disc of radius 0.8 about the branch point (Dirichlet), lumped mass mu = rho^2, potential
l(l+1)/rho^2.  For a fixed operator (the constant block) and weights W(u,t), a^{mu nu} (normal-plane tensor):
    F_W(s) = sum_l (2l+1) [ sum_k e^{-s lam_k} <phi_k, W phi_k> |_n  -  n * (same) |_1 ]          (density R)
    G_a(s) = sum_l (2l+1) [ sum_k e^{-s lam_k} int mu a^{mu nu} d_mu phi_k d_nu phi_k |_n - n * (...)|_1 ]  (density D)
CLAIMS (lemma of item 261: weighted relative traces are s^{-1} * Phi(sqrt s), Phi smooth, with item-260 coefficients):
    W = u (smooth, W = 0 on Sigma)        : F_u = O(1)            -> s F_u / (s F_1) = O(s)    (no s^{-1/2} term)
    W = 1 + |t| (kinked)                   : F_W - F_1 = (2/pi) m_1 A_G/(4 pi sqrt s) + O(1)
    a = normal-plane delta / traceless     : s G_a = O(1)          -> s G_a / F_1 = O(s)       (q_n = 0 and parity)
    a = |t| delta_normal (kinked)          : s G_a has an s^{-1/2} term (tooth)
Lattice error is removed with the same-mesh flat-cone reference REF_X(s) = C^flat_X(s) sum_l (2l+1) e^{-s l(l+1)/R^2}
(C^flat_X = the same weighted trace on the flat 2D cone mesh), exactly as in items 259/260.
Run: python fem_weighted_261.py [--nr 32 --nth 40 --n 2 --L 44]
"""
import argparse, time, json
import numpy as np
from scipy.integrate import quad
from scipy.special import gamma

ap = argparse.ArgumentParser()
ap.add_argument('--nr', type=int, default=32); ap.add_argument('--nth', type=int, default=40)
ap.add_argument('--n', type=int, default=2); ap.add_argument('--L', type=int, default=44)
ap.add_argument('--R', type=float, default=1.0); ap.add_argument('--out', default='fem_weighted_261.json')
o = ap.parse_args()
RD, NR, NTH, R, n = 0.8, o.nr, o.nth, o.R, o.n
svals = np.array([0.01, 0.015, 0.02, 0.03, 0.04])

def mom(p, nn):
    h = lambda t: np.sin(np.pi/nn)/(np.cosh(t/nn) - np.cos(np.pi/nn))
    return -(gamma(1+p/2)/(4*np.pi))*quad(lambda t: h(t)*np.cosh(t/2)**(-2-p), 0, 150, limit=400)[0]
m0 = (1/12)*(1/n - n); m1 = mom(1, n)

def mesh(nn):
    nodes = [(0.0, 0.0)]; idx = {}
    for j in range(1, NR+1):
        r = RD*j/NR
        for k in range(nn*NTH):
            idx[(j, k)] = len(nodes); nodes.append((r, 2*np.pi*k/NTH))
    P = np.array([[r*np.cos(c), r*np.sin(c)] for r, c in nodes]); M = nn*NTH; tris = []
    for k in range(M): tris.append((0, idx[(1, k)], idx[(1, (k+1) % M)]))
    for j in range(1, NR):
        for k in range(M):
            a_, b_ = idx[(j, k)], idx[(j, (k+1) % M)]; c_, d_ = idx[(j+1, k)], idx[(j+1, (k+1) % M)]
            tris.append((a_, c_, d_)); tris.append((a_, d_, b_))
    return P, np.array(tris), np.array([idx[(NR, k)] for k in range(M)])

# tensor weights a^{mu nu} in the normal plane (u, t); W weights are functions of (u, t)
AW = {'delta': lambda u, t: np.eye(2), 'tl': lambda u, t: np.diag([1.0, -1.0]),
      'off': lambda u, t: np.array([[0.0, 1.0], [1.0, 0.0]]), 'kdelta': lambda u, t: abs(t)*np.eye(2)}
WW = {'one': lambda u, t: 1.0, 'u': lambda u, t: u, 'abst': lambda u, t: abs(t), 'u2': lambda u, t: u*u}

def assemble(nn, sphere):
    P, T, bnd = mesh(nn); N = len(P); K = np.zeros((N, N)); m = np.zeros(N); v = np.zeros(N)
    KA = {k: np.zeros((N, N)) for k in AW}
    for tr in T:
        p = P[list(tr)]; uc, tc = p.mean(axis=0); rho = R + uc
        Bm = np.array([p[1]-p[0], p[2]-p[0]]).T; area = 0.5*abs(np.linalg.det(Bm)); Bi = np.linalg.inv(Bm)
        gr = np.array([-Bi.sum(axis=0), Bi[0], Bi[1]])
        mu, pot = (rho**2, 1.0/rho**2) if sphere else (1.0, 0.0)
        K[np.ix_(tr, tr)] += mu*area*(gr @ gr.T)
        for k, f in AW.items():
            KA[k][np.ix_(tr, tr)] += mu*area*(gr @ f(uc, tc) @ gr.T)
        for i in range(3):
            m[tr[i]] += mu*area/3; v[tr[i]] += mu*area/3*pot
    keep = np.setdiff1d(np.arange(N), bnd)
    Wn = {k: np.array([f(*P[i]) for i in keep]) for k, f in WW.items()}
    return K[np.ix_(keep, keep)], m[keep], v[keep], {k: A[np.ix_(keep, keep)] for k, A in KA.items()}, Wn

def weighted(asm, ll):
    K, m, v, KA, Wn = asm; sc = 1/np.sqrt(m)
    ev, V = np.linalg.eigh(sc[:, None]*(K + ll*np.diag(v))*sc[None, :])
    V2 = V*V
    out = {}
    for x_i, x in enumerate(svals):
        e = np.exp(-x*ev)
        dg = V2 @ e
        for k, w in Wn.items(): out.setdefault('F_'+k, np.zeros(len(svals)))[x_i] = (w*dg).sum()
    for k, A in KA.items():
        Bk = np.einsum('ik,ij,jk->k', V, sc[:, None]*A*sc[None, :], V)
        out['G_'+k] = np.array([(np.exp(-x*ev)*Bk).sum() for x in svals])
    return out

def rel(an, a1, ll):
    on, o1 = weighted(an, ll), weighted(a1, ll)
    return {k: on[k] - n*o1[k] for k in on}

t0 = time.time()
flat = rel(assemble(n, False), assemble(1, False), 0)
An, A1 = assemble(n, True), assemble(1, True)
TOT = {k: np.zeros(len(svals)) for k in flat}; mult = np.zeros(len(svals))
for l in range(0, o.L+1):
    r_ = rel(An, A1, l*(l+1))
    for k in TOT: TOT[k] += (2*l+1)*r_[k]
    mult += (2*l+1)*np.exp(-svals*l*(l+1)/R**2)
REF = {k: flat[k]*mult for k in flat}
res = dict(n=n, nr=NR, nth=NTH, L=o.L, R=R, s=svals.tolist(), m0=m0, m1=m1,
           TOT={k: v.tolist() for k, v in TOT.items()}, REF={k: v.tolist() for k, v in REF.items()},
           flat={k: v.tolist() for k, v in flat.items()}, secs=time.time()-t0)
json.dump(res, open(o.out, 'w'), indent=1)
print(f"n={n} NR={NR} NTH={NTH} L<={o.L} R={R}; {time.time()-t0:.0f}s; wrote {o.out}")
print('EXIT 0')
