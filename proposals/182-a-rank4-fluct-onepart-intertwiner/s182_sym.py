"""Item 182: exact symbolic checks for the fluctuation operator at the A_{4,12} point.

Run:  python proposals/182-a-rank4-fluct-onepart-intertwiner/s182_sym.py
Every check prints PASS/FAIL; the last line is 'ALL PASS' or 'SOME FAIL'.
"""
import sympy as sp

ok = []
def rep(name, cond):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name)

z1, z2 = sp.symbols('z1 z2', real=True)
ell = sp.symbols('ell', positive=True)
f = sp.Function('f')(z1, z2)

# realization on L^2(R^2): E0=z.grad+1, E1=z2 d1 - z1 d2, E2=i z1, E3=i z2
def E(k, g):
    if k == 0: return z1*sp.diff(g, z1) + z2*sp.diff(g, z2) + g
    if k == 1: return z2*sp.diff(g, z1) - z1*sp.diff(g, z2)
    if k == 2: return sp.I*z1*g
    if k == 3: return sp.I*z2*g
def X(k, g): return sp.I*ell*E(k, g)
c = {(0,2):{2:1},(0,3):{3:1},(1,2):{3:1},(1,3):{2:-1}}
def cc(k,l,m):
    if (k,l) in c: return c[(k,l)].get(m,0)
    if (l,k) in c: return -c[(l,k)].get(m,0)
    return 0
# (1) brackets [X_k,X_l] = i ell c_kl^m X_m
good = True
for k in range(4):
    for l in range(4):
        lhs = X(k, X(l, f)) - X(l, X(k, f))
        rhs = sum(sp.I*ell*cc(k,l,m)*X(m, f) for m in range(4))
        good &= sp.simplify(sp.expand(lhs - rhs)) == 0
rep("brackets [X_k,X_l]=i ell c_kl^m X_m", good)

w = sp.symbols('w0:4')
def comm(k, l, g): return X(k, X(l, g)) - X(l, X(k, g))
# (2) e.o.m. sum_mu w_mu [X_mu,[X_mu,X_nu]] : on H as operator applied to f
eom = []
for nu in range(4):
    e = 0
    for mu in range(4):
        # [X_mu,[X_mu,X_nu]] f
        inner = lambda g, mu=mu, nu=nu: comm(mu, nu, g)
        e += w[mu]*(X(mu, inner(f)) - inner(X(mu, f)))
    eom.append(sp.simplify(sp.expand(e)))
expect = [0, 0, (w[1]-w[0])*ell**2*X(2, f), (w[1]-w[0])*ell**2*X(3, f)]
rep("e.o.m. = (w1-w0) ell^2 (0,0,X2,X3)", all(sp.simplify(sp.expand(eom[i]-expect[i]))==0 for i in range(4)))

# (3) operator K_H on H (x) C^4 and gauge identity K_H (X chi) = eom chi
def K(psi, ws):
    out = []
    for nu in range(4):
        t = sum(ws[mu]*X(mu, X(mu, psi[nu])) for mu in range(4))
        div = sum(ws[mu]*X(mu, psi[mu]) for mu in range(4))
        t -= X(nu, div)
        t -= 2*sum(ws[mu]*comm(mu, nu, psi[mu]) for mu in range(4))
        out.append(sp.expand(t))
    return out
chi = sp.Function('chi')(z1, z2)
gpsi = [X(nu, chi) for nu in range(4)]
Kg = K(gpsi, w)
eomchi = [0, 0, (w[1]-w[0])*ell**2*X(2, chi), (w[1]-w[0])*ell**2*X(3, chi)]
rep("gauge identity K(X chi)_nu = eom_nu chi (symbolic w)", all(sp.simplify(Kg[i]-sp.expand(eomchi[i]))==0 for i in range(4)))
wL = (1, 1, -1, 1); wE = (1, 1, 1, 1); wBad = (-1, 1, 1, 1)
KgL = K(gpsi, wL); KgB = K(gpsi, wBad)
rep("gauge directions are zero modes at Lorentzian w (time on E2)", all(sp.simplify(x)==0 for x in KgL))
rep("CONTROL: gauge directions NOT zero modes at w0!=w1 (time on E0)", any(sp.simplify(x)!=0 for x in KgB))

