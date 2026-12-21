# -*- coding: utf-8 -*-
"""
Item 247 verification script, part B (proposal 247-b-stationarity-first-number, round 1).

Companion to verify247.py.  This file carries the corroboration of the correction from an
independent formula that the manuscript already integrates, plus the equivalent forms of the
fixed-G-volume-density constraint on the counted ansatz.

  C10  appH L3381: "With delta rho = 0 the first-order metric is
       delta G = 2 phi (G_perp - G_par) plus mixed components, where phi = delta omega_34 / b".
       On the radial block background Theta^{12} = 1/F(r^2), Theta^{34} = 1/b one has
       G = diag(F^2, F^2, b^2, b^2), G_perp = F^2 delta_ij, G_par = b^2 delta_ab.
       This script checks that the displayed delta G satisfies the G-trace condition
       Tr(G^{-1} delta G) = 0 (so it IS a fixed-G-volume-density variation, as L3381 asserts)
       and that its ORDINARY coordinate trace 4 phi (F^2 - b^2) is not zero, so "traceless"
       at appH L3159 cannot mean the ordinary coordinate trace.

  C11  The fixed-G-volume-density constraint on the counted ansatz of appH L2278-2282, in its
       two equivalent forms, against the ordinary-trace constraint recorded at appH L2281.

  C12  The constant mode of the G-trace constraint, (a, b, c) = (C, 0, -(theta_1^2/theta_2^2) C),
       is the direction of the microscopic constant relative rescaling profile
       r = (-theta_2/(2 theta_1), 0, 0, x^3) of appH L3225 for every theta_1 theta_2 != 0,
       and the ordinary-trace constant mode (C, 0, -C) is not, off the isotropic locus.

Run:  python -I verify247b.py
Exit status 0 iff every check and every positive control behaves as asserted.
"""

import sys
import sympy as sp

th1, th2, F, bb, phi, Cst = sp.symbols('theta1 theta2 F b phi C', nonzero=True)
t = sp.symbols('t', nonnegative=True)
A_, B_, C_ = sp.symbols('a b c', cls=sp.Symbol)

RESULTS = []


def record(name, ok, detail=''):
    RESULTS.append((name, bool(ok), detail))
    print(('PASS ' if ok else 'FAIL ') + name + (('  | ' + detail) if detail else ''))


def must_fail(name, fn):
    try:
        v = fn()
    except Exception:
        record('CTRL ' + name, True, 'control fired (exception)')
        return
    record('CTRL ' + name, not v, 'control fired (returned %r)' % (v,))


# ---------------------------------------------------------------- C10
def c10():
    Th = sp.zeros(4, 4)                       # radial block background
    Th[0, 1] = 1 / F
    Th[1, 0] = -1 / F
    Th[2, 3] = 1 / bb
    Th[3, 2] = -1 / bb
    K = Th.T * Th                             # eta = delta
    G = K.inv()
    ok_G = sp.simplify(G - sp.diag(F**2, F**2, bb**2, bb**2)) == sp.zeros(4, 4)
    Gperp = sp.diag(F**2, F**2, 0, 0)
    Gpar = sp.diag(0, 0, bb**2, bb**2)
    dG = 2 * phi * (Gperp - Gpar)
    gtrace = sp.simplify(sp.trace(G.inv() * dG))
    ordinary = sp.simplify(sp.trace(dG))
    ok_gtrace = gtrace == 0
    ok_ord_val = sp.simplify(ordinary - 4 * phi * (F**2 - bb**2)) == 0
    record('C10 appH L3381 delta G = 2 phi (G_perp - G_par) is G-traceless, not ordinarily traceless',
           ok_G and ok_gtrace and ok_ord_val,
           'Tr(G^{-1} dG) = %s ; Tr(dG) = %s' % (gtrace, ordinary))
    must_fail('C10 ordinary trace read as the fixed-volume condition',
              lambda: ordinary == 0)
    ok_iso = sp.simplify(ordinary.subs({bb: F})) == 0 and gtrace == 0
    record('C10b the two readings agree on the isotropic locus F = b', ok_iso,
           'Tr(dG) vanishes there, as it must')
    must_fail('C10b ordinary trace is not identically constant',
              lambda: sp.simplify(ordinary.subs({bb: F}) - 1) == 0)


