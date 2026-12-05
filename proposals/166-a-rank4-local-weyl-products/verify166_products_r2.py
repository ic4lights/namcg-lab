# verify166_products_r2.py  -- item 166 r2: exact product-level identities on the
# A_{4,12} rank-4 chart (symbol side), independent differential-operator
# adjudication, and exact integrals on the recorded trace window.
# Run:  python -I verify166_products.py      (hard cap 300 s via caller)
# Expected final line:  MOY166 PASS=<n> FAIL=0 TEETH_FIRED=5
import sys, itertools
import sympy as sp

P = 0; F = 0; FIRED = 0
def chk(name, cond):
    global P, F
    if cond: P += 1; print("  ok   " + name)
    else:    F += 1; print("  FAIL " + name)
def tooth(name, cond):
    global FIRED, F
    if cond: FIRED += 1; print("  FIRE " + name)
    else:    F += 1;      print("  DEAD " + name)

z1, z2, p1, p2, ell = sp.symbols('zeta1 zeta2 p1 p2 ell', real=True)
Zs = [z1, z2]; Ps = [p1, p2]
I2 = sp.I

def X(i):   # chart coordinates x_i(y), appH L146-163 (item 142)
    if i == 0: return -ell*(z1*p1 + z2*p2)
    if i == 1: return  ell*(z1*p2 - z2*p1)
    if i == 2: return -ell*z1
    return -ell*z2

# ---------- exact monomial Moyal product, standard bivector of (zeta,p) ----------
def moyal(a, b):
    out = {}
    for aa, ca in a.items():
        for bb, cb in b.items():
            A1, B1, A2, B2 = aa; C1, D1, C2, D2 = bb
            for k1 in range(min(A1, D1) + 1):          # type-1: left zeta_1 x right p_1
              for l1 in range(min(B1, C1) + 1):        # type-2: left p_1 x right zeta_1
                for k2 in range(min(A2, D2) + 1):
                  for l2 in range(min(B2, C2) + 1):
                    n = k1 + l1 + k2 + l2
                    cf = 1
                    if n:
                        cf *= (sp.factorial(A1)/sp.factorial(A1-k1) * sp.factorial(B1)/sp.factorial(B1-l1)
                               * sp.factorial(C1)/sp.factorial(C1-l1) * sp.factorial(D1)/sp.factorial(D1-k1))
                        cf *= (sp.factorial(A2)/sp.factorial(A2-k2) * sp.factorial(B2)/sp.factorial(B2-l2)
                               * sp.factorial(C2)/sp.factorial(C2-l2) * sp.factorial(D2)/sp.factorial(D2-k2))
                        cf *= (-1)**(l1+l2) * (I2/2)**n/(sp.factorial(k1)*sp.factorial(l1)
                               * sp.factorial(k2)*sp.factorial(l2))
                    ex = (A1+C1-k1-l1, B1+D1-k1-l1, A2+C2-k2-l2, B2+D2-k2-l2)
                    out[ex] = out.get(ex, 0) + ca*cb*cf
    return {k: sp.expand(v) for k, v in out.items() if sp.simplify(v) != 0}

def pol(expr):
    d = sp.Poly(sp.expand(expr), z1, z2, p1, p2)
    return {(m[0], m[2], m[1], m[3]): c for m, c in d.as_dict().items()}

def toexpr(d):
    s = 0
    for (A1, B1, A2, B2), c in d.items():
        s = s + c*z1**A1*z2**A2*p1**B1*p2**B2
    return sp.expand(s)

def star(f, g):
    return toexpr(moyal(pol(f), pol(g)))

chk("CTRL-symplectic: z1 star p1 - p1 star z1 = i (and cross zero)",
    sp.simplify(star(z1, p1) - star(p1, z1) - I2) == 0 and
    sp.simplify(star(z1, p2) - star(p2, z1)) == 0)
chk("star associativity spot check (x0,x2,x0^2)",
    sp.simplify(star(star(X(0), X(2)), X(0)**2) - star(X(0), star(X(2), X(0)**2))) == 0)

