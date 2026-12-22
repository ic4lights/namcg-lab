"""Constants of the small-ball statement (proposal 265), sympy.
(a) Gray expansions in dimension 3 checked on the round 3-sphere of radius a (R = 6/a^2): fixed-volume area change
    is -(2 pi/15) l^4 R + O(l^6);  (b) -(2pi/15)(-2) = 4pi/15;  (c) int over the flat unit-scaled ball of
    (l^2 - r^2)/(2 l) = 4 pi l^4 / 15.  Tooth: the coefficient -(pi/15) is rejected."""
import sympy as sp
l, a, r, L0 = sp.symbols('ell a r L0', positive=True)
A = 4 * sp.pi * a**2 * sp.sin(l / a)**2
V = sp.integrate(4 * sp.pi * a**2 * sp.sin(r / a)**2, (r, 0, l))
R = 6 / a**2
# fixed volume: V(l) = 4/3 pi L0^3 ; solve l(L0) as series, then A
lser = L0 + sp.Symbol('c3') * L0**3 + sp.Symbol('c5') * L0**5
eq = sp.series(V.subs(l, lser) - sp.Rational(4, 3) * sp.pi * L0**3, L0, 0, 8).removeO()
sol = sp.solve([sp.expand(eq).coeff(L0, 5), sp.expand(eq).coeff(L0, 7)], [sp.Symbol('c3'), sp.Symbol('c5')], dict=True)[0]
Aser = sp.series(A.subs(l, lser.subs(sol)), L0, 0, 7).removeO()
dA = sp.simplify(sp.expand(Aser - 4 * sp.pi * L0**2).coeff(L0, 4))
print('fixed-volume area coefficient of l^4:', dA, '; equals -(2pi/15) R:', sp.simplify(dA + 2 * sp.pi / 15 * R) == 0)
print('TOOTH -(pi/15) R rejected:', sp.simplify(dA + sp.pi / 15 * R) != 0)
print('-(2pi/15) * (-2) =', -2 * sp.pi / 15 * (-2))
I = sp.integrate((l**2 - r**2) / (2 * l) * 4 * sp.pi * r**2, (r, 0, l))
print('int_ball (l^2-r^2)/(2l) d^3x =', sp.simplify(I), '; equals 4 pi l^4/15:', sp.simplify(I - 4 * sp.pi * l**4 / 15) == 0)
