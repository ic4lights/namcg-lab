"""Package 314 verification: one-loop quartic term at the constant block, IKKT content, common proper-time cut-off.
Run:  python verify_314.py [--offdef]     (needs numpy, scipy; imports gens.py, kernel.py from this folder)"""
import sys, numpy as np, itertools as it
from scipy.linalg import expm, eigh
from numpy.polynomial.hermite import hermgauss
from scipy.integrate import quad
import gens, kernel as K
OFF='--offdef' in sys.argv
rng=np.random.default_rng(2027 if OFF else 314)
ok=True
def check(name,cond,info=''):
    global ok; ok&=bool(cond); print(('PASS ' if cond else 'FAIL ')+name+(' | '+info if info else ''))
def real_modes(waves):
    m=[]
    for p,a in waves: m+=[(p,a),(-p,a.conj())]
    return m
# V1 species identities and controls
def maxtraces(D,sw):
    pairs,spec,s=gens.content(D,sw); S=[np.stack(x) for _,x in spec]; W=[w for w,_ in spec]
    t2=np.abs(sum(w*np.einsum('aij,bji->ab',x,x) for w,x in zip(W,S))).max()
    t3=np.abs(sum(w*np.einsum('aij,bjk,cki->abc',x,x,x,optimize=True) for w,x in zip(W,S))).max()
    t1=np.abs(sum(w*np.einsum('aii->a',x) for w,x in zip(W,S))).max()
    return t1,t2,t3
t=maxtraces(10,-0.5); check('V1 IKKT content: weighted traces of 1,2,3 generators vanish',max(t)<1e-12,'%.1e %.1e %.1e'%t)
t=maxtraces(10,-0.25); check('CTRL-V1a spinor weight -1/4 fires',t[1]>0.5 and t[2]>0.2,'%.2f %.2f'%t[1:])
t=maxtraces(6,-0.5); check('CTRL-V1b D=6 chiral fires',t[1]>0.5,'%.2f %.2f'%t[1:])
# V2 IKKT (3.51)
pairs,spec,_=gens.content(10,-0.5)
def SdotF(S,F): return sum(S[k]*F[a,b] for k,(a,b) in enumerate(pairs))
def mine(F,sp=spec): return -2*sum(w*np.trace(SdotF(S,F[0])@SdotF(S,F[1])@SdotF(S,F[2])@SdotF(S,F[3])) for w,S in sp).real
def ikkt(F1,F2,F3,F4):
    e=np.einsum
    return (-e('mn,nl,lr,rm->',F1,F2,F3,F4)-2*e('mn,lr,mr,ln->',F1,F2,F3,F4)+0.5*e('mn,mn,lr,lr->',F1,F2,F3,F4)+0.25*e('mn,lr,mn,lr->',F1,F2,F3,F4))
md=0
for _ in range(3):
    Fs=[(lambda A:A-A.T)(rng.normal(size=(10,10))) for _ in range(4)]
    cyc=lambda f:sum(f([Fs[(i+k)%4] for i in range(4)]) for k in range(4))/4
    a=cyc(mine); b=cyc(lambda F:ikkt(*F)); md=max(md,abs(a-b)/abs(b))
