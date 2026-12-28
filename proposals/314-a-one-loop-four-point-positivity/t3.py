"""Duhamel normalisation: 4th-order coefficient of Tr exp(-t(H0+eps V)) equals (t^4/4) int_Delta3 Tr[V E_r1 V E_r2 V E_r3 V E_r4]."""
import numpy as np, kernel as K
from scipy.linalg import expm, eigh
rng=np.random.default_rng(5); n=5
A=rng.normal(size=(n,n)); H0=A@A.T; B=rng.normal(size=(n,n)); V=B+B.T; t=0.7
# finite-difference 4th derivative via polynomial fit in eps
eps=np.linspace(-0.08,0.08,17); f=[np.trace(expm(-t*(H0+e*V))) for e in eps]
c4=np.polyfit(eps,f,10)[-5]
w,U=eigh(H0); Vt=U.T@V@U
R,W=K.simplex_nodes(4,14)
E=lambda r: np.diag(np.exp(-r*t*w))
s=sum(wt*np.trace(Vt@E(r[0])@Vt@E(r[1])@Vt@E(r[2])@Vt@E(r[3])) for r,wt in zip(R,W))
print('poly-fit eps^4 coeff = %.10f   (t^4/4) int_Delta = %.10f   int_Delta without 1/4 = %.10f'%(c4,t**4/4*s,t**4*s))
