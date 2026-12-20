"""Item 242 round 1 - consolidated verification pack.

Entry point for the gatekeeper.  Every claim of proposal-r1.md that is
numerically supported is checked here, with a positive control that must fire
for each claim (an injected wrong value / wrong formula / wrong reference).

Claims checked
  V1  closed form for tr M on the n=1 per-ray dilation family (sigma=0,
      tau=(1+d,1-d));  T = 1-d^2,
        tr M(mu) = cos^2(mu pi)(T+1/T) - 2(1+d^2) sin^2(mu pi)/T.
  V2  the certified roots are exactly {m +- delta}, m in Z, with
        sin(pi delta) = d^2 / sqrt(4+d^4).
  V3  C_ray(d) = B_2(delta)/2 - 1/12 = delta^2/2 - delta/2,  B_2(a)=a^2-a+1/6.
  V4  uniform reduction: C(n,0) = (1/12)(1/n-n), C(n,a) = B_2(a)/(2n)-n/12,
      plane identity sum_m e^{-x} I_{|m|}(x) = 1.
  V5  n=2 sector structure: M = Q^2, tr M = 2 <=> tr Q = +-2, and the two
      sectors are rigidly shifted lattices with
        sin^2(mu pi) = d^4/(4+d^4)            (integer sector)
        cos^2(mu pi) = 4 d^2/(4+d^4)          (half-integer sector).
  V6  C_ray for n=2 is finite and X-independent, and tends to (1/12)(1/n-n).
  V7  the item-241 zero-channel criterion: a certified root exists below the
      first nonzero lattice point exactly when tr M(0) - 2 > 0 in the families
      tested.
  V8  apex form-domain selection: for 0 < mu < 1 only the branch
      u = r^{1/2+mu} has finite Dirichlet energy on (0,1); the branch
      u = r^{1/2-mu} does not.

Conventions are the frozen ones of proposals/241-b-per-ray-area-response/
verify241_r1.py: ell = pi, P(mu) = [[cos(mu ell), sin(mu ell)/mu],
[-mu^2 sin(mu ell)/mu, cos(mu ell)]], J(tau,sigma) = [[tau,0],[sigma/tau,1/tau]],
M(mu) = (P J_{n-1}) ... (P J_0), sector condition tr M = 2, and
C_bessel = (1/2) int_0^X [ sum_k e^{-x} I_{nu_k}(x) - n ] dx.

Run:  python -I verify242_r1.py
Exit 0 iff every check passes and every positive control fires.
"""
import numpy as np
from scipy.special import ive
from scipy.optimize import brentq
from scipy.integrate import quad

np.seterr(all='ignore')
ELL = np.pi
RESULTS, CONTROLS = [], []


def check(name, ok, detail=''):
    RESULTS.append((name, bool(ok), detail))
    print(f'CHECK   {name:58s} {"ok" if ok else "FAIL"}  {detail}')


def control(name, fired, detail=''):
    CONTROLS.append((name, bool(fired), detail))
    print(f'CONTROL {name:58s} {"fired" if fired else "NOT FIRED (vacuous!)"}  {detail}')


def Pm(mu, ell=ELL):
    mu = float(mu)
    c = np.cos(mu * ell)
    s = ell if abs(mu) < 1e-14 else np.sin(mu * ell) / mu
    return np.array([[c, s], [-mu * mu * s, c]])


def Jm(tau, sigma):
    return np.array([[tau, 0.0], [sigma / tau, 1.0 / tau]])


def M_of(mu, taus, sigmas, ell=ELL):
    M = np.eye(2)
    for j in range(len(taus)):
        M = Pm(mu, ell) @ Jm(taus[j], sigmas[j]) @ M
    return M


def trM(mu, taus, sigmas, ell=ELL):
    return float(np.real(np.trace(M_of(mu, taus, sigmas, ell))))


def trM_closed(mu, d, ell=ELL):
    T = 1.0 - d * d
    return (np.cos(mu * ell) ** 2 * (T + 1.0 / T)
            - 2.0 * (1.0 + d * d) * np.sin(mu * ell) ** 2 / T)


