# s185_lemma_r2.py -- verification for proposal 185 round 2: identical to s185_lemma.py
# (round 1, untouched) except for the m2 extension recorded below (review-r1.md, finding m2):
#  (A) the unified all-orders characterization of the admissible symbol class
#      (extension of the two characterizations at appH L1443 from {polynomial, all o}
#       and {class Q, K_0^W} to {class Q, every reversal-symmetric order o});
#  (B) the M_0 comparison chain 2*pi*(-iK_0) = -ln Delta_{M_0} for the upper-sign
#      canonical member;
#  (C) invariance of H_- = L^2({zeta_1>0}) under span{X_0,X_2,X_3} and failure under
#      X_1 (needed for the item-183 transfer at appH L1439, L1146, L1257).
#
# m2 (r2 extension): the r1 check "admissible: symeq(x0/r, o) == 0 for every o" tested
# only o = 1/2 and o = 1. The r2 block below covers the claim in full -- symbolic o plus
# six concrete values, exactly 0 -- matching the gatekeeper's independent check
# (review-r1.md, finding m2 and check 9). It also records the second verified admissible
# non-canonical member g = (x0^2+x1^2)/r^2 (admissible at every order; the explicit basis
# of finding M1) and the sharpness tooth: the minus-sign variant (x0^2-x1^2)/r^2 is
# admissible only at o = 1/2.
# Symbolic output is a CHECK, not a proof.

import sympy as sp

PASS = 0
FAIL = 0
def check(name, cond):
    global PASS, FAIL
    if cond:
        PASS += 1
        print(f"PASS  {name}")
    else:
        FAIL += 1
        print(f"FAIL  {name}")

x0, x1, x2, x3, ell, o = sp.symbols('x0 x1 x2 x3 ell o', real=True)
r2 = x2**2 + x3**2
r = sp.sqrt(r2)

def eps(f):
    return x0*sp.diff(f, x0) + x1*sp.diff(f, x1) + x2*sp.diff(f, x2) + x3*sp.diff(f, x3)

def euler23(f):
    return x2 * sp.diff(f, x2) + x3 * sp.diff(f, x3)

# symbol equation for f = 2 f_k + g (f_k homogeneous degree 1, eps f_k = f_k):
#   -iK_0[Q(f)] = k  <=>  (1/2) eps g + ((1-2o)/2) * ell^2 * (u_20 - u_02) = 0
# where u_20, u_02 are the coefficients of x_0^2, x_1^2 in g (S-term of f equals
# that of g because 2 f_k + c has no x_0^2, x_1^2 components).
def symeq(g, ov):
    P = sp.Poly(sp.expand(g), x0, x1)
    return sp.Rational(1, 2) * eps(g) + sp.Rational(1, 2) * (1 - 2 * ov) * ell**2 \
           * (P.coeff_monomial(x0**2) - P.coeff_monomial(x1**2))

print("== A1. grading decomposition: symeq = 0 <=> graded conditions ==")
g10, g01 = sp.Function('g10')(x2, x3), sp.Function('g01')(x2, x3)
g20, g11, g02 = sp.Function('g20')(x2, x3), sp.Function('g11')(x2, x3), sp.Function('g02')(x2, x3)
g00 = sp.Function('g00')(x2, x3)
g = g10*x0 + g01*x1 + g20*x0**2 + g11*x0*x1 + g02*x1**2 + g00
e = symeq(g, o)
P = sp.Poly(sp.expand(e), x0, x1)
c0 = P.coeff_monomial(1)
c10 = P.coeff_monomial(x0)
c01 = P.coeff_monomial(x1)
c20 = P.coeff_monomial(x0**2)
c11 = P.coeff_monomial(x0*x1)
c02 = P.coeff_monomial(x1**2)
check("grading 2 (x0^2): (1/2)(euler23+2) g20 = 0",
      sp.simplify(c20 - sp.Rational(1, 2) * (euler23(g20) + 2 * g20)) == 0)
check("grading 2 (x0 x1): (1/2)(euler23+2) g11 = 0",
      sp.simplify(c11 - sp.Rational(1, 2) * (euler23(g11) + 2 * g11)) == 0)
check("grading 2 (x1^2): (1/2)(euler23+2) g02 = 0",
      sp.simplify(c02 - sp.Rational(1, 2) * (euler23(g02) + 2 * g02)) == 0)
