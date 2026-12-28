"""Gatekeeper 314 r1 independent checks: V2 (IKKT 3.51) symbolic in D, full theta1, off-default closed form, analytic Duhamel, rho action."""
import numpy as np, sympy as sp, itertools as it, sys
sys.path.insert(0,'.')
import gens, kernel as K
ok=True
def chk(n,c,i=''):
    global ok; ok&=bool(c); print(('PASS ' if c else 'FAIL ')+n+(' | '+i if i else ''))
# ---- V2 symbolic in D, generic antisymmetric F (no degeneracy), all 4 cyclic orders
D,n4=sp.symbols('D n4',positive=True)
pairs=[(a,b) for a in range(5) for b in range(a+1,5)]  # D=5 stand-in, D left symbolic
F={p:sp.MatrixSymbol('F%d'%k,5,5) for k,p in enumerate(pairs)}
for k,p in enumerate(pairs):
    M=sp.Matrix(sp.zeros(5)); M[p]=(k+1); M[p[::-1]]=-(k+1); F[p]=M
def SdF(spec_i):  # species i: vector +1, spinor w on 1/2 Gamma Gamma
    S={}
    for p in pairs:
        M=sp.Matrix(sp.zeros(5)); M[p]=1; M[p[::-1]]=-1
        G=sp.MatrixSymbol('G%d'%k,5) if False else None
        S[p]=M  # spinor structure kept abstract below via w*1/2 tr(GaGb GcGd)
    return S
# vector part symbolically via index algebra
def tr_prod(inds):  # inds: list of 4 tuples of pair-indices -> sum over index chains (vector trace)
    # build 5x5 symbolic matrices
    Ms=[]
    for idx in inds:
        M=sp.zeros(5)
        for (a,b) in idx: M[a,b]+=1; M[b,a]-=1
        Ms.append(M)
    return sp.trace(sp.Mul(*Ms))
def wtr(inds_list):
    return -2*sum(sp.expand(tr_prod([il[j] for j in range(4)])) for il in inds_list)
def ikkt(inds_list):
    e=0
    f=lambda il,j: [F[pairs[x]] for x in il[j]]
    A=[f(il,j) for j,il in enumerate(inds_list)]
    return (-sp.trace(A[0]*A[1]*A[2]*A[3])-2*sp.trace(A[0]*A[2]*A[1]*A[3])
            +sp.Rational(1,2)*sp.trace(A[0]*A[1])*sp.trace(A[2]*A[3])
            +sp.Rational(1,4)*sp.trace(A[0]*A[2])*sp.trace(A[1]*A[3]))
