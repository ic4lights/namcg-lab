"""Item 242 r1 - exploration E: the twisted-lattice identity (decisive test).

Claim under test (E): for the per-ray dilation family n=1, sigma=0,
tau=(1+d, 1-d), the certified roots of tr M(mu)=2 are EXACTLY the twisted
uniform lattice {|m+delta| : m in Z}, with delta the certified near-zero root,
and hence

    C_ray(d) = C(1, delta) = B_2(delta)/2 - 1/12 = delta^2/2 - delta/2,

the uniformly twisted cone constant of item 038 (B_2(a)=a^2-a+1/6).

E1 closed form for tr M on this family, against the matrix product.
E2 delta from sin(pi delta) = d^2/sqrt(4+d^4), against the root scan.
E3 the root SET equals {|m+delta|} (not merely the first root).
E4 C_ray(d) against B_2(delta)/2 - 1/12 at full printed precision.
E5 the uniform reduction C(1,0)=0 and the item-241 targets.
Run: python -I explore242_e.py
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
    print(f'CHECK   {name:52s} {"ok" if ok else "FAIL"}  {detail}')


def control(name, fired, detail=''):
    CONTROLS.append((name, bool(fired), detail))
    print(f'CONTROL {name:52s} {"fired" if fired else "NOT FIRED (vacuous!)"}  {detail}')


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
    """n=1, sigma=0, tau=(1+d,1-d).  T=(1-d^2)."""
    T = 1.0 - d * d
    c = np.cos(mu * ell)
    s2 = np.sin(mu * ell) ** 2
    return c * c * (T + 1.0 / T) - 2.0 * (1.0 + d * d) * s2 / T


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
    out = []
    for i in idx:
        out.append(brentq(lambda x: trM(x, taus, sigmas, ell) - 2.0,
                          grid[i], grid[i + 1], xtol=1e-13, rtol=8.9e-16))
    return np.array(sorted(out))


def C_bessel(nus, n, X, chunk=48):
    nus = np.asarray(nus, dtype=float)
    order = np.argsort(nus)
    nus = nus[order]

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


print('=' * 78)
print('E1  closed form tr M for n=1, sigma=0, tau=(1+d,1-d)')
print('=' * 78)
RNG = np.random.default_rng(2421219)
worst = 0.0
for _ in range(60):
    d = float(RNG.uniform(0.02, 0.9))
    mu = float(RNG.uniform(0.01, 8.0))
    worst = max(worst, abs(trM(mu, [1 + d, 1 - d], [0.0, 0.0]) - trM_closed(mu, d)))
check('E1 trM closed form == matrix product (60 random)', worst < 1e-12,
      f'max|diff| = {worst:.2e}')
bad = 0.0
for _ in range(20):
    d = float(RNG.uniform(0.02, 0.9))
    mu = float(RNG.uniform(0.01, 8.0))
    worst2 = abs(trM(mu, [1 + d, 1 - d], [0.0, 0.0])
                 - (np.cos(mu * np.pi) ** 2 * (2.0) - 2.0 * (1 + d * d) * np.sin(mu * np.pi) ** 2))
    bad = max(bad, worst2)
control('E1-ctrl the uniform-coefficient version must NOT match', bad > 1e-3,
        f'max|diff| = {bad:.3e}')

print()
print('=' * 78)
print('E2  delta: sin(pi delta) = d^2/sqrt(4+d^4)   vs the root scan')
print('=' * 78)
print('     d       delta_scan        delta_closed      rel.diff      delta/(d^2/2pi)-1')
ok = True
for d in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8]:
    taus, sigmas = [1 + d, 1 - d], [0.0, 0.0]
    p = np.sort(scan_roots(taus, sigmas, 4.0, 0.00002))
    pos = p[p > 1e-9]
    ds = pos[0]
    dc = np.arcsin(d * d / np.sqrt(4.0 + d ** 4)) / np.pi
    rel = abs(ds - dc) / dc
    ok &= rel < 2e-9
    print(f'   {d:.2f}   {ds:.12f}   {dc:.12f}   {rel:.2e}   {ds/(d*d/(2*np.pi))-1:+.3e}')
check('E2 delta from the closed form (8 values, d up to 0.8)', ok)
dc_bad = np.arcsin(d * d / np.sqrt(4.0 + d ** 4)) / np.pi
control('E2-ctrl the naive delta=d^2/(2pi) must NOT match',
        abs(dc_bad - np.arcsin(0.7 * 0.7 / np.sqrt(4 + 0.7 ** 4)) / np.pi) > 1e-4,
        f'diff = {abs(0.7**2/(2*np.pi) - np.arcsin(0.49/np.sqrt(4+0.7**4))/np.pi):.3e}')

print()
print('=' * 78)
print('E3  the positive certified root SET equals {|m+delta| : m in Z}')
print('=' * 78)
ok = True
for d in [0.1, 0.2, 0.3, 0.4, 0.5]:
    taus, sigmas = [1 + d, 1 - d], [0.0, 0.0]
    p = np.sort(scan_roots(taus, sigmas, 30.0, 0.0002))
    pos = p[p > 1e-9]
    dc = np.arcsin(d * d / np.sqrt(4.0 + d ** 4)) / np.pi
    pred = np.concatenate([np.arange(0, 60) + dc, np.arange(1, 60) - dc])
    pred = np.sort(pred[pred < 30.0])
    pred = pred[pred > 1e-12]
    if len(pos) != len(pred):
        ok = False
        print(f'    d={d}: count mismatch {len(pos)} vs {len(pred)}')
        break
    err = np.abs(np.sort(pos) - pred).max()
    if err > 1e-9:
        ok = False
        print(f'    d={d}: set mismatch {err:.2e}')
        break
check('E3 root set == twisted lattice {|m+delta|} (5 values of d, R=30)', ok)
dc0 = np.arcsin(0.3 * 0.3 / np.sqrt(4 + 0.3 ** 4)) / np.pi
ps = np.sort(scan_roots([1.3, 0.7], [0.0, 0.0], 30.0, 0.0002))
ps = ps[ps > 1e-9]
unshifted = np.arange(1, 61, dtype=float)
control('E3-ctrl the UNSHIFTED lattice must not match the certified set',
        abs(ps[0] - unshifted[0]) > 1e-6,
        f'min certified root = {ps[0]:.6f} vs unshifted 1.000000')
wrong = np.concatenate([np.arange(0, 60) + dc0 + 0.004,
                        np.arange(1, 60) - dc0 - 0.004])
wrong = np.sort(wrong[wrong < 30.0])
wrong = wrong[wrong > 1e-12]
control('E3-ctrl a WRONG delta must not match the certified set',
        np.abs(ps - wrong).max() > 1e-6, f'delta shifted by 0.004')

print()
print('=' * 78)
print('E4  C_ray(d) == B_2(delta)/2 - 1/12   (full precision, adequate root range)')
print('=' * 78)
print('     d      delta           C_scan            B2(delta)/2-1/12    abs.diff')
ok = True
worst = 0.0
for d in [0.6, 0.5, 0.4, 0.3, 0.2, 0.1, 0.05]:
    taus, sigmas = [1 + d, 1 - d], [0.0, 0.0]
    X = 300.0
    R = 2.2 * X + 30.0
    p = np.sort(scan_roots(taus, sigmas, R, 0.0005))
    pos = p[p > 1e-9]
    dc = np.arcsin(d * d / np.sqrt(4.0 + d ** 4)) / np.pi
    Cs = C_bessel(pos, 1.0, X)
    Cp = B2(dc) / 2.0 - 1.0 / 12.0
    worst = max(worst, abs(Cs - Cp))
    ok &= abs(Cs - Cp) < 1e-9
    print(f'   {d:.3f}   {dc:.10f}   {Cs: .12f}   {Cp: .12f}   {abs(Cs-Cp):.2e}')
check('E4 C_ray(d) = B_2(delta)/2 - 1/12 (7 values of d)', ok, f'max|diff| = {worst:.2e}')
# teeth: a wrong constant
d = 0.3
taus, sigmas = [1 + d, 1 - d], [0.0, 0.0]
p = np.sort(scan_roots(taus, sigmas, 2.2 * 300 + 30, 0.0005))
pos = p[p > 1e-9]
dc = np.arcsin(d * d / np.sqrt(4.0 + d ** 4)) / np.pi
Cs = C_bessel(pos, 1.0, 300.0)
wrong = abs(Cs - (B2(dc) / 2.0 - 1.0 / 12.0 + 0.01))
control('E4-ctrl adding 0.01 to the constant must break the match', wrong > 1e-2,
        f'|C-wrong| = {wrong:.3e}')
# teeth: the uniform value must NOT be the answer for d>0
control('E4-ctrl the uniform value 0 must NOT match C_ray(d) for d>0',
        abs(Cs - 0.0) > 1e-4, f'|C_ray(0.3)-0| = {abs(Cs):.3e}')

print()
print('=' * 78)
print('E5  uniform reduction and the item-241 targets')
print('=' * 78)
ms = np.arange(-400, 401)
ok = all(abs(np.sum(ive(np.abs(ms).astype(float), x)) - 1.0) < 1e-12
         for x in [0.5, 5.0, 50.0, 200.0])
check('E5 plane identity sum_m ive(|m|,x)=1', ok)
ok = True
for n in [1.0, 2.0, 3.0]:
    nus = np.abs(ms).astype(float) / n
    C = C_bessel(nus, n, 200.0)
    pred = (1.0 / 12.0) * (1.0 / n - n)
    ok &= abs(C - pred) < 1e-9
    print(f'     n={n:.0f}: C={C: .12f} pred={pred: .12f} diff={C-pred:.2e}')
check('E5 C(n,0) = (1/12)(1/n-n) for n=1,2,3', ok)
ok = True
for (n, a) in [(1.0, 0.3), (2.0, 0.3), (3.0, 0.2)]:
    nus = np.abs(ms + a).astype(float) / n
    C = C_bessel(nus, n, 200.0)
    pred = B2(a) / (2 * n) - n / 12.0
    ok &= abs(C - pred) < 1e-9
check('E5 C(n,a) = B_2(a)/(2n) - n/12 at three (n,a)', ok)
ok = abs(C_bessel(np.abs(ms).astype(float), 1.0, 200.0)) < 1e-11
control('E5-ctrl shifting the reference must break C(1,0)=0',
        abs(C_bessel(np.abs(ms).astype(float) + 0.01, 1.0, 200.0)) > 1e-3,
        'shifted reference')

print()
npass = sum(1 for _, o, _ in RESULTS if o)
nfire = sum(1 for _, f, _ in CONTROLS if f)
print(f'{npass}/{len(RESULTS)} checks passed;  {nfire}/{len(CONTROLS)} positive controls fired')
if npass == len(RESULTS) and nfire == len(CONTROLS):
    print('ALL CHECKS PASSED / ALL CONTROLS FIRED')
else:
    print('FAILURE')
    raise SystemExit(1)