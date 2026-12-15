"""Item 215 spanning verification of the pointwise first-order Sigma formulas at ONE rational background.

At the origin (a point of Sigma) every datum D[Q] = d/dt[sqrt(G_Sigma) Q]|_{t=0} is a linear functional of the
x-degree <= 2 jet of d(varpi); so are the predicted right-hand sides.  The admissible jets (closed, delta rho = 0
through x-degree 2) form a space V whose dimension is computed exactly below.  The script draws fixed-volume cubic
one-forms until their jets span V (exact rank) and checks every formula on each of them; equality on a spanning set
is equality on V, i.e. for EVERY closed fixed-volume first-order direction at this background (exact arithmetic).

Formulas (radial block background F(r^2), b(x3,x4); da = delta a = -2 b dw34; Jt = d_4 d_3 b - d_3 d_4 b;
lpw = Delta_perp dw34; L = Delta_par(delta a/b^2); tang = dlnb.d(delta a/b^2); all at the origin):
  (R)   D[R_G]    = -16 F1 F0^-3 da - 2 Jt / F0^2
  (Rn)  D[R_ijij] = -16 F1 F0^-3 da - 2 b0 lpw / F0^2
  (Ri)  D[R_ii]   = -16 F1 F0^-3 da - Jt / F0^2 - b0 lpw / F0^2 + L/2
  (RS)  D[R_Sigma]= -L                                        (intrinsic curvature of the induced metric)
  (T)   D[tau]    = -D[R_ijij]      (frame-transported J and, as a check, the fixed matrix-index J)
  (E)   D[E_s]    = -4 F1 F0^-3 da + tang/4 - Jt/(2 F0^2)     (item 211)
  (X)   D[X]      = 2 tang                                    (item 211)
  (GC)  D[R_Sigma] = D[R] - 2 D[R_ii] + D[R_ijij]             (Gauss equation at first order)
Usage: BGSET=default|alt BGIDX=0..3 python verify215_span.py      (about 90-120 s each)
"""
import os, sys, time, random
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sympy as sp
import jet215 as J5
from sympy.polys.matrices import DomainMatrix


def qrank(rows_):
    return DomainMatrix([[sp.QQ.convert(e) for e in r] for r in rows_], (len(rows_), len(rows_[0])), sp.QQ).rank()

T0 = time.time()
X = sp.symbols('x1 x2 x3 x4'); x1, x2, x3, x4 = X
r2 = x1**2 + x2**2
Q = sp.Rational
BGS = {'default': [(1, Q(1, 3), 1, Q(1, 2), Q(-1, 3), Q(1, 5), Q(-2, 7), Q(1, 4)),
                   (Q(5, 2), Q(-7, 4), Q(3, 2), Q(-4, 3), Q(5, 6), Q(-1, 2), Q(3, 5), Q(2, 3)),
                   (Q(2, 7), 3, Q(9, 4), Q(7, 5), Q(9, 2), Q(-3, 1), Q(0), Q(5, 3)),
                   (Q(11, 3), Q(1, 9), Q(1, 6), Q(-1, 8), Q(2, 9), Q(4, 1), Q(-5, 2), Q(-1, 7))],
       'alt': [(Q(3, 4), Q(2, 9), Q(7, 3), Q(-5, 4), Q(1, 7), Q(3, 8), Q(-1, 6), Q(-2, 3)),
               (Q(9, 5), Q(-1, 3), Q(4, 7), Q(2, 9), Q(-7, 3), Q(1, 2), Q(5, 4), Q(-4, 9)),
               (Q(13, 6), Q(5, 2), Q(11, 10), Q(-3, 7), Q(8, 5), Q(-6, 5), Q(1, 3), Q(2, 1)),
               (Q(1, 5), Q(-4, 5), Q(5, 3), Q(6, 7), Q(-1, 9), Q(7, 2), Q(-3, 4), Q(1, 8))]}
SET = os.environ.get('BGSET', 'default')
IDX = int(os.environ.get('BGIDX', '0'))
p = BGS[SET][IDX]
rng = random.Random(1000 * IDX + (7 if SET == 'alt' else 0) + int(os.environ.get('SEED', '215')))
print('background set %s index %d: (F0,F1,b0,b3,b4,b33,b34,b44) = %s' % (SET, IDX, p))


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


F0, F1, b0, b3, b4, b33, b34, b44 = [Q(e) for e in p]
Fe = F0 + F1 * r2
be = b0 + b3 * x3 + b4 * x4 + b33 * x3**2 / 2 + b34 * x3 * x4 + b44 * x4**2 / 2
M2 = sorted(sp.itermonomials(X, 2), key=sp.default_sort_key)
PAIRS = [(m, n) for m in range(4) for n in range(m + 1, 4)]


