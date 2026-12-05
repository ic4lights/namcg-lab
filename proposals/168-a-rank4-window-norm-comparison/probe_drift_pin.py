import sympy as sp
z1,z2,p1,p2,ell = sp.symbols('z1 z2 p1 p2 ell', real=True)
v1,v2,w1,w2 = sp.symbols('v1 v2 w1 w2', real=True)
u1,u2 = sp.symbols('u1 u2', real=True)
# chart symbols (appH L156)
X0 = -ell*(z1*p1+z2*p2); X2 = -ell*z1
# Poisson bracket {x_0,x_2} in (zeta,p)  = Theta_02(x)
pois = sp.diff(X0,z1)*sp.diff(X2,p1)-sp.diff(X0,p1)*sp.diff(X2,z1)+sp.diff(X0,z2)*sp.diff(X2,p2)-sp.diff(X0,p2)*sp.diff(X2,z2)
print("pois(X0,X2) =", sp.expand(pois))
# frame zeta_*=(r/ell,0): shift z1 -> r/ell + v1, p_* = 0
r = sp.symbols('r', positive=True)
drift_y = sp.I/2*(pois.subs({z1: r/ell+v1}) - pois.subs({z1: r/ell}))
print("drift(y) =", sp.simplify(drift_y))
# in (u,v_p): u1 = ell*v1
drift_u = drift_y.subs(v1, u1/ell)
print("drift in (u,v_p) =", sp.simplify(drift_u))
# also the full r02 = q0 star a_2 Poisson part: (i/2){q_0,a_2}, q_0=-ell(v1w1+v2w2), a_2=-r-ell v1
q0 = -ell*(v1*w1+v2*w2); a2 = -r-ell*v1
pb = sp.diff(q0,v1)*sp.diff(a2,w1)-sp.diff(q0,w1)*sp.diff(a2,v1)+sp.diff(q0,v2)*sp.diff(a2,w2)-sp.diff(q0,w2)*sp.diff(a2,v2)
print("(i/2){q_0,a_2} =", sp.simplify(sp.I/2*pb))
# u2 variant vs u1 variant difference
print("u1 vs u2 variant differ:", sp.simplify((-sp.I*ell*u1/2)-(-sp.I*ell*u2/2)) != 0)