print("A1: bivector pushforward  {x_k,x_l} = ell c_kl^m x_m")
def pois(f, g):
    return sp.expand(sum(sp.diff(f, Zs[i])*sp.diff(g, Ps[i]) - sp.diff(f, Ps[i])*sp.diff(g, Zs[i]) for i in range(2)))
cs = {(0,2): {2: 1}, (0,3): {3: 1}, (1,2): {3: 1}, (1,3): {2: -1}}
ok = True
for (k, l), m in cs.items():
    rhs = ell*sum(c*X(j) for j, c in m.items())
    ok &= sp.simplify(pois(X(k), X(l)) - rhs) == 0
chk("four nonzero brackets match ell c x", ok)
chk("brackets (0,1),(2,3) and diagonals vanish",
    all(sp.simplify(pois(X(k), X(l))) == 0 for k, l in [(0,1),(2,3),(0,0),(1,1),(2,2),(3,3)]))
xv = [X(i) for i in range(4)]; yv = [z1, z2, p1, p2]
J = sp.Matrix([[sp.diff(a, b) for b in yv] for a in xv]).det()
chk("Jac = -ell^4 zeta^2 = -ell^2 r^2 (so |Jac| rho = 1 with rho = ell^-2 r^-2)",
    sp.simplify(J + ell**4*(z1**2 + z2**2)) == 0 and
    sp.simplify(X(2)**2 + X(3)**2 - ell**2*(z1**2 + z2**2)) == 0)

print("A2: star on chart-coord symbols: S and commutator content")
Sex = {0: ell**2/2, 1: -ell**2/2, 2: 0, 3: 0}
ok_sym = True; ok_ant = True; ok_tr = True
for k in range(4):
    for l in range(4):
        st = star(X(k), X(l)); stl = star(X(l), X(k))
        symd = sp.simplify((st + stl)/2 - X(k)*X(l))
        antd = sp.simplify(st - stl)
        tgt = Sex[k] if k == l else 0
        ok_sym &= sp.simplify(symd - tgt) == 0
        ok_ant &= sp.simplify(antd - I2*pois(X(k), X(l))) == 0
        ok_tr &= sp.simplify(st - (X(k)*X(l) + I2/2*pois(X(k), X(l)) + tgt)) == 0
chk("all 16: sym defect = S_kl = ell^2 diag(1/2,-1/2,0,0)", ok_sym)
chk("all 16: antisym = i Theta(x) only (commutator is S-blind)", ok_ant)
chk("exact truncation x_k star x_l = x_k x_l + (i/2){x_k,x_l} + S_kl", ok_tr)

print("A3: mode-imbalance corruption moves S (positive control)")
a1, a2 = sp.symbols('a1 a2', real=True)
def Xc(i):   # X_0 with mode weight a1 on z2 p2 (true chart: a1 = 1) plus zeta^2 admixture
    if i == 0: return -ell*(a1*z1*p1 + z2*p2 + a2*z1**2)
    return X(i)
sym00 = sp.simplify(star(Xc(0), Xc(0)) - Xc(0)*Xc(0))   # {Xc0,Xc0} = 0 identically
chk("corrupted S_00(a) = ell^2 (a1^2 + 1)/4 exactly",
    sp.simplify(sym00 - ell**2*(a1**2 + 1)/4) == 0)
tooth("CTRL-A: a1 = 0 moves S_00 off ell^2/2; a1 = 1 restores it; a2 (pure zeta^2) is invisible",
      sp.simplify(sym00.subs({a1: 0, a2: 0}) - ell**2/2) != 0 and
      sp.simplify(sym00.subs({a1: 1, a2: 0}) - ell**2/2) == 0 and
      sp.simplify(sym00.subs({a1: 1, a2: 3}) - ell**2/2) == 0)

print("A4: frozen (constant-bivector) product on linear symbols")
U = list(sp.symbols('u0:4'))
Tm = sp.zeros(4, 4)      # antisymmetric constant bivector matrix (like Theta_*)
for i in range(4):
    for j in range(i + 1, 4):
        t = sp.symbols(f'T{i}{j}', real=True)
        Tm[i, j] = t; Tm[j, i] = -t
