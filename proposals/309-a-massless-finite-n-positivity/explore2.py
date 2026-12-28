import numpy as np, sys
def S(n,N): return 4*np.sin(np.pi*n/N)**2
def lam4(N,k12,k34):
    s=S(np.arange(N),N)
    return k12*(s[:,None,None,None]+s[None,:,None,None])+k34*(s[None,None,:,None]+s[None,None,None,:])
def Dfrom(N,lam,J,k12,k34):
    L=lam4(N,k12,k34)
    Gh=np.real(np.fft.fftn(J))
    return L+2*lam*(Gh[0,0,0,0]-Gh)
def perp2_worst(N,D):
    nh=(N-1)//2; s=np.arange(1,nh+1); worst=1; at=None
    F=np.zeros_like(D); F[D!=0]=1/D[D!=0]; F[0,0,0,0]=0
    f=np.real(np.fft.fft(F,axis=0))  # over p1 -> r
    for a in range(N):
      for b in range(N):
        for c in range(N):
          H=f[(s[:,None]+s[None,:])%N,a,b,c]
          if a==0 and b==0 and c==0:
              P=np.eye(nh)-1/nh; Q,_=np.linalg.qr(P); Q=Q[:,:nh-1]; H=Q.T@H@Q
          ev=np.linalg.eigvalsh(H); r=ev.min()/np.abs(ev).max()
          if r<worst: worst,at=r,(a,b,c)
    return worst,at
def timezero_worst(N,D):
    nh=(N-1)//2; s=np.arange(1,nh+1); worst=1; at=None
    F=np.zeros_like(D); F[D!=0]=1/D[D!=0]; F[0,0,0,0]=0
    f=np.real(np.fft.fft(F.sum(axis=1),axis=0))
    for b in range(N):
      for c in range(N):
        H=f[(s[:,None]+s[None,:])%N,b,c]
        if b==0 and c==0:
            P=np.eye(nh)-1/nh; Q,_=np.linalg.qr(P); Q=Q[:,:nh-1]; H=Q.T@H@Q
        ev=np.linalg.eigvalsh(H); r=ev.min()/np.abs(ev).max()
        if r<worst: worst,at=r,(b,c)
    return worst,at
if __name__=='__main__':
    for N in [7,9,11,13]:
        for (k12,k34) in [(1,1),(1,0.5)]:
            L=lam4(N,k12,k34); J=np.zeros_like(L); J[L>0]=1/L[L>0]
            # Gaussian-shaped alternative J (same M>=0, not 1/Lam)
            n=np.arange(N); d=np.minimum(n,N-n).astype(float)
            r2=(d[:,None,None,None]**2+d[None,:,None,None]**2+d[None,None,:,None]**2+d[None,None,None,:]**2)
            Jg=np.exp(-r2/2.0); Jg[0,0,0,0]=0
            for lam in [0.01,0.3,3.0]:
                D=Dfrom(N,lam,J,k12,k34)
                Dg=Dfrom(N,lam*10,Jg,k12,k34)
                print(N,(k12,k34),lam,'1/Lam: perp',perp2_worst(N,D),'tz',timezero_worst(N,D),
                      '| gaussJ: minD',Dg[Dg>0].min(),'perp',perp2_worst(N,Dg),'tz',timezero_worst(N,Dg))
                sys.stdout.flush()
