"""Item 268: sign and normalisation of ch07 eq:deltaA-G, and the Einstein-operator
cancellation in eq:ward.  Exact sympy checks with teeth (negative controls that must FAIL).

Conventions: signature (-,+,+,+), coordinates (t,x,y,z), u = d_t, diamond centred at 0.
E[T] as in ch07 eq:einstein-op.  Fixed-volume area: coordinate sphere of radius l at t=0,
dA|_V = dA - (2/l) dV  (A=4 pi l^2, V=4 pi l^3/3 => dA/dV = 2/l).
Run:  python deltaA_norm_check.py      (expected last line: ALL PASS)
"""
import itertools, random
import sympy as sp

random.seed(20261222)
t, x, y, z = sp.symbols('t x y z', real=True)
X = [t, x, y, z]
eta = sp.diag(-1, 1, 1, 1)
l, kap, G, c, m2 = sp.symbols('ell kappa G c m2', positive=True)
lam = sp.symbols('lambda', real=True)

results = []
def check(name, ok):
    results.append(ok)
    print(('PASS ' if ok else 'FAIL ') + name)

def teeth(name, cond_should_fail):
    # a negative control: the stated wrong identity must be false
    ok = not cond_should_fail
    results.append(ok)
    print(('CTRL-FIRED ' if ok else 'CTRL-DEAD ') + name)

def rand_poly(deg, vars_=X, lo=-5, hi=5):
    mons = [m for d in range(deg + 1) for m in itertools.combinations_with_replacement(vars_, d)]
    return sum(random.randint(lo, hi) * sp.Mul(*mm) for mm in mons)

def rand_sym(deg, traceless=True):
    H = sp.zeros(4, 4)
    for a in range(4):
        for b in range(a, 4):
            p = rand_poly(deg)
            H[a, b] = p; H[b, a] = p
    if traceless:
        tr = sum(eta[a, a] * H[a, a] for a in range(4))  # eta^{ab} H_ab
        H = H - sp.Rational(1, 4) * eta * tr
    return sp.expand(H)

def raise2(H):  # H^{mu nu} = eta^{mu a} eta^{nu b} H_ab
    return eta * H * eta

def E_op(T):
    """ch07 eq:einstein-op, indices down."""
    Tup = raise2(T)
    div = [sum(sp.diff(Tup[r, n], X[r]) for r in range(4)) for n in range(4)]  # d^rho T_{rho nu} with nu down? careful
    # d^rho T_{rho nu} = eta^{rho a} d_a T_{rho nu}
    dT = [[sum(eta[r, r] * sp.diff(T[r, n], X[r]) for r in range(4))] for n in range(4)]
    dT = [dT[n][0] for n in range(4)]
    ddT = sum(eta[r, r] * eta[s, s] * sp.diff(T[r, s], X[r], X[s]) for r in range(4) for s in range(4))
    box = lambda f: sum(eta[r, r] * sp.diff(f, X[r], 2) for r in range(4))
    E = sp.zeros(4, 4)
    for mu in range(4):
        for nu in range(4):
            E[mu, nu] = (box(T[mu, nu]) - sp.diff(dT[nu], X[mu]) - sp.diff(dT[mu], X[nu])
                         + eta[mu, nu] * ddT)
    return sp.expand(E)

# ---------------------------------------------------------------- A. linearised Einstein tensor from the metric
def G1_from_metric(h):
    """First-order Einstein tensor of g = eta + eps h, computed from Christoffels and Riemann."""
    eps = sp.Symbol('eps')
    g = eta + eps * h
    ginv = eta - eps * raise2(h)          # exact to O(eps)
    Gam = [[[sp.expand(sum(ginv[a, d] * (sp.diff(g[d, b], X[cc]) + sp.diff(g[d, cc], X[b]) - sp.diff(g[b, cc], X[d]))
                           for d in range(4)) / 2) for cc in range(4)] for b in range(4)] for a in range(4)]
    def trunc(e):
        return sp.expand(e).coeff(eps, 1)
    Gam1 = [[[trunc(Gam[a][b][cc]) for cc in range(4)] for b in range(4)] for a in range(4)]
    # R_{bd} = d_a Gam^a_{bd} - d_d Gam^a_{ba} + O(eps^2)
    Ric = sp.zeros(4, 4)
    for b in range(4):
        for d in range(4):
            Ric[b, d] = sp.expand(sum(sp.diff(Gam1[a][b][d], X[a]) - sp.diff(Gam1[a][b][a], X[d]) for a in range(4)))
    Rs = sp.expand(sum(eta[a, a] * Ric[a, a] for a in range(4)))
    return sp.expand(Ric - sp.Rational(1, 2) * eta * Rs), Ric, Rs

