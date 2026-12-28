#!/usr/bin/env python3
"""Package 307 r3: full sweep of the payload's stated class via verify_307.secE: odd N = 21..41, m in {0.7,1.0,1.2,1.5},
families near-ray, far-ray (on the slice) and near-even, far-even, near, far (off the slice). ~4 min.
Run from the repository root:  python proposals/307-a-quartic-slice-positivity/sweep_r3.py
Also checks that the lattice Laplacian is sigma1-symmetric exactly for odd N (why even N is outside the class)."""
import sys, io, contextlib
import numpy as np
sys.path.insert(0, 'proposals/307-a-quartic-slice-positivity')
with contextlib.redirect_stdout(io.StringIO()):
    import verify_307 as v
def sym_defect(N):
    K, _ = v.build_gauss(N, 0.1); n = v.neg(N); P = np.zeros((N*N, N*N))
    for i in range(N):
        for j in range(N): P[n[i]*N + j, i*N + j] = 1
    return np.abs(P @ K @ P.T - K).max()
par = {N: sym_defect(N) for N in (21, 22, 23, 24, 41)}
print('sigma1 defect of lattice Laplacian:', par)
ok_par = all((d == 0.0) == (N % 2 == 1) for N, d in par.items())
stats = {}
for md in ('near-ray', 'far-ray', 'near-even', 'far-even', 'near', 'far'):
    for N in range(21, 42, 2):
        for m in (0.7, 1.0, 1.2, 1.5):
            with contextlib.redirect_stdout(io.StringIO()):
                ev = v.secE(N, m, md)
            L = int(round(len(ev)**0.5)); r = ev[0]/ev[-1]; nn = int((ev < -1e-10*abs(ev).max()).sum())
            print(f'{md:9s} N={N} m={m} L={L} ratio {r:+.5f} neg {nn}/{len(ev)}', flush=True)
            if L >= 3: stats.setdefault(md, []).append((r, nn/len(ev), N, m))
for md, s in stats.items():
    rs = [x[0] for x in s]; fr = [x[1] for x in s]
    print(f'SUMMARY {md:9s} runs {len(s)} ratio {min(rs):+.5f}..{max(rs):+.5f} negfrac {min(fr):.3f}..{max(fr):.3f}')
on = [x for md in ('near-ray', 'far-ray') for x in stats[md]]
off = [x for md in ('near-even', 'far-even', 'near', 'far') for x in stats[md]]
c = {'sigma1 symmetry iff N odd': ok_par,
     'all indefinite': all(x[0] < 0 for x in on + off),
     'negfrac in [1/9,1/2]': all(1/9 - 1e-12 <= x[1] <= 0.5 + 1e-12 for x in on + off),
     'on-slice in [-0.45,0), min|r|<1e-3, max|r|>0.3': all(-0.45 <= x[0] < 0 for x in on) and min(abs(x[0]) for x in on) < 1e-3 and max(abs(x[0]) for x in on) > 0.3,
     'off-slice in [-1.45,-0.1]': all(-1.45 <= x[0] <= -0.1 for x in off)}
for k, ok in c.items(): print('CHECK %-48s %s' % (k, 'PASS' if ok else 'FAIL'))
print('CLASS SWEEP r3 ' + ('PASS' if all(c.values()) else 'FAIL'))
