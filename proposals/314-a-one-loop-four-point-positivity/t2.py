"""Brute-force check of the n=4 function-space trace density (Moyal phases + Gaussian closed form) at fixed t, r."""
import numpy as np, itertools as it
from numpy.polynomial.hermite import hermgauss
Th=np.array([[0,.7,0,0],[-.7,0,0,0],[0,0,0,1.3],[0,0,-1.3,0]])
rng=np.random.default_rng(3)
ps=[rng.normal(size=4) for _ in range(3)]; ps.append(-sum(ps)); ps=[p*1.3 for p in ps]
t=0.8; r=np.array([0.1,0.35,0.2,0.35])
Pg=[sum(ps[l+1:],np.zeros(4)) for l in range(4)]
# closed form (density in K = Theta k, then /(th1 th2)^2)
Q=np.array([Th@P for P in Pg]); Qb=r@Q; Phi=r@np.sum(Q**2,1)-Qb@Qb
cf=0j
for eps in it.product([1,-1],repeat=4):
    b=sum(e*p for e,p in zip(eps,ps)); ph0=-0.5*sum(e*(p@Th@P) for e,p,P in zip(eps,ps,Pg))
    cf+=np.prod(eps)*np.exp(1j*ph0+0.5j*(Qb@b)-t*Phi-(b@b)/(16*t))/(16*np.pi**2*t**2)
cf/=(0.7*1.3)**2
# brute force: int d^4k/(2pi)^4 prod_l c(p_l,k+P_{>l}) exp(-t sum r_l |Theta(k+P_{>l})|^2), K=Theta k, Gauss-Hermite in K
x,w=hermgauss(36); x=x/np.sqrt(t); w=w/np.sqrt(t)   # weight exp(-t K_i^2)
Kg=np.array(np.meshgrid(x,x,x,x,indexing='ij')).reshape(4,-1).T; Wg=np.prod(np.array(np.meshgrid(w,w,w,w,indexing='ij')).reshape(4,-1),0)
Thinv=np.linalg.inv(Th); kk=Kg@Thinv.T
val=np.ones(len(Kg),complex); expo=np.zeros(len(Kg))
for l in range(4):
    kp=kk+Pg[l]; a=0.5*(kp@Th.T@ps[l])   # p.Theta k' = (Theta^T p).k'... use p@Th@k'
    a=0.5*np.einsum('i,ij,nj->n',ps[l],Th,kp)
    val*=np.exp(-1j*a)-np.exp(1j*a)
    expo+=r[l]*np.sum((kp@Th.T)**2,1)
Ksq=np.sum(Kg**2,1)
bf=np.sum(Wg*val*np.exp(-t*expo+t*Ksq))/(2*np.pi)**4/(0.7*1.3)**2
print('closed form %.12e %+.12e i'%(cf.real,cf.imag)); print('brute force %.12e %+.12e i'%(bf.real,bf.imag)); print('rel diff %.2e'%(abs(cf-bf)/abs(cf)))
