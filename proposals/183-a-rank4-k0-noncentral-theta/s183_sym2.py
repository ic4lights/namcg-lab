r"""Item 183 symbolic checks, part 2: exact ordering spread on the coefficient class, uniqueness of
-i K_0[h] = k inside Q_2, kernel of eps, the Plancherel generator.
Run: python proposals/183-a-rank4-k0-noncentral-theta/s183_sym2.py   (needs s183_lib.py alongside)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s183_lib import *  # noqa: F401,F403
import sympy as sp

# ---- A. spread on h = sum g_ab(zeta) x0^a x1^b, a+b <= 2, symmetric ordering of each coefficient
ga, gb, gc, gd = [sp.Function(n)(z1, z2) for n in ('ga', 'gb', 'gc', 'gd')]
Hgen = add(acomm_half(mul(ga), comp(X(0), X(0))), acomm_half(mul(gb), comp(X(1), X(1))),
           acomm_half(mul(gc), acomm_half(X(0), X(1))), acomm_half(mul(g), X(0)), acomm_half(mul(gd), X(1)), mul(ga*gb))
targ = sp.expand(I/2*eps(weyl_symbol(Hgen)))
pred = {'TXC': -I*l**2*(ga - gb)/2, 'TCX': I*l**2*(ga - gb)/2, 'XTC': I*l**2*(ga - gb)/2}
for w in ('TXC', 'TCX', 'XTC'):
    dv = sp.expand(weyl_symbol(K0_pair(Hgen, w)) - targ)
    print('  coefficient class, pair %s+%s, K_0 - K_0^W symbol:' % (w, REV[w]), sp.simplify(dv))
    check('spread, pair %s+%s: K_0 - K_0^W = %s (i/2) l^2 (g_00 - g_11)' % (w, REV[w], '-' if w == 'TXC' else '+'),
          zero(dv - pred[w]))
# the same number is (i/2) S_kl d_k d_l h_x with the ordering datum S = l^2 diag(1/2,-1/2,0,0) of the Weyl pairs
x0, x1, x2, x3 = sp.symbols('x0:4', real=True)
G = [sp.Function(n)(x2, x3) for n in ('Ga', 'Gb', 'Gc', 'Gg', 'Gd')]
hx = G[0]*x0**2 + G[1]*x1**2 + G[2]*x0*x1 + G[3]*x0 + G[4]*x1
S = sp.diag(l**2/2, -l**2/2, 0, 0)
xv = [x0, x1, x2, x3]
SH = sp.expand(sum(S[i_, j_]*sp.diff(hx, xv[i_], xv[j_]) for i_ in range(4) for j_ in range(4)))
check('(i/2) S_kl d_k d_l h_x = (i/2) l^2 (G_00 - G_11)', zero(I/2*SH - I/2*l**2*(G[0] - G[1])))

# ---- B. uniqueness inside Q_2 (left symbols; equality of operators = equality of left symbols)
gam2, gam3 = sp.symbols('gamma2 gamma3', real=True)
cq = sp.symbols('c0:10', real=True)
bl = sp.symbols('b0:4', real=True)
c00 = sp.symbols('cc', real=True)
quad = [(i_, j_) for i_ in range(4) for j_ in range(i_, 4)]
for sgn in (1, -1):
    for w in ('TCX', 'TXC'):
        Hq = add(*[acomm_half(X(i_), X(j_)) for (i_, j_) in quad], *[X(k) for k in range(4)], lambda f: f,
                 coeffs=list(cq) + list(bl) + [c00])
        kop = add(X(0), X(2), X(3), coeffs=[-sgn/l, -gam2/l, -gam3/l])
        Kq = K0_pair(Hq, w)
        sym = sp.together(left_symbol(lambda f: -I*Kq(f) - kop(f)))
        num = sp.expand(sp.numer(sym))
        eqs = sp.Poly(num, z1, z2, p1, p2).coeffs()
        sol = sp.solve(eqs, list(cq) + list(bl), dict=True)
        want = {**{x_: 0 for x_ in cq}, bl[0]: -2*sgn/l, bl[1]: 0, bl[2]: -2*gam2/l, bl[3]: -2*gam3/l}
        print('  uniqueness sign %+d pair %s+%s:' % (sgn, w, REV[w]), sol)
        check('uniqueness sign %+d pair %s+%s: -i K_0[h] = k on Q_2 iff h = 2k + c 1' % (sgn, w, REV[w]),
              len(sol) == 1 and all(zero(sol[0].get(x_, x_) - v) for x_, v in want.items()))

# ---- C. kernel of eps on the coefficient class; Plancherel generator
F = sp.Function('F')
check('eps kills degree-0 homogeneous symbols: F(zeta_2/zeta_1), x0/r = -(zeta.p)/|zeta|, x1/r',
      zero(eps(F(z2/z1))) and zero(eps((z1*p1 + z2*p2)/r)) and zero(eps((z1*p2 - z2*p1)/r)))
check('eps does not kill x0^2/r (degree 1): positive control of the kernel test', not zero(eps((z1*p1 + z2*p2)**2/r)))
lnhP = mul(sp.log((z1**2 + z2**2)/(4*sp.pi**2)))
check('every word ordering gives K_0[ln h_P] = i (eps ln|zeta|^2 = 2)',
      all(zero(K0_word(lnhP, w)(psi) - I*psi) for w in WORDS))
sys.exit(finish())
