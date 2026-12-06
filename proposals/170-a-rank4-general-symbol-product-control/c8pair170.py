# -*- coding: utf-8 -*-
"""Item 170: Weyl-pair (alpha,n) status of the item-169 commutator defect C_3 (C8).

By appH L170, Q_{alpha,n}(h) = U Q(h(.+delta)) U^{-1}, delta = ell(-alpha, n, 0, 0),
so the product induced by the pair is  f *_{an} g = tau_{-delta}[(tau_delta f) * (tau_delta g)],
tau_delta h = h(. + delta).  On all 196 ordered pairs of the item-169 basis:
  C1  antisymmetric part:  f*_{an}g - g*_{an}f == f*g - g*f   (so C_3^{an} = C_3)
  C2  {f,g}_Theta + C_3 has degree <= 2 in (x0,x1)  (inside the appH L170 class)
  C3  symmetric shift  Delta = f*_{an}g - f*g  is O(ell^3) (no ell^0..ell^2 terms)
  C4  Delta is a polynomial of total x-degree <= 1 (explicit; printed for 3 pairs)
Teeth: T1 Delta != 0 for some pair (the symmetric channel is genuinely pair dependent);
       T2 dropping tau_{-delta} (no back-translation) breaks C1 for some pair.
"""
import os, sys, itertools
sys.dont_write_bytecode = True  # never write into the item-169 folder
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '169-rank4-product-defect-bound', 'r2'))
import moy169r2 as M  # noqa: E402

ell = M.ell
x0, x1, x2, x3 = M.x0, M.x1, M.x2, M.x3
al, nn = sp.symbols('alpha n', real=True)
delta = {x0: x0 - ell * al, x1: x1 + ell * nn}
back = {x0: x0 + ell * al, x1: x1 - ell * nn}
lin = [x0, x1, x2, x3]
quad = [lin[i] * lin[j] for i in range(4) for j in range(i, 4)]
basis = lin + quad
PASS = FAIL = TEETH = 0


def ok(name, c):
    global PASS, FAIL
    PASS += bool(c); FAIL += (not c)
    print(('PASS ' if c else 'FAIL ') + name)


def star(f, g):
    return sp.expand(sum(M.leaf_star_orders(f, g, 5)))


def tau(h, sub):
    return sp.expand(h.subs(sub, simultaneous=True))


cache = {}
cache_d = {}
for f, g in itertools.product(basis, basis):
    cache[(f, g)] = star(f, g)
    cache_d[(f, g)] = tau(star(tau(f, delta), tau(g, delta)), back)

c1 = c2 = c3 = c4 = True
t1 = False
t2 = False
shown = 0
Theta = M.theta_matrix()
for f, g in itertools.product(basis, basis):
    A0 = sp.expand(cache[(f, g)] - cache[(g, f)])
    A1 = sp.expand(cache_d[(f, g)] - cache_d[(g, f)])
    c1 &= sp.expand(A1 - A0) == 0
    comm_sym = sp.expand(A0 / sp.I)   # = {f,g}_Theta + C_3
    c2 &= sp.Poly(comm_sym, x0, x1).total_degree() <= 2 if comm_sym != 0 else True
    D = sp.expand(cache_d[(f, g)] - cache[(f, g)])
    if D != 0:
        t1 = True
        pl = sp.Poly(D, ell)
        c3 &= min(m[0] for m in pl.monoms()) >= 3
        c4 &= sp.Poly(D, x0, x1, x2, x3).total_degree() <= 1
        if shown < 3:
            print('  Delta(%s, %s) =' % (f, g), sp.factor(D)); shown += 1
    # tooth T2: no back-translation
    nb = sp.expand(star(tau(f, delta), tau(g, delta)) - star(tau(g, delta), tau(f, delta))) if (f in quad and g in quad) else None
    if nb is not None and sp.expand(nb - A0) != 0:
        t2 = True
ok('C1 antisymmetric part pair-invariant on 196 pairs (C_3^{an} = C_3)', c1)
ok('C2 {f,g}+C_3 inside the appH L170 class (deg <= 2 in x0,x1) on 196 pairs', c2)
ok('C3 symmetric shift O(ell^3)', c3)
ok('C4 symmetric shift has total x-degree <= 1', c4)
# C5: cross-check against the integrated appH cubic formula
#   Q_{an}(h) - Q(h) = -(1/12) ell^3 Re[(alpha - i n)(d0 - i d1)^3 h]  for cubic h,
# so for products f*g of total degree <= 3:  Delta = +(1/12) ell^3 Re[...](f*g)
c5 = True; n5 = 0
for f, g in itertools.product(basis, basis):
    h = cache[(f, g)]
    if sp.Poly(h, x0, x1, x2, x3).total_degree() <= 3:
        d3 = h
        for _ in range(3):
            d3 = sp.expand(sp.diff(d3, x0) - sp.I * sp.diff(d3, x1))
        pred = sp.expand(ell**3 / 12 * sp.re(sp.expand((al - sp.I * nn) * d3)))
        D = sp.expand(cache_d[(f, g)] - h)
        c5 &= sp.simplify(D - pred) == 0
        n5 += 1
print('  C5 tested on %d pairs with deg(f*g) <= 3' % n5)
ok('C5 shift = (1/12) ell^3 Re[(alpha-in)(d0-id1)^3 (f*g)] (appH cubic formula) on deg<=3 products', c5 and n5 > 0)
for nm, fired in (('T1 symmetric shift nonzero for some pair', t1), ('T2 no back-translation breaks C1', t2)):
    TEETH += fired
    print(('TOOTH-FIRED ' if fired else 'TOOTH-SILENT ') + nm)
print('C8PAIR170 PASS=%d FAIL=%d TEETH_FIRED=%d' % (PASS, FAIL, TEETH))
print('ALL C8 CHECKS PASS' if FAIL == 0 and TEETH == 2 else 'C8 CHECKS INCOMPLETE')
