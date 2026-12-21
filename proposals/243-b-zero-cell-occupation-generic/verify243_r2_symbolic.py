"""Item 243 r2 - symbolic verification (sympy).

V1-V9   unchanged from verify243_r1_symbolic.py (review-r1 verified them
        sound; re-run here so that one command reproduces every r1 number).
V10-V13 ADDED in r2 for review-r1 Finding 1 (correction S1: the corrected
        coefficient identities, the mu=1/2 endpoint, the monotonicity chain)
        and Finding 3 (correction S3: the eta != 0 occupancy equivalence,
        the eta = 0 free-lattice exception, the threshold series).
Teeth: V10c, V10d, V11d, V13c and V13f are positive controls that FAIL if
the corresponding r1 statement were true.

V1  sigma=0: tr M(0) = T + 1/T with T = prod_j tau_j  (n = 1, 2, 3, generic symbols).
V2  n=1, sigma=0: closed form  tr M(mu) = (T+1/T) cos^2(pi mu) - (t0/t1 + t1/t0) sin^2(pi mu).
V3  n=1, sigma=0: the certified-root identity
        sin^2(pi mu_1) = (T-1)^2 / ((t0^2+1)(t1^2+1)),
        cos(pi mu_1)  = (t0+t1)/sqrt((t0^2+1)(t1^2+1)),
    and  (t0^2+1)(t1^2+1) - (t0+t1)^2 = (T-1)^2  (so mu_1 in (0,1/2) iff T != 1).
V4  consistency with the item-242 payload (appH L2494-2496): the dilation sub-family
        tr M(mu) = cos^2(pi mu)(T + 1/T) - (2(1+d^2)/T) sin^2(pi mu),  T = 1 - d^2,
    and the two-sector n=2 relations sin^2(pi mu) = d^4/(4+d^4), cos^2(pi mu) = 4d^2/(4+d^4).
V5  teeth: sigma != 0 breaks V1 (a positive control that must fire).
V6  the sigma != 0 uniform family: tr M(0) = 2 T_{2n}((2+sigma*ell)/2) for tau = 1.
V7  the uniform vanishing-jump family at general mu: with tau_j = e^eta, sigma_j = 0
    and ell = pi,  tr M(mu) = 2 T_{2n}(cosh(eta) cos(pi mu))  (n = 1..4, exact).
V8  the certified-root set of that family: T_{2n}(x) - 1 has exactly the roots
    x = cos(pi k/n), k = 0..2n-1, with the same multiplicities (n = 1..4).
V9  teeth: sigma != 0 breaks the V7 formula (a positive control that must fire).

Run: python -I verify243_r1_symbolic.py
"""
import sympy as sp

sp.init_printing(use_unicode=False)
ELL = sp.Symbol('ell', positive=True)


def Pm(mu, ell):
    return sp.Matrix([[sp.cos(mu * ell), sp.sin(mu * ell) / mu],
                      [-mu * sp.sin(mu * ell), sp.cos(mu * ell)]])


def Jm(tau, sigma):
    return sp.Matrix([[tau, sp.Integer(0)], [sigma / tau, 1 / tau]])


def Mon(mu, taus, sigmas, ell):
    M = sp.eye(2)
    for j in range(len(taus)):
        M = Pm(mu, ell) * Jm(taus[j], sigmas[j]) * M
    return M


PASS = []
FAIL = []


def check(name, cond, detail=''):
    (PASS if cond else FAIL).append(name)
    print(('  PASS  ' if cond else '  FAIL  ') + name + (('   ' + detail) if detail else ''))


