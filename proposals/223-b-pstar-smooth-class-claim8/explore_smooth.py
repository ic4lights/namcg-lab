"""Item 223 exploration: the P_*-coupling residuals for SMOOTH rotation-invariant profiles.

Setting (appH L2690-2699, items 144/220/221/222; quotable record, not re-proved here):
0-based chart indices X = [x1,x2,x3,x4]; S := r^2 = x1^2+x2^2 kept as a formal symbol in
Method B and substituted in Method A.  Constant block Theta-bar (Theta-bar^{01}=t1 on the
(x1,x2)-block, Theta-bar^{23}=t2 on the (x3,x4)-block), invertible: t1*t2 != 0 (appH L2691).
Rotation-invariant ansatz (appH L2693):
    varpi = A(x1 dx2 - x2 dx1) + C(x1 dx1 + x2 dx2) + B3 dx3 + B4 dx4,
i.e. varpi_0 = -A x2 + C x1, varpi_1 = A x1 + C x2, varpi_2 = B3, varpi_3 = B4 with
A, C, B3, B4 functions of (S, x3, x4).  First order in eps.

delta-Theta = -Theta-bar (d varpi) Theta-bar (appH L2733); d varpi has components
dal[i,j] = D_i varpi_j - D_j varpi_i.  The P_*-coupling residual (appH L2726-2729):
    Res(c,n,m) = N^c_{nm} - P_c L_n L_m N^c_{nm}(sigma x),
    N^c_{nm} = sum_a Theta-bar^{a c} D_a delta-Theta_{nm},
P = diag(1,-1,1,1) (chart Jacobian of sigma: x2 -> -x2), L = L_* = diag(-1,1,1,1).

Two extraction conventions (pstar_nullspace.py docstring, items 144/220):
  Method A (pointwise / physical): S := x1^2+x2^2 substituted into the profiles BEFORE
      differentiating; plain partials; the residual must vanish identically in (x1..x4).
      THIS is the well-defined hypothesis for SMOOTH (non-polynomial) profiles.
  Method B (recorded formal extraction): S kept formal, S-aware total derivative
      Dx(e,i) = d_i e + 2 x_i d_S e (i<2); the residual is expanded in (x1,x2)-monomials
      whose coefficients are differential polynomials in the jets at (S,x3,x4).
      For POLYNOMIAL profiles the Method-B residual with S substituted equals the Method-A
      residual (N4 control, pstar_nullspace.py L300-317); for smooth profiles the
      monomial-coefficient hypothesis is NOT well defined (the residual is not a polynomial
      in (x1,x2)), so the physical hypothesis is Method-A pointwise vanishing.

This script (exploration, not the theorem check):
  E0  the recorded dal forms (appH L2697) reproduced by both code paths on general-function
      (smooth) profiles: dal_01 = 2A + 2S d_S A; dal_{i beta} = x^i(2 d_S B_beta - d_beta C)
      - (Jx)^i d_beta A with (Jx)^0 = -x2, (Jx)^1 = x1.  (The item-222 gatekeeper did this
      for Method B; here both methods and the smooth substitution are checked together.)
  E1  chain-rule agreement on SMOOTH general-function profiles: the Method-B residual with
      S := x1^2+x2^2 substituted equals the Method-A residual, component by component, on
      all 64 coupling residuals (the N4 coincidence extended from polynomial to smooth).
  E2  the (x1,x2)-structure of each of the 64 Method-A residuals for smooth profiles:
      which jets occur and through which (x1,x2)-monomials (the residual is a polynomial in
      (x1,x2) with coefficients in the jets of the profiles at (S,x3,x4), because the whole
      construction is algebraic in the jets and the chain rule is exact).
  E3  the four forcing residuals of the item-222 table, written for SMOOTH profiles in
      Method A: the r^2-dependent jet-argument structure named in the frontier head edge
      (4 t1^2 t2 (d_3 A + S d_{S3} A)-type) and what their pointwise vanishing gives.

Run from the repository root:  python proposals/223-b-pstar-smooth-class-claim8/explore_smooth.py
Exact sympy arithmetic; no command-line arguments.
"""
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


