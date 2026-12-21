"""Item 244 r1 - diagnostic for the certified root finder (exploration A)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import explore244_a as E

np.seterr(all='ignore')

for n, eta in [(2, 0.3), (2, 0.0), (3, 1.0)]:
    t, s = E.fam_uniform(n, eta)
    g = np.arange(0.0, 2.0, 1e-4)
    v = E.f_batch(g, t, s)
    a = np.abs(v)
    print(f'--- n={n} eta={eta} ---')
    print('  min|f| on [0,2] =', a.min())
    idx = np.where(np.sign(v[:-1]) * np.sign(v[1:]) < 0)[0]
    print('  sign changes in [0,2]:', len(idx), np.round(g[idx][:8], 5))
    imin = np.where((a[1:-1] <= a[:-2]) & (a[1:-1] <= a[2:]))[0] + 1
    print('  local minima of |f|:', len(imin), 'max |f| at a min:', a[imin].max() if len(imin) else None)
    print('  |f| at minima sorted[:12]:', np.round(np.sort(a[imin])[:12], 6))
    r = E.certified(t, s, 2.0, h=2e-4)
    print('  certified in [0,2]:', np.round(r, 6))