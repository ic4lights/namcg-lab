import numpy as np, time
from scipy.linalg import eigvalsh_tridiagonal
from scipy.integrate import quad
from scipy.special import gamma
exec(open('explore_139.py').read().split('K = 20000')[0])
def lag(alpha, K):
    p = np.arange(K); d = 2*p + alpha + 1.0; h = np.sqrt((p[:-1]+1)*(p[:-1]+1+alpha)); return d, h
def m0(lam, a):
    w = lambda x: x**a*np.exp(-x)/gamma(a+1)
    X = max(60.0, 4*lam)
    re = quad(w, 0, X, weight='cauchy', wvar=lam, limit=400)[0] if lam > 0 else quad(lambda x: x**(a-1)*np.exp(-x)/gamma(a+1), 0, X)[0]
    return re + 1j*np.pi*w(lam)
def Dexact(t, a):
    v = -a/2
    xi = lambda lam: np.angle(1 + v*m0(lam, a))/np.pi
    # Tr f(J)-f(J0) = int xi f' ; f=e^{-t lam}
    return quad(lambda lam: t*np.exp(-t*lam)*(-xi(lam)), 0, 50.0/t, limit=400, points=[1e-6/t,1/t])[0] * -1 * -1
K = 40000; P = np.arange(K+10)
for a in [0.25, 0.5, 0.75]:
    d, h = chain2(P+1.0, P+1.0+a, 0, K, neumann=False)
    d0, h0 = lag(a, K)
    print('a', a, 'max|offdiag diff|', np.abs(h-h0).max(), 'diag diff p=0 %.4f (expect %.4f), max p>=1 %.1e' % (d[0]-d0[0], -a/2, np.abs(d[1:]-d0[1:]).max()))
    E = eigvalsh_tridiagonal(d, h); E0 = eigvalsh_tridiagonal(d0, h0)
    for t in [10, 100, 1000]:
        Dn = np.exp(-t*E).sum() - np.exp(-t*E0).sum()
        print('   t=%5d  D_num=%.5f  D_exact=%.5f  a t^-a=%.5f' % (t, Dn, Dexact(t, a), a*t**(-a)))
