"""Item 243 r1 -- numerical verification of every claim in payload_243_r1_canonical.tex.

W1  tr M(0) = T + T^{-1} on random sigma=0 data, n = 1..8.            (payload eq. 1)
W2  n=1 closed form, strict decrease on [0,1/2], unique root,
    mu_1 in (0,1/2) iff T != 1, and the two closed-form root relations. (payload eqs. 2-3)
W3  uniform sigma=0 family: cos(pi mu_1) = 1/cosh(eta) independent of n,
    T = e^{2n eta} != 1 for eta != 0, and the exact zero-cell threshold
    cosh(eta) cos(pi/(2n)) < 1, with a two-sided test at the boundary.   (payload eq. 4)
W4  the recorded scalar datum tau=1, sigma=0: tr M(0)=2, M(0) a non-trivial
    shear with off-diagonal 2 pi n, and NO positive certified root below 1/n.
W5  the recorded connection-sector datum tau_j = lambda (constant per component),
    sigma_j = 0, lambda = +-1: T = lambda^{2n} = 1, so tr M(0)=2 and M(0) is a shear.
W6  TEETH: random sigma != 0 data must break W1.
W7  TEETH: the n>=2 counterexample interval must be non-empty (a control that the
    threshold is not vacuous).

Run: python -I verify243_r1.py
"""
import numpy as np

np.seterr(all='ignore')
ELL = np.pi
PASS, FAIL = [], []


def check(name, cond, detail=''):
    (PASS if cond else FAIL).append(name)
    print(('  PASS  ' if cond else '  FAIL  ') + name + (('   ' + detail) if detail else ''))


def trM_batch(mu, taus, sigmas, ell=ELL):
    mu = np.asarray(mu, dtype=float)
    c = np.cos(mu * ell)
    s = np.where(np.abs(mu) < 1e-13, ell, np.sin(mu * ell) / np.where(mu == 0, 1.0, mu))
    M = np.broadcast_to(np.eye(2), (mu.shape[0], 2, 2)).copy()
    for j in range(len(taus)):
        a, sg = taus[j], sigmas[j]
        J = np.array([[a, 0.0], [sg / a, 1.0 / a]])
        P = np.empty((mu.shape[0], 2, 2))
        P[:, 0, 0] = c
        P[:, 0, 1] = s
        P[:, 1, 0] = -mu * mu * s
        P[:, 1, 1] = c
        M = np.matmul(P, np.matmul(J, M))
    return M


def tr1(mu, taus, sig):
    M = trM_batch(np.array([float(mu)]), taus, sig)[0]
    return float(np.real(M[0, 0]) + np.real(M[1, 1]))


def trM0(taus, sig):
    return tr1(0.0, taus, sig)


def M0(taus, sig):
    return trM_batch(np.array([0.0]), taus, sig)[0]


def refine(taus, sig, a, b):
    fa = tr1(a, taus, sig) - 2.0
    for _ in range(200):
        m = 0.5 * (a + b)
        fm = tr1(m, taus, sig) - 2.0
        if fa * fm <= 0:
            b = m
        else:
            a, fa = m, fm
        if b - a < 1e-15:
            break
    return 0.5 * (a + b)


def scan_roots(taus, sig, R, spacing):
    grid = np.arange(-R, R + spacing, spacing)
    V = trM_batch(grid, taus, sig)
    vals = V[:, 0, 0].real + V[:, 1, 1].real - 2.0
    idx = np.where(np.sign(vals[:-1]) * np.sign(vals[1:]) < 0)[0]
    return np.array(sorted(refine(taus, sig, grid[i], grid[i + 1]) for i in idx))


print('=' * 78)
print('W1  tr M(0) = T + T^{-1} on random sigma=0 data')
print('=' * 78)
rng = np.random.default_rng(20261220)
worst = 0.0
for n in (1, 2, 3, 4, 6, 8):
    for _ in range(4):
        taus = list(np.exp(rng.uniform(-1.5, 1.5, size=2 * n)))
        sig = [0.0] * (2 * n)
        m = M0(taus, sig)
        T = float(np.prod(taus))
        worst = max(worst, abs(float(np.trace(m)) - (T + 1.0 / T)))
check('W1: |tr M(0) - (T + T^-1)| < 1e-11 on 24 random sigma=0 data sets, n=1..8',
      worst < 1e-11, f'worst {worst:.3e}')
tri = 0.0
for n in (1, 2, 3, 4, 6, 8):
    for _ in range(4):
        taus = list(np.exp(rng.uniform(-1.5, 1.5, size=2 * n)))
        tri = max(tri, abs(float(M0(taus, [0.0] * (2 * n))[1, 0])))
check('W1b: M(0)[1,0] = 0 (upper triangular) on the same data', tri < 1e-12, f'worst {tri:.3e}')