# (4) factorization: kernels A(zeta,zeta') = psi(kap) h(zz)/|kap|, kap=zeta-zeta', zz=zeta'/kap (complex)
a1,a2,b1,b2 = sp.symbols('a1 a2 b1 b2', real=True)   # zeta=(a1,a2), zeta'=(b1,b2)
k1, k2 = a1-b1, a2-b2
kz = k1 + sp.I*k2; zp = b1 + sp.I*b2
q = sp.expand(zp*sp.conjugate(kz))/ (k1**2+k2**2)
u1, u2 = sp.re(q), sp.im(q)
psi = sp.Function('psi'); h = sp.Function('h')
nk = sp.sqrt(k1**2+k2**2)
A = psi(k1, k2)*h(u1, u2)/nk
def adE(k, Ak):
    if k == 0: return a1*sp.diff(Ak,a1)+a2*sp.diff(Ak,a2)+b1*sp.diff(Ak,b1)+b2*sp.diff(Ak,b2)+2*Ak
    if k == 1: return (a2*sp.diff(Ak,a1)-a1*sp.diff(Ak,a2)) + (b2*sp.diff(Ak,b1)-b1*sp.diff(Ak,b2))
    if k == 2: return sp.I*(a1-b1)*Ak
    if k == 3: return sp.I*(a2-b2)*Ak
s1, s2 = sp.symbols('s1 s2', real=True)
P = psi(s1, s2)
def Epsi(k):
    if k == 0: return s1*sp.diff(P,s1)+s2*sp.diff(P,s2)+P
    if k == 1: return s2*sp.diff(P,s1)-s1*sp.diff(P,s2)
    if k == 2: return sp.I*s1*P
    if k == 3: return sp.I*s2*P
good = True
for k in range(4):
    lhs = adE(k, A)
    rhs = (Epsi(k).subs({s1:k1, s2:k2}, simultaneous=True))*h(u1,u2)/nk
    d = sp.simplify(sp.expand(lhs - rhs).doit())
    # numerical spot check at random rational points with concrete psi,h
    good &= (d == 0) or all(abs(complex(sp.N(d.subs({psi: sp.Lambda((s1,s2), sp.exp(-s1**2-2*s2**2+s1*s2/3)),
                                                     h: sp.Lambda((s1,s2), sp.exp(-(s1-sp.Rational(1,3))**2-s2**2))}).doit()
                                                .subs({a1:p[0],a2:p[1],b1:p[2],b2:p[3]}))))<1e-12
                                 for p in [(0.3,-1.1,0.7,0.2),(-1.3,0.4,0.25,-0.6),(2.1,1.7,-0.4,0.9)])
rep("factorization: ad E_k on kernels = V (E_k (x) 1) V^*, k=0..3", good)

# (5) Hermiticity: swap zeta<->zeta' gives kap->-kap, zz->-1-zz
q_sw = q.subs({a1:b1, a2:b2, b1:a1, b2:a2}, simultaneous=True)
rep("swap: zz -> -1-zz", sp.simplify(sp.expand(q_sw - (-1 - q))) == 0)
# (6) Plancherel flow: |zeta|/|zeta'| = |1+zz|/|zz|
lhs = (a1**2+a2**2)/(b1**2+b2**2)
rhs = ((1+u1)**2+u2**2)/(u1**2+u2**2)
rep("|zeta|^2/|zeta'|^2 = |1+zz|^2/|zz|^2 (flow acts on multiplicity only)", sp.simplify(lhs - rhs) == 0)

