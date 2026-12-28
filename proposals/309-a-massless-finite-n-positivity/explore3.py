import numpy as np
def S(n,N): return 4*np.sin(np.pi*n/N)**2
for N in [9,11,13,15,17,19]:
  for (k12,k34) in [(1,1),(1,0.4)]:
    s=S(np.arange(N),N)
    L=k12*(s[:,None,None,None]+s[None,:,None,None])+k34*(s[None,None,:,None]+s[None,None,None,:])
    J=np.zeros_like(L); J[L>0]=1/L[L>0]
    Jh=np.real(np.fft.fftn(J,axes=(1,2,3)))
    nh=(N-1)//2; ss=np.arange(1,nh+1)
    worst0=None; worstnz=1; at=None; neg=[]
    for a in range(N):
      for b in range(N):
        for c in range(N):
          H=Jh[(ss[:,None]+ss[None,:])%N,a,b,c]
          ev=np.linalg.eigvalsh(H); r=ev.min()/np.abs(ev).max()
          if (a,b,c)==(0,0,0): worst0=r
          else:
            if r<worstnz: worstnz,at=r,(a,b,c)
            if r< -1e-12: neg.append((a,b,c))
    print(N,(k12,k34),'cross p_perp=0:',f'{worst0:.3e}','worst p_perp!=0:',f'{worstnz:.3e}',at,'#neg',len(neg), neg[:6])
