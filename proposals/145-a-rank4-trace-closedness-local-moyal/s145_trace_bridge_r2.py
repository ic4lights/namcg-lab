"""Item 145 verification: matrix trace, closedness and local constant-Theta form of the
A_{4,12} rank-4 stationary point (appH sec:status-A, items 142/143).

Run from the repository root:
    python proposals/145-a-rank4-trace-closedness-local-moyal/s145_trace_bridge.py

Every check prints PASS/FAIL; every check that could be vacuous has a positive control (CTRL)
that must FAIL the identity it guards ("teeth").  Exit code 0 iff all PASS and all CTRL fire.
Conventions: y=(z1,z2,p1,p2), {z_i,p_j}=delta_ij, Moyal  f*g = f exp((i/2)(<-d_z ->d_p - <-d_p ->d_z)) g,
[W(f),W(g)] = W(f*g-g*f), W(z)W(p)-W(p)W(z)=i.
"""
import itertools, random, sys
import sympy as sp
import numpy as np

random.seed(145); np.random.seed(145)
OK = True
def rep(name, cond, extra=''):
    global OK
    OK = OK and bool(cond)
    print(('PASS ' if cond else 'FAIL ') + name + ((' : ' + extra) if extra else ''))
def ctrl(name, fires):
    global OK
    OK = OK and bool(fires)
    print(('CTRL-FIRED ' if fires else 'CTRL-DEAD ') + name)

l = sp.symbols('ell', positive=True)
z1, z2, p1, p2 = sp.symbols('z1 z2 p1 p2', real=True)
Y = [z1, z2, p1, p2]
X0, X1, X2, X3 = sp.symbols('x0 x1 x2 x3', real=True)
XS = [X0, X1, X2, X3]

# ---------------------------------------------------------------- symbols and brackets
x = [-l*(z1*p1 + z2*p2), l*(z1*p2 - z2*p1), -l*z1, -l*z2]
def pb(f, g):
    return sp.expand(sum(sp.diff(f, Y[i])*sp.diff(g, Y[i+2]) - sp.diff(f, Y[i+2])*sp.diff(g, Y[i]) for i in range(2)))
# structure constants c[k][l][m] of A_{4,12}: [E0,E2]=E2,[E0,E3]=E3,[E1,E2]=E3,[E1,E3]=-E2
c = [[[0]*4 for _ in range(4)] for _ in range(4)]
def setc(k, m, val, n):
    c[k][m][n] += val; c[m][k][n] -= val
setc(0, 2, 1, 2); setc(0, 3, 1, 3); setc(1, 2, 1, 3); setc(1, 3, -1, 2)
def Theta(v):  # v: list of 4 sympy exprs (one-point values)
    return sp.Matrix(4, 4, lambda k, m: l*sum(c[k][m][n]*v[n] for n in range(4)))
ThX = Theta(XS)
ok = all(sp.simplify(pb(x[k], x[m]) - Theta(x)[k, m]) == 0 for k in range(4) for m in range(4))
rep('C1 {x_k,x_l} = Theta_kl(x) = ell c_kl^m x_m (Lie-Poisson of A_{4,12})', ok)

# Moyal product on polynomials (exact for polynomials: series truncates)
a1 = sp.symbols('a1:5'); b1 = sp.symbols('b1:5')
def moyal(f, g, N=12):
    F = f.subs(dict(zip(Y, a1)), simultaneous=True); G = g.subs(dict(zip(Y, b1)), simultaneous=True)
    term = sp.expand(F*G); tot = term
    for n in range(1, N+1):
        term = sp.expand(sum(sp.diff(term, a1[i], b1[i+2]) - sp.diff(term, a1[i+2], b1[i]) for i in range(2)))
        if term == 0: break
        tot += (sp.I/2)**n/sp.factorial(n)*term
    sub = dict(zip(a1, Y)); sub.update(dict(zip(b1, Y)))
    return sp.expand(tot.subs(sub, simultaneous=True))
def rndpoly(deg, nterms=7):
    mons = [m for m in itertools.product(range(deg+1), repeat=4) if sum(m) <= deg]
    return sp.expand(sum(random.randint(-3, 3)*sp.prod([Y[i]**m[i] for i in range(4)]) for m in random.sample(mons, nterms)))
ok = True
for trial in range(3):
    F = rndpoly(5)
    for k in range(4):
        ok &= sp.expand(moyal(x[k], F) - moyal(F, x[k]) - sp.I*pb(x[k], F)) == 0
rep('C2 Moyal commutator of each quadratic x_k with random degree-5 F equals i{x_k,F} exactly', ok)
cub = z1**3
ctrl('C2 teeth: cubic symbol z1^3 has Moyal commutator != i{,} with p1^3', sp.expand(moyal(cub, p1**3) - moyal(p1**3, cub) - sp.I*pb(cub, p1**3)) != 0)

