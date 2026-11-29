import numpy as np, time
from scipy.linalg import eigvalsh_tridiagonal
def sector(m2r, m2s, ell):
    # truncated algebra: class sizes M; |p>_r<q|_s, q=p+ell ; m2 arrays length M with m2[M-1]=0 (top weight absent)
    if ell < 0: return sector(m2s, m2r, -ell)
    M = len(m2r); K = M - ell
    if K <= 0: return np.array([])
    p = np.arange(K); q = p + ell
    g = lambda a, i: np.where(i >= 0, a[np.maximum(i, 0)], 0.0)
    d = 0.5*(g(m2r, p-1) + m2r[p] + g(m2s, q-1) + m2s[q])
    h = np.sqrt(m2r[p[:-1]]*m2s[q[:-1]])
    if K == 1: return d
    return eigvalsh_tridiagonal(d, h)
def weights(M, c):
    a = np.arange(M) + c; a[-1] = 0.0; return a
def trace_blocks(cs, M, S):
    T = np.zeros_like(S)
    for cr in cs:
        for cq in cs:
            for ell in range(-(M-1), M):
                E = sector(weights(M, cr), weights(M, cq), ell)
                if E.size: T += np.exp(-np.outer(S, E)).sum(1)
    return T
def fitc(S, D, B):
    A = np.vstack([S**e for e in B]).T
    return np.linalg.lstsq(A, D, rcond=None)[0][B.index(0)]
M = 300; S = np.geomspace(4, 40, 40)
t=time.time(); T1 = trace_blocks([1.0], M, S); print('T1 %.1fs'%(time.time()-t))
for n in [2,3]:
    cs = [1.0 + r/n for r in range(n)]
    Tw = trace_blocks(cs, M, S)
    Tc = trace_blocks([1.0]*n, M, S)
    B = [0, -0.5, 0.5, -1, 1] + [-k/n for k in range(1, n)] 
    print(n, 'w-config const %.4f pred %.4f ; common-c const %.4f pred 0' % (fitc(S, Tw - n*n*T1, B), (1-n*n)/12, fitc(S, Tc - n*n*T1, B)), '%.1fs'%(time.time()-t))
# orbifold
for N in [2,3]:
    T = np.zeros_like(S); To = np.zeros_like(S); w = weights(M, 1.0)
    for ell in range(-(M-1), M):
        E = sector(w, w, ell); tr = np.exp(-np.outer(S, E)).sum(1)
        T += tr
        if ell % N == 0: To += tr
    print('orbifold N=%d const %.4f pred %.4f ; 136 formula %.4f' % (N, fitc(S, To - T/N, [0,-0.5,0.5,-1,1]), (N*N-1)/(12*N), (N*N-1)/(12*N)+(1-N)/4))