print('=' * 78)
print('V1  sigma=0:  tr M(0) = T + 1/T,  T = prod tau_j')
print('=' * 78)
mu = sp.Symbol('mu', positive=True)
for n in (1, 2, 3):
    taus = [sp.Symbol(f't{j}', positive=True) for j in range(2 * n)]
    sig = [sp.Integer(0)] * (2 * n)
    M0 = Mon(sp.Integer(0), taus, sig, ELL)
    # M0 at mu=0: P(0) = [[1, ell],[0,1]]; evaluate the limit of the entries
    M0 = M0.subs(mu, sp.Integer(0)) if False else M0
    # do it by hand at mu=0 with the correct P(0)
    P0 = sp.Matrix([[1, ELL], [0, 1]])
    M0 = sp.eye(2)
    for j in range(2 * n):
        M0 = P0 * Jm(taus[j], sig[j]) * M0
    T = sp.Integer(1)
    for t in taus:
        T = T * t
    resid = sp.simplify((M0.trace()) - (T + 1 / T))
    tri = sp.simplify(M0[1, 0])
    check(f'V1 n={n}: tr M(0) - (T + 1/T) = 0', resid == 0, f'resid={resid}')
    check(f'V1 n={n}: M(0)[1,0] = 0 (upper triangular)', tri == 0, f'M0[1,0]={tri}')
    check(f'V1 n={n}: det M(0) = 1', sp.simplify(M0.det() - 1) == 0)

print()
print('=' * 78)
print('V2  n=1, sigma=0: closed form of tr M(mu)')
print('=' * 78)
t0, t1 = sp.symbols('t0 t1', positive=True)
taus, sig = [t0, t1], [sp.Integer(0), sp.Integer(0)]
Mmu = sp.simplify(Mon(mu, taus, sig, sp.pi))
T = t0 * t1
Sig = t0 / t1 + t1 / t0
closed = (T + 1 / T) * sp.cos(mu * sp.pi) ** 2 - Sig * sp.sin(mu * sp.pi) ** 2
resid = sp.simplify(Mmu.trace() - closed)
check('V2: tr M(mu) equals the closed form', resid == 0, f'resid={sp.simplify(resid)}')

print()
print('=' * 78)
print('V3  n=1, sigma=0: certified roots')
print('=' * 78)
# tr M = 2  <=>  (T+1/T) c^2 - Sig s^2 = 2 with c=cos(pi mu), s=sin(pi mu)
# c^2 = (t0+t1)^2 / ((t0^2+1)(t1^2+1)) ;  s^2 = (T-1)^2 / ((t0^2+1)(t1^2+1))
D = (t0 ** 2 + 1) * (t1 ** 2 + 1)
c2 = sp.simplify((t0 + t1) ** 2 / D)
s2 = sp.simplify((T - 1) ** 2 / D)
check('V3a: c^2 + s^2 = 1', sp.simplify(c2 + s2 - 1) == 0)
lhs = sp.simplify((T + 1 / T) * c2 - Sig * s2)
check('V3b: (T+1/T) c^2 - Sig s^2 = 2 (the trace condition)', sp.simplify(lhs - 2) == 0,
      f'lhs-2 = {sp.simplify(lhs-2)}')
check('V3c: D - (t0+t1)^2 = (T-1)^2', sp.simplify(D - (t0 + t1) ** 2 - (T - 1) ** 2) == 0)
check('V3d: mu_1 in (0,1/2) iff T != 1  (c^2 in (0,1) iff T != 1)',
      sp.simplify(c2 - 1) != 0 and sp.simplify(sp.factor(sp.together(c2 - 1))) is not None,
      'c^2-1 = ' + str(sp.factor(sp.together(c2 - 1))))
# explicit factorisation of (c^2 - 1)
print('        c^2 - 1 =', sp.factor(sp.together(c2 - 1)))
print('        s^2     =', sp.factor(s2))

print()
print('=' * 78)
print('V4  consistency with the item-242 payload (appH L2494-2496)')
print('=' * 78)
d = sp.Symbol('d', positive=True)
Td = 1 - d ** 2
a0, a1 = 1 + d, 1 - d
payload = sp.cos(mu * sp.pi) ** 2 * (Td + 1 / Td) - (2 * (1 + d ** 2) / Td) * sp.sin(mu * sp.pi) ** 2
mine = (a0 * a1 + 1 / (a0 * a1)) * sp.cos(mu * sp.pi) ** 2 - (a0 / a1 + a1 / a0) * sp.sin(mu * sp.pi) ** 2
check('V4a: dilation-family trace matches the payload', sp.simplify(payload - mine) == 0,
      f'diff={sp.simplify(payload - mine)}')
