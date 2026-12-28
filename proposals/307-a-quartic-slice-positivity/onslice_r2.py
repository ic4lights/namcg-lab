#!/usr/bin/env python3
"""Package 307 r2: reproduce the gatekeeper's on-slice (ray) runs with verify_307.secE at m=1 (theta_1^{-1/2} units).
Run from the repository root:  python proposals/307-a-quartic-slice-positivity/onslice_r2.py
Prints ratio lambda_min/lambda_max per run; asserts each is in [-1e-1, -3e-3] for N <= 41 and families of >= 9 products
(the payload's stated class); the N=21 far-ray run has only 2 sources (4 products) and lies outside that class."""
import sys, io, contextlib
sys.path.insert(0, 'proposals/307-a-quartic-slice-positivity')
import verify_307 as v
runs = [(21, 'near-ray'), (25, 'near-ray'), (31, 'near-ray'), (41, 'near-ray'), (51, 'near-ray'),
        (21, 'far-ray'), (41, 'far-ray')]
ok = True
for N, md in runs:
    with contextlib.redirect_stdout(io.StringIO()):
        ev = v.secE(N, 1.0, md)
    r = ev[0]/ev[-1]; nneg = int((ev < -1e-10*abs(ev).max()).sum())
    inr = (-1e-1 <= r <= -3e-3)
    L = int(round(len(ev)**0.5))
    if N <= 41 and L*L >= 9: ok &= inr
    print(f'N={N:3d} m=1.0 {md:9s} L={L}: min/max {ev[0]:.3e}/{ev[-1]:.3e} ratio {r:+.4f} neg {nneg}/{len(ev)} in-range={inr}')
print('ON-SLICE RANGE (N<=41, >=9 products) ' + ('PASS' if ok and all(v.PASS) else 'FAIL'))