# ---------------------------------------------------------------- C11
def c11():
    p, q = sp.symbols('p q', nonnegative=True)
    dG = sp.zeros(4, 4)
    dG[0, 0] = A_ + B_ * p
    dG[1, 1] = A_ + B_ * q
    dG[0, 1] = dG[1, 0] = B_ * sp.sqrt(p * q)
    dG[2, 2] = dG[3, 3] = C_
    ordinary = sp.expand(dG.trace()).subs({p: t - q})
    Kinv = sp.diag(th1**2, th1**2, th2**2, th2**2)          # G^{-1} = K
    gtrace = sp.expand(sp.trace(Kinv * dG)).subs({p: t - q})

    form1 = sp.simplify(gtrace - (th1**2 * (2 * A_ + t * B_) + 2 * th2**2 * C_)) == 0
    record('C11a G-trace constraint form 1: theta_1^2 (2a + t b) + 2 theta_2^2 c = 0', form1)

    sol = sp.solve(gtrace, C_)[0]
    form2 = sp.simplify(sol + (th1**2 / th2**2) * (A_ + t * B_ / 2)) == 0
    record('C11b G-trace constraint form 2: c = -(theta_1^2/theta_2^2)(a + t b / 2)', form2,
           'the appH L2281 constraint c = -(a + t b/2) scaled by theta_1^2/theta_2^2')

    diff = sp.simplify(gtrace - ordinary)
    diff_constr = sp.simplify(diff.subs(C_, -A_ - t * B_ / 2))
    ok_diff = sp.simplify(diff_constr - (th1**2 - th2**2) * (2 * A_ + t * B_)) == 0
    record('C11c on the ordinary-trace family the two constraints differ by '
           '(theta_1^2 - theta_2^2)(2a + t b)', ok_diff,
           'difference = %s ; they coincide iff theta_1^2 = theta_2^2' % diff_constr)
    must_fail('C11c no-difference claim', lambda: diff == 0)
    sep = sp.simplify(diff_constr.subs({th1: 1, th2: 2}))
    record('C11c2 teeth at (theta_1,theta_2) = (1,2)', sep != 0, 'difference = %s' % sep)

    u = sp.Function('u')(t)
    a_sol = -t * u - sp.Integral(u / 2, t) + Cst
    res = sp.simplify(2 * sp.diff(a_sol + t * u, t) + u)
    record('C11d transversality 2(a+tb)\' + b = 0 is theta-independent (unchanged by the correction)',
           res == 0)
    cm_c = sp.solve(gtrace.subs({A_: Cst, B_: 0}), C_)[0]
    ok_cm = sp.simplify(cm_c + Cst * th1**2 / th2**2) == 0
    record('C11e constant mode of the G-trace constraint is c = -(theta_1^2/theta_2^2) C', ok_cm,
           'appH L2293 records c = -C')
    must_fail('C11e isotropic-only constant mode', lambda: sp.simplify(cm_c + Cst) == 0)


# ---------------------------------------------------------------- C12
def c12():
    eps = sp.symbols('epsilon')
    A = -th2 / (2 * th1)
    th1e = 1 / (1 / th1 - eps * 2 * A)
    th2e = 1 / (1 / th2 - eps * 1)
    dth1 = sp.diff(th1e, eps).subs(eps, 0)
    dth2 = sp.diff(th2e, eps).subs(eps, 0)
    g1, g2 = th1**-2, th2**-2
    dg1 = sp.simplify(-2 * g1 * dth1 / th1)       # block component along (x^1,x^2)
    dg2 = sp.simplify(-2 * g2 * dth2 / th2)       # block component along (x^3,x^4)
    v_corr = sp.Matrix([Cst, -Cst * th1**2 / th2**2])     # corrected mode (a, c)
    v_old = sp.Matrix([Cst, -Cst])                        # appH L2293 mode (a, c)
    cross = sp.simplify(dg1 * v_corr[1] - dg2 * v_corr[0])
    record('C12 the corrected constant mode is the microscopic rescaling direction',
           cross == 0, 'cross of (dg1,dg2) with (C, -theta_1^2 C/th2^2) = %s' % cross)
    cross_old = sp.simplify(dg1 * v_old[1] - dg2 * v_old[0])
    ok_tooth = sp.simplify(cross_old.subs({th1: 1, th2: 2})) != 0
    record('C12b teeth: the appH L2293 mode (C,0,-C) is not it off the isotropic locus',
           ok_tooth, 'cross at (theta_1,theta_2)=(1,2) = %s'
           % sp.simplify(cross_old.subs({th1: 1, th2: 2})))
    ok_iso = sp.simplify(cross_old.subs({th1: 1, th2: 1})) == 0
    record('C12c the two modes coincide on the isotropic locus', ok_iso)
    must_fail('C12 isotropic-only overclaim', lambda: cross_old == 0)
    ok_ratio = sp.simplify(dg2 / dg1 + th1**2 / th2**2) == 0
    record('C12d the microscopic direction has block ratio dg2/dg1 = -theta_1^2/theta_2^2', ok_ratio)


def main():
    c10(); c11(); c12()
    n_fail = sum(1 for _, ok, _ in RESULTS if not ok)
    n_ctrl = sum(1 for nm, _, _ in RESULTS if nm.startswith('CTRL'))
    print('')
    print('checks: %d   positive controls: %d   failures: %d' % (len(RESULTS), n_ctrl, n_fail))
    return 1 if n_fail else 0


if __name__ == '__main__':
    sys.exit(main())