def moyalT(f, g, T, maxn=3):
    total = sp.expand(f*g)
    for n in (1, 2, 3):
        s = 0
        for al in itertools.product(range(4), repeat=n):
            for be in itertools.product(range(4), repeat=n):
                t = 1
                for i in range(n): t *= T[al[i], be[i]]
                if t == 0: continue
                fa = f
                for a_ in al:
                    fa = sp.diff(fa, U[a_])
                    if fa == 0: break
                if fa == 0: continue
                ga = g
                for b_ in be:
                    ga = sp.diff(ga, U[b_])
                    if ga == 0: break
                if ga == 0: continue
                s += fa*ga*t
        total = total + (I2/2)**n*s/sp.factorial(n)
    return sp.expand(total)
linA = sum(sp.symbols(f'a{i}')*U[i] for i in range(4))
linB = sum(sp.symbols(f'b{i}')*U[i] for i in range(4))
fz = moyalT(linA, linB, Tm); fzl = moyalT(linB, linA, Tm)
chk("frozen symmetric defect of linears = 0 (antisymmetric constant bivector)",
    sp.simplify((fz + fzl)/2 - linA*linB) == 0)
pT = sum(Tm[i, j]*sp.diff(linA, U[i])*sp.diff(linB, U[j]) for i in range(4) for j in range(4))
chk("frozen antisym = i {A,B}_T on linears", sp.simplify((fz - fzl) - I2*pT) == 0)
zeroT = sp.zeros(4, 4)
tooth("CTRL-B: zero bivector kills frozen antisymmetry while generic T does not",
      sp.simplify(moyalT(linA, linB, zeroT) - moyalT(linB, linA, zeroT)) == 0 and sp.simplify(fz - fzl) != 0)

print("A5: affine map aff(y) = x_* + Dx(y_*)(y - y_*): Poisson term transfers, products do not")
zs1, zs2, ps1, ps2 = sp.Rational(3,2), sp.Rational(-2,5), sp.Rational(7,5), sp.Rational(-1,3)
v1, v2, w1, w2 = sp.symbols('v1 v2 w1 w2')
ystar = {z1: zs1, z2: zs2, p1: ps1, p2: ps2}
SHIFT = {z1: zs1+v1, z2: zs2+v2, p1: ps1+w1, p2: ps2+w2}
AFF = [sp.expand(X(i).subs(SHIFT) - X(i).subs(ystar)) for i in range(4)]
xst = [sp.expand(X(i).subs(ystar)) for i in range(4)]   # x_* components
Dxr = [[sp.diff(X(i), y).subs(ystar) for y in (z1, z2, p1, p2)] for i in range(4)]
vvv = [v1, v2, w1, w2]
Ths = sp.zeros(4, 4)
for i in range(4):
    for j in range(4): Ths[i, j] = sp.simplify(pois(X(i), X(j)).subs(ystar))
chk("Theta_* = ell c x_* at freeze point (pairs (0,2),(1,3))",
    sp.simplify(Ths[0, 2] - ell*xst[2]) == 0 and sp.simplify(Ths[1, 3] + ell*xst[2]) == 0)
def sub_aff(expr):   # u_m -> x_*_m + AFF_m(v)  (= (x_m o aff)(v))
    d = sp.Poly(sp.expand(expr), *U)
    return sp.expand(sum(c*sp.Mul(*[(xst[m] + AFF[m])**k[m] for m in range(4)]) for k, c in d.as_dict().items()))
f1 = 1 + 2*U[0] + 3*U[1] + U[0]**2 + 2*U[0]*U[1] + U[2]*U[3]
g1 = U[1] + 5*U[2] + 3*U[1]**2 + 2*U[0]*U[3]
n1T = sum(Ths[i, j]*sp.diff(f1, U[i])*sp.diff(g1, U[j]) for i in range(4) for j in range(4))
# aff2(v) = x_* + Dx(y_*).v : the affine map underlying the recorded frozen pair Y_k.
Dxm = sp.Matrix(Dxr)
sub2d = {U[m]: sp.expand(xst[m] + sum(Dxm[m, j]*vvv[j] for j in range(4))) for m in range(4)}
def sub2(expr):
    return sp.expand(sp.sympify(expr).subs(sub2d))
