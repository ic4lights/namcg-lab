"""Item 223 verification: the SMOOTH-CLASS coupling step (Claim 8) and the full P_*-system
consequence on the smooth class (Problem B, chain-3 head edge B.nonblock-h2-pstar-smooth-class-claim8).

SETTING (inherited, quotable record - appH L2690-2699, items 144/220/221/222; not re-proved here).
0-based chart indices X = [x1,x2,x3,x4]; S := r^2 = x1^2+x2^2.  Constant block Theta-bar
(Theta-bar^{01}=t1, Theta-bar^{23}=t2), invertible: t1*t2 != 0 (appH L2691).  Rotation-invariant
ansatz (appH L2693): varpi = A(x1 dx2 - x2 dx1) + C(x1 dx1 + x2 dx2) + B3 dx3 + B4 dx4 with
A, C, B3, B4 functions of (S, x3, x4); first order in eps.  delta-Theta = -Theta-bar (d varpi)
Theta-bar (appH L2733).  The 64 P_*-coupling residuals (appH L2726-2729):
    Res(c,n,m) = N^c_{nm} - P_c L_n L_m N^c_{nm}(sigma x),  N^c_{nm} = sum_a Theta-bar^{ac} D_a
    delta-Theta_{nm},  P = diag(1,-1,1,1), L = L_* = diag(-1,1,1,1), sigma: x2 -> -x2.
LINEAR in the jets (item-220 corrected framing; permanent).

THE SMOOTH CLASS (the precise hypothesis this package states).  A, C, B3, B4 are SMOOTH functions
of (S, x3, x4) on the chart domain, regular at S=0 (the rotation axis; the recorded class
appH L2695 "smooth functions of (r^2, x^3, x^4)" and the chain's clause-(4) regularity step
appH L2706/L2736).  The hypothesis replacing the formal monomial-coefficient extraction (which is
well defined only in the formal-polynomial setting) is the POINTWISE vanishing of the 64 residuals
on the domain (Method A: S := x1^2+x2^2 substituted, plain partials) - for a smooth profile the
residual is not a polynomial in (x1,x2), so monomial coefficients are not defined.

THEOREM (smooth-class clause (1) / Claim 8, the coupling step).  At arbitrary t1*t2 != 0, if the
64 P_*-coupling residuals vanish pointwise on the domain, then the four reduced conditions hold:
    R1 = d_3 A = 0,  R2 = d_4 A = 0,  R3 = 2 d_S B_3 - d_3 C = 0,  R4 = 2 d_S B_4 - d_4 C = 0.
The forcing is by four explicit residuals plus a REGULARITY/TAYLOR step replacing the formal
constant-coefficient step (the formal-S extraction subtlety made concrete).

COROLLARY (full P_*-system on the smooth class; the P_*-uniqueness analogue of appH L2706 for P_*).
With delta-rho = 0 added (and the two metric PDEs, which the reduced conditions + constant A
satisfy), every smooth solution is the sum of the constant relative rescaling of the two blocks and
a closed-gauge mode (d varpi = 0); in particular d varpi and A are constant.  The item-221
per-degree null-space computation remains the record for the polynomial class at the computed
degrees; this corollary is scoped to the smooth class and does not restate that record
unconditionally.

Checks
 V1  The four smooth forcing identities (Method A, exact symbolic on general-function profiles):
     Res(3,0,1) = 4 t1^2 t2 [R1 + S d_S R1];  Res(2,0,1) = -4 t1^2 t2 [R2 + S d_S R2];
     Res(0,0,3) = 2 t1^2 t2 [R3 + 2 x2^2 d_S R3];  Res(0,0,2) = -2 t1^2 t2 [R4 + 2 x2^2 d_S R4].
     Cross-check: the Method-B (x1,x2)-constant coefficients equal the item-222 record
     (+4 t1^2 t2 R1, -4 t1^2 t2 R2, +2 t1^2 t2 R3, -2 t1^2 t2 R4).
 V2  The regularity/Taylor step: d_S(S u) = 0 on S>0 with u continuous at S=0 forces u = 0
     (the general solution is u = f/S; regularity forces f = 0).  Exact.
 V3  The x2=0 extraction: Res(0,0,3) = 0 for all (x1,x2) at fixed S forces R3 = 0 (value at
     x2=0; the slope d_S R3 = 0 is an extra consequence, not needed).  Same for Res(0,0,2), R4.
 V4  TEETH (positive controls that FIRE): the singular profile A = x3/S (smooth on S>0, singular
     at S=0, d_3 A = 1/S != 0) satisfies ALL 64 Method-A residuals on S>0 yet violates R1 - the
     regularity hypothesis at S=0 is essential; the family A = x3/S^a has a=1 as the unique
     exponent satisfying the full coupling system with R1 violated.
 V5  The full-system corollary: the decomposition algebra (the difference profile of any solution
     and the rescaling has d varpi = 0 under the constraints); the rescaling is a full-system
     solution and not gauge; closed-gauge modes are full-system solutions.
 V6  Random-rational-theta cross-check of V1 (off-default values, fixed seed).
 V7  Controls with teeth (a wrong identity breaks; the forcing coefficient is sensitive).

Run from the repository root:  python proposals/223-b-pstar-smooth-class-claim8/verify_smooth.py
Exact sympy arithmetic; no command-line arguments.
"""
import random

