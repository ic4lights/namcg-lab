import sys; sys.path.insert(0,'.')
import numpy as np, gkclean as g

for seed,(nu,nv,nx) in [(41,(3,3,2)),(42,(3,3,3)),(51,(4,4,2)),(777,(5,4,3))]:
    S=g.Setup(nu,nv,nx,seed,mixed=True); r=S.run()
    Cu,Cv,Bs,F,G = S.Cu,S.Cv,S.Bs,S.F,S.G
    CuF,CvF = S.CuF,S.CvF
    tot=0.0
    for B in Bs:
        K=B@Cv@B.T
        P11=CuF[0]@B@(Cv@G[0]); P22=CuF[1]@B@(Cv@G[1])
        P12=CuF[0]@B@(Cv@G[1]); P21=CuF[1]@B@(Cv@G[0])
        t3=S.CuFF[0,1]*(CvF[0]@B.T@Cu@B@CvF[1])
        t4=S.CvGG[0,1]*(CuF[0]@K@CuF[1])
        tot+=2.0*(P11*P22+P12*P21+t3+t4)
    V=r['vself']; OV=S.OV()
    tr=sum(float((Cu@(B@Cv@B.T)).trace()) for B in Bs)
    print(f"nu={nu} nv={nv} nx={nx} seed={seed}  mixed u-u-v-v")
    print(f"   <V>G == sum tr(CuKx)       rel {abs(V-tr)/abs(tr):.3e}")
    print(f"   disc == <V><O>             rel {abs(r['disc']-V*OV)/abs(r['disc']):.3e}")
    print(f"   conn == 4-term display     rel {abs(r['conn']-tot)/abs(r['conn']):.3e}")
    print(f"   <O>_G == Cu(f1,f2)Cv(g1,g2) rel {abs(OV-S.CuFF[0,1]*S.CvGG[0,1]):.3e}")
    print(f"   conn share {r['conn']/r['tot']:.4f}   disc share {r['disc']/r['tot']:.4f}")