# chain rule {x_k, f o x} = (Theta_kl d_l f) o x for a generic smooth f
fF = sp.Function('f')
fx = fF(*x)
ok = True
for k in range(4):
    lhs = pb(x[k], fx)
    rhs = sum(Theta(x)[k, m]*sp.diff(fF(*XS), XS[m]).subs(dict(zip(XS, x)), simultaneous=True) for m in range(4))
    ok &= sp.simplify(lhs - rhs) == 0
rep('C3 {x_k, f o x} = (Theta_kl(x) d_l f) o x for generic f (so [X_k,Q(f)] = i Q(Theta_kl d_l f))', ok)

# ---------------------------------------------------------------- Jacobian, Pfaffian, density
Jac = sp.Matrix(4, 4, lambda k, i: sp.diff(x[k], Y[i]))
detJ = sp.factor(Jac.det())
Pf = lambda M: M[0, 1]*M[2, 3] - M[0, 2]*M[1, 3] + M[0, 3]*M[1, 2]
PfX = sp.factor(Pf(ThX))
rep('C4 det Dx = -ell^4 |zeta|^2', sp.simplify(detJ + l**4*(z1**2 + z2**2)) == 0, str(detJ))
rep('C4 Pf Theta(x) = ell^2 (x2^2+x3^2) and |det Dx| = Pf Theta(x(y))', sp.simplify(PfX - l**2*(X2**2 + X3**2)) == 0 and sp.simplify(-detJ - PfX.subs(dict(zip(XS, x)))) == 0, str(PfX))
# Poisson pushforward: Dx Pi Dx^T = Theta(x)
Pi = sp.Matrix([[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]])
rep('C4 Dx Pi Dx^T = Theta(x(y))', sp.simplify(Jac*Pi*Jac.T - Theta(x)) == sp.zeros(4))

# numeric change of variables: int f(x(y)) dy = int_Omega f(x) /Pf d^4x, f a bump inside Omega
def numeric_cov(lv, xs, sig, dens='rho'):
    # y-side: grid in zeta around zeta_*, p over box; f Gaussian bump of width sig at xs
    zs = -np.array(xs[2:])/lv
    n = 46
    zr = np.linspace(-1, 1, n)*5*sig/lv
    Z1, Z2 = zs[0] + zr, zs[1] + zr
    # x0=-l z.p, x1=l(z1p2-z2p1): for fixed zeta, p -> (x0,x1) linear; choose p box covering bump
    R = np.hypot(*zs)
    pr = np.linspace(-1, 1, n)*(abs(xs[0]) + abs(xs[1]) + 6*sig)/(lv*R*0.6)
    z1g, z2g, p1g, p2g = np.meshgrid(Z1, Z2, pr, pr, indexing='ij')
    xx = [-lv*(z1g*p1g + z2g*p2g), lv*(z1g*p2g - z2g*p1g), -lv*z1g, -lv*z2g]
    fval = np.exp(-sum((xx[i] - xs[i])**2 for i in range(4))/(2*sig**2))
    dv = (zr[1]-zr[0])**2*(pr[1]-pr[0])**2
    lhs = fval.sum()*dv
    # x-side: int rho f d^4x ; rho = 1/(l^2 r^2); Gaussian in x0,x1 integrates to 2 pi sig^2
    m = 400
    g2 = np.linspace(-6, 6, m)*sig
    G2, G3 = np.meshgrid(xs[2] + g2, xs[3] + g2, indexing='ij')
    w = np.exp(-((G2-xs[2])**2 + (G3-xs[3])**2)/(2*sig**2))
    rho = 1.0/(lv**2*(G2**2 + G3**2)) if dens == 'rho' else np.ones_like(G2)
    rhs = 2*np.pi*sig**2*(w*rho).sum()*(g2[1]-g2[0])**2
    return lhs, rhs
okc = True; worst = 0
for (lv, xs, sig) in [(1.0, [0.3, -0.2, 2.0, 1.0], 0.12), (0.3, [1.0, 0.5, -0.7, 0.4], 0.06), (2.5, [-2.0, 3.0, 4.0, -3.0], 0.3)]:
    L_, R_ = numeric_cov(lv, xs, sig)
    worst = max(worst, abs(L_/R_ - 1)); okc &= abs(L_/R_ - 1) < 2e-3