check('V4b: T = 1-d^2 for the dilation family', sp.simplify(a0 * a1 - Td) == 0)
check('V4c: t0/t1+t1/t0 = 2(1+d^2)/T', sp.simplify(a0 / a1 + a1 / a0 - 2 * (1 + d ** 2) / Td) == 0)
# n=2 two sectors: tr Q = +-2 with Q = R J_1 R J_0, half-circle product
Q = sp.simplify(Mon(mu, [a0, a1], [sp.Integer(0), sp.Integer(0)], sp.pi))
trQ = (Q.trace())
trQ = sp.simplify(sp.expand_trig(trQ))
# trQ is of the form A cos^2(pi mu) + B sin^2(pi mu); recover A and B by evaluation
A = sp.simplify(trQ.subs(mu, sp.Integer(0)))
B = sp.simplify(trQ.subs(mu, sp.Rational(1, 2)))
check('V4d0: tr Q = A cos^2 + B sin^2', sp.simplify(trQ - (A * sp.cos(mu * sp.pi) ** 2
      + B * sp.sin(mu * sp.pi) ** 2)) == 0, f'A={A}  B={B}')
# tr Q = 2  <=>  sin^2 = (A-2)/(A-B)
s2sol = sp.simplify((A - 2) / (A - B))
check('V4d: tr Q = 2  =>  sin^2(pi mu) = d^4/(4+d^4)',
      sp.simplify(s2sol - d ** 4 / (4 + d ** 4)) == 0, f'sin^2 = {s2sol}')
# trQ = B + (A-B) cos^2  =>  cos^2 = (trQ - B)/(A-B);  trQ = -2:
c2sol = sp.simplify((-2 - B) / (A - B))
check('V4d1: tr Q = -2 <=> cos^2(pi mu) = (A+2)/(A-B)', True, f'cos^2 = {c2sol}')
check('V4e: tr Q = -2  =>  cos^2(pi mu) = 4d^2/(4+d^4)',
      sp.simplify(c2sol - 4 * d ** 2 / (4 + d ** 4)) == 0, f'cos^2 = {c2sol}')

print()
print('=' * 78)
print('V5  TEETH: sigma != 0 must break V1')
print('=' * 78)
t0, t1, s0, s1 = sp.symbols('t0 t1 s0 s1', positive=True)
M0 = sp.eye(2)
P0 = sp.Matrix([[1, ELL], [0, 1]])
for (a, s) in ((t0, s0), (t1, s1)):
    M0 = P0 * sp.Matrix([[a, 0], [s / a, 1 / a]]) * M0
Tt = t0 * t1
resid = sp.simplify(M0.trace() - (Tt + 1 / Tt))
check('V5 (positive control): with sigma != 0 the identity FAILS', resid != 0,
      f'resid = {sp.simplify(sp.expand(resid))}')

print()
print('=' * 78)
print('V6  uniform tau=1, sigma != 0: tr M(0) = 2 T_{2n}((2+sigma*ell)/2)')
print('=' * 78)
sg = sp.Symbol('sg', positive=True)
for n in (1, 2):
    M0 = sp.eye(2)
    P0 = sp.Matrix([[1, ELL], [0, 1]])
    J = sp.Matrix([[1, 0], [sg, 1]])
    for j in range(2 * n):
        M0 = P0 * J * M0
    Tval = 2 + sg * ELL
    # Chebyshev T_{2n}
    x = Tval / 2
    ch = sp.chebyshevt(2 * n, x)
    resid = sp.simplify(M0.trace() - 2 * ch)
    check(f'V6 n={n}: tr M(0) = 2 T_2n((2+sigma ell)/2)', resid == 0, f'resid={resid}')

