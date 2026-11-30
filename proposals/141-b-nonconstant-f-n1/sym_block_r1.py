"""Item 141 r1, symbolic checks (sympy). Run: python proposals/141-b-nonconstant-f-n1/sym_block_r1.py
S1 block bivector Poisson condition; S2 operator, symmetry on L^2(rho), principal symbol G, sqrt G = rho^2;
S3 rotation invariance of scalar operator and of the {Theta^12,.} coupling for f=f(r^2) (teeth: f not radial);
S4 Lorentzian section: boost Killing field of G and invariance of rho for f=f(x1^2-t^2) (teeth: f=1+x1)."""
import sympy as sp
x1,x2,x3,x4,t = sp.symbols('x1 x2 x3 x4 t', real=True)
X=[x1,x2,x3,x4]
ok=True
def report(name,cond):
    global ok
    print(('PASS ' if cond else 'FAIL ')+name); ok = ok and cond

# S1: Jacobi identity for Theta = a dx1^dx2 + b dx3^dx4 (as bivector components)
a=sp.Function('a')(*X); b=sp.Function('b')(*X)
Th=sp.zeros(4,4); Th[0,1]=a; Th[1,0]=-a; Th[2,3]=b; Th[3,2]=-b
def jac(i,j,k):
    return sp.simplify(sum(Th[i,l]*sp.diff(Th[j,k],X[l])+Th[j,l]*sp.diff(Th[k,i],X[l])+Th[k,l]*sp.diff(Th[i,j],X[l]) for l in range(4)))
J=[jac(i,j,k) for i in range(4) for j in range(4) for k in range(4)]
J=[e for e in J if e!=0]
print('S1 Jacobi components (nonzero):', sorted(set(map(str,J))))
# expected: proportional to a*d3 b, a*d4 b, b*d1 a... check substitution kills all
sub={a:sp.Function('A')(x1,x2), b:sp.Function('B')(x3,x4)}
report('S1 block class a(x1,x2), b(x3,x4) is Poisson', all(sp.simplify(e.subs(sub).doit())==0 for e in J))
a_bad=sp.Function('A')(x1,x2,x3); 
Jbad=[sp.simplify(e.subs({a:a_bad,b:sp.Function('B')(x3,x4)}).doit()) for e in J]
report('S1 teeth: a depending on x3 violates Jacobi', any(e!=0 for e in Jbad))

# S2: Theta^12 = 1/f(x1,x2), Theta^34 = 1/b(x3,x4); Box phi = -sum_a {x^a,{x^a,phi}}
f=sp.Function('f')(x1,x2); bb=sp.Function('b')(x3,x4)
T=sp.zeros(4,4); T[0,1]=1/f; T[1,0]=-1/f; T[2,3]=1/bb; T[3,2]=-1/bb
def pb(F,G): return sum(T[i,j]*sp.diff(F,X[i])*sp.diff(G,X[j]) for i in range(4) for j in range(4))
phi=sp.Function('phi')(*X); psi=sp.Function('psi')(*X)
Box=lambda u: -sum(pb(X[k],pb(X[k],u)) for k in range(4))
rho=f*bb
# symmetry: rho*psi*Box(phi) - rho*phi*Box(psi) must be a total divergence: check via Euler operator
dens=sp.expand(rho*(psi*Box(phi)-phi*Box(psi)))
from sympy.calculus.euler import euler_equations
# total divergence test: Euler-Lagrange derivative wrt psi of the density vanishes identically iff divergence (for the antisym combo use explicit form)
form = -sp.expand(rho*psi*Box(phi))
quad = bb/f*(sp.diff(psi,x1)*sp.diff(phi,x1)+sp.diff(psi,x2)*sp.diff(phi,x2)) + f/bb*(sp.diff(psi,x3)*sp.diff(phi,x3)+sp.diff(psi,x4)*sp.diff(phi,x4))
# rho psi Box phi = +quad + divergence (Box is a positive operator); check by Euler operator wrt psi
diff_ = sp.expand(rho*psi*Box(phi) - quad)
EL = euler_equations(diff_, [psi], X)[0].lhs
report('S2 rho*psi*Box(phi) = +[b/f |grad_perp|^2 + f/b |grad_par|^2](psi,phi) + divergence', sp.simplify(EL)==0)
# principal symbol: coefficient of second derivatives of phi in Box(phi)
k=sp.symbols('k1:5')
Bp=sp.expand(Box(phi))
sym=sum(-Bp.coeff(sp.Derivative(phi,X[i],2))*k[i]**2 for i in range(4))
report('S2 principal symbol = f^-2 k_perp^2 + b^-2 k_par^2 (G = f^2 d_perp + b^2 d_par)', sp.simplify(sym-((k[0]**2+k[1]**2)/f**2+(k[2]**2+k[3]**2)/bb**2))==0)
fp,bp=sp.symbols('fp bp',positive=True)
report('S2 sqrt det G = rho^2 (f,b>0)', sp.simplify(sp.sqrt(fp**4*bp**4)-(fp*bp)**2)==0)
EL_bad=euler_equations(sp.expand(rho*psi*Box(phi)+quad),[psi],X)[0].lhs
report('S2 teeth: opposite sign is not a divergence', sp.simplify(EL_bad)!=0)

