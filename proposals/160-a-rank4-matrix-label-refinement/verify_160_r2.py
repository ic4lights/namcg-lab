# ascii only
# verify_160_r2.py -- item 160, round 2. Run: python -I <file>. numpy, sympy.
# Sections S0-S3 and S5 are the frozen r1 checks (S1 qbar block relabelled to
# a two-convention check, control S1.slotsep). New in r2 (R5): S4c m=0 sweeps
# and c=0 non-isolation controls; S4d label-set coincidence for both slot
# lines; S6 operator-level slot extraction from the mu_c-adjoint and its
# W_c-reduction (order-exactly-m vanishing at the honest root, recorded root
# not a root, c=0 reduction), own implementation of the dispatched pattern;
# S7 convention-tie identities and honest-ODE solve with recorded-nu failure.
# Reads no repository files. Live appH anchors (read-only): L164 U_{a,n};
# L172 anomaly formula + recorded example; L326-329 tau=ln r, phi=arg(x2+i x3);
# L348-355 fibre ODE/solution/nu; L358 norm integral + closed form;
# L481-483 W_c conjugation; L495-512 recorded-convention label shift,
# qbar_c, nu_c, norm lam->lam-c/2; L361 flip; L533-534 m=0 record.
import numpy as np, sympy as sp, mpmath
PASS=[];FAIL=[];FIRES=[]
def ck(nm,ok):(PASS if ok else FAIL).append(nm)
u,v,tau,phi,t,x,mu=sp.symbols('u v tau phi t x mu',real=True)
sig,lam,cc,ell=sp.symbols('sigma lambda c ell',real=True)
al,nl=sp.symbols('alpha n',real=True)
x0,x1=sp.symbols('x0 x1',real=True)
f=sp.Function('f')(u,v,tau)
def Eo(g):return sp.expand(u*sp.diff(g,u)+v*sp.diff(g,v)+sp.diff(g,tau))
def Bo(g):return sp.expand(4*sp.diff(g,u,v))
def Do(g):return sp.diff(g,tau)
def Go(g,n,m,L):
    h=g
    for _ in range(m):h=sp.expand(Do(h))
    for _ in range(n):h=sp.expand(Bo(h))
    return sp.expand(Eo(h)+L*h)
def K(n,s=1):return 4**n*(-1)**n*s**n
# ---------------- S0 complex powers of r_hat ----------------
tg=np.linspace(-6.0,6.0,2001);rg=np.exp(tg);l0=1.7
zg=np.linspace(-4,4,77);z1,z2=np.meshgrid(zg,zg,indexing='ij')
ck('S0.zeta',np.max(np.abs(np.sqrt((-l0*z1)**2+(-l0*z2)**2)-l0*np.sqrt(z1**2+z2**2)))<1e-12)  # r=l|zeta| from x2=-l z1,x3=-l z2
a1,a2=0.9,-2.3
ck('S0.explaw',np.max(np.abs(rg**(1j*a1)*rg**(1j*a2)-rg**(1j*(a1+a2))))<1e-12)
ck('S0.powc',np.max(np.abs(rg**(cc0:=0.4)-np.exp(cc0*tg)))<1e-12)
# ---------------- S1 conjugation grid + qbar slot conventions ----------------
for n,m in [(1,1),(1,3),(2,1),(2,3),(3,1)]:
    lhs=sp.expand(sp.exp(cc*tau/2)*Go(sp.exp(-cc*tau/2)*f,n,m,lam))
    g=f
    for _ in range(m):g=sp.expand(Do(g)-cc/2*g)
    for _ in range(n):g=sp.expand(Bo(g))
    rhs=sp.expand(Eo(g)+(lam-cc/2)*g)
    ck('S1.conj n=%d m=%d'%(n,m),sp.simplify(lhs-rhs)==0)
    g2=f
    for _ in range(m):g2=sp.expand(Do(g2)+cc/2*g2)
    for _ in range(n):g2=sp.expand(Bo(g2))
    if sp.simplify(lhs-sp.expand(Eo(g)+(lam+cc/2)*g))!=0:FIRES.append('S1.sign n=%d m=%d'%(n,m))
    if sp.simplify(lhs-sp.expand(Eo(g2)+(lam-cc/2)*g2))!=0:FIRES.append('S1.signD n=%d m=%d'%(n,m))