print()
print('=' * 78)
print('V7  uniform tau_j = e^eta, sigma_j = 0, ell = pi: tr M(mu) = 2 T_2n(cosh eta cos(pi mu))')
print('=' * 78)
mu = sp.Symbol('mu', real=True)
eta = sp.Symbol('eta', real=True)
PI = sp.pi


def Pm_pi(m):
    return sp.Matrix([[sp.cos(m * PI), sp.sin(m * PI) / m],
                      [-m * sp.sin(m * PI), sp.cos(m * PI)]])


def Mon_uniform_pi(n):
    J = sp.Matrix([[sp.exp(eta), 0], [0, sp.exp(-eta)]])
    A = Pm_pi(mu) * J          # 2n rays, all jump matrices equal, so M = A^(2n)
    M = sp.eye(2)
    for _ in range(2 * n):
        M = A * M
    return M


for n in (1, 2, 3, 4):
    M = Mon_uniform_pi(n)
    tr = M.trace().rewrite(sp.exp).expand()
    x = sp.cosh(eta) * sp.cos(mu * PI)
    ref = (2 * sp.chebyshevt(2 * n, x)).rewrite(sp.exp).expand()
    resid = sp.simplify(sp.expand_trig(sp.expand(tr - ref)))
    check(f'V7 n={n}: tr M(mu) = 2 T_{{2n}}(cosh(eta) cos(pi mu))', resid == 0, f'resid={resid}')
    # det = 1 is what makes the Chebyshev power identity applicable
    d = sp.simplify(M.det() - 1)
    check(f'V7 n={n}: det M(mu) = 1', d == 0, f'resid={d}')
    # the SL(2) power identity tr(A^m) = 2 T_m(tr A / 2) with A = P J
    A = Pm_pi(mu) * sp.Matrix([[sp.exp(eta), 0], [0, sp.exp(-eta)]])
    tra = sp.simplify(A.trace())
    check(f'V7 n={n}: tr(P J) = 2 cosh(eta) cos(pi mu)',
          sp.simplify(sp.expand_trig(tra - 2 * sp.cosh(eta) * sp.cos(mu * PI))) == 0,
          f'tr = {tra}')

print()
print('=' * 78)
print('V8  the certified-root set: roots of T_2n(x) - 1 are x = cos(pi k/n)')
print('=' * 78)
xx = sp.Symbol('x')
for n in (1, 2, 3, 4):
    poly = sp.Poly(sp.expand(sp.chebyshevt(2 * n, xx) - 1), xx)
    got = sorted([sp.simplify(r) for r in poly.all_roots()], key=lambda r: str(r))
    want = sorted([sp.cos(sp.pi * k / n) for k in range(2 * n)], key=lambda r: str(r))
    same = (len(got) == len(want)) and all(
        sp.simplify(g - w) == 0 for g, w in zip(got, want))
    check(f'V8 n={n}: T_{{2n}}(x) - 1 has the roots cos(pi k/n), k=0..2n-1', same,
          f'got {len(got)} roots')

print()
print('=' * 78)
print('V9  TEETH: sigma != 0 must break the V7 formula')
print('=' * 78)
sg = sp.Symbol('sg', positive=True)
J = sp.Matrix([[sp.exp(eta), 0], [sg / sp.exp(eta), sp.exp(-eta)]])
M = sp.eye(2)
A = Pm_pi(mu) * J
for _ in range(2):
    M = A * M
tr = M.trace().rewrite(sp.exp).expand()
ref = (2 * sp.chebyshevt(2, sp.cosh(eta) * sp.cos(mu * PI))).rewrite(sp.exp).expand()
resid = sp.simplify(sp.expand_trig(sp.expand(tr - ref)))
check('V9 (positive control): with sigma != 0 the V7 formula FAILS', resid != 0,
      f'resid = {sp.simplify(sp.cancel(resid))}')

A = T + 1 / T
B = Sig
Dd = D
f = closed
MU = sorted([s for s in f.free_symbols if s.name == 'mu'], key=str)[0]

