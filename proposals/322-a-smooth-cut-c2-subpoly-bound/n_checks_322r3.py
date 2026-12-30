# -*- coding: utf-8 -*-
"""n_checks_322r3.py -- package 322, ROUND 3.  Re-measures the three numbers
that the round-2 review's corrected snippets quote and that round 3 writes into
proposal-r3.md:

  N1 (review-r2 L69, snippet L115)  the sign of the two pieces of the deviation
      dev = ratio - prefactor at (0.1,0.05) and (0.05,0.1): the n-independent
      residual pref*(R-1), R = 1/((1+A)^2(1+B)^2), and the n-dependent lattice
      offset dev - pref*(R-1).
  N5 (review-r2 L77, snippet L131)  the A/B split of |R-1| ~ 2(A+B), A = e^{-1/c},
      B = e^{-(1-2b)/c}: 73% / 98% from B at the two pairs.
  N6 (review-r2 L79, snippet L135)  at b=0 (m=1) the end data E_g is O(1/n^2)
      while h is O(1/n): the measured E_g(4n)/E_g(n) ratios and the h[0] ratios.

No new claim is made here.  Every asserted value is a number quoted in
review-r2.md and re-measured from the profile definition of the package; the
definitions are identical to f1_rate_check_322r2.py (chi_bar logistic form,
m = max(1, round(bn)), N = n - m, E_g = h[0]^2 + h[N-1]^2).

Run from the repository root:
    python -I proposals/322-a-smooth-cut-c2-subpoly-bound/n_checks_322r3.py
"""
import os
import sys

import numpy as np

FAILS = []


def check(ok, label):
    print('%-6s %s' % ('OK' if ok else 'FAIL', label))
    if not ok:
        FAILS.append(label)


def chi_bar(x, c):
    """Logistic form 1/(exp(2(x-1/2)/c)+1): the exact rewrite of (1-tanh)/2."""
    return 1.0 / (np.exp(2.0 * (x - 0.5) / c) + 1.0)


def m_of(n, b):
    return max(1, int(round(b * n)))


def end_data(n, c, b):
    """E_g, h[0], h[N-1] on the box lattice, m = max(1, round(bn)), N = n - m."""
    m = m_of(n, b)
    N = n - m
    h0 = chi_bar(0.0, c) - chi_bar(m / n, c)
    hN = chi_bar((N - 1) / n, c) - chi_bar((n - 1) / n, c)
    return h0 * h0 + hN * hN, h0, hN


