"""Item 261 - PASS/FAIL summary of fem_deriv_261 outputs (central differences in the amplitude).
rem2 = dT/deps - dREFd/deps (same-mesh frozen reference carrying the case's data: area and kink terms) must be O(1):
growth exponent p (slope of log|rem2| vs -log s) < 0.3.  TEETH: dT/deps - dREF/deps for kinkb (kink term omitted) and
dT/deps for smooth (area term omitted) must grow (p >= 0.4).
Run: python fem_deriv_summary_261.py fem_deriv_261_smooth_nr32.json fem_deriv_261_kinkb_nr32.json"""
import sys, json
import numpy as np
def slope(s, r): return np.polyfit(-np.log(s), np.log(np.abs(np.asarray(r)) + 1e-300), 1)[0]
ok = {}
for fn in sys.argv[1:]:
    d = json.load(open(fn)); s = np.array(d['s']); c = d['case']
    dT, dR, dQ, rem2 = (np.array(d[k]) for k in ('dT', 'dR', 'dQ', 'rem2'))
    p = slope(s, rem2); print(f"{c}: rem2 = {np.round(rem2, 5)}  p = {p:+.3f}")
    ok[f'{c}: rem2 = O(1) (p < 0.3)'] = p < 0.3
    tooth = dT - dR if c == 'kinkb' else dT
    pt = slope(s, tooth); print(f"{c}: TOOTH ({'kink term omitted' if c == 'kinkb' else 'area term omitted'}) p = {pt:+.3f}")
    ok[f'CTRL {c} tooth fires (p >= 0.4)'] = pt >= 0.4
for k, v in ok.items(): print(('PASS ' if v else 'FAIL ') + k)
print('ALL', 'PASS' if all(ok.values()) else 'FAIL')
