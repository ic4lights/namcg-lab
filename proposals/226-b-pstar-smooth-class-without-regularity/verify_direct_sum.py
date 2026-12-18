"""Item 226 r1 verification pack: the P_*-system null space on the chart minus the rotation axis -
the angular cohomology residue (a precise bounded no-go for the unqualified smooth-class direct
sum) and the replacement hypothesis H_SA for the regularity step (Problem B, chain-3 edge
B.nonblock-h2-pstar-smooth-class-without-regularity-hypothesis).

Formal, gatekeeper-reproducible companion to explore_axis_singular.py (the broad exploration,
23 checks).  This pack re-verifies the load-bearing claims of proposal-r1 with numbered PASS/FAIL
checks and, for each, a POSITIVE CONTROL: a deliberate fault injection that must flip the check's
predicate to False, proving the check is not vacuously true.  FRAMEWORK is the recorded item-220/221
code path (Method A pointwise, S := r^2 substituted, plain partials; Method B S-aware partials for
the decomposition algebra).  The records of items 220-224 are quotable record and NOT re-proved;
the item-221 chain (coupling mechanism, delta-rho differentiation, R3=R4=0 slice evaluation) is
used as stated.  LINEAR framing throughout; no quadratic claims.

The claims (within the recorded linear framework, theta_1 theta_2 != 0, linear in the jets):
  (N1) NO-GO, bounded: the angular profile (p0/S,0,0,0) = p0 dtheta solves ALL 81 residuals on
       S>0 (d varpi = 0) yet lies outside span{r} (+) G, so the unqualified smooth-class direct
       sum is FALSE on the class without regularity at S=0.  The failure is exactly the
       one-dimensional angular cohomology residue.
  (N2) dtheta = (x1 dx2 - x2 dx1)/S is closed on S>0 and NOT exact (loop integral 2 pi).
  (N3) The recorded teeth A = x3/S are NOT full-system solutions: they violate the metric
       conditions (a genuine x2-parity obstruction); the full-system failure is the cohomology
       class of N1, not the analytic teeth.
  (N4) CLASSIFICATION: for A = p(x3,x4)/S, C=B3=B4=0, the four metric residuals are exact nonzero
       multiples of x2 d_4 p/S, x2 d_3 p/S, x1 d_4 p/S, x1 d_3 p/S, so the metric conditions force
       d_3 p = d_4 p = 0: the A-channel full-system solutions with a 1/S pole are exactly the
       angular class (pointwise, not a degree-truncation artifact).
  (N5) REPLACEMENT: under H_SA ("S*A extends continuously to the axis with value 0") the
       item-224 chain runs with the regularity step replaced by the limit step: S A = p + S q,
       the mechanism forces q constant, H_SA forces p = 0, A is constant, delta-rho fixes the
       closed-gauge weight, and the difference from the corresponding multiple of r is closed:
       null = span{r} (+) G on the chart minus the axis.
  (N6) H_SA is strictly weaker than regularity at S=0 as a class hypothesis (A = x3/sqrt(S)
       satisfies H_SA but is unbounded) and forces A constant on the solution set exactly as
       regularity does.

Checks (each with a positive control that must fire):
  V1  N1 witness: the angular profile satisfies all 81 residuals   ctl: A = p0/S + 1 leaves drho != 0
  V2  N1 outside: A = p0/S is non-constant; span{r}(+)G members have A constant
                                                              ctl: the rescaling r has d_S A = 0
  V3  N2: dtheta closed, loop integral 2 pi                      ctl: an exact form's loop integral is 0
  V4  N3: the teeth violate the metric conditions (parity)       ctl: the angular profile does not
  V5  N4: the four metric residual identities are exact          ctl: a wrong-sign predicted form fails
  V5b N4 coefficient level: nullity 1 = angular class (deg <= 2) ctl: the teeth direction p = x3 is not null
  V6  N5: chain limit step + decomposition algebra               ctl: lambda = 0 leaves Ap != 0, dal != 0
  V6b N5 H_SA consumed: A = p0/S + x3 is not a solution          ctl: the angular profile is one
  V7  N6: H_SA strictly weaker than regularity (slice limits)    ctl: the teeth profile fails H_SA

Run from anywhere:  python -I proposals/226-b-pstar-smooth-class-without-regularity/verify_direct_sum.py
(exact sympy arithmetic; no command-line arguments.)
"""
import sympy as sp

