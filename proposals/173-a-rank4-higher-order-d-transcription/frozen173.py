# -*- coding: utf-8 -*-
"""Item 173 r1: frozen-model form of the transcription and the Wirtinger window scaling.
 F1  under the frozen map M (affine, Jacobian Dx(y_*)), the chart fields Z, P push forward to the constant fields
     Z_* = -(D*_w - (w_*/z_*) D*_z)/(2 z_*),  P_* = -D*_z/(2 ell), with D*_k = Theta_kl(x_*) d_l;
 F2  Z_*^m P_*^m' = (-ell/z_*)^m sum_j C(m,j)(w_*/z_*)^j (D*_w/2ell)^{m-j} (-D*_z/2ell)^{j+m'}  (powers, no lower words);
     CTRL: the chart falling product in place of the power fails;
 F3  B*_n (constant-bivector Moyal at Theta(x_*), in x) = complex multinomial with Z_*, P_*  (n<=3);
 F4  window scaling: with u = R(y-y_*), R = diag(l/s,l/s,r*/t,r*/t), Z = (l/s) Z_u and P = (r*/t) P_u.
Run from the repo root:  python proposals/173-a-rank4-higher-order-d-transcription/frozen173.py
"""
import sys, itertools, random
import sympy as sp
from math import comb, factorial
I = sp.I
random.seed(1731)
fails = 0
def report(tag, ok, expect=True):
    global fails
    good = (ok == expect)
    fails += 0 if good else 1
    print('%-70s %s%s' % (tag, 'PASS' if ok else 'FAIL', '' if good else '   <-- UNEXPECTED'))
