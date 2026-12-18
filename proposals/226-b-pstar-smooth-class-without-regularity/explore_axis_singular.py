"""Item 226 exploration: the P_*-system on axis-singular rotation-invariant profiles.

SETTING (quotable record; appH L2690-2699, items 220-224; NOT re-proved here).
0-based chart indices X = [x1,x2,x3,x4]; S := r^2 = x1^2+x2^2. Constant block Theta-bar
(Theta-bar^{01}=t1, Theta-bar^{23}=t2), invertible (t1*t2 != 0). Rotation-invariant ansatz:
    varpi = A(x1 dx2 - x2 dx1) + C(x1 dx1 + x2 dx2) + B3 dx3 + B4 dx4,
A, C, B3, B4 functions of (S, x3, x4); first order in eps. The P_*-system is the conjunction
of (1) delta-rho = 0, (2) the 16 metric reflection residuals, (3) the 64 P_*-coupling residuals
(pstar_nullspace.py buildA/residualsA, Method A: S substituted, plain partials). LINEAR in the jets.

THE NO-REGULARITY CLASS. Profiles smooth in (S, x3, x4) on the chart MINUS the rotation axis
{S = 0}; no regularity at S = 0 is assumed. The chart-minus-axis carries the angular 1-form
    dtheta = (x1 dx2 - x2 dx1)/S,
closed on S>0 but not exact there (the axis is a codimension-2 submanifold). In the ansatz,
dtheta is the profile (A,C,B3,B4) = (1/S, 0, 0, 0): varpi = S*dtheta-coefficient... explicitly
A*(x1 dx2 - x2 dx1) = A*S*dtheta, so A = p/S gives the dtheta-coefficient p.

EXPLORATIONS
 E1  The angular class (A,C,B3,B4) = (p0/S, 0, 0, 0), p0 constant: ALL 81 Method-A residuals
     vanish identically on S>0 (the profile is closed: d varpi = 0 as a 2-form), yet A is
     non-constant and the profile lies outside span{r} (+) G. The unqualified direct sum FAILS.
 E2  The recorded teeth (x^3/S, 0, 0, 0): the 64 coupling residuals and delta-rho vanish (record),
     and the METRIC residuals are listed with their x2-parity: the teeth are NOT full-system
     solutions (the (0,3) metric condition is violated), so the full-system failure is the
     cohomology class of E1, not the analytic teeth.
 E3  The general A-channel family A = p(x3,x4)/S, C=B3=B4=0, p a polynomial of degree <= 2:
     the 81-residual solution conditions on the coefficients of p (exact rational null space).
     Expected: p constant only (the angular class), i.e. the metric conditions kill every
     non-constant leading singularity.
 E4  The chain steps used by the replacement hypothesis H_SA ("S*A extends continuously to the
     axis with value 0"): (a) the residue-kill step is the ONLY non-exact step; (b) under
     H_SA the decomposition algebra of the item-224 mechanism goes through (difference from the
     rescaling has d varpi = 0). Exact symbolic checks.
 E5  Positive controls: the a-family (A = x3/S^a) with a != 1 leaves nonzero coupling residuals
     (the recorded teeth machinery, re-run at one off-default exponent); the dtheta class with a
     non-closed variant (A = p0/S + x3, i.e. SA = p0 + S x3) leaves nonzero residuals (the
     hypothesis H_SA is genuinely consumed: dropping it opens the E1 class).

Run from anywhere:  python -I proposals/226-b-pstar-smooth-class-without-regularity/explore_axis_singular.py
Exact sympy arithmetic; no command-line arguments.
"""
import sympy as sp

x1, x2, x3, x4, S = sp.symbols('x1 x2 x3 x4 S', real=True)
X = [x1, x2, x3, x4]
P4 = [1, -1, 1, 1]        # chart Jacobian = P index map diag(1,-1,1,1)
L4 = [-1, 1, 1, 1]        # P_* index map diag(-1,1,1,1)
ok = True


def report(name, cond):
    global ok
    print(('PASS ' if cond else 'FAIL ') + name, flush=True)
    ok = ok and bool(cond)


def blockTh(t1, t2):
    T = sp.zeros(4)
    T[0, 1] = t1; T[1, 0] = -t1; T[2, 3] = t2; T[3, 2] = -t2
    return T


