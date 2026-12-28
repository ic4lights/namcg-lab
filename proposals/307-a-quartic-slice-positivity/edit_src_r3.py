#!/usr/bin/env python3
"""Package 307 r3: apply review-r2 finding 1 (corrected snippet, verbatim) to payload_src_appH_r2.tex, then the
off-slice band correction found by the r3 odd-N class sweep (sweep_r3.py) -> payload_src_appH_r3.tex.
Run from this folder or the repo root."""
import os
D = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(D, 'payload_src_appH_r2.tex'), 'rb').read()
# review-r2 "Corrected snippet", verbatim
F1_OLD = rb'the ratio of the least to the largest eigenvalue lies between \(-0.75\) and \(-0.2\) for families off the slice and between \(-10^{-1}\) and \(-3\times10^{-3}\) for families on it.'
F1_NEW = rb'the ratio of the least to the largest eigenvalue lies between \(-0.75\) and \(-0.2\) for families off the slice, and for families on it it is negative with a magnitude that varies irregularly with \(N\), the mass and the lattice positions of the sources, from below \(10^{-3}\) to about \(0.4\).'
# r3 sweep (sweep_r3.py): off-slice odd-N in-class ratios range from -1.394 (N=23, m=0.7, far, 225 products) to -0.120 (N=33, m=0.7, far-even)
F2_OLD = rb'lies between \(-0.75\) and \(-0.2\) for families off the slice,'
F2_NEW = rb'lies between about \(-1.4\) and \(-0.1\) for families off the slice,'
for old, new in ((F1_OLD, F1_NEW), (F2_OLD, F2_NEW)):
    n = src.count(old)
    assert n == 1, (n, old[:60])
    src = src.replace(old, new, 1)
    print('edit applied exactly once: %r' % old[:60].decode())
assert b'3\\times10^{-3}' not in src and b'\\(-0.75\\)' not in src and b'\r' not in src
open(os.path.join(D, 'payload_src_appH_r3.tex'), 'wb').write(src)
print('payload_src_appH_r3.tex written, %d B (LF)' % len(src))
