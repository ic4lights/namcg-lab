"""Item 257: mesh-convergence calibration of fem_cone.py for the absolute
values (F0 flat cone, F1 frozen anisotropic, T2 singular weight).
The lattice error of C(s) at the tip is found to scale like h (radial
spacing); a linear extrapolation in h from NR = 44, 66, 88 (NTH = 48) is
compared with -1/8 (F0, F1) and with the Bessel value C_gamma(2) (T2).
Run: python fem_convergence.py   (about 3-6 minutes; run_capped if needed)
"""
import numpy as np, sys, time
src = open(__file__.replace('fem_convergence.py', 'fem_cone.py'), encoding='utf-8').read()
ns = {}
exec(src[:src.index('svals = np.array')], ns)
exec(src[src.index('def C_bessel'):src.index('pred = (1/12)')], ns)
I2 = np.eye(2)
G0 = np.array([[1.7, 0.6], [0.6, 0.8]]); r0 = 2.3
sv = np.array([0.008, 0.032])
cases = {
    'F0': (lambda x, y: I2, lambda x, y: 1.0),
    'F1': (lambda x, y: r0*G0, lambda x, y: r0),
    'T2': (lambda x, y: np.hypot(x, y)*I2, lambda x, y: np.hypot(x, y)),
}
res = {k: [] for k in cases}
hs = []
for NR in (44, 66, 88):
    ns['NR'] = NR; ns['NTH'] = 48
    t0 = time.time()
    hs.append(1.0/NR)
    for k, (A, r) in cases.items():
        res[k].append(ns['C_of'](A, r, sv))
    print(f"NR={NR}: " + "  ".join(f"{k}={np.round(res[k][-1], 5)}" for k in cases), f"({time.time()-t0:.0f}s)", flush=True)
hs = np.array(hs)
targets = {'F0': -0.125, 'F1': -0.125, 'T2': ns['C_bessel'](2, 0.5)}
allok = True
for k in cases:
    arr = np.array(res[k])            # shape (3 meshes, len(sv))
    for i, s in enumerate(sv):
        p = np.polyfit(hs, arr[:, i], 1)
        ext = p[1]
        ok = abs(ext - targets[k]) < 0.006
        allok &= ok
        print(f"{'PASS' if ok else 'FAIL'} {k} s={s}: h->0 linear extrapolation {ext:.5f} vs target {targets[k]:.5f}")
print("ALL", "PASS" if allok else "FAIL")