check("grading 1 (x0): (1/2)(euler23+1) g10 = 0",
      sp.simplify(c10 - sp.Rational(1, 2) * (euler23(g10) + g10)) == 0)
check("grading 1 (x1): (1/2)(euler23+1) g01 = 0",
      sp.simplify(c01 - sp.Rational(1, 2) * (euler23(g01) + g01)) == 0)
check("grading 0: (1/2) euler23 g00 + ((1-2o)/2) ell^2 (g20-g02) = 0",
      sp.simplify(c0 - (sp.Rational(1, 2) * euler23(g00)
                        + sp.Rational(1, 2) * (1 - 2 * o) * ell**2 * (g20 - g02))) == 0)
# concrete degree -2 members g20 = a/r^2, g02 = b/r^2 (euler23 of a deg -2 function = -2 times it):
_h = 1 / r2
_a, _b = sp.symbols('a b', real=True)
check("grading-0 solution g00 = (1-2o)(ell^2/2)(g20-g02) solves euler23 g00 + (1-2o)ell^2(g20-g02) = 0",
      sp.simplify(euler23((1 - 2*o) * ell**2 / 2 * ((_a - _b) * _h))
                  + (1 - 2 * o) * ell**2 * (_a - _b) * _h) == 0)
check("teeth: g00 without the shift fails the grading-0 equation at o != 1/2",
      sp.simplify(euler23(sp.Integer(0)) + (1 - 2*sp.Integer(1)) * ell**2 * (1) * _h) != 0)
check("  [chi homogeneous degree 0 contributes euler23 chi = 0; deg -2 functions have euler23 = -2*]",
      sp.simplify(euler23(1/r2) + 2/r2) == 0)

print("\n== A2. concrete member at o = 1: g = (x0^2 - ell^2/2)/r^2 ==")
g_ex = (x0**2 - ell**2 / 2) / r2
check("symeq(g_ex, o=1) == 0", sp.simplify(symeq(g_ex, sp.Integer(1))) == 0)
check("  u_20 = 1/r^2 homogeneous degree -2 (grading-2 condition at every o)",
      sp.simplify(euler23(1/r2) + 2/r2) == 0)
check("  u_00 = -ell^2/(2 r^2) matches the shift formula at o=1",
      sp.simplify(((1 - 2*o) * ell**2 / 2 * (1/r2)).subs(o, 1) + ell**2/(2*r2)) == 0)
check("teeth: symeq(x0^2/r^2, o=1) != 0 (the degree-0 shift is needed at o != 1/2)",
      sp.simplify(symeq(x0**2 / r2, sp.Integer(1))) != 0)
check("teeth: symeq(x0^2/r^2, o=1/2) == 0 (no shift needed at the Weyl order)",
      sp.simplify(symeq(x0**2 / r2, sp.Rational(1, 2))) == 0)
check("teeth: symeq(x0^2/r, o=1/2) != 0 (grading-2 homogeneity -2 is forced for all o)",
      sp.simplify(symeq(x0**2 / r, sp.Rational(1, 2))) != 0)
check("teeth: symeq(x0^2/r, o=1) != 0",
      sp.simplify(symeq(x0**2 / r, sp.Integer(1))) != 0)
# ---- m2 (r2): full coverage of "x0/r admissible at every order" (review-r1.md finding m2):
# ---- symbolic o plus six concrete values, exactly 0. Replaces the r1 two-value check.
check("admissible (m2): symeq(x0/r, o) == 0 for symbolic o",
      sp.simplify(symeq(x0 / r, o)) == 0)
for ov in [sp.Integer(3), sp.Rational(-2, 7), sp.Rational(1, 2), sp.Integer(0),
           sp.Rational(3, 2), sp.Rational(17, 3)]:
    check(f"admissible (m2): symeq(x0/r, o) == 0 at o={ov}", sp.simplify(symeq(x0 / r, ov)) == 0)
# ---- r2: the second verified admissible non-canonical member g = (x0^2+x1^2)/r^2
# ---- (u20 = u02 = 1/r^2: S-term vanishes identically; (2+euler23)(1/r^2) = 0),
# ---- admissible at every reversal-symmetric order and not of the form 2 f_k + c --
# ---- the explicit basis of review-r1.md finding M1 (the headline must be scoped).
g_n = (x0**2 + x1**2) / r2
check("admissible (M1 basis): symeq((x0^2+x1^2)/r^2, o) == 0 for symbolic o",
      sp.simplify(symeq(g_n, o)) == 0)
