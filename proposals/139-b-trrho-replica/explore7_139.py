import numpy as np
from scipy.linalg import eigvalsh_tridiagonal
exec(open('explore6_139.py').read().split('K = 40000')[0])
K = 40000; P = np.arange(K+10)
def D(E, E0, ts=(100, 1000, 3000)): return [np.exp(-t*E).sum()-np.exp(-t*E0).sum() for t in ts]
def lagE(a): return eigvalsh_tridiagonal(*lag(a, K))
rng = np.random.default_rng(0); pert = rng.uniform(0.5, 2, 6)
for a in [1/3, 0.5, 2/3]:
    E0 = lagE(a); E1 = lagE(1-a)
    for cr in [1.0, 0.5, 1+1/3, 1.7]:
        Ea = eigvalsh_tridiagonal(*chain2(P+cr, P+cr+a, 0, K, neumann=False))
        Eb = eigvalsh_tridiagonal(*chain2(P+cr, P+cr+a, -1, K, neumann=False))
        print('a=%.3f cr=%.3f  l=0 D=%s   l=-1 vs Lag(1-a) D=%s' % (a, cr, np.round(D(Ea,E0),4), np.round(D(Eb,E1),4)))
    m2r = (P+1.0).astype(float).copy(); m2r[:6] *= pert
    Ep = eigvalsh_tridiagonal(*chain2(m2r, P+1.0+a, 0, K, neumann=False))
    print('   perturbed first six r-weights l=0 D=%s' % np.round(D(Ep,E0),4))
    d,h = lag(a,K)
    for v,lab in [(-a,'resonance v=-a'),(-1.5*a,'doublet v=-3a/2'),(0.5*a,'doublet v=+a/2')]:
        dd=d.copy(); dd[0]+=v; E=eigvalsh_tridiagonal(dd,h)
        print('   %s: min eig %.4f  D=%s' % (lab, E.min(), np.round(D(E,E0,(100,1000,3000)),4)))
# diagonal blocks (r,r) l=0 with c != 1 vs Moyal c=1
E00 = lagE(0.0)
for c in [0.5, 1+1/3, 1.7]:
    E = eigvalsh_tridiagonal(*chain2(P+c, P+c, 0, K, neumann=False))
    print('diag block c=%.3f D=%s' % (c, np.round(D(E,E00),4)))
