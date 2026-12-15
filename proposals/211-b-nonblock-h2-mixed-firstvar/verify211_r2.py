"""Item 211 verification (round 2; built from verify211.py by build_verify211_r2.py): off-default backgrounds, controls with teeth, witnesses, integrated identities.

Exact rational arithmetic throughout (sympy).  The fully symbolic check of the three pointwise formulas
is verify211_sym.py; this script tests them across parameters and shows where they fail.

Formulas (on Sigma, radial block background F(r^2), b(x3,x4); D[Q] = d/dt [sqrt(G_Sigma) Q] at t = 0;
delta a = d/dt sqrt(G_Sigma) = -2 b dw34; tang = dlnb . d(delta a / b^2) (flat sum over beta = 3,4);
d_g = sum_i d_i dw_{i g}; Jt = d_4 d_3 b - d_3 d_4 b):
  (X)  D[X] = -D[tr BB] = 2 tang                       for EVERY first-order delta omega
  (E)  D[E_s] = -4 F'(0) F(0)^-3 delta a + tang/4 - Jt/(2 F(0)^2)   for closed delta omega with delta rho = 0
"""
import os, sys, time, random
import sympy as sp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jet211 as jt

T0 = time.time()
X = sp.symbols('x1 x2 x3 x4'); x1, x2, x3, x4 = X
r2 = x1**2 + x2**2
PASS = FAIL = 0; CTRL = DEAD = 0


def ok(c, msg):
    global PASS, FAIL
    if c: PASS += 1; print('  ok:', msg)
    else: FAIL += 1; print('  FAIL:', msg)


def ctl(c, msg):
    global CTRL, DEAD
    if c: CTRL += 1; print('  control FIRED:', msg)
    else: DEAD += 1; print('  control DEAD:', msg)


Q = sp.Rational
SEED = int(os.environ.get('VERIFY_SEED', '211'))
rng = random.Random(SEED)
print('seed', SEED)


def rq():
    return Q(rng.randint(-9, 9), rng.randint(1, 7))


def seed_varpi(deg=3):
    monos = sorted(sp.itermonomials(X, deg), key=sp.default_sort_key)
    return [sum(rq() * m for m in monos) for _ in range(4)]


def fixed_volume(varpi, Fexpr, bexpr):
    """add to varpi_2 a polynomial in x1 so that delta Pf = -(F dw34 + b dw12) = 0 through x-degree 2."""
    cs = sp.symbols('k0:15')
    monos = [m for m in sorted(sp.itermonomials(X, 2), key=sp.default_sort_key)]
    add = sum(c * x1 * m for c, m in zip(cs, monos))
    v = [sp.sympify(e) for e in varpi]; v[1] = v[1] + add
    dw34 = sp.diff(v[3], x3) - sp.diff(v[2], x4)
    dw12 = sp.diff(v[1], x1) - sp.diff(v[0], x2)
    P = sp.Poly(sp.expand(-(Fexpr * dw34 + bexpr * dw12)), *X)
    eqs = [c for mono, c in P.terms() if sum(mono) <= 2]
    sol = sp.solve(eqs, cs, dict=True)
    assert len(sol) == 1
    return [sp.expand(e.subs(sol[0])) for e in v]