def jetvec(varpi):
    out = []
    for (m, n) in PAIRS:
        e = sp.Poly(sp.expand(sp.diff(varpi[n], X[m]) - sp.diff(varpi[m], X[n])), *X)
        out += [e.coeff_monomial(mm) for mm in M2]
    return out


# exact dimension of V at this background
monos3 = sorted(sp.itermonomials(X, 3), key=sp.default_sort_key)
cs = [[sp.Symbol('c%d_%d' % (k, i)) for i in range(len(monos3))] for k in range(4)]
allc = [c for row in cs for c in row]
vs = [sum(c * m for c, m in zip(cs[k], monos3)) for k in range(4)]
Lrows = jetvec(vs)
dw34s = sp.expand(sp.diff(vs[3], x3) - sp.diff(vs[2], x4)); dw12s = sp.expand(sp.diff(vs[1], x1) - sp.diff(vs[0], x2))
Pc = sp.Poly(sp.expand(-(Fe * dw34s + be * dw12s)), *X)
Crows = [Pc.coeff_monomial(mm) for mm in M2]
MC = sp.Matrix([[sp.diff(e, c) for c in allc] for e in Crows])
ML = sp.Matrix([[sp.diff(e, c) for c in allc] for e in Lrows])
dimV = MC.col_join(ML).rank() - MC.rank()
print('dim V (closed, delta rho = 0 jets of d varpi through x-degree 2) =', dimV)

PASS = FAIL = 0
fails = []
rows = []
rank = 0
n = 0
tau_fixed_checked = 0
while rank < dimV:
    v = fixed_volume(seed_varpi(), Fe, be)
    jv = jetvec(v)
    newrank = qrank(rows + [jv])
    if newrank == rank:
        continue
    rows.append(jv); rank = newrank; n += 1
    mode = 'fixed' if tau_fixed_checked < 3 else 'frame'
    o = J5.all_data(Fe, be, v, tau_mode=mode)
    jd = J5.jet_data(o, Fe, be)
    da, Jt, lpw, L, tang = jd['da'], jd['Jt'], jd['lap_perp_w'], jd['lap_da_b2'], jd['tang']
    base = -16 * F1 / F0**3 * da
    checks = {
        'drho=0': not o['drho'],
        'delta a': o['da'] == da,
        '(R)': sp.simplify(o['DR'] - (base - 2 * Jt / F0**2)) == 0,
        '(Rn)': sp.simplify(o['DRijij'] - (base - 2 * b0 * lpw / F0**2)) == 0,
        '(Ri)': sp.simplify(o['DRii'] - (base - Jt / F0**2 - b0 * lpw / F0**2 + L / 2)) == 0,
        '(RS)': sp.simplify(o['DRS'] + L) == 0,
        '(T)': sp.simplify(o['Dtau'] + o['DRijij']) == 0,
        '(E)': sp.simplify(o['DEs'] - (-4 * F1 / F0**3 * da + tang / 4 - Jt / (2 * F0**2))) == 0,
        '(X)': sp.simplify(o['DX'] - 2 * tang) == 0,
        '(GC)': sp.simplify(o['DRS'] - (o['DR'] - 2 * o['DRii'] + o['DRijij'])) == 0,
        '(W)': sp.simplify(o['DW'] - (o['DRijij'] - o['DRii'] + o['DR'] / 3)) == 0,
    }
    if n == 1:
        bgv = {'Rijij0': o['Rijij'][0], 'Rii0': o['Rii'][0], 'tau0': o['tau'][0], 'RS0': o['RS'][0]}
        bgok = (bgv['Rijij0'] == -8 * F1 / F0**3 and bgv['Rii0'] == -8 * F1 / F0**3 and bgv['tau0'] == 8 * F1 / F0**3
                and sp.simplify(bgv['RS0'] - jd['RSig']) == 0)
        print('background values', bgv, 'expected R_ijij = R_ii = -tau = -8F1/F0^3, R_Sigma = -2 b^-2 lap ln b:', bgok)
        PASS += bgok; FAIL += (not bgok)
    for k, c in checks.items():
        if c:
            PASS += 1
        else:
            FAIL += 1; fails.append((n, k))
    if mode == 'fixed':
        tau_fixed_checked += 1
    if n % 10 == 0:
        print('  %d spanning samples checked, rank %d/%d, t=%.1fs' % (n, rank, dimV, time.time() - T0), flush=True)
print('spanning samples', n, 'rank', rank, '= dim V', dimV, '; tau checked with fixed matrix-index J on',
      tau_fixed_checked, 'of them')
print('checks PASS=%d FAIL=%d' % (PASS, FAIL), fails[:10])
ok = FAIL == 0 and rank == dimV
print('VERIFY215-SPAN', SET, IDX, 'PASS' if ok else 'FAIL', 'elapsed %.1fs' % (time.time() - T0))
sys.exit(0 if ok else 1)