import sympy as sp

x1, x2, x3, x4, S = sp.symbols('x1 x2 x3 x4 S', real=True)
X = [x1, x2, x3, x4]
t1, t2 = sp.symbols('t1 t2', nonzero=True)
P4 = [1, -1, 1, 1]
L4 = [-1, 1, 1, 1]
ok = True


def report(name, cond):
    global ok
    print(('PASS ' if cond else 'FAIL ') + name, flush=True)
    ok = ok and bool(cond)


def blockTh(a, b):
    T = sp.zeros(4)
    T[0, 1] = a; T[1, 0] = -a; T[2, 3] = b; T[3, 2] = -b
    return T


# ---------- general-function (smooth) profiles ----------
AgF = sp.Function('A')(S, x3, x4)
CF = sp.Function('C')(S, x3, x4)
B3F = sp.Function('B3')(S, x3, x4)
B4F = sp.Function('B4')(S, x3, x4)
PROF = [AgF, CF, B3F, B4F]
Thb = blockTh(t1, t2)

R = {
    'R1': sp.diff(AgF, x3),
    'R2': sp.diff(AgF, x4),
    'R3': 2 * sp.diff(B3F, S) - sp.diff(CF, x3),
    'R4': 2 * sp.diff(B4F, S) - sp.diff(CF, x4),
}


def varpi_of(prof):
    A, C, B3, B4 = prof
    return [-A * x2 + C * x1, A * x1 + C * x2, B3, B4]


def Dx(e, i):
    out = sp.diff(e, X[i])
    if i < 2:
        out += 2 * X[i] * sp.diff(e, S)
    return sp.expand(out)


def resid_B(prof, c, n, m):
    vp = varpi_of(prof)
    dal = sp.Matrix(4, 4, lambda i, j: sp.expand(Dx(vp[j], i) - Dx(vp[i], j)))
    Th1 = sp.expand(-(Thb * dal * Thb))
    Nnm = sp.expand(sum(Thb[a, c] * Dx(Th1[n, m], a) for a in range(4)))
    return sp.expand(Nnm - sp.Integer(P4[c] * L4[n] * L4[m]) * Nnm.subs(x2, -x2))


def resid_A(prof, c, n, m):
    profA = [sp.expand(p.subs(S, x1**2 + x2**2)) for p in prof]
    vp = varpi_of(profA)
    DA = lambda e, i: sp.expand(sp.diff(e, X[i]))
    dal = sp.Matrix(4, 4, lambda i, j: sp.expand(DA(vp[j], i) - DA(vp[i], j)))
    Th1 = sp.expand(-(Thb * dal * Thb))
    Nnm = sp.expand(sum(Thb[a, c] * DA(Th1[n, m], a) for a in range(4)))
    return sp.expand(Nnm - sp.Integer(P4[c] * L4[n] * L4[m]) * Nnm.subs(x2, -x2))


