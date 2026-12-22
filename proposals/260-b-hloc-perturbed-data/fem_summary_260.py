"""Item 260 - verdicts from the 4D FEM runs (fem_out/*.json written by fem_sphere_260.py).
Observable: Delta D(s) = D_case(s) - D_base(s) on the same mesh (removes the common relative-O(s) curvature drift and
the common lattice error of the leading term).
 - smooth-type cases (smooth, smoothodd, kinka): no s^{-1/2} term  <=>  Delta D -> 0 like sqrt(s):
       |Delta D| <= 0.25 |pred(kinkw)| at every s, and Delta D/sqrt(s) varies by < 30% (or |Delta D| < 0.005).
 - perturbed area: T_smooth/(F_Sigma T_base) within 1% of 1 at every s (leading coefficient = PERTURBED area),
       and the wrong-area tooth (REF with F=1) gives |D_wrong| > 0.5 at every s (FIRES).
 - kinks (teeth): Delta D has the predicted sign; within 25% of the item-259 prediction at s >= 0.02 (NR32);
       NR44 closer to the prediction than NR32 (where run); linear extrapolation in the mesh size h ~ 1/NR at s=0.02
       within 12%; amplitude 0.4 vs 1: ratio within 0.40 +- 0.03 (first order).
Run (from the proposal folder): python fem_summary_260.py
"""
import json, glob, numpy as np

def load(case, nr=32, amp=1.0):
    f = f'fem_out/{case}_n2_nr{nr}_amp{amp}.json'
    return json.load(open(f))

ok = True
def check(name, cond):
    global ok
    print(('PASS ' if cond else 'FAIL ') + name)
    ok = ok and bool(cond)

s = np.array(load('base')['s']); rs = np.sqrt(s)
base = {nr: np.array(load('base', nr)['D']) for nr in (32, 44)}
pw = load('kinkw')['pred']
print('s =', s)
for c in ('smooth', 'smoothodd', 'kinka'):
    dD = np.array(load(c)['D']) - base[32]
    r = dD/rs
    print(f'{c:10s} Delta D = {np.round(dD, 4)}   Delta D/sqrt s = {np.round(r, 4)}')
    check(f'{c}: |Delta D| <= 0.25|pred_kinkw|', np.all(abs(dD) <= 0.25*abs(pw)))
    check(f'{c}: Delta D ~ sqrt(s) (no s^-1/2)', np.ptp(r) < 0.3*np.max(abs(r)) or np.max(abs(dD)) < 0.005)
# smooth at NR44 if present
if glob.glob('fem_out/smooth_n2_nr44_amp1.0.json'):
    dD44 = np.array(load('smooth', 44)['D']) - base[44]
    print(f'smooth NR44 Delta D = {np.round(dD44, 4)}   /sqrt s = {np.round(dD44/rs, 4)}')
    check('smooth NR44: Delta D ~ sqrt(s)', np.ptp(dD44/rs) < 0.3*np.max(abs(dD44/rs)))
# perturbed area: leading coefficient. T/(c A_G/4pi s) is printed in the .out files; recompute from D and REF ratio
sm = load('smooth'); FS = sm['FS']
Dw = np.array(sm['Dwrong'])
print('wrong-area tooth D_wrong =', np.round(Dw, 3))
check('wrong-area tooth fires (|D_wrong| > 0.5)', np.all(abs(Dw) > 0.5))
def lead(fn):
    for line in open(fn):
        if line.startswith('T/(c A_G'):
            return np.array([float(x) for x in line.split('[')[1].split(']')[0].split()])
Ls, Lb = lead('fem_sphere_260_smooth.out'), lead('fem_sphere_260_base.out')
print('T_smooth/(F_S T_base) =', np.round(Ls/Lb, 4), ' (F_Sigma =', FS, ')')
check('leading coefficient carries the perturbed area (ratio within 1%)', np.all(abs(Ls/Lb - 1) < 0.01))
# kinks
for c in ('kinkw', 'kinkf', 'kinkb'):
    d = load(c); pred = d['pred']; dD = np.array(d['D']) - base[32]
    print(f'{c:6s} pred {pred:+.4f}  NR32 Delta D = {np.round(dD, 4)}')
    check(f'{c}: sign', np.all(np.sign(dD) == np.sign(pred)))
    check(f'{c}: within 25% at s>=0.02 (NR32)', np.all(abs(dD[2:] - pred) < 0.25*abs(pred)))
    if glob.glob(f'fem_out/{c}_n2_nr44_amp1.0.json'):
        dD44 = np.array(load(c, 44)['D']) - base[44]
        ext = (dD44[2] - (32/44)*dD[2])/(1 - 32/44)
        print(f'        NR44 Delta D = {np.round(dD44, 4)}   h-linear extrapolation at s=0.02: {ext:+.4f}')
        check(f'{c}: NR44 closer to prediction than NR32 (s>=0.015)', np.all(abs(dD44[1:] - pred) < abs(dD[1:] - pred)))
        check(f'{c}: extrapolation within 12%', abs(ext - pred) < 0.12*abs(pred))
    if glob.glob(f'fem_out/{c}_n2_nr32_amp0.4.json'):
        d4 = np.array(load(c, 32, 0.4)['D']) - base[32]
        ratio = d4/dD
        print(f'        amp 0.4 / amp 1 ratio = {np.round(ratio, 3)}')
        check(f'{c}: linear in the kink (ratio 0.40 +- 0.03)', np.all(abs(ratio - 0.4) < 0.03))
print('ALL PASS' if ok else 'SOME FAIL')