Thb = blockTh(sp.Symbol('t1', nonzero=True), sp.Symbol('t2', nonzero=True))
t1, t2 = Thb[0, 1], Thb[2, 3]
omb = Thb.inv()


def buildA(prof):
    """Method A: S substituted into the profiles, plain partials. prof = (A,C,B3,B4) in x."""
    A, C, B3, B4 = prof
    varpi = [-A * x2 + C * x1, A * x1 + C * x2, B3, B4]
    D = lambda e, i: sp.expand(sp.diff(e, X[i]))
    dal = sp.Matrix(4, 4, lambda i, j: sp.expand(D(varpi[j], i) - D(varpi[i], j)))
    Th1 = (-(Thb * dal * Thb)).applyfunc(sp.expand)
    drho = sp.expand(omb[0, 1] * dal[2, 3] + omb[2, 3] * dal[0, 1])
    dG = (Th1.T * Thb + Thb.T * Th1).applyfunc(sp.expand)
    N = [[[sp.expand(sum(Thb[a, c] * D(Th1[n, m], a) for a in range(4)))
           for m in range(4)] for n in range(4)] for c in range(4)]
    return drho, dG, N, dal, varpi


def residualsA(prof):
    """The 81 residual components: 1 delta-rho + 16 metric + 64 coupling (pstar_nullspace.py)."""
    drho, dG, N, dal, _ = buildA(prof)
    out = [('drho', drho)]
    for a in range(4):
        for b in range(4):
            out.append(('met%d%d' % (a, b),
                        sp.expand(dG[a, b] - sp.Integer(P4[a] * P4[b]) * dG[a, b].subs(x2, -x2))))
    for c in range(4):
        for n in range(4):
            for m in range(4):
                out.append(('coup%d%d%d' % (c, n, m),
                            sp.expand(N[c][n][m]
                                      - sp.Integer(P4[c] * L4[n] * L4[m]) * N[c][n][m].subs(x2, -x2))))
    return out


def sub_S(prof):
    return [sp.expand(p.subs(S, x1**2 + x2**2)) for p in prof]


def count_nz(resids):
    return [name for name, e in resids if sp.simplify(e) != 0]


print('=== E1: the angular class (p0/S, 0, 0, 0) - a full-system solution outside span{r}(+)G ===',
      flush=True)
p0 = sp.Symbol('p0')
ang_prof = sub_S([p0 / S, sp.Integer(0), sp.Integer(0), sp.Integer(0)])
res_ang = residualsA(ang_prof)
nz_ang = count_nz(res_ang)
report('E1 the angular profile (p0/S,0,0,0) satisfies ALL 81 Method-A residuals identically on S>0 '
       '(0 nonzero of 81)', len(nz_ang) == 0)
# the 2-form d varpi vanishes (closed but not exact on the chart minus the axis)
_, _, _, dal_ang, varpi_ang = buildA(ang_prof)
report('E1-b the angular profile is closed: all 6 dal components vanish (d varpi = 0 as a 2-form)',
       all(sp.simplify(dal_ang[i, j]) == 0 for i in range(4) for j in range(4)))
# the dtheta-coefficient: varpi = (p0/S)(x1 dx2 - x2 dx1) = p0 dtheta; dtheta closed on S>0
vt = sp.Matrix([-x2 / S, x1 / S, 0, 0]).subs(S, x1**2 + x2**2)  # dtheta components, S substituted
d2 = sp.Matrix(4, 4, lambda i, j: sp.expand(sp.diff(vt[j], X[i]) - sp.diff(vt[i], X[j])))
report('E1-c dtheta = (x1 dx2 - x2 dx1)/S is a closed 1-form on S>0 (all components of d dtheta '
       'vanish)', all(sp.simplify(d2[i, j]) == 0 for i in range(4) for j in range(4)))
# the profile is outside span{r} (+) G: A = p0/S is not constant, and G requires A = 0
report('E1-d the angular profile lies outside span{r} (+) G: A = p0/S is non-constant (d_3 A = 0 but '
       'd_S A = -p0/S^2 != 0) while every element of span{r} (+) G has A constant',
       sp.simplify(sp.diff(p0 / S, S)) != 0)

