#!/usr/bin/env python3
"""Package 307 r3: named in-class runs (r2 pack + gatekeeper review-r2 runs + r3 off-slice extremes) via verify_307.secE.
Run from the repository root:  python proposals/307-a-quartic-slice-positivity/onslice_r3.py
Stated class (payload): odd N in [21,41], masses 0.7..1.5 (theta_1^{-1/2} units), families of 9..225 products (L>=3).
Asserts on the class: every form indefinite; negative fraction in [1/9, 1/2]; on-slice ratio in [-0.45, 0) and the
snippet's endpoints attained (some |r| < 1e-3, some |r| > 0.3); off-slice ratio in [-1.45, -0.1] with both ends attained (some r<-1.3, some r>-0.13).
Controls: the r2 on-slice band [-1e-1,-3e-3] and the r2 off-slice band [-0.75,-0.2] must each be violated by some
in-class run (they were false on the class)."""
import sys, io, contextlib
sys.path.insert(0, 'proposals/307-a-quartic-slice-positivity')
with contextlib.redirect_stdout(io.StringIO()):
    import verify_307 as v
R2 = [(21, 1.0, 'near-ray'), (25, 1.0, 'near-ray'), (31, 1.0, 'near-ray'), (41, 1.0, 'near-ray'), (51, 1.0, 'near-ray'),
      (21, 1.0, 'far-ray'), (41, 1.0, 'far-ray')]
GK = [(23, 1.0, 'far-ray'), (25, 1.0, 'far-ray'), (31, 1.0, 'far-ray'), (35, 0.7, 'near-ray'), (35, 1.5, 'far-ray'),
      (29, 1.5, 'near-ray'), (39, 0.7, 'far-ray'), (33, 1.2, 'near-ray'), (23, 1.0, 'far-even'), (39, 0.7, 'far-even'),
      (27, 1.5, 'far-even'), (33, 0.7, 'near-even'), (23, 1.2, 'near'), (39, 0.7, 'near-ray'), (37, 0.7, 'far-ray'),
      (41, 0.7, 'far-ray'), (21, 1.5, 'far-ray')]
R3 = [(23, 0.7, 'far'), (21, 1.5, 'far'), (21, 1.5, 'near-even'), (33, 0.7, 'far-even'), (39, 1.5, 'far-ray'), (22, 1.0, 'far-ray')]
rows = []
for tag, lst in (('r2', R2), ('gk-r2', GK), ('r3', R3)):
    for N, m, md in lst:
        with contextlib.redirect_stdout(io.StringIO()):
            ev = v.secE(N, m, md)
        r = ev[0]/ev[-1]; nneg = int((ev < -1e-10*abs(ev).max()).sum()); L = int(round(len(ev)**0.5))
        oncls = (N % 2 == 1 and 21 <= N <= 41 and 0.7 <= m <= 1.5 and 9 <= L*L <= 225)
        why = '' if oncls else ' OUT-OF-CLASS(' + ', '.join(s for s, c in (('even N: lattice Laplacian not sigma1-symmetric', N % 2 == 0),
              ('N>41', N > 41), ('L=%d <3 sources' % L, L < 3)) if c) + ')'
        rows.append((tag, N, m, md, L, r, nneg, len(ev), oncls))
        print(f'[{tag:5s}] N={N:3d} m={m:.1f} {md:9s} L={L:2d}: min/max {ev[0]:.3e}/{ev[-1]:.3e} ratio {r:+.4f} neg {nneg}/{len(ev)}{why}')
C = [x for x in rows if x[8]]
on = [x for x in C if x[3].endswith('ray')]; off = [x for x in C if not x[3].endswith('ray')]
chk = {}
chk['indefinite (all in-class)'] = all(x[5] < 0 and x[6] >= 1 for x in C)
chk['neg fraction in [1/9,1/2]'] = all(1/9 - 1e-12 <= x[6]/x[7] <= 0.5 + 1e-12 for x in C)
chk['on-slice ratio in [-0.45,0)'] = all(-0.45 <= x[5] < 0 for x in on)
chk['on-slice some |r|<1e-3'] = any(abs(x[5]) < 1e-3 for x in on)
chk['on-slice some |r|>0.3'] = any(abs(x[5]) > 0.3 for x in on)
chk['off-slice ratio in [-1.45,-0.1]'] = all(-1.45 <= x[5] <= -0.1 for x in off)
chk['off-slice some r<-1.3 and some r>-0.13'] = any(x[5] < -1.3 for x in off) and any(x[5] > -0.13 for x in off)
for k, ok in chk.items(): print('CHECK %-32s %s' % (k, 'PASS' if ok else 'FAIL'))
c1 = any(not (-1e-1 <= x[5] <= -3e-3) for x in on); c2 = any(not (-0.75 <= x[5] <= -0.2) for x in off)
print('CTRL-%s r2 on-slice band [-1e-1,-3e-3] violated in class' % ('FIRED' if c1 else 'DEAD'))
print('CTRL-%s r2 off-slice band [-0.75,-0.2] violated in class' % ('FIRED' if c2 else 'DEAD'))
print('in-class runs: %d (on-slice %d, off-slice %d)' % (len(C), len(on), len(off)))
print('ON/OFF-SLICE BANDS r3 ' + ('PASS' if all(chk.values()) and c1 and c2 else 'FAIL'))