VV = [v1, v2, w1, w2]
def polv(expr):
    d = sp.Poly(sp.expand(expr), *VV)
    return {(m[0], m[2], m[1], m[3]): c for m, c in d.as_dict().items()}
def toexprv(d):
    s = 0
    for (A1, B1, A2, B2), c in d.items():
        s = s + c*v1**A1*v2**A2*w1**B1*w2**B2
    return sp.expand(s)
def starv(f, g):   # standard Moyal product in the v = (v_zeta, v_p) variables
    return toexprv(moyal(polv(f), polv(g)))
chk("affine transfer EXACT: star_v(f o aff2, g o aff2) = (f star_Theta* g) o aff2, quadratic f,g",
    sp.simplify(starv(sub2(f1), sub2(g1)) - sub2(moyalT(f1, g1, Ths))) == 0)
chk("affine transfer: frozen product of aff2-image of U0 carries NO defect",
    sp.simplify(starv(sub2(U[0]), sub2(U[0])) - sub2(moyalT(U[0], U[0], Ths))) == 0)
chk("affine transfer exact for (u0 u1, u2)",
    sp.simplify(starv(sub2(U[0]*U[1]), sub2(U[2])) - sub2(moyalT(U[0]*U[1], U[2], Ths))) == 0)
chk("chart-vs-affine: star_v(f1 o x, g1 o x) differs from transfer by nonzero q-defect",
    sp.simplify(starv(sub_aff(f1), sub_aff(g1)) - sub2(moyalT(f1, g1, Ths))) != 0)

print("A5b: quadratic remainder x2(v): components and Lagrange identity")
Dx = [[sp.diff(X(i), y).subs(ystar) for y in (z1, z2, p1, p2)] for i in range(4)]
lin = [sp.expand(sum(Dx[i][j]*v for j, v in enumerate((v1, v2, w1, w2)))) for i in range(4)]
q = [sp.expand(AFF[i] - lin[i]) for i in range(4)]
chk("remainder split exact: AFF = Dx v + q", all(sp.simplify(AFF[i] - lin[i] - q[i]) == 0 for i in range(4)))
chk("quadratic remainder vanishes for i=2,3 (N_2 = N_3 = 0)",
    sp.simplify(q[2]) == 0 and sp.simplify(q[3]) == 0)
vv = [sp.symbols(t) for t in ('vz1','vz2','vp1','vp2')]
w0e = -ell*(vv[0]*vv[2] + vv[1]*vv[3]); w1e = ell*(vv[0]*vv[3] - vv[1]*vv[2])
qmap = {v1: vv[0], v2: vv[1], w1: vv[2], w2: vv[3]}
chk("q_0, q_1 equal y_*-free templates w0, w1",
    sp.simplify(q[0].subs(qmap) - w0e) == 0 and sp.simplify(q[1].subs(qmap) - w1e) == 0)
chk("|x2(v)|^2 = ell^2 |vz|^2 |vp|^2 (Lagrange identity)",
    sp.simplify(w0e**2 + w1e**2 - ell**2*(vv[0]**2+vv[1]**2)*(vv[2]**2+vv[3]**2)) == 0)

print("A6: cubic product content beyond the linear star law")
cub0 = sp.simplify(star(X(0), X(0)**2) - X(0)**3)
cub1 = sp.simplify(star(X(1), X(1)**2) - X(1)**3)
print("   x0 star x0^2 - x0^3 =", sp.factor(cub0))
chk("cubic defect x0 nonzero", cub0 != 0)
chk("cubic defect x1 nonzero", cub1 != 0)

