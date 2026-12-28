import sys, itertools; sys.path.insert(0,'.')
import numpy as np, gkclean as g

def six(S):
    Cu,Cv,F,Bs = S.Cu,S.Cv,S.F,S.Bs
    tot=0.0
    for x,B in enumerate(Bs):
        K = B@Cv@B.T
        for ij in itertools.combinations(range(4),2):
            kl = tuple(t for t in range(4) if t not in ij)
            i,j = ij; k,l = kl
            tot += 2.0*(S.CuF[i]@K@S.CuF[j])*S.CuFF[k,l]
    return tot

def three(S):   # one attachment per partition (r1 reading)
    tot=0.0
    for x,B in enumerate(S.Bs):
        K=B@S.Cv@B.T
        for ij in [(0,1),(0,2),(0,3)]:
            kl=tuple(t for t in range(4) if t not in ij); i,j=ij; k,l=kl
            tot += (S.CuF[i]@K@S.CuF[j])*S.CuFF[k,l]
    return tot

for seed,(nu,nv,nx) in [(41,(3,3,2)),(42,(3,3,3)),(51,(4,4,2)),(777,(5,4,3))]:
    S=g.Setup(nu,nv,nx,seed); r=S.run()
    V=r['vself']; OV=S.OV()
    tr = sum(float((S.Cu@(B@S.Cv@B.T)).trace()) for B in S.Bs)
    e1 = abs(r['vself']-tr)/abs(tr)
    e2 = abs(r['disc']-V*OV)/abs(r['disc'])
    c6 = six(S); e3 = abs(r['conn']-c6)/abs(r['conn'])
    c3 = three(S); e4 = abs(r['conn']-c3)/abs(r['conn'])
    print(f"nu={nu} nv={nv} nx={nx} seed={seed}")
    print(f"   <V>G == sum tr(CuKx)      rel {e1:.3e}   (r1 claim was 0: {'WRONG' if abs(tr)>1e-9 else 'ok'})")
    print(f"   disc == <V><O>            rel {e2:.3e}")
    print(f"   conn == SIX-two-subset    rel {e3:.3e}")
    print(f"   conn == THREE-partition   rel {e4:.3e}   {'(fails -> six is right)' if e4>1e-6 else ''}")
    print(f"   conn/tot = {r['conn']/r['tot']:.4f}  disc share {r['disc']/r['tot']:.4f}")