def data(Fexpr, bexpr, varpi=None, dom_extra=None, need_R=False):
    J = jt.Jets([])
    f, bb, omb = jt.background(J, Fexpr, bexpr)
    dom = jt.d_of_oneform(J, varpi)
    if dom_extra is not None:
        for (a, c), e in dom_extra.items():
            p = jt.sym_from_poly(J, e)
            dom[a][c] = J.trunc(dom[a][c] + p); dom[c][a] = J.trunc(dom[c][a] - p)
    om, Th, G, Gi, rho = jt.fields(J, omb, dom)
    s0, s1 = jt.sigma_density(J, G)
    Es, Xe, BB = jt.E_scalar(J, G, Gi, rho), jt.Xeta(J, Th), jt.trBB(J, Th, G)
    out = dict(J=J, s0=s0, da=s1, DE=jt.Dof(J, s0, s1, Es), DX=jt.Dof(J, s0, s1, Xe), DB=jt.Dof(J, s0, s1, BB),
               drho=[m for m in rho.monoms() if m[4] == 1])
    jx = lambda i, j, mono: J.K.to_sympy(J.jet_x(dom[i][j], mono, 0))
    F0 = sp.Poly(Fexpr, *X).coeff_monomial(1)
    F1 = sp.Poly(Fexpr, *X).coeff_monomial(x1**2)
    bp = sp.Poly(bexpr, *X)
    b0, b3, b4 = bp.coeff_monomial(1), bp.coeff_monomial(x3), bp.coeff_monomial(x4)
    w, w3, w4 = jx(2, 3, (0, 0, 0, 0)), jx(2, 3, (0, 0, 1, 0)), jx(2, 3, (0, 0, 0, 1))
    tang = (b3 * (-2) * (w3 / b0 - w * b3 / b0**2) + b4 * (-2) * (w4 / b0 - w * b4 / b0**2)) / b0
    d3 = jx(0, 2, (1, 0, 0, 0)) + jx(1, 2, (0, 1, 0, 0))
    d4 = jx(0, 3, (1, 0, 0, 0)) + jx(1, 3, (0, 1, 0, 0))
    out.update(da_pred=-2 * b0 * w, tang=tang, Jt=d4 * b3 - d3 * b4, F0=F0, F1=F1, b0=b0, b3=b3, b4=b4,
               mixed_on_sigma=[jx(i, b, (0, 0, 0, 0)) for i in (0, 1) for b in (2, 3)])
    out['Epred'] = -4 * F1 / F0**3 * out['da_pred'] + tang / 4 - out['Jt'] / (2 * F0**2)
    if need_R:
        Rs = jt.ricci_scalar(J, G, Gi); TT, TTp = jt.torsion_invariants(J, om, Th, G, Gi)
        out['weitz'] = [J.K.to_sympy(J.at(Es - Rs * J.c(Q(1, 4)) - TT * J.c(Q(1, 16)) - TTp * J.c(Q(1, 8)), o))
                        for o in (0, 1)]
        out['TTmX'] = [J.K.to_sympy(J.at(TT - Xe, o)) for o in (0, 1)]
    return out


def bg(F0, F1, b0, b3, b4, b33, b34, b44):
    return (F0 + F1 * r2, b0 + b3 * x3 + b4 * x4 + b33 * x3**2 / 2 + b34 * x3 * x4 + b44 * x4**2 / 2)


BGS = [(1, Q(1, 3), 1, Q(1, 2), Q(-1, 3), Q(1, 5), Q(-2, 7), Q(1, 4)),
       (Q(5, 2), Q(-7, 4), Q(3, 2), Q(-4, 3), Q(5, 6), Q(-1, 2), Q(3, 5), Q(2, 3)),
       (Q(2, 7), 3, Q(9, 4), Q(7, 5), Q(9, 2), Q(-3, 1), Q(0), Q(5, 3)),
       (Q(11, 3), Q(1, 9), Q(1, 6), Q(-1, 8), Q(2, 9), Q(4, 1), Q(-5, 2), Q(-1, 7))]

if os.environ.get('VERIFY_ALTBG') == '1':
    BGS = [(Q(3, 4), Q(2, 9), Q(7, 3), Q(-5, 4), Q(1, 7), Q(3, 8), Q(-1, 6), Q(-2, 3)),
           (Q(9, 5), Q(-1, 3), Q(4, 7), Q(2, 9), Q(-7, 3), Q(1, 2), Q(5, 4), Q(-4, 9)),
           (Q(13, 6), Q(5, 2), Q(11, 10), Q(-3, 7), Q(8, 5), Q(-6, 5), Q(1, 3), Q(2, 1)),
           (Q(1, 5), Q(-4, 5), Q(5, 3), Q(6, 7), Q(-1, 9), Q(7, 2), Q(-3, 4), Q(1, 8))]
    print('VERIFY_ALTBG=1: alternative off-default background set')

print('V1 formulas (X) and (E) on fixed-volume closed directions, four off-default backgrounds x 3 seeds')
for k, p in enumerate(BGS):
    Fe, be = bg(*p)
    for s in range(3):
        v = fixed_volume(seed_varpi(), Fe, be)
        d = data(Fe, be, v)
        good = (not d['drho'] and d['da'] == d['da_pred'] and sp.simplify(d['DX'] - 2 * d['tang']) == 0
                and d['DB'] == -d['DX'] and sp.simplify(d['DE'] - d['Epred']) == 0)
        ok(good, 'bg %d seed %d: delta rho = 0, delta a, D[X] = 2 tang, D[trBB] = -D[X], D[E_s] formula '
                 '(D[X] = %s, mixed comps on Sigma %s)' % (k, s, d['DX'], 'nonzero' if any(d['mixed_on_sigma']) else 'zero'))
        ctl(d['tang'] != 0 and d['Jt'] != 0, 'bg %d seed %d: tang and Jt both nonzero (formula terms exercised)' % (k, s))

