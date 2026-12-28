import numpy as np, sys
def S(n,N): return 4*np.sin(np.pi*n/N)**2
def setup(N, k12=1.0, k34=1.0):
    n = np.arange(N)
    s = S(n,N)
    L = (k12*(s[:,None,None,None]+s[None,:,None,None]) + k34*(s[None,None,:,None]+s[None,None,None,:]))
    return L
def Dmat(N, lam, k12=1., k34=1., cshift=None):
    L = setup(N,k12,k34)
    invL = np.zeros_like(L); invL[L>0] = 1/L[L>0]
    # Ghat(p) = sum_{y!=0} cos(2 pi p.y/N)/L(y)  (real FFT since even)
    Gh = np.real(np.fft.fftn(invL))
    c = Gh[0,0,0,0] if cshift is None else cshift*Gh[0,0,0,0]
    D = L + 2*lam*(c - Gh)
    return D, L, invL
def hankel_direct(N, D, q):
    nh = (N-1)//2
    Dq = D[:,:,q[0],q[1]]
    inv = np.zeros_like(Dq); inv[Dq!=0] = 1/Dq[Dq!=0]
    if q==(0,0): inv[0,0]=0.0
    # w(r) = sum_{p1,p2} cos(2 pi p1 r/N)/D
    g1 = inv.sum(axis=1)  # sum over p2 -> function of p1
    w = np.real(np.fft.fft(g1))  # sum_p1 g1(p1) e^{-2pi i p1 r/N}
    s = np.arange(1,nh+1)
    H = w[(s[:,None]+s[None,:])%N]
    return H
def minrel(H, meanzero=False):
    if meanzero:
        n=H.shape[0]; P=np.eye(n)-np.ones((n,n))/n
        Q,_=np.linalg.qr(P); Q=Q[:,:n-1]; H=Q.T@H@Q
    ev=np.linalg.eigvalsh(H); return ev.min()/np.abs(ev).max()
def cross_kernel(N, k12=1., k34=1.):
    L = setup(N,k12,k34)
    invL = np.zeros_like(L); invL[L>0]=1/L[L>0]
    # FT over z_perp = (z2,z3,z4)
    Jh = np.real(np.fft.fftn(invL, axes=(1,2,3)))
    nh=(N-1)//2; s=np.arange(1,nh+1)
    worst=1.0
    for a in range(N):
      for b in range(N):
        for c in range(N):
          H = Jh[(s[:,None]+s[None,:])%N, a,b,c]
          ev=np.linalg.eigvalsh(H); r=ev.min()/np.abs(ev).max()
          worst=min(worst,r)
    return worst
if __name__=='__main__':
    for N in [5,7,9,11,13]:
        print('N',N,'crossker worst', cross_kernel(N), cross_kernel(N,1.,0.6))
        for lam in [0.0, 1e-3, 1e-2, 0.1, 1.0]:
            D,_,_ = Dmat(N,lam)
            worst=1; wq=None
            for q3 in range(N):
                for q4 in range(N):
                    H=hankel_direct(N,D,(q3,q4))
                    r=minrel(H, meanzero=(q3==0 and q4==0))
                    if r<worst: worst=r; wq=(q3,q4)
            # teeth: finite c' = 0.5*c
            D2,_,_=Dmat(N,lam,cshift=0.5)
            worst2=1;wq2=None
            for q3 in range(N):
                for q4 in range(N):
                    H=hankel_direct(N,D2,(q3,q4))
                    r=minrel(H, meanzero=(q3==0 and q4==0))
                    if r<worst2: worst2=r; wq2=(q3,q4)
            print(f'  lam={lam:g} direct worst {worst:.3e} at {wq} | c->0.5c worst {worst2:.3e} at {wq2} minD2 {D2[D2>0].min() if (D2>0).any() else 0:.3e} negD2 {(D2<0).sum()}')
        sys.stdout.flush()
