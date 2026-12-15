"""Item 215 r2 (Finding 2): the independence construction under compact support of d_gamma.

Construction (x^3 version): delta omega_34 = psi + r^2 chi / 2 on a neighbourhood of Sigma, psi and chi of compact
support on Sigma with int chi dx^3 = 0 for every x^4, i.e. chi = d_3 v with v of compact support.  It comes from
varpi_4 = int^{x^3} psi + r^2 v / 2 (plus the fixed-volume completion in varpi_2, a multiple of x^1), so on Sigma
d_3 = 0, d_4 = 2 v, Delta_perp delta omega_34 = 2 chi, delta a = -2 b psi, and
  Y = F^-2 int b * 2 d_3 v = -2 F^-2 int d_3 b * v,   A = -2 F'F^-3 int b psi,   Z = -2 int R_Sigma b psi.
x^4 version (when d_3 b = 0 identically): chi = d_4 v, varpi_3 = -int^{x^4} psi - r^2 v / 2... realised as
d_3 = -2 v, d_4 = 0, Y = -2 F^-2 int d_4 b * v.
Constant b: Y = b F^-2 int (d_3 d_4 - d_4 d_3) = 0 for compact d_gamma (closedness), Z = 0 (R_Sigma = 0).

Part P (pointwise, exact jet arithmetic at the origin on a radial background): the construction realises the stated
d_gamma, Delta_perp delta omega_34, delta a, and Delta_perp dw34 = d_3 d_4 - d_4 d_3 (closedness).
Part G (global, exact symbolic integrals over Sigma with C^2 piecewise-polynomial bumps supported in [-1,1]^2;
the A/Z rank uses 30-digit quadrature).
Usage: python indep215_r2.py   (runtime < 1 min)
"""
import os, sys, time
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sympy as sp
import mpmath as mp
import jet215 as J5

T0 = time.time()
X = sp.symbols('x1 x2 x3 x4'); x1, x2, x3, x4 = X
r2 = x1**2 + x2**2
Q = sp.Rational
PASS = FAIL = CTRL = DEAD = 0


def ok(c, msg):
    global PASS, FAIL
    if c: PASS += 1; print('  ok:', msg)
    else: FAIL += 1; print('  FAIL:', msg)


def ctl(c, msg):
    global CTRL, DEAD
    if c: CTRL += 1; print('  control FIRED:', msg)
    else: DEAD += 1; print('  control DEAD:', msg)


def fixed_volume(varpi, Fexpr, bexpr):
    cs = sp.symbols('k0:15')
    monos = sorted(sp.itermonomials(X, 2), key=sp.default_sort_key)
    v = [sp.sympify(e) for e in varpi]; v[1] = v[1] + sum(c * x1 * m for c, m in zip(cs, monos))
    dw34 = sp.diff(v[3], x3) - sp.diff(v[2], x4)
    dw12 = sp.diff(v[1], x1) - sp.diff(v[0], x2)
    P = sp.Poly(sp.expand(-(Fexpr * dw34 + bexpr * dw12)), *X)
    sol = sp.solve([c for mono, c in P.terms() if sum(mono) <= 2], cs, dict=True)
    assert len(sol) == 1
    return [sp.expand(e.subs(sol[0])) for e in v]


print('P pointwise realisation (exact jets at the origin; local polynomial representatives of psi, v)')
Fe, be = Q(5, 2) + Q(-7, 4) * r2, Q(3, 2) + Q(-4, 3) * x3 + Q(5, 6) * x4 + Q(-1, 4) * x3**2 + Q(3, 5) * x3 * x4 + Q(1, 3) * x4**2
psi = 1 + x3 * x4 - 2 * x4
vloc = Q(1, 2) + x3 - x4**2 + 2 * x3 * x4
b0 = Q(3, 2)
for lab, varpi, d3p, d4p, lp in (
        ('x3 version', [0, 0, 0, sp.integrate(psi, x3) + r2 * vloc / 2], 0, 2 * vloc, 2 * sp.diff(vloc, x3)),
        ('x4 version', [0, 0, -sp.integrate(psi, x4) - r2 * vloc / 2, 0], -2 * vloc, 0, 2 * sp.diff(vloc, x4))):
    w = fixed_volume(varpi, Fe, be)
    o = J5.all_data(Fe, be, w, want_tau=False); jd = J5.jet_data(o, Fe, be)
    at0 = lambda e: sp.sympify(e).subs({x1: 0, x2: 0, x3: 0, x4: 0})
    ok(not o['drho'], '%s: delta rho = 0' % lab)
    ok(jd['d3'] == at0(d3p) and jd['d4'] == at0(d4p), '%s: (d_3, d_4) = (%s, %s) as constructed' % (lab, jd['d3'], jd['d4']))
    ok(jd['lap_perp_w'] == at0(lp) and jd['da'] == -2 * b0 * at0(psi),
       '%s: Delta_perp dw34 = 2 chi = %s, delta a = -2 b psi = %s' % (lab, jd['lap_perp_w'], jd['da']))
    ok(jd['lap_perp_w'] == jd['curl_d'], '%s: closedness Delta_perp dw34 = d_3 d_4 - d_4 d_3 at the point' % lab)