def trM_batch(mu, taus, sigmas, ell=ELL):
    mu = np.asarray(mu, dtype=float)
    c = np.cos(mu * ell)
    s = np.where(np.abs(mu) < 1e-13, ell, np.sin(mu * ell) / np.where(mu == 0, 1.0, mu))
    P = np.empty((mu.shape[0], 2, 2))
    P[:, 0, 0] = c
    P[:, 0, 1] = s
    P[:, 1, 0] = -mu * mu * s
    P[:, 1, 1] = c
    M = np.broadcast_to(np.eye(2), (mu.shape[0], 2, 2)).copy()
    for j in range(len(taus)):
        M = np.matmul(P, np.matmul(Jm(taus[j], sigmas[j]), M))
    return M[:, 0, 0].real + M[:, 1, 1].real


def scan_roots(taus, sigmas, R, spacing, ell=ELL):
    grid = np.arange(-R, R + spacing, spacing)
    vals = trM_batch(grid, taus, sigmas, ell) - 2.0
    idx = np.where(np.sign(vals[:-1]) * np.sign(vals[1:]) < 0)[0]
    out = [brentq(lambda x: trM(x, taus, sigmas, ell) - 2.0, grid[i], grid[i + 1],
                  xtol=1e-13, rtol=8.9e-16) for i in idx]
    return np.array(sorted(out))


def C_bessel(nus, n, X, chunk=48):
    nus = np.sort(np.asarray(nus, dtype=float))

    def f(x):
        lo, hi, acc = 0, len(nus), 0.0
        while lo < hi:
            m = min(chunk, hi - lo)
            acc += float(np.sum(ive(nus[lo:lo + m], x)))
            lo += m
        return 0.5 * (acc - n)
    pts = [p for p in (0.1, 0.25, 0.5, 1, 2, 4, 8, 16, 32, 64, 128, 256, 512) if p < X]
    edges = [0.0] + pts + [X]
    return float(sum(quad(f, lo, hi, limit=800)[0] for lo, hi in zip(edges[:-1], edges[1:])))


def B2(a):
    return a * a - a + 1.0 / 6.0


def delta_plus(d):
    return np.arcsin(d * d / np.sqrt(4.0 + d ** 4)) / np.pi


def eta_sector(d):
    return np.arccos((2.0 - d * d) / np.sqrt(4.0 + d ** 4)) / np.pi


RNG = np.random.default_rng(2421219)

print('=' * 86)
print('V1  closed form for tr M, n=1, sigma=0, tau=(1+d,1-d)')
print('=' * 86)
worst = 0.0
for _ in range(60):
    d = float(RNG.uniform(0.02, 0.9))
    mu = float(RNG.uniform(0.01, 8.0))
    worst = max(worst, abs(trM(mu, [1 + d, 1 - d], [0.0, 0.0]) - trM_closed(mu, d)))
check('V1 closed form == matrix product, 60 seeded draws', worst < 1e-12, f'max {worst:.2e}')
d0 = 0.4
bad = max(abs(trM(mu, [1 + d0, 1 - d0], [0.0, 0.0]) - trM_closed(mu, 0.0))
          for mu in [0.37, 1.13, 2.71, 4.02])
control('V1-ctrl the d=0 coefficient form must fail for d>0', bad > 1e-3, f'max {bad:.3e}')

print()
print('=' * 86)
print('V2  root set = {m +- delta},  sin(pi delta) = d^2/sqrt(4+d^4)')
print('=' * 86)
worst = 0.0
ok = True
for d in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8]:
    p = np.sort(scan_roots([1 + d, 1 - d], [0.0, 0.0], 30.0, 0.0002))
    p = p[p > 1e-9]
    dp = delta_plus(d)
    pred = np.sort(np.concatenate([np.arange(0, 60) + dp, np.arange(1, 60) - dp]))
    pred = pred[(pred < 30.0) & (pred > 1e-12)]
    if len(pred) != len(p):
        ok = False
        print(f'    d={d}: count {len(p)} vs {len(pred)}')
        break
    worst = max(worst, np.abs(p - pred).max())
