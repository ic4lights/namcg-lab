p = 'proposals/145-a-rank4-trace-closedness-local-moyal/s145_trace_bridge.py'
s = open(p, 'rb').read()
reps = [
 # C6 teeth: positive-definite case
 (b"symterm = sum(sp.diff(fpol, Y[i])*sp.diff(gpol, Y[i]) for i in range(4))",
  b"symterm = sum(sp.diff(gauss, Y[i])*sp.diff(gauss, Y[i]) for i in range(4))"),
 (b"ctrl('C6 teeth: symmetric first-order term sum_i d_i f d_i g has nonzero integral'",
  b"ctrl('C6 teeth: symmetric first-order term sum_i d_i g d_i g (g Gaussian) has nonzero integral'"),
 # C13: quadratic part xq (x0,x1 homogeneous quadratic; x2,x3 linear -> xq = 0)
 (b"ys = sp.symbols('ys1:5', real=True); vv = sp.symbols('v1:5', real=True)",
  b"ys = sp.symbols('ys1:5', real=True); vv = sp.symbols('v1:5', real=True)\n"
  b"xq = [sum(cf*sp.prod([Y[i]**m[i] for i in range(4)]) for m, cf in sp.Poly(xk, *Y).terms() if sum(m) == 2) for xk in x]\n"
  b"rep('C13 x0,x1 homogeneous quadratic; x2,x3 linear (quadratic part xq_2 = xq_3 = 0)', [sp.Poly(xk, *Y).total_degree() for xk in x] == [2, 2, 1, 1] and xq[2] == 0 and xq[3] == 0 and sp.expand(xq[0] - x[0]) == 0 and sp.expand(xq[1] - x[1]) == 0)"),
 (b"+ x[k].subs(dict(zip(Y, vv)), simultaneous=True))) == 0 for k in range(4))\nrep('C13 x(y*+v) = x(y*) + Dx(y*) v + x(v) exactly (homogeneous quadratic)', ok)",
  b"+ sp.sympify(xq[k]).subs(dict(zip(Y, vv)), simultaneous=True))) == 0 for k in range(4))\nrep('C13 x(y*+v) = x(y*) + Dx(y*) v + xq(v) exactly (degree <= 2)', ok)\n"
  b"okt = all(sp.expand(x[k].subs(sub_v, simultaneous=True) - (x[k].subs(sub_s, simultaneous=True) + sum(Jac[k, i].subs(sub_s, simultaneous=True)*vv[i] for i in range(4)) + x[k].subs(dict(zip(Y, vv)), simultaneous=True))) == 0 for k in range(4))\n"
  b"ctrl('C13 teeth: the wrong form x(y*+v) = x* + Dx v + x(v) (full x, not its quadratic part) fails', not okt)"),
 (b"theta_u = [sp.expand(x[k].subs(dict(zip(Y, list(vsol))), simultaneous=True)) for k in range(4)]",
  b"theta_u = [sp.expand(sp.sympify(xq[k]).subs(dict(zip(Y, list(vsol))), simultaneous=True)) for k in range(4)]\n"
  b"rep('C13 u-chart identity x_k(y) = u_k + theta_k(u) as polynomials in y', all(sp.expand(x[k] - (xsn[k] + sum(Jn[k, i]*(Y[i] - [sp.Rational(3, 2), -sp.Rational(1, 2), sp.Rational(2, 3), 1][i]) for i in range(4)) + sp.sympify(xq[k]).subs(dict(zip(Y, [Y[i] - [sp.Rational(3, 2), -sp.Rational(1, 2), sp.Rational(2, 3), 1][i] for i in range(4)])), simultaneous=True))) == 0 for k in range(4)))"),
 (b"rep('C13 theta_k(u) is a homogeneous quadratic polynomial in (u - x*)', all(",
  b"rep('C13 theta_k(u) homogeneous quadratic in (u - x*) for k=0,1 and zero for k=2,3', theta_u[2] == 0 and theta_u[3] == 0 and all("),
 (b".total_degree() == 2 for k in range(4)))", b".total_degree() == 2 for k in (0, 1)))"),
]
for o, n in reps:
    assert s.count(o) == 1, o[:70]
    s = s.replace(o, n)
open(p, 'wb').write(s)
print('script fixed')