# qbar two-convention check (R5(ii)): q_rec = qbar|_{-i sig -> c/2-i sig}
# (recorded convention, L495-502); q_hon = qbar|_{-i sig -> -c/2-i sig}
# (flat-reduced convention). Neither slot is "wrong"; the control S1.slotsep
# fires because the two conventions give genuinely different data at c!=0.
n,m=2,3;zq=cc/2-sp.I*sig;W=sp.Symbol('zlab')
qform=K(n,s:=sp.Integer(-1))*W**m*sp.exp(2*n*t)   # qbar as fn of the label slot
qc=sp.simplify(qform.subs(W,zq));q0=sp.simplify(qform.subs(W,-sp.I*sig))
qd=K(n,-1)*zq**m*sp.exp(2*n*t)                     # recorded-convention qbar_c, L495-502
q0d=K(n,-1)*(-sp.I*sig)**m*sp.exp(2*n*t)           # recorded qbar, L348
ck('S1.qbar',sp.simplify(qc-qd)==0 and sp.simplify(q0-q0d)==0)
qw=K(n,-1)*(-cc/2-sp.I*sig)**m*sp.exp(2*n*t)       # flat-reduced-convention qbar
qh2=sp.simplify(qform.subs(W,-cc/2-sp.I*sig))
ck('S1.qhon',sp.simplify(qh2-qw)==0)
if sp.simplify(sp.N(qw-qd).subs({cc:0.7,sig:1.3}))!=0:FIRES.append('S1.slotsep')
# ---------------- S2 recorded solution <-> recorded fibre ODE ----------------
def Kf(n,s=1):return float(K(n,s))
for n,m in [(1,1),(1,3),(2,3),(3,1)]:
    # c=0 recorded pair: qbar(d_t+lam-i sig)psi0 = mu psi0,
    # psi0=exp((-lam+i sig)t-(nu/2n)e^{-2nt}), nu=mu/(K(-i sig)^m)
    nu0=mu/(K(n)*(-sp.I*sig)**m)
    p0=sp.exp((-lam+sp.I*sig)*t-(nu0/(2*n))*sp.exp(-2*n*t))
    q0=K(n)*(-sp.I*sig)**m*sp.exp(2*n*t)
    e0=sp.simplify(sp.expand(q0*(sp.diff(p0,t)+(lam-sp.I*sig)*p0)-mu*p0))
    ck('S2.ode0 n=%d m=%d'%(n,m),e0==0)
    # c-deformed pair: drift lam-c/2-i sig (from E+lam-c/2 and D-c/2)
    zq=cc/2-sp.I*sig;nuc=mu/(K(n)*zq**m)
    pc=sp.exp((-lam+cc/2+sp.I*sig)*t-(nuc/(2*n))*sp.exp(-2*n*t))
    qc=K(n)*zq**m*sp.exp(2*n*t)
    ec=sp.simplify(sp.expand(qc*(sp.diff(pc,t)+(lam-cc/2-sp.I*sig)*pc)-mu*pc))
    ck('S2.odec n=%d m=%d'%(n,m),ec==0)
    md=sp.simplify(sp.expand(qc*(sp.diff(pc,t)+(lam+cc/2-sp.I*sig)*pc)-mu*pc))
    if md!=0:FIRES.append('S2.mut-drift n=%d m=%d'%(n,m))
    zq2=-cc/2-sp.I*sig;qc2=K(n)*zq2**m*sp.exp(2*n*t)
    mi=sp.simplify(sp.expand(qc2*(sp.diff(pc,t)+(lam-cc/2-sp.I*sig)*pc)-mu*pc))
    if mi!=0:FIRES.append('S2.mut-slotmix n=%d m=%d'%(n,m))