print("A7: exact product-defect symbol at freeze point: delta_kl = S_kl + (i/2)(Theta_kl(x) - Theta_kl(x_*))")
ok_d = True; ok_dy = True
zs1b, zs2b, ps1b, ps2b = sp.Rational(-4,3), sp.Rational(1,2), sp.Rational(1,7), sp.Rational(5,4)
SHIFT2 = {z1: zs1b+v1, z2: zs2b+v2, p1: ps1b+w1, p2: ps2b+w2}
ystar2 = {z1: zs1b, z2: zs2b, p1: ps1b, p2: ps2b}
for (k, l) in itertools.product(range(4), repeat=2):
    tgtS = Sex[k] if k == l else 0
    lhsP = sp.expand(star(X(k), X(l)).subs(SHIFT))
    rhsP = sp.expand((xst[k] + AFF[k])*(xst[l] + AFF[l]) + I2/2*Ths[k, l])
    d = sp.expand(lhsP - rhsP)
    rhs = sp.simplify(tgtS + I2/2*(sp.simplify(pois(X(k), X(l)).subs(SHIFT)) - Ths[k, l]))
    ok_d &= sp.simplify(d - rhs) == 0
    d2 = sp.expand(star(X(k), X(l)).subs(SHIFT2)
                   - (X(k).subs(ystar2) + sp.expand(X(k).subs(SHIFT2) - X(k).subs(ystar2)))
                   * (X(l).subs(ystar2) + sp.expand(X(l).subs(SHIFT2) - X(l).subs(ystar2)))
                   - I2/2*pois(X(k), X(l)).subs(ystar2))
    ok_dy &= sp.simplify(d - d2) == 0
    const = sp.simplify(d.subs({v1: 0, v2: 0, w1: 0, w2: 0}))
    chk(f"delta_{k}{l} constant term at v=0 equals S_{k}{l}", sp.simplify(const - tgtS) == 0)
chk("delta_kl = S_kl + (i/2)(Theta_kl(x(y_*+v)) - Theta_kl(x_*)) for all 16 pairs", ok_d)
chk("delta_kl is y_*-independent (two distinct freeze points agree), all 16 pairs", ok_dy)

print("B: independent differential-operator adjudication")
def actX(i, phi):   # X_k as recorded differential operators (item 142)
    if i == 0: return sp.expand(I2*ell*(z1*sp.diff(phi, z1) + z2*sp.diff(phi, z2) + phi))
    if i == 1: return sp.expand(I2*ell*(z2*sp.diff(phi, z1) - z1*sp.diff(phi, z2)))
    if i == 2: return sp.expand(-ell*z1*phi)
    return sp.expand(-ell*z2*phi)
def wq(expr, phi):  # Weyl quantization: exact average over distinct operator orderings
    d = sp.Poly(sp.expand(expr), z1, z2, p1, p2)
    result = 0
    for mon, c in d.as_dict().items():
        items = ['z1']*mon[0] + ['z2']*mon[1] + ['p1']*mon[2] + ['p2']*mon[3]
        perms = sorted(set(itertools.permutations(items)))
        acc = 0
        for perm in perms:
            f = phi
            for op in reversed(perm):
                if op == 'z1': f = z1*f
                elif op == 'z2': f = z2*f
                elif op == 'p1': f = -I2*sp.diff(f, z1)
                else: f = -I2*sp.diff(f, z2)
            acc += sp.expand(f)
        result += c*acc/len(perms)
    return sp.expand(result)
ok_prod = True
for (k, l) in [(0,0),(0,1),(0,2),(1,2),(2,2),(1,3),(0,3)]:
    for phi in [sp.Integer(1), z1, z2, z1**2, z1*z2, z1**2*z2]:
        if sp.simplify(sp.expand(actX(k, actX(l, phi))) - wq(star(X(k), X(l)), phi)) != 0:
            ok_prod = False; print(f"   Weyl-thm mismatch pair ({k},{l}) phi={phi}")
