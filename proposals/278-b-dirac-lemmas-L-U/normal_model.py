r"""Proposal 278 r1, normal-plane model checks (run from repo root):
    python proposals/278-b-dirac-lemmas-L-U/normal_model.py
Two-component twisted block, twist a in (0,1/2), less singular extension: the upper component uses the Bessel order
-a in the one critical channel, all other orders are |l - a| (l integer) in both components.  z = r^2/(2t).
Per block, 4 pi t * (diagonal of e^{-tO_N}) = S(z) + S(z) + E_a(z),  S(z) = sum_l e^{-z} I_{|l-a|}(z),
E_a(z) = e^{-z}(I_{-a}(z) - I_a(z)) = (2/pi) sin(pi a) e^{-z} K_a(z).
Checks:
 N1 diamagnetic part: S(z) <= 1 (componentwise-regular diagonal below the free one);      tooth: S + E_a exceeds 1.
 N2 critical term: z^a E_a(z) <= 2^a / Gamma(1-a) <= sqrt(2/pi), uniform as a -> 1/2;       tooth: z^{a/2} E_a unbounded.
 N3 relative trace per block = a^2 (integral of 2(S-1) + E_a), s-independent (dilations);  item-275 value.
 N4 absolute moments int |u|^k |rho_rel| d^2u (k = 0,1,2) stay bounded as a -> 1/2;
    tooth: the absolute moment of a density of order r^{-2a-1} (one non-Dirac normal derivative, O(1) coefficient)
    is Gamma(1/2 - a)/2 ~ 1/(1-2a).
"""
import numpy as np
from scipy import special as sp, integrate

ok = True
def check(name, cond, msg=''):
    global ok
    ok = ok and bool(cond)
    print(('PASS ' if cond else 'FAIL ') + name + (' ' + msg if msg else ''))

def S(z, a):
    L = int(z + 12 * np.sqrt(z + 1) + 40)
    ls = np.arange(-L, L + 1)
    return float(np.sum(sp.ive(np.abs(ls - a), z)))

def E(z, a):
    return float(sp.ive(-a, z) - sp.ive(a, z))

A_LIST = [0.05, 0.2, 1/3, 0.45, 0.49, 0.499]
Z = np.concatenate([np.logspace(-8, -1, 30), np.linspace(0.11, 60, 200)])

# N1
worst = max(S(z, a) for a in A_LIST for z in Z)
check('N1 S(z) <= 1 on grid (diamagnetic)', worst <= 1 + 1e-12, 'max %.12f' % worst)
tooth = max(S(z, a) + E(z, a) for a in [0.2] for z in [1e-6, 1e-4])
check('N1-tooth S + E_a > 1 near the axis (critical term needs its own bound)', tooth > 1, 'value %.3f' % tooth)

# N2
for a in A_LIST:
    bound = 2 ** a / sp.gamma(1 - a)
    sup = max(z ** a * E(z, a) for z in Z)
    check('N2 a=%.3f sup z^a E_a = %.6f <= 2^a/Gamma(1-a) = %.6f' % (a, sup, bound), sup <= bound * (1 + 1e-9))
ag = np.linspace(0, 0.5, 50001)
cE = float(np.max(2 ** ag / sp.gamma(1 - ag)))
check('N2 c_E := max_[0,1/2] 2^a/Gamma(1-a) = %.6f (at a=%.4f) <= 1.005' % (cE, ag[np.argmax(2 ** ag / sp.gamma(1 - ag))]),
      cE <= 1.005)
check('N2-tooth 2^a/Gamma(1-a) <= 1 is false (the constant is not 1)', cE > 1)
a = 0.3
vals = [z ** (a / 2) * E(z, a) for z in [1e-4, 1e-8, 1e-12]]
check('N2-tooth z^{a/2} E_a grows as z -> 0 (exponent a is sharp)', vals[2] > 10 * vals[0], '%s' % ['%.3g' % v for v in vals])

# N3, N4
def F(z, a):
    return 2 * (S(z, a) - 1) + E(z, a)

def mom(a, k, absval):
    f = (lambda z: abs(F(z, a))) if absval else (lambda z: F(z, a))
    # int |u|^k rho d^2u at t = 1/2 (rescaled s = 1/2 for 4 pi t normalisation): d^2u = 2 pi t dz, |u|^k = (2tz)^{k/2}
    g = lambda z: 0.5 * f(z) * z ** (k / 2)
    pts = [0, 1e-6, 1e-3, 0.1, 1, 5, 15, 40]
    tot = 0.0
    for lo, hi in zip(pts[:-1], pts[1:]):
        tot += integrate.quad(g, lo, hi, limit=400, epsabs=1e-12, epsrel=1e-10)[0]
    return tot

for a in [0.05, 0.2, 1/3, 0.45]:
    m0 = mom(a, 0, False)
    check('N3 a=%.4f relative trace per block = %.10f vs a^2 = %.10f' % (a, m0, a * a), abs(m0 - a * a) < 1e-7)
rows = []
for a in [0.3, 0.45, 0.49, 0.499]:
    rows.append([mom(a, k, True) for k in (0, 1, 2)])
    print('    a=%.3f  abs moments k=0,1,2: %.6f %.6f %.6f' % ((a,) + tuple(rows[-1])))
rows = np.array(rows)
check('N4 abs moments k=0,1,2 <= 1/4, 1/10, 1/20 for a <= 0.499 and nearly constant between a=0.49 and 0.499',
      np.all(rows[:, 0] <= 0.25) and np.all(rows[:, 1] <= 0.1) and np.all(rows[:, 2] <= 0.05)
      and np.all(rows[3] / rows[2] < 1.05), 'ratio(0.499/0.49) %s' % np.round(rows[3] / rows[2], 4))
check('N4 relative density is nonnegative: abs moment k=0 equals a^2', all(abs(r[0] - a * a) < 1e-7 for r, a in
      zip(rows, [0.3, 0.45, 0.49, 0.499])))
for a in [0.3, 0.45, 0.49, 0.499]:
    m = sp.gamma(0.5 - a) / 2        # int_0^inf r^{-2a-1} e^{-r^2} r dr
    print('    a=%.3f  int r^{-2a-1} e^{-r^2} r dr = %.4f ; times (1-2a) = %.4f' % (a, m, m * (1 - 2 * a)))
m499 = sp.gamma(0.5 - 0.499) / 2
check('N4-tooth one-derivative O(1)-coefficient moment blows up like 1/(1-2a)',
      m499 > 400 and abs(m499 * (1 - 2 * 0.499) - 1) < 0.01, 'a=0.499: %.1f' % m499)

print('ALL PASS' if ok else 'SOME FAIL')
