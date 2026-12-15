"""Item 215 verification: hypotheses, teeth, witnesses, edge/extrinsic statements (exact rational arithmetic).

The pointwise formulas themselves are proved per background on a spanning set by verify215_span.py; this script
shows which hypotheses each formula uses (controls that must FIRE), realises the three integrated functionals
independently, and checks the edge and extrinsic statements.  Runtime about 2-3 min.
"""
import os, sys, time, random
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sympy as sp
import jet211 as jt
import jet215 as J5

T0 = time.time()
X = sp.symbols('x1 x2 x3 x4'); x1, x2, x3, x4 = X
r2 = x1**2 + x2**2
Q = sp.Rational
PASS = FAIL = CTRL = DEAD = 0
SEED = int(os.environ.get('VERIFY_SEED', '215'))
rng = random.Random(SEED)
print('seed', SEED)


def ok(c, msg):
    global PASS, FAIL
    if c: PASS += 1; print('  ok:', msg)
    else: FAIL += 1; print('  FAIL:', msg)


def ctl(c, msg):
    global CTRL, DEAD
    if c: CTRL += 1; print('  control FIRED:', msg)
    else: DEAD += 1; print('  control DEAD:', msg)


def rq():
    return Q(rng.randint(-9, 9), rng.randint(1, 7))


def seed_varpi(deg=3):
    monos = sorted(sp.itermonomials(X, deg), key=sp.default_sort_key)
    return [sum(rq() * m for m in monos) for _ in range(4)]


def fixed_volume(varpi, Fexpr, bexpr):
    cs = sp.symbols('k0:15')
    monos = sorted(sp.itermonomials(X, 2), key=sp.default_sort_key)
    add = sum(c * x1 * m for c, m in zip(cs, monos))
    v = [sp.sympify(e) for e in varpi]; v[1] = v[1] + add
    dw34 = sp.diff(v[3], x3) - sp.diff(v[2], x4)
    dw12 = sp.diff(v[1], x1) - sp.diff(v[0], x2)
    P = sp.Poly(sp.expand(-(Fexpr * dw34 + bexpr * dw12)), *X)
    eqs = [c for mono, c in P.terms() if sum(mono) <= 2]
    sol = sp.solve(eqs, cs, dict=True)
    assert len(sol) == 1
    return [sp.expand(e.subs(sol[0])) for e in v]


def bg(F0, F1, b0, b3, b4, b33, b34, b44):
    return (F0 + F1 * r2, b0 + b3 * x3 + b4 * x4 + b33 * x3**2 / 2 + b34 * x3 * x4 + b44 * x4**2 / 2)


BGS = [(Q(5, 2), Q(-7, 4), Q(3, 2), Q(-4, 3), Q(5, 6), Q(-1, 2), Q(3, 5), Q(2, 3)),
       (Q(3, 4), Q(2, 9), Q(7, 3), Q(-5, 4), Q(1, 7), Q(3, 8), Q(-1, 6), Q(-2, 3))]


def preds(o, jd):
    F0, F1, b0 = jd['F0'], jd['F1'], jd['b0']
    base = -16 * F1 / F0**3 * jd['da']
    return {'R': (o['DR'], base - 2 * jd['Jt'] / F0**2),
            'Rn': (o['DRijij'], base - 2 * b0 * jd['lap_perp_w'] / F0**2),
            'Ri': (o['DRii'], base - jd['Jt'] / F0**2 - b0 * jd['lap_perp_w'] / F0**2 + jd['lap_da_b2'] / 2),
            'RS': (o['DRS'], -jd['lap_da_b2']),
            'T': (o['Dtau'], -o['DRijij'])}


def holds(o, jd):
    return {k: sp.simplify(a - b) == 0 for k, (a, b) in preds(o, jd).items()}


print('V1 formulas on fixed-volume closed directions (spot check; full proof per background in verify215_span.py)')
for k, p in enumerate(BGS):
    Fe, be = bg(*p)
    v = fixed_volume(seed_varpi(), Fe, be)
    o = J5.all_data(Fe, be, v); jd = J5.jet_data(o, Fe, be)
    h = holds(o, jd)
    ok(all(h.values()) and not o['drho'], 'bg %d: (R) (Rn) (Ri) (RS) (T) %s' % (k, h))
    ctl(jd['Jt'] != 0 and jd['lap_perp_w'] != 0 and jd['tang'] != 0 and jd['lap_da_b2'] != 0,
        'bg %d: Jt, Delta_perp dw34, tang, Delta_par(da/b^2) all nonzero (every term exercised)' % k)