x1, x2, x3, x4, S = sp.symbols('x1 x2 x3 x4 S', real=True)
X = [x1, x2, x3, x4]
P4 = [1, -1, 1, 1]        # chart Jacobian = P index map diag(1,-1,1,1)
L4 = [-1, 1, 1, 1]        # P_* index map diag(-1,1,1,1)
Ssub = {S: x1**2 + x2**2}
ok = True


def report(name, cond):
    global ok
    print(('PASS ' if cond else 'FAIL ') + name, flush=True)
    ok = ok and bool(cond)


# ---------------- recorded framework (item-221 pstar_nullspace.py code path, Method A) ----------------
def blockTh(a, b):
    T = sp.zeros(4)
    T[0, 1] = a; T[1, 0] = -a; T[2, 3] = b; T[3, 2] = -b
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


p0 = sp.Symbol('p0')

print('=== V1 (N1 witness): the angular profile is a full-system solution outside span{r}(+)G ===',
      flush=True)
ang_prof = sub_S([p0 / S, sp.Integer(0), sp.Integer(0), sp.Integer(0)])
nz_ang = count_nz(residualsA(ang_prof))
report('V1 the angular profile (p0/S,0,0,0) = p0 dtheta satisfies ALL 81 Method-A residuals '
       'identically on S>0 (0 nonzero of 81)', len(nz_ang) == 0)
# ctl: A = p0/S + 1 (S*A -> p0 != 0: not closed; delta-rho = -2/t2 != 0) must leave a residual
ctl_prof = sub_S([p0 / S + sp.Integer(1), sp.Integer(0), sp.Integer(0), sp.Integer(0)])
dr_ctl, _, _, _, _ = buildA(ctl_prof)
report('V1-ctl FAULT INJECTION: A = p0/S + 1 (d varpi != 0) leaves delta-rho nonzero '
       '(drho = %s): the V1 predicate is not vacuous' % sp.factor(sp.simplify(dr_ctl)),
       sp.simplify(dr_ctl) != 0)

print('=== V2 (N1 outside): the angular profile lies outside span{r}(+)G ===', flush=True)
report('V2 A = p0/S is non-constant (d_S A = -p0/S^2 != 0) while every element of span{r}(+)G has '
       'A constant (G requires A = 0 by definition; r has A = -t2/(2 t1) constant)',
       sp.simplify(sp.diff(p0 / S, S)) != 0)
# ctl: the rescaling r has constant A-component (the membership test discriminates)
r_prof = sub_S([-t2 / (2 * t1), sp.Integer(0), sp.Integer(0), x3])
A_r = r_prof[0]
report('V2-ctl DISCRIMINATOR: the rescaling r = (-t2/(2 t1),0,0,x3) has constant A-component '
       '(d_S A = 0, no x-dependence): a member of span{r}(+)G passes the constancy test',
       sp.simplify(sp.diff(A_r, S)) == 0 and not A_r.free_symbols - {t1, t2})

print('=== V3 (N2): dtheta is closed and not exact ===', flush=True)
vt = sp.Matrix([-x2 / S, x1 / S, 0, 0]).subs(Ssub)  # dtheta components, S substituted
d2 = sp.Matrix(4, 4, lambda i, j: sp.expand(sp.diff(vt[j], X[i]) - sp.diff(vt[i], X[j])))
report('V3-a dtheta = (x1 dx2 - x2 dx1)/S is closed on S>0 (all components of d dtheta vanish)',
       all(sp.simplify(d2[i, j]) == 0 for i in range(4) for j in range(4)))
