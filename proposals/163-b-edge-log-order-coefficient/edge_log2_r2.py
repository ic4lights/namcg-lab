# edge_log2_r2.py -- proposal 163 round 2, math verification part 2 (supersedes
# edge_log2_r1.py, which stays on disk untouched as the pinned r1 record).
#
# R1/R2 revision per review-r1.md: the r1 script's "flag" was a MISPAIRING. The
# conjugation of D_w = -w^{-1} div(w grad) gives  e^{s/2} D_w e^{-s/2}
# = -lap + V  with  V = +lap(s)/2 + |grad s|^2/4  (identity unchanged, r1 had
# the identity right). Under the manuscript's own convention (operator
# -lap + E, a1 = tr(R/6 - E); L2838/L2841, eq:O-eta/eq:a0a1) the endomorphism
# is E = +V, so the printed density of the paragraph "Contacts." is correct
# for ALL w (gatekeeper mine_conj.py C1-C6; ruling: flag withdrawn, live text
# upheld). The r1 checks S5.printed-vs-derived-* substituted E = -V into the
# R/6 - E slot; they are relabeled below as comparisons of the MISPAIRED
# density, and the positive checks printed == derived with E = +V (mirror of
# C4) and printed -> -R/(24 pi) at w = 1 (mirror of C6) are ADDED as true
# equality checks, each with a mutated (wrong-claim) control that must FIRE.
#
# Sections:
#  S5r2 conjugation and the endomorphism pairing (corrections above)
#  S6   recorded twist and contact-constant identities (unchanged from r1)
#
# Run from the repository root:
#   python -I proposals/163-b-edge-log-order-coefficient/edge_log2_r2.py
# Expected: "S5r2..S6 done: PASS=.. FAIL=0 FIRED=.. DEAD=0" then "EDGELOG2R2 PASS".
#
# Symbolic output is a check, not a proof.
import sys

import sympy as sp

PASS = FAIL = FIRED = DEAD = 0


def ck(name, cond):
    global PASS, FAIL
    if cond:
        PASS += 1
        print('PASS %s' % name)
    else:
        FAIL += 1
        print('FAIL %s' % name)


def ctl(name, probe):
    # probe() returns True when a mutated (wrong) claim is detected as wrong,
    # i.e. when the control FIRES.
    global FIRED, DEAD
    if probe():
        FIRED += 1
        print('FIRED %s' % name)
    else:
        DEAD += 1
        print('DEAD-CONTROL %s' % name)


print('symbolic output is a check, not a proof')
print('== S5r2 conjugation of the weighted edge operator (conformal gauge) ==')
x, y = sp.symbols('x y', real=True)
phi = sp.Function('phi')(x, y)
sg = sp.Function('sigma')(x, y)
vv = sp.Function('v')(x, y)
ef = sp.exp(2*phi)


def lap(f):  # Laplace-Beltrami of g = exp(2 phi) (dx^2+dy^2)
    return sp.simplify(sp.expand((sp.diff(f, x, 2) + sp.diff(f, y, 2))/ef))


def grad2(f):
    return (sp.diff(f, x)**2 + sp.diff(f, y)**2)/ef


def Dw(u):  # -w^{-1} div(w grad u), w = exp(sigma)
    w = sp.exp(sg)
    fx = sp.diff(w*sp.diff(u, x), x)
    fy = sp.diff(w*sp.diff(u, y), y)
    return sp.simplify(sp.expand(-sp.exp(-sg)*sp.exp(-2*phi)*(fx + fy)))


V = sp.expand(lap(sg)/2 + grad2(sg)/4)
lhs = sp.simplify(sp.expand(sp.exp(sg/2)*Dw(sp.exp(-sg/2)*vv)))
ck('S5r2.conj-identity-is-minus-lap-plus-V',
   sp.simplify(lhs - (-lap(vv) + V*vv)) == 0)
ck('S5r2.conj-operator-not-minus-lap-minus-V',
   sp.simplify(lhs - (-lap(vv) - V*vv)) != 0)
# opposite conjugation direction fails (identity non-symmetric, as in r1)
lhs_wrong = sp.simplify(sp.expand(sp.exp(-sg/2)*Dw(sp.exp(sg/2)*vv)))
ck('S5r2.conj-not-symmetric', sp.simplify(lhs_wrong - (-lap(vv) + V*vv)) != 0)
# sign of V inside the conjugation is rigid (flipping lap(sg) sign fails)
V_flip = sp.expand(-lap(sg)/2 + grad2(sg)/4)
ck('S5r2.V-sign-rigid', sp.simplify(lhs - (-lap(vv) + V_flip*vv)) != 0)
# free density at w=1 (E=0): -(R/6)/(4 pi) = -R/(24 pi)
R = sp.simplify(-2*sp.expand(sp.diff(phi, x, 2) + sp.diff(phi, y, 2))/ef)
ck('S5r2.free-density-is-minus-R-over-24pi',
   sp.simplify(-(R/6)/(4*sp.pi) + R/(24*sp.pi)) == 0)

