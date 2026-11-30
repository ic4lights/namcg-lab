"""Item 141 r1: lattice test of the first-order angular-reduction lemma (Poisson limit, Gaussian order,
one transverse momentum k of the (x3,x4) plane, b=1). Run:
  python proposals/141-b-nonconstant-f-n1/lattice_angular_r1.py
Euclidean action S = 1/2 sum_links f^{-1} (dphi)^2 + 1/2 sum_sites a^2 f k^2 phi^2 on a square lattice,
Dirichlet box; slice row x2=0, branch point at a link midpoint (origin). The state on the slice is the
half-plane path integral Psi = exp(-phi W phi/2); region A = slice sites with x1>0.
Lemma: d/deps S_n[f=1+eps h] at eps=0 depends only on the angular average h0 of h about the branch point.
Checks: PC1 (2W)^{-1} = (A^{-1})_00 (state construction); PC2 C2-odd h gives dS=0 to round-off (exact lattice
symmetry + purity); T1 bump vs its rotation average -> 0 under refinement; T2 m=2 harmonic / m=0 -> 0;
teeth: ring of another radius differs at O(1); m=0 response nonzero."""
import numpy as np, scipy.sparse as sps, scipy.sparse.linalg as spl
from scipy.special import i0e
import sys
L=10.0; kmass=1.0; d=0.8; w=0.6; f0amp=0.0; w0=0.7

def build(N, h, eps):
    a=L/N
    xs=a*(np.arange(N)+0.5-N/2)           # x1, symmetric, origin at link midpoint
    M=N//2
    ys=a*np.arange(-M,M+1)                 # x2, slice j=M (x2=0)
    X1,X2=np.meshgrid(xs,ys,indexing='ij')
    f=lambda x,y: 1.0+f0amp*np.exp(-(x*x+y*y)/w0**2)+eps*h(x,y)
    idx=lambda i,j: i*(2*M+1)+j
    n=N*(2*M+1)
    def assemble(lower):
        rows=[];cols=[];vals=[]
        def add(p,q,v): rows.append(p);cols.append(q);vals.append(v)
        for i in range(N):
            for j in range(2*M+1):
                if lower and j>M: continue
                p=idx(i,j)
                wt = 0.5 if (lower and j==M) else 1.0
                add(p,p,wt*a*a*kmass**2*f(xs[i],ys[j]))
                # horizontal link (i,j)-(i+1,j), and boundary links (Dirichlet)
                for di in (-1,1):
                    ii=i+di
                    xm=xs[i]+di*a/2
                    c=wt/f(xm,ys[j])
                    if 0<=ii<N:
                        if di==1:
                            q=idx(ii,j); add(p,p,c);add(q,q,c);add(p,q,-c);add(q,p,-c)
                    else:
                        add(p,p,c)
                for dj in (-1,1):
                    jj=j+dj
                    ym=ys[j]+dj*a/2
                    if lower and jj>M: continue      # vertical links 0<->+1 belong to the upper half
                    c=1.0/f(xs[i],ym)
                    if 0<=jj<2*M+1:
                        if dj==1:
                            q=idx(i,jj); add(p,p,c);add(q,q,c);add(p,q,-c);add(q,p,-c)
                    else:
                        add(p,p,c)
        return sps.csc_matrix((vals,(rows,cols)),shape=(n,n))
    Alow=assemble(True)
    s0=np.array([idx(i,M) for i in range(N)])
    lo=np.array([idx(i,j) for i in range(N) for j in range(M)])
    A00=Alow[s0][:,s0].toarray(); A0l=Alow[s0][:,lo]; All=Alow[lo][:,lo]
    lu=spl.splu(All.tocsc())
    W=A00-A0l@lu.solve(A0l.T.toarray())
    W=0.5*(W+W.T)
    return W, xs, (assemble, s0)

def renyi(W, xs, n):
    X=np.linalg.inv(2*W); P=W/2
    A=xs>0
    XA=X[np.ix_(A,A)]; PA=P[np.ix_(A,A)]
    nu=np.sqrt(np.clip(np.linalg.eigvals(XA@PA).real,0.25,None))
    out={}
    for m in n:
        if m==1:
            p=nu+0.5; q=np.clip(nu-0.5,1e-300,None)
            out[m]=float(np.sum(p*np.log(p)-np.where(nu-0.5>1e-14,q*np.log(q),0.0)))
        else:
            out[m]=float(np.sum(np.log((nu+0.5)**m-(nu-0.5)**m))/(m-1))
    return out