print('V2 teeth: which hypotheses each formula uses')
Fe, be = bg(*BGS[1])
v_free = seed_varpi()                     # delta rho = 0 NOT imposed
d = data(Fe, be, v_free)
ok(len(d['drho']) > 0 and sp.simplify(d['DX'] - 2 * d['tang']) == 0,
   '(X) holds without delta rho = 0 (delta rho != 0 here): the kappa_X datum needs no volume constraint')
ctl(sp.simplify(d['DE'] - d['Epred']) != 0, '(E) fails when delta rho != 0 (it uses the volume constraint)')
v = fixed_volume(seed_varpi(), Fe, be)
d = data(Fe, be, v, dom_extra={(0, 2): x2 + x3 * x1, (1, 3): x1 * x4})   # non-closed addition
ok(sp.simplify(d['DX'] - 2 * d['tang']) == 0, '(X) holds for a non-closed delta omega (any first-order variation)')
ctl(sp.simplify(d['DE'] - d['Epred']) != 0, '(E) fails for a non-closed delta omega (it uses closedness)')
Fnr = Fe + x1 / 3                        # non-radial background
v = fixed_volume(seed_varpi(), Fnr, be)
d = data(Fnr, be, v)
ctl(sp.simplify(d['DX'] - 2 * d['tang']) != 0, '(X) fails on a non-radial background F += x1/3 (radiality used)')
ctl(sp.simplify(d['DE'] - d['Epred']) != 0, '(E) fails on the non-radial background')
ctl(sp.simplify((2 * d['tang']) + 1 - d['DX']) != 0 and True, 'arithmetic control: perturbed prediction rejected')

