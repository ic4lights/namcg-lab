# -*- coding: utf-8 -*-
"""
Item 169 r2 -- exact product and commutator identities for the degree-<=2
symbol class on the A_{4,12} Weyl algebra (the "products of two general
symbols" residual, appH L218 closer / frontier missing_inputs).

Stated class: polynomial symbols f, g of total degree <= 2 in the leaf
coordinates x.  Their pullbacks f o x, g o x are polynomials of degree <= 4 in
(zeta,p), so the chart-side Moyal series TERMINATES at order 4 and the leaf
pullback star product is the FINITE exact identity

    f star g = f g + (i/2) {f,g}_Theta + B_2(f,g) + B_3(f,g) + B_4(f,g),

with B_n the chart order-n Moyal term transported to the leaf.  Parity (exact,
preserved by the linear pushforward): odd chart orders are ANTISYMMETRIC in
(f,g), even orders SYMMETRIC.  Hence the commutator is the FINITE exact identity

    [Q(f),Q(g)] = i Q({f,g}_Theta + C_3(f,g)),      C_3 = -2 i B_3,

and C_3 vanishes identically whenever f or g is a coordinate symbol x_k (their
pullbacks are quadratic, so the order-3 chart term carries three derivatives of
a quadratic and vanishes) -- the appH L210-218 per-order vanishing is the
linear-symbol special case.

Re-run (through the cap, from the repo root):
  python scripts/run_capped.py --timeout 600 -- python -I proposals/169-rank4-product-defect-bound/r2/derive169r2_products.py

Expected invariant output (end of run):
  PROD169 PASS=<n> FAIL=0 TEETH_FIRED=3
  ALL PRODUCT-IDENTITY CHECKS PASS

Every structural guard has an injected positive control (`tooth`).
"""
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import sympy as sp
from moy169r2 import (ell, x0, x1, x2, x3, X, theta_matrix,
                      leaf_star, leaf_star_orders, leaf_poisson, Checker)

ck = Checker('PROD169')
i = sp.I
T = theta_matrix()
S = sp.diag(sp.Rational(1, 2) * ell ** 2, -sp.Rational(1, 2) * ell ** 2,
            sp.Integer(0), sp.Integer(0))

# ------------------------------------------------- the stated symbol class
lin = [x0, x1, x2, x3]
quad = [x0 ** 2, x0 * x1, x0 * x2, x0 * x3,
        x1 ** 2, x1 * x2, x1 * x3, x2 ** 2, x2 * x3, x3 ** 2]
syms = lin + quad                      # 14 symbols
nsym = len(syms)
NQ = len(lin)                          # index of the first quadratic symbol

# ------------------------------------------------- compute all orders
t_start = time.time()
ORD = {}
for a in range(nsym):
    for b in range(nsym):
        ORD[(a, b)] = leaf_star_orders(syms[a], syms[b], nmax=4)
print('computed %d pairs in %.1f s' % (nsym * nsym, time.time() - t_start))


def B(a, b, n):
    return ORD[(a, b)][n]


# ------------------------------------------------- 1. linear pairs reduce to the integrated record
ok_lin = True
for k in range(4):
    for l in range(4):
        o = ORD[(k, l)]
        if (sp.simplify(o[1] - (i / 2) * T[k, l]) != 0
                or sp.simplify(o[2] - S[k, l]) != 0
                or sp.simplify(o[3]) != 0
                or sp.simplify(o[4]) != 0):
            ok_lin = False
ck.ok('linear pairs: orders = [x_k x_l, (i/2)Theta_kl, S_kl, 0, 0] '
      '[appH L162, terminates at chart order 2]', ok_lin)

# ------------------------------------------------- 2. parity structure over the whole class
ok_b2sym = True
ok_b3anti = True
ok_b4sym = True
for a in range(nsym):
    for b in range(nsym):
        if sp.simplify(B(a, b, 2) - B(b, a, 2)) != 0:
            ok_b2sym = False
        if sp.simplify(B(a, b, 3) + B(b, a, 3)) != 0:
            ok_b3anti = False
        if sp.simplify(B(a, b, 4) - B(b, a, 4)) != 0:
            ok_b4sym = False
ck.ok('B_2 symmetric on all %d pairs' % (nsym * nsym), ok_b2sym)
ck.ok('B_3 antisymmetric on all %d pairs' % (nsym * nsym), ok_b3anti)
ck.ok('B_4 symmetric on all %d pairs' % (nsym * nsym), ok_b4sym)

# ------------------------------------------------- 3. exact finite commutator identity
ok_comm = True
for a in range(nsym):
    for b in range(nsym):
        lhs = leaf_star(syms[a], syms[b], nmax=4) - leaf_star(syms[b], syms[a], nmax=4)
        rhs = i * leaf_poisson(syms[a], syms[b]) + 2 * B(a, b, 3)
        if sp.simplify(lhs - rhs) != 0:
            ok_comm = False
ck.ok('exact commutator: f star g - g star f = i{f,g}_Theta + 2 B_3 '
      '(C_3 = -2i B_3), all %d pairs' % (nsym * nsym), ok_comm)