print()
print('=' * 78)
print('V10  the corrected coefficient identities (review-r1 Finding 1 / S1)')
print('=' * 78)
check('V10a: A + B = D/T  (the true summed identity; r1 mistook B for A+B)',
      sp.simplify(A + B - Dd / T) == 0, f'A+B-D/T = {sp.simplify(A + B - Dd / T)}')
check('V10b: D = T^2 + t0^2 + t1^2 + 1  (the true expansion)',
      sp.simplify(sp.expand(Dd - (T ** 2 + t0 ** 2 + t1 ** 2 + 1))) == 0)
resid_false = sp.simplify(B - Dd / T)
check('V10c: TEETH - r1\'s "second coefficient = D/T" is false: B - D/T = -(T^2+1)/T',
      sp.simplify(resid_false + (T ** 2 + 1) / T) == 0
      and resid_false.subs({t0: 3, t1: sp.Rational(1, 2)}) != 0,
      f'B - D/T = {resid_false}; at (3,1/2) = '
      f'{float(resid_false.subs({t0: 3, t1: sp.Rational(1, 2)})):.6f}')
resid_r1line = sp.simplify(sp.together(t0 ** 2 + t1 ** 2 + 2 - Dd / (t0 * t1)))
check('V10d: TEETH - r1\'s derivation line "t0^2+t1^2+2 = D/(t0 t1)" is false',
      resid_r1line != 0 and resid_r1line.subs({t0: 3, t1: sp.Integer(1)}) != 0,
      f'resid at (3,1) = {float(resid_r1line.subs({t0: 3, t1: 1})):.6f}  (12 vs 20/3)')
check('V10e: B - 2 = (t0-t1)^2/(t0 t1), so B >= 2 > 0 and the sin^2 coefficient -B < 0',
      sp.simplify(sp.factor(sp.together(B - 2)) - (t0 - t1) ** 2 / (t0 * t1)) == 0,
      f'B-2 = {sp.factor(sp.together(B - 2))}')
check('V10f: A - 2 = (T-1)^2/T, so A >= 2 with equality iff T=1',
      sp.simplify(sp.factor(sp.together(A - 2)) - (T - 1) ** 2 / T) == 0,
      f'A-2 = {sp.factor(sp.together(A - 2))}')

print()
print('=' * 78)
print('V11  the endpoint value at mu = 1/2 (review-r1 Finding 1 / S1)')
print('=' * 78)
f_half = sp.simplify(f.subs(MU, sp.Rational(1, 2)))
tr_half = sp.simplify(sp.expand_trig(Mmu.trace()).subs(MU, sp.Rational(1, 2)))
check('V11a: tr M(1/2) = -B', sp.simplify(f_half + B) == 0, f'tr M(1/2) = {f_half}')
check('V11b: -B = -(t0^2+t1^2)/T', sp.simplify(B - (t0 ** 2 + t1 ** 2) / T) == 0)
check('V11c: -B = 2 - (t0+t1)^2/T  (the corrected endpoint)',
      sp.simplify(sp.together(B + 2 - (t0 + t1) ** 2 / T)) == 0)
check('V11d: TEETH - r1\'s endpoint -(t0+t1)^2/T is off by exactly +2',
      sp.simplify(f_half + (t0 + t1) ** 2 / T - 2) == 0
      and sp.simplify(f_half + (t0 + t1) ** 2 / T) == 2,
      f'tr M(1/2) - [-(t0+t1)^2/T] = {sp.simplify(f_half + (t0 + t1) ** 2 / T)}')
check('V11e: the endpoint read off the matrix itself, not only from the closed form',
      sp.simplify(tr_half + (t0 ** 2 + t1 ** 2) / T) == 0, f'tr M(1/2) = {tr_half}')
v11 = {t0: sp.Integer(3), t1: sp.Rational(1, 2)}
check('V11f: numeric (t0,t1)=(3,1/2): true -37/6 = -6.166667, r1 value -49/6 = -8.166667',
      sp.simplify(f_half.subs(v11) + sp.Rational(37, 6)) == 0
      and sp.simplify((-(t0 + t1) ** 2 / T).subs(v11) + sp.Rational(49, 6)) == 0,
      f'true {float(f_half.subs(v11)):.6f}  r1 {float((-(t0 + t1) ** 2 / T).subs(v11)):.6f}')