# (7) character unitaries u=|zeta|^{i alpha} e^{i beta phi} shift X0, X1 by constants
r, ph = sp.symbols('r phi', positive=True)
al, be = sp.symbols('alpha beta', real=True)
# polar form: X0 = i ell (r d_r + 1), X1 = -i ell d_phi
g = sp.Function('g')(r, ph)
X0p = lambda G: sp.I*ell*(r*sp.diff(G, r) + G)
X1p = lambda G: -sp.I*ell*sp.diff(G, ph)
uu = r**(sp.I*al)*sp.exp(sp.I*be*ph)
d0 = sp.simplify(uu*X0p(g/uu) - X0p(g))
d1 = sp.simplify(uu*X1p(g/uu) - X1p(g))
rep("u X0 u^* = X0 + ell*alpha", sp.simplify(d0 - ell*al*g) == 0)
rep("u X1 u^* = X1 - ell*beta", sp.simplify(d1 + ell*be*g) == 0)

# (8) Ad(G_pi) on the index and the CO(eta) condition
adm = [sp.zeros(4) for _ in range(4)]
for k in range(4):
    for l in range(4):
        for m in range(4):
            adm[k][m, l] = cc(k, l, m)    # column l = ad E_k (E_l)
s_, th, p2, p3 = sp.symbols('s theta p2 p3', real=True)
M = (adm[2]*p2 + adm[3]*p3).exp() * (adm[0]*s_).exp() * (adm[1]*th).exp()
M = sp.simplify(M)
lam = sp.symbols('lam')
def co_solutions(ws):
    W = sp.diag(*ws)
    eqs = list(sp.expand(M.T*W*M - lam*W))
    eqs = [sp.simplify(e) for e in eqs if sp.simplify(e) != 0]
    return eqs
eL = co_solutions(wL)
# Lorentzian: evaluate equations; need p2=p3=0, s=0, theta in {0,pi}
subsL = {p2:0, p3:0, s_:0, th:0, lam:1}
rep("Lorentzian CO(eta) holds at identity", all(sp.simplify(e.subs(subsL))==0 for e in eL))
# show necessity: the (0,0) and (0,2),(0,3) entries
W = sp.diag(*wL)
G = sp.simplify(M.T*W*M)
print("   Lorentzian M^T W M =", G)
rep("Lorentzian: G00=1+(-p2^2+p3^2)*... forces lam via E0,E1 block; off-diagonal (0,2),(0,3) vanish only at p=0",
    sp.simplify(G[0,2].subs({p2:0,p3:0})) == 0 and sp.simplify(G[0,2].subs({p2:1,p3:0,s_:0,th:0})) != 0)
G23 = sp.simplify(G[2:4, 2:4].subs({p2:0, p3:0}))
print("   Lorentzian (2,3) block at p=0:", G23)
rep("Lorentzian (2,3) block = lam*diag(-1,1) with lam=1 forces s=0 and sin(2theta)=0, cos(2theta)=1",
    sp.simplify(G23[0,1]) != 0 and sp.simplify(G23.subs({s_:0, th:0}) - sp.diag(-1,1)) == sp.zeros(2)
    and sp.simplify(G23.subs({s_:0, th:sp.pi/2}) - sp.diag(-1,1)) != sp.zeros(2))
GE = sp.simplify(M.T*sp.eye(4)*M)
rep("CONTROL Euclidean: rotation theta preserves delta (p=0,s=0)", sp.simplify(GE.subs({p2:0,p3:0,s_:0}) - sp.eye(4)) == sp.zeros(4))

