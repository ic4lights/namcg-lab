"""Item 215: integrated first-order log-order Sigma functionals of the three recorded replicas (exact sympy).

Input: the pointwise first-order Sigma data (verified in verify215_span.py), written in the basis
  da = delta a, tang = dlnb.d(delta a/b^2), Jt = d_4 d_3 b - d_3 d_4 b, lpw = Delta_perp dw34, L = Delta_par(delta a/b^2)
with F0 = F(0), F1 = F'(0) constant along Sigma and b the background value at the point.
Integration over Sigma for compactly supported data (exact identities, recorded in the item-211 paragraph):
  Int L = 0,  Int tang = Z/2 with Z = Int R_Sigma delta a,  Int Jt = -Int b lpw.
Abbreviations: A = F1 F0^-3 Int delta a,  Y = F0^-2 Int b Delta_perp dw34,  Z = Int R_Sigma delta a.
Replica densities (paragraph on content dependence of the logarithmic comparison; units 1/24pi):
  per: abar1 - (N/30)(R_ii - 2 R_ijij)
  cmp: -abar1/2 + kX tau - (N/30)(R_ii - 2 R_ijij)
  fs : cmp + (3/2) abar1_bos - tau
with abar1 = N (R/6 - e) + kX X, N = N_s + 2 - 4 n_D, kX = 1 - n_D/2, abar1_bos = (N_s+2)(R/6 - e) + X.
(R_ii - 2 R_ijij = R_Sigma - 3 W for totally geodesic Sigma; at first order the Gauss equation holds, see (GC).)
"""
import sys
import sympy as sp
sys.dont_write_bytecode = True

da, tang, Jt, lpw, L, F0, F1, b = sp.symbols('da tang Jt lpw L F0 F1 b')
A, Y, Z = sp.symbols('A Y Z')
Ns, nD = sp.symbols('N_s n_D')
base = -16 * F1 / F0**3 * da
D = {
    'R': base - 2 * Jt / F0**2,
    'Rijij': base - 2 * b * lpw / F0**2,
    'Rii': base - Jt / F0**2 - b * lpw / F0**2 + L / 2,
    'RS': -L,
    'tau': -(base - 2 * b * lpw / F0**2),
    'e': -4 * F1 / F0**3 * da + tang / 4 - Jt / (2 * F0**2),
    'X': 2 * tang,
}
D['W'] = D['Rijij'] - D['Rii'] + D['R'] / 3


def integ(expr):
    """linear integration map on the basis (exact identities above)."""
    e = sp.expand(expr)
    out = 0
    for t in sp.Add.make_args(e):
        c = t
        if t.has(L):
            continue                      # total derivative on Sigma
        if t.has(tang):
            out += sp.simplify(t / tang) * Z / 2
        elif t.has(Jt):
            c = sp.simplify(t / Jt)       # c Int Jt = -c Int b lpw ; Y = F0^-2 Int b lpw
            out += -c * F0**2 * Y
        elif t.has(lpw):
            c = sp.simplify(t / (b * lpw))
            out += c * F0**2 * Y
        elif t.has(da):
            c = sp.simplify(t / da)
            out += c * F0**3 / F1 * A
        else:
            raise ValueError(t)
    return sp.expand(out)


I = {k: integ(v) for k, v in D.items()}
for k in ['R', 'Rii', 'Rijij', 'RS', 'W', 'tau', 'e', 'X']:
    print('Int D[%s] =' % k, I[k])
assert I['RS'] == 0 and I['Rii'] == -16 * A and I['tau'] == 16 * A + 2 * Y and I['X'] == Z
assert sp.expand(I['R'] - (-16 * A + 2 * Y)) == 0 and sp.expand(I['Rijij'] - (-16 * A - 2 * Y)) == 0
print('Int D[R_ii - R] = -2Y and Int D[R_ijij] = -16A - 2Y: Y is carried by R and the normal-plane curvature only')

N = Ns + 2 - 4 * nD
kX = 1 - nD / 2
Nb = Ns + 2
abar = N * (I['R'] / 6 - I['e']) + kX * I['X']
abar_b = Nb * (I['R'] / 6 - I['e']) + I['X']
dB = I['Rii'] - 2 * I['Rijij']
per = sp.expand(abar - N / 30 * dB)
cmp_ = sp.expand(-abar / 2 + kX * I['tau'] - N / 30 * dB)
fs = sp.expand(cmp_ + sp.Rational(3, 2) * abar_b - I['tau'])


def coeffs(e):
    return [sp.factor(e.coeff(s)) for s in (A, Y, Z)]


res = {}
for name, e in (('per', per), ('cmp', cmp_), ('fs', fs)):
    res[name] = coeffs(e)
    print('24pi x Int (first-order %s density) = A*(%s) + Y*(%s) + Z*(%s)' % (name, *res[name]))
    assert sp.expand(e - sum(c * s for c, s in zip(res[name], (A, Y, Z)))) == 0