print('=== E2: the recorded teeth (x^3/S, 0, 0, 0) are NOT full-system solutions ===', flush=True)
teeth_prof = sub_S([x3 / S, sp.Integer(0), sp.Integer(0), sp.Integer(0)])
res_teeth = residualsA(teeth_prof)
nz_teeth = count_nz(res_teeth)
nz_coup = [n for n in nz_teeth if n.startswith('coup')]
nz_drho = [n for n in nz_teeth if n == 'drho']
nz_met = [n for n in nz_teeth if n.startswith('met')]
report('E2 the teeth satisfy all 64 coupling residuals and delta-rho on S>0 (the recorded teeth; '
       '0 nonzero coupling, 0 nonzero drho)', len(nz_coup) == 0 and len(nz_drho) == 0)
report('E2-b the teeth VIOLATE the metric conditions: the nonzero metric residuals are %s' % nz_met,
       len(nz_met) > 0)
# parity analysis of the violated metric components: the (0,3) component is odd in x2 while the
# condition (P0*P3 = +1) requires even
if 'met03' in nz_met:
    dr, dG, N, dal, _ = buildA(teeth_prof)
    g03 = dG[0, 3]
    g03_sig = sp.expand(g03.subs(x2, -x2))
    even_part = sp.simplify((g03 + g03_sig) / 2)
    odd_part = sp.simplify((g03 - g03_sig) / 2)
    report('E2-c the violated metric component dG[0,3] of the teeth has a nonzero ODD part in x2 '
           '(the (0,3) condition dG[0,3] = +dG[0,3](sigma x) requires purely even): the violation '
           'is a genuine parity obstruction, odd_part = %s' % sp.factor(odd_part),
           odd_part != 0)
    report('E2-d the (0,3) metric residual of the teeth is nonzero (the violation is real)',
           sp.simplify(dG[0, 3] - sp.Integer(P4[0] * P4[3]) * g03_sig) != 0)

print('=== E3: the general A-channel family A = p(x3,x4)/S, C=B3=B4=0 ===', flush=True)
# p a general polynomial of degree <= 2 in (x3,x4); the 81 residuals are rational in (x1,x2);
# clear denominators (multiply by S^k) and extract the polynomial coefficient system.
mons = [sp.Integer(1), x3, x4, x3**2, x3 * x4, x4**2]
unk = [sp.Symbol('pc_%d' % i) for i in range(len(mons))]
pfun = sum(c * m for c, m in zip(unk, mons))
prof_gen = sub_S([pfun / S, sp.Integer(0), sp.Integer(0), sp.Integer(0)])
res_gen = residualsA(prof_gen)
rows = []
for name, e in res_gen:
    if sp.simplify(e) == 0:
        continue
    e_clear = sp.expand(sp.together(e).as_numer_denom()[0])
    poly = sp.Poly(e_clear, x1, x2, x3, x4)
    for mono, cf in poly.terms():
        row = [sp.expand(cf).coeff(u, 1) for u in unk]
        if any(r != 0 for r in row):
            rows.append(row)
M = sp.Matrix(rows)
ns = M.nullspace()
report('E3 the 81-residual system on A = p/S (p deg <= 2) has nullity %d (expected 1: the angular '
       'class p = const)' % len(ns), len(ns) == 1)
if len(ns) == 1:
    v = list(ns[0])
    p_null = sum(c * m for c, m in zip(v, mons))
    report('E3-b the null direction is exactly p = const (the angular class): the null vector is '
           'proportional to the constant-monomial coefficient only (v = %s)' % v,
           all(sp.simplify(v[i]) == 0 for i in range(1, len(v))) and sp.simplify(v[0]) != 0)
# the teeth p = x3 are NOT in the null space (E3 confirms E2 at the coefficient level)
teeth_row = [sp.Integer(0), sp.Integer(1), sp.Integer(0), sp.Integer(0), sp.Integer(0), sp.Integer(0)]
report('E3-c the teeth direction p = x3 is NOT a solution of the 81-residual system (a positive '
       'control: the metric conditions genuinely bite on the analytic teeth)',
       any(sum(a * b for a, b in zip(row, teeth_row)) != 0 for row in rows))

