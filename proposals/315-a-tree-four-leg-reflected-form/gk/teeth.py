import sys, itertools; sys.path.insert(0,'.')
import numpy as np, gkclean as g

def six(S):
    tot=0.0
    for B in S.Bs:
        K=B@S.Cv@B.T
        for ij in itertools.combinations(range(4),2):
            kl=[t for t in range(4) if t not in ij]
            tot += 2.0*(S.CuF[ij[0]]@K@S.CuF[ij[1]])*S.CuFF[kl[0],kl[1]]
    return tot

print("=== TEETH 1: Cuv != 0 must break the identities ===")
for sc in [0.0, 0.05, 0.3]:
    S=g.Setup(3,3,2,41,Cuv_scale=sc); r=S.run()
    tr=sum(float((S.Cu@(B@S.Cv@B.T)).trace()) for B in S.Bs)
    print(f"  Cuv_scale={sc}: <V>G vs tr formula rel {abs(r['vself']-tr)/max(abs(tr),1e-300):.3e} | "
          f"disc vs <V><O> rel {abs(r['disc']-r['vself']*S.OV())/max(abs(r['disc']),1e-300):.3e} | "
          f"conn vs six rel {abs(r['conn']-six(S))/max(abs(r['conn']),1e-300):.3e}")

print("=== TEETH 2: the three self-pairings of the four vertex legs ===")
S=g.Setup(3,3,2,41)
U={0:0,2:2}; V={1:1,3:3}
sp=[(0,1),(2,3),(0,3),(1,2),(0,2),(1,3)]
for a in sp:
    b=tuple(t for t in range(4) if t not in a)
    kind=lambda p: ('u' if p in U else 'v')
    desc=f"{kind(a[0])}{a[0]}-{kind(a[1])}{a[1]}  |  {kind(b[0])}{b[0]}-{kind(b[1])}{b[1]}"
    has_uv = (kind(a[0])!=kind(a[1])) or (kind(b[0])!=kind(b[1]))
    val = float((S.Cu if (a[0] in U and a[1] in U) else (S.Cv if (a[0] in V and a[1] in V) else S.Cuv)).trace()) if not has_uv else float('nan')
    print(f"  pairing {desc}:  {'VANISHES (u-v pair, Cuv=0)' if has_uv else f'survives, value {val:.6f}'}")

print("=== TEETH 3: linearity in Cv and degree in the legs (u channel) ===")
S=g.Setup(3,3,2,41)
base=six(S)
S.Cv=S.Cv*3.0
print(f"  Cv -> 3*Cv :  six/six_orig = {six(S)/base:.6f}   (expect 3)")
S.Cv=S.Cv/3.0
F0=S.F[0].copy(); S.F[0]=S.F[0]*2.0
# only legs 1,3 doubled -> degree 2 in those
print(f"  f_1 -> 2 f_1 (legs 1,3 only in six? recompute) : ratio {six(S)/base:.6f}")
S.F[0]=F0

print("=== TEETH 4: off-default shapes, more seeds ===")
for seed,(nu,nv,nx) in [(101,(3,3,2)),(202,(3,3,2)),(303,(4,3,2)),(404,(3,4,2)),(505,(6,2,3)),(606,(2,6,3))]:
    S=g.Setup(nu,nv,nx,seed); r=S.run()
    tr=sum(float((S.Cu@(B@S.Cv@B.T)).trace()) for B in S.Bs)
    print(f"  nu={nu} nv={nv} nx={nx} s={seed}: V rel {abs(r['vself']-tr)/abs(tr):.2e} | "
          f"disc rel {abs(r['disc']-r['vself']*S.OV())/abs(r['disc']):.2e} | "
          f"conn rel {abs(r['conn']-six(S))/abs(r['conn']):.2e}")