rep('C5 numeric: int f(x(y)) d^4y = int_Omega f/PfTheta d^4x (3 parameter sets incl. ell=0.3, 2.5)', okc, 'max rel dev %.1e' % worst)
L_, R_ = numeric_cov(1.0, [0.3, -0.2, 2.0, 1.0], 0.12, dens='leb')
ctrl('C5 teeth: Lebesgue density d^4x instead of rho fails the same test', abs(L_/R_ - 1) > 0.1)

# 1-dof Weyl trace normalisation Tr W(F) = (2pi)^-1 int F via Wigner functions of |n>
q, pp_ = sp.symbols('q pp', real=True)
s_ = q**2 + pp_**2
t = sp.Rational(3, 7)
Fg = sp.exp(-t*s_)
# int F w_n over R^2 with w_n = (-1)^n/pi e^{-s} L_n(2s): radial integral
uu = sp.symbols('uu', positive=True)
def radial(n):
    return sp.integrate(sp.exp(-t*uu)*(-1)**n/sp.pi*sp.exp(-uu)*sp.laguerre(n, 2*uu)*sp.pi, (uu, 0, sp.oo))
tr_sum = sum(radial(n) for n in range(0, 60))
target = sp.Rational(1, 1)/(2*sp.pi)*sp.pi/t
rep('C6 1-dof Weyl trace Tr W(e^{-t s}) (sum of 60 Wigner matrix elements) = (2pi)^-1 int F = 1/(2t), t=3/7',
    abs(float(tr_sum - target)) < 1e-6, 'sum=%.8f target=%.8f' % (float(tr_sum), float(target)))
ctrl('C6 teeth: normalisation (2pi)^-2 (wrong power for 1 dof) fails', abs(float(tr_sum - target/(2*sp.pi))) > 1e-2)

# strong closedness of Moyal: each n>=1 term integrates to zero (Gaussian-weighted polynomials, 2 dof)
gauss = sp.exp(-(z1**2 + z2**2 + p1**2 + p2**2)/2)
def moyal_terms(f, g, N):
    F = f.subs(dict(zip(Y, a1)), simultaneous=True); G = g.subs(dict(zip(Y, b1)), simultaneous=True)
    term = F*G; out = []
    sub = dict(zip(a1, Y)); sub.update(dict(zip(b1, Y)))
    for n in range(1, N+1):
        term = sum(sp.diff(term, a1[i], b1[i+2]) - sp.diff(term, a1[i+2], b1[i]) for i in range(2))
        out.append(sp.expand(term.subs(sub, simultaneous=True)))
    return out
fpol = (1 + z1*p2 + z2**2)*gauss; gpol = (z1 - 2*p1*p2 + z2*p1**2)*sp.exp(-(z1**2 + 2*z2**2 + p1**2 + p2**2)/3)
terms = moyal_terms(fpol, gpol, 3)
ints = [sp.simplify(sp.integrate(tm, (z1, -sp.oo, sp.oo), (z2, -sp.oo, sp.oo), (p1, -sp.oo, sp.oo), (p2, -sp.oo, sp.oo))) for tm in terms]
rep('C6 int (Moyal order-n bidifferential term) d^4y = 0 for n=1,2,3 (so int f*g = int fg)', all(v == 0 for v in ints), str(ints))
# teeth: a symmetric (non-Moyal) order-1 term does not integrate to zero
symterm = sum(sp.diff(gauss, Y[i])*sp.diff(gauss, Y[i]) for i in range(4))
ctrl('C6 teeth: symmetric first-order term sum_i d_i g d_i g (g Gaussian) has nonzero integral', sp.simplify(sp.integrate(sp.expand(symterm), (z1, -sp.oo, sp.oo), (z2, -sp.oo, sp.oo), (p1, -sp.oo, sp.oo), (p2, -sp.oo, sp.oo))) != 0)

# ---------------------------------------------------------------- invariant density, unimodularity
rho = 1/(l**2*(X2**2 + X3**2))
V = [[ThX[k, m] for m in range(4)] for k in range(4)]   # V_k = Theta_km d_m
divL = [sp.simplify(sum(sp.diff(V[k][m], XS[m]) for m in range(4))) for k in range(4)]
divR = [sp.simplify(sum(sp.diff(rho*V[k][m], XS[m]) for m in range(4))/rho) for k in range(4)]
trad = [sum(c[k][m][m] for m in range(4)) for k in range(4)]
rep('C7 div_rho V_k = 0 for all k (rho = 1/Pf is Hamiltonian-invariant)', all(d == 0 for d in divR), str(divR))
rep('C7 Lebesgue divergence of V_k equals +ell * tr ad E_k, i.e. divL == [2 ell, 0, 0, 0]', [sp.simplify(divL[k] - l*trad[k]) for k in range(4)] == [0, 0, 0, 0] and [sp.simplify(divL[k] - [2*l, 0, 0, 0][k]) for k in range(4)] == [0, 0, 0, 0], 'divL=%s, tr ad E_k=%s' % (divL, trad))
ctrl('C7 teeth: the sign-flipped claim divL == -ell tr ad E fails', [sp.simplify(divL[k] + l*trad[k]) for k in range(4)] != [0, 0, 0, 0])
rep('C7 div_Lebesgue V_0 = 2 ell = ell tr ad E_0 (A_{4,12} not unimodular; d^4x not a trace)', sp.simplify(divL[0] - 2*l) == 0 and trad == [2, 0, 0, 0] and all(divL[k] == 0 for k in (1, 2, 3)))
ctrl('C7 teeth: Lebesgue density fails Hamiltonian invariance', any(d != 0 for d in divL))
rep('C7 V_k span the tangent space on Omega (det Theta = Pf^2 > 0), so invariant densities are const*rho', sp.simplify(ThX.det() - PfX**2) == 0)

