"""314: exact plane-wave kernel of the one-loop generator terms at the constant block (common proper-time cut-off t0).
Gamma^(n)_gen[u] = -1/2 sum_i w_i int_{t0}^inf dt/t e^{-t vs} (t^n/n) int_{Delta_{n-1}} Tr[(V1 E_{r1})...(V1 E_{rn})],
V1 = 2 sum_{a<b} Sigma^{ab} ad f_ab, f_{mu I} = [Xbar_mu, u_I] -> -(Theta p)_mu alpha_I e_p.
Per unit volume: Tr_fn[ad e_{p1}E_{r1}...ad e_{pn}E_{rn}] = (theta1 theta2)^-2 sum_eps (prod eps) exp(-i/2 sum eps_l p_l.Theta P_{>l})
   * exp(-t Phi + i/2 b.Qbar - |b|^2/(16 t)) / (16 pi^2 t^2),  b = sum eps_l p_l, Q_l = Theta P_{>l}, Qbar = sum r_l Q_l,
   Phi = sum r_l |Q_l|^2 - |Qbar|^2.   (e_p * e_k = exp(-i/2 p.Theta k) e_{p+k})"""
import numpy as np, itertools as it
from numpy.polynomial.legendre import leggauss
from numpy.polynomial.laguerre import laggauss
from scipy.special import kv
import gens

def Theta(t1,t2):
    return np.array([[0,t1,0,0],[-t1,0,0,0],[0,0,0,t2],[0,0,-t2,0]],float)

_pairs,_spec,_=gens.content(10,-0.5)
def Fmat(Thp, alpha):
    F=np.zeros((10,10),complex)
    F[:4,4:]=-np.outer(Thp,alpha); F[4:,:4]=-F[:4,4:].T
    return F
def SdotF(S,F): return sum(S[k]*F[a,b] for k,(a,b) in enumerate(_pairs))
def species_factor(Fs, spec=None):
    spec=spec or _spec
    return sum(w*np.trace(np.linalg.multi_dot([SdotF(S,F) for F in Fs]) if len(Fs)>1 else SdotF(S,Fs[0])) for w,S in spec)

def simplex_nodes(n, m=10):
    """Duffy-mapped Gauss-Legendre nodes on {r_l>=0, sum r=1} in dimension n-1; returns (R [N,n], weights)."""
    x,wx=leggauss(m); x=(x+1)/2; wx=wx/2
    if n==2: return np.stack([x,1-x],1), wx
    grids=np.array(list(it.product(range(m),repeat=n-1)))
    R=[];W=[]
    for g in grids:
        rem=1.0; r=[]; jac=1.0; wt=1.0
        for d,gi in enumerate(g):
            r.append(rem*x[gi]); wt*=wx[gi]
            if d<n-2: jac*=rem
            rem=rem*(1-x[gi])
            if d==n-2: jac*=1  # last
        # correct jacobian: product of rem before each of first n-2 coordinates... recompute
        R.append(r+[rem]); W.append(wt)
    R=np.array(R); W=np.array(W)
    # Jacobian of r1=x1, r2=(1-x1)x2, r3=(1-x1)(1-x2)x3: (1-x1)^{n-2}(1-x2)^{n-3}...
    X=x[grids]; J=np.ones(len(grids))
    for d in range(n-2): J*=(1-X[:,d])**(n-2-d)
    return R, W*J

LG=laggauss(60)
def t_integral(lam, beta, t0, power):
    """int_{t0}^inf t^power e^{-lam t - beta/t} dt (power = n-3 after the 1/t^2 of the K-integral and t^n/t)."""
    if t0==0 and power==1 and beta>0:
        z=2*np.sqrt(beta*lam); return 2*(beta/lam)*kv(2,z)
    if t0==0 and power==1 and beta==0: return 1/lam**2
    s,ws=LG; t=t0+s/lam
    return np.sum(ws*t**power*np.exp(-beta/t))*np.exp(-lam*t0)/lam

from scipy.integrate import quad_vec
def t_integral_vec(lam, beta, t0, power):
    """vectorised int_{t0}^inf t^power e^{-lam t - beta/t} dt via t = e^y (closed forms used when t0 = 0, power = 1)."""
    lam=np.asarray(lam,float)
    if t0==0 and power==1:
        if beta==0: return 1/lam**2
        z=2*np.sqrt(beta*lam); return 2*(beta/lam)*kv(2,z)
    y0=np.log(t0)
    def f(y):
        with np.errstate(over="ignore"): return np.exp((power+1)*y-lam*np.exp(y)-beta*np.exp(-y))
    return quad_vec(f,y0,np.inf,epsabs=1e-14,epsrel=1e-11)[0]

def ordered_term(seq, Th, t0, vs, m=10, spec=None, weightsum=True):
    """Contribution of one ordered tuple seq=[(p,alpha),...] (sum p = 0) to Gamma^(n)_gen, per unit volume."""
    n=len(seq); ps=[np.asarray(p,float) for p,_ in seq]
    Fs=[Fmat(Th@p,a) for p,a in seq]
    S=species_factor(Fs,spec)
    if abs(S)<1e-14: return 0.0
    P_gt=[sum(ps[l+1:],np.zeros(4)) for l in range(n)]
    Q=np.array([Th@P for P in P_gt])
    R,WR=simplex_nodes(n,m)
    Qbar=R@Q; Phi=R@np.sum(Q**2,1)-np.sum(Qbar**2,1)
    th1,th2=Th[0,1],Th[2,3]
    tot=0j
    for eps in it.product([1,-1],repeat=n):
        sgn=np.prod(eps); b=sum(e*p for e,p in zip(eps,ps))
        ph0=-0.5*sum(e*(p@Th@P) for e,p,P in zip(eps,ps,P_gt))
        beta=b@b/16.0
        phr=0.5*(Qbar@b)
        tint=t_integral_vec(Phi+vs,beta,t0,n-3)
        tot+=sgn*np.exp(1j*ph0)*np.sum(WR*np.exp(1j*phr)*tint)
    pref=-0.5*(2**n)/n/(16*np.pi**2*(th1*th2)**2)
    return pref*S*tot

def quartic(modes, Th, t0=0.0, vs=0.0, m=10, spec=None):
    """Gamma^(4)[u] per unit volume for u = sum over modes (p, alpha) (list must be closed under p->-p, conj alpha)."""
    tot=0j
    for idx in it.product(range(len(modes)),repeat=4):
        P=sum(np.asarray(modes[i][0],float) for i in idx)
        if np.linalg.norm(P)>1e-12: continue
        tot+=ordered_term([modes[i] for i in idx],Th,t0,vs,m,spec)
    return tot
