"""Which norm is the mean-number sum?  Reproducing review-r2 finding M1.

The round-2 payload glossed Tr( D^{1/2} beta^T D^{-1/2} beta ) as "the
Hilbert--Schmidt norm in the one-particle metric of omega_0".  The gatekeeper
showed the phrase "one-particle metric" has 0 occurrences in the manuscript and
that the identification a reader would test, ||beta||_F^2, is a different number.
The round-3 payload deletes the gloss.  This script records what the trace actually
is, so the deletion is a correction and not a loss.

Exact algebra (cyclicity of the trace, no numerics needed):
    Tr( D^{1/2} beta^T D^{-1/2} beta )
      = Tr( D^{-1/2} beta D^{1/2} beta^T )                       [cyclic]
    || D^{1/4} beta^T D^{-1/4} ||_F^2
      = Tr( (D^{1/4} beta^T D^{-1/4})^T (D^{1/4} beta^T D^{-1/4}) )
      = Tr( D^{-1/4} beta D^{1/2} beta^T D^{-1/4} )
      = Tr( D^{-1/2} beta D^{1/2} beta^T )                       [cyclic]
so the two are EQUAL identically, and likewise for the transposed conjugation.
Neither equals ||beta||_F^2 = Tr(beta^T beta).

Run from the repository root:
    python -I proposals/316-omega-eps-quasi-free-state/norms_316.py
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from scale_316 import run  # noqa: E402
from scale_316 import kron_list, lap1, shift_axis, chi_axis, kappa_axis  # noqa: E402

D_, N_, M_, EPS_ = 1, 24, 5, 0.7


def build(d, n, m, eps):
    """Same construction as scale_316.run, returning the pieces needed for the norms."""
    N = n ** d
    D = kron_list([lap1(n)] * d)
    ev, V = np.linalg.eigh(D)
    s = np.sqrt(ev)
    D12 = (V * s) @ V.T
    Dm12 = (V / s) @ V.T
    # s = ev^{1/2}, so D^{+-1/4} uses ev^{+-1/4} = s^{+-1/2}, NOT s^{+-1/4}.
    Dq = (V * ev ** 0.25) @ V.T         # D^{1/4}
    Dmq = (V / ev ** 0.25) @ V.T        # D^{-1/4}
    chi_vec = np.zeros(n)
    chi_vec[: n // 2] = 1.0
    w = kappa_axis(n, 0, m, chi_vec)
    T = shift_axis(N, n, d, 0, m, w)
    CH = np.diag(chi_axis(n, d, 0))
    Xi = T @ CH - CH @ T
    H = -1j * Xi
    lam, U = np.linalg.eigh(H)
    O = ((U * np.exp(1j * eps * lam)) @ U.conj().T).real
    beta = 0.5 * (O - D12 @ O @ Dm12)
    # construction guards: a wrong fractional exponent would pass every norm check below
    assert np.max(np.abs(Dq @ Dq - D12)) < 1e-9, 'Dq is not D^{1/2}'
    assert np.max(np.abs(Dmq @ Dmq - Dm12)) < 1e-9, 'Dmq is not D^{-1/2}'
    assert np.max(np.abs(Dq @ Dmq - np.eye(N))) < 1e-9, 'Dq Dmq is not the identity'
    return D, D12, Dm12, Dq, Dmq, beta


def fro2(A):
    return float(np.real(np.sum(A.conj() * A)))


def main():
    D, D12, Dm12, Dq, Dmq, beta = build(D_, N_, M_, EPS_)
    tr = float(np.real(np.trace(D12 @ beta.T @ Dm12 @ beta)))
    n_f = fro2(beta)
    n_c1 = fro2(Dq @ beta.T @ Dmq)
    n_c2 = fro2(Dmq @ beta @ Dq)
    # the single-metric weighted form the deleted gloss invites: Tr(beta^T D^{-1/2} beta)
    n_w = float(np.real(np.trace(beta.T @ Dm12 @ beta)))
    print('d=%d n=%d m=%d eps=%.2f' % (D_, N_, M_, EPS_))
    print('  trace D^1/2 b^T D^-1/2 b   = %.11f' % tr)
    print('  ||beta||_F^2               = %.12f   ratio %.4f' % (n_f, tr / n_f))
    print('  ||D^1/4 b^T D^-1/4||_F^2   = %.11f   ratio %.6f' % (n_c1, tr / n_c1))
    print('  ||D^-1/4 b   D^1/4||_F^2   = %.11f   ratio %.6f' % (n_c2, tr / n_c2))
    print('  Tr(b^T D^-1/2 b)           = %.11f   ratio %.6f' % (n_w, tr / n_w))
    assert abs(tr / n_c1 - 1.0) < 1e-9, 'the conjugated identity must be exact'
    assert abs(tr / n_c2 - 1.0) < 1e-9, 'the transposed conjugated identity must be exact'
    assert abs(tr / n_f - 1.0) > 1e-3, 'beta itself is NOT the object; the gloss was wrong'
    print('  -> the trace is a Hilbert-Schmidt norm of the DELTA-CONJUGATED beta,')
    print('     never of beta itself: the round-2 gloss is deleted in round 3.')

    # the review's recorded figures, to show the reproduction is point-for-point
    print()
    print('review-r2 M1 recorded: trace 0.16618332758, ||beta||_F^2 0.611530809715, ratio 0.2717')
    print('this run:              trace %.11f, ||beta||_F^2 %.12f, ratio %.4f' % (tr, n_f, tr / n_f))
    ok = (abs(tr - 0.16618332758) < 5e-9 and abs(n_f - 0.611530809715) < 5e-10
          and abs(tr / n_f - 0.2717) < 5e-4)
    print('REPRODUCES THE REVIEW FIGURES: %s' % ok)
    assert ok, 'the M1 figures do not reproduce at the stated point'

    # a second, off-default point: the identity must hold everywhere, the ratio must move
    D, D12, Dm12, Dq, Dmq, beta = build(2, 6, 1, 0.25)
    tr2 = float(np.real(np.trace(D12 @ beta.T @ Dm12 @ beta)))
    r1 = tr2 / fro2(Dq @ beta.T @ Dmq)
    r2 = tr2 / fro2(beta)
    print('off-default point d=2 n=6 m=1 eps=0.25: trace %.11f  conjugated ratio %.6f  plain ratio %.4f'
          % (tr2, r1, r2))
    assert abs(r1 - 1.0) < 1e-9 and abs(r2 - 1.0) > 1e-3
    print('NORMS OK')


if __name__ == '__main__':
    main()