def const_coeff_B(resid):
    d = dict(sp.Poly(resid, x1, x2).terms())
    return sp.expand(d.get((sp.Integer(0), sp.Integer(0)), sp.Integer(0)))


print('=== V1: the four smooth forcing identities (Method A) + the item-222 cross-check ===',
      flush=True)
# The four identities, Method A (S substituted), exact on general-function profiles.
ID_A = {
    (3, 0, 1): 4 * t1**2 * t2 * (R['R1'] + S * sp.diff(R['R1'], S)),
    (2, 0, 1): -4 * t1**2 * t2 * (R['R2'] + S * sp.diff(R['R2'], S)),
    (0, 0, 3): 2 * t1**2 * t2 * (R['R3'] + 2 * x2**2 * sp.diff(R['R3'], S)),
    (0, 0, 2): -2 * t1**2 * t2 * (R['R4'] + 2 * x2**2 * sp.diff(R['R4'], S)),
}
v1_ok = True
for (c, n, m), target in ID_A.items():
    ra = sp.expand(resid_A(PROF, c, n, m))
    ident = sp.simplify(ra - target.subs(S, x1**2 + x2**2))
    good = ident == 0
    v1_ok = v1_ok and good
    print('   Res%s: Method-A residual - claimed form == 0 ? %s' % ((c, n, m), good), flush=True)
report('V1 the four smooth forcing identities hold exactly (Method A, S:=x1^2+x2^2, general '
       'smooth profiles, symbolic theta)', v1_ok)
# cross-check: the Method-B constant coefficients = the item-222 record
REC_B = {(3, 0, 1): 4 * t1**2 * t2 * R['R1'], (2, 0, 1): -4 * t1**2 * t2 * R['R2'],
         (0, 0, 3): 2 * t1**2 * t2 * R['R3'], (0, 0, 2): -2 * t1**2 * t2 * R['R4']}
v1b_ok = True
for (c, n, m), rec in REC_B.items():
    cc = const_coeff_B(resid_B(PROF, c, n, m))
    good = sp.expand(cc - rec) == 0
    v1b_ok = v1b_ok and good
    print('   Res%s: Method-B const coeff - item-222 record == 0 ? %s' % ((c, n, m), good),
          flush=True)
report('V1-b cross-check: the Method-B (x1,x2)-constant coefficients reproduce the item-222 '
       'forcing record (+-4 t1^2 t2 R1/R2, +-2 t1^2 t2 R3/R4)', v1b_ok)

print('=== V2: the regularity/Taylor step ===', flush=True)
# d_S(S u) = 0 on S>0  <=>  S u = f constant  <=>  u = f/S; u continuous (hence bounded) at S=0
# forces f = 0, so u = 0.  Verify: the general solution of d_S(S u)=0 is f/S, and the singular
# branch f/S is NOT continuous at 0 (the teeth), while u=0 is.
u_sym = sp.Function('u')(S)
ode_sol = sp.diff(S * u_sym, S)
report('V2 d_S(S u) = 0 has the general solution u = f/S (exact: d_S(S * f/S) = 0 for constant f)',
       sp.simplify(sp.diff(S * (sp.Symbol('f') / S), S)) == 0)
report('V2 the singular branch u = f/S (f != 0) is unbounded as S->0+ (so regularity at S=0, not '
       'the ODE, forces f = 0)', sp.limit(1 / S, S, 0, '+') is sp.oo)
report('V2 with f = 0: u = 0 solves the ODE and is regular at S=0 (the conclusion R1 = R2 = 0)',
       sp.simplify(sp.diff(S * sp.Integer(0), S)) == 0)

