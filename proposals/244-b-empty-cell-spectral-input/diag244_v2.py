"""Item 244 r1 - diagnose the V2 multiplicity mismatches at n=4, eta=0.7."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import verify244_r1 as V

np.seterr(all='ignore')
n, eta = 4, 0.7
taus = [np.exp(eta)] * (2 * n)
sig = [0.0] * (2 * n)
rm = V.roots_mults(n, eta, Nper=20)
print('n=', n, 'eta=', eta)
print('u_k =', np.round(V.u_k(np.arange(n + 1), n, eta), 9))
for mu, w in rm:
    if mu > 8.0:
        continue
    d = V.mult_direct(taus, sig, mu)
    M = V.M_of(mu, taus, sig)
    sv = np.linalg.svd(M - np.eye(2), compute_uv=False)
    trA = 2 * np.cosh(eta) * np.cos(np.pi * mu)
    flag = '' if abs(d - w) < 0.5 else '   <<< MISMATCH'
    print(f'  mu={mu:9.6f}  rule d={w:.0f}  direct d={d}  '
          f'tr(M)={np.real(np.trace(M)):+.9f}  sv(M-I)={sv[0]:.3e},{sv[1]:.3e}  '
          f'tr(A)/2={trA/2:+.9f}{flag}')