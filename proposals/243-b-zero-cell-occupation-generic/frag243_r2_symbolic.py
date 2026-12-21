# ============================================================================
# r2 additions (review-r1 Findings 1 and 3; corrections S1 and S3).
# Appended by build243_r2_verify.py before the SUMMARY block of
# verify243_r2_symbolic.py.  Names inherited from the r1 part: sp, mu (real),
# eta (real), t0, t1 (positive), T = t0*t1, Sig = t0/t1 + t1/t0,
# D = (t0^2+1)(t1^2+1), Mmu (n=1 monodromy, sigma=0), closed (closed trace
# form), Pm_pi, Mon_uniform_pi, xx, PI, check, PASS, FAIL.
# ============================================================================
# ==== APPEND CHECKS ====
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
# ==== END APPEND CHECKS ====
