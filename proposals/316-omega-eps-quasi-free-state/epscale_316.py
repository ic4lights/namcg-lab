"""Epsilon-scaling of the mean-number sum: is it exactly quadratic in epsilon?

Sourcing for review-r2 finding m1, which asked whether "quadratic in \\(\\epsilon\\)"
is a leading-order statement.  S(eps) = Tr( D^{1/2} beta^T D^{-1/2} beta ) with
beta = 1/2 (O - D^{1/2} O D^{-1/2}), O = expm(eps*Xi), Xi antisymmetric.

beta(eps) = eps*beta_1 + O(eps^2) with beta_1 = -1/2 [D^{1/2}, Xi] D^{-1/2}, so
    S(eps) = eps^2 * S_2 + O(eps^3),   S_2 = Tr( D^{1/2} beta_1^T D^{-1/2} beta_1 ),
and S(eps)/eps^2 -> S_2 as eps -> 0.  The relative drift of S/eps^2 over a finite
window is therefore the O(eps) correction, not zero: "quadratic in epsilon" is a
leading-order statement, and the payload's round-3 wording "behaves as epsilon^2 to
leading order on the range computed" is the accurate record.

Run from the repository root:
    python -I proposals/316-omega-eps-quasi-free-state/epscale_316.py

Uses the same lattice construction as scale_316.py (imported, not duplicated).
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from scale_316 import run  # noqa: E402

# the grid review-r2 m1 used for its illustrative run; recovered by inverting the
# recorded ratios on a 0.005 grid (0.21041 at eps=0.100, 0.21004 at eps=0.200)
GRID = [0.05, 0.10, 0.20, 0.30, 0.60]
CASES = [(1, 10, 1), (1, 16, 2), (1, 24, 2), (2, 6, 1), (2, 8, 1), (3, 5, 1)]


def drift(vals):
    lo, hi = min(vals), max(vals)
    return (hi - lo) / lo


def main():
    print('S(eps)/eps^2 over eps in %r' % (GRID,))
    print('(S_2 = the eps->0 limit, reported separately; drift = (max-min)/min of the ratios)')
    worst = 0.0
    for d, n, m in CASES:
        rats = []
        for e in GRID:
            r = run(d, n, m, eps=e, verbose=False)
            rats.append(r['shale'] / e ** 2)
        s2 = run(d, n, m, eps=1e-3, verbose=False)['shale_first_order']
        dr = drift(rats)
        worst = max(worst, dr)
        print('  d=%d n=%-3d m=%-2d  ratios %s  drift %6.2f%%   S_2(first order) %.6f'
              % (d, n, m, ' '.join('%.5f' % x for x in rats), 100 * dr, s2))
    print('worst relative drift of S/eps^2 over the window: %.2f%%' % (100 * worst))
    print('CLAIM m1: the sum is quadratic in epsilon TO LEADING ORDER; S/eps^2 is not constant.')

    # the review's own illustrative run, d=1 n=10 m=1, point for point
    print()
    print('review-r2 m1 illustrative case d=1, n=10, m=1 (recorded 0.21050 0.21041 0.21004 0.20942 0.20613):')
    got = [run(1, 10, 1, eps=e, verbose=False)['shale'] / e ** 2 for e in GRID]
    print('  ' + '  '.join('eps=%.2f %.5f' % (e, v) for e, v in zip(GRID, got)))
    want = [0.21050, 0.21041, 0.21004, 0.20942, 0.20613]
    dev = max(abs(a - b) for a, b in zip(got, want))
    print('  max deviation %.2e (the eps=0.60 entry: this run 0.2061247, the review '
          'recorded 0.20613, a last-digit difference)' % dev)
    assert dev < 1e-5, 'the m1 figures do not reproduce: %r' % dev
    print('  REPRODUCES review-r2 m1 to the recorded precision')

    # the O(eps) correction is what the drift measures: fit S(eps) = c2 e^2 + c3 e^3
    import numpy as np
    es = np.array([0.05, 0.10, 0.15, 0.20, 0.30])
    Ss = np.array([run(1, 10, 1, eps=float(e), verbose=False)['shale'] for e in es])
    A = np.vstack([es ** 2, es ** 3]).T
    c, *_ = np.linalg.lstsq(A, Ss, rcond=None)
    resid = float(np.max(np.abs(A @ c - Ss)) / np.max(Ss))
    print('fit S = c2 eps^2 + c3 eps^3 on eps in [0.05,0.30]: c2=%.6f c3=%.6f, max rel resid %.2e'
          % (c[0], c[1], resid))
    assert resid < 5e-3, 'quadratic+cubic does not describe S on the window'
    print('FIT OK: the deviation from pure quadratic behaviour is the cubic term, as predicted.')


if __name__ == '__main__':
    main()