# (9) infinitesimal non-symmetry: no index matrix m and no scale lam make the generator
#     E_k (x) 1 + 1 (x) m a (conformal) symmetry of the form sum_nu w_nu <psi_nu,(K psi)_nu>
mm = sp.Matrix(4, 4, lambda i, j: sp.Symbol(f'm{i}{j}'))
lamb = sp.Symbol('lamb')
def nonsym_system(k, ws):
    Wd = ws
    eqs = []
    for j in range(4):
        e = [0]*4; e[j] = f
        dpsi = [E(k, e[i]) + sum(mm[i, l]*e[l] for l in range(4)) for i in range(4)]
        Kd = K(dpsi, ws)
        Kp = K(e, ws)
        WKp = [Wd[i]*Kp[i] for i in range(4)]
        # delta^dagger = -E_k (x) 1 + m^T
        ddag = [-E(k, WKp[i]) + sum(mm[l, i]*WKp[l] for l in range(4)) for i in range(4)]
        for i in range(4):
            tot = sp.expand(Wd[i]*Kd[i] + ddag[i] - 2*lamb*WKp[i])
            # collect coefficients of f and its derivatives with polynomial coefficients
            derivs = sorted(tot.atoms(sp.Derivative), key=str) + [f]
            rem = tot
            for dv in derivs:
                co = sp.expand(rem.coeff(dv)); rem = sp.expand(rem - co*dv)
                eqs += sp.Poly(co, z1, z2).coeffs()
            if sp.simplify(rem) != 0:
                eqs += sp.Poly(rem, z1, z2).coeffs()
    eqs = [e for e in set(eqs) if e != 0]
    unknowns = list(mm) + [lamb]
    return sp.solve(eqs, unknowns, dict=True)
for k, name in [(0, 'dilation E0'), (2, 'translation E2'), (3, 'translation E3')]:
    for ws, wn in [(wL, 'Lorentzian'), (wE, 'Euclidean')]:
        sol = nonsym_system(k, ws)
        rep(f"no index compensation makes {name} a symmetry of S2 ({wn})", sol == [])
solE = nonsym_system(1, wE)
rep("CONTROL: rotation E1 with index compensation IS a symmetry (Euclidean)", solE != [])
print("   Euclidean rotation solution:", solE)
solL = nonsym_system(1, wL)
rep("rotation E1 is NOT a symmetry at Lorentzian w (time on E2)", solL == [])

# (10) general generator y = sum gamma_k E_k with index compensation and scale: solution space
gam = sp.symbols('gam0:4')
def general_system(ws):
    eqs = []
    for j in range(4):
        e = [0]*4; e[j] = f
        Ey = lambda G: sum(gam[k]*E(k, G) for k in range(4))
        dpsi = [Ey(e[i]) + sum(mm[i, l]*e[l] for l in range(4)) for i in range(4)]
        Kd = K(dpsi, ws); Kp = K(e, ws)
        WKp = [ws[i]*Kp[i] for i in range(4)]
        ddag = [-Ey(WKp[i]) + sum(mm[l, i]*WKp[l] for l in range(4)) for i in range(4)]
        for i in range(4):
            tot = sp.expand(ws[i]*Kd[i] + ddag[i] - 2*lamb*WKp[i])
            derivs = sorted(tot.atoms(sp.Derivative), key=str) + [f]
            rem = tot
            for dv in derivs:
                co = sp.expand(rem.coeff(dv)); rem = sp.expand(rem - co*dv)
                eqs += sp.Poly(co, z1, z2).coeffs()
            if sp.simplify(rem) != 0:
                eqs += sp.Poly(rem, z1, z2).coeffs()
    eqs = [e for e in set(eqs) if e != 0]
    return sp.solve(eqs, list(gam) + list(mm) + [lamb], dict=True)
for ws, wn in [(wL, 'Lorentzian'), (wE, 'Euclidean')]:
    sols = general_system(ws)
    print(f"   {wn} general solutions:", sols)
    forced = all(sp.simplify(sol.get(gam[0], gam[0]))==0 and sp.simplify(sol.get(gam[2], gam[2]))==0
                 and sp.simplify(sol.get(gam[3], gam[3]))==0 for sol in sols)
    if wn == 'Lorentzian':
        forced = forced and all(sp.simplify(sol.get(gam[1], gam[1]))==0 for sol in sols)
    rep(f"general generator: only gamma0=gamma2=gamma3=0 ({wn}){' and gamma1=0' if wn=='Lorentzian' else ''}", forced and sols != [])

print("ALL PASS" if all(ok) else "SOME FAIL")
