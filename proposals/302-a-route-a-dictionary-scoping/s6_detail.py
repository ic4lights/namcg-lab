"""S6 detail: Lorentzian kinetic tensor of the rank-4 A_{4,12} point, time label on E_2 (or E_3)."""
import sympy as sp
l=sp.symbols('ell',positive=True); x=sp.symbols('x0:4',real=True)
cst={}
def setc(k,m,n,v): cst[(k,m,n)]=v; cst[(m,k,n)]=-v
setc(0,2,2,1); setc(0,3,3,1); setc(1,2,3,1); setc(1,3,2,-1)
Th=sp.zeros(4,4)
for (k,m,n),v in cst.items(): Th[k,m]+=l*v*x[n]
r2=x[2]**2+x[3]**2
for tl in (2,3):
    eta=sp.eye(4); eta[tl,tl]=-1
    K=sp.simplify(Th.T*eta*Th)
    print("time label",tl,"K/(l^2) =",sp.simplify(K/l**2))
    print("  det K =",sp.factor(K.det()), " K[0,0] =",sp.simplify(K[0,0]), " K[tl,tl] =",sp.simplify(K[tl,tl]))
    # is E_0 (label 0) K-timelike everywhere? K[0,0] sign