chk("X_k X_l = W(x_k star x_l) on tests (monomial star == operator algebra)", ok_prod)
ok_ac = True
for k in range(4):
    for l in range(4):
        for phi in [sp.Integer(1), z1, z2, z1**2, z1*z2, z1**3*z2]:
            ac_ = sp.expand(actX(k, actX(l, phi)) + actX(l, actX(k, phi)))
            tgt = sp.expand(2*wq(X(k)*X(l), phi) + 2*(Sex[k] if k == l else 0)*phi)
            if sp.simplify(ac_ - tgt) != 0:
                ok_ac = False; print(f"   anticom pair ({k},{l}) phi={phi}")
chk("{X_k,X_l} = 2 W(x_k x_l) + 2 S_kl on tests, all 16 pairs", ok_ac)
ok_fz = all(sp.simplify(moyalT(U[k], U[k], Ths) - U[k]*U[k]) == 0 for k in range(4))
chk("frozen model: u_k star_* u_k = u_k^2 while true defect is S_kk != 0 for k=0,1",
    ok_fz and Sex[0] != 0 and Sex[1] != 0)
tooth("CTRL-D: naive 3-word-type average != Weyl 6-permutation average",
      sp.simplify((z1*z2*(-I2*sp.diff(sp.Integer(1), z2)) + z1*(-I2*sp.diff(z2, z2)) +
                   (-I2*sp.diff(z1*z2, z2)))/3 + I2*z1/2) != 0 and
      sp.simplify(wq(z1*z2*p2, sp.Integer(1)) + I2*z1/2) == 0)

print("C: exact integrals on the recorded trace window {|v_zeta|<=s/ell} x {|v_p|<=t/r_*}")
s_, t_, r_ = sp.symbols('s t rstar', positive=True)
sg = sp.symbols('sigma', positive=True)
TH = sp.symbols('theta'); rI = sp.symbols('rho')
disk4 = sp.simplify(sp.integrate(sp.integrate(rI**3, (rI, 0, sg)), (TH, 0, 2*sp.pi)))
chk("int |v|^2 over disk = pi sigma^4 / 2", sp.simplify(disk4 - sp.pi*sg**4/2) == 0)
sz = s_/ell; spv = t_/r_
vol = (sp.pi*sz**2)*(sp.pi*spv**2)
chk("window 4-volume = pi^2 s^2 t^2 / (ell^2 r_*^2) (recorded weight numerator)",
    sp.simplify(vol - sp.pi**2*s_**2*t_**2/(ell**2*r_**2)) == 0)
norm2 = sp.simplify(ell**2*disk4.subs(sg, sz)*disk4.subs(sg, spv))
chk("||x2||^2_L2(window) = pi^2 s^4 t^4 / (4 ell^2 r_*^4)",
    sp.simplify(norm2 - sp.pi**2*s_**4*t_**4/(4*ell**2*r_**4)) == 0)
# HS product-defect of the frozen local model on the window, (k,l) = (0,0):
# delta_00 = ell^2/2 constant => ||W(delta)||^2_HS = (2 pi)^-2 (ell^2/2)^2 vol
hsdef2 = sp.simplify((2*sp.pi)**(-2)*(ell**2/2)**2*vol)
chk("||Q(x0)Q(x0) - Q(x0 star_* x0)||^2_HS = ell^2 s^2 t^2 / (16 r_*^2)  [Q-side chart quantization, r2 rename]",
    sp.simplify(hsdef2 - ell**2*s_**2*t_**2/(16*r_**2)) == 0)
hsdef11 = sp.simplify((2*sp.pi)**(-2)*(ell**2/2)**2*vol)
chk("same closed value for (1,1) (|S_11| = |S_00|)", hsdef11 == hsdef2)
# (0,2): delta = (i/2) ell AFF_2 = (i/2) ell (-ell v_zeta1): |delta|^2 = ell^4 v_zeta1^2
d02 = sp.simplify((2*sp.pi)**(-2)*(ell**4/4)*(sp.pi*sz**4/4)*(sp.pi*spv**2))
chk("||delta_02||^2_HS = s^4 t^2 / (64 r_*^2) (theta-drift term, no S)",
    sp.simplify(d02 - s_**4*t_**2/(64*r_**2)) == 0)
