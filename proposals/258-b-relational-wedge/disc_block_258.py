"""Item 258: entropy of the two-sided (in-in) disc block P_M phi P_M of a Gaussian scalar on the
Moyal plane, P_M = 1(N < M), with no field regulator (the matrix basis is the only cutoff).
Sector l (matrix elements |m><m+l|) carries the Jacobi matrix of Box (appH, paragraph on the replica built
from the matrix algebra, 'Exact structure'), with lambda_m^2 = m+1 (2 theta = 1, constant Theta).
Ground state of H = 1/2 sum (pi^2 + phi (Box + mu^2) phi); in-in block of sector l>=0 is m < M-l.
Hermitian phi: sectors +l and -l form one complex chain = two real chains -> S = s_0 + 2 sum_{l>=1} s_l.
Usage: python disc_block_258.py [--mu 0.1] [--ktr 1600] [--mlist 16,32,64,128,256]
"""
import argparse, numpy as np
from scipy.linalg import eigh_tridiagonal

ap = argparse.ArgumentParser()
ap.add_argument('--mu', type=float, default=0.1)
ap.add_argument('--ktr', type=int, default=1600)
ap.add_argument('--mlist', type=str, default='16,32,64,128,256')
a = ap.parse_args()
MS = [int(x) for x in a.mlist.split(',')]
assert len(MS) >= 3, 'need at least three M values'
Mmax = max(MS); K = a.ktr; mu2 = a.mu**2
assert K > 4*Mmax

def lam2(m):
    m = np.asarray(m, float); return np.where(m >= 0, m + 1.0, 0.0)

def chain(l, K):
    m = np.arange(K)
    d = 0.5*(lam2(m-1) + lam2(m) + lam2(m+l-1) + lam2(m+l))
    e = -np.sqrt(lam2(m[:-1])*lam2(m[:-1]+l))
    return d, e

def svn(nu):
    nu = nu[nu > 0.5 + 1e-12]
    return float(np.sum((nu+.5)*np.log(nu+.5) - (nu-.5)*np.log(nu-.5)))

# per-sector top-left covariance blocks, reused for every M
S = {M: 0.0 for M in MS}
SL = {M: [] for M in MS}
for l in range(0, Mmax):
    d, e = chain(l, K)
    w, V = eigh_tridiagonal(d + mu2, e)
    assert w.min() > 0
    n = Mmax - l
    Vn = V[:n, :]
    X = 0.5*(Vn*w**-0.5) @ Vn.T
    P = 0.5*(Vn*w**0.5) @ Vn.T
    for M in MS:
        if l >= M: continue
        k = M - l
        ev = np.linalg.eigvals(X[:k, :k] @ P[:k, :k]).real
        s = svn(np.sqrt(np.clip(ev, 0.25, None)))
        S[M] += s if l == 0 else 2*s
        SL[M].append(s)

print('mu=%g ktr=%d' % (a.mu, K))
for M in MS:
    R = np.sqrt(M)   # radius in units sqrt(2 theta)
    print('M=%4d  R=%6.2f  S_inin=%10.4f  S/M=%7.4f  S/sqrt(M)=%8.4f  s_0=%.4f s_1=%.4f' %
          (M, R, S[M], S[M]/M, S[M]/np.sqrt(M), SL[M][0], SL[M][1]))
# log-log slope between consecutive M
for M1, M2 in zip(MS[:-1], MS[1:]):
    print('slope dlnS/dlnM (%d->%d) = %.4f' % (M1, M2, np.log(S[M2]/S[M1])/np.log(M2/M1)))