print()
print('=' * 78)
print('W2  n=1 closed form, monotonicity, unique root, cell membership')
print('=' * 78)
worst_tr, worst_c, worst_s, mono_ok, uniq_ok, cell_ok = 0.0, 0.0, 0.0, True, True, True
for (a, b) in [(1.0, 1.0), (1.2, 0.8), (1.4, 0.6), (2.0, 0.5), (3.0, 0.3),
               (1.0, 2.5), (0.7, 2.2), (1.05, 0.95), (5.0, 5.0), (10.0, 0.1),
               (0.31, 3.7), (2.9, 0.11)]:
    taus, sig = [a, b], [0.0, 0.0]
    T = a * b
    A, B = T + 1.0 / T, a / b + b / a
    grid = np.linspace(0.0, 0.5, 401)
    V = trM_batch(grid, taus, sig)
    f = (V[:, 0, 0].real + V[:, 1, 1].real) - 2.0
    closed = A * np.cos(np.pi * grid) ** 2 - B * np.sin(np.pi * grid) ** 2 - 2.0
    worst_tr = max(worst_tr, float(np.abs(f - closed).max()))
    mono_ok = mono_ok and bool(np.all(np.diff(f) < 0))
    p = scan_roots(taus, sig, 3.0, 1e-5)
    pos = np.sort(p[p > 1e-12])
    inhalf = pos[(pos > 0) & (pos < 0.5)]
    uniq_ok = uniq_ok and (len(inhalf) == (1 if T != 1.0 else 0))
    if T != 1.0 and len(inhalf):
        mu1 = inhalf[0]
        c = (a + b) / np.sqrt((a * a + 1) * (b * b + 1))
        worst_c = max(worst_c, abs(np.cos(np.pi * mu1) - c))
        worst_s = max(worst_s, abs(np.sin(np.pi * mu1) ** 2 - (T - 1) ** 2 / ((a * a + 1) * (b * b + 1))))
        cell_ok = cell_ok and (mu1 < 0.5)
check('W2a: closed form matches the trace on [0,1/2]', worst_tr < 1e-12, f'worst {worst_tr:.3e}')
check('W2b: the trace decreases strictly on [0,1/2] on all 12 data sets', mono_ok)
check('W2c: exactly one certified root in (0,1/2), and none when T=1', uniq_ok)
check('W2d: cos(pi mu_1) = (t0+t1)/sqrt((t0^2+1)(t1^2+1))', worst_c < 1e-11, f'worst {worst_c:.3e}')
check('W2e: sin^2(pi mu_1) = (T-1)^2/((t0^2+1)(t1^2+1))', worst_s < 1e-11, f'worst {worst_s:.3e}')
check('W2f: mu_1 in (0,1/2) exactly when T != 1', cell_ok)

print()
print('=' * 78)
print('W3  uniform sigma=0 family: root formula and the exact zero-cell threshold')
print('=' * 78)
worst_mu, worst_thr = 0.0, 0
for n in (1, 2, 3, 4, 6, 8):
    for eta in (0.05, 0.2, 0.5, 0.8813, 0.8814, 0.9, 1.5, 3.0):
        tau = float(np.exp(eta))
        taus, sig = [tau] * (2 * n), [0.0] * (2 * n)
        p = scan_roots(taus, sig, 3.0 / n + 0.5, 1e-5)
        pos = np.sort(p[p > 1e-12])
        mu1 = pos[0] if len(pos) else float('nan')
        worst_mu = max(worst_mu, abs(mu1 - np.arccos(1.0 / np.cosh(eta)) / np.pi))
        pred_occ = bool(np.cosh(eta) * np.cos(np.pi / (2 * n)) < 1.0)
        got_occ = bool(mu1 < 1.0 / (2 * n))
        if pred_occ != got_occ:
            worst_thr += 1
check('W3a: cos(pi mu_1) = 1/cosh(eta), independent of n (48 data sets)',
      worst_mu < 1e-9, f'worst {worst_mu:.3e}')
check('W3b: zero cell occupied  <=>  cosh(eta) cos(pi/(2n)) < 1 (48 data sets)',
      worst_thr == 0, f'mismatches {worst_thr}')
print('       threshold eta* = arccosh(sec(pi/(2n))):')
for n in (1, 2, 3, 4, 8):
    lo, hi = 1e-9, 6.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if np.cosh(mid) * np.cos(np.pi / (2 * n)) < 1.0:
            lo = mid
        else:
            hi = mid
    if n == 1:
        print('         n=1: cos(pi/2)=0, so cosh(eta) cos(pi/2) = 0 < 1 for EVERY eta: '
              'no threshold (Theorem B: the cell is occupied for all T != 1)')
    else:
        print(f'         n={n}: eta* = {lo:.8f}  (tau* = {np.exp(lo):.8f});  '
              f'below: occupied, above: empty')