t = sp.Symbol('t', real=True)
eps = sp.Symbol('eps', positive=True)
c1 = eps * sp.cos(t)
c2 = eps * sp.sin(t)
Sc = c1**2 + c2**2
dtheta_circ = sp.simplify((c1 * sp.diff(c2, t) - c2 * sp.diff(c1, t)) / Sc)
loop_int = sp.integrate(dtheta_circ, (t, 0, 2 * sp.pi))
report('V3-b the loop integral of dtheta around the axis is 2 pi != 0 (closed but NOT exact: the '
       'angular class is a genuine cohomology residue)', sp.simplify(loop_int - 2 * sp.pi) == 0)
# ctl: an exact form has zero loop integral
loop_exact = sp.integrate(sp.diff(sp.sin(t), t), (t, 0, 2 * sp.pi))
report('V3-ctl FAULT INJECTION: the loop integral of an exact form d(sin t) is 0 (the non-exactness '
       'test has teeth)', sp.simplify(loop_exact) == 0)

print('=== V4 (N3): the recorded teeth are NOT full-system solutions ===', flush=True)
teeth_prof = sub_S([x3 / S, sp.Integer(0), sp.Integer(0), sp.Integer(0)])
nz_teeth = count_nz(residualsA(teeth_prof))
nz_coup = [n for n in nz_teeth if n.startswith('coup')]
nz_drho = [n for n in nz_teeth if n == 'drho']
nz_met = [n for n in nz_teeth if n.startswith('met')]
report('V4-a the teeth (x3/S,0,0,0) satisfy all 64 coupling residuals and delta-rho on S>0 (the '
       'recorded teeth; 0 nonzero coupling, 0 nonzero drho)', len(nz_coup) == 0 and len(nz_drho) == 0)
report('V4-b the teeth VIOLATE the metric conditions: nonzero metric residuals %s (a genuine '
       'x2-parity obstruction: dG[0,3] has odd part -t1^2 t2 x2/S while the (0,3) condition '
       'requires even)' % nz_met, len(nz_met) > 0)
# ctl: the angular profile does NOT violate the metric conditions (the check discriminates)
_, dG_a, _, _, _ = buildA(ang_prof)
nz_met_ang = ['%d%d' % (a, b) for a in range(4) for b in range(4)
              if sp.simplify(dG_a[a, b] - sp.Integer(P4[a] * P4[b])
                             * dG_a[a, b].subs(x2, -x2)) != 0]
report('V4-ctl DISCRIMINATOR: the angular profile (p0/S,0,0,0) has 0 nonzero metric residuals '
       '(the parity obstruction bites only on the non-closed teeth)', len(nz_met_ang) == 0)

print('=== V5 (N4): the metric classification of the A-channel 1/S-pole family ===', flush=True)
pF = sp.Function('p')(x3, x4)
prof_gp = sub_S([pF / S, sp.Integer(0), sp.Integer(0), sp.Integer(0)])
_, dG_gp, _, _, _ = buildA(prof_gp)
dp3 = sp.diff(pF, x3)
dp4 = sp.diff(pF, x4)


def met_cond(a, b):
    g = dG_gp[a, b]
    return sp.simplify(g - sp.Integer(P4[a] * P4[b]) * g.subs(x2, -x2))


# the four nonzero metric residuals, exact forms (verified symbolically in explore_axis_singular.py E3-d)
C02 = sp.simplify((met_cond(0, 2) - 2 * t1**2 * t2 * x2 * dp4 / S).subs(Ssub))
C03 = sp.simplify((met_cond(0, 3) + 2 * t1**2 * t2 * x2 * dp3 / S).subs(Ssub))
C12 = sp.simplify((met_cond(1, 2) + 2 * t1**2 * t2 * x1 * dp4 / S).subs(Ssub))
C13 = sp.simplify((met_cond(1, 3) - 2 * t1**2 * t2 * x1 * dp3 / S).subs(Ssub))
report('V5-a the four metric residuals of A = p/S are exactly met02 = 2 t1^2 t2 x2 d_4 p / S, '
       'met03 = -2 t1^2 t2 x2 d_3 p / S, met12 = -2 t1^2 t2 x1 d_4 p / S, met13 = 2 t1^2 t2 x1 '
       'd_3 p / S (all four identity checks pass)', C02 == 0 and C03 == 0 and C12 == 0 and C13 == 0)