hs={
 'bump':  lambda x,y: np.exp(-((x-d)**2+y**2)/w**2),
 'ring':  lambda x,y: np.exp(-(x*x+y*y+d*d)/w**2+2*np.sqrt(x*x+y*y)*d/w**2)*i0e(2*np.sqrt(x*x+y*y)*d/w**2),
 'ring2': lambda x,y: np.exp(-(x*x+y*y+(1.3*d)**2)/w**2+2*np.sqrt(x*x+y*y)*1.3*d/w**2)*i0e(2*np.sqrt(x*x+y*y)*1.3*d/w**2),
 'm0':    lambda x,y: np.exp(-(x*x+y*y)/w**2),
 'm2':    lambda x,y: (x*x-y*y)/w**2*np.exp(-(x*x+y*y)/w**2),
 'm1':    lambda x,y: x/w*np.exp(-(x*x+y*y)/w**2),
}
def dS(N,h,ns=(1,2,3),eps=1e-3):
    Wp,xs,_=build(N,h,eps); Wm,_,_=build(N,h,-eps)
    sp_=renyi(Wp,xs,ns); sm=renyi(Wm,xs,ns)
    return {m:(sp_[m]-sm[m])/(2*eps) for m in ns}

def sweep():
    global kmass,d,w,f0amp
    print('SWEEP (off-default parameters; T1,T2 at N=60 and N=120, n=1,2; ratio of N=60 to N=120 values ~4 for a^2 convergence)')
    for (km,dd,ww,fa) in [(0.5,0.8,0.6,0.0),(2.0,0.8,0.6,0.0),(1.0,0.4,0.4,0.0),(1.0,1.2,0.6,0.0),(1.0,0.8,0.6,0.5),(1.0,0.8,0.6,-0.4)]:
        kmass,d,w,f0amp=km,dd,ww,fa
        hs['bump']=lambda x,y: np.exp(-((x-d)**2+y**2)/w**2)
        hs['ring']=lambda x,y: np.exp(-(x*x+y*y+d*d)/w**2+2*np.sqrt(x*x+y*y)*d/w**2)*i0e(2*np.sqrt(x*x+y*y)*d/w**2)
        hs['m0']=lambda x,y: np.exp(-(x*x+y*y)/w**2)
        hs['m2']=lambda x,y: (x*x-y*y)/w**2*np.exp(-(x*x+y*y)/w**2)
        res=[]
        for N in (60,120):
            r={k:dS(N,hs[k],ns=(1,2)) for k in ('bump','ring','m0','m2')}
            res.append(r)
        for m in (1,2):
            t1=[(r['bump'][m]-r['ring'][m])/abs(r['ring'][m]) for r in res]
            t2=[r['m2'][m]/abs(r['m0'][m]) for r in res]
            print('  k=%.1f d=%.1f w=%.1f f0amp=% .1f n=%d  T1: %.3e -> %.3e (x%.2f)  T2: %.3e -> %.3e (x%.2f)  ring=% .3e'
                  % (km,dd,ww,fa,m,t1[0],t1[1],t1[0]/t1[1],t2[0],t2[1],t2[0]/t2[1],res[1]['ring'][m]))
    kmass,d,w,f0amp=1.0,0.8,0.6,0.0

if __name__=='__main__':
    if sys.argv[1:2]==['sweep']:
        sweep(); sys.exit()
    Ns=[int(v) for v in sys.argv[1:]] or [40,80,120,160]
    # PC1 state construction at the coarsest lattice with a non-constant f
    N=Ns[0]; W,xs,(assemble,s0)=build(N,hs['bump'],0.3)
    # full action matrix: lower assembly mirrored -> compare to full inverse
    # build full A directly (lower=False)
    import types
    Af=None
    # reuse build internals: assemble(False)
    Afull=assemble(False)
    G=spl.splu(Afull.tocsc())
    e=np.zeros((Afull.shape[0],N)); e[s0,np.arange(N)]=1
    G00=(G.solve(e))[s0]
    print('PC1 max|(2W)^-1 - (A^-1)_00| = %.2e' % np.max(np.abs(np.linalg.inv(2*W)-G00)))
    for N in Ns:
        r={k:dS(N,hs[k]) for k in hs}
        print('N=%d a=%.4f' % (N,L/N))
        for m in (1,2,3):
            print('  n=%d dS: m0=% .5e ring=% .5e bump=% .5e ring2=% .5e m2=% .3e m1=% .1e | T1 (bump-ring)/ring=% .3e  T2 m2/m0=% .3e  teeth (ring2-ring)/ring=% .3e'
                  % (m,r['m0'][m],r['ring'][m],r['bump'][m],r['ring2'][m],r['m2'][m],r['m1'][m],
                     (r['bump'][m]-r['ring'][m])/abs(r['ring'][m]), r['m2'][m]/abs(r['m0'][m]),
                     (r['ring2'][m]-r['ring'][m])/abs(r['ring'][m])))