check('V2 certified root set == {m +- delta}, 8 values of d, R=30', ok and worst < 1e-9,
      f'max {worst:.2e}')
dp0 = delta_plus(0.3)
ctrl = np.sort(np.concatenate([np.arange(0, 60) + dp0 + 0.004, np.arange(1, 60) - dp0 - 0.004]))
ctrl = np.sort(ctrl[(ctrl < 30.0) & (ctrl > 1e-12)])
p3 = np.sort(scan_roots([1.3, 0.7], [0.0, 0.0], 30.0, 0.0002))
p3 = p3[p3 > 1e-9]
control('V2-ctrl a delta shifted by 0.004 must fail to match', np.abs(p3 - ctrl).max() > 1e-6,
        f'{np.abs(p3-ctrl).max():.3e}')
control('V2-ctrl the unshifted lattice must fail to match', abs(p3[0] - 1.0) > 1e-6,
        f'min root {p3[0]:.6f}')

print()
print('=' * 86)
print('V3  C_ray(d) = B_2(delta)/2 - 1/12')
print('=' * 86)
worst = 0.0
ok = True
for d in [0.6, 0.5, 0.4, 0.3, 0.2, 0.1, 0.05]:
    p = np.sort(scan_roots([1 + d, 1 - d], [0.0, 0.0], 2.2 * 300.0 + 30.0, 0.0005))
    p = p[p > 1e-9]
    dp = delta_plus(d)
    Cs = C_bessel(p, 1.0, 300.0)
    Cp = B2(dp) / 2.0 - 1.0 / 12.0
    worst = max(worst, abs(Cs - Cp))
    ok &= abs(Cs - Cp) < 1e-9
    print(f'    d={d:.3f}  C_scan={Cs: .12f}  B2/2-1/12={Cp: .12f}  diff={Cs-Cp:.2e}')
check('V3 C_ray = B_2(delta)/2 - 1/12, 7 values of d', ok, f'max {worst:.2e}')
_p3 = np.sort(scan_roots([1.3, 0.7], [0.0, 0.0], 2.2 * 300 + 30, 0.0005))
_p3 = _p3[_p3 > 1e-9]
Cs3 = C_bessel(_p3, 1.0, 300.0)
control('V3-ctrl adding 0.01 must fail', abs(Cs3 - (B2(delta_plus(0.3)) / 2 - 1 / 12 + 0.01)) > 1e-2,
        f'{abs(Cs3-(B2(delta_plus(0.3))/2-1/12+0.01)):.3e}')
control('V3-ctrl the uniform value 0 must fail for d>0', abs(Cs3) > 1e-4, f'|C| = {abs(Cs3):.3e}')

print()
print('=' * 86)
print('V4  uniform reduction and the item-241 targets')
print('=' * 86)
ms = np.arange(-400, 401)
ok = all(abs(np.sum(ive(np.abs(ms).astype(float), x)) - 1.0) < 1e-12
         for x in [0.5, 5.0, 50.0, 200.0])
check('V4 plane identity sum_m e^{-x}I_{|m|}(x) = 1', ok)
ok = True
for n in [1.0, 2.0, 3.0]:
    C = C_bessel(np.abs(ms).astype(float) / n, n, 200.0)
    pred = (1.0 / 12.0) * (1.0 / n - n)
    ok &= abs(C - pred) < 1e-9
check('V4 C(n,0) = (1/12)(1/n-n), n=1,2,3', ok)
ok = all(abs(C_bessel(np.abs(ms + a).astype(float) / n, n, 200.0)
             - (B2(a) / (2 * n) - n / 12.0)) < 1e-9
         for (n, a) in [(1.0, 0.3), (2.0, 0.3), (3.0, 0.2)])
check('V4 C(n,a) = B_2(a)/(2n) - n/12 at three (n,a)', ok)
control('V4-ctrl a shifted reference must break C(1,0)=0',
        abs(C_bessel(np.abs(ms).astype(float) + 0.01, 1.0, 200.0)) > 1e-3, 'shifted reference')