T0 = rand_sym(3, traceless=True)
G1, _, _ = G1_from_metric(T0)
E0 = E_op(T0)
check('A1 G1[T] = -1/2 E[T] for traceless T (degree-3 random, all 16 components)',
      all(sp.expand(G1[a, b] + E0[a, b] / 2) == 0 for a in range(4) for b in range(4)))
teeth('A2 G1[T] = +1/2 E[T] (wrong sign must fail)',
      all(sp.expand(G1[a, b] - E0[a, b] / 2) == 0 for a in range(4) for b in range(4)))
Hn = rand_sym(2, traceless=False)
G1n, _, _ = G1_from_metric(Hn)
En = E_op(Hn)
teeth('A3 G1[h] = -1/2 E[h] for h WITH trace (trace pieces must spoil it)',
      all(sp.expand(G1n[a, b] + En[a, b] / 2) == 0 for a in range(4) for b in range(4)))
# G1_00 = (1/2) R1_Sigma (spatial) at t=0, general h (incl. h_00, h_0i, t-dependence)
Hg = rand_sym(3, traceless=False)
G1g, _, _ = G1_from_metric(Hg)
hs = Hg[1:, 1:]
Xs = [x, y, z]
R1S = sum(sp.diff(hs[i, j], Xs[i], Xs[j]) for i in range(3) for j in range(3)) - sum(
    sp.diff(hs[k, k], Xs[i], 2) for i in range(3) for k in range(3))
check('A4 G1_00 = R1_Sigma/2 at t=0 for general h_{mu nu}(t,x)',
      sp.expand((G1g[0, 0] - R1S / 2).subs(t, 0)) == 0)

# ---------------------------------------------------------------- B. fixed-volume area and ball moment
def sph_mon(a, b, cc):
    if a % 2 or b % 2 or cc % 2:
        return sp.Integer(0)
    return 2 * sp.gamma(sp.Rational(a + 1, 2)) * sp.gamma(sp.Rational(b + 1, 2)) * sp.gamma(
        sp.Rational(cc + 1, 2)) / sp.gamma(sp.Rational(a + b + cc + 3, 2))

def sphere_int(f, R):
    """int over sphere radius R of polynomial f(x,y,z) dA."""
    P = sp.Poly(sp.expand(f), x, y, z)
    return sp.expand(sum(coef * sph_mon(a, b, cc) * R ** (a + b + cc + 2) for (a, b, cc), coef in P.terms()))

def ball_int(f, R):
    """int over ball radius R of polynomial f(x,y,z) dV."""
    P = sp.Poly(sp.expand(f), x, y, z)
    return sp.expand(sum(coef * sph_mon(a, b, cc) * R ** (a + b + cc + 3) / (a + b + cc + 3)
                         for (a, b, cc), coef in P.terms()))

def dA_fixedV(hsp, R):
    r2 = x * x + y * y + z * z
    n = [x, y, z]
    # sigma^{ij} h_ij = h_ii - n_i n_j h_ij,  n_i = x_i/R on the sphere (use x_i x_j / r^2 -> /R^2)
    integrand_num = sum(hsp[i, i] for i in range(3)) * R ** 2 - sum(n[i] * n[j] * hsp[i, j] for i in range(3) for j in range(3))
    dA = sp.Rational(1, 2) * sphere_int(integrand_num, R) / R ** 2
    dV = sp.Rational(1, 2) * ball_int(sum(hsp[i, i] for i in range(3)), R)
    return sp.expand(dA - 2 / R * dV), sp.expand(dA)