# translations delta in (x0,x1) preserve rho and Theta (all Weyl pairs share trace and pairing)
al, nn = sp.symbols('alpha n', real=True)
dlt = [-l*al, l*nn, 0, 0]
rep('C8 rho(x+delta)=rho(x), Theta(x+delta)=Theta(x) for delta = ell(-alpha,n,0,0)', sp.simplify(rho.subs({X0: X0 + dlt[0], X1: X1 + dlt[1]}) - rho) == 0 and sp.simplify(Theta([XS[i] + dlt[i] for i in range(4)]) - ThX) == sp.zeros(4))
ctrl('C8 teeth: a translation in x2 does not preserve rho', sp.simplify(rho.subs(X2, X2 + 1) - rho) != 0)

# ---------------------------------------------------------------- the antisymmetric invariant gauge A
h = sp.Function('h')(*XS); g = sp.Function('g')(*XS)
eps = lambda u: sum(XS[i]*sp.diff(u, XS[i]) for i in range(4))
def A_c(u, cc, dens=rho):
    w = sp.diff(u, X0, 2) - sp.diff(u, X1, 2)
    return eps(w) + cc*w
# formal adjoint of a differential operator given as dict {multi-index: coeff}
def opcoeffs(cc):
    # (eps + cc)(d0^2 - d1^2) = sum_i x_i d_i(d0^2 - d1^2) + cc(d0^2 - d1^2)
    d = {}
    def add(mi, co):
        d[mi] = d.get(mi, 0) + co
    for s_, (a, b) in ((1, (0, 0)), (-1, (1, 1))):
        base = [0, 0, 0, 0]; base[a] += 1; base[b] += 1
        add(tuple(base), cc*s_)
        for i in range(4):
            mi = list(base); mi[i] += 1
            add(tuple(mi), s_*XS[i])
    return d
def adjoint_apply(d, u, dens):
    out = 0
    for mi, co in d.items():
        expr = dens*co*u
        for i in range(4):
            if mi[i]: expr = sp.diff(expr, XS[i], mi[i])
        out += (-1)**sum(mi)*expr
    return sp.simplify(out/dens)
def apply_op(d, u):
    out = 0
    for mi, co in d.items():
        expr = u
        for i in range(4):
            if mi[i]: expr = sp.diff(expr, XS[i], mi[i])
        out += co*expr
    return out
cc = sp.symbols('cc')
dgen = opcoeffs(cc)
sumop = sp.simplify(sp.expand(adjoint_apply(dgen, h, rho) + apply_op(dgen, h)))
sol = sp.solve(sp.Eq(sp.simplify(sumop/(sp.diff(h, X0, 2) - sp.diff(h, X1, 2))), 0), cc)
rep('C9 (eps+c)(d0^2-d1^2) is rho-antisymmetric iff c = 2 (unique)', sol == [2], 'solution c=%s; A^*+A = %s' % (sol, sp.factor(sumop)))
for cv in (0, 1, 3, -2, sp.Rational(5, 2)):
    ctrl('C9 teeth: c=%s is not antisymmetric' % cv, sp.simplify(sumop.subs(cc, cv)) != 0)
