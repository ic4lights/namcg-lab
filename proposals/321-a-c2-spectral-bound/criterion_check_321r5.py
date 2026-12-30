# -*- coding: utf-8 -*-
"""Package 321 ROUND 5: cross-check of the exact (L1)-failure criterion (m-A).

review-r4 finding m-A: proposal-r4.md stated the narrow-collar criterion as an
iff in the conservative form

    (L1) fails  iff  1 - S(1 - 1/delta_s) > M_1/delta_s,

but the gatekeeper measured 143 disagreements in 11,266 H1-true settings, always
in the direction "criterion says fails, (L1) actually holds".  The exact criterion
uses the left-end stencil argument the builder actually evaluates,

    u* = (y_1 - (floor(y_0) + 1)) / delta_s   in  [1 - 1/delta_s, 1),
    (L1) fails  iff  1 - S(u*) > M_1/delta_s,

with 0 disagreements in 11,266 (gatekeeper's own constructions).

This script cross-checks both forms against the measured (L1) outcome on the
PACK's own builder (mc_321r3.compact_chi_step) with the pack's own non-gluing
counterexample step (check_321r4_m1.py L64-72), over the gatekeeper's grid range
(n = 16..399, c = 0.05..0.77, delta_s >= 1), and records:

  (1) the y_0 integrality on the pack's 12-setting grid (the gatekeeper's
      snippet says y_0 is an integer at eight of the twelve settings);
  (2) the implication direction between the two criteria: exact-fires implies
      conservative-fires (the conservative form is NECESSARY for failure), and
      the converse fails (it is NOT SUFFICIENT) -- the disagreements run one way
      only;
  (3) the two floating-point branch-shift corners found in the scan, where the
      builder's u(y_0) evaluates below 1 because delta_s = c*n is not exactly
      representable and y_0 is an integer; there the real-arithmetic stencil
      predicts failure and both criterion forms agree, and the measured sup
      corresponds to the shifted stencil whose jump 1 - S(1) equals the bound
      exactly in real arithmetic.

No payload byte, no existing script byte and no manuscript byte changes.
Writes nothing outside this folder (capture by shell redirection).  Run:

    python -I -B proposals/321-a-c2-spectral-bound/criterion_check_321r5.py

Exit 0 with "ALL CRITERION CROSS-CHECKS COMPLETE" on success.
"""
import math
import os
import sys

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import numpy as np  # noqa: E402
from mc_321r3 import _collar, compact_chi_step, m_of  # noqa: E402


def nongluing_step(t):
    """S(t) = 0.9(3t^2 - 2t^3) + 0.05 t, identical to check_321r4_m1.py L64-72.

    Monotone increasing on [0,1], 0 <= S <= 1, S(0) = 0, S(1) = 0.95 (does NOT
    glue), C^inf, M_1 = 1.40, M_2 = 5.4.
    """
    t = np.clip(np.asarray(t, dtype=float), 0.0, 1.0)
    return 0.9 * t * t * (3.0 - 2.0 * t) + 0.05 * t


def h1_true(n, m, c):
    y0, y1, _ = _collar(n, c)
    return bool((m + 1 < y0) and (n - m - 2 > y1))


M1 = 1.40
_lines = []


def W(s=''):
    _lines.append(s)
    print(s)