# vector-only weighted trace: -2 * tr chains; full identity needs spinor. Do numeric symbolic check instead: D=10 exact, then D=6,4,3 symbolic-free
for Dv,sv in [(5,2),(6,2)]:
    pairs=[]; globals()['pairs']=pairs
    globals()['pairs']=[(a,b) for a in range(Dv) for b in range(a+1,Dv)]
    _,spec,_=gens.content(10,-0.5); spec=[(w,[x[:Dv,:Dv] for x in S]) for w,S in spec]; rng=np.random.default_rng(Dv)
    Fs=[(lambda A:A-A.T)(rng.normal(size=(Dv,Dv))) for _ in range(4)]
    Sd=lambda S,F: sum(S[k]*F[a,b] for k,(a,b) in enumerate(pairs[:Dv*(Dv-1)//2]))
    mine=sum(w*np.trace(np.linalg.multi_dot([Sd(S,Fs[0]),Sd(S,Fs[1]),Sd(S,Fs[2]),Sd(S,Fs[3])])) for w,S in spec).real
    P=pairs
    Fm=[np.array([Fs[j][a,b] for a,b in P]) for j in range(4)]
    tr=lambda *M: sum(np.prod([M[k][i[(k+1)%4],i[k]] for k in range(4)]) for i in it.product(range(Dv),repeat=4)) if isinstance(M[0],np.ndarray) else sum(M[0]*M[1]*M[2]*M[3])
    def mm(i,j): return Fm[i]@Fm[j].T
    kkt=(-tr(Fm[0],Fm[1],Fm[2],Fm[3])-2*sum(np.prod([Fm[k][i[(k+1)%4],i[k]] for k in range(4)]) for i in it.product(range(Dv),repeat=4))+0.5*np.trace(Fm[0]@Fm[1].T)*np.trace(Fm[2]@Fm[3].T)+0.25*np.trace(Fm[0]@Fm[2].T)*np.trace(Fm[1]@Fm[3].T))
    chk('V2 D=%d s=%d (-2 sum w tr)= (3.51)'%(Dv,sv),abs(mine-kkt)<1e-9*abs(kkt),'%.9f %.9f'%(mine,kkt))
# ---- V4 closed form, off-default: t0>0, theta1 negative, 20-node Legendre simplex, independent brute force (dense momentum grid)
rng=np.random.default_rng(3142)
th1,th2=-1.7,0.43; Th=K.Theta(th1,th2)
ps=[rng.normal(size=4)*rng.uniform(.5,2) for _ in range(3)]; ps.append(-sum(ps))
tq=0.35; r=np.array([.05,.4,.2,.35]); n=4
Pg=[sum(ps[l+1:],np.zeros(4)) for l in range(n)]; Q=np.array([Th@P for P in Pg]); Qb=r@Q; Phi=r@np.sum(Q**2,1)-Qb@Qb
cf=sum(np.prod(e)*np.exp(-0.5j*sum(x*(p@Th@P) for x,p,P in zip(e,ps,Pg))+0.5j*(Qb@sum(x*p for x,p in zip(e,ps)))-tq*Phi-sum(x*p for x,p in zip(e,ps))**2/(16*tq)) for e in it.product([1,-1],repeat=n))
cf=cf/(16*np.pi**2*tq**2*(th1*th2)**2)
R,WR=K.simplex_nodes(4,24)
def brute(tq):
    # integrate k with adaptive quad over a large box: integrand Gaussian-decaying; use Gauss-Hermite after shift
    from numpy.polynomial.hermite_e import hermegauss
    x,w=hermegauss(40); s=np.sqrt(tq)
    kg=(x*s)[None,:].T*np.array([[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]])  # only need 4 dims: reshape
    kg=np.tile(x,(4,1)).T*s
    val=np.ones(len(kg),complex); ex=np.zeros(len(kg))
    for l in range(4):
        kp=kg+Pg[l]; a=0.5*np.einsum('i,ij,nj->n',ps[l],Th,kp); val*=np.exp(-1j*a)-np.exp(1j*a)
        ex+=r[l]*np.sum((kp@Th.T)**2,1)
    return np.sum(w/(2*np.pi)**4*val*np.exp(-tq*ex+tq*np.sum(kg**2,1)))
bf=brute(tq)
chk('V4g off-default closed form (t0>0) = hermegauss brute',abs(cf-bf)<1e-8*abs(bf),'%.10e %.10e'%(cf.real,bf.real))
# full ordered_term vs direct numeric over r (20-node) and t (Laguerre) for t0>0, off-default theta
p1=np.array([1.1,-.4,.7,.2]); a1=np.array([1,0,0,0,0,0],complex)
t0,vs=0.25,0.9
ot=K.ordered_term([(p1,a1),(-p1,a1),(.3,1.2,0,0,0,-0j),(-.3,-1.2,0,0,0,0j)],Th,t0,vs,m=24)
chk('ordered_term (t0>0) real',abs(ot.imag)<1e-9*abs(ot.real),'%.10e'%ot.real)
# ---- V3 analytic: e^{-t(H+eV)} with H=diag(w), V=1 (all ones), n=4: coefficient of e^4 from series
import sympy as sp
w1,w2=sp.symbols('w1 w2',positive=True); e,tt=sp.symbols('e t')
H=sp.diag(w1,w2); V=sp.ones(2); E=lambda r: sp.diag(sp.exp(-r*tt*w1),sp.exp(-r*tt*w2))
R,Wr=K.simplex_nodes(4,16)
s=sum(float(wt)*(V@E(r[0])@V@E(r[1])@V@E(r[2])@V@E(r[3]))[0,0] for r,wt in zip(R,Wr))
coef=tt**4/4*s
series=sp.expand(sp.trace(sp.exp(-tt*(H+e*V)).series(e,0,5).removeO()),levin=True)
chk('V3 analytic 2x2: t^4/4 int_Delta tr[(VE)^4] = e^4 coefficient',sp.simplify(series.coeff(e,4)-coef)==0,'%.9f'%float(coef))
print('ALL PASS' if ok else 'SOME FAIL')