# generic degree-5 spatial h (t=0 slice of a general h), check leading l^4 and absence of l^2,l^3,l^5
hsp = sp.Matrix(3, 3, lambda i, j: 0)
for i in range(3):
    for j in range(i, 3):
        p = rand_poly(5, [x, y, z]); hsp[i, j] = p; hsp[j, i] = p
dAV, dA_unc = dA_fixedV(hsp, l)
R1S_sp = sum(sp.diff(hsp[i, j], Xs[i], Xs[j]) for i in range(3) for j in range(3)) - sum(
    sp.diff(hsp[k, k], Xs[i], 2) for i in range(3) for k in range(3))
G00p = (R1S_sp / 2).subs({x: 0, y: 0, z: 0})
PdAV = sp.Poly(dAV, l)
check('B1 dA|_V: l^4 coefficient = -(4 pi/15) G1_00(p)', sp.simplify(PdAV.coeff_monomial(l ** 4) + sp.Rational(4, 15) * sp.pi * G00p) == 0)
check('B2 dA|_V: no l^2, l^3, l^5 terms (remainder O(l^6))',
      all(PdAV.coeff_monomial(l ** k) == 0 for k in (0, 1, 2, 3, 5)))
teeth('B3 unconstrained dA has no l^2 term (must fail: fixed volume is needed)',
      sp.Poly(dA_unc, l).coeff_monomial(l ** 2) == 0)

def ball_moment(X00):
    xi0 = kap * (l ** 2 - (x * x + y * y + z * z)) / (2 * l)
    return ball_int(sp.expand(xi0 * X00), l)
X00 = rand_poly(5, [x, y, z])
BM = sp.Poly(ball_moment(X00), l)
check('C1 ball moment: l^4 coefficient = (4 pi kappa/15) X_00(p)',
      sp.simplify(BM.coeff_monomial(l ** 4) - 4 * sp.pi * kap / 15 * X00.subs({x: 0, y: 0, z: 0})) == 0)
check('C2 ball moment: no odd powers / l^5', all(BM.coeff_monomial(l ** k) == 0 for k in (0, 1, 2, 3, 5, 7)))

# ---------------------------------------------------------------- D. the corrected eq:deltaA-G
# h = c T (traceless, delta psi = 0).  LHS = kappa dA|_V/(8 pi G);  RHS candidate = K * int xi E[T]
T1 = rand_sym(4, traceless=True)
E1 = E_op(T1)
hsp1 = c * T1[1:, 1:].subs(t, 0)
dAV1, _ = dA_fixedV(hsp1, l)
LHS4 = sp.Poly(sp.expand(kap * dAV1 / (8 * sp.pi * G)), l).coeff_monomial(l ** 4)
RHS4 = sp.Poly(ball_moment(E1[0, 0].subs(t, 0)), l).coeff_monomial(l ** 4)
ratio = sp.simplify(LHS4 / RHS4)
print('   ratio [kappa dA|_V/(8 pi G)] / [int xi E[T]] at l^4 =', ratio)
check('D1 kappa dA|_V/(8 pi G_eff) = + c/(16 pi G_eff) int dSigma xi E[T]  (corrected eq:deltaA-G)',
      sp.simplify(ratio - c / (16 * sp.pi * G)) == 0)
teeth('D2 printed eq:deltaA-G (coefficient -1) agrees with geometry (must fail)', sp.simplify(ratio + 1) == 0)
teeth('D3 coefficient -c/(16 pi G) (sign-flipped) agrees with geometry (must fail)',
      sp.simplify(ratio + c / (16 * sp.pi * G)) == 0)
# Jacobson matter check: int xi Tm + kappa dA|_V/(8 pi G) = 0  with Tm = G1/(8 pi G)  -> Einstein eq sign
G1T1, _, _ = G1_from_metric(c * T1)
Tm00 = (G1T1[0, 0] / (8 * sp.pi * G)).subs(t, 0)
J4 = sp.Poly(ball_moment(Tm00), l).coeff_monomial(l ** 4) + LHS4
check('D4 ordinary matter: eq:ward with T_m = G1/(8 pi G) vanishes at l^4 (Jacobson sign)', sp.simplify(J4) == 0)
teeth('D5 eq:ward with T_m = -G1/(8 pi G) vanishes (must fail)',
      sp.simplify(sp.Poly(ball_moment(-Tm00), l).coeff_monomial(l ** 4) + LHS4) == 0)