print()
print('=' * 86)
print('V5  n=2 sector structure')
print('=' * 86)
d = 0.2
taus2 = [1 + d, 1 - d, 1 + d, 1 - d]
pos = np.sort(scan_roots(taus2, [0.0] * 4, 30.0, 0.0002))
pos = pos[pos > 1e-9]
dp, et = delta_plus(d), eta_sector(d)
pred = np.sort(np.concatenate([np.arange(0, 60) + dp, np.arange(1, 60) - dp,
                               np.arange(0, 60) + 0.5 + et, np.arange(0, 60) + 0.5 - et]))
pred = np.sort(pred[(pred < 30.0) & (pred > 1e-12)])
check('V5 root set = two shifted lattices (integers+-dp, halves+-et)',
      len(pred) == len(pos) and np.abs(pos - pred).max() < 1e-9,
      f'max {np.abs(pos-pred).max():.2e} (n={len(pos)})')
worst = 0.0
for dd in [0.05, 0.1, 0.2, 0.3, 0.4, 0.5]:
    t2 = [1 + dd, 1 - dd, 1 + dd, 1 - dd]

    def f(x, t2=t2):
        return trM(x, t2, [0.0] * 4) - 2.0
    for lo, hi, want in [(0.0, 0.15, delta_plus(dd)), (0.3, 0.7, eta_sector(dd))]:
        g = np.arange(lo, hi, 1e-5)
        v = np.array([f(x) for x in g])
        ks = np.where(np.sign(v[:-1]) * np.sign(v[1:]) < 0)[0]
        rs = np.array([brentq(f, g[k], g[k + 1], xtol=1e-14) for k in ks])
        if lo == 0.0:
            worst = max(worst, abs(rs[0] - want))
        else:
            worst = max(worst, abs(rs.min() - (0.5 - want)), abs(rs.max() - (0.5 + want)))
check('V5 both sector shifts in closed form, 6 values of d', worst < 1e-11, f'max {worst:.2e}')
control('V5-ctrl the n=1 shift must not give the half-integer sector shift',
        abs(delta_plus(0.3) - eta_sector(0.3)) > 1e-3,
        f'|diff| = {abs(delta_plus(0.3)-eta_sector(0.3)):.4f}')

print()
print('=' * 86)
print('V6  n=2: C_ray finite, X-independent, reduces to the uniform value')
print('=' * 86)
tgt = (1.0 / 12.0) * (0.5 - 2.0)
for d in [0.2, 0.1]:
    row = []
    for X in [100.0, 300.0, 600.0]:
        p = np.sort(scan_roots(taus2 if d == 0.2 else [1 + d, 1 - d, 1 + d, 1 - d],
                               [0.0] * 4, 2.2 * X + 30.0, 0.0005))
        row.append(C_bessel(p[p > 1e-9], 2.0, X))
    check(f'V6 X-independence at d={d}', abs(row[-1] - row[0]) < 1e-7,
          f'C(100)={row[0]:.9f} C(600)={row[-1]:.9f} diff {abs(row[-1]-row[0]):.2e}')
dev = []
for d in [0.2, 0.1, 0.05]:
    p = np.sort(scan_roots([1 + d, 1 - d, 1 + d, 1 - d], [0.0] * 4, 2.2 * 300 + 30, 0.0005))
    dev.append(C_bessel(p[p > 1e-9], 2.0, 300.0) - tgt)
ratios = [dev[0] / dev[1], dev[1] / dev[2]]
check('V6 deviation scales as d^2 with C -> (1/12)(1/n-n) as d->0',
      all(r > 3.5 for r in ratios) and dev[2] < 0,
      f'ratios {ratios[0]:.2f},{ratios[1]:.2f}; dev(0.05)={dev[2]:.3e}')
control('V6-ctrl the uniform value must not equal C_ray at d>0', abs(dev[0]) > 1e-4,
        f'|dev(0.2)| = {abs(dev[0]):.3e}')