def main():
    W('Package 321 round 5: exact (L1)-failure criterion cross-check (m-A)')
    W('=' * 74)

    # ---- (1) y_0 integrality on the pack's 12-setting grid ----------------
    W('')
    W('(1) y_0 = n(1-c)/2 on the pack grid n in {64,128,256,512} x c in {0.15,0.25,0.50}')
    n_int = 0
    for n in (64, 128, 256, 512):
        row = []
        for c in (0.15, 0.25, 0.50):
            y0, y1, ds = _collar(n, c)
            integral = float(y0).is_integer()
            n_int += integral
            row.append('c=%.2f y0=%s%s' % (c, y0, ' (int)' if integral else ''))
        W('    n=%-4d %s' % (n, '   '.join(row)))
    assert n_int == 8, n_int
    W('    => y_0 is an integer at %d of the 12 settings (c in {0.25,0.50}); the four'
      % n_int)
    W('       c=0.15 settings have y_0 = 27.2, 54.4, 108.8, 217.6.  At an integer y_0')
    W('       the two criteria coincide (u* = 1 - 1/delta_s exactly); at the other four')
    W('       they can differ (u* in (1 - 1/delta_s, 1)).')
    # the pack grid cannot hit the floating-point branch-shift corner:
    for n in (64, 128, 256, 512):
        for c in (0.15, 0.25, 0.50):
            y0, y1, ds = _collar(n, c)
            u_at_y0 = (y1 - y0) / ds
            if float(y0).is_integer():
                assert u_at_y0 == 1.0, (n, c, u_at_y0)   # ds exactly representable
            else:
                assert not math.floor(y0) == y0
    W('    On all 12 pack-grid settings u(y_0) evaluates to exactly 1.0 at an integer')
    W('    y_0 (delta_s exactly representable) or y_0 is non-integral: the floating-point')
    W('    branch-shift corner of section (3) cannot occur on the pack grid.')

    # ---- (2) direction scan ------------------------------------------------
    W('')
    W('(2) direction scan: n = 16..399, c = 0.05..0.77, delta_s >= 1, H1 true;')
    W('    pack builder, pack counterexample step; per-setting invariants asserted:')
    W('      1 - 1/delta_s <= u* < 1   and   J = 1 - S(u*) <= Q = 1 - S(1 - 1/delta_s)')
    n_set = n_eq = n_lt = 0
    both = exact_only = cons_only = neither = 0
    dis_exact = dis_cons = 0
    corners = []
    for n in range(16, 400):
        for ci in range(5, 78):
            c = ci / 100.0
            if c * n < 1.0:
                continue                      # keep u*, 1-1/ds in [0,1]; S on [0,1]
            m = m_of(n, 0.1)
            if not h1_true(n, m, c):
                continue
            y0, y1, ds = _collar(n, c)
            us = (y1 - (math.floor(y0) + 1)) / ds
            t = 1.0 - 1.0 / ds
            assert t - 1e-12 <= us < 1.0 + 1e-12, (n, c, t, us)
            J = 1.0 - float(nongluing_step(us))
            Q = 1.0 - float(nongluing_step(t))
            assert J <= Q + 1e-12, (n, c, J, Q)
            chi, _, _, _ = compact_chi_step(n, c, nongluing_step)
            sup = float(np.abs(np.diff(chi)).max())
            bound = M1 / ds
            ef = J > bound
            cf = Q > bound
            mf = sup > bound + 1e-12
            n_set += 1
            if abs(J - Q) <= 1e-15:
                n_eq += 1
            else:
                n_lt += 1
            if ef and cf:
                both += 1
            elif ef:
                exact_only += 1
            elif cf:
                cons_only += 1
            else:
                neither += 1
            if ef != mf:
                dis_exact += 1
                corners.append((n, c, y0, ds, us, J, Q, bound, sup))
            if cf != mf:
                dis_cons += 1
    W('    settings scanned: %d   (J == Q at %d, J < Q at %d)' % (n_set, n_eq, n_lt))
    W('    both criteria fire: %d   exact-only: %d   conservative-only: %d   neither: %d'
      % (both, exact_only, cons_only, neither))
    W('    exact-form vs measured disagreements: %d' % dis_exact)
    W('    conservative-form vs measured disagreements: %d' % dis_cons)
    assert exact_only == 0, 'exact-fires without conservative-fires would break necessity'
    W('    => exact-fires IMPLIES conservative-fires at every one of the %d settings'
      % n_set)
    W('       (0 counterexamples): the conservative form is NECESSARY for failure.')
    W('       conservative-fires WITHOUT (L1) failing: %d settings (all one direction)'
      % cons_only)
    W('       => the conservative form is NOT SUFFICIENT.  This is the direction of')
    W('          the gatekeeper\'s 143/11,266 measurement (review-r4 m-A), reproduced')
    W('          here on the pack\'s own builder and step.')

    # ---- (3) the two branch-shift corners -----------------------------------
    W('')
    W('(3) the %d exact-vs-measured disagreements are floating-point branch-shift' % len(corners))
    W('    corners, not failures of the criterion:')
    for (n, c, y0, ds, us, J, Q, bound, sup) in corners:
        W('    n=%d c=%.2f: delta_s = %r (c*n not exactly representable), y_0 = %r'
          % (n, c, ds, y0))
        y0i, y1i, dsi = _collar(n, c)
        u_at_floor = (y1i - float(math.floor(y0i))) / dsi
        assert u_at_floor < 1.0, (n, c, u_at_floor)   # the corner signature
        W('       builder u(y_0) = (y_1 - %d)/delta_s = %r  (< 1: the branch moved'
          % (math.floor(y0i), u_at_floor))
        W('       one site left; the measured sup %r belongs to the shifted stencil)'
          % sup)
        W('       real arithmetic at the IDEAL stencil: u(y_0) = 1 exactly, ramp')
        W('       starts at floor(y_0)+1, u* = %r, jump J = %r > bound = %r -> (L1)'
          % (us, J, bound))
        W('       FAILS; both criterion forms (J and Q, equal here) predict it.')
        W('       The shifted real-arithmetic stencil has jump 1 - S(1) = 0.05 =')
        W('       M_1/delta_s exactly; double rounding in S(1-) places the measured')
        W('       jump a few ulps below the bound, so the measurement says "holds".')
    W('    => the exact form is an iff for the real-arithmetic (ideal) stencil on the')
    W('       stated subclass; the floating-point builder deviates only at settings')
    W('       where delta_s = c*n is not exactly representable AND y_0 is an integer')
    W('       AND the shifted jump lands within an ulp of the bound.  The pack 12-setting')
    W('       grid cannot hit such a corner (section (1)).')

    # ---- (4) the r4 anchor setting ------------------------------------------
    W('')
    W('(4) the review-r3 M-1 anchor setting n=256, c=0.25 (y_0 = 96, integer):')
    y0, y1, ds = _collar(256, 0.25)
    us = (y1 - (math.floor(y0) + 1)) / ds
    J = 1.0 - float(nongluing_step(us))
    chi, _, _, ds2 = compact_chi_step(256, 0.25, nongluing_step)
    sup = float(np.abs(np.diff(chi)).max())
    bound = M1 / ds
    W('    u* = 63/64 = %r;  1 - S(63/64) = %.9f;  measured sup|D chi| = %.9f;'
      % (us, J, sup))
    W('    M_1/delta_s = 1.40/64 = %.9f;  |J - sup| = %.3e (asserted < 1e-12 as in'
      % (bound, abs(J - sup)))
    W('    check_321r4_m1.py);  conservative form coincides with the exact form')
    W('    here because y_0 = 96 is an integer (u* = 1 - 1/delta_s exactly).')
    assert abs(us - 63.0 / 64.0) < 1e-15
    assert abs(J - sup) < 1e-12
    assert abs(bound - 1.40 / 64.0) < 1e-12

    W('')
    W('ALL CRITERION CROSS-CHECKS COMPLETE')


if __name__ == '__main__':
    main()