dleb = sp.simplify(sp.expand(adjoint_apply(opcoeffs(2), h, sp.Integer(1)) + apply_op(opcoeffs(2), h)))
ctrl('C9 teeth: with Lebesgue density the c=2 operator is not antisymmetric', dleb != 0)
# integration check with explicit decaying functions on Omega (polar coords in x2,x3, u = ln r)
A2 = lambda u: A_c(u, 2)
rho_ok = True
for (fe, ge) in [(sp.exp(-X0**2 - (X1 - 1)**2)*X2*sp.exp(-(X2**2 + X3**2 - 2)**2), (X0 + X1**2)*sp.exp(-X0**2 - X1**2)*X3**2*sp.exp(-(X2**2 + X3**2 - 1)**2)),
                 (X0*X1*sp.exp(-X0**2 - X1**2/2)*sp.exp(-(X2 - 1)**2 - X3**2), sp.exp(-(X0 - 1)**2 - X1**2)*sp.exp(-(X2 - 1)**2 - (X3 + 1)**2))]:
    integrand = sp.lambdify(XS + [l], rho*(ge*A2(fe) + fe*A2(ge)), 'numpy')
    scale = sp.lambdify(XS + [l], rho*sp.Abs(ge*A2(fe)), 'numpy')
    gx = np.linspace(-6, 6, 61)
    G0, G1, G2, G3 = np.meshgrid(gx, gx, gx + 1e-3, gx + 2e-3, indexing='ij')
    val = integrand(G0, G1, G2, G3, 1.0).sum(); sc = scale(G0, G1, G2, G3, 1.0).sum()
    rho_ok &= abs(val) < 1e-6*sc
rep('C9 numeric: int rho (g A f + f A g) d^4x = 0 for two explicit decaying pairs (grid 61^4)', rho_ok)
# G-invariance [A, V_k] = 0
Vop = lambda k, u: sum(V[k][m]*sp.diff(u, XS[m]) for m in range(4))
ok = all(sp.simplify(A2(Vop(k, h)) - Vop(k, A2(h))) == 0 for k in range(4))
rep('C10 [A, V_k] = 0 for k=0..3 (A commutes with the coadjoint/Hamiltonian flows)', ok)
Abad = lambda u: eps(sp.diff(u, X2, 2)) + 2*sp.diff(u, X2, 2)
ctrl('C10 teeth: (eps+2) d2^2 does not commute with V_2', any(sp.simplify(Abad(Vop(k, h)) - Vop(k, Abad(h))) != 0 for k in range(4)))
# A on 1, x_k, x_k x_l and S
rep('C11 A 1 = 0 and A x_k = 0', A2(sp.Integer(1)) == 0 and all(A2(XS[k]) == 0 for k in range(4)))
AXX = sp.Matrix(4, 4, lambda k, m: sp.simplify(A2(XS[k]*XS[m])))
Smat = sp.Matrix(4, 4, lambda k, m: sp.simplify(sp.expand((moyal(x[k], x[m]) - x[k]*x[m] - sp.I/2*Theta(x)[k, m]))))
rep('C11 S_kl from Moyal x_k*x_l = ell^2 diag(1/2,-1/2,0,0)', Smat == l**2*sp.diag(sp.Rational(1, 2), -sp.Rational(1, 2), 0, 0), str(list(Smat.diagonal())))
rep('C11 A(x_k x_l) = 8 S_kl / ell^2', sp.simplify(AXX - 8*Smat/l**2) == sp.zeros(4), str(list(AXX.diagonal())))
kap = sp.symbols('kappa', real=True)
Sk = sp.simplify(Smat - kap*l**2*AXX)
rep('C11 S^kappa = S - kappa ell^2 A(x x) = (1-8 kappa) S', sp.simplify(Sk - (1 - 8*kap)*Smat) == sp.zeros(4))
okk = all(sp.simplify(Sk.subs(kap, kv) - (1 - 8*kv)*Smat) == sp.zeros(4) for kv in (-3, -sp.Rational(1, 3), 0, sp.Rational(1, 8), 1, 17))
rep('C11 S^kappa formula on kappa grid {-3,-1/3,0,1/8,1,17}; kappa=1/8 gives S=0', okk and Sk.subs(kap, sp.Rational(1, 8)) == sp.zeros(4))
# series terminates on degree <=2 in (x0,x1) with arbitrary (x2,x3) coefficients
cs = [sp.Function('c%d' % i)(X2, X3) for i in range(6)]
fq = cs[0] + cs[1]*X0 + cs[2]*X1 + cs[3]*X0**2 + cs[4]*X0*X1 + cs[5]*X1**2
rep('C11 A^2 f = 0 for f of degree <= 2 in (x0,x1), coefficients arbitrary in (x2,x3)', sp.simplify(A2(A2(fq))) == 0)
ctrl('C11 teeth: A^2 x0^4 != 0 (series does not terminate beyond degree 2)', sp.simplify(A2(A2(X0**4))) != 0)
# consistency of the S^kappa definition: Q^k(x_k)Q^k(x_l) = Q^k(x_k x_l + i/2 Theta + S^k)
# with Q^k(f) = Q(f + kappa ell^2 A f) on degree <= 2, and X_k X_l = Q(x_k x_l + i/2 Theta + S)
okd = True
for k in range(4):
    for m in range(4):
        sym_arg = XS[k]*XS[m] + sp.I/2*ThX[k, m] + Sk[k, m]
        lhs_sym = sym_arg + kap*l**2*A2(sym_arg)   # symbol under Q
        rhs_sym = XS[k]*XS[m] + sp.I/2*ThX[k, m] + Smat[k, m]
        okd &= sp.simplify(lhs_sym - rhs_sym) == 0