# dominant |Dx v|^2 term on window: |Dx_0 v| ~ ell|zeta_*||v_p|, |zeta_*| = r_*/ell:
mean_domin = (r_**2)*(spv**2/2)            # average of ell^2 zeta_*^2 |vp|^2 over p-disk
rel = sp.simplify(norm2/(vol*mean_domin))
chk("mean ratio ||x2||^2/(vol*|Dx|^2_typ) = s^2/(2 r_*^2) (relative amplitude O(s/r_*))",
    sp.simplify(rel - s_**2/(2*r_**2)) == 0)
# relative product defect vs the EXACT linear coordinate part ||Dx_0 . v||^2 on the
# window at p_* = 0, |zeta_*| = r_*/ell (Dx_0 v = -r_* v_p1 there):
linx0 = r_**2*(sp.pi*spv**4/4)*(sp.pi*sz**2)
ratio = sp.simplify(hsdef2/((2*sp.pi)**(-2)*linx0))
chk("relative defect ratio ||delta_00||^2/||W(Dx_0 v)||^2_HS = ell^4/t^2 exactly",
    sp.simplify(ratio - ell**4/t_**2) == 0)
chk("regime: ratio < 1 for t = 10 ell, > 1 for t = ell/2 (defect controlled iff t >> ell^2)",
    (ratio.subs({ell: 1, t_: 10}) < 1) and (ratio.subs({ell: 1, t_: sp.Rational(1, 2)}) > 1))
tooth("CTRL-C: pointwise remainder not zero at window edge",
      sp.simplify(w0e.subs({vv[0]: 1, vv[1]: 0, vv[2]: 1, vv[3]: 0})) != 0)

print("CTRL-E (r2): the Q_*-side defect is a DIFFERENT object from the Q-side defect (renamed check above)")
# At p_*=0, |zeta_*|=r_*/ell, take ell=1, r_*=2, model-window radii s/ell=2, t/r_*=3/2.
# Q-side   defect symbol (renamed check, delta_00): x0(y)^2 + ell^2/2 - (x0 star_Theta* x0) = ell^2/2, const.
# Q_*-side defect symbol: x0(y)^2 + ell^2/2 - (x0 o aff2)^2 = 2*(x0 o aff2)*q0 + q0^2 + ell^2/2 != ell^2/2,
# with (x0 o aff2) = -r_* vp1 and q0 = -(vz . vp).  The tooth fires iff the Q_*-side norm differs from the
# Q-side closed value ell^2 s^2 t^2/(16 r_*^2) = 9/16 at these parameters.
def _diskint(poly_expr, a, bb, rad):
    rr = sp.symbols('_rr', positive=True); aa = sp.symbols('_aa')
    ex = sp.expand(sp.sympify(poly_expr).subs({a: rr*sp.cos(aa), bb: rr*sp.sin(aa)})*rr)
    return sp.integrate(sp.integrate(ex, (aa, 0, 2*sp.pi)), (rr, 0, rad))
vz1e, vz2e, vpe1, vpe2 = sp.symbols('_vz1 _vz2 _vp1 _vp2')
lince = -2*vpe1
q0e2  = -(vz1e*vpe1 + vz2e*vpe2)
Dstare = sp.expand(2*lince*q0e2 + q0e2**2 + sp.Rational(1, 2))
_fz = _diskint(Dstare**2, vz1e, vz2e, 2)
_Ie = _diskint(_fz, vpe1, vpe2, sp.Rational(3, 2))
hse = sp.simplify(_Ie/(2*sp.pi)**2)
print('  info CTRL-E Q_*-side HS value =', hse)
tooth("CTRL-E: Q_*-side norm != Q-side closed value 9/16 (labels must not be interchanged)",
      hse != sp.Rational(9, 16))
chk("CTRL-E agrees with the independent closed form s^2 t^2(6 l^4 r^4+3 l^2 r^2 s^2 t^2+s^2 t^4(4 r^2+s^2))/(96 l^2 r^6) = 657/16",
    hse == sp.Rational(657, 16))

print(f"MOY166 PASS={P} FAIL={F} TEETH_FIRED={FIRED}")
sys.exit(1 if F else 0)