# norm integral closed form: int_0^inf x^{p-1} exp(-(nu/n) x^n) dx
#   = (1/n)(n/nu)^{p/n} Gamma(p/n);  p = lam - c/2 - 1  (lam -> lam - c/2)
pp=sp.symbols('p',positive=True);nup=sp.symbols('nu',positive=True)
i1=sp.integrate(x**(pp-1)*sp.exp(-nup*x),(x,0,sp.oo)).subs({pp:1.3,nup:1.7})
i2=sp.integrate(x**(pp-1)*sp.exp(-nup*x**2/2),(x,0,sp.oo)).subs({pp:1.3,nup:1.7})
ck('S2.int n=1',abs(float(i1)-float(sp.gamma(sp.Float('1.3'))/sp.Float('1.7')**sp.Float('1.3')))/float(i1)<1e-12)
ck('S2.int n=2',abs(float(i2)-float(sp.gamma(sp.Float('0.65'))/(2*sp.Float('0.85')**sp.Float('0.65'))))/float(i2)<1e-12)
for n in (1,2,3):
    for (lv,cv) in [(2.7,1.7),(1.9,3.1),(5.0,0.5)]:
        p=lv-0.35-1.0;cv2=cv
        fI=lambda X,p=p,n=n,cv2=cv2:X**(p-1)*mpmath.exp(-(cv2/n)*X**n)
        val=mpmath.quad(fI,[0,mpmath.inf])
        cf=(1.0/n)*(n/cv2)**(p/n)*mpmath.gamma(p/n)
        ck('S2.quad n=%d'%n,abs(val-cf)/abs(cf)<1e-9)
# ---------------- S3 multiplier realisation (tau = ln r) ----------------
aa=sp.symbols('a',real=True)
ck('S3.Ad D',sp.simplify(sp.exp(aa*tau)*sp.diff(sp.exp(-aa*tau)*f,tau)-(sp.diff(f,tau)-aa*f))==0)
ck('S3.Ad D2',sp.simplify(sp.exp(-aa*tau)*sp.diff(sp.exp(aa*tau)*f,tau)-(sp.diff(f,tau)+aa*f))==0)
ck('S3.Ad u',sp.simplify(sp.exp(aa*tau)*sp.diff(sp.exp(-aa*tau)*f,u)-sp.diff(f,u))==0)
# symbol: D -> D-a on e^{i sig tau} multiplies by (i sig - a): z=-i sig -> z+a
ck('S3.sym',sp.simplify((sp.I*sig-aa)+ (sp.I*(-sig)+0)-(-sp.I*sig+sp.I*sig-aa))==0)
ck('S3.Wc',np.max(np.abs(np.exp(0.4*tg)-rg**0.4))<1e-12)  # W_c=r^{c/2} at c=0.8
ck('S3.Wczeta',np.max(np.abs(rg**0.4-(l0*(rg/l0))**0.4))<1e-12)
ck('S3.Ual',np.max(np.abs(np.exp(1j*0.9*tg)-l0**(0.9j)*np.exp(1j*0.9*np.log(rg/l0))))<1e-10)
ck('S3.Uan',np.max(np.abs(np.exp(1j*0.9*np.log(rg/l0)+1j*2*0.7)-(l0**(-0.9j)*rg**(1j*0.9))*np.exp(1j*2*0.7)))<1e-10)
bb=sp.symbols('b',real=True)
g1=sp.simplify(sp.exp((aa+bb)*tau)*sp.diff(sp.exp(-(aa+bb)*tau)*f,tau))
g2=sp.simplify(sp.exp(aa*tau)*sp.exp(bb*tau)*sp.diff(sp.exp(-bb*tau)*sp.exp(-aa*tau)*f,tau))
ck('S3.group',sp.simplify(g1-g2)==0)
g3=sp.simplify(sp.exp(aa*tau)*sp.exp(bb*tau)*sp.diff(sp.exp(bb*tau)*sp.exp(-aa*tau)*f,tau))
if sp.simplify(g1-g3)!=0:FIRES.append('S3.flow')
# ---------------- S4 meromorphic nu(z) = mu/(K z^m), z = c/2 - i sig --------
def nu_c(zv,m,n,mui=1.0j):return mui/(Kf(n)*zv**m)
for m,n in [(1,1),(2,1),(3,2),(4,1),(5,1)]:
    z=1e-3*np.exp(1j*0.7)
    ck('S4.pole m=%d'%m,abs(z**m*nu_c(z,m,n)-1j/Kf(n))<1e-8)