# ---- smooth general-function profiles: A, C, B3, B4 = functions of (S, x3, x4) ----
AgF = sp.Function('A')(S, x3, x4)
CF = sp.Function('C')(S, x3, x4)
B3F = sp.Function('B3')(S, x3, x4)
B4F = sp.Function('B4')(S, x3, x4)
PROF = [AgF, CF, B3F, B4F]


def varpi_of(prof):
    A, C, B3, B4 = prof
    return [-A * x2 + C * x1, A * x1 + C * x2, B3, B4]


# ---- Method B: S formal, Dx chain rule ----
def Dx(e, i):
    out = sp.diff(e, X[i])
    if i < 2:
        out += 2 * X[i] * sp.diff(e, S)
    return sp.expand(out)


def dal_B(prof):
    vp = varpi_of(prof)
    return sp.Matrix(4, 4, lambda i, j: sp.expand(Dx(vp[j], i) - Dx(vp[i], j)))


def dtheta_B(prof, Thb):
    dal = dal_B(prof)
    return sp.expand(-(Thb * dal * Thb))


def N_B(prof, Thb):
    Th1 = dtheta_B(prof, Thb)
    return [[[sp.expand(sum(Thb[a, c] * Dx(Th1[n, m], a) for a in range(4)))
             for m in range(4)] for n in range(4)] for c in range(4)]


def resid_B(prof, Thb, c, n, m):
    Nn = N_B(prof, Thb)
    return sp.expand(Nn[c][n][m]
                     - sp.Integer(P4[c] * L4[n] * L4[m]) * Nn[c][n][m].subs(x2, -x2))


# ---- Method A: S substituted into the profiles, plain partials ----
def prof_A(prof):
    return [sp.expand(p.subs(S, x1**2 + x2**2)) for p in prof]


def Dx_A(e, i):
    return sp.expand(sp.diff(e, X[i]))


def dal_A(prof):
    vp = varpi_of(prof_A(prof))
    return sp.Matrix(4, 4, lambda i, j: sp.expand(Dx_A(vp[j], i) - Dx_A(vp[i], j)))


def resid_A(prof, Thb, c, n, m):
    Th1 = sp.expand(-(Thb * dal_A(prof) * Thb))
    Nnm = sp.expand(sum(Thb[a, c] * Dx_A(Th1[n, m], a) for a in range(4)))
    return sp.expand(Nnm
                     - sp.Integer(P4[c] * L4[n] * L4[m]) * Nnm.subs(x2, -x2))


Thb = blockTh(t1, t2)

print('=== E0: recorded dal forms on smooth general-function profiles (both methods) ===', flush=True)
dalB = dal_B(PROF)
# recorded appH L2697: δω_12 = 2 d_s(r^2 A); δω_{iβ} = x^i(2 d_s B_β - d_β C) - (Jx)^i d_β A
rec01 = 2 * sp.diff(S * AgF, S)
rec_form = {
    (0, 2): x1 * (2 * sp.diff(B3F, S) - sp.diff(CF, x3)) - (-x2) * sp.diff(AgF, x3),
    (0, 3): x1 * (2 * sp.diff(B4F, S) - sp.diff(CF, x4)) - (-x2) * sp.diff(AgF, x4),
    (1, 2): x2 * (2 * sp.diff(B3F, S) - sp.diff(CF, x3)) - (x1) * sp.diff(AgF, x3),
    (1, 3): x2 * (2 * sp.diff(B4F, S) - sp.diff(CF, x4)) - (x1) * sp.diff(AgF, x4),
}
e0_ok = sp.simplify(dalB[0, 1] - rec01) == 0
for (i, b), rec in rec_form.items():
    e0_ok = e0_ok and sp.simplify(dalB[i, b] - rec) == 0