print('V2 teeth: hypotheses used by each formula')
Fe, be = bg(*BGS[0])
v_free = seed_varpi()
o = J5.all_data(Fe, be, v_free); jd = J5.jet_data(o, Fe, be)
h = holds(o, jd)
ok(len(o['drho']) > 0, 'delta rho != 0 on the unconstrained direction')
ctl(not h['R'], '(R) fails without delta rho = 0 (the Delta_par cancellation uses it)')
ctl(not h['Rn'], '(Rn) fails without delta rho = 0 (normal block rescaled by +2 dw34/b uses it)')
ok(h['RS'], '(RS) holds without delta rho = 0 (intrinsic curvature sees only dw34 on Sigma)')
v = fixed_volume(seed_varpi(), Fe, be)
o = J5.all_data(Fe, be, v, dom_extra={(0, 2): x2 * x3 + x1 * x4, (1, 3): x1 * x3}); jd = J5.jet_data(o, Fe, be)
h = holds(o, jd)
ctl(not h['R'], '(R) fails for a non-closed delta omega (closedness gives curl d = Delta_perp dw34)')
Fnr = Fe + x1 / 3
v = fixed_volume(seed_varpi(), Fnr, be)
o = J5.all_data(Fnr, be, v); jd = J5.jet_data(o, Fnr, be)
h = holds(o, jd)
ctl(not (h['R'] and h['Rn'] and h['T']), 'formulas fail on the non-radial background F += x1/3: %s' % h)
ctl(sp.simplify(o['DRijij'] - (-16 * jd['F1'] / jd['F0']**3 * jd['da'])) != 0 or jd['lap_perp_w'] == 0,
    'arithmetic control: dropping the lpw term of (Rn) is rejected')

print('V3 the holonomy datum does not depend on the choice of unit rotation generator J')
Fe, be = bg(*BGS[1])
v = fixed_volume(seed_varpi(), Fe, be)
o1 = J5.all_data(Fe, be, v, tau_mode='frame'); o2 = J5.all_data(Fe, be, v, tau_mode='fixed')
ok(o1['Dtau'] == o2['Dtau'] and o1['tau'][0] == o2['tau'][0], 'frame-transported J and fixed matrix-index J give the same '
   'tau and D[tau] (%s)' % o1['Dtau'])
ctl(o1['Dtau'] != 0, 'D[tau] nonzero on this direction (test not vacuous)')
rec = lambda o_, i: (o_['RS'][i] - 2 * o_['W'][i] + 4 * (o_['R'][i] / 6 - o_['Es'][i]) + o_['X'][i] / 2)
Drec = sp.simplify(o1['DRS'] - 2 * o1['DW'] + 4 * (o1['DR'] / 6 - o1['DEs']) + o1['DX'] / 2)
ok(sp.simplify(o1['tau'][0] - rec(o1, 0)) == 0 and sp.simplify(o1['Dtau'] - Drec) == 0,
   'consistency with the recorded sampled relation tau = R_Sigma - 2W + (a_1^v - X/2), a_1^v = 4(R/6 - E_s) + X, '
   'at t^0 and for the first-order datum')

print('V4 induced metric on Sigma stays conformally flat at first order; extrinsic curvature is first order')
J = jt.Jets([])
f, bb, omb = jt.background(J, Fe, be)
dom = jt.d_of_oneform(J, v)
om, Th, G, Gi, rho = jt.fields(J, omb, dom)
restr = lambda p_: {m: c for m, c in p_.items() if m[0] == 0 and m[1] == 0 and m[4] == 1}
ok(restr(G[2][3]) == {} and restr(J.trunc(G[2][2] - G[3][3])) == {},
   'first-order delta G_34 = 0 and delta G_33 = delta G_44 on Sigma through x-degree 2 (h conformally flat)')
ok(all(m[4] == 0 for m in rho.monoms()), 'rho unchanged at first order (so any edge weight w(rho) is unchanged)')
Gam = J5.christoffel(J, G, Gi)
k0 = [J.K.to_sympy(J.at(Gam[i][a][c], 0)) for i in (0, 1) for a in (2, 3) for c in (2, 3)]
k1 = [J.K.to_sympy(J.at(Gam[i][a][c], 1)) for i in (0, 1) for a in (2, 3) for c in (2, 3)]
ok(all(e == 0 for e in k0), 'background: Gamma^i_ab = 0 on Sigma (totally geodesic)')
ctl(any(e != 0 for e in k1), 'first order: Gamma^i_ab != 0 (extrinsic curvature is O(t), so k^2 terms are O(t^2))')