# ---------------------------------------------------------------- E. Fierz-Pauli Euler-Lagrange and stress normalisations
hf = [[None] * 4 for _ in range(4)]
comps = {}
for a in range(4):
    for b in range(a, 4):
        f = sp.Function(f'h{a}{b}')(*X)
        comps[(a, b)] = f
        hf[a][b] = f; hf[b][a] = f
H = sp.Matrix(4, 4, lambda a, b: hf[a][b])
Hup = raise2(H)
trh = sum(eta[a, a] * H[a, a] for a in range(4))
d = lambda f, r: sp.diff(f, X[r])
L = 0
for r in range(4):
    for mu in range(4):
        for nu in range(4):
            L += -sp.Rational(1, 2) * eta[r, r] * d(H[mu, nu], r) * d(Hup[mu, nu], r)
divup = [sum(d(Hup[mu, nu], mu) for mu in range(4)) for nu in range(4)]   # d_mu h^{mu nu}
divdn = [sum(d(H[r, nu], r) * eta[r, r] for r in range(4)) for nu in range(4)]  # d^rho h_{rho nu}
L += sum(divup[nu] * divdn[nu] for nu in range(4))
L += -sum(divup[nu] * d(trh, nu) for nu in range(4))
L += sp.Rational(1, 2) * sum(eta[r, r] * d(trh, r) ** 2 for r in range(4))
L += -sp.Rational(1, 2) * m2 * (sum(H[a, b] * Hup[a, b] for a in range(4) for b in range(4)) - trh ** 2)
tau = sp.Matrix(4, 4, lambda a, b: sp.Symbol(f'tau{min(a,b)}{max(a,b)}'))
tauup = raise2(tau)
Lsrc = L + c / 2 * sum(H[a, b] * tauup[a, b] for a in range(4) for b in range(4))

def EL(Lag, f):
    res = sp.diff(Lag, f)
    for r in range(4):
        res -= sp.diff(sp.diff(Lag, sp.diff(f, X[r])), X[r])
    return res

# evaluate on a concrete traceless polynomial T2
T2 = rand_sym(3, traceless=True)
sub = {}
for (a, b), f in comps.items():
    sub[f] = T2[a, b]
def evalf(expr):
    e = expr
    for (a, b), f in comps.items():
        e = e.subs(f, T2[a, b])
    return sp.expand(e.doit())
E2 = E_op(T2)
okE = True
okEsrc = True
tau_sol = {}
for (a, b), f in comps.items():
    w = 1 if a == b else sp.Rational(1, 2)       # off-diagonal component derivative = 2 x symmetric derivative
    eln = evalf(EL(L, f)) * w                   # this is dS/dh^{ab} with indices raised by eta: dS/dh_ab
    target = sp.expand(eta[a, a] * eta[b, b] * (E2[a, b] - m2 * T2[a, b]))   # (E - m2 T)^{ab}
    okE &= sp.expand(eln - target) == 0
check('E1 full FP Euler-Lagrange at traceless h: dS/dh_{ab} = (E - m^2 T)^{ab}  (eq:FP-eom)', okE)
# source stress: EL of L + (c/2) h_{mn} tau^{mn} = 0  =>  tau = -(2/c)(E - m^2 T)
okS = True
for (a, b), f in comps.items():
    w = 1 if a == b else sp.Rational(1, 2)
    eq = evalf(EL(Lsrc, f)) * w
    s = sp.solve(eq, tau[a, b])[0]
    okS &= sp.simplify(s - (-2 / c) * (E2[a, b] - m2 * T2[a, b])) == 0
check('E2 source stress assigned by the block field equation: tau_{ab} = -(2/c)(E - m^2 T)_{ab}', okS)

