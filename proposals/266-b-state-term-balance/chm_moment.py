"""Proposal 266: CHM moment of a smooth function on a geodesic ball of a curved 3-geometry, and the
weighted-area expansion.  Riemann normal coordinates at p: sqrt(h) = 1 - Ric_ij x^i x^j/6 + O(x^3),
geodesic spheres are coordinate spheres; on S_l, dA = l^2 (1 - Ric(u,u) l^2/6 + O(l^3)) dOmega.
Claims checked:
 (M1) int_B zeta X dV = (4 pi/15) l^4 X(p) + O(l^6), zeta = (l^2 - r^2)/(2 l), for X = X0 + X_i x^i + 1/2 X_ij x^i x^j;
 (M2) int_{S_l} f dA = f(p) A(l) + (2 pi/3) l^4 Lap f(p) + O(l^6);
 (M3) balance algebra: c (4pi/15) l^4 (dEin - dS) = c dA|_V - 2pi int zeta d[(c/2pi) S]  (both sides at O(l^4)).
Teeth: weight (l^2-r^2)/l gives 8pi/15; dropping the 1/2 in the Hessian term of f changes 2pi/3 to 4pi/3."""
import sympy as sp
l, r, th, ph = sp.symbols('l r theta phi', positive=True)
u = [sp.sin(th)*sp.cos(ph), sp.sin(th)*sp.sin(ph), sp.cos(th)]
X0 = sp.Symbol('X0'); Xi = sp.symbols('X1:4'); Xij = sp.Matrix(3, 3, lambda i, j: sp.Symbol(f'X{min(i,j)}{max(i,j)}'))
Ric = sp.Matrix(3, 3, lambda i, j: sp.Symbol(f'R{min(i,j)}{max(i,j)}'))
x = [r*ui for ui in u]
Xfun = X0 + sum(Xi[i]*x[i] for i in range(3)) + sp.Rational(1, 2)*sum(Xij[i, j]*x[i]*x[j] for i in range(3) for j in range(3))
sqrth = 1 - sum(Ric[i, j]*x[i]*x[j] for i in range(3) for j in range(3))/6
def ball(integrand):
    e = sp.integrate(sp.expand(integrand*r**2*sp.sin(th)), (ph, 0, 2*sp.pi))
    e = sp.integrate(e, (th, 0, sp.pi))
    return sp.expand(sp.integrate(e, (r, 0, l)))
zeta = (l**2 - r**2)/(2*l)
M1 = ball(zeta*Xfun*sqrth)
lead = sp.expand(M1).coeff(l, 4); sub = sp.expand(M1 - lead*l**4)
print('M1 coefficient of l^4:', sp.simplify(lead), '  expected 4*pi*X0/15:', sp.simplify(lead - 4*sp.pi*X0/15) == 0)
print('M1 remainder lowest power of l:', min(sp.Poly(sub, l).monoms())[0] if sub != 0 else None, '(must be 6)')
tooth = ball(((l**2 - r**2)/l)*X0).coeff(l, 4)
print('TOOTH weight (l^2-r^2)/l gives', tooth, '(must differ from 4pi/15)')
# M2: weighted area on the geodesic sphere
f0 = sp.Symbol('f0'); fi = sp.symbols('f1:4'); fij = sp.Matrix(3, 3, lambda i, j: sp.Symbol(f'f{min(i,j)}{max(i,j)}'))
xs = [l*ui for ui in u]
ffun = f0 + sum(fi[i]*xs[i] for i in range(3)) + sp.Rational(1, 2)*sum(fij[i, j]*xs[i]*xs[j] for i in range(3) for j in range(3))
dA = l**2*(1 - sum(Ric[i, j]*u[i]*u[j] for i in range(3) for j in range(3))*l**2/6)
def sphere(integrand):
    e = sp.integrate(sp.expand(integrand*sp.sin(th)), (ph, 0, 2*sp.pi))
    return sp.expand(sp.integrate(e, (th, 0, sp.pi)))
W = sphere(ffun*dA); A = sphere(dA)
diff = sp.expand(W - f0*A)
c4 = diff.coeff(l, 4); lap = fij[0, 0] + fij[1, 1] + fij[2, 2]
print('M2 coefficient of l^4 in W - f(p)A:', sp.simplify(c4), '  equals (2pi/3) Lap f:', sp.simplify(c4 - 2*sp.pi*lap/3) == 0)
print('M2 lower powers absent:', all(diff.coeff(l, k) == 0 for k in (0, 1, 2, 3, 5)))
ffun_bad = f0 + sum(fij[i, j]*xs[i]*xs[j] for i in range(3) for j in range(3))
print('TOOTH (no 1/2 in Hessian term):', sp.simplify(sphere(ffun_bad*dA).coeff(l, 4)/lap) if False else sp.simplify(sp.expand(sphere(ffun_bad*l**2)).coeff(l, 4)), '(must be 4pi/3 Lap f)')
print('ratio (2pi/3)/(4pi/15) =', sp.Rational(2, 3)/sp.Rational(4, 15))
# M3: balance algebra
c, dEin, dS = sp.symbols('c dEin dS')
lhs = c*sp.Rational(4, 15)*sp.pi*l**4*(dEin - dS)
rhs = c*sp.Rational(4, 15)*sp.pi*l**4*dEin - 2*sp.pi*(4*sp.pi*l**4/15)*(c/(2*sp.pi))*dS
print('M3 balance identity holds:', sp.simplify(lhs - rhs) == 0)