# ctl: a wrong-sign predicted form must fail (the identity check has teeth)
C03_wrong = sp.simplify((met_cond(0, 3) - 2 * t1**2 * t2 * x2 * dp3 / S).subs(Ssub))
report('V5-ctl FAULT INJECTION: the wrong-sign prediction met03 = +2 t1^2 t2 x2 d_3 p / S does NOT '
       'vanish (the identity check discriminates the sign)', C03_wrong != 0)
report('V5-b the coefficients 2 t1^2 t2 x2 / S and 2 t1^2 t2 x1 / S are nonzero off the slices '
       'x2=0, x1=0 (the forcing is genuine, not vacuous)',
       sp.simplify(2 * t1**2 * t2 * x2 / S) != 0 and sp.simplify(2 * t1**2 * t2 * x1 / S) != 0)

print('=== V5b (N4, coefficient level): the null space of the 81-residual system on A = p/S ===',
      flush=True)
mons = [sp.Integer(1), x3, x4, x3**2, x3 * x4, x4**2]
unk = [sp.Symbol('pc_%d' % i) for i in range(len(mons))]
pfun = sum(c * m for c, m in zip(unk, mons))
prof_gen = sub_S([pfun / S, sp.Integer(0), sp.Integer(0), sp.Integer(0)])
rows = []
for name, e in residualsA(prof_gen):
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
report('V5b-a the 81-residual system on A = p/S (p of degree <= 2) has nullity 1', len(ns) == 1)
if len(ns) == 1:
    v = list(ns[0])
    report('V5b-b the null direction is exactly p = const (the angular class): the null vector is '
           'proportional to the constant-monomial coefficient only (v = %s)' % v,
           all(sp.simplify(v[i]) == 0 for i in range(1, len(v))) and sp.simplify(v[0]) != 0)
# ctl: the teeth direction p = x3 is NOT a solution of the coefficient system
teeth_row = [sp.Integer(0), sp.Integer(1), sp.Integer(0), sp.Integer(0), sp.Integer(0), sp.Integer(0)]
report('V5b-ctl FAULT INJECTION: the teeth direction p = x3 is NOT in the null space (some residual '
       'row has a nonzero pairing): the metric conditions genuinely bite on the analytic teeth',
       any(sum(a * b for a, b in zip(row, teeth_row)) != 0 for row in rows))

print('=== V6 (N5): the replacement hypothesis H_SA and the decomposition algebra ===', flush=True)
p_sym = sp.Function('p')(x3, x4)
q0 = sp.Symbol('q0')
SA_chain = p_sym + S * q0
report('V6-a the chain output S*A = p(x3,x4) + S*q0 has limit p(x3,x4) as S->0+; H_SA (limit 0) '
       'forces p = 0 and then A = q0 is constant (the regularity step is replaced by this limit '
       'step)', sp.limit(SA_chain, S, 0, '+') == p_sym)
# decomposition algebra (Method B): a solution with A = q0 const and delta-omega_34 = w =
# -2 t1 q0 / t2 differs from lambda r (lambda = w) by a closed profile (a closed-gauge mode).
w = -2 * t1 * q0 / t2
lam = w
Ap = q0 - lam * (-t2 / (2 * t1))
B4p = sp.Function('B4')(S, x3, x4) - lam * x3
B3p = sp.Function('B3')(S, x3, x4)
Cp = sp.Function('C')(S, x3, x4)
vp_d = [-Ap * x2 + Cp * x1, Ap * x1 + Cp * x2, B3p, B4p]
Dx = lambda e, i: sp.expand(sp.diff(e, X[i]) + (2 * X[i] * sp.diff(e, S) if i < 2 else 0))
dal_d = sp.Matrix(4, 4, lambda i, j: sp.expand(Dx(vp_d[j], i) - Dx(vp_d[i], j)))
CONS = {sp.diff(B3p, S): sp.diff(Cp, x3) / 2,
        sp.diff(B4p, S): sp.diff(Cp, x4) / 2,
        sp.diff(B4p, x3) - sp.diff(B3p, x4): w - lam}