# ---------------------------------------------------------------- F. cancellation condition
coefE = lam + c / (16 * sp.pi * G)
sol = sp.solve(sp.Eq(coefE, 0), lam)
check('F1 E-terms cancel iff lambda = -c/(16 pi G_eff)', sol == [-c / (16 * sp.pi * G)])
lam_Tdef = 2 / c          # eq:T-def through h = c T : T^op = -2 dS/dg^{mn},  g^{mn} = eta^{mn} - c T^{mn}
lam_src = -2 / c          # E2
check('F2 eq:T-def reading (lambda = +2/c): coefficient of E is positive for every c>0 (terms add)',
      sp.simplify(coefE.subs(lam, lam_Tdef)) == sp.simplify(2 / c + c / (16 * sp.pi * G)) and
      all((coefE.subs(lam, lam_Tdef)).subs({c: cv, G: gv}) > 0 for cv in (sp.Rational(1, 7), 1, 5) for gv in (sp.Rational(1, 3), 2)))
cs = sp.solve(sp.Eq(coefE.subs(lam, lam_src), 0), c)
check('F3 source reading (lambda = -2/c): cancellation iff c^2 = 32 pi G_eff', cs == [4 * sp.sqrt(2) * sp.sqrt(sp.pi) * sp.sqrt(G)]
      and sp.simplify(cs[0] ** 2 - 32 * sp.pi * G) == 0)
teeth('F4 eq:Top-improved as written (lambda = 1): E-terms cancel for c>0 (must fail)',
      sp.solve(sp.Eq(coefE.subs(lam, 1), 0), c) != [])
# residual after cancellation: -lambda m2 int xi T  = (c/(16 pi G)) m2 int xi T  -> eq:mass-identity / (-c/16 pi G)
resid = sp.expand(lam * (E2 - m2 * T2) + c / (16 * sp.pi * G) * E2).subs(lam, -c / (16 * sp.pi * G))
check('F5 with lambda = -c/(16 pi G): bulk integrand = (c/(16 pi G)) m^2 T  ( = -(c/16 pi G) x integrand of eq:mass-identity)',
      all(sp.expand(resid[a, b] - c / (16 * sp.pi * G) * m2 * T2[a, b]) == 0 for a in range(4) for b in range(4)))
# G_T: S_T(m=0) = 1/2 int T E[T] = (1/(2c^2)) int h E[h];  EH quadratic = (1/(64 pi G_T)) int h E[h] (traceless)
GT = sp.symbols('G_T', positive=True)
check('F6 1/(2c^2) = 1/(64 pi G_T)  <=>  c^2 = 32 pi G_T  (so F3 <=> G_T = G_eff)',
      sp.solve(sp.Eq(1 / (2 * c ** 2), 1 / (64 * sp.pi * GT)), GT) == [c ** 2 / (32 * sp.pi)])
# teeth for the identity reading of lambda = 2/c: (a)E[T] = lam m2 T cannot hold for arbitrary T unless a = 0
f = (z ** 2 - 1)                   # vanishes at x0=(0,0,0,1); T_xy = f has E_xy = box f = 2 there
eps_pol = sp.zeros(4, 4); eps_pol[1, 2] = eps_pol[2, 1] = 1
T3 = f * eps_pol
E3 = E_op(T3)
x0 = {t: 0, x: 0, y: 0, z: 1}
check('F7 a T with T(x0)=0 and E[T](x0)!=0 exists (so (lam+c/16piG)E = lam m^2 T for all T forces lam+c/16piG=0)',
      all(T3[a, b].subs(x0) == 0 for a in range(4) for b in range(4)) and any(E3[a, b].subs(x0) != 0 for a in range(4) for b in range(4)))

# ---------------------------------------------------------------- G. dimensions (mass dimension, hbar=c=1)
dimT, dimh, dimG = 1, 0, -2           # canonical T (eq:FP), dimensionless h, [G] = -2
dimc = dimh - dimT
dimE = dimT + 2
check('G1 [c/(16 pi G) * E[T]] = 4 = [stress]  (corrected eq:deltaA-G consistent)', dimc - dimG + dimE == 4)
teeth('G2 [E[T]] = 4 for canonical T (printed eq:deltaA-G / eq:Top-improved would need it; must fail)', dimE == 4)
check('G3 [lambda] = 1 for lambda = 2/c or -c/(16 pi G)', (-dimc) == 1 and (dimc - dimG) == 1)

print()
print('ALL PASS' if all(results) else 'SOME FAILED')