check('V2 -2 sum_i w_i tr[(S.F1)..(S.F4)] = IKKT1997 (3.51) (cyclic average)',md<1e-12,'max rel %.1e'%md)
Fs=[(lambda A:A-A.T)(rng.normal(size=(10,10))) for _ in range(4)]
bad=sum(mine([Fs[(i+k)%4] for i in range(4)],[(1.0,spec[0][1])]) for k in range(4))/4
check('CTRL-V2 vector loop alone does not match (3.51)',abs(bad-sum(ikkt(*[Fs[(i+k)%4] for i in range(4)]) for k in range(4))/4)>1e-3)
# V3 Duhamel
n=5; A=rng.normal(size=(n,n)); H0=A@A.T; B=rng.normal(size=(n,n)); V=B+B.T; tt=0.6
eps=np.linspace(-0.08,0.08,17); c4=np.polyfit(eps,[np.trace(expm(-tt*(H0+e*V))) for e in eps],10)[-5]
w,U=eigh(H0); Vt=U.T@V@U; R,Wr=K.simplex_nodes(4,14); E=lambda r: np.diag(np.exp(-r*tt*w))
s=sum(wt*np.trace(Vt@E(r[0])@Vt@E(r[1])@Vt@E(r[2])@Vt@E(r[3])) for r,wt in zip(R,Wr))
check('V3 Duhamel quartic coefficient = (t^4/4) int_Delta3',abs(c4-tt**4/4*s)<1e-6*abs(c4),'%.9f vs %.9f'%(c4,tt**4/4*s))
check('CTRL-V3 without 1/4 fails',abs(c4-tt**4*s)>0.1*abs(c4))
# V4 Moyal/Gaussian closed form vs brute force
th1,th2=rng.uniform(0.5,1.5,2)*(np.array([-1,1]) if OFF else 1); Th=K.Theta(th1,th2)
ps=[rng.normal(size=4) for _ in range(3)]; ps.append(-sum(ps)); tq=0.8; r=np.array([0.1,0.35,0.2,0.35])
Pg=[sum(ps[l+1:],np.zeros(4)) for l in range(4)]; Q=np.array([Th@P for P in Pg]); Qb=r@Q; Phi=r@np.sum(Q**2,1)-Qb@Qb
cf=sum(np.prod(e)*np.exp(-0.5j*sum(x*(p@Th@P) for x,p,P in zip(e,ps,Pg))+0.5j*(Qb@sum(x*p for x,p in zip(e,ps)))
        -tq*Phi-(lambda b:b@b)(sum(x*p for x,p in zip(e,ps)))/(16*tq)) for e in it.product([1,-1],repeat=4))/(16*np.pi**2*tq**2)
x,wx=hermgauss(34); x=x/np.sqrt(tq); wx=wx/np.sqrt(tq)
Kg=np.array(np.meshgrid(x,x,x,x,indexing='ij')).reshape(4,-1).T; Wg=np.prod(np.array(np.meshgrid(wx,wx,wx,wx,indexing='ij')).reshape(4,-1),0)
kk=Kg@np.linalg.inv(Th).T; val=np.ones(len(Kg),complex); ex=np.zeros(len(Kg))
for l in range(4):
    kp=kk+Pg[l]; a=0.5*np.einsum('i,ij,nj->n',ps[l],Th,kp); val*=np.exp(-1j*a)-np.exp(1j*a); ex+=r[l]*np.sum((kp@Th.T)**2,1)
bf=np.sum(Wg*val*np.exp(-tq*ex+tq*np.sum(Kg**2,1)))/(2*np.pi)**4
check('V4 four-insertion trace: closed form = brute force',abs(cf-bf)<1e-9*abs(cf),'%.10e vs %.10e'%(cf.real,bf.real))
# V5 two-point reproduction of item 224 (vector species)
p=rng.normal(size=4); al=np.zeros(6,complex); al[0]=0.8+0.3j; t0,vs=(0.15,0.4) if OFF else (0.3,0.2)
modes=[(p,al),(-p,al.conj())]
g2=sum(K.ordered_term([modes[i],modes[j]],Th,t0,vs,m=40,spec=[spec[0]]) for i,j in [(0,1),(1,0)]).real
Thp2=(Th@p)@(Th@p); J=lambda t: quad(lambda r: np.exp(-t*r*(1-r)*Thp2),0,1)[0]
ref=abs(al[0])**2/(4*np.pi**2*(th1*th2)**2)*quad(lambda t: np.exp(-t*vs)*(1-np.exp(-p@p/(4*t)))*2*(-2)*Thp2*J(t)/t,t0,np.inf,limit=200)[0]
check('V5 machinery reproduces item-224 generator two-point term',abs(g2-ref/2)<1e-7*abs(ref),'%.10f vs %.10f'%(g2,ref/2))
# V6 single linearly polarised wave: strictly negative; spinor-only control positive
for tr in range(5):
    th=rng.uniform(0.3,2,2)*rng.choice([-1,1],2); Thx=K.Theta(*th); p=rng.normal(size=4)*rng.uniform(0.3,3)
    a=rng.normal(size=6)*np.exp(1j*rng.uniform(0,6.3)); t0=[0,0.05,0.5,2.0,0][tr]; vs=[0.1,0,0.7,0.2,1.5][tr]
    g=K.quartic(real_modes([(p,a)]),Thx,t0,vs,m=8)
    gs=K.quartic(real_modes([(p,a)]),Thx,t0,vs,m=8,spec=[spec[1]])
    check('V6 single wave Gamma4<0 (t0=%.2f vs=%.1f)'%(t0,vs),g.real<0 and abs(g.imag)<1e-10*abs(g.real),'%.4e'%g.real)
    check('CTRL-V6 spinor loop alone >0',gs.real>0,'%.4e'%gs.real)
