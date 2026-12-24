import numpy as np, sys
sys.dont_write_bytecode = True
from onshell2 import onshell
from scalars import invariants
R4=range(4)
rows=[];tg=[];tg2=[]
for seed in range(40):
    g,_ = onshell(seed+500, exact=False, D=2, impose=False, s2=0.3, s3=0.3)
    I = invariants(g)
    J=[g.J[l].c[0] for l in R4]; dJ=[[g.J[l].d(m).c[0] for l in R4] for m in R4]
    G=I['G'];Gi=I['Gi'];V=I['V'];T=I['T']
    w=[[g.w[m][n].c[0] for n in R4] for m in R4]
    divJ=sum(dJ[l][l] for l in R4)
    VJ=sum(V[l]*J[l] for l in R4)
    JJ=sum(G[m][n]*J[m]*J[n] for m in R4 for n in R4)
    # covariant divergence of J: d_l J^l + Gamma^m_{m l} J^l ; Gamma^m_{ml} = d_l ln sqrt G = 2 V_l (sqrt G = rho^2)
    TJ=sum(T[m][m2][l]*Gi[m][m2]*J[l] for m in R4 for m2 in R4 for l in R4)
    feats=[divJ,VJ,JJ,TJ]
    rows.append(feats); tg.append(I['box']-I['V2']-I['Y']); tg2.append(I['W2']-I['X']/8+I['Y']/4)
A=np.array(rows);b=np.array(tg)
c,res,*_=np.linalg.lstsq(A,b,rcond=None)
print('box-V2-Y fit coeffs',np.round(c,10),'maxres',np.abs(A@c-b).max(),'max|target|',np.abs(b).max())
b2=np.array(tg2);c2,*_=np.linalg.lstsq(A,b2,rcond=None)
print('W2 fit coeffs',np.round(c2,10),'maxres',np.abs(A@c2-b2).max(),'max|target|',np.abs(b2).max())