check('W3c: T = e^{2n eta} != 1 for every eta != 0 on the uniform family',
      all(abs(float(np.prod([np.exp(e)] * (2 * n))) - 1.0) > 0
          for n in (2, 3, 8) for e in (0.05, 0.5, 1.5)))

print()
print('=' * 78)
print('W7  TEETH: the n>=2 counterexample interval is non-empty')
print('=' * 78)
bad = 0
for n in (2, 3, 4, 8):
    eta = 1.2
    taus, sig = [float(np.exp(eta))] * (2 * n), [0.0] * (2 * n)
    t0 = float(np.trace(M0(taus, sig)))
    p = scan_roots(taus, sig, 2.0 / n + 0.5, 1e-5)
    pos = np.sort(p[p > 1e-12])
    mu1 = pos[0] if len(pos) else float('nan')
    empty = not (mu1 < 1.0 / (2 * n))
    print(f'       n={n}, eta=1.2: trM(0)={t0:.4f} > 2, mu_1={mu1:.6f}, '
          f'1/(2n)={1.0/(2*n):.4f}  cell empty: {empty}')
    bad += 0 if (t0 > 2 and empty) else 1
check('W7: for n=2,3,4,8 at eta=1.2, tr M(0)>2 with the zero cell EMPTY', bad == 0)

print()
print('=' * 78)
print('W4  the recorded scalar datum tau_j=1, sigma_j=0')
print('=' * 78)
ok4 = True
for n in (1, 2, 3, 4):
    taus, sig = [1.0] * (2 * n), [0.0] * (2 * n)
    m = M0(taus, sig)
    t0 = float(np.trace(m))
    p = scan_roots(taus, sig, 1.0 / n + 0.5, 1e-5)
    pos = np.sort(p[p > 1e-12])
    below = int(np.sum(pos < 1.0 / n - 1e-9))
    shear = (abs(m[0, 0] - 1) < 1e-12 and abs(m[1, 1] - 1) < 1e-12
             and abs(m[1, 0]) < 1e-12 and abs(m[0, 1] - 2 * np.pi * n) < 1e-9)
    print(f'       n={n}: trM(0)={t0:.12f}  M(0)=[[1,{m[0,1]:.6f}],[0,1]]  '
          f'positive roots below 1/n: {below}  shear: {shear}')
    ok4 = ok4 and abs(t0 - 2.0) < 1e-12 and below == 0 and shear
check('W4: tr M(0)=2, M(0) the non-trivial shear with off-diagonal 2 pi n, '
      'and no positive certified root below the first free lattice point', ok4)

print()
print('=' * 78)
print('W5  the recorded connection-sector datum tau_j=lambda, sigma_j=0, lambda=+-1')
print('=' * 78)
ok5 = True
for n in (1, 2, 3):
    for lam in (1.0, -1.0):
        taus, sig = [lam] * (2 * n), [0.0] * (2 * n)
        m = M0(taus, sig)
        t0 = float(np.trace(m))
        T = lam ** (2 * n)
        shear = (abs(m[0, 0] - 1) < 1e-12 and abs(m[1, 1] - 1) < 1e-12
                 and abs(m[1, 0]) < 1e-12 and abs(abs(m[0, 1]) - 2 * np.pi * n) < 1e-9)
        print(f'       n={n}, lambda={lam:+.0f}: T=lam^(2n)={T:+.0f}  trM(0)={t0:+.12f}  '
              f'M(0)[0,1]={m[0,1]:+.6f}  shear: {shear}')
        ok5 = ok5 and abs(T - 1.0) < 1e-12 and abs(t0 - 2.0) < 1e-12 and shear
check('W5: T = lambda^{2n} = 1 (2n even), so tr M(0)=2 and M(0) is a non-trivial shear '
      'on every eigencomponent', ok5)

print()
print('=' * 78)
print('W6  TEETH: random sigma != 0 data must break W1')
print('=' * 78)
worst = 0.0
for _ in range(24):
    n = int(rng.integers(1, 5))
    taus = list(np.exp(rng.uniform(-1.0, 1.0, size=2 * n)))
    sig = list(rng.uniform(-0.5, 0.5, size=2 * n))
    t0 = float(np.trace(M0(taus, sig)))
    T = float(np.prod(taus))
    worst = max(worst, abs(t0 - (T + 1.0 / T)))
check('W6: the identity FAILS on sigma != 0 data (positive control)', worst > 1e-6,
      f'worst deviation {worst:.3e}')

print()
print('=' * 78)
print(f'SUMMARY: {len(PASS)} PASS, {len(FAIL)} FAIL')
if FAIL:
    print('FAILED:', FAIL)