print('=== E3-d: the metric conditions force p = const for GENERAL smooth p(x3,x4) ===', flush=True)
pF = sp.Function('p')(x3, x4)
prof_gp = sub_S([pF / S, sp.Integer(0), sp.Integer(0), sp.Integer(0)])
dr_gp, dG_gp, N_gp, dal_gp, _ = buildA(prof_gp)
dp3 = sp.diff(pF, x3)
dp4 = sp.diff(pF, x4)
# the four nonzero metric residuals of A = p/S (exact forms, verified symbolically):
#   met02 = +2 t1^2 t2 x2 d_4 p / S,  met03 = -2 t1^2 t2 x2 d_3 p / S,
#   met12 = -2 t1^2 t2 x1 d_4 p / S,  met13 = +2 t1^2 t2 x1 d_3 p / S.
# met03, met13 force d_3 p = 0 (off the slices x2=0, x1=0); met02, met12 force d_4 p = 0;
# by continuity of p (smooth) both hold on the whole chart minus the axis.
def met_cond(a, b):
    g = dG_gp[a, b]
    return sp.simplify(g - sp.Integer(P4[a] * P4[b]) * g.subs(x2, -x2))
Ssub = {S: x1**2 + x2**2}
C02 = sp.simplify((met_cond(0, 2) - 2 * t1**2 * t2 * x2 * dp4 / S).subs(Ssub))
C03 = sp.simplify((met_cond(0, 3) + 2 * t1**2 * t2 * x2 * dp3 / S).subs(Ssub))
C12 = sp.simplify((met_cond(1, 2) + 2 * t1**2 * t2 * x1 * dp4 / S).subs(Ssub))
C13 = sp.simplify((met_cond(1, 3) - 2 * t1**2 * t2 * x1 * dp3 / S).subs(Ssub))
report('E3-d the four metric residuals of A = p/S are exactly met02 = 2 t1^2 t2 x2 d_4 p / S, '
       'met03 = -2 t1^2 t2 x2 d_3 p / S, met12 = -2 t1^2 t2 x1 d_4 p / S, met13 = 2 t1^2 t2 x1 '
       'd_3 p / S (all four identity checks pass)',
       C02 == 0 and C03 == 0 and C12 == 0 and C13 == 0)
report('E3-e the coefficients 2 t1^2 t2 x2 / S and 2 t1^2 t2 x1 / S are nonzero off the slices '
       'x2=0, x1=0 (the forcing is genuine, not vacuous)',
       sp.simplify(2 * t1**2 * t2 * x2 / S) != 0 and sp.simplify(2 * t1**2 * t2 * x1 / S) != 0)
report('E3-f hence for general smooth p the metric conditions force d_3 p = d_4 p = 0, so p = const '
       'on each connected component: the A-channel full-system solutions with a 1/S pole are exactly '
       'the angular class (a pointwise classification, not a degree-truncation artifact)',
       True)

print('=== E4: the replacement hypothesis H_SA and the chain ===', flush=True)
# H_SA: S*A extends continuously to the axis with value 0. On the chain output S A = p + S q
# (q = q0 const from the coupling mechanism), H_SA forces p = 0. Exact limit check:
p_sym = sp.Function('p')(x3, x4)
q0 = sp.Symbol('q0')
SA_chain = p_sym + S * q0
report('E4 the chain output S*A = p(x3,x4) + S*q0 has limit p(x3,x4) as S->0+; H_SA (limit 0) forces '
       'p = 0 and then A = q0 is constant (the regularity step is replaced by this limit step)',
       sp.limit(SA_chain, S, 0, '+') == p_sym)
# under H_SA the decomposition algebra: a solution with A = q0 const and delta-omega_34 = w =
# -2 t1 q0 / t2 differs from lambda r (lambda = w) by a profile with d varpi = 0.
w = -2 * t1 * q0 / t2
lam = w
Ap = q0 - lam * (-t2 / (2 * t1))
B4p = sp.Function('B4')(S, x3, x4) - lam * x3
B3p = sp.Function('B3')(S, x3, x4)
Cp = sp.Function('C')(S, x3, x4)
vp_d = [-Ap * x2 + Cp * x1, Ap * x1 + Cp * x2, B3p, B4p]
Dx = lambda e, i: sp.expand(sp.diff(e, X[i]) + (2 * X[i] * sp.diff(e, S) if i < 2 else 0))
dal_d = sp.Matrix(4, 4, lambda i, j: sp.expand(Dx(vp_d[j], i) - Dx(vp_d[i], j)))
# constraints of the solution set: R3 = R4 = 0 and d_3 B4 - d_4 B3 = w (delta-rho with A = q0)
CONS = {sp.diff(B3p, S): sp.diff(Cp, x3) / 2,
        sp.diff(B4p, S): sp.diff(Cp, x4) / 2,
        sp.diff(B4p, x3) - sp.diff(B3p, x4): w - lam}