# ---- the corrected pairing (manuscript convention: operator -lap+E, density
# bracket tr(R/6 - E), so E = +V): printed density EQUALS derived density.
dens_printed = sp.expand(-(R/6 - lap(sg)/2 - grad2(sg)/4)/(4*sp.pi))
dens_derived = sp.expand(-(R/6 - V)/(4*sp.pi))
ck('S5r2.printed-equals-derived-with-E=+V (C4 mirror, TRUE equality)',
   sp.simplify(dens_printed - dens_derived) == 0)
ctl('S5r2.C.pairing-is-not-vacuous-E=-V-fails',
    lambda: sp.simplify(dens_printed + (R/6 + V)/(4*sp.pi)) != 0)

# ---- the r1 mispairing, now labelled as such: E = -V inserted into R/6 - E
dens_mispair = sp.expand(-(R/6 + V)/(4*sp.pi))
ck('S5r2.mispair-E=-V-not-equal-printed (r1 flag was a mispair)',
   sp.simplify(dens_mispair - dens_printed) != 0)
ck('S5r2.mispair-minus-printed-is-minusV-over-2pi (r1 flag identity, relabelled)',
   sp.simplify((dens_mispair - dens_printed) + V/(2*sp.pi)) == 0)
ck('S5r2.derived-minus-mispair-is-plusV-over-2pi (C5 mirror)',
   sp.simplify((dens_derived - dens_mispair) - V/(2*sp.pi)) == 0)
ctl('S5r2.C.diff-coefficient-doubling-detected',
    lambda: sp.simplify((dens_derived - dens_mispair) - V/sp.pi) != 0)

# ---- printed reduces to -R/(24 pi) at w = 1 (mirror of C6): TRUE equality
zero_sg = {sp.Derivative(sg, x): 0, sp.Derivative(sg, y): 0,
           sp.Derivative(sg, x, 2): 0, sp.Derivative(sg, y, 2): 0}
ck('S5r2.printed-reduces-at-constant-w (C6 mirror, TRUE equality)',
   sp.simplify(dens_printed.subs(zero_sg) + R/(24*sp.pi)) == 0)
ctl('S5r2.C.nonconstant-w-shifts-density',
    lambda: sp.simplify(dens_printed.subs({sp.Derivative(sg, x, 2): 1,
                                           sp.Derivative(sg, y, 2): 1,
                                           sp.Derivative(sg, x): 1,
                                           sp.Derivative(sg, y): 0})
                        + R/(24*sp.pi)) != 0)
ctl('S5r2.C-Dw-reduces-to-laplacian-only-at-constant-w',
    lambda: (sp.simplify(sp.expand(Dw(vv).subs(sg, 0) + lap(vv))) == 0
             and sp.simplify(sp.expand(Dw(vv) + lap(vv))) != 0))

print('== S6 recorded twist and contact-constant identities (as r1) ==')
for nv in (1, 3, 5, 7, 9):
    ks = [sp.Rational(k, nv) for k in range(-(nv - 1)//2, (nv - 1)//2 + 1)]
    s = sp.Add(*[kk**2 for kk in ks])
    ck('S6.dirac-twist-sum(n=%d)' % nv, sp.simplify(s - (nv**2 - 1)/(12*nv)) == 0)
ctl('S6.C-twist-formula-mutated',
    lambda: sp.Add(*[sp.Rational(k, 5)**2 for k in range(-2, 3)])
    - sp.Rational(5**2 + 1, 12*5) != 0)


def B3(t):
    return t**3 - sp.Rational(3, 2)*t**2 + t/2


for nv in (2, 3, 4, 5, 6, 7, 8):
    s = sp.Add(*[B3(sp.Rational(k, nv)) for k in range(nv)])
    ck('S6.bosonic-B3-sum-vanishes(n=%d)' % nv, sp.simplify(s) == 0)
aa = sp.symbols('a', real=True)
b2 = aa**2 - aa + sp.Rational(1, 6)
ck('S6.B2-symmetric', sp.simplify(b2 - b2.subs(aa, 1 - aa)) == 0)
nn2 = sp.symbols('n', positive=True)
Cna = b2/(2*nn2) - nn2/12
ck('S6.Cna-symmetric-in-a', sp.simplify(Cna - Cna.subs(aa, 1 - aa)) == 0)
ck('S6.Cna-denominator-is-12n', sp.simplify(sp.together(12*nn2*Cna).as_numer_denom()[1]
                                            - 1) == 0)
ctl('S6.C-B2-at-half',
    lambda: (sp.simplify(b2.subs(aa, sp.Rational(1, 2)) + sp.Rational(1, 12)) == 0
             and sp.simplify(b2.subs(aa, sp.Rational(1, 2))) != 0))

print('S5r2..S6 done: PASS=%d FAIL=%d FIRED=%d DEAD=%d' % (PASS, FAIL, FIRED, DEAD))
ok = (FAIL == 0 and DEAD == 0 and FIRED >= 6)
print('EDGELOG2R2 PASS' if ok else 'EDGELOG2R2 FAIL')
sys.exit(0 if ok else 1)
