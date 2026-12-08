r"""Item 183 symbolic checks, part 3: printed order on 2k; adjoint = minus reversed order (Weyl symbols);
the commutator with Theta^{-1} is not a product operator under Y; multiplicity operators give K_0 = 0.
Run: python proposals/183-a-rank4-k0-noncentral-theta/s183_sym3.py   (needs s183_lib.py alongside)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s183_lib import *  # noqa: F401,F403
import sympy as sp

gam2, gam3 = sp.symbols('gamma2 gamma3', real=True)
for sgn in (1, -1):
    kop = add(X(0), X(2), X(3), coeffs=[-sgn/l, -gam2/l, -gam3/l])
    H2k = add(X(0), X(2), X(3), coeffs=[-2*sgn/l, -2*gam2/l, -2*gam3/l])
    check('printed order (T X C), sign %+d: -i K_0[2k] = k - (%+d) 2i' % (sgn, sgn),
          zero(-I*K0_word(H2k, 'TXC')(psi) - kop(psi) + sgn*2*I*psi))

# adjoint of a word = minus the reversed word, for symmetric H (Weyl symbol of A^dagger = conj of symbol)
# concrete real coefficient (sympy leaves conjugate(Derivative(f)) unevaluated for abstract real f)
gr = z1/(z1**2 + z2**2)
Hs = add(acomm_half(mul(gr), comp(X(0), X(0))), acomm_half(X(0), X(1)), comp(X(2), X(2)), X(0))
ok = True
for w in WORDS:
    sw = weyl_symbol(K0_word(Hs, w))
    sr = weyl_symbol(K0_word(Hs, REV[w]))
    ok &= zero(sp.conjugate(sw) + sr)
check('Weyl symbol of K_0^{word}[H]^dagger = - that of K_0^{reverse}[H] for symmetric H (all six words)', ok)
sA = weyl_symbol(K0_pair(Hs, 'TXC'))
check('reversal-symmetric pair: -i K_0 has a real Weyl symbol (formally symmetric)', zero(sp.im(sp.expand(-I*sA))))
sT = weyl_symbol(K0_word(Hs, 'TXC'))
check('CTRL printed order alone: -i K_0 symbol is not real for this symmetric H', not zero(sp.im(sp.expand(-I*sT))))

# commutator with a function f of (X2,X3) multiplies kernels by f(zeta) - f(zeta'); under Y this is a
# product operator A (x) 1 only if it depends on zeta - zeta' alone: true for linear f, false for Theta^{-1}
w1, w2, u1, u2 = sp.symbols('w1 w2 u1 u2', real=True)   # zeta' = (w1,w2), zeta - zeta' = (u1,u2)
def diff_kernel(fn):
    return sp.simplify(fn.subs({z1: u1 + w1, z2: u2 + w2}, simultaneous=True) - fn.subs({z1: w1, z2: w2}, simultaneous=True))
lin = diff_kernel(-l**2*z1)
check('commutator with Theta_{02} = -l^2 zeta_1: kernel factor depends on zeta - zeta\' only',
      sp.diff(lin, w1) == 0 and sp.diff(lin, w2) == 0)
inv = diff_kernel(T[0, 2])
check('commutator with (Theta^{-1})_{02}: kernel factor depends on zeta\' too (not a product operator)',
      not zero(sp.diff(inv, w1)))
# multiplicity operator 1 (x) v commutes with X_k (x) 1, so every [X_l, H] vanishes and K_0 = 0
check('K_0 of an operator commuting with all X_k vanishes (on H these are the scalars, by irreducibility)',
      all(zero(K0_word(lambda f: 7*f, w)(psi)) for w in WORDS))
sys.exit(finish())
