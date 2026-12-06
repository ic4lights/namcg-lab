# -*- coding: utf-8 -*-
"""Item 173 r1: high-order check of the closed form  Z^m P^m' = (-l/z)^m sum_j C(m,j)(w/z)^j prod_{i=j}^{m-1}(D_w/2l - i)(-D_z/2l)^{j+m'}
for m + m' <= 7 (exact rational arithmetic, polynomial test function of degree 10 with all monomials of the needed
degrees, two points, ell given on the command line), with the positive control 'power instead of falling product'.
Run from the repo root:  python proposals/173-a-rank4-higher-order-d-transcription/hiorder173.py [ell] [maxorder]
"""
import sys, random
import sympy as sp
from math import comb
I = sp.I
l = sp.Rational(sys.argv[1]) if len(sys.argv) > 1 else sp.Rational(3, 7)
MAXO = int(sys.argv[2]) if len(sys.argv) > 2 else 7
random.seed(17373)
X = sp.symbols('x0:4'); x0, x1, x2, x3 = X
z1, z2, p1, p2 = sp.symbols('z1 z2 p1 p2')
chart = {x0: -l*(z1*p1 + z2*p2), x1: l*(z1*p2 - z2*p1), x2: -l*z1, x3: -l*z2}
def Dk(k, F):
    if k == 0: return l*(x2*sp.diff(F, x2) + x3*sp.diff(F, x3))
    if k == 1: return l*(x3*sp.diff(F, x2) - x2*sp.diff(F, x3))
    if k == 2: return -l*(x2*sp.diff(F, x0) + x3*sp.diff(F, x1))
    return -l*(x3*sp.diff(F, x0) - x2*sp.diff(F, x1))
Dw = lambda F: sp.expand(Dk(0, F) + I*Dk(1, F)); Dz = lambda F: sp.expand(Dk(2, F) + I*Dk(3, F))
z = x2 + I*x3; w = x0 + I*x1
F = sp.expand(sum(sp.Rational(random.randint(-6, 6), random.randint(1, 3))*x0**a*x1**b*x2**c*x3**d
                  for a in range(4) for b in range(4) for c in range(4) for d in range(4) if a + b + c + d <= 10 and random.random() < 0.5))
Fy = sp.expand(F.subs(chart))
pts = [{z1: sp.Rational(3, 2), z2: -sp.Rational(2, 3), p1: sp.Rational(5, 4), p2: -3},
       {z1: -sp.Rational(1, 5), z2: sp.Rational(7, 3), p1: -sp.Rational(9, 2), p2: sp.Rational(1, 3)}]
def closed(m, mp, power=False):
    out = 0
    for j in range(m + 1):
        H = F
        for _ in range(j + mp): H = sp.expand(-Dz(H)/(2*l))
        for i_ in range(j, m): H = sp.expand(Dw(H)/(2*l) - (0 if power else i_)*H)
        out += (-l/z)**m*comb(m, j)*(w/z)**j*H
    return out
ok = True; ctrl_fired = False; n = 0
for m in range(MAXO + 1):
    G = Fy
    for _ in range(m): G = sp.expand((sp.diff(G, z1) - I*sp.diff(G, z2))/2)
    for mp in range(MAXO + 1 - m):
        H = G
        for _ in range(mp): H = sp.expand((sp.diff(H, p1) + I*sp.diff(H, p2))/2)
        C = closed(m, mp)
        for pt in pts:
            xp = {X[k]: chart[X[k]].subs(pt) for k in range(4)}
            d = sp.nsimplify(sp.expand(H.subs(pt) - C.subs(xp)))
            ok &= (sp.simplify(d) == 0)
            n += 1
        if m >= 2 and mp == 0:
            Cp = closed(m, 0, power=True)
            xp = {X[k]: chart[X[k]].subs(pts[0]) for k in range(4)}
            if sp.simplify(sp.expand(H.subs(pts[0]) - Cp.subs(xp))) != 0:
                ctrl_fired = True
print('ell = %s: closed form exact at %d (monomial, point) pairs with m+m\'<=%d: %s' % (l, n, MAXO, 'PASS' if ok else 'FAIL'))
print('CTRL power-instead-of-falling-product differs for some m>=2: %s' % ('FIRED' if ctrl_fired else 'DEAD'))
sys.exit(0 if ok and ctrl_fired else 1)
