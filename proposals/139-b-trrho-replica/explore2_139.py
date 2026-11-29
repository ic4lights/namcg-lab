import numpy as np, time
from scipy.linalg import eigvalsh_tridiagonal
exec(open('explore_139.py').read().split('K = 20000')[0])
def bconstw(E, s1, s2):
    S = np.geomspace(s1, s2, 60)
    T = np.array([np.exp(-x*E).sum() for x in S])
    A = np.vstack([S**e for e in BASIS]).T
    return np.linalg.lstsq(A, T, rcond=None)[0][1]
K = 60000; P = np.arange(K+10)
for (cr, cs, ell) in [(1,1.5,0),(1,1.25,0),(1,1.75,0),(0.5,1.0,0),(1,1.5,-1)]:
    E = eigvalsh_tridiagonal(*chain2(P+cr, P+cs, ell, K))
    L = ell+cs-cr
    print(cr,cs,ell,'L=%.2f reg=%.4f'%(L,0.25-abs(L)/2), ' '.join('%.4f'%bconstw(E,a,b) for a,b in [(10,200),(100,2000),(300,6000),(1000,6000)]))
