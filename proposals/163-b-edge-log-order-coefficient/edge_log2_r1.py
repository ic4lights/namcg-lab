# edge_log2_r1.py -- proposal 163 round 1, math verification part 2 (of 2).
#
# Sections:
#  S5  exact conjugation identity for the weighted edge operator
#      D_w = -w^{-1} div(w grad) on a surface: with w = exp(sigma),
#      exp(sigma/2) D_w exp(-sigma/2) = -Delta + Delta(sigma)/2
#      + |grad sigma|^2/4 (a Laplace-type operator with endomorphism
#      E = -(Delta(sigma)/2 + |grad sigma|^2/4)).  Verified symbolically on
#      a general conformal gauge metric g = exp(2 phi) (dx^2 + dy^2), where
#      Delta f = exp(-2 phi)(f_xx + f_yy), |grad f|^2 = exp(-2 phi)|grad_0 f|^2
#      and div X = exp(-2 phi) (d_x X^x + d_y X^y) for X^i = g^{ij} d_j u.
#      Consequences checked: at w = 1 the entropy-type density
#      -(4 pi)^{-1}(R/6 - E) reproduces the recorded free edge density
#      -R/(24 pi); the sigma terms of the density carry the sign of the
#      derived conjugation (recorded as a flag, NOT a correction, against
#      the printed expression in the paragraph "Contacts." -- the printed
#      line may use a different operator or convention and is not edited).
#  S6  recorded twist and contact-constant identities: the Dirac twist sum
#      sum_k a_k^2 = (n^2-1)/(12 n) for odd n; the bosonic sum of Bernoulli
#      polynomials B_3(k/n) vanishes; B_2(a) = B_2(1-a) and the symmetry of
#      the cone contact constant C(n, a) = B_2(a)/(2n) - n/12.
#
# Run from the repository root:
#   python -I proposals/163-b-edge-log-order-coefficient/edge_log2_r1.py
# Expected: "S5..S6 done: PASS=.. FAIL=0 FIRED=.. DEAD=0" then "EDGELOG2 PASS".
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
    global FIRED, DEAD
    if probe():
        FIRED += 1
        print('FIRED %s' % name)
    else:
        DEAD += 1
        print('DEAD-CONTROL %s' % name)


print('symbolic output is a check, not a proof')
print('== S5 conjugation of the weighted edge operator (conformal gauge) ==')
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
    # sqrt(|g|) g^{ij} = delta^{ij}, so div(w grad u)
    #   = |g|^{-1/2} [d_x(w u_x) + d_y(w u_y)] = exp(-2 phi) (...)
    w = sp.exp(sg)
    fx = sp.diff(w*sp.diff(u, x), x)
    fy = sp.diff(w*sp.diff(u, y), y)
    return sp.simplify(sp.expand(-sp.exp(-sg)*sp.exp(-2*phi)*(fx + fy)))


lhs = sp.simplify(sp.expand(sp.exp(sg/2)*Dw(sp.exp(-sg/2)*vv)))
EV = -(lap(sg)/2 + grad2(sg)/4)
rhs = sp.simplify(sp.expand(-lap(vv) - EV*vv))
diff = sp.simplify(sp.expand(lhs - rhs))
ck('S5.conjugation-identity', diff == 0)
# the identity is not vacuous: the opposite conjugation fails
lhs_wrong = sp.simplify(sp.expand(sp.exp(-sg/2)*Dw(sp.exp(sg/2)*vv)))
ck('S5.conj-not-symmetric', sp.simplify(sp.expand(lhs_wrong - rhs)) != 0)
# and the derived endomorphism sign is rigid: flipping Delta(sigma) fails
EV_flip = -(-lap(sg)/2 + grad2(sg)/4)
rhs_flip = sp.simplify(sp.expand(-lap(vv) - EV_flip*vv))
ck('S5.EV-sign-rigid', sp.simplify(sp.expand(lhs - rhs_flip)) != 0)
# entropy-type density at w=1 equals the recorded free value -R/(24 pi)
R = sp.simplify(-2*sp.expand(sp.diff(phi, x, 2) + sp.diff(phi, y, 2))/ef)
dens = sp.simplify(-(R/6 - sp.Integer(0))/(4*sp.pi))
ck('S5.free-density-is-minus-R-over-24pi',
   sp.simplify(dens.expand() - (-R/(24*sp.pi)).expand()) == 0)
# flag (not a correction): the derived bracket is R/6 + Delta(sigma)/2
# + |grad sigma|^2/4; the printed line of the paragraph "Contacts." carries
# R/6 - Delta(sigma)/2 - |grad sigma|^2/4, so the two differ by twice the
# sigma part.  Checked as a computed identity about the two expressions.
dens_derived = sp.simplify(-(R/6 - EV)/(4*sp.pi))
dens_printed = sp.simplify(-(R/6 - lap(sg)/2 - grad2(sg)/4)/(4*sp.pi))
ck('S5.printed-vs-derived-differ-by-sigma-part (flag)',
   sp.simplify(sp.expand((dens_derived - dens_printed)
                         + (lap(sg)/2 + grad2(sg)/4)/(2*sp.pi))) == 0)
ck('S5.printed-vs-derived-not-equal (flag)',
   sp.simplify(sp.expand(dens_derived - dens_printed)) != 0)
ctl('S5.C-sigma-terms-nonzero',
    lambda: sp.simplify(sp.expand((lap(sg)/2 + grad2(sg)/4).subs(
        {sp.Derivative(sg, x, 2): 1, sp.Derivative(sg, y, 2): 1,
         sp.Derivative(sg, x): 1, sp.Derivative(sg, y): 0}))) != 0)
ctl('S5.C-Dw-reduces-to-laplacian-only-at-constant-w',
    lambda: (sp.simplify(sp.expand(Dw(vv).subs(sg, 0) + lap(vv))) == 0
             and sp.simplify(sp.expand(Dw(vv) + lap(vv))) != 0))

print('== S6 recorded twist and contact-constant identities ==')
# Dirac twist sum for odd n: sum_{k=-(n-1)/2}^{(n-1)/2} (k/n)^2 = (n^2-1)/(12n)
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

print('S5..S6 done: PASS=%d FAIL=%d FIRED=%d DEAD=%d' % (PASS, FAIL, FIRED, DEAD))
ok = (FAIL == 0 and DEAD == 0 and FIRED >= 4)
print('EDGELOG2 PASS' if ok else 'EDGELOG2 FAIL')
sys.exit(0 if ok else 1)