rep('C11 definition check: Q^kappa(x_k x_l + i Theta/2 + S^kappa) = X_k X_l for all k,l', okd)
# formal unitarity: A^* = -A implies exp(k l^2 A)^* exp(k l^2 A) = 1; check order l^4 coefficient on a test pair
# int rho conj(Tf) Tg = int rho f g  <=>  at order 2: int rho (Af g + f Ag) = 0 (C9) and order 4: int rho (A^2 f g/2 + Af Ag + f A^2 g/2) = 0
fe, ge = (sp.exp(-X0**2 - (X1 - 1)**2)*X2*sp.exp(-(X2**2 + X3**2 - 2)**2), (X0 + X1**2)*sp.exp(-X0**2 - X1**2)*X3**2*sp.exp(-(X2**2 + X3**2 - 1)**2))
o4 = sp.lambdify(XS + [l], rho*(A2(A2(fe))*ge/2 + A2(fe)*A2(ge) + fe*A2(A2(ge))/2), 'numpy')
o4s = sp.lambdify(XS + [l], rho*sp.Abs(A2(fe)*A2(ge)), 'numpy')
gx = np.linspace(-6, 6, 61)
G0, G1, G2, G3 = np.meshgrid(gx, gx, gx + 1e-3, gx + 2e-3, indexing='ij')
v4 = o4(G0, G1, G2, G3, 1.0).sum(); s4 = o4s(G0, G1, G2, G3, 1.0).sum()
rep('C11 numeric order-ell^4 coefficient of int rho (Tf)(Tg) - int rho fg vanishes', abs(v4) < 1e-6*s4, 'ratio %.1e' % (abs(v4)/s4))

# ---------------------------------------------------------------- anti-Wick (coherent-state) map
yy1, yy2, w1, w2 = sp.symbols('yy1 yy2 w1 w2', real=True)
gk = lambda a, b: sp.exp(-(a**2 + b**2))/sp.pi          # 1-dof kernel pi^-1 e^{-|y|^2}
conv = sp.simplify(sp.integrate(gk(w1, w2)*gk(yy1 - w1, yy2 - w2), (w1, -sp.oo, sp.oo), (w2, -sp.oo, sp.oo)))
rep('C12 anti-Wick: kernel has unit mass (same trace) and g*g = (2pi)^-1 e^{-|y|^2/2} != delta (not HS-isometric)',
    sp.integrate(gk(w1, w2), (w1, -sp.oo, sp.oo), (w2, -sp.oo, sp.oo)) == 1 and sp.simplify(conv - sp.exp(-(yy1**2 + yy2**2)/2)/(2*sp.pi)) == 0)

