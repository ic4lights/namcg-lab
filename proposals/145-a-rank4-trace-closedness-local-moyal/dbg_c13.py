import sympy as sp
l = sp.symbols('ell', positive=True)
z1, z2, p1, p2 = sp.symbols('z1 z2 p1 p2', real=True)
Y = [z1, z2, p1, p2]
x = [-l*(z1*p1 + z2*p2), l*(z1*p2 - z2*p1), -l*z1, -l*z2]
Jac = sp.Matrix(4, 4, lambda k, i: sp.diff(x[k], Y[i]))
ys = sp.symbols('ys1:5', real=True); vv = sp.symbols('v1:5', real=True)
sub_s = dict(zip(Y, ys)); sub_v = dict(zip(Y, [ys[i] + vv[i] for i in range(4)]))
for k in range(4):
    a = sp.expand(x[k].subs(sub_v, simultaneous=True))
    b = sp.expand(x[k].subs(sub_s, simultaneous=True) + sum(Jac[k, i].subs(sub_s, simultaneous=True)*vv[i] for i in range(4)) + x[k].subs(dict(zip(Y, vv)), simultaneous=True))
    print(k, sp.expand(a - b))