print()
print('=' * 86)
print('V7  zero-channel criterion: root below the first lattice point <=> tr M(0) > 2')
print('=' * 86)
fams = [('n=1 dilation d=0.3', 1, [1.3, 0.7], [0.0, 0.0]),
        ('n=1 dilation d=0.1', 1, [1.1, 0.9], [0.0, 0.0]),
        ('n=2 dilation d=0.2', 2, [1.2, 0.8, 1.2, 0.8], [0.0] * 4),
        ('n=1 item241-C9', 1, [1.05, 0.95], [0.0, 0.2]),
        ('n=2 generic G1', 2, [1.05, 0.95, 1.1, 0.9], [0.05, -0.03, 0.02, -0.04]),
        ('n=1 generic', 1, [1.1, 0.9], [0.1, -0.1]),
        ('n=3 generic', 3, [1.1, 0.9, 1.05, 0.95, 1.08, 0.92], [0.03, -0.02, 0.04, -0.05, 0.01, 0.0])]
ok = True
for (nm, n, tt, ss) in fams:
    h0 = trM(0.0, tt, ss) - 2.0
    p = np.sort(scan_roots(tt, ss, 3.0, 0.00005))
    p = p[p > 1e-9]
    cell = 1.0 / (2.0 * n)
    split = len(p) > 0 and p[0] < cell
    pred = h0 > 0
    ok &= (split == pred)
    print(f'    {nm:22s} trM(0)-2 = {h0:+.6f}   mu_1 = {p[0] if len(p) else float("nan"):.6f}'
          f'   zero-cell half-width {cell:.4f}  split={split}  predicted={pred}')
check('V7 criterion holds on all 7 families', ok)
inv = True
for (_, n, tt, ss) in fams:
    q = np.sort(scan_roots(tt, ss, 3.0, 0.00005))
    q = q[q > 1e-9]
    sp = len(q) > 0 and q[0] < 1.0 / (2.0 * n)
    inv &= (sp == (trM(0.0, tt, ss) - 2.0 < 0))
control('V7-ctrl the inverted criterion must fail on at least one family', not inv,
        'inverted criterion')

print()
print('=' * 86)
print('V8  apex form-domain selection on (0,1)')
print('=' * 86)
for mu in [0.2, 0.4, 0.6, 0.8, 0.99]:
    r = np.linspace(1e-8, 1.0, 400001)
    out = {}
    for sgn, tag in [(+1, 'regular r^{1/2+mu}'), (-1, 'singular r^{1/2-mu}')]:
        u = r ** (0.5 + sgn * mu)
        du = (0.5 + sgn * mu) * r ** (-0.5 + sgn * mu)
        out[tag] = float(np.trapezoid(du ** 2, r))
        print(f'    mu={mu:.2f}  {tag:20s} energy(0,1] = {out[tag]:.6e}')
    check(f'V8 mu={mu:.2f} regular branch has finite energy',
          out['regular r^{1/2+mu}'] < 1e3, f"{out['regular r^{1/2+mu}']:.3e}")
    check(f'V8 mu={mu:.2f} singular branch has infinite energy',
          out['singular r^{1/2-mu}'] > 1e3, f"{out['singular r^{1/2-mu}']:.3e}")
r = np.linspace(1e-8, 1.0, 400001)
ulog = r ** 0.5 * np.log(r)
dulg = 0.5 * r ** -0.5 * np.log(r) + r ** -0.5
elog = float(np.trapezoid(dulg ** 2, r))
check('V8 mu=0: the log branch is excluded too', elog > 1e3, f'{elog:.3e}')
ub = r ** -0.4
dub = -0.4 * r ** -1.4
eb = float(np.trapezoid(dub ** 2, r))
control('V8-ctrl the energy test must flag a known-divergent branch', eb > 1e3,
        f'u=r^-0.4 energy = {eb:.3e}')

print()
npass = sum(1 for _, o, _ in RESULTS if o)
nfire = sum(1 for _, f, _ in CONTROLS if f)
print(f'{npass}/{len(RESULTS)} checks passed;  {nfire}/{len(CONTROLS)} positive controls fired')
if npass == len(RESULTS) and nfire == len(CONTROLS):
    print('ALL CHECKS PASSED / ALL CONTROLS FIRED')
else:
    print('FAILURE')
    raise SystemExit(1)