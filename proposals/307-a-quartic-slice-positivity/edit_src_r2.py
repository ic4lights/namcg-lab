#!/usr/bin/env python3
"""Package 307 r2: apply review-r1 findings 1-4 verbatim (exactly-once replacements) to payload_src_appH_r1.tex
-> payload_src_appH_r2.tex.  Run from this folder or the repo root."""
import os
D = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(D, 'payload_src_appH_r1.tex'), 'rb').read()
F1_OLD = (rb'For \(m=0\), \(k\) is a multiple of the covariance \(1/\lvert w\rvert^2\) of the massless field in four dimensions, which is reflection positive for \(\sigma_1\); this coupling is then of positive type, and the Gaussian measure of \(u\) with this action, the two-point function at first order with the self-energy resummed, is reflection positive for \(\sigma_1\) by the standard criterion, so its rotation form is positive on \(\varrho\)-invariant data.')
F1_NEW = (rb'For \(m=0\), \(k\) is a multiple of the covariance \(1/\lvert w\rvert^2\) of the massless field in four dimensions, which is reflection positive for \(\sigma_1\), so this coupling is of positive type and the first-order term is nonnegative on the null vectors described next.' + b'\n' +
          rb'The Gaussian measure of \(u\) with this action, the two-point function at first order with the self-energy resummed, is then reflection positive for \(\sigma_1\) by the standard criterion only formally: the Fourier multiplier of \(M\) is \(2c\) minus twice that of \(k\ast\), which grows without bound at small momenta, so it is nonnegative only for the infinite coincident value, and a regularisation of \(c\) that keeps \(k\) reflection positive is not given here.')
EDITS = [
    (F1_OLD, F1_NEW),
    (b'with one line of bonds parallel to the edge removed', b'with the bonds that cross the line opposite to the edge removed'),
    (rb'between \(-10^{-1}\) and \(-10^{-2}\) for families on it', rb'between \(-10^{-1}\) and \(-3\times10^{-3}\) for families on it'),
    (rb'Functionals of the time-zero data are \(\varrho\)-invariant,', rb'Functionals of the time-zero fields are \(\varrho\)-invariant, unlike those of the time-zero momenta,'),
    (rb'among them the functionals of the time-zero data in \(R_a\)', rb'among them the functionals of the time-zero fields in \(R_a\)'),
    (rb'On functionals of the time-zero data in \(R_a\) alone', rb'On functionals of the time-zero fields in \(R_a\) alone'),
]
for old, new in EDITS:
    n = src.count(old)
    assert n == 1, (n, old[:60])
    src = src.replace(old, new, 1)
    print('edit applied exactly once: %r' % old[:50].decode())
assert b'time-zero data' not in src and b'\r' not in src
open(os.path.join(D, 'payload_src_appH_r2.tex'), 'wb').write(src)
print('payload_src_appH_r2.tex written, %d B (LF)' % len(src))