for l in (sp.Rational(3, 7), sp.Rational(5, 2)):
    print('--- ell =', l)
    X = sp.symbols('x0:4', real=True); x0, x1, x2, x3 = X
    z1, z2, p1, p2 = sp.symbols('z1 z2 p1 p2', real=True); Y = (z1, z2, p1, p2)
    ys = {z1: sp.Rational(3, 2), z2: -sp.Rational(1, 3), p1: sp.Rational(2, 5), p2: -sp.Rational(7, 4)}
    chart = [-l*(z1*p1 + z2*p2), l*(z1*p2 - z2*p1), -l*z1, -l*z2]
    xs = [c.subs(ys) for c in chart]
    J = sp.Matrix(4, 4, lambda a, i: sp.diff(chart[a], Y[i]).subs(ys))
    Mmap = [xs[a] + sum(J[a, i]*(Y[i] - ys[Y[i]]) for i in range(4)) for a in range(4)]
    Ths = {(0, 2): l*xs[2], (0, 3): l*xs[3], (1, 2): l*xs[3], (1, 3): -l*xs[2]}
    def Dks(k, F):
        out = 0
        for (i_, j_), v in Ths.items():
            if i_ == k: out += v*sp.diff(F, X[j_])
            if j_ == k: out -= v*sp.diff(F, X[i_])
        return out
    Dws = lambda F: Dks(0, F) + I*Dks(1, F); Dzs = lambda F: Dks(2, F) + I*Dks(3, F)
    zst = xs[2] + I*xs[3]; wst = xs[0] + I*xs[1]
    F = sp.exp(sp.Rational(1, 3)*x0 - sp.Rational(1, 5)*x1 + sp.Rational(1, 2)*x2*x3) * (1 + x0*x1 - x3**2 + x2**3)
    Fy = F.subs(dict(zip(X, Mmap)))
    Zy = lambda G: (sp.diff(G, z1) - I*sp.diff(G, z2))/2
    Py = lambda G: (sp.diff(G, p1) + I*sp.diff(G, p2))/2
    pt = {z1: sp.Rational(1, 4), z2: sp.Rational(2, 3), p1: -1, p2: sp.Rational(1, 2)}
    ptx = {X[a]: Mmap[a].subs(pt) for a in range(4)}
    def close(Ey, Ex):
        a = sp.N(Ey.subs(pt), 50); b = sp.N(Ex.subs(ptx), 50)
        return abs(a - b) <= 1e-35*(1 + abs(a) + abs(b))
    report('F1a M_* Z = -(D*_w - (w*/z*)D*_z)/(2z*)', close(Zy(Fy), -(Dws(F) - wst/zst*Dzs(F))/(2*zst)))
    report('F1b M_* P = -D*_z/(2 ell)', close(Py(Fy), -Dzs(F)/(2*l)))
    def frozen_closed(m, mp, G, falling=False):
        out = 0
        for j in range(m + 1):
            H = G
            for _ in range(j + mp): H = -Dzs(H)/(2*l)
            for i_ in range(j, m): H = Dws(H)/(2*l) - (i_ if falling else 0)*H
            out += (-l/zst)**m*comb(m, j)*(wst/zst)**j*H
        return out
    ok = True
    for m in range(5):
        for mp in range(5 - m):
            G = Fy
            for _ in range(m): G = Zy(G)
            for _ in range(mp): G = Py(G)
            ok &= close(G, frozen_closed(m, mp, F))
    report('F2a frozen closed form with powers, m+m\'<=4', ok)
    bad = any(not close((lambda G: [G := Zy(G) for _ in range(m)][-1])(Fy), frozen_closed(m, 0, F, falling=True)) for m in (2, 3))
    report('F2b CTRL chart falling product in the frozen form (must FAIL)', not bad, expect=False)
    # F3: frozen Moyal in x with constant bivector Theta(x_*) vs complex multinomial with Z_*, P_*
    Gx = sp.exp(-sp.Rational(1, 4)*x1 + sp.Rational(1, 7)*x0*x2) * (x3 - x1**2 + 2)
    Gy = Gx.subs(dict(zip(X, Mmap)))
    Zs = lambda H: -(Dws(H) - wst/zst*Dzs(H))/(2*zst); Ps = lambda H: -Dzs(H)/(2*l)
    Zbs = lambda H: sp.conjugate(sp.Integer(1))*0 + (-(Dks(0, H) - I*Dks(1, H) - sp.conjugate(wst)/sp.conjugate(zst)*(Dks(2, H) - I*Dks(3, H)))/(2*sp.conjugate(zst)))
    Pbs = lambda H: -(Dks(2, H) - I*Dks(3, H))/(2*l)
    def rep(op, H, n):
        for _ in range(n): H = op(H)
        return H
    Thm = sp.zeros(4, 4)
    for (i_, j_), v in Ths.items(): Thm[i_, j_] = v; Thm[j_, i_] = -v
    for n in (1, 2, 3):
        # constant-bivector Moyal in x: (1/n!)(i/2)^n (Theta^{kl} d_k (x) d_l)^n
        Bx = 0
        for ks in itertools.product(range(4), repeat=n):
            for js in itertools.product(range(4), repeat=n):
                cf = sp.prod([Thm[ks[i_], js[i_]] for i_ in range(n)])
                if cf == 0: continue
                Bx += cf*sp.diff(F, *[X[k] for k in ks])*sp.diff(Gx, *[X[j] for j in js])
        Bx = (I/2)**n*Bx/factorial(n)
        Bc = 0
        for m1, m2, m3 in itertools.product(range(n + 1), repeat=3):
            m4 = n - m1 - m2 - m3
            if m4 < 0: continue
            fa = rep(Pbs, rep(Ps, rep(Zbs, rep(Zs, F, m1), m2), m3), m4)
            gb = rep(Zbs, rep(Zs, rep(Pbs, rep(Ps, Gx, m1), m2), m3), m4)
            Bc += (-1)**(m3 + m4)*fa*gb/(factorial(m1)*factorial(m2)*factorial(m3)*factorial(m4))
        Bc = I**n*Bc
        a = sp.N(Bx.subs(ptx), 50); b = sp.N(Bc.subs(ptx), 50)
        report('F3  B*_%d (constant Theta(x_*)) = complex multinomial in Z_*, P_*' % n, abs(a - b) <= 1e-35*(1 + abs(a)))
# F4 scaling of the Wirtinger fields under u = R(y - y_*)
s, t, l, r = sp.symbols('s t ell r_star', positive=True)
u = sp.symbols('u0:4', real=True); z1, z2, p1, p2 = sp.symbols('z1 z2 p1 p2', real=True)
Phi = sp.Function('Phi')
sub = {u[0]: l/s*z1, u[1]: l/s*z2, u[2]: r/t*p1, u[3]: r/t*p2}
G = Phi(*[sub[v] for v in u])
Zy = (sp.diff(G, z1) - I*sp.diff(G, z2))/2; Py = (sp.diff(G, p1) + I*sp.diff(G, p2))/2
Gu = Phi(*u)
Zu = ((sp.diff(Gu, u[0]) - I*sp.diff(Gu, u[1]))/2).subs(sub); Pu = ((sp.diff(Gu, u[2]) + I*sp.diff(Gu, u[3]))/2).subs(sub)
report('F4  Z = (ell/s) Z_u,  P = (r*/t) P_u  under u = R(y - y_*)', sp.simplify(Zy - l/s*Zu) == 0 and sp.simplify(Py - r/t*Pu) == 0)
print('SUMMARY: %s (unexpected outcomes: %d)' % ('ALL EXPECTED' if fails == 0 else 'FAILURES', fails))
sys.exit(1 if fails else 0)