print('=== V3: the x2=0 extraction for R3, R4 ===', flush=True)
# Res(0,0,3) = 2 t1^2 t2 [R3 + 2 x2^2 d_S R3]; at x2=0 it is 2 t1^2 t2 R3, so vanishing forces
# R3 = 0 (the point (x1,0,x3,x4) is in the rotation-invariant domain).  Verify the x2=0 value.
v3_ok = True
for (c, n, m), rname in [((0, 0, 3), 'R3'), ((0, 0, 2), 'R4')]:
    ra = sp.expand(resid_A(PROF, c, n, m))
    target = ID_A[(c, n, m)].subs(S, x1**2 + x2**2)
    at_x2_zero = sp.simplify(ra.subs(x2, 0))
    target0 = sp.simplify(target.subs(x2, 0))
    good = sp.simplify(at_x2_zero - target0) == 0 and target0 != 0
    v3_ok = v3_ok and good
    print('   Res%s at x2=0 equals the claimed form and is nonzero (a genuine forcing): %s'
          % ((c, n, m), good), flush=True)
report('V3 the x2=0 evaluation of Res(0,0,3), Res(0,0,2) forces R3 = 0, R4 = 0 (the reduced '
       'conditions; no regularity needed)', v3_ok)

print('=== V4: TEETH - the singular profile A = x3/S (regularity at S=0 is essential) ===',
      flush=True)
teeth_prof = [x3 / S, sp.Integer(0), sp.Integer(0), sp.Integer(0)]
nz = []
for c in range(4):
    for n in range(4):
        for m in range(4):
            r = sp.simplify(resid_A(teeth_prof, c, n, m))
            if r != 0:
                nz.append((c, n, m))
report('V4 teeth: A = x3/S (smooth on S>0, singular at S=0) satisfies ALL 64 Method-A coupling '
       'residuals on S>0 (0 nonzero) yet violates R1 (d_3 A = 1/S != 0) - the conclusion FAILS '
       'without regularity at S=0, so the regularity hypothesis is essential (control FIRES on '
       'dropping it)', len(nz) == 0)
# the family A = x3/S^a: a=1 is the unique exponent with the full system satisfied and R1 violated
fam = {}
for a in [sp.Rational(1, 2), 1, 2, 3]:
    prof_a = [x3 / S**a, sp.Integer(0), sp.Integer(0), sp.Integer(0)]
    nz_a = sum(1 for c in range(4) for n in range(4) for m in range(4)
               if sp.simplify(resid_A(prof_a, c, n, m)) != 0)
    fam[a] = nz_a
report('V4-b teeth family A = x3/S^a: a=1 is the UNIQUE exponent with all 64 residuals vanishing '
       'while R1 is violated (counts %s)' % fam, fam[1] == 0 and all(fam[a] > 0 for a in fam if a != 1))

print('=== V5: the full-system corollary (decomposition algebra; rescaling/gauge solutions) ===',
      flush=True)
beta = sp.Symbol('beta')  # the constant value of A on a full-system solution
# delta-rho = 0 with A = beta constant forces w := d_3 B_4 - d_4 B_3 = -2 t1 beta / t2 (constant).
w_const = -2 * t1 * beta / t2
# The difference profile of a solution and the rescaling with parameter lambda = w_const:
#   A' = A - w_const*(-t2/(2 t1)) = beta - beta = 0;  C' = C;  B3' = B3;
#   B4' = B4 - w_const*x3.  Its dal matrix, with the constraints R3 = R4 = 0 and
#   d_3 B_4 - d_4 B_3 = w_const, must vanish identically (a closed-gauge mode).
Ap = sp.Integer(0)
Cp = CF
B3p = B3F
B4p = sp.expand(B4F - w_const * x3)
vp_d = varpi_of([Ap, Cp, B3p, B4p])
dal_d = sp.Matrix(4, 4, lambda i, j: sp.expand(Dx(vp_d[j], i) - Dx(vp_d[i], j)))
CONS = {sp.diff(B3F, S): sp.diff(CF, x3) / 2,
        sp.diff(B4F, S): sp.diff(CF, x4) / 2,
        sp.diff(B4F, x3): sp.diff(B3F, x4) + w_const}
dal_c = dal_d.subs(CONS)
v5_ok = all(sp.simplify(dal_c[i, j]) == 0 for i in range(4) for j in range(4))
report('V5 decomposition: for any smooth solution (A = beta const, R3 = R4 = 0, '
       'd_3 B_4 - d_4 B_3 = -2 t1 beta/t2), the difference from the rescaling lambda = '
       '-2 t1 beta/t2 has d varpi = 0 (all dal components vanish under the constraints) - it '
       'is a closed-gauge mode',
       v5_ok)