ok = True
# Z coefficients: (6 - N_s)/8, -(6 - N_s)/16, (6 - N_s)/8 for every n_D
ok &= sp.simplify(res['per'][2] - (6 - Ns) / 8) == 0
ok &= sp.simplify(res['cmp'][2] + (6 - Ns) / 16) == 0
ok &= sp.simplify(res['fs'][2] - (6 - Ns) / 8) == 0
print('Z coefficient proportional to (6 - N_s) in all three replicas, independent of n_D:', ok)
# A, Y coefficients
ok &= sp.simplify(res['per'][0] - sp.Rational(4, 5) * N) == 0 and sp.simplify(res['fs'][0] - sp.Rational(4, 5) * N) == 0
ok &= sp.simplify(res['cmp'][0] - (16 * kX - sp.Rational(6, 5) * N)) == 0
ok &= sp.simplify(res['per'][1] + sp.Rational(3, 10) * N) == 0
ok &= sp.simplify(res['cmp'][1] - (2 * kX - N / 20)) == 0
ok &= sp.simplify(res['fs'][1] - (-sp.Rational(3, 10) * N - 2 * nD)) == 0
print('A, Y coefficients as stated:', ok)
# n_D = 0: fs = per
ok &= all(sp.simplify((res['fs'][i] - res['per'][i]).subs(nD, 0)) == 0 for i in range(3))
print('n_D = 0: fixed-state = periodic coefficientwise:', ok)
# (6,2)
at62 = {k: [sp.simplify(c.subs({Ns: 6, nD: 2})) for c in v] for k, v in res.items()}
print('(N_s, n_D) = (6, 2):', at62)
ok &= at62['per'] == [0, 0, 0] and at62['cmp'] == [0, 0, 0] and at62['fs'] == [0, -4, 0]
# independent cross-check: the recorded (6,2) fixed-state density
s62 = sp.expand(sp.Rational(4, 3) * I['R'] + 2 * I['Rii'] - 2 * I['Rijij'] + 2 * I['W'] - 12 * I['e']
                + sp.Rational(3, 2) * I['X'] - I['tau'])
print('recorded (6,2) density 4/3 R + 2 R_ii - 2 R_ijij + 2 W - 12 e + 3/2 X - tau integrates to', s62)
ok &= sp.expand(s62 + 4 * Y) == 0
# split of the completion contacts at (6,2): -(3/2) abar_bos and +tau
cont_E = sp.expand((-sp.Rational(3, 2) * abar_b).subs({Ns: 6}))
cont_O = I['tau']
print('(6,2) completion contacts: uniform E_delta part', cont_E, '; holonomy part', cont_O)
ok &= sp.expand(cont_E - (-16 * A + 2 * Y)) == 0 and sp.expand(cont_O - (16 * A + 2 * Y)) == 0
# Kabat-type contact -(R_Sigma - R_ii) and Donnelly-Wall edge -R_Sigma: no Y, no Z
kab = sp.expand(-(I['RS'] - I['Rii']))
print('Kabat-type contact -(R_Sigma - R_ii):', kab, '; edge density -R_Sigma:', -I['RS'])
ok &= kab == -16 * A and I['RS'] == 0
# where Y vanishes
solY = {k: sp.solve(sp.Eq(res[k][1], 0), Ns) for k in res}
print('Y coefficient vanishes for N_s =', solY)
ok &= solY['per'] == [4 * nD - 2] and solY['cmp'] == [38 - 16 * nD]
# fs Y coefficient is negative for N_s >= 0, n_D >= 0 : -(3/10)(N_s+2) - (4/5) n_D
ok &= sp.simplify(res['fs'][1] - (-sp.Rational(3, 10) * (Ns + 2) - sp.Rational(4, 5) * nD)) == 0
# controls (teeth): a perturbed input must change the outcome
Dbad = dict(D); Dbad['tau'] = D['Rijij']            # wrong sign of tau
Ibad = integ(Dbad['tau'])
ctl1 = sp.expand(sp.Rational(3, 2) * abar_b.subs({Ns: 6}) - Ibad) != -4 * Y
Dbad2 = integ(D['e'] + tang / 4)                   # perturbed tangential coefficient in e
abar_bad = (Ns + 2 - 4 * nD) * (I['R'] / 6 - Dbad2) + kX * I['X']
ctl2 = sp.factor(sp.expand(abar_bad - N / 30 * dB).coeff(Z)) != sp.factor((6 - Ns) / 8)
print('CTRL wrong tau sign breaks the (6,2) value:', ctl1, '| CTRL perturbed e breaks the (6 - N_s) factor:', ctl2)
ok &= ctl1 and ctl2
print('COEFF215', 'PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)