# --------------------------------------------------------------------------
# N1 + N5 : sign and order of the two pieces of the deviation
# --------------------------------------------------------------------------
def n1_n5():
    print('N1/N5  dev = ratio - prefactor split into residual + lattice offset')
    sizes = (2 ** 8, 2 ** 12, 2 ** 16, 2 ** 19)
    # values quoted by review-r2 L69 / snippet L115
    quoted_resid = {(0.1, 0.05): -2.698e-4, (0.05, 0.1): -4.417e-7}
    # quoted from the review-r2 SNIPPET (L115), i.e. the values round 3 writes:
    # (0.1,0.05) +1.11e-1 at n=2^8, +3.98e-4 at n=2^16, -8.10e-6 at n=2^19;
    # (0.05,0.1) +6.63e-1 ... +2.07e-4.  The middle n=2^12 value is not quoted
    # by the snippet, so it is only reported, not asserted.
    quoted_off = {(0.1, 0.05): [None, None, 3.98e-4, -8.10e-6],
                  (0.05, 0.1): [6.63e-1, None, None, 2.07e-4]}
    quoted_first = {(0.1, 0.05): 1.11e-1}
    for cc, bb in ((0.1, 0.05), (0.05, 0.1)):
        A = np.exp(-1.0 / cc)
        B = np.exp(-(1.0 - 2.0 * bb) / cc)
        pref = 2.0 * (1.0 - np.exp(-2.0 * bb / cc)) ** 2
        R = 1.0 / ((1.0 + A) ** 2 * (1.0 + B) ** 2)
        resid = pref * (R - 1.0)
        check(R - 1.0 < 0.0 and resid < 0.0,
              'N1 (c=%g, b=%g) the residual pref*(R-1) is NEGATIVE (%+.3e)'
              % (cc, bb, resid))
        check(abs(resid - quoted_resid[(cc, bb)]) < 0.01 * abs(quoted_resid[(cc, bb)]),
              'N1 (c=%g, b=%g) residual matches the review value %.3e (%+.3e)'
              % (cc, bb, quoted_resid[(cc, bb)], resid))
        check(abs((R - 1.0) + 2.0 * (A + B)) < 1e-3 * abs(R - 1.0),
              'N1 (c=%g, b=%g) R-1 = %.3e ~ -2(A+B) = %.3e'
              % (cc, bb, R - 1.0, -2.0 * (A + B)))
        # N5 : the B-dominated split (review-r2 L77 quotes 73.1% and 98.2%)
        shB = 100.0 * B / (A + B)
        want = 73.1 if (cc, bb) == (0.1, 0.05) else 98.2
        check(abs(shB - want) < 0.5,
              'N5 (c=%g, b=%g) B = e^{-(1-2b)/c} carries %.1f%% of |R-1| '
              '(A carries %.1f%%; review-r2 quotes %.1f%%); B/A = e^{2b/c} = %.3g'
              % (cc, bb, shB, 100.0 - shB, want, B / A))
        offs = []
        for n in sizes:
            E, _, _ = end_data(n, cc, bb)
            ratio = E / np.exp(-2.0 * (1.0 - 2.0 * bb) / cc)
            dev = ratio - pref
            offs.append(dev - resid)
        pairs = [(o, qq) for o, qq in zip(offs, quoted_off[(cc, bb)]) if qq is not None]
        if cc == 0.1:
            pairs.append((offs[0], quoted_first[(cc, bb)]))
        worst = max(abs(o - qq) / abs(qq) for o, qq in pairs)
        check(worst < 0.02,
              'N1 (c=%g, b=%g) lattice offsets %s reproduce the snippet values '
              '(worst rel %.1e)' % (cc, bb, ['%+.2e' % o for o in offs], worst))
        if (cc, bb) == (0.1, 0.05):
            check(all(o > 0 for o in offs[:3]) and offs[3] < 0,
                  'N1 (0.1,0.05) the offset is POSITIVE for n <= 2^16 and crosses '
                  'slightly NEGATIVE only at n=2^19 (%+.2e)' % offs[3])
        else:
            check(all(o > 0 for o in offs),
                  'N1 (0.05,0.1) the offset stays POSITIVE throughout (%+.2e ... %+.2e)'
                  % (offs[0], offs[-1]))


# --------------------------------------------------------------------------
# N6 : b = 0  =>  m = 1, h = O(1/n), E_g = O(1/n^2)
# --------------------------------------------------------------------------
def n6():
    print()
    print('N6  b=0 (m=1): end data scales as 1/n^2, h as 1/n')
    cc = 0.1                      # the c at which review-r2 L79 quotes its ratios
    ns = (1024, 4096, 16384)
    res = [end_data(n, cc, 0.0) for n in ns]
    E = [r[0] for r in res]
    h0 = [r[1] for r in res]
    r1, r2 = E[1] / E[0], E[2] / E[1]
    q1, q2 = 0.0607, 0.0620
    check(abs(r1 - q1) < 0.002 and abs(r2 - q2) < 0.002,
          'N6 (c=0.1, b=0) E_g(4n)/E_g(n) = %.4f and %.4f ~ 1/16 = %.4f '
          '(review-r2 quotes %.4f and %.4f)' % (r1, r2, 1.0 / 16.0, q1, q2))
    check(abs(E[0] / E[1] - 16.0) < 1.0 and abs(E[1] / E[2] - 16.0) < 1.0,
          'N6 (c=0.1, b=0) E_g grows one power faster than 1/n: the per-4x drop is '
          '%.2f and %.2f, not 4' % (E[0] / E[1], E[1] / E[2]))
    check(abs(h0[0] / h0[1] - 4.0) < 0.05 and abs(h0[1] / h0[2] - 4.0) < 0.05,
          'N6 (c=0.1, b=0) h[0] itself is O(1/n): ratios %.3f and %.3f ~ 4 '
          '(review-r2 quotes 4.03 and 4.01)' % (h0[0] / h0[1], h0[1] / h0[2]))
    check(m_of(1024, 0.0) == 1 and m_of(16384, 0.0) == 1,
          'N6 the separation rule degenerates to m=1 at b=0 for every n here')


def main():
    print('=== n_checks_322r3.py : re-measurement of the review-r2 snippet numbers ===')
    n1_n5()
    n6()
    print()
    if FAILS:
        print('%d FAILED check(s): %r' % (len(FAILS), FAILS))
        return 1
    print('All N1/N5/N6 snippet numbers reproduced.')
    print('Done (N1, N5, N6).')
    return 0


if __name__ == '__main__':
    sys.exit(main())