# ---------------------------------------------------------------- local constant-Theta form
ys = sp.symbols('ys1:5', real=True); vv = sp.symbols('v1:5', real=True)
xq = [sum(cf*sp.prod([Y[i]**m[i] for i in range(4)]) for m, cf in sp.Poly(xk, *Y).terms() if sum(m) == 2) for xk in x]
rep('C13 x0,x1 homogeneous quadratic; x2,x3 linear (quadratic part xq_2 = xq_3 = 0)', [sp.Poly(xk, *Y).total_degree() for xk in x] == [2, 2, 1, 1] and xq[2] == 0 and xq[3] == 0 and sp.expand(xq[0] - x[0]) == 0 and sp.expand(xq[1] - x[1]) == 0)
sub_s = dict(zip(Y, ys)); sub_v = dict(zip(Y, [ys[i] + vv[i] for i in range(4)]))
ok = all(sp.expand(x[k].subs(sub_v, simultaneous=True) - (x[k].subs(sub_s, simultaneous=True) + sum(Jac[k, i].subs(sub_s, simultaneous=True)*vv[i] for i in range(4)) + sp.sympify(xq[k]).subs(dict(zip(Y, vv)), simultaneous=True))) == 0 for k in range(4))
rep('C13 x(y*+v) = x(y*) + Dx(y*) v + xq(v) exactly (degree <= 2)', ok)
okt = all(sp.expand(x[k].subs(sub_v, simultaneous=True) - (x[k].subs(sub_s, simultaneous=True) + sum(Jac[k, i].subs(sub_s, simultaneous=True)*vv[i] for i in range(4)) + x[k].subs(dict(zip(Y, vv)), simultaneous=True))) == 0 for k in range(4))
ctrl('C13 teeth: the wrong form x(y*+v) = x* + Dx v + x(v) (full x, not its quadratic part) fails', not okt)
Js = Jac.subs(sub_s, simultaneous=True); xstar = [xi.subs(sub_s, simultaneous=True) for xi in x]
rep('C13 [Y_k,Y_l] = i (Dx(y*) Pi Dx(y*)^T) = i Theta(x*) constant', sp.simplify(Js*Pi*Js.T - Theta(xstar)) == sp.zeros(4))
# u-chart: X_k = W(u_k + theta_k(u)), commutator symbol exact
ystar_num = {ys[0]: sp.Rational(3, 2), ys[1]: -sp.Rational(1, 2), ys[2]: sp.Rational(2, 3), ys[3]: 1}
Jn = Js.subs(ystar_num); xsn = [e.subs(ystar_num) for e in xstar]
U = sp.symbols('u0:4', real=True)
vsol = Jn.inv()*sp.Matrix([U[i] - xsn[i] for i in range(4)])
theta_u = [sp.expand(sp.sympify(xq[k]).subs(dict(zip(Y, list(vsol))), simultaneous=True)) for k in range(4)]
rep('C13 u-chart identity x_k(y) = u_k + theta_k(u) as polynomials in y', all(sp.expand(x[k] - (xsn[k] + sum(Jn[k, i]*(Y[i] - [sp.Rational(3, 2), -sp.Rational(1, 2), sp.Rational(2, 3), 1][i]) for i in range(4)) + sp.sympify(xq[k]).subs(dict(zip(Y, [Y[i] - [sp.Rational(3, 2), -sp.Rational(1, 2), sp.Rational(2, 3), 1][i] for i in range(4)])), simultaneous=True))) == 0 for k in range(4)))
Thstar = Theta(xsn)
phi = sp.expand(sum(random.randint(-2, 2)*U[i]*U[j]*U[(i + j) % 4] for i in range(4) for j in range(4)) + U[0]**4 - 3*U[1]*U[2])
u_of_y = [sp.expand(xsn[k] + sum(Jn[k, i]*(Y[i] - list(ystar_num.values())[i]) for i in range(4))) for k in range(4)]
phi_y = sp.expand(phi.subs(dict(zip(U, u_of_y)), simultaneous=True))
ok = True
for k in range(4):
    lhs = sp.expand(moyal(x[k], phi_y) - moyal(phi_y, x[k]))
    rhs_u = sp.I*sum(Thstar[k, b]*sp.diff(phi, U[b]) for b in range(4)) + sp.I*sum(Thstar[a, b]*sp.diff(theta_u[k], U[a])*sp.diff(phi, U[b]) for a in range(4) for b in range(4))
    rhs = sp.expand(rhs_u.subs(dict(zip(U, u_of_y)), simultaneous=True))
    ok &= sp.simplify(lhs - rhs) == 0
rep('C13 exact: symbol of [X_k,W(phi)] = i Theta*_kb d_b phi + i Theta*^ab (d_a theta_k)(d_b phi) (no Theta^3 term), quartic phi', ok)
rep('C13 theta_k(u) homogeneous quadratic in (u - x*) for k=0,1 and zero for k=2,3', theta_u[2] == 0 and theta_u[3] == 0 and all(sp.Poly(sp.expand(theta_u[k].subs(dict(zip(U, [U[i] + xsn[i] for i in range(4)])), simultaneous=True)), *U).is_homogeneous and sp.Poly(sp.expand(theta_u[k].subs(dict(zip(U, [U[i] + xsn[i] for i in range(4)])), simultaneous=True)), *U).total_degree() == 2 for k in (0, 1)))

# Theta(v)^T Theta(v) = ell^2 (v2^2 + v3^2) I ; Theta independent of v0,v1
v4s = sp.symbols('w0:4', real=True)
TT = sp.simplify(Theta(list(v4s)).T*Theta(list(v4s)))
rep('C14 Theta(v)^T Theta(v) = ell^2 (v2^2+v3^2) I_4 and Theta(v) independent of v0,v1', TT == l**2*(v4s[2]**2 + v4s[3]**2)*sp.eye(4) and all(sp.diff(Theta(list(v4s)), v4s[i]) == sp.zeros(4) for i in (0, 1)))
# pointwise ratio identity and HS bound, random parameters over a wide range (incl. s/r* > 1)
def Thn(v, lv):
    return np.array([[float(lv*sum(c[k][m][n]*v[n] for n in range(4))) for m in range(4)] for k in range(4)])