# V7 UV: t0 -> 0
p=np.array([.6,-.8,.5,.3]); a=np.array([1,0.5,0,0,0,0],complex); vals=[K.quartic(real_modes([(p,a)]),Th,t0,0.0,m=10).real for t0 in (0.01,0.001,0.0)]
check('V7 t0->0 limit exists (differences shrink ~t0^2)',abs(vals[1]-vals[2])<0.05*abs(vals[0]-vals[2]),'%.8e %.8e %.8e'%tuple(vals))
# V8 symmetries: rho = theta1 reversal, not invariant; R_pi invariant
Pr=np.diag([1,-1,1,1.]); Rpi=np.diag([-1,-1,1,1.]); waves=[(rng.normal(size=4),rng.normal(size=6).astype(complex)) for _ in range(2)]
g=K.quartic(real_modes(waves),Th,0,0.0,m=12).real; gr=K.quartic(real_modes([(Pr@p,a) for p,a in waves]),Th,0,0.0,m=12).real
gR=K.quartic(real_modes([(Rpi@p,a) for p,a in waves]),Th,0,0.0,m=12).real; gt=K.quartic(real_modes(waves),K.Theta(-th1,th2),0,0.0,m=12).real
check('V8a Gamma4[u o rho] = Gamma4 with theta1 reversed',abs(gr-gt)<1e-9*abs(g),'%.10e %.10e'%(gr,gt))
wit=[(np.array([1.2,0.9,1.1,0.]),np.eye(6)[0].astype(complex)),(np.array([0.,1.3,0.,1.0]),np.eye(6)[0].astype(complex))]
Thw=K.Theta(0.7,1.4) if OFF else K.Theta(1.0,1.0); rel=[]
for mm in (10,14):
    gw=K.quartic(real_modes(wit),Thw,0,0.0,m=mm).real; gwr=K.quartic(real_modes([(Pr@p,a) for p,a in wit]),Thw,0,0.0,m=mm).real; rel.append((gw-gwr)/abs(gw))
check('V8b Gamma4 not rho-invariant (fixed witness, stable under quadrature m=10,14)',abs(rel[1])>1e-2 and abs(rel[0]-rel[1])<1e-2*abs(rel[1]),'rel diff %.5f, %.5f'%tuple(rel))
check('V8c Gamma4 R_pi-invariant',abs(g-gR)<1e-10*abs(g))
w2=[(np.array([.7,-.4,0,0]),np.eye(6)[0].astype(complex)),(np.array([.2,.9,0,0]),np.eye(6)[1].astype(complex))]
check('CTRL-V8 momenta in (x1,x2) only: rho-invariant',abs(K.quartic(real_modes(w2),Th,0,0,m=8).real-K.quartic(real_modes([(Pr@p,a) for p,a in w2]),Th,0,0,m=8).real)<1e-12)
# V9 tree quartic vanishes on a single real wave: Moyal phase p.Theta p = 0 for collinear legs
check('V9 collinear legs: p.Theta(mp)=0 (tree commutator and connection source vanish)',abs(p@Th@(2.3*p))<1e-14)
# V10 families (observation, not a bound)
neg=0; tot=0
for tr in range(6):
    s=rng.uniform(0.2,1.8); a_=rng.normal(size=4)*s; b_=rng.normal(size=4)*s
    wv=[(q,rng.normal(size=6)+1j*rng.normal(size=6)*(tr%2)) for q in ([a_,b_] if tr<3 else [a_,b_,a_+b_,a_-b_])]
    g=K.quartic(real_modes(wv),K.Theta(*rng.uniform(0.4,1.6,2)),0,0.0,m=6).real; tot+=1; neg+=g<0
print('OBS V10 families: Gamma4 negative on %d of %d computed configurations'%(neg,tot))
print('ALL PASS' if ok else 'SOME FAIL')