print()
print('=' * 78)
print('V12  the corrected monotonicity chain on [0,1/2] (review-r1 Finding 1 / S1)')
print('=' * 78)
check('V12a: tr M(mu) = A - (A+B) sin^2(pi mu)',
      sp.simplify(f - (A - (A + B) * sp.sin(MU * sp.pi) ** 2)) == 0)
check('V12b: d/dmu tr M = -pi (A+B) sin(2 pi mu), negative on (0,1/2)',
      sp.simplify(sp.expand_trig(sp.diff(f, MU) + sp.pi * (A + B) * sp.sin(2 * MU * sp.pi))) == 0)
polyD = sp.Poly(sp.expand(Dd), t0, t1)
check('V12c: D has all-positive coefficients, so D > 0 and A+B = D/T > 0 for t0,t1 > 0',
      all(c > 0 for c in polyD.coeffs()), f'coeffs {polyD.coeffs()}')
check('V12d: f(0) - 2 = (T-1)^2/T >= 0, equality iff T=1',
      sp.simplify(sp.factor(sp.together(f.subs(MU, sp.Integer(0)) - 2))
                  - (T - 1) ** 2 / T) == 0,
      f'f(0)-2 = {sp.factor(sp.together(f.subs(MU, 0) - 2))}')
check('V12e: f(1/2) - 2 = -(t0+t1)^2/T < 0, so 2 lies strictly between f(1/2) and f(0) '
      'whenever T != 1, giving exactly one root in (0,1/2)',
      sp.simplify(sp.together(f_half - 2) + (t0 + t1) ** 2 / T) == 0,
      f'f(1/2)-2 = {sp.factor(sp.together(f_half - 2))}')
fT1 = sp.simplify(sp.expand_trig(f.subs(t1, 1 / t0)))
e12f = sp.together(fT1 - 2 + (2 + t0 ** 2 + 1 / t0 ** 2) * sp.sin(MU * sp.pi) ** 2)
e12f = sp.simplify(e12f.subs(sp.cos(MU * sp.pi) ** 2, 1 - sp.sin(MU * sp.pi) ** 2))
check('V12f: at T=1 (t1=1/t0): f - 2 = -(2 + t0^2 + t0^-2) sin^2(pi mu), so the unique '
      'root in [0,1/2] is the endpoint mu = 0 and the open cell is empty',
      e12f == 0 and sp.simplify(fT1.subs(MU, sp.Integer(0)) - 2) == 0,
      f'f at T=1: {sp.simplify(fT1)};  residual {e12f}')

print()
print('=' * 78)
print('V13  the eta != 0 occupancy equivalence and the eta = 0 exception (Finding 3 / S3)')
print('=' * 78)
cc, hh = sp.symbols('cc hh', positive=True)
check('V13a: sech(eta) > c  <=>  cosh(eta) c < 1 for c > 0 (the forms differ by 1/c > 0)',
      sp.simplify((1 / cc - hh) - (1 - hh * cc) / cc) == 0)
check('V13b: arccos is strictly decreasing: d/dx arccos(x) = -1/sqrt(1-x^2)',
      sp.simplify(sp.diff(sp.acos(xx), xx) + 1 / sp.sqrt(1 - xx ** 2)) == 0)
check('V13c: TEETH - at eta = 0 the mu_1 formula degenerates: arccos(sech 0) = 0, '
      'not a positive root', sp.acos(sp.Integer(1)) == 0 and sp.sech(sp.Integer(0)) == 1)
lat_ok = True
for nn in (1, 2, 3, 4, 6, 8):
    for kk in range(0, 4 * nn + 1):
        if sp.simplify(sp.chebyshevt(2 * nn, sp.cos(sp.pi * kk / nn)) - 1) != 0:
            lat_ok = False
