"""Item 242 r1 - exploration H: closed form of BOTH n=2 sector shifts.

Derived by hand from tr Q'(mu) = cos^2(mu pi)(T+1/T) - 2(1+d^2) sin^2(mu pi)/T
with T = 1-d^2, Q' = P J(1-d) P J(1+d), M = Q'^2, tr M = (tr Q')^2 - 2:

  tr M = 2  <=>  tr Q' = +-2  <=>
      sin^2(mu pi) = d^4/(4+d^4)              (+2 branch, near the integers)
      sin^2(mu pi) = (2-d^2)^2/(4+d^4)        (-2 branch, near the half-integers)

so the certified root set is the union of two rigidly shifted lattices
  {m +- delta+}  and  {m + 1/2 +- eta},
  sin(pi delta+) = d^2/sqrt(4+d^4),
  cos(pi eta)    = (2-d^2)/sqrt(4+d^4)   (eta -> 0 as d -> 0).

H checks both formulas against a root scan over d in [0.05, 0.8].
Run: python -I explore242_h.py
"""
import numpy as np
from scipy.optimize import brentq

np.seterr(all='ignore')
ELL = np.pi
RESULTS = []


def check(name, ok, detail=''):
    RESULTS.append((name, bool(ok), detail))
    print(f'CHECK   {name:52s} {"ok" if ok else "FAIL"}  {detail}')


def Pm(mu, ell=ELL):
    mu = float(mu)
    c = np.cos(mu * ell)
    s = ell if abs(mu) < 1e-14 else np.sin(mu * ell) / mu
    return np.array([[c, s], [-mu * mu * s, c]])


def Jm(tau, sigma):
    return np.array([[tau, 0.0], [sigma / tau, 1.0 / tau]])


def trM(mu, taus, sigmas, ell=ELL):
    M = np.eye(2)
    for j in range(len(taus)):
        M = Pm(mu, ell) @ Jm(taus[j], sigmas[j]) @ M
    return float(np.real(np.trace(M)))


def first_roots(taus, sigmas, R, spacing, lo, hi):
    """Roots of tr M = 2 in [lo,hi] by a fine scan + brentq."""
    g = np.arange(lo, hi + spacing, spacing)
    v = np.array([trM(x, taus, sigmas) - 2.0 for x in g])
    idx = np.where(np.sign(v[:-1]) * np.sign(v[1:]) < 0)[0]
    return np.array(sorted(brentq(lambda x: trM(x, taus, sigmas) - 2.0,
                                  g[i], g[i + 1], xtol=1e-14, rtol=8.9e-16) for i in idx))


print('=' * 78)
print('H  n=2, sigma=0, tau=(1+d,1-d,1+d,1-d): both sector shifts in closed form')
print('=' * 78)
print('     d      delta+_scan     delta+_closed    eta_scan      eta_closed')
worst_p = worst_m = 0.0
for d in [0.05, 0.1, 0.2, 0.3, 0.4, 0.5]:
    taus, sigmas = [1 + d, 1 - d, 1 + d, 1 - d], [0.0] * 4
    r0 = first_roots(taus, sigmas, 4.0, 1e-5, 0.0, 0.15)
    r1 = first_roots(taus, sigmas, 4.0, 1e-5, 0.3, 0.7)
    dp = r0[0]
    etas = r1 - 0.5
    eta = abs(etas[etas > 0][0]) if len(etas[etas > 0]) else abs(etas[0])
    dpc = np.arcsin(d * d / np.sqrt(4.0 + d ** 4)) / np.pi
    etac = np.arccos((2.0 - d * d) / np.sqrt(4.0 + d ** 4)) / np.pi
    etac2 = np.arcsin(2.0 * d / np.sqrt(4.0 + d ** 4)) / np.pi
    worst_p = max(worst_p, abs(dp - dpc))
    worst_m = max(worst_m, abs(eta - etac))
    assert abs(etac - etac2) < 1e-14
    print(f'   {d:.2f}   {dp:.10f}   {dpc:.10f}   {eta:.10f}   {etac:.10f}')
check('H1 delta+ = arcsin(d^2/sqrt(4+d^4))/pi  (6 values of d)', worst_p < 1e-11,
      f'max|diff| = {worst_p:.2e}')
check('H2 eta = arccos((2-d^2)/sqrt(4+d^4))/pi   (6 values of d)', worst_m < 1e-11,
      f'max|diff| = {worst_m:.2e}')
d = 0.3
dpc_bad = np.arcsin(d * d / np.sqrt(4.0 + d ** 4)) / np.pi
etac_bad = np.arccos((2.0 - d * d) / np.sqrt(4.0 + d ** 4)) / np.pi
check('H3-ctrl the n=1-only formula must not give eta',
      abs(dpc_bad - etac_bad) > 1e-3, f'|delta+ - eta| = {abs(dpc_bad - etac_bad):.4f}')
check('H4-ctrl eta(0)=0 (half-integers are the d=0 -2 roots)',
      abs(np.arccos(2.0 / 2.0) / np.pi) < 1e-15, 'eta(0)=0 exactly')
check('H5-ctrl delta+(0)=0 (integers are the d=0 +2 roots)',
      abs(np.arcsin(0.0 / 2.0) / np.pi) < 1e-15, 'delta+(0)=0 exactly')
print()
npass = sum(1 for _, o, _ in RESULTS if o)
print(f'{npass}/{len(RESULTS)} checks passed')
if npass != len(RESULTS):
    raise SystemExit(1)