"""Item 223 exploration part 2 (FIXED): the FULL 64-residual coupling system on smooth profiles;
the singular-profile teeth (is regularity at S=0 essential?); the (2,3)-block constraint.

FIX vs the first run: the teeth routine mapped D(e,2) to d/dS (off-by-two).  This version uses
the same Dx as the main path (D(e,i) = d_i e + 2 x_i d_S e for i<2, else d_i e) with the profile
substituted as an explicit expression, then substitutes S := x1^2+x2^2 and tests identically-zero
vanishing as a rational function of (x1,x2,x3,x4) (a rational function vanishing on the dense set
S>0 vanishes identically).

E0  the recorded dal forms (appH L2697) as S-formal avatars (fixed check).
T1  the 64 Method-B residuals as (x1,x2)-polynomials with jet coefficients (structure).
T2  the singular teeth A = x3/S (smooth on S>0, d_3 A = 1/S != 0, singular at S=0): which of the
    64 residuals vanish after S:=x1^2+x2^2?  Decides whether regularity at S=0 is essential for
    the FULL coupling system or only for the four-residual proof route.
T3  a two-parameter teeth family A = x3/S^a (a>0): for which a does the full coupling system on
    S>0 hold while a reduced condition is violated?  Maps the exact obstruction.
T4  the (2,3)-block residuals: the coupling system's constraint on d_S(dal_23).

Run from the repository root:  python proposals/223-b-pstar-smooth-class-claim8/explore_smooth2.py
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


AgF = sp.Function('A')(S, x3, x4)
CF = sp.Function('C')(S, x3, x4)
B3F = sp.Function('B3')(S, x3, x4)
B4F = sp.Function('B4')(S, x3, x4)
PROF = [AgF, CF, B3F, B4F]
Thb = blockTh(t1, t2)


def varpi_of(prof):
    A, C, B3, B4 = prof
    return [-A * x2 + C * x1, A * x1 + C * x2, B3, B4]


def Dx(e, i):
    out = sp.diff(e, X[i])
    if i < 2:
        out += 2 * X[i] * sp.diff(e, S)
    return sp.expand(out)


def dal_of(prof):
    vp = varpi_of(prof)
    return sp.Matrix(4, 4, lambda i, j: sp.expand(Dx(vp[j], i) - Dx(vp[i], j)))


def resid(prof, c, n, m):
    dal = dal_of(prof)
    Th1 = sp.expand(-(Thb * dal * Thb))
    Nnm = sp.expand(sum(Thb[a, c] * Dx(Th1[n, m], a) for a in range(4)))
    return sp.expand(Nnm
                     - sp.Integer(P4[c] * L4[n] * L4[m]) * Nnm.subs(x2, -x2))


def residA(prof, c, n, m):
    """Method-A residual: substitute S:=x1^2+x2^2 into the profile expressions, plain partials."""
    profA = [sp.expand(p.subs(S, x1**2 + x2**2)) for p in prof]
    vp = varpi_of(profA)
    DA = lambda e, i: sp.expand(sp.diff(e, X[i]))
    dal = sp.Matrix(4, 4, lambda i, j: sp.expand(DA(vp[j], i) - DA(vp[i], j)))
    Th1 = sp.expand(-(Thb * dal * Thb))
    Nnm = sp.expand(sum(Thb[a, c] * DA(Th1[n, m], a) for a in range(4)))
    return sp.expand(Nnm - sp.Integer(P4[c] * L4[n] * L4[m]) * Nnm.subs(x2, -x2))


print('=== E0: recorded dal forms (appH L2697), S-formal avatars ===', flush=True)
dalB = dal_of(PROF)
avatar01 = 2 * AgF + 2 * (x1**2 + x2**2) * sp.diff(AgF, S)
e0_ok = sp.simplify(dalB[0, 1] - avatar01) == 0
rec_mixed = {
    (0, 2): x1 * (2 * sp.diff(B3F, S) - sp.diff(CF, x3)) + x2 * sp.diff(AgF, x3),
    (0, 3): x1 * (2 * sp.diff(B4F, S) - sp.diff(CF, x4)) + x2 * sp.diff(AgF, x4),
    (1, 2): x2 * (2 * sp.diff(B3F, S) - sp.diff(CF, x3)) - x1 * sp.diff(AgF, x3),
    (1, 3): x2 * (2 * sp.diff(B4F, S) - sp.diff(CF, x4)) - x1 * sp.diff(AgF, x4),
}
for (i, b), rec in rec_mixed.items():
    e0_ok = e0_ok and sp.simplify(dalB[i, b] - rec) == 0
report('E0 dal avatars match the recorded appH L2697 forms', e0_ok)

print('=== T1: structure of the 64 Method-B residuals ===', flush=True)
zero_res = []
sup_map = {}
for c in range(4):
    for n in range(4):
        for m in range(4):
            rb = resid(PROF, c, n, m)
            poly = sp.Poly(rb, x1, x2)
            if all(cf == 0 for cf in poly.coeffs()):
                zero_res.append((c, n, m))
            else:
                for mono in poly.monoms():
                    sup_map.setdefault(mono, []).append((c, n, m))
print('   identically-zero components (%d): %s' % (len(zero_res), zero_res), flush=True)
print('   monomial support (mono -> count): %s'
      % {mono: len(v) for mono, v in sorted(sup_map.items())}, flush=True)
report('T1 the coupling system has 64 components, %d nonzero (the item-222 record: 40 nonzero)'
       % (64 - len(zero_res)), 64 - len(zero_res) == 40)

print('=== T2: singular teeth A = x3/S (Method A, S:=x1^2+x2^2) ===', flush=True)
teeth_prof = [x3 / S, sp.Integer(0), sp.Integer(0), sp.Integer(0)]
nz = []
for c in range(4):
    for n in range(4):
        for m in range(4):
            r = sp.simplify(residA(teeth_prof, c, n, m))
            if r != 0:
                nz.append(((c, n, m), r))
print('   A=x3/S: %d / 64 residuals NONZERO in Method A (S substituted):' % len(nz), flush=True)
for k, r in nz:
    print('      Res%s = %s' % (k, r), flush=True)
print('   the four proof-route residuals:', flush=True)
for k in [(3, 0, 1), (2, 0, 1), (0, 0, 3), (0, 0, 2)]:
    c, n, m = k
    print('      Res%s = %s' % (k, sp.simplify(residA(teeth_prof, c, n, m))), flush=True)

print('=== T3: teeth family A = x3/S^a, a = 1/2, 1, 2, 3 (Method A) ===', flush=True)
for a in [sp.Rational(1, 2), 1, 2, 3]:
    prof_a = [x3 / S**a, sp.Integer(0), sp.Integer(0), sp.Integer(0)]
    nz_a = []
    for c in range(4):
        for n in range(4):
            for m in range(4):
                r = sp.simplify(residA(prof_a, c, n, m))
                if r != 0:
                    nz_a.append((c, n, m))
    # d_3 A = S^{-a} != 0 for all a: the reduced condition R1 is violated for every a
    print('   a=%s: d_3A = S^(-%s) != 0 (R1 violated); %d/64 residuals nonzero: %s'
          % (a, a, len(nz_a), nz_a), flush=True)

print('=== T4: the (2,3)-block residuals (general smooth profiles) ===', flush=True)
for k in [(0, 2, 3), (1, 2, 3), (2, 2, 3), (3, 2, 3)]:
    r = sp.collect(sp.expand(resid(PROF, *k)),
                   [sp.diff(B4F, x3, S), sp.diff(B3F, x4, S)], evaluate=False)
    print('   Res%s = %s' % (k, r), flush=True)
# the constraint: Res(0,2,3) and Res(1,2,3) force d_S(dal_23) = 0 (t1,t2 != 0)
d23 = sp.diff(B4F, x3) - sp.diff(B3F, x4)
c023 = sp.collect(sp.expand(resid(PROF, 0, 2, 3)), sp.diff(d23, S), evaluate=False)
c123 = sp.collect(sp.expand(resid(PROF, 1, 2, 3)), sp.diff(d23, S), evaluate=False)
print('   Res(0,2,3) in terms of d_S(dal_23): %s' % c023, flush=True)
print('   Res(1,2,3) in terms of d_S(dal_23): %s' % c123, flush=True)

print('DONE' if ok else 'SOME FAIL')