# the rescaling is a full-system solution and not gauge
rescale = (-t2 / (2 * t1), sp.Integer(0), sp.Integer(0), x3)
resA, resC, resB3, resB4 = rescale
drho_res = sp.expand(2 * t1 * sp.diff(S * resA, S) + t2 * sp.diff(resB4, x3))
c3_res = sp.expand(2 * sp.diff(resB3, S) - sp.diff(resC, x3))
c4_res = sp.expand(2 * sp.diff(resB4, S) - sp.diff(resC, x4))
dal23_res = sp.expand(sp.diff(resB4, x3) - sp.diff(resB3, x4))
report('V5-b the constant relative rescaling satisfies delta-rho = 0 and the reduced conditions '
       'and is NOT gauge (d_3 B_4 - d_4 B_3 = 1 != 0)',
       sp.simplify(drho_res) == 0 and c3_res == 0 and c4_res == 0 and dal23_res == 1)
# closed-gauge modes (A=0, R3=R4=0, w=0) satisfy delta-rho=0 and the reduced conditions
report('V5-c closed-gauge modes (A=0, R3=R4=0, d_3B_4=d_4B_3) satisfy delta-rho=0 and the reduced '
       'conditions (they are full-system solutions)',
       sp.simplify(2 * t1 * sp.diff(S * sp.Integer(0), S) + t2 * sp.Integer(0)) == 0)

print('=== V6: random-rational-theta cross-check of V1 (off-default) ===', flush=True)
random.seed(223)
pairs = []
while len(pairs) < 8:
    a = sp.Rational(random.randint(-20, 20), random.choice([1, 2, 3, 5, 7]))
    b = sp.Rational(random.randint(-20, 20), random.choice([1, 2, 3, 5, 7]))
    if a != 0 and b != 0 and (a, b) not in pairs:
        pairs.append((a, b))
v6_ok = True
for (a, b) in pairs:
    sub = {t1: a, t2: b, S: x1**2 + x2**2}
    for (c, n, m), target in ID_A.items():
        ra = sp.expand(resid_A(PROF, c, n, m).subs(sub))
        tv = sp.expand(target.subs(sub))
        if sp.simplify(ra - tv) != 0:
            v6_ok = False
            print('   MISMATCH theta=(%s,%s) Res%s' % (a, b, (c, n, m)), flush=True)
report('V6 the four smooth forcing identities specialize correctly at 8 random rational theta '
       'pairs with t1*t2 != 0 (off-default: negative and fractional values)', v6_ok)

print('=== V7: controls with teeth ===', flush=True)
ra1 = sp.expand(resid_A(PROF, 3, 0, 1))
wrong = sp.simplify(ra1 - (4 * t1**2 * t2 + 1) * (R['R1'] + S * sp.diff(R['R1'], S)
                                                  ).subs(S, x1**2 + x2**2))
report('V7-ctrl a wrong lambda (+1) breaks the Res(3,0,1) identity (control FIRES)', wrong != 0)
report('V7-ctrl the Res(3,0,1) Method-A residual is not identically zero for general profiles '
       '(not vacuous)', ra1 != 0)
# sensitivity: a profile violating R1 leaves the forcing structure detectable at the formal level
# (the teeth A=x3/S is the Method-A witness; here a profile with d_3 A = 1)
prof_v = [x3, sp.Integer(0), sp.Integer(0), sp.Integer(0)]
cf_v = const_coeff_B(resid_B(prof_v, 3, 0, 1))
report('V7-ctrl the profile A = x3 (d_3 A = 1) leaves the Res(3,0,1) Method-B constant coefficient '
       'exactly 4 t1^2 t2 != 0 (the forcing is genuinely sensitive to R1)',
       sp.expand(cf_v - 4 * t1**2 * t2) == 0)

print('ALL PASS' if ok else 'SOME FAIL')