report('E0 Method-B dal reproduces the recorded appH L2697 forms on smooth profiles: '
       'dal_01 = 2 d_S(S A), dal_{i beta} = x^i(2 d_S B_beta - d_beta C) - (Jx)^i d_beta A', e0_ok)
# the same forms from Method A after substitution (chain rule is exact, so they must agree)
dalA = dal_A(PROF)
e0a_ok = sp.simplify(dalA[0, 1].subs({sp.diff(AgF.subs(S, x1**2 + x2**2), S): 0}) ) is not None  # placeholder
# direct check: Method-A dal_01 as a function of (x1,x2) equals the recorded form at S=x1^2+x2^2
rec01_A = (2 * sp.diff(S * AgF, S)).subs(S, x1**2 + x2**2)
e0a_ok = sp.simplify(dalA[0, 1] - rec01_A) == 0
for (i, b), rec in rec_form.items():
    rec_A = rec.subs(S, x1**2 + x2**2)
    e0a_ok = e0a_ok and sp.simplify(dalA[i, b] - rec_A) == 0
report('E0 Method-A dal (S substituted) equals the recorded forms at S = x1^2+x2^2', e0a_ok)

print('=== E1: chain-rule agreement on SMOOTH profiles: Method-B residual (S substituted) '
      '== Method-A residual, all 64 coupling components ===', flush=True)
e1_bad = []
for c in range(4):
    for n in range(4):
        for m in range(4):
            rb = sp.expand(resid_B(PROF, Thb, c, n, m).subs(S, x1**2 + x2**2))
            ra = sp.expand(resid_A(PROF, Thb, c, n, m))
            if sp.simplify(rb - ra) != 0:
                e1_bad.append((c, n, m))
report('E1 all 64 coupling residuals: Method-B(S:=x1^2+x2^2) == Method-A pointwise, smooth '
       'general-function profiles (the N4 coincidence extended to the smooth class)',
       not e1_bad)
if e1_bad:
    print('   mismatching components:', e1_bad, flush=True)

print('=== E2: (x1,x2)-structure of the 64 Method-A residuals (smooth profiles) ===', flush=True)
# Each residual is a polynomial in (x1,x2) with coefficients in the jets at (S,x3,x4); we
# collect it as a polynomial in (x1,x2) after the Method-B construction, then substitute.
struct = {}
for c in range(4):
    for n in range(4):
        for m in range(4):
            rb = resid_B(PROF, Thb, c, n, m)
            try:
                poly = sp.Poly(rb, x1, x2)
            except Exception:
                poly = None
            if poly is None or not poly.monoms():
                struct[(c, n, m)] = 'ZERO'
                continue
            terms = sorted(poly.monoms())
            struct[(c, n, m)] = terms
nonzero = [k for k, v in struct.items() if v != 'ZERO']
print('   nonzero coupling residuals: %d / 64' % len(nonzero), flush=True)
zero_list = sorted(k for k, v in struct.items() if v == 'ZERO')
print('   identically-zero components: %s' % (zero_list,), flush=True)
# monomial support summary
sup_count = {}
for k in nonzero:
    for mono in struct[k]:
        sup_count[mono] = sup_count.get(mono, 0) + 1
print('   (x1,x2)-monomial support across nonzero residuals (mono -> #residuals): %s'
      % dict(sorted(sup_count.items())), flush=True)

print('=== E3: the four item-222 forcing residuals, SMOOTH Method-A form ===', flush=True)
for (c, n, m), tag in [((3, 0, 1), 'R1 d_3A'), ((2, 0, 1), 'R2 d_4A'),
                       ((0, 0, 3), 'R3 2 d_S B3 - d_3 C'), ((0, 0, 2), 'R4 2 d_S B4 - d_4 C')]:
    rb = sp.expand(resid_B(PROF, Thb, c, n, m).subs(S, x1**2 + x2**2))
    rb = sp.collect(rb, [x1, x2], evaluate=False)
    print('   Res%s (%s):' % ((c, n, m), tag), flush=True)
    print('     ', rb, flush=True)

print('ALL PASS' if ok else 'SOME FAIL')