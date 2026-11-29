import numpy as np
from scipy.linalg import eigvalsh_tridiagonal
exec(open('explore_139.py').read().split('K = 20000')[0])
def bfit(E, s1, s2, extra):
    S = np.geomspace(s1, s2, 80)
    T = np.array([np.exp(-x*E).sum() for x in S])
    B = [-0.5, 0, -1, -1.5, 0.5, 1] + extra
    A = np.vstack([S**e for e in B]).T
    return np.linalg.lstsq(A, T, rcond=None)[0][1]
K = 60000; P = np.arange(K+10)
for (cr, cs) in [(1,1.25),(1,1+1/3),(1,1.5),(1,1.75),(0.5,0.75),(2.0,2.25),(1,1.2)]:
    L = cs-cr
    E = eigvalsh_tridiagonal(*chain2(P+cr, P+cs, 0, K))
    print('c=%.2f L=%.3f reg=%.4f'%(cr,L,0.25-L/2), ' plain %.4f'%bfit(E,100,6000,[]),
          ' +nu %.4f'%bfit(E,30,6000,[-L,-2*L]), ' +nu,late %.4f'%bfit(E,300,6000,[-L,-2*L]))
