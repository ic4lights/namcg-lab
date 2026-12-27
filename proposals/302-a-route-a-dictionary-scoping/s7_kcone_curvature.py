"""S7: rank-4 A_{4,12} point. (a) Euclidean contraction: rho*K = identity exactly (rho = 1/Pf Theta).
(b) Lorentzian contraction, time label on E_2: metric G = (rho K)^{-1}; compute its Riemann tensor."""
import sympy as sp
l=sp.symbols('ell',positive=True); x=sp.symbols('x0:4',real=True)
cst={}
def setc(k,m,n,v): cst[(k,m,n)]=v; cst[(m,k,n)]=-v
setc(0,2,2,1); setc(0,3,3,1); setc(1,2,3,1); setc(1,3,2,-1)
Th=sp.zeros(4,4)
for (k,m,n),v in cst.items(): Th[k,m]+=l*v*x[n]
rho=1/(l**2*(x[2]**2+x[3]**2))
print("PASS" if sp.simplify(rho*Th.T*Th-sp.eye(4))==sp.zeros(4,4) else "FAIL", "(a) Euclidean rho*K = 1")
eta=sp.eye(4); eta[2,2]=-1
G=sp.simplify((rho*Th.T*eta*Th).inv())
print("G =",G)
n=4
Gi=sp.simplify(G.inv())
Gam=[[[sp.simplify(sum(Gi[a,d]*(sp.diff(G[d,b],x[c])+sp.diff(G[d,c],x[b])-sp.diff(G[b,c],x[d])) for d in range(n))/2) for c in range(n)] for b in range(n)] for a in range(n)]
def Riem(a,b,c,d):
    return sp.simplify(sp.diff(Gam[a][b][d],x[c])-sp.diff(Gam[a][b][c],x[d])+sum(Gam[a][c][e]*Gam[e][b][d]-Gam[a][d][e]*Gam[e][b][c] for e in range(n)))
nz=[(a,b,c,d,Riem(a,b,c,d)) for a in range(n) for b in range(n) for c in range(n) for d in range(c+1,n)]
nz=[t for t in nz if t[4]!=0]
print("nonzero Riemann components:",len(nz))
for t in nz[:6]: print("  R^%d_%d%d%d ="%t[:4], t[4])
Ric=sp.simplify(sp.Matrix(n,n,lambda b,d: sum(Riem(a,b,a,d) for a in range(n))))
print("Ricci =",Ric)
print("scalar =",sp.simplify(sum(Gi[b,d]*Ric[b,d] for b in range(n) for d in range(n))))