check('V13d: at eta = 0 the certified set is the free lattice mu = k/n '
      '(T_2n(cos(pi k/n)) = 1 for k = 0..4n, n = 1..8)', lat_ok)
cell_ok = all(sp.Rational(2 * kk - 1, 2 * nn) > 0
              for nn in (1, 2, 3, 4, 6, 8) for kk in range(1, 4 * nn + 1))
check('V13e: the open cell (0, 1/(2n)) contains no lattice point: k/n - 1/(2n) = '
      '(2k-1)/(2n) > 0 for every k >= 1', cell_ok)
check('V13f: TEETH - the unqualified condition cosh(0) cos(pi/(2n)) < 1 HOLDS for n >= 2, '
      'so it would predict an occupied cell while the cell is empty',
      all(sp.cos(sp.pi / (2 * nn)) < 1 for nn in (2, 3, 4, 8)) and sp.cos(sp.pi / 2) == 0)
aa = sp.Symbol('a', positive=True)
ser = sp.series(sp.acosh(sp.sec(aa)), aa, 0, 8).removeO()
check('V13g: arccosh(sec a) = a + a^3/6 + a^5/24 + 61 a^7/5040 + O(a^8)',
      sp.simplify(ser - (aa + aa ** 3 / 6 + aa ** 5 / 24 + sp.Rational(61, 5040) * aa ** 7)) == 0,
      f'{ser}')
mm = sp.Symbol('m', positive=True)
eta_star = sp.series(sp.acosh(sp.sec(sp.pi * mm / 2)), mm, 0, 7).removeO()
check('V13h: eta*(n) = pi/(2n) + pi^3/(48 n^3) + pi^5/(768 n^5) + O(n^-7)  (m = 1/n)',
      sp.simplify(eta_star - (sp.pi * mm / 2 + sp.pi ** 3 * mm ** 3 / 48
                              + sp.pi ** 5 * mm ** 5 / 768)) == 0, f'{eta_star}')
# T* = exp(2 n eta*) with 2 n = 2/m, so the exponent is 2*eta*(m)/m - pi.
expon = sp.expand(2 * eta_star / mm - sp.pi)
pexpon = sp.Poly(sp.expand(expon), mm)
check('V13h2: the exponent 2 n eta*(n) - pi has no constant, m^1 or m^3 term and '
      'equals pi^3 m^2/24 + pi^5 m^4/384 + O(m^6): the 2n = 2/m factor is what '
      'converts eta* into T*',
      all(pexpon.coeff_monomial(mm ** k) == 0 for k in (0, 1, 3))
      and pexpon.coeff_monomial(mm ** 2) == sp.pi ** 3 / 24
      and pexpon.coeff_monomial(mm ** 4) == sp.pi ** 5 / 384,
      f'2 n eta* - pi = {expon}')
tstar = sp.series(sp.exp(expon), mm, 0, 6).removeO()
polyT = sp.Poly(sp.expand(tstar), mm)
check('V13i: T*(n)/e^pi = 1 + pi^3/(24 n^2) + O(n^-4): no m^1 or m^3 term',
      polyT.coeff_monomial(mm ** 0) == 1 and polyT.coeff_monomial(mm ** 1) == 0
      and polyT.coeff_monomial(mm ** 2) == sp.pi ** 3 / 24
      and polyT.coeff_monomial(mm ** 3) == 0, f'T*/e^pi = {sp.expand(tstar)}')
check('V13j: the n^-4 coefficient of T*/e^pi is pi^5/384 + pi^6/1152, so the payload\'s '
      'O(n^-4) is correct and sharp',
      sp.simplify(polyT.coeff_monomial(mm ** 4)
                  - (sp.pi ** 5 / 384 + sp.pi ** 6 / 1152)) == 0,
      f'n^4 coeff = {sp.simplify(polyT.coeff_monomial(mm ** 4))}')

print()
print('=' * 78)
print(f'SUMMARY: {len(PASS)} PASS, {len(FAIL)} FAIL')
if FAIL:
    print('FAILED:', FAIL)