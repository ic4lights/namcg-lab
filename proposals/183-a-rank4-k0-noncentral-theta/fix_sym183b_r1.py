r"""Patch: zdeg for rational symbols; closed form Theta^{-1} = -Theta/Pf Theta check."""
import hashlib
D = 'proposals/183-a-rank4-k0-noncentral-theta/'
L = D + 's183_lib.py'
s = open(L, encoding='utf-8').read()
old = r"""    return sp.Poly(sp.expand(sym.subs({z1: s_*z1, z2: s_*z2}, simultaneous=True)), s_).degree()
"""
new = r"""    e = sp.together(sp.expand(sym.subs({z1: s_*z1, z2: s_*z2}, simultaneous=True)))
    n, d = sp.fraction(e)
    return sp.Poly(sp.expand(n), s_).degree() - sp.Poly(sp.expand(d), s_).degree()
"""
assert s.count(old) == 1
s = s.replace(old, new)
open(L, 'w', encoding='utf-8', newline='\n').write(s)
S = D + 's183_sym.py'
t = open(S, encoding='utf-8').read()
anchor = "check('T vanishes on the blocks"
assert t.count(anchor) == 1
add = r"""check('closed form Theta^{-1} = -Theta/Pf Theta (Theta^2 = -Pf Theta 1)',
      sp.simplify(T + Th/pf) == sp.zeros(4, 4) and sp.simplify(Th*Th + pf*sp.eye(4)) == sp.zeros(4, 4))
check('CTRL zdeg: degree of x0^2/r^2 is 0, of 1/r^2 is -2, of x0^2 is 2',
      zdeg((z1*p1 + z2*p2)**2/(z1**2 + z2**2)) == 0 and zdeg(1/(z1**2 + z2**2)) == -2 and zdeg((z1*p1 + z2*p2)**2) == 2)
"""
t = t.replace(anchor, add + anchor)
open(S, 'w', encoding='utf-8', newline='\n').write(t)
for f in (L, S):
    print(f, hashlib.sha1(open(f, 'rb').read()).hexdigest())
