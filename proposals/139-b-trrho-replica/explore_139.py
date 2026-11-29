import numpy as np, time
from scipy.linalg import eigvalsh_tridiagonal
def chain2(m2r, m2s, ell, K, neumann=True):
    # bimodule |p>_r <p+ell|_s, ell>=0 ; m2 = squared weights arrays (index p), m2[-1]=0 convention
    if ell < 0:
        return chain2(m2s, m2r, -ell, K, neumann)
    p = np.arange(K); q = p + ell
    g = lambda a, i: np.where(i >= 0, a[np.maximum(i, 0)], 0.0)
    d = 0.5*(g(m2r, p-1) + m2r[p] + g(m2s, q-1) + m2s[q])
    h = np.sqrt(m2r[p[:-1]]*m2s[q[:-1]])
    if neumann:
        d = d.copy(); d[-1] -= np.sqrt(m2r[p[-1]]*m2s[q[-1]])
    return d, h
SW = np.geomspace(10, 200, 60); BASIS = [-0.5, 0, -1, -1.5, 0.5, 1, 1.5]
def bconst(d, h):
    E = eigvalsh_tridiagonal(d, h)
    T = np.array([np.exp(-x*E).sum() for x in SW])
    A = np.vstack([SW**e for e in BASIS]).T
    return np.linalg.lstsq(A, T, rcond=None)[0][1]
K = 20000
P = np.arange(K+10)
for (cr, cs, ell) in [(1,1,0),(1,1,1),(1,1.25,0),(1,1.5,0),(1,1.75,0),(1,1.5,-1),(1,1.25,-1),(1,1.5,1),(0.5,1.0,0),(1.7,2.2,0),(1.5,1.0,0),(1+0,1+1/3,0),(1,1+2/3,-1)]:
    t=time.time()
    b = bconst(*chain2(P+cr, P+cs, ell, K))
    L = ell + cs - cr
    print(cr, cs, ell, 'L=%.3f b=%.5f reg=%.5f irr=%.5f  %.1fs' % (L, b, 0.25-abs(L)/2, 0.25+abs(L)/2, time.time()-t))