# ------------------------------------------------- 4. C_3 vanishes on coordinate symbols
ok_c3zero = True
for k in range(4):
    for b in range(nsym):
        if sp.simplify(B(k, b, 3)) != 0:
            ok_c3zero = False
ck.ok('C_3 vanishes when f is a coordinate symbol x_k (all 4 x 14 pairs) '
      '[appH L210-218 per-order vanishing = linear special case]', ok_c3zero)

# ------------------------------------------------- 4b. chart-side commutator with correction
# Independent of the pushforward: on the chart side the Moyal bracket of two
# pullbacks of degree-<=2 symbols equals the canonical Poisson bracket PLUS the
# order-3 correction 2 t_3 / i (even chart orders cancel in the commutator).
from moy169r2 import pullback, moyal as _moyal, moyal_orders as _mo, pb as _pb
ok_chartcomm = True
for a in range(nsym):
    for b in range(nsym):
        F = pullback(syms[a])
        G = pullback(syms[b])
        t3 = _mo(F, G, nmax=4)[3]
        comm = sp.simplify((_moyal(F, G, nmax=4) - _moyal(G, F, nmax=4)) / i
                           - _pb(F, G) - 2 * t3 / i)
        if comm != 0:
            ok_chartcomm = False
ck.ok('chart-side Moyal bracket = Poisson + 2 t_3 / i (correction present, '
      'even orders cancel), all %d pairs' % (nsym * nsym), ok_chartcomm)

# ------------------------------------------------- 4c. the B_3-nonzero pairs (new beyond coordinate class)
b3pairs = []
for a in range(NQ, nsym):
    for b in range(NQ, nsym):
        if sp.simplify(B(a, b, 3)) != 0:
            b3pairs.append((a, b))
print('degree-2 ORDERED pairs with B_3 != 0 (C_3 antisymmetric, 12 unordered): %d'
      % len(b3pairs))
names = ['x_0', 'x_1', 'x_2', 'x_3', 'x_0^2', 'x_0 x_1', 'x_0 x_2', 'x_0 x_3',
         'x_1^2', 'x_1 x_2', 'x_1 x_3', 'x_2^2', 'x_2 x_3', 'x_3^2']
for (a, b) in b3pairs:
    print('    (%s, %s): C_3 = -2i B_3 = %s'
          % (names[a], names[b], sp.simplify(-2 * i * B(a, b, 3))))

# ------------------------------------------------- 5. representative explicit expressions (for the proposal)
def show(a, b):
    b2 = sp.simplify(B(a, b, 2))
    b3 = sp.simplify(B(a, b, 3))
    c3 = sp.simplify(-2 * i * b3)
    print('  (%s, %s):' % (names[a], names[b]))
    print('    B_2 = %s' % b2)
    print('    B_3 = %s' % b3)
    print('    C_3 = -2i B_3 = %s' % c3)


print('representative expressions:')
# (x_0^2, x_3^2): pullback degrees 4 and 2 -> B_3 = 0
show(4, 13)
# (x_0^2, x_0 x_2): a B_3-nonzero pair (the new correction)
show(4, 6)
# (x_0 x_2, x_0 x_3): pullback degrees 3 and 3
show(6, 7)
# (x_0^2, x_1^2): pullback degrees 4 and 4
show(4, 8)

# ------------------------------------------------- 6. positive controls
# tooth-sym2: B_2 is symmetric, NOT antisymmetric -- the antisymmetry
# expectation must FAIL (the symmetry guard has teeth)
found_asym = False
for a in range(nsym):
    for b in range(nsym):
        if sp.simplify(B(a, b, 2) + B(b, a, 2)) != 0:
            found_asym = True
            break
    if found_asym:
        break
ck.tooth('tooth-sym2: the antisymmetry expectation B_2(f,g)+B_2(g,f)=0 FAILS '
         'for some pair (B_2 is genuinely symmetric)', found_asym)

# tooth-c3gen: B_3 does NOT vanish for general degree-2 pairs -- the vanishing
# is specific to the coordinate symbols
found_c3 = False
for a in range(NQ, nsym):
    for b in range(NQ, nsym):
        if sp.simplify(B(a, b, 3)) != 0:
            found_c3 = True
            break
    if found_c3:
        break
ck.tooth('tooth-c3gen: B_3 != 0 for some degree-2 pair (C_3 vanishing is '
         'coordinate-specific, not general)', found_c3)

# tooth-term: the product does NOT terminate at chart order 3 for every
# degree-2 pair -- the stated class genuinely needs the order-4 term
found_b4 = False
for a in range(NQ, nsym):
    for b in range(NQ, nsym):
        if sp.simplify(B(a, b, 4)) != 0:
            found_b4 = True
            break
    if found_b4:
        break
ck.tooth('tooth-term: B_4 != 0 for some degree-2 pair (termination at order 4 '
         'is sharp for the degree-<=2 class)', found_b4)

# ------------------------------------------------- report
ok = ck.report()
if ok:
    print('ALL PRODUCT-IDENTITY CHECKS PASS')
else:
    print('PRODUCT-IDENTITY CHECKS FAILED')
    raise SystemExit(1)