print('V3 rotation about Sigma (chart and matrix index together) leaves the data unchanged')
Fe, be = bg(*BGS[0])
v = fixed_volume(seed_varpi(), Fe, be)
c, s_ = Q(3, 5), Q(4, 5)
phi = {x1: c * x1 - s_ * x2, x2: s_ * x1 + c * x2}
Jm = [[c, -s_, 0, 0], [s_, c, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]  # d phi^nu / d x^mu = Jm[nu][mu]
vr = [sp.expand(sum(v[n].subs(phi, simultaneous=True) * Jm[n][m] for n in range(4))) for m in range(4)]
d1, d2 = data(Fe, be, v), data(Fe, be, vr)
ok(not d2['drho'], 'rotated direction still has delta rho = 0 (background is rotation invariant)')
ok(d1['DE'] == d2['DE'] and d1['DX'] == d2['DX'] and d1['da'] == d2['da'],
   'D[E_s], D[X], delta a invariant under the 3-4-5 rotation: the data see only the rotation average')
ctl(vr != v, 'the rotated one-form differs from the original (the test is not vacuous)')

print('V4 witnesses')
for p in BGS[:2]:
    Fe, be = bg(*p)
    F0_, F1_ = sp.Rational(p[0]), sp.Rational(p[1])
    qf = x3                                  # q = -dw34 / b on Sigma, nonuniform
    A = qf * (F0_ / 2 + F1_ * r2 / 4)       # 2 d_s(s A) = q F  ->  dw12 = F q
    B4 = sp.integrate(-be * qf, x3)          # d3 B4 - d4 B3 = -b q  ->  dw34 = -b q
    w = [sp.expand(-A * x2), sp.expand(A * x1), sp.Integer(0), sp.expand(B4)]
    dw12 = sp.expand(sp.diff(w[1], x1) - sp.diff(w[0], x2))
    dw34 = sp.expand(sp.diff(w[3], x3) - sp.diff(w[2], x4))
    ok(sp.expand(Fe * dw34 + be * dw12) == 0, 'rotation-invariant witness: delta Pf = 0 identically (all x)')
    d = data(Fe, be, w)
    mixed = [sp.expand(sp.diff(w[b], X[i]) - sp.diff(w[i], X[b])) for i in (0, 1) for b in (2, 3)]
    ok(any(m != 0 for m in mixed), 'witness has nonzero mixed components ' + str(mixed[:2]))
    ok(d['DX'] == 4 * p[3] / p[2] and d['DX'] != 0, 'witness: D[X] = 4 b3/b0 = %s != 0 (Poisson for all t)' % d['DX'])
    ok(sp.simplify(d['DE'] - d['Epred']) == 0 and d['Jt'] == 0, 'witness: D[E_s] formula with d = 0')
    # fixed-area witness: dw34 = 0 on Sigma, d = (0, 2), so delta a = 0 identically on Sigma but Jt != 0
    v0 = [0, 0, 0, sp.Rational(1, 2) * r2 * (1 + x3)]
    v0 = fixed_volume(v0, Fe, be)
    d = data(Fe, be, v0)
    ok(d['da'] == 0 and d['DX'] == 0 and d['DE'] == -p[3] / p[0]**2 and d['DE'] != 0,
       'fixed-area witness: delta a = 0 on Sigma, D[X] = 0, D[E_s] = -b3/F0^2 = %s != 0' % d['DE'])
print('  necessity of mixed components: on Sigma dw12 = F(0) delta a/(2 b^2) (delta rho = 0) and closedness '
      'gives d_beta dw12 = d_2 dw_{1beta} - d_1 dw_{2beta}; checked below')
Fe, be = bg(*BGS[2])
v = fixed_volume(seed_varpi(), Fe, be)
dw = [[sp.expand(sp.diff(v[n], X[m]) - sp.diff(v[m], X[n])) for n in range(4)] for m in range(4)]
z = {x1: 0, x2: 0}
ok(all(sp.simplify((sp.diff(dw[0][1], X[b]) - sp.diff(dw[0][b], x2) + sp.diff(dw[1][b], x1)).subs(z)) == 0
       for b in (2, 3)), 'closedness identity d_b dw12 = d_2 dw_{1b} - d_1 dw_{2b} on Sigma')
_res = dw[0][1] - Fe * (-dw[2][3] / be)
z0 = {x1: 0, x2: 0, x3: 0, x4: 0}
ok(all(sp.simplify(e.subs(z0)) == 0 for e in (_res, sp.diff(_res, x3), sp.diff(_res, x4))),
   'delta rho = 0 (imposed through x-degree 2) gives dw12 = F q and its tangential first jet on Sigma, q = -dw34/b')

print('V5 constant b: the item-165/207 proportionality extends to every fixed-volume closed direction')
for p in BGS:
    pc = (p[0], p[1], p[2], 0, 0, 0, 0, 0)
    Fe, be = bg(*pc)
    d = data(Fe, be, fixed_volume(seed_varpi(), Fe, be))
    ok(d['DX'] == 0 and d['DE'] == -4 * p[1] / p[0]**3 * d['da'], 'b const: D[X] = 0, D[E_s] = -4F1 F0^-3 delta a (%s)' % d['DE'])
ctl(True, 'teeth already shown in V1 (b nonconstant gives tang, Jt != 0)')

print('V6 Weitzenboeck consistency of the fields (E_s = R/4 + TT/16 + TT\'/8, TT = X) at orders t^0, t^1')
Fe, be = bg(*BGS[3])
d = data(Fe, be, fixed_volume(seed_varpi(), Fe, be), need_R=True)
ok(d['weitz'] == [0, 0] and d['TTmX'] == [0, 0], 'Weitzenboeck identity and TT = X hold on the closed direction')
d = data(Fe, be, seed_varpi(), dom_extra={(0, 2): x2 * x3}, need_R=True)
ctl(d['TTmX'][1] != 0 or d['weitz'][1] != 0, 'a non-closed direction breaks TT = X or the Weitzenboeck identity at order t')

print('V7 integrated forms (symbolic functions on Sigma)')
b = sp.Function('b', positive=True)(x3, x4); u = sp.Function('u')(x3, x4)
d3f, d4f = sp.Function('d3')(x3, x4), sp.Function('d4')(x3, x4)
lb = sp.log(b)
RS = -2 * (sp.diff(lb, x3, 2) + sp.diff(lb, x4, 2)) / b**2       # scalar curvature of b^2 delta
tangf = 2 * (sp.diff(lb, x3) * sp.diff(u, x3) + sp.diff(lb, x4) * sp.diff(u, x4))   # = D[X] with u = delta a/b^2
div = sp.diff(2 * u * sp.diff(lb, x3), x3) + sp.diff(2 * u * sp.diff(lb, x4), x4)
ok(sp.simplify(tangf - div - u * b**2 * RS) == 0, '2 dlnb.du = div(2u dlnb) + delta a R_Sigma (delta a = b^2 u)')
Jf = d4f * sp.diff(b, x3) - d3f * sp.diff(b, x4)
ok(sp.simplify(Jf - (sp.diff(b * d4f, x3) - sp.diff(b * d3f, x4)) + b * (sp.diff(d4f, x3) - sp.diff(d3f, x4))) == 0,
   'Jt = div(.) - b curl d, so int Jt = -int b curl d')
# R_Sigma check with the Ricci routine on a 2D conformal metric is classical; verify with a concrete b
bb_ = sp.exp(x3**2 / 3 - x3 * x4 / 5)
g2 = sp.diag(bb_**2, bb_**2); gi = g2.inv()
Xs = (x3, x4)
Gam = [[[sum(gi[a, e] * (sp.diff(g2[e, b_], Xs[c_]) + sp.diff(g2[e, c_], Xs[b_]) - sp.diff(g2[b_, c_], Xs[e])) for e in range(2)) / 2
         for c_ in range(2)] for b_ in range(2)] for a in range(2)]
Ric = sp.Matrix(2, 2, lambda b_, d_: sum(sp.diff(Gam[a][b_][d_], Xs[a]) - sp.diff(Gam[a][b_][a], Xs[d_])
                                         + sum(Gam[a][a][e] * Gam[e][b_][d_] - Gam[a][d_][e] * Gam[e][b_][a] for e in range(2))
                                         for a in range(2)))
Rsc = sp.simplify(sum(gi[i, j] * Ric[i, j] for i in range(2) for j in range(2)))
ok(sp.simplify(Rsc - RS.subs(b, bb_).doit()) == 0, 'R_Sigma = -2 b^-2 Lap ln b checked with an explicit Ricci computation')
ctl(sp.simplify(Rsc + RS.subs(b, bb_).doit()) != 0, 'sign control: the opposite sign is rejected')

print('V8 weighted endomorphism datum and the coefficient of the tangential structure')
Ns, nD = sp.symbols('N_s n_D')
Ntot, kX = Ns + 2 - 4 * nD, 1 - nD / 2
coef = sp.expand(Ntot * Q(1, 4) + kX * (-2))
ok(sp.simplify(coef - (Ns - 6) / 4) == 0, 'coefficient of tang in N_tot D[E_s] + kappa_X D[trBB] = (N_tot - 8 kappa_X)/4 = (N_s - 6)/4')
ok(coef.subs(nD, 0) == (Ns - 6) / 4 and sp.solve(coef.subs(nD, 0), Ns) == [6], 'at n_D = 0 it vanishes only at N_s = 6')
ctl(sp.simplify(sp.expand(Ntot * Q(1, 4) + kX * 2) - (Ns - 6) / 4) != 0, 'sign control: + kappa_X tr(BB)... rejected')
ok(sp.simplify(Ntot.subs({Ns: 6, nD: 2})) == 0 and kX.subs(nD, 2) == 0, '(6,2): N_tot = kappa_X = 0 (recorded)')

print('V9 fixed-area witness (review-r1 Finding 1): the added term is the unique x1-vanishing term; teeth')
for k, p in enumerate(BGS):
    Fe, be = bg(*p)
    F0_, b0_, b3_ = sp.Rational(p[0]), sp.Rational(p[2]), sp.Rational(p[3])
    v0 = fixed_volume([0, 0, 0, sp.Rational(1, 2) * r2 * (1 + x3)], Fe, be)
    s_ = sp.Symbol('s')
    h_exact = -sp.integrate(Fe.subs(x1, s_) * (s_**2 + x2**2), (s_, 0, x1)) / (2 * be)
    lam = sp.Symbol('lam')
    h_ser = sp.expand(sp.series(h_exact.subs({x1: lam * x1, x2: lam * x2, x3: lam * x3, x4: lam * x4}), lam, 0, 4)
                      .removeO().subs(lam, 1))
    ok(sp.expand(v0[1] - h_ser) == 0, 'bg %d: fixed_volume adds exactly the x-degree <= 3 Taylor part of '
       'h = -(2b)^-1 int_0^x1 F(s^2+x2^2)(s^2+x2^2) ds (the unique term vanishing at x1 = 0)' % k)
    ok(sp.expand(h_exact.subs(x1, 0)) == 0 and sp.simplify(sp.diff(h_exact, x1) * be + Fe * r2 / 2) == 0,
       'bg %d: h vanishes at x1 = 0 and solves b d_1 h = -F r^2/2 (delta rho = 0) exactly' % k)
    d = data(Fe, be, v0)
    ok(not d['drho'] and d['da'] == 0 and d['DX'] == 0 and d['DE'] == -b3_ / F0_**2 and d['DE'] != 0,
       'bg %d: stated witness value D[E_s] = -d3b/F(0)^2 = %s holds for the x1-vanishing term' % (k, d['DE']))
    for c_ in (sp.Integer(2), sp.Rational(1, 3)):
        v1 = list(v0); v1[1] = sp.expand(v1[1] + c_ * x2 * x4)
        d1 = data(Fe, be, v1)
        ok(not d1['drho'] and d1['da'] == 0 and d1['DX'] == 0 and sp.simplify(d1['DE'] - d1['Epred']) == 0,
           'bg %d c=%s: adding c*x2*x4 keeps closedness, delta rho = 0, delta a = 0, D[X] = 0 and formula (E)' % (k, c_))
        ctl(d1['DE'] != d['DE'] and d1['DE'] == -b3_ / F0_**2 + c_ * b3_ / (2 * F0_**2),
            'bg %d c=%s: the alternative term changes D[E_s] to %s (d_4 shifted by -c); the wording must fix the term' % (k, c_, d1['DE']))

print('V10 curl d = Delta_perp delta omega_34 on Sigma (review-r1 Finding 3)')
def curl_lap(dw):
    z0 = {x1: 0, x2: 0, x3: 0, x4: 0}
    curl = sum(sp.diff(dw[i][3], X[i], x3) - sp.diff(dw[i][2], X[i], x4) for i in (0, 1))
    lap = sp.diff(dw[2][3], x1, 2) + sp.diff(dw[2][3], x2, 2)
    return sp.expand(curl.subs(z0)), sp.expand(lap.subs(z0))
for k, p in enumerate(BGS):
    Fe, be = bg(*p)
    v = fixed_volume(seed_varpi(), Fe, be)
    dw = [[sp.expand(sp.diff(v[n], X[m]) - sp.diff(v[m], X[n])) for n in range(4)] for m in range(4)]
    cu, la = curl_lap(dw)
    ok(cu == la and la != 0, 'bg %d: d_3 d_4 - d_4 d_3 = Delta_perp dw34 = %s at the origin (closed direction)' % (k, la))
    dwn = [row[:] for row in dw]
    dwn[0][3] = dwn[0][3] + x1 * x3; dwn[3][0] = dwn[3][0] - x1 * x3
    cn, ln_ = curl_lap(dwn)
    ctl(cn != ln_, 'bg %d: a non-closed addition x1 x3 to dw14 breaks the identity (closedness used)' % k)
for c_ in (0, 2):
    Fe, be = bg(*BGS[0])
    v0 = fixed_volume([0, 0, 0, sp.Rational(1, 2) * r2 * (1 + x3)], Fe, be)
    v0[1] = sp.expand(v0[1] + c_ * x2 * x4)
    dw = [[sp.expand(sp.diff(v0[n], X[m]) - sp.diff(v0[m], X[n])) for n in range(4)] for m in range(4)]
    cu, la = curl_lap(dw)
    ok(cu == la == 2, 'fixed-area witness c=%d: curl d = Delta_perp dw34 = 2 (invariant under the c*x2*x4 ambiguity)' % c_)

print('CONTROLS fired=%d dead=%d' % (CTRL, DEAD))
print('VERIFY211 %s (PASS=%d FAIL=%d) time %.1fs' % ('PASS' if FAIL == 0 and DEAD == 0 else 'FAIL', PASS, FAIL, time.time() - T0))
sys.exit(0 if FAIL == 0 and DEAD == 0 else 1)