print('G global integrals over Sigma (supp in [-1,1]^2; exact)')
bump = lambda u: (1 - u**2)**3
SQ = lambda f: sp.integrate(sp.integrate(sp.expand(f), (x3, -1, 1)), (x4, -1, 1))
v = bump(x3) * bump(x4) * (1 + x3 / 2)
chi = sp.diff(v, x3)
ok(sp.simplify(sp.integrate(chi, (x3, -1, 1))) == 0, 'int chi dx^3 = 0 for every x^4 (chi = d_3 v, v compact)')
d4 = 2 * sp.integrate(chi.subs(x3, sp.Symbol('s')), (sp.Symbol('s'), -1, x3))
ok(sp.expand(d4 - 2 * v) == 0 and sp.expand(d4.subs(x3, 1)) == 0, 'd_4 = 2 int_{-1}^{x^3} chi = 2 v vanishes at x^3 = 1: '
   'd_gamma has compact support')
F0 = Q(5, 2)
bnc = 3 + x3 + x4**2 / 2
Y = SQ(bnc * 2 * chi) / F0**2
Ypred = -2 * SQ(sp.diff(bnc, x3) * v) / F0**2
Jt = sp.diff(bnc, x3) * d4 - sp.diff(bnc, x4) * 0
ok(Y == Ypred and Y != 0, 'nonconstant b: Y = -2 F^-2 int d_3 b v = %s != 0' % Y)
ok(SQ(Jt) == -SQ(bnc * 2 * chi), 'int Jt = -int b Delta_perp dw34 holds for the compact construction')
bc = Q(3)
ok(SQ(bc * 2 * chi) == 0, 'constant b: Y = 0 on the compact construction')
d3r, d4r = bump(x3) * bump(x4) * (x3 - 2 * x4**2 + 1), bump(x3) * bump(x4) * (3 * x4 + x3 * x4 - 1)
ok(SQ(bc * (sp.diff(d4r, x3) - sp.diff(d3r, x4))) == 0, 'constant b: Y = b F^-2 int curl d = 0 for a generic compact d_gamma')
bx4 = 3 + x4 + x4**2 / 2
chi4 = sp.diff(v, x4)
ok(SQ(bx4 * 2 * chi) == 0 and SQ(bx4 * 2 * chi4) == -2 * SQ(sp.diff(bx4, x4) * v) != 0,
   'd_3 b = 0: the x3 construction gives Y = 0, the swapped one (chi = d_4 v) gives Y = -2 int d_4 b v != 0')
print('G teeth')
chi_bad = v
d4_bad = 2 * sp.integrate(chi_bad.subs(x3, sp.Symbol('s')), (sp.Symbol('s'), -1, x3))
ctl(sp.simplify(d4_bad.subs(x3, 1)) != 0, 'without int chi dx^3 = 0 (chi = v) d_4 does not vanish for x^3 >= 1 '
    '(leaves the compact-support class)')
ctl(SQ(sp.diff(bnc, x3) * d4_bad) != -SQ(bnc * 2 * chi_bad),
    'without it, int Jt = -int b Delta_perp dw34 fails on the square (boundary term b d_4 at x^3 = 1)')
ctl(SQ(bc * 2 * chi_bad) != 0, 'without it, constant b would give Y = 2 b F^-2 int chi != 0')
ctl(SQ(bx4 * 2 * chi) == 0, 'the unswapped construction is blind when d_3 b = 0 (swap needed)')
print('G independence of (A, Y, Z): 30-digit quadrature, F1 != 0, R_Sigma nonconstant')
mp.mp.dps = 30
F1 = Q(-7, 4)
bf = lambda a, c: 3 + a + c**2 / 2
lnb = sp.log(bnc)
RS = sp.lambdify((x3, x4), sp.simplify(-2 * (sp.diff(lnb, x3, 2) + sp.diff(lnb, x4, 2)) / bnc**2), 'mpmath')
ok(abs(RS(0, 0) - RS(sp.Rational(1, 2), sp.Rational(1, 2))) > mp.mpf('1e-3'), 'R_Sigma is not constant on the support')
bumpf = lambda u: (1 - u**2)**3 if abs(u) < 1 else 0
psis = [lambda a, c: bumpf(a) * bumpf(c), lambda a, c: bumpf(a) * bumpf(c) * a, lambda a, c: bumpf(a) * bumpf(c) * c]
quad = lambda f: mp.quad(lambda a: mp.quad(lambda c: f(a, c), [-1, 1]), [-1, 1])
rows = []
for p in psis:
    Aint = -2 * (mp.mpf(F1.p) / F1.q) / (mp.mpf(F0.p) / F0.q)**3 * quad(lambda a, c: bf(a, c) * p(a, c))
    Zint = -2 * quad(lambda a, c: RS(a, c) * bf(a, c) * p(a, c))
    rows.append([Aint, 0, Zint])
rows.append([0, mp.mpf(Y.p) / Y.q, 0])
det3 = lambda m: (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                  + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
sub = [rows[0], rows[1], rows[3]]
ok(abs(det3(sub)) > mp.mpf('1e-4'), 'two psi directions and the chi direction give (A, Y, Z) of rank 3 (|det| = %s)'
   % mp.nstr(abs(det3(sub)), 6))
rows0 = [[0, r[1], r[2]] for r in rows]
ctl(abs(det3([rows0[0], rows0[1], rows0[3]])) < mp.mpf('1e-25'),
    'with F1 = 0 (A column zero) the rank drops: the condition F1 != 0 is needed')
print('checks PASS=%d FAIL=%d | CONTROLS fired=%d dead=%d' % (PASS, FAIL, CTRL, DEAD))
good = FAIL == 0 and DEAD == 0
print('INDEP215-R2', 'PASS' if good else 'FAIL', '(PASS=%d FAIL=%d) elapsed %.1fs' % (PASS, FAIL, time.time() - T0))
sys.exit(0 if good else 1)