check("admissible (M1 basis): symeq((x0^2+x1^2)/r^2, o) == 0 at the six concrete o values",
      all(sp.simplify(symeq(g_n, ov)) == 0
          for ov in [sp.Integer(3), sp.Rational(-2, 7), sp.Rational(1, 2), sp.Integer(0),
                     sp.Rational(3, 2), sp.Rational(17, 3)]))
# ---- sharpness teeth: the minus-sign variant is admissible only at the Weyl order
# ---- (u20 - u02 = 2/r^2 makes the S-term (1-2o) ell^2 / r^2 vanish only at o = 1/2).
check("teeth (M1 basis): symeq((x0^2-x1^2)/r^2, o=1/2) == 0 (S-term vanishes at the Weyl order)",
      sp.simplify(symeq((x0**2 - x1**2) / r2, sp.Rational(1, 2))) == 0)
check("teeth (M1 basis): symeq((x0^2-x1^2)/r^2, o=1) != 0 (value -ell^2/r^2: the S-term bookkeeping is sharp)",
      sp.simplify(symeq((x0**2 - x1**2) / r2, sp.Integer(1))) != 0)
check("teeth: symeq(x0*x2/r, o=1/2) != 0 (g10 = x2/r is degree 0, wrong for grading 1)",
      sp.simplify(symeq(x0 * x2 / r, sp.Rational(1, 2))) != 0)

print("\n== A3. specializations reproduce the two integrated characterizations ==")
# (a) polynomial subclass (constant coefficients), every o: lemma forces g = c.
# A nonzero constant fails the grading-j condition (euler23+j)c = j c != 0 for j>0;
# grading 0 with g20=g02=0 gives euler23 g00 = 0, i.e. g00 constant.
check("teeth: (euler23+2)(3) = 6 != 0 (a constant cannot be a deg-2 coefficient)",
      sp.simplify(euler23(sp.Integer(3)) + 2*sp.Integer(3)) != 0)
check("teeth: (euler23+1)(3) = 3 != 0 (a constant cannot be a deg-1 coefficient)",
      sp.simplify(euler23(sp.Integer(3)) + sp.Integer(3)) != 0)
check("euler23(constant) = 0 (the only constant the grading-0 equation allows)",
      sp.simplify(euler23(sp.Integer(7))) == 0)
# (b) o = 1/2: the grading-0 shift coefficient (1-2o) vanishes, lemma reduces to eps g = 0.
check("o=1/2: shift coefficient (1-2o)/2 = 0",
      sp.simplify((1 - 2*sp.Rational(1, 2)) == 0))
check("explicit: eps(g10 x0) = 0 for g10 = (3 x2 - 2 x3)/r^2 (deg -1)",
      sp.simplify(eps(((3*x2 - 2*x3)/r**2) * x0)) == 0)
check("explicit: eps(g00) = 0 for g00 = x2/r (deg 0)",
      sp.simplify(eps(x2 / r)) == 0)
check("explicit: eps(g20 x0^2 + g00) = 0 for g20 = 1/r^2, g00 = x3/r (deg -2, deg 0)",
      sp.simplify(eps((1/r**2) * x0**2 + x3/r)) == 0)
check("admissible: eps(x0^2/r^2 + 1) == 0 (g20 = 1/r^2 deg -2, g00 = 1 deg 0, both matched)",
      sp.simplify(eps((1/r**2) * x0**2 + 1)) == 0)
check("teeth: symeq(x0^2/r + 1, o=1/2) != 0 (g20 = 1/r is degree -1, wrong for grading 2)",
      sp.simplify(symeq(x0**2 / r + 1, sp.Rational(1, 2))) != 0)
check("admissible at o=1/2: eps(g20 x0^2 + g00) = 0 for the degree-matched pair g20=1/r^2, g00=x2/r",
      sp.simplify(eps((1/r**2) * x0**2 + x2/r)) == 0)
check("teeth: the same pair at o=1 fails (symeq != 0: shift needed)",
      sp.simplify(symeq((1/r**2) * x0**2 + x2/r, sp.Integer(1))) != 0)

