# -*- coding: utf-8 -*-
"""B6-block edit for verify198_r1.py: replace the failed convergence check
(grids n=12,16,20, too coarse for the oscillatory near-diagonal integrand of
the e^{is Im q} witness) with resolution-stability checks at the resolutions
the diagnostic established (n=40,48,56 for Imq; n=32,40 for tanh) plus a
domain-independence check (R=3 vs R=4.5).  Byte surgery, LF file.
Run:  python -X utf8 proposals/198-a-rank4-selection-datum/edit_verify_r1.py
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')
p = 'proposals/198-a-rank4-selection-datum/verify198_r1.py'
s = open(p, 'rb').read().decode('utf-8')

start = s.index("# --- B6: convergence under refinement ---")
end = s.index("# --- B7: the third-order defect")

new_block = '''# --- B6: resolution stability and domain independence of the witness defects ---
# The e^{is Im q} witness integrand oscillates near the diagonal (q -> infinity),
# so its Riemann sums need n >= 40 to stabilise (diag198_r1.py records the full
# scan: the value converges to ~-1.55e-2 and is domain-independent); the tanh
# witness converges by n=32.  The payload claims only nonzero finite-grid
# values; these checks show the values are not coarse-grid artifacts.
print('--- B6: resolution stability and domain independence ---')
def scan_quartic(phi_fn, nlist, R=3.0):
    out = []
    for n in nlist:
        Zn, h2n, _ = make_grid(n, R)
        A2n = make_kernel(Zn, np.random.default_rng(41))
        A3n = make_kernel(Zn, np.random.default_rng(43))
        Phn = phi_fn(qmat(Zn))
        d, f, _, _, _ = defect23_quartic(h2n, Phn, A2n, A3n)
        out.append((n, d))
    return out
conv = scan_quartic(lambda Qx: phi_expImQ(Qx, 0.7), (40, 48, 56))
print('    e^{is Im q} s=0.7: ' + '  '.join('n=%d: %+.5e' % (n, d.real) for n, d in conv))
vals = [abs(d.real) for _, d in conv]
check('B6a Imq witness defect resolution-stable and nonzero (n=40,48,56)',
      min(vals) > 1e-2 and abs(vals[-1] - vals[-2]) / max(vals[-1], 1e-300) < 0.01,
      'min |defect| %.3e; last-two rel change %.2e'
      % (min(vals), abs(vals[-1] - vals[-2]) / max(vals[-1], 1e-300)))
conv_t = scan_quartic(lambda Qx: phi_tanh(Qx, 0.9), (32, 40))
print('    e^{is tanh(Im q)} s=0.9: ' + '  '.join('n=%d: %+.5e' % (n, d.real) for n, d in conv_t))
valst = [abs(d.real) for _, d in conv_t]
check('B6b tanh witness defect resolution-stable and nonzero (n=32,40)',
      min(valst) > 4e-2 and abs(valst[-1] - valst[-2]) / max(valst[-1], 1e-300) < 0.001,
      'min |defect| %.3e; last-two rel change %.2e'
      % (min(valst), abs(valst[-1] - valst[-2]) / max(valst[-1], 1e-300)))
conv_d45 = scan_quartic(lambda Qx: phi_expImQ(Qx, 0.7), (52,), R=4.5)
v3 = abs(conv[-1][1].real)
v45 = abs(conv_d45[0][1].real)
check('B6c Imq witness defect domain-independent (R=3 n=56 vs R=4.5 n=52)',
      abs(v3 - v45) / max(v3, 1e-300) < 0.02,
      'R=3: %.5e  R=4.5: %.5e  rel diff %.2e'
      % (conv[-1][1].real, conv_d45[0][1].real, abs(v3 - v45) / max(v3, 1e-300)))

'''

s = s[:start] + new_block + s[end:]
open(p, 'wb').write(s.encode('utf-8'))
print('B6 block replaced; file is %d bytes' % len(s.encode('utf-8')))