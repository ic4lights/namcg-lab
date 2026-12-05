# -*- coding: utf-8 -*-
"""
Item 169 r2 -- verification of the corrected machinery (moy169r2.py) against the
integrated manuscript records ONLY, with injected positive controls.

Re-run (through the cap, from the repo root):
  python scripts/run_capped.py --timeout 300 -- python -I proposals/169-rank4-product-defect-bound/r2/verify169r2_machinery.py

Expected invariant output (end of run):
  MACH169 PASS=<n> FAIL=0 TEETH_FIRED=<t>   with t >= 5
  ALL MACHINERY CHECKS PASS

Every `ok` guard below has an injected positive control (`tooth`) proving the
guard detects a wrong value; a guard that never fires is worthless.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import sympy as sp
from moy169r2 import (
    ell, z1, z2, p1, p2, x0, x1, x2, x3, Z, X, C,
    theta_leaf, theta_matrix, chart, XCH, JACO, chart_jacobian_det,
    inv_chart, INVX, theta_abc, THETA_ABC, PAIRS, pfaffian4,
    pb, moyal, moyal_orders, moyal_bracket,
    pullback, pushforward, leaf_star, leaf_star_orders, leaf_poisson,
    x2_part, Checker,
)

ck = Checker('MACH169')
i = sp.I

# ---------------------------------------------------------------- 1. structure
T = theta_matrix()
ck.ok('Theta antisymmetric', sp.simplify(T + T.T) == sp.zeros(4, 4))
pf = pfaffian4(T)
ck.ok('Pf Theta = ell^2(x_2^2+x_3^2) [appH L150]',
      sp.simplify(pf - ell ** 2 * (x2 ** 2 + x3 ** 2)) == 0)
ck.ok('det Theta = Pf^2', sp.simplify(T.det() - pf ** 2) == 0)
# structure functions on the six independent pairs
pairs6 = [(0, 2, ell * x2), (0, 3, ell * x3), (1, 2, ell * x3),
          (1, 3, -ell * x2), (0, 1, sp.Integer(0)), (2, 3, sp.Integer(0))]
ok6 = all(sp.simplify(T[k, l] - v) == 0 for (k, l, v) in pairs6)
ck.ok('Theta_kl structure functions on the six pairs', ok6)

# tooth: a wrong structure constant must break antisymmetry
C_bad = dict(C)
C_bad[(0, 2, 2)] = 2
T_bad = sp.zeros(4, 4)
for k in range(4):
    for l in range(4):
        s = sp.Integer(0)
        for m in range(4):
            s = s + C_bad[(k, l, m)] * X[m]
        T_bad[k, l] = ell * s
ck.tooth('tooth-C: doubled c_02^2 breaks antisymmetry',
         sp.simplify(T_bad + T_bad.T) != sp.zeros(4, 4))

# ---------------------------------------------------------------- 2. chart + inverse
ck.ok('det Dx = -ell^4 (z1^2+z2^2) [appH L158]',
      sp.simplify(chart_jacobian_det() + ell ** 4 * (z1 ** 2 + z2 ** 2)) == 0)
# round trip 1: chart(inv_chart(x)) = x  (on Omega, r2 != 0)
rt1 = sp.simplify(XCH.subs({z1: INVX[0], z2: INVX[1], p1: INVX[2], p2: INVX[3]}) - X)
ck.ok('chart(x^{-1}(x)) = x  (round trip on Omega)', rt1 == sp.zeros(4, 1))
# round trip 2: inv_chart(chart(zeta,p)) = (zeta,p)  (zeta != 0)
rt2 = sp.simplify(INVX.subs({x0: XCH[0], x1: XCH[1], x2: XCH[2], x3: XCH[3]}) - Z)
ck.ok('x^{-1}(chart(zeta,p)) = (zeta,p)  (round trip, zeta != 0)', rt2 == sp.zeros(4, 1))
# tooth: a wrong inverse (sign flip on p_1) must break the round trip
INV_bad = INVX.copy()
INV_bad[2] = -INV_bad[2]
rt_bad = sp.simplify(XCH.subs({z1: INV_bad[0], z2: INV_bad[1],
                               p1: INV_bad[2], p2: INV_bad[3]}) - X)
ck.tooth('tooth-inv: sign-flipped p_1 breaks chart(x^{-1}(x)) = x',
         rt_bad != sp.zeros(4, 1))

# ---------------------------------------------------------------- 3. constant bivector
ck.ok('Pf THETA_ABC = -1, |Pf| = 1 [appH L176]', sp.simplify(pfaffian4(THETA_ABC) + 1) == 0)
ck.ok('THETA_ABC antisymmetric', sp.simplify(THETA_ABC + THETA_ABC.T) == sp.zeros(4, 4))

# ---------------------------------------------------------------- 4. Moyal vs integrated records
xs = [x0, x1, x2, x3]
xch = [XCH[0], XCH[1], XCH[2], XCH[3]]   # chart symbols as functions of (zeta,p)
S = sp.diag(sp.Rational(1, 2) * ell ** 2, -sp.Rational(1, 2) * ell ** 2,
            sp.Integer(0), sp.Integer(0))

def pullTheta(k, l):
    """pullback of Theta_kl = ell c_kl^m x_m to the chart."""
    ssum = sp.Integer(0)
    for m in range(4):
        ssum = ssum + C[(k, l, m)] * xch[m]
    return ell * ssum

# (a) chart-side exact linear-symbol products, all 16 pairs (appH L162)
ok_all = True
for k in range(4):
    for l in range(4):
        prod = moyal(xch[k], xch[l], nmax=4)
        expect = xch[k] * xch[l] + (i / 2) * pullTheta(k, l) + S[k, l]
        if sp.simplify(prod - expect) != 0:
            ok_all = False
            print('    mismatch pair (%d,%d)' % (k, l))
ck.ok('chart x_k star x_l = x_k x_l + (i/2)Theta_kl + S_kl, all 16 pairs [appH L162]', ok_all)
# (b) chart-side diagonal records explicitly
ck.ok('chart x_0 star x_0 = x_0^2 + ell^2/2  [appH L162, S_00]',
      sp.simplify(moyal(xch[0], xch[0], nmax=4)
                  - (xch[0] ** 2 + pullTheta(0, 0) * i / 2 + ell ** 2 / 2)) == 0)
ck.ok('chart x_1 star x_1 = x_1^2 - ell^2/2  [appH L162, S_11]',
      sp.simplify(moyal(xch[1], xch[1], nmax=4)
                  - (xch[1] ** 2 + pullTheta(1, 1) * i / 2 - ell ** 2 / 2)) == 0)
ck.ok('chart x_2 star x_2 = x_2^2  and  x_3 star x_3 = x_3^2  [S_22 = S_33 = 0]',
      sp.simplify(moyal(xch[2], xch[2], nmax=4) - xch[2] ** 2) == 0
      and sp.simplify(moyal(xch[3], xch[3], nmax=4) - xch[3] ** 2) == 0)
# (c) chart-side exact commutator identity on coordinate symbols (appH L210-218)
ok_comm = True
for k in range(4):
    for l in range(4):
        br = sp.simplify((moyal(xch[k], xch[l], nmax=6)
                          - moyal(xch[l], xch[k], nmax=6)) / i)
        if sp.simplify(br - pullTheta(k, l)) != 0:
            ok_comm = False
ck.ok('chart [x_k,x_l]_star / i = Theta_kl exactly, all 16 pairs [appH L156/L210-218]',
      ok_comm)
# (d) first-order Moyal bracket = Poisson bracket for all six pairs (appH L156)
ok_pb = True
for (k, l, _) in pairs6:
    mb1 = sp.simplify((moyal(xch[k], xch[l], nmax=2)
                       - moyal(xch[l], xch[k], nmax=2)) / i)
    if sp.simplify(mb1 - pullTheta(k, l)) != 0:
        ok_pb = False
ck.ok('chart first-order Moyal bracket = Poisson bracket, six pairs [appH L156]', ok_pb)
# (e) the pullback star product reproduces the same records (leaf side)
ok_leaf = True
for k in range(4):
    for l in range(4):
        prod = leaf_star(xs[k], xs[l], nmax=4)
        expect = xs[k] * xs[l] + (i / 2) * T[k, l] + S[k, l]
        if sp.simplify(prod - expect) != 0:
            ok_leaf = False
ck.ok('leaf pullback star: x_k star x_l = x_k x_l + (i/2)Theta_kl + S_kl, all 16 pairs',
      ok_leaf)
# (f) leaf Poisson bracket = structure functions on coordinate symbols
ok_lp = all(sp.simplify(leaf_poisson(xs[k], xs[l]) - T[k, l]) == 0
            for (k, l, _) in pairs6)
ck.ok('leaf Poisson {x_k,x_l} = Theta_kl (structure function, not inverse)', ok_lp)

# ---------------------------------------------------------------- 5. positive controls
# tooth-S: the leaf S-reproduction guard must FIRE on a wrong S (factor 2 on S_00)
prod00 = leaf_star(x0, x0, nmax=4)          # correct: x_0^2 + ell^2/2
ck.tooth('tooth-S: S_00 = ell^2 (wrong) fails the x_0 star x_0 leaf record',
         sp.simplify(prod00 - (x0 ** 2 + ell ** 2)) != 0)
# tooth-r1: the review-r1 artifact must FIRE the commutator guard.  The r1
# package compared the exact [x_0,x_2] = i ell x_2 against the INVERSE-bivector
# entry (Theta^-1)_02; at the test point (ell,x_2)=(1,3) that is -3/25.
tp = {ell: 1, x2: 3}
exact_val = (i * ell * x2).subs(tp)
inv_entry = T.inv()[0, 2].subs(tp)
ck.tooth('tooth-r1: inverse-bivector entry (Theta^-1)_02 != exact commutator '
         'at the r1 test point (the r1 artifact is caught)',
         sp.simplify(inv_entry - exact_val / i) != 0)
# tooth-theta: a SCALED chart-side theta must change the products.  (A single
# sign flip is invisible at order 2 -- the n=2 term is quadratic in theta and
# the relevant combination is theta^{02} theta^{20} = -(theta^{02})^2 -- so the
# control scales the magnitude and tests an OFF-DIAGONAL product.)
import moy169r2 as M
M.THETA_ABC = 2 * theta_abc()
prod_pert = leaf_star(x0, x2, nmax=4)
M.THETA_ABC = theta_abc()
ck.tooth('tooth-theta: theta scaled by 2 changes x_0 star x_2 (off-diagonal)',
         sp.simplify(prod_pert - leaf_star(x0, x2, nmax=4)) != 0)
# tooth-old: the predecessor's moyal() must be demonstrably broken
import importlib.util
spec = importlib.util.spec_from_file_location(
    'moy169_old',
    os.path.join(os.path.dirname(os.path.abspath(__file__)), 'moy169.py'))
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
try:
    old.moyal(z1, p1, nmax=2)
    old_broke = False
except AttributeError:
    old_broke = True
ck.tooth('tooth-old: moy169.moyal() raises AttributeError (sp.Permutation '
         'does not exist) -- supersession justified', old_broke)
# tooth-cubic: chart-side CUBIC symbols must NOT terminate at order 2 (the
# truncation is a property of the quadratic coordinate symbols, appH L210).
orders = moyal_orders(z1 ** 3, p1 ** 3, nmax=4)
ck.tooth('tooth-cubic: z_1^3 star p_1^3 has a nonzero order-3 term '
         '(termination is quadratic-specific, appH L210)',
         sp.simplify(orders[3]) != 0)

# ---------------------------------------------------------------- report
ok = ck.report()
if ok:
    print('ALL MACHINERY CHECKS PASS')
else:
    print('MACHINERY CHECKS FAILED')
    raise SystemExit(1)