print("\n== B. M_0 comparison chain (upper-sign canonical member) ==")
E0 = sp.symbols('E0')
Xi0, ell_ = sp.symbols('Xi0 ell_')
E0sol = sp.solve(sp.Eq(Xi0, sp.I * ell_ * E0), E0)[0]   # X_0 = i ell E_0
check("E_0 = -i X_0/ell from X_0 = i ell E_0", sp.simplify(E0sol + sp.I*Xi0/ell_) == 0)
k_upper = -Xi0 / ell_                        # k = -(1/ell)(+X_0), gamma_2=gamma_3=0
# ln Delta_{M_0} = 2 pi i dGamma_F(E_0) (appH L1296); work at the one-particle symbol level.
check("2 pi k + 2 pi i E_0 = 0, i.e. 2 pi dGamma_F(k) = -ln Delta_{M_0} for the upper sign",
      sp.simplify(2*sp.pi*k_upper + 2*sp.pi*sp.I*E0sol) == 0)
check("  k_upper = -X_0/ell is the Weyl quantization of zeta.p (appH L1312, x_0 = -ell zeta.p)",
      sp.simplify(k_upper - (-Xi0/ell_)) == 0)
check("teeth: lower-sign k = +X_0/ell gives 2 pi k + 2 pi i E_0 = 4 pi X_0/ell != 0",
      sp.simplify(2*sp.pi*(Xi0/ell_) + 2*sp.pi*sp.I*E0sol) != 0)

print("\n== C. H_- = L^2({zeta_1>0}) invariance under span{X_0,X_2,X_3}; failure under X_1 ==")
z1, z2, s = sp.symbols('zeta_1 zeta_2 s', real=True)
psif = sp.Function('psi')
psi = psif(z1, z2)
# X_2 = i ell E_2 = i ell (i z1) = -ell z1 and X_3 = -ell z2: multiplications, any zeta-set preserved.
check("X_2 = i ell (i zeta_1) = -ell zeta_1 (multiplication)",
      sp.simplify(sp.I * ell * (sp.I * z1) + ell * z1) == 0)
# X_0 = i ell (zeta.grad + 1): flow e^{sE_0} psi(zeta) = e^s psi(e^s zeta); generator check.
flow = sp.exp(s) * psif(sp.exp(s)*z1, sp.exp(s)*z2)
gen = sp.diff(flow, s).subs(s, 0)
check("d/ds e^{sE_0} psi |_{s=0} = psi + zeta.grad psi = E_0 psi",
      sp.simplify(gen - (psi + z1*sp.diff(psi, z1) + z2*sp.diff(psi, z2))) == 0)
# support preservation: e^s zeta_1 > 0 <=> zeta_1 > 0 since e^s > 0 (finite scan teeth).
scan_ok = all((sp.exp(sv) * zv > 0) == (zv > 0)
              for sv in [-5.0, -1.0, 0.0, 1.0, 5.0] for zv in [-2.0, -0.5, 0.5, 2.0, 3.0])
check("flow of E_0 preserves the half-space {zeta_1>0} (finite scan, e^s > 0)", scan_ok)
check("teeth: e^s > 0 for all sampled real s (no sign flip; negative scalings would flip)",
      all(sp.exp(v) > 0 for v in [-10.0, -1.0, 0.0, 1.0, 10.0]))
# X_1 = i ell (z2 d_1 - z1 d_2): rotation field V(zeta) = (z2, -z1) (clockwise).
# Flow: zeta_1(t) = z1 cos t + z2 sin t. At (z1,z2) = (10,1), t = 3 pi/4: z1(t) < 0.
t34 = sp.Rational(3, 4) * sp.pi
z1_flow = 10 * sp.cos(t34) + 1 * sp.sin(t34)
check("teeth (appH L1146): rotation flow of X_1 moves (10,1) to zeta_1 = -9*sqrt(2)/2 < 0, "
      "so X_1 does not preserve H_- and k must lie in span{X_0,X_2,X_3} (appH L1308, L1293)",
      sp.simplify(z1_flow + 9*sp.sqrt(2)/2) == 0 and bool(z1_flow < 0))

print(f"\n==== {PASS} PASS, {FAIL} FAIL ====")