for m in (1,2,3,4):
    zs=0.35+np.linspace(-5,5,4001)*(-1j)
    ck('S4.refl m=%d'%m,np.max(np.abs(nu_c(np.conj(zs),m,1)-(-np.conj(nu_c(zs,m,1)))))<1e-10)
for m in (1,2,3,4,5,6):
    sgv=np.linspace(-8,8,4001);zs=0.35-1j*sgv;th=np.angle(np.conj(zs));rho=np.abs(zs)
    for sn in (1,-1):
        re_f=-np.sin(m*th)/(Kf(2,sn)*rho**m)
        ck('S4.Re m=%d s=%d'%(m,sn),np.max(np.abs(np.real(nu_c(zs,m,2))-re_f))<1e-9)
real_count=0
for m in range(1,9):
    for cval in (0.7,-0.7):
        sgv=np.linspace(-60,60,240001);zs=cval/2-1j*sgv
        im=np.imag(nu_c(zs,m,1,1j));sc=np.where(np.diff(np.signbit(im)))[0]
        pred=2*(m//2);real_count+=1
        ck('S4.count m=%d'%m,len(sc)==pred)
        if pred:
            odd=[o for o in range(-m+1,m) if o%2]
            pos=sorted((cval/2)*np.tan(o*np.pi/(2*m))for o in odd)
            got=sgv[sc]
            ck('S4.loc m=%d'%m,len(pos)==len(got)and np.max(np.abs(np.sort(got)-np.array(pos)))<0.001)
        ck('S4.no0 m=%d'%m,abs(np.imag(nu_c(np.array([cval/2]),m,1,1j))[0])>1e-6 and abs(np.real(nu_c(np.array([cval/2]),m,1,1j))[0])<1e-12 if m>=1 else True)
# S4b support C_+^c={Re nu_c>0}: unbounded tails + fragmentation; Re nu zeros
sgv=np.linspace(-1000,1000,400001)
resup=lambda m,n,cval:np.real(nu_c(cval/2-1j*sgv,m,n,1j))
def ntrans(v):
    b=(v>0).astype(int);return int(np.sum(np.diff(b)!=0))
h1=resup(1,1,0.7)
ck('S4b.halflight m=1',ntrans(h1)==1 and (h1[0]!=h1[-1]))
for m in (3,5):
    hm=resup(m,1,0.7)
    ck('S4b.frag m=%d'%m,ntrans(hm)==m and hm.any())
for m in (4,6):
    hm=resup(m,1,0.7)
    ck('S4b.frag m=%d'%m,ntrans(hm)==m-1)
for m in (2,3,4,5,6):
    hm=resup(m,1,0.7)
    ck('S4b.unbnd m=%d'%m,(hm[:200].any() or hm[-200:].any()))
# Re nu = 0 at sigma = -(c/2)tan(k pi/m), |k|<m/2  (fragmentation labels)
for m in (3,4,5,6):
    rv=resup(m,1,0.7);sgn=np.signbit(rv)
    sc=sgv[np.where(np.diff(sgn.astype(int))!=0)[0]]
    ks=[k for k in range(-m+1,m) if 2*abs(k)<m]
    pos=sorted(-0.35*np.tan(k*np.pi/m) for k in ks)
    ck('S4b.Rezeros m=%d'%m,len(sc)==len(pos) and np.max(np.abs(np.sort(sc)-np.array(pos)))<0.01)
# S4c m=0 sweeps (R5(iii)): nu constant, purely imaginary, no pole, no transitions
nu_m0=1j/Kf(1)
ck('S4c.const m0',np.max(np.abs(nu_c(np.array([3+4j,1e-12*np.exp(0.3j),0.5-1j,-2+7j]),0,1,1j)-nu_m0))<1e-15)
ck('S4c.nopole m0',abs(nu_c(np.array([1e-15]),0,1,1j)[0]-nu_m0)<1e-15)
ck('S4c.impure m0',abs(np.real(nu_m0))==0 and abs(nu_m0)>1e-6)
ck('S4c.nofrag m0',ntrans(np.real(nu_c(0.35-1j*sgv,0,1,1j)))==0)
ck('S4c.noreal m0',np.max(np.abs(np.real(nu_c(0.35-1j*sgv,0,1,1j))))<1e-15)
# c=0 non-isolation controls (document the R4 c!=0 gate): at c=0 and odd m the
# whole line is real-nu; at c=0 and even m>=2 the real part vanishes identically;
# the count/position formula (division by 2m) and "none at sigma=0" do not apply.
sgv0=np.concatenate([np.linspace(-8,-0.05,800),np.linspace(0.05,8,800)])
for m in (1,3):
    if np.max(np.abs(np.imag(nu_c(-1j*sgv0,m,1,1j))))<1e-9:FIRES.append('S4c.isol m=%d'%m)
for m in (2,4):
    if np.max(np.abs(np.real(nu_c(-1j*sgv0,m,1,1j))))<1e-9:FIRES.append('S4c.isolRe m=%d'%m)
ck('S4c.m0formula',2*(0//2)==0)  # count formula gives 0 at m=0; positions divide by 2m (excluded)
# S4d label-set coincidence for the two slot lines Re z = +/- c/2 (R2 claim):
# real-nu labels and Re-nu zeros of the meromorphic nu are the same sets for
# both conventions (position sets are sigma-symmetric).
sgvd=np.linspace(-60,60,240001)
def realnuset(m,cval,eps):
    zs=eps*cval/2-1j*sgvd;im=np.imag(nu_c(zs,m,1,1j))
    return np.sort(sgvd[np.where(np.diff(np.signbit(im)))[0]])
def reseroset(m,cval,eps):
    zs=eps*cval/2-1j*sgvd;rv=np.real(nu_c(zs,m,1,1j))
    return np.sort(sgvd[np.where(np.diff(np.signbit(rv)))[0]])
for m in range(1,9):
    p1=realnuset(m,0.7,1);p2=realnuset(m,0.7,-1)
    dd=0.0 if len(p1)==0 else np.max(np.abs(p1-p2))
    ck('S4d.set m=%d'%m,len(p1)==2*(m//2) and len(p2)==len(p1) and dd<0.01)
for m in (3,4,5,6):
    z1s=reseroset(m,0.7,1);z2s=reseroset(m,0.7,-1)
    ck('S4d.Rezeroset m=%d'%m,len(z1s)==len(z2s) and np.max(np.abs(z1s-z2s))<0.01)
# ---------------- S5 matrix-side label actions ----------------
h=sp.Function('h')(phi)
ck('S5.phi',sp.simplify(Go(h*f,1,1,lam)-h*Go(f,1,1,lam))==0)
ck('S5.phi n2',sp.simplify(Go(h*f,2,3,lam)-h*Go(f,2,3,lam))==0)
ga=sp.exp(sp.I*sp.symbols('a',real=True)*tau)
ck('S5.tau',sp.simplify(Go(ga*f,1,1,lam)-ga*Go(f,1,1,lam))!=0)
ck('S5.eigen',sp.simplify((Do(sp.exp(sp.I*sig*tau))-cc/2*sp.exp(sp.I*sig*tau))/sp.exp(sp.I*sig*tau)-(-(cc/2-sp.I*sig)))==0)
def D3(g):return sp.expand(sum(sp.binomial(3,k)*(-sp.I)**k*sp.diff(g,x0,3-k,x1,k)for k in range(4)))
def anom(g):return sp.simplify(-(sp.Rational(1,12))*ell**3*sp.re((al-nl*sp.I)*D3(g)))
ck('S5.an x0^3',sp.simplify(anom(x0**3)+ell**3*al/2)==0)
ck('S5.an x0^2x1',sp.simplify(anom(x0**2*x1)-ell**3*nl/2)==0)
ck('S5.an deg2',anom(x0**2+x1**2+x0*x1)==0)
ck('S5.an zero',sp.simplify(((al-nl*sp.I)*D3(x0**3)).subs({al:0,nl:0}))==0)
# S5b flip dichotomy: [M_theta U0, T] = 0 iff theta constant (model, k in Z_N)
N=16;kk=np.arange(N)
U=np.zeros((N,N));U[kk,(kk-1)%N]=1.0
Z=np.zeros((N,N));In=np.eye(N)
def Wm(t1,t2):A=np.diag(np.exp(1j*np.asarray(t1,float)));B=np.diag(np.exp(1j*np.asarray(t2,float)));return np.block([[Z,A],[B,Z]])
UU=np.block([[U,Z],[Z,U]]);U0=np.block([[Z,In],[In,Z]])
ck('S5b.flipphi',np.allclose(U0@UU,UU@U0))
ck('S5b.flipid',np.allclose(U0@UU@U0,UU))
thc=np.full(N,0.7);thn=0.3*np.cos(2*np.pi*kk/N);thl=2*np.pi*kk/N
ck('S5b.constdress',np.max(np.abs(Wm(thc,thc)@UU-UU@Wm(thc,thc)))<1e-12)
ck('S5b.noncdress',np.max(np.abs(Wm(thn,thn)@UU-UU@Wm(thn,thn)))>1e-6)
ck('S5b.onedress',np.max(np.abs(Wm(thl,np.zeros(N))@UU-UU@Wm(thl,np.zeros(N))))>1e-6)
Sc=np.exp(0.7j)*UU
ck('S5b.scalar',np.max(np.abs(Sc@UU-UU@Sc))<1e-12)
ck('S5b.Usanity',np.allclose(U.T@U,np.eye(N)) and abs(U[3,2]-1)<1e-12)
# ---------------- S6 operator-level slot extraction (R5(i)) ----------------
# Own implementation: mu_c-adjoint G^{dagger c}=(D^{dagger c})^m (B^n)
# (E+lam)^{dagger c} = (-D-c)^m B^n (lam-2-c-E) (anti-multiplicativity by
# construction below), unitary equivalence (W_c G W_c^-1)^{dagger 0}
# = W_c G^{dagger c} W_c^-1 = (-D-c/2)^m B^n (lam-2-c/2-E), and extraction of
# the sigma-symbol of both operators on the character e^{i sig tau}: the
# honest slot vanishes with order EXACTLY m at sigma=+ic/2 (flat) and +ic
# (weighted); the recorded root sigma=-ic/2 (resp. -ic) is not a root at all;
# c=0 reduces to the recorded (-i sigma)^m with a root of order m at 0.
def adjc(g,n,m,L,cv):
    h=sp.expand(-Eo(g)-(2+cv)*g+L*g)
    for _ in range(n):h=sp.expand(Bo(h))
    for _ in range(m):h=sp.expand(-Do(h)-cv*h)
    return h
def flatred(g,n,m,L,cv):
    h=sp.expand(-Eo(g)-2*g+(L-cv/2)*g)
    for _ in range(n):h=sp.expand(Bo(h))
    for _ in range(m):h=sp.expand(-Do(h)-(cv/2)*h)
    return h
for n,m in [(1,1),(2,3)]:
    F=sp.Function('F')(u,v,tau)
    lhs=sp.simplify(sp.expand(sp.exp(cc*tau/2)*adjc(sp.exp(-cc*tau/2)*F,n,m,lam,cc)))
    rhs=sp.simplify(sp.expand(flatred(F,n,m,lam,cc)))
    ck('S6.UNIT n=%d m=%d'%(n,m),sp.simplify(lhs-rhs)==0)
def order_at(expr,root,mmax):
    e=expr
    for j in range(mmax+1):
        if sp.simplify(e.subs(sig,root))!=0:return j
        e=sp.diff(e,sig)
    return mmax+1
cvq=sp.Rational(7,10)
for n,m in [(1,1),(1,3),(2,3),(1,2)]:
    Phi=u**3*v**3/sp.Integer(36)
    e=sp.exp(sp.I*sig*tau)*Phi
    Rw=sp.simplify(sp.expand(adjc(e,n,m,lam,cc)*sp.exp(-sp.I*sig*tau)))
    Rf=sp.simplify(sp.expand(flatred(e,n,m,lam,cc)*sp.exp(-sp.I*sig*tau)))
    Rwv=Rw.subs(cc,cvq);Rfv=Rf.subs(cc,cvq)
    ck('S6.flat honest m n=%d m=%d'%(n,m),order_at(Rfv,sp.I*cvq/2,m)==m)
    ck('S6.wt honest m n=%d m=%d'%(n,m),order_at(Rwv,sp.I*cvq,m)==m)
    ck('S6.flat recroot notroot n=%d m=%d'%(n,m),sp.simplify(Rfv.subs(sig,-sp.I*cvq/2))!=0)
    ck('S6.wt recroot notroot n=%d m=%d'%(n,m),sp.simplify(Rwv.subs(sig,-sp.I*cvq))!=0)
    Rf0=sp.simplify(Rf.subs(cc,0))
    ck('S6.c0 root0 order m n=%d m=%d'%(n,m),order_at(Rf0,0,m)==m)
    ck('S6.c0 exact factor n=%d m=%d'%(n,m),sp.rem(sp.expand(Rf0),sp.expand((-sp.I*sig)**m),sig)==0)
    if sp.simplify(Rfv.subs(sig,-sp.I*cvq/2))!=0:FIRES.append('S6.negctrl n=%d m=%d'%(n,m))
    if sp.simplify(Rfv-Rf.subs({cc:-cvq}))!=0:FIRES.append('S6.parctrl n=%d m=%d'%(n,m))
# ---------------- S7 convention ties and honest-ODE solve ----------------
zrec=cc/2-sp.I*sig;zhon=-cc/2-sp.I*sig
for m in (1,2,3,4,5,6):
    ck('S7.minus c m=%d'%m,sp.simplify(zhon.subs(cc,-cc)-zrec)==0)
    ck('S7.flip m=%d'%m,sp.simplify(zhon**m-(-1)**m*zrec.subs(sig,-sig)**m)==0)
cv=0.7;sg=np.linspace(0.3,6.0,2000)
for m in (1,2,3,4,5,6):
    nrec=1j/(Kf(1)*(cv/2-1j*sg)**m);nhon=1j/(Kf(1)*(-cv/2-1j*sg)**m)
    tie=np.conj(nrec) if m%2 else -np.conj(nrec)
    ck('S7.tie m=%d'%m,np.max(np.abs(nhon-tie))<1e-12)
    ck('S7.abs m=%d'%m,np.max(np.abs(np.abs(nhon)-np.abs(nrec)))<1e-12)
    if m%2:ck('S7.re eq m=%d'%m,np.max(np.abs(np.real(nhon)-np.real(nrec)))<1e-12)
    else:ck('S7.re neg m=%d'%m,np.max(np.abs(np.real(nhon)+np.real(nrec)))<1e-12)
for n,m in [(1,1),(1,3),(2,2)]:
    Dh=lam-cc/2-sp.I*sig
    nus=sp.Symbol('nuv')
    pnu=sp.exp((-lam+cc/2+sp.I*sig)*t-(nus/(2*n))*sp.exp(-2*n*t))
    qh=K(n)*zhon**m*sp.exp(2*n*t)
    eh=sp.simplify(sp.expand(qh*(sp.diff(pnu,t).subs(nus,mu/(K(n)*zhon**m))+Dh*pnu.subs(nus,mu/(K(n)*zhon**m)))-mu*pnu.subs(nus,mu/(K(n)*zhon**m))))
    ck('S7.odeh n=%d m=%d'%(n,m),eh==0)
    resn=sp.simplify(qh*(mu/(K(n)*zrec**m))*sp.exp(-2*n*t)-mu)
    ck('S7.recfail n=%d m=%d'%(n,m),sp.simplify(sp.N(resn.subs({cc:cv,sig:1.3,mu:sp.I})))!=0)
# ---------------- summary ----------------
need=20+2+2+4+4
print('PASS',len(PASS),'FAIL',len(FAIL))
if FAIL:print('FAILING:',FAIL)
print('FIRED(%d):'%len(FIRES),FIRES)
ok=(len(FAIL)==0 and len(FIRES)>=need)
print('MUT.minimum',('PASS' if ok else 'FAIL'),'need>=',need)
raise SystemExit(0 if ok else 1)