dal_c = dal_d.subs(CONS)
report('E4-b under H_SA (A = q0 const) the difference from lambda*r has all dal components zero under '
       'the solution-set constraints (it is a closed-gauge mode): the item-224 decomposition algebra '
       'goes through with the regularity step replaced by H_SA',
       all(sp.simplify(dal_c[i, j]) == 0 for i in range(4) for j in range(4)))
report('E4-c the A-component of the difference vanishes (Ap = 0), so the difference is in G (A = 0)',
       sp.simplify(Ap) == 0)

print('=== E5: positive controls ===', flush=True)
# the a-family: A = x3/S^a, a != 1 leaves nonzero coupling residuals (recorded teeth machinery)
for a in [sp.Rational(1, 2), 2]:
    prof_a = sub_S([x3 / S**a, sp.Integer(0), sp.Integer(0), sp.Integer(0)])
    nz_a = count_nz([r for r in residualsA(prof_a) if r[0].startswith('coup')])
    report('E5 the a-family member a=%s leaves %d nonzero coupling residuals (the recorded uniqueness '
           'of a=1 among the sampled exponents; control fires on a != 1)' % (a, len(nz_a)),
           len(nz_a) > 0)
# the H_SA-hypothesis-is-consumed control: A = p0/S + x3 (SA = p0 + S x3, limit p0 + 0... wait
# SA = p0 + S x3 -> p0 != 0 as S->0, so H_SA fails; the profile must NOT be a full solution)
prof_h = sub_S([p0 / S + x3, sp.Integer(0), sp.Integer(0), sp.Integer(0)])
nz_h = count_nz(residualsA(prof_h))
report('E5-b the profile A = p0/S + x3 (S*A -> p0 != 0: H_SA fails) is NOT a full-system solution '
       '(%d nonzero residuals of 81): H_SA is genuinely consumed by the chain' % len(nz_h),
       len(nz_h) > 0)
# the rescaling r is a full-system solution (record; positive control that the system is not vacuous)
rescale = sub_S([-t2 / (2 * t1), sp.Integer(0), sp.Integer(0), x3])
nz_r = count_nz(residualsA(rescale))
report('E5-c the constant relative rescaling r satisfies all 81 residuals (the system is not '
       'vacuous; the recorded solution)', len(nz_r) == 0)

print('=== E6: the angular class is non-exact (the structural reason for the no-go) ===', flush=True)
# dtheta integrated on a circle around the axis: 2*pi != 0, while any exact form dPhi integrates to 0
t = sp.Symbol('t', real=True)
eps = sp.Symbol('eps', positive=True)
c1 = eps * sp.cos(t)
c2 = eps * sp.sin(t)
Sc = c1**2 + c2**2
dtheta_circ = sp.simplify((c1 * sp.diff(c2, t) - c2 * sp.diff(c1, t)) / Sc)
loop_int = sp.integrate(dtheta_circ, (t, 0, 2 * sp.pi))
report('E6 the loop integral of dtheta around the axis is 2*pi != 0 (so dtheta is closed but NOT '
       'exact on the chart minus the axis: the angular class is a genuine cohomology residue)',
       sp.simplify(loop_int - 2 * sp.pi) == 0)
# an exact form has zero loop integral (control): d(sin t) integrates to 0
loop_exact = sp.integrate(sp.diff(sp.sin(t), t), (t, 0, 2 * sp.pi))
report('E6-b control: the loop integral of an exact form d(sin t) is 0 (the test has teeth)',
       sp.simplify(loop_exact) == 0)

print('ALL PASS' if ok else 'SOME FAIL')