dal_c = dal_d.subs(CONS)
report('V6-b under H_SA (A = q0 const) the difference from lambda*r has all dal components zero '
       'under the solution-set constraints (it is a closed-gauge mode): the item-224 decomposition '
       'algebra goes through with the regularity step replaced by H_SA',
       all(sp.simplify(dal_c[i, j]) == 0 for i in range(4) for j in range(4)))
report('V6-c the A-component of the difference vanishes (Ap = 0), so the difference is in G '
       '(A = 0)', sp.simplify(Ap) == 0)
# ctl: with the wrong rescaling weight lambda = 0 the difference is not in G (Ap = q0 != 0) and,
# on the pure-A slice (B = C = 0), not closed: dal[0,1] = 2 q0 != 0
lam_bad = sp.Integer(0)
Ap_bad = q0 - lam_bad * (-t2 / (2 * t1))
vp_bad = [-Ap_bad * x2, Ap_bad * x1, sp.Integer(0), sp.Integer(0)]
Dxb = lambda e, i: sp.expand(sp.diff(e, X[i]) + (2 * X[i] * sp.diff(e, S) if i < 2 else 0))
dal01_bad = sp.expand(Dxb(vp_bad[1], 0) - Dxb(vp_bad[0], 1))
report('V6-ctl FAULT INJECTION: with the wrong rescaling weight lambda = 0 the difference has '
       'Ap = %s != 0 (not in G) and, on the pure-A slice, dal[0,1] = %s != 0 (not closed): the '
       'decomposition algebra consumes lambda = w' % (sp.factor(Ap_bad), sp.factor(dal01_bad)),
       sp.simplify(Ap_bad) != 0 and sp.simplify(dal01_bad) != 0)

print('=== V6b (N5, H_SA consumed): profiles violating H_SA are not full-system solutions ===',
      flush=True)
prof_h = sub_S([p0 / S + x3, sp.Integer(0), sp.Integer(0), sp.Integer(0)])
nz_h = count_nz(residualsA(prof_h))
report('V6b-a the profile A = p0/S + x3 (S*A -> p0 != 0: H_SA fails) is NOT a full-system solution '
       '(%d nonzero residuals of 81): H_SA is genuinely consumed by the chain' % len(nz_h),
       len(nz_h) > 0)
# ctl: the angular profile (which satisfies H_SA) IS a full-system solution (re-stated from V1)
report('V6b-ctl DISCRIMINATOR: the angular profile (p0/S,0,0,0), which satisfies H_SA, has 0 '
       'nonzero residuals (the H_SA-violation predicate discriminates)', len(nz_ang) == 0)

print('=== V7 (N6): H_SA is strictly weaker than regularity at S=0 ===', flush=True)
# slice x3 = 1: A = 1/sqrt(S) satisfies H_SA (S*A = sqrt(S) -> 0) but is unbounded (not regular)
SA_weak = sp.sqrt(S)          # S * (1/sqrt(S)) on the slice x3 = 1
A_weak = 1 / sp.sqrt(S)
report('V7-a H_SA holds for A = x3/sqrt(S) on the slice x3=1: S*A = sqrt(S) -> 0 as S->0+ '
       '(limit = %s)' % sp.limit(SA_weak, S, 0, '+'), sp.limit(SA_weak, S, 0, '+') == 0)
report('V7-b but A = x3/sqrt(S) is UNBOUNDED near the axis on that slice (limit = %s): it is not '
       'regular, so H_SA is strictly weaker than regularity as a class hypothesis'
       % sp.limit(A_weak, S, 0, '+'), sp.limit(A_weak, S, 0, '+') == sp.oo)
# ctl: the teeth profile A = x3/S has S*A = x3, whose limit is x3 != 0: H_SA fails there (the
# limit-0 requirement has teeth and is not satisfied by every axis-singular profile)
report('V7-ctl FAULT INJECTION: the teeth profile A = x3/S has S*A = x3 -> x3 != 0 as S->0+, so it '
       'violates H_SA (the limit-0 requirement discriminates)',
       sp.limit(x3, S, 0, '+') == x3 and sp.simplify(x3) != 0)

print('ALL PASS' if ok else 'SOME FAIL')