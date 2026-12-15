"""Item 215 probe: fit the first-order Sigma data D[Q] of R, R_ii, R_ijij, W, R_Sigma, tau_Omega against the raw
rotation-invariant first-order jet data at the origin, at a fixed rational background (exact arithmetic)."""
import os, sys, time, random
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sympy as sp
import jet215 as J5

T0 = time.time()
X = sp.symbols('x1 x2 x3 x4'); x1, x2, x3, x4 = X
r2 = x1**2 + x2**2
Q = sp.Rational
rng = random.Random(int(os.environ.get('SEED', '215')))


def rq():
    return Q(rng.randint(-9, 9), rng.randint(1, 7))


def seed_varpi(deg=3):
    monos = sorted(sp.itermonomials(X, deg), key=sp.default_sort_key)
    return [sum(rq() * m for m in monos) for _ in range(4)]


def fixed_volume(varpi, Fexpr, bexpr):
    cs = sp.symbols('k0:15')
    monos = [m for m in sorted(sp.itermonomials(X, 2), key=sp.default_sort_key)]
    add = sum(c * x1 * m for c, m in zip(cs, monos))
    v = [sp.sympify(e) for e in varpi]; v[1] = v[1] + add
    dw34 = sp.diff(v[3], x3) - sp.diff(v[2], x4)
    dw12 = sp.diff(v[1], x1) - sp.diff(v[0], x2)
    P = sp.Poly(sp.expand(-(Fexpr * dw34 + bexpr * dw12)), *X)
    eqs = [c for mono, c in P.terms() if sum(mono) <= 2]
    sol = sp.solve(eqs, cs, dict=True)
    return [sp.expand(e.subs(sol[0])) for e in v]


def bg(F0, F1, b0, b3, b4, b33, b34, b44):
    return (F0 + F1 * r2, b0 + b3 * x3 + b4 * x4 + b33 * x3**2 / 2 + b34 * x3 * x4 + b44 * x4**2 / 2)


p = [Q(s) for s in os.environ.get('BG', '1,1/3,1,1/2,-1/3,1/5,-2/7,1/4').split(',')]
Fe, be = bg(*p)
keys = ['w', 'w3', 'w4', 'w33', 'w34', 'w44', 'lap_perp_w', 'd3', 'd4', 'd3_3', 'd3_4', 'd4_4']
targets = ['DR', 'DRii', 'DRijij', 'DW', 'DRS', 'DEs', 'DX', 'Dtau']
rows, vals = [], {t: [] for t in targets}
NS = int(os.environ.get('NS', '16'))
first = None
for s in range(NS):
    v = fixed_volume(seed_varpi(), Fe, be)
    o = J5.all_data(Fe, be, v)
    assert not o['drho']
    jd = J5.jet_data(o, Fe, be)
    assert o['da'] == jd['da']
    if first is None:
        first = o
        print('background values at origin (t^0): R', o['R'][0], 'Rii', o['Rii'][0], 'Rijij', o['Rijij'][0],
              'W', o['W'][0], 'RS', o['RS'][0], 'RSig(pred)', jd['RSig'], 'Es', o['Es'][0], 'X', o['X'][0],
              'tau', o['tau'][0])
        print('Jf0 =', o['Jf0'])
        print('O120 =', o['O120'])
    rows.append([jd[k] for k in keys])
    for t in targets:
        vals[t].append(o[t])
    print('sample', s, 't=%.1fs' % (time.time() - T0), flush=True)
M = sp.Matrix(rows)
print('rank of data matrix', M.rank(), 'of', len(keys))
for t in targets:
    y = sp.Matrix(vals[t])
    sol = M.gauss_jordan_solve(y)
    c = sol[0]
    if sol[1].shape[0]:
        c = c.subs({s_: 0 for s_ in sol[1]})
    print(t, dict(zip(keys, [sp.nsimplify(e) for e in c])))
print('elapsed %.1fs' % (time.time() - T0))