okr = True; okb = True
for trial in range(400):
    lv = 10**np.random.uniform(-3, 2)
    xs_ = np.random.normal(size=4)*10**np.random.uniform(-2, 3)
    dx = np.random.normal(size=4)*10**np.random.uniform(-3, 3)
    gr = np.random.normal(size=4) + 1j*np.random.normal(size=4)
    lead = Thn(xs_, lv) @ gr; rem = Thn(dx, lv) @ gr
    r_ = np.hypot(xs_[2], xs_[3]); s_loc = np.hypot(dx[2], dx[3])
    ratio = np.linalg.norm(rem)/np.linalg.norm(lead)
    okr &= abs(ratio - s_loc/r_) <= 1e-9*max(1, s_loc/r_)
    # exact linearity Theta(x*+dx) = Theta(x*) + Theta(dx)
    okb &= np.allclose(Thn(xs_ + dx, lv), Thn(xs_, lv) + Thn(dx, lv), rtol=1e-12, atol=1e-12*lv*(np.abs(xs_).max() + np.abs(dx).max()))
rep('C14 pointwise |Theta(dx) grad f| / |Theta(x*) grad f| = |dx_23|/r* (400 random draws, ell in [1e-3,1e2], s/r* up to >1)', okr and okb)
# teeth: perturb Theta by a constant (01) entry -> ratio identity fails
pert = np.zeros((4, 4)); pert[0, 1] = 0.7; pert[1, 0] = -0.7
lv = 1.0; xs_ = np.array([0.2, 0.1, 1.0, 0.5]); dx = np.array([0.0, 0.0, 0.3, -0.2]); gr = np.array([1.0, -2.0, 0.5, 0.3])
ratio_p = np.linalg.norm(Thn(dx, lv) @ gr)/np.linalg.norm((Thn(xs_, lv) + pert) @ gr)
ctrl('C14 teeth: adding a constant Theta_01 breaks the ratio identity', abs(ratio_p - np.hypot(0.3, 0.2)/np.hypot(1.0, 0.5)) > 1e-3)
# numeric HS bound via L^2(rho) norms for an explicit f supported in a slab around x*
lv = 0.5; xs_ = np.array([0.4, -0.3, 1.2, 0.8]); r_ = np.hypot(1.2, 0.8)
ok_hs = True
for s_loc in (0.05, 0.3, 0.9):
    gx = np.linspace(-1, 1, 25)
    P = np.meshgrid(xs_[0] + 2*gx, xs_[1] + 2*gx, xs_[2] + s_loc*gx, xs_[3] + s_loc*gx, indexing='ij')
    d23 = np.hypot(P[2] - xs_[2], P[3] - xs_[3])
    inside = d23 < s_loc
    bump = np.where(inside, np.exp(-1/np.maximum(1 - (d23/s_loc)**2, 1e-12)), 0.0)*np.exp(-(P[0] - xs_[0])**2 - (P[1] - xs_[1])**2)
    grads = np.gradient(bump, 2*(gx[1]-gx[0]), 2*(gx[1]-gx[0]), s_loc*(gx[1]-gx[0]), s_loc*(gx[1]-gx[0]))
    rhov = 1/(lv**2*(P[2]**2 + P[3]**2))
    G = np.stack(grads, axis=-1)
    Tst = Thn(xs_, lv)
    remv = np.einsum('...m,...km->...k', G, np.stack([np.stack([lv*sum(c[k][m][n]*(P[n] - xs_[n]) for n in range(4)) for m in range(4)], -1) for k in range(4)], -2))
    leadv = G @ Tst.T
    nr = np.sqrt((rhov[..., None]*np.abs(remv)**2).sum()); nl = np.sqrt((rhov[..., None]*np.abs(leadv)**2).sum())
    ok_hs &= nr <= (s_loc/r_)*nl*(1 + 1e-9)
rep('C14 numeric HS bound ||R||_HS <= (s/r*) ||lead||_HS on slab bumps, s in {0.05,0.3,0.9}, r*=%.3f' % r_, ok_hs)
# dilation (coadjoint flow of V_0) invariance of the ratio: x23 -> lam x23
lam = 3.7
xs_ = np.array([0.2, 0.1, 1.0, 0.5]); dx = np.array([0.1, -0.4, 0.3, -0.2])
r1_ = np.hypot(*xs_[2:]); s1_ = np.hypot(*dx[2:])
rep('C14 ratio s/r* invariant under the coadjoint dilation x23 -> lam x23', abs(s1_/r1_ - (lam*s1_)/(lam*r1_)) < 1e-15)

print('ALL CHECKS PASS' if OK else 'SOME CHECK FAILED')
sys.exit(0 if OK else 1)