print('V5 realisation of the functionals independently: dw34 = psi(x3,x4) + r^2 chi(x3,x4)/2 (varpi_4 = B4), the')
print('   fixed-volume completion adds to varpi_2 a multiple of x1 (it changes dw12 and mixed components, not dw34)')
for p in BGS:
    Fe, be = bg(*p)
    for (psi, chi, lab) in ((1 + x3 * x4, 0, 'psi only'), (0, 1 + x4, 'chi only'), (x3, x3**0, 'psi and chi')):
        sfun = psi + r2 * chi / 2
        w = fixed_volume([0, 0, 0, sp.integrate(sfun, x3)], Fe, be)
        dw34 = sp.expand(sp.diff(w[3], x3) - sp.diff(w[2], x4))
        ok(sp.expand(dw34 - sfun) == 0, '%s: dw34 = psi + r^2 chi/2 exactly after the completion' % lab)
        o = J5.all_data(Fe, be, w); jd = J5.jet_data(o, Fe, be)
        h = holds(o, jd)
        ok(not o['drho'] and all(h.values()), '%s: delta rho = 0 and formulas hold %s' % (lab, h))
        if lab == 'psi only':
            ctl(jd['da'] != 0 and jd['lap_perp_w'] == 0, 'psi realises delta a = %s with Delta_perp dw34 = 0' % jd['da'])
        elif lab == 'chi only':
            ctl(jd['da'] == 0 and jd['lap_perp_w'] != 0, 'chi realises Delta_perp dw34 = %s with delta a = 0'
                % jd['lap_perp_w'])
        else:
            ctl(jd['tang'] != 0, 'psi = x3 on nonconstant b realises tang = %s != 0 (the Z density)' % jd['tang'])

print('V6 fixed-area witness of item 211 (delta a = 0 on Sigma): the (6,2) fixed-state density is pointwise the d-term')
for p in BGS:
    Fe, be = bg(*p)
    v0 = fixed_volume([0, 0, 0, sp.Rational(1, 2) * r2 * (1 + x3)], Fe, be)
    o = J5.all_data(Fe, be, v0); jd = J5.jet_data(o, Fe, be)
    s62 = (Q(4, 3) * o['DR'] + 2 * o['DRii'] - 2 * o['DRijij'] + 2 * o['DW'] - 12 * o['DEs'] + Q(3, 2) * o['DX']
           - o['Dtau'])
    ok(jd['da'] == 0 and o['DX'] == 0, 'witness: delta a = 0 and D[X] = 0 on Sigma')
    F0, b0 = jd['F0'], jd['b0']
    pred = 2 * (jd['Jt'] - b0 * jd['lap_perp_w']) / F0**2
    ok(sp.simplify(s62 - pred) == 0, 'witness: (6,2) fixed-state first-order density = 2 (Jt - b Delta_perp dw34)/F0^2 = %s' % sp.simplify(s62))
    ctl(s62 != 0, 'witness: the (6,2) fixed-state first-order density is nonzero although delta a = 0')

print('V7 the Liouville reading of the kappa_X channel: sqrt(G_Sigma) X = (1/2)|d ln sqrt h|^2 on the background')
for p in BGS:
    Fe, be = bg(*p)
    o = J5.all_data(Fe, be, [0, 0, 0, 0], want_tau=False)
    F0, b0, b3, b4 = [sp.Rational(e) for e in (p[0], p[2], p[3], p[4])]
    lio = sp.Rational(1, 2) * ((2 * b3 / b0)**2 + (2 * b4 / b0)**2)
    ok(sp.simplify(o['s0'] * o['X'][0] - lio) == 0, 'background: sqrt(h) X = (1/2)|d ln sqrt h|^2 = %s' % lio)

print('checks PASS=%d FAIL=%d | CONTROLS fired=%d dead=%d' % (PASS, FAIL, CTRL, DEAD))
good = FAIL == 0 and DEAD == 0
print('VERIFY215', 'PASS' if good else 'FAIL', '(PASS=%d FAIL=%d) elapsed %.1fs' % (PASS, FAIL, time.time() - T0))
sys.exit(0 if good else 1)
