#!/usr/bin/env python3
"""Package 291, large-grid scan of the square [8,16]^2 (record, not a pass/fail gate).  Run from the repo root:
    python proposals/291-a-jm-remainder-area/scan_291.py
About 5 minutes.  Prints, for theta in {1/16, 1/4, 1} and n in {24, 48, 72, 96} (a = 24/n): the first-order
entropy changes under the relabelling (flow), the undressed cut (full = flow + rem) and the dressed cut (rem),
rem3/rem and rem * a^3 / theta^2.  Expected: rem*a^3/theta^2 within [4.4e-5, 5.3e-5] for theta/a <= 1/2;
rem/flow -> -1 and full bounded for theta = 1 as a decreases (the sharp regime theta*Lambda >~ ell).
"""
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lattice_core import Grid, chihat_gauss, dS_sites

T0 = time.time()
SQ = lambda y2, y3: (y2 > 8) & (y2 < 16) & (y3 > 8) & (y3 < 16)
for th in (0.0625, 0.25, 1.0):
    for n in (24, 48, 72, 96):
        G = Grid(n, 24.0, 0.5, theta=th)
        chq = chihat_gauss(G, (13.0, 10.7), 2.0, 1.0 / th, qmax_sig=7.0)
        D = G.sites(SQ)
        v = {k: dS_sites(G, D, chq, k)[0] for k in ('flow', 'rem', 'rem3')}
        print('th=%.4f n=%3d a=%.3f flow=%+.4e flow*a=%+.4e full=%+.4e rem=%+.4e rem3/rem=%.4f rem/flow=%+.5f '
              'rem*a^3/th^2=%+.4e  %4.0fs' % (th, n, G.a, v['flow'], v['flow'] * G.a, v['flow'] + v['rem'], v['rem'],
                                              v['rem3'] / v['rem'], v['rem'] / v['flow'], v['rem'] * G.a ** 3 / th ** 2,
                                              time.time() - T0), flush=True)