# S3: rotation invariance for f = F(x1^2+x2^2)
F=sp.Function('F'); fr=F(x1**2+x2**2)
L=lambda u: x1*sp.diff(u,x2)-x2*sp.diff(u,x1)
def pb_f(fv,Fu,Gu):
    return (sp.diff(Fu,x1)*sp.diff(Gu,x2)-sp.diff(Fu,x2)*sp.diff(Gu,x1))/fv + (sp.diff(Fu,x3)*sp.diff(Gu,x4)-sp.diff(Fu,x4)*sp.diff(Gu,x3))/bb
def Boxf(fv,u): return -sum(pb_f(fv,X[k],pb_f(fv,X[k],u)) for k in range(4))
comm=sp.simplify(sp.expand(L(Boxf(fr,phi))-Boxf(fr,L(phi))))
report('S3 [L_theta, Box_f] = 0 for f=F(r^2)', comm==0)
coup=lambda fv,u: pb_f(fv,1/fv,u)
report('S3 [L_theta, {Theta^12,.}] = 0 for f=F(r^2)', sp.simplify(sp.expand(L(coup(fr,phi))-coup(fr,L(phi))))==0)
fbad=1+x1
report('S3 teeth: [L_theta, Box_f] != 0 for f=1+x1', sp.simplify(sp.expand(L(Boxf(fbad,phi))-Boxf(fbad,L(phi))))!=0)

# S4: Lorentzian section x2 -> i t: G_L = F(x1^2-t^2)^2(-dt^2+dx1^2) + b^2 dpar; xi = x1 d_t + t d_x1
coords=[t,x1,x3,x4]
def lie_metric(g,xi):
    n=4; Lg=sp.zeros(n,n)
    for m in range(n):
        for nu in range(n):
            Lg[m,nu]=sum(xi[l]*sp.diff(g[m,nu],coords[l]) + g[l,nu]*sp.diff(xi[l],coords[m]) + g[m,l]*sp.diff(xi[l],coords[nu]) for l in range(n))
    return sp.simplify(Lg)
xi=[x1,t,0,0]
fL=F(x1**2-t**2)
gL=sp.diag(-fL**2,fL**2,bb**2,bb**2)
report('S4 boost is Killing for G_L with f=F(x1^2-t^2)', lie_metric(gL,xi)==sp.zeros(4,4))
rhoL=fL*bb
report('S4 boost preserves rho=f b', sp.simplify(sum(xi[l]*sp.diff(rhoL,coords[l]) for l in range(4)))==0)
fLb=1+x1
gLb=sp.diag(-fLb**2,fLb**2,bb**2,bb**2)
report('S4 teeth: boost not Killing for f=1+x1', lie_metric(gLb,xi)!=sp.zeros(4,4))
# S4b: Euclidean continuation consistency: F(x1^2+x2^2) at x2 = i t equals F(x1^2-t^2)
report('S4b r^2 -> x1^2 - t^2 under x2 = i t', sp.expand((x1**2+x2**2).subs(x2,sp.I*t))==x1**2-t**2)
# S4c: Sigma area in G is independent of f: induced metric on x1=x2=0 is b^2 d_par
report('S4c induced metric on Sigma = b^2 delta (f-independent)', sp.diag(bb**2,bb**2)==gL[2:,2:])
print('ALL SYMBOLIC CHECKS PASS' if ok else 'SOME CHECK FAILED')
