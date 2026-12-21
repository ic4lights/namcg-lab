"""Item 243 r2 -- numerical verification of every claim in payload_243_r2_canonical.tex.

W1-W7   unchanged from verify243_r1.py, EXCEPT W4, whose evidence was
        VACUOUS and is replaced: at eta = 0 every certified root is
        TANGENTIAL (tr M - 2 touches zero without a sign change), so the
        sign-change scan returns the empty set and r1's "no positive root
        below 1/n" passed on an empty set.  W4 now verifies the analytic
        form and recovers the free lattice, and records the vacuity.
W8-W11  ADDED in r2 for review-r1 Finding 3 (S3: the eta = 0 exception and
        the eta != 0 biconditional against a root scan) and Finding 1
        (S1: the corrected coefficient identities and endpoint), with the
        S2 mixed-sign teeth (W10).
Teeth: W8c, W10a-W10f and W11c/W11d are positive controls that FAIL if
the corresponding r1 statement were true.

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
def _gvals(pts, taus, sig):
    V = trM_batch(np.asarray(pts, dtype=float).reshape(-1), taus, sig)
    return V[:, 0, 0].real + V[:, 1, 1].real - 2.0


ok4 = True
for n in (1, 2, 3, 4):
    taus, sig = [1.0] * (2 * n), [0.0] * (2 * n)
    m = M0(taus, sig)
    t0 = float(np.trace(m))
    # grid spacing 1/(1000 n) puts EVERY lattice point k/n exactly on a grid
    # point, and puts the nearest off-lattice grid point a full spacing away,
    # where |tr M - 2| = 4 pi^2 / 10^6 >> 1e-12: the certified set is then
    # resolved exactly, with no tolerance arbitrariness.
    sp4 = 1.0 / (1000 * n)
    nk = int(round((1.0 / n + 0.5) / sp4))
    grid = np.arange(nk + 1) * sp4
    gv = _gvals(grid, taus, sig)
    worst = float(np.max(np.abs(gv - (2.0 * np.cos(2 * n * np.pi * grid) - 2.0))))
    neg = float(np.max(gv))
    zero = grid[np.abs(gv) < 1e-12]
    off = grid[np.abs(gv) >= 1e-12]
    lat = np.arange(0, nk // 1000 + 1) / float(n)
    d1 = (float(np.max(np.min(np.abs(zero[:, None] - lat[None, :]), axis=1)))
          if len(zero) else 0.0)
    d2 = float(np.max(np.min(np.abs(lat[:, None] - grid[None, :]), axis=1)))
    d3 = (float(np.min(np.min(np.abs(off[:, None] - lat[None, :]), axis=1)))
          if len(off) else 0.0)
    naive = scan_roots(taus, sig, float(grid[-1]), 1e-5)
    cell = zero[(zero > 1e-12) & (zero < 1.0 / (2 * n) - 1e-12)]
    shear = (abs(m[0, 0] - 1) < 1e-12 and abs(m[1, 1] - 1) < 1e-12
             and abs(m[1, 0]) < 1e-12 and abs(m[0, 1] - 2 * np.pi * n) < 1e-9)
    print(f'       n={n}: trM(0)={t0:.12f}  M(0)=[[1,{m[0,1]:.6f}],[0,1]]  shear: {shear}')
    print(f'              analytic form 2cos(2n pi mu)-2: worst dev {worst:.2e}, max g '
          f'{neg:.2e};  {len(zero)} certified grid pts = {len(lat)} lattice pts, dev to '
          f'lattice {d1:.2e}, lattice covered to {d2:.2e}, nearest non-certified pt at '
          f'{d3:.2e};  in open cell: {len(cell)};  sign-change scan (r1 routine): '
          f'{len(naive)} roots {naive} (informational)')
    ok4 = (ok4 and abs(t0 - 2.0) < 1e-12 and shear and worst < 1e-11 and neg < 1e-12
           and d1 < 1e-12 and d2 < 1e-15 and d3 > 1e-5
           and len(cell) == 0 and len(zero) == len(lat))
check('W4: tr M(0)=2, M(0) the non-trivial shear with off-diagonal 2 pi n; at eta=0 '
      'tr M = 2cos(2n pi mu)-2 <= 0 with equality exactly on the free lattice k/n, so '
      'the certified set is EXACTLY that lattice and every one of its roots is '
      'TANGENTIAL - r1\'s sign-change scan could not see them, so its "no positive '
      'root below 1/n" evidence was vacuous; the open cell is EMPTY', ok4)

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
print('W8  the eta = 0 exception: certified set = free lattice, open cell EMPTY (Finding 3)')
print('=' * 78)
ok8, teeth8 = True, True
for n in (1, 2, 3, 4, 6, 8):
    taus, sig = [1.0] * (2 * n), [0.0] * (2 * n)
    sp8 = 1.0 / (1000 * n)
    nk = int(round((1.0 / n + 0.25) / sp8))
    grid = np.arange(nk + 1) * sp8
    gv = _gvals(grid, taus, sig)
    worst = float(np.max(np.abs(gv - (2.0 * np.cos(2 * n * np.pi * grid) - 2.0))))
    neg = float(np.max(gv))
    zero = grid[np.abs(gv) < 1e-12]
    off = grid[np.abs(gv) >= 1e-12]
    lat = np.arange(0, nk // 1000 + 1) / float(n)
    d1 = (float(np.max(np.min(np.abs(zero[:, None] - lat[None, :]), axis=1)))
          if len(zero) else 0.0)
    d3 = (float(np.min(np.min(np.abs(off[:, None] - lat[None, :]), axis=1)))
          if len(off) else 0.0)
    cell = zero[(zero > 1e-12) & (zero < 1.0 / (2 * n) - 1e-12)]
    naive_pred = bool(np.cosh(0.0) * np.cos(np.pi / (2 * n)) < 1.0)
    print(f'       n={n}: analytic dev {worst:.2e}, max g {neg:.2e};  {len(zero)} '
          f'certified grid pts = {len(lat)} lattice pts, dev {d1:.2e}, nearest '
          f'non-certified {d3:.2e};  in open cell (0,{1.0 / (2 * n):.5f}): {len(cell)};  '
          f'unqualified condition predicts occupied: {naive_pred}')
    ok8 = (ok8 and worst < 1e-11 and neg < 1e-12 and d1 < 1e-12 and d3 > 1e-5
           and len(cell) == 0 and len(zero) == len(lat))
    teeth8 = teeth8 and naive_pred
check('W8a: at eta = 0 the certified set is exactly the free lattice k/n on '
      '[0, 1/n + 1/4], n = 1..8 (tr M = 2cos(2n pi mu)-2 verified on a lattice-resolving '
      'grid, certified count equal to the lattice count)', ok8)
check('W8b: the open cell (0, 1/(2n)) is EMPTY at eta = 0 for every n = 1..8, and '
      'tr M <= 0 everywhere so no root is missed outside the grid resolution', ok8)
check('W8c: TEETH - the unqualified condition cosh(0) cos(pi/(2n)) < 1 is TRUE at '
      'eta = 0, so it would predict an occupied cell while the cell is empty: the '
      'eta != 0 qualification in S3 is necessary, not cosmetic', teeth8)

print()
print('=' * 78)
print('W9  the occupancy biconditional against a root scan, eta != 0 (Finding 3)')
print('=' * 78)
worst9, mism9, nscan9 = 0.0, 0, 0
for n in (2, 3, 4, 8):
    for eta in (1e-4, 1e-3, 1e-2, 0.05, 0.2, 0.5, 0.8813, 0.8814, 1.2, 3.0):
        taus, sig = [float(np.exp(eta))] * (2 * n), [0.0] * (2 * n)
        # the window always reaches past the first root: mu_1 = arccos(sech eta)/pi
        # is <= 1/2 for every eta, and for eta > eta*(n) it lies ABOVE 1/(2n), so a
        # window ending near 1/(2n) would find nothing and read "no root" as a
        # mismatch.  0.55 covers every eta.
        hi = 0.55
        mu_pred = np.arccos(1.0 / np.cosh(eta)) / np.pi
        p = scan_roots(taus, sig, hi, min(1e-5, max(mu_pred / 4.0, 1e-7)))
        pos = p[p > 1e-13]
        nscan9 += 1
        if len(pos) == 0:
            mism9 += 1
            print(f'       NO ROOT n={n} eta={eta:.0e}')
            continue
        mu1 = pos[0]
        worst9 = max(worst9, abs(mu1 - mu_pred))
        pred = bool(np.cosh(eta) * np.cos(np.pi / (2 * n)) < 1.0)
        got = bool(mu1 < 1.0 / (2 * n))
        if pred != got:
            mism9 += 1
            print(f'       MISMATCH n={n} eta={eta:.0e}: mu_1={mu1:.10f} '
                  f'pred={pred} got={got}')
check('W9a: cos(pi mu_1) = 1/cosh(eta) on a 40-point eta != 0 grid including '
      'eta = 1e-4, smallest root found by SIGN-CHANGE scan (roots are simple for '
      'eta != 0)', worst9 < 1e-9 and nscan9 == 40,
      f'worst {worst9:.3e}, scans {nscan9}')
check('W9b: zero cell occupied  <=>  cosh(eta) cos(pi/(2n)) < 1  for every eta != 0 '
      'on that grid, tested against the scanned root and not against the condition '
      'itself', mism9 == 0, f'mismatches {mism9}')

ok9c, rows9c = True, []
for n in (2, 3, 4, 8):
    lo, hi = 1e-9, 6.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if np.cosh(mid) * np.cos(np.pi / (2 * n)) < 1.0:
            lo = mid
        else:
            hi = mid
    est = 0.5 * (lo + hi)
    for eta in (est - 1e-6, est + 1e-6):
        taus, sig = [float(np.exp(eta))] * (2 * n), [0.0] * (2 * n)
        mu_pred = np.arccos(1.0 / np.cosh(eta)) / np.pi
        p = scan_roots(taus, sig, 1.0 / (2 * n) + 0.05,
                       min(1e-5, max(mu_pred / 4.0, 1e-7)))
        pos = p[p > 1e-13]
        mu1 = pos[0] if len(pos) else float('nan')
        pred = bool(np.cosh(eta) * np.cos(np.pi / (2 * n)) < 1.0)
        got = bool(mu1 < 1.0 / (2 * n))
        ok9c = ok9c and (pred == got) and (got if eta < est else not got)
    taus, sig = [float(np.exp(est))] * (2 * n), [0.0] * (2 * n)
    mu_pred = np.arccos(1.0 / np.cosh(est)) / np.pi
    p = scan_roots(taus, sig, 1.0 / (2 * n) + 0.05,
                   min(1e-5, max(mu_pred / 4.0, 1e-7)))
    pos = p[p > 1e-13]
    mu1 = pos[0] if len(pos) else float('nan')
    bnd = abs(mu1 - 1.0 / (2 * n)) < 1e-9
    ok9c = ok9c and bnd
    rows9c.append((n, est, mu1, bnd))
for (n, est, mu1, bnd) in rows9c:
    print(f'       n={n}: eta* = {est:.9f} (series {np.pi/(2*n)+np.pi**3/(48*n**3):.9f});'
          f'  mu_1 at eta* = {mu1:.11f}, 1/(2n) = {1.0/(2*n):.11f}, boundary: {bnd}')
check('W9c: two-sided test at the threshold eta*(n) +- 1e-6 (n = 2,3,4,8): the '
      'biconditional holds strictly below and above, and at eta* the scanned mu_1 '
      'equals 1/(2n) so the OPEN cell is empty', ok9c)

print()
print('=' * 78)
print('W10  TEETH for the S2 correction: on tau_j != 0 data the trace CAN fall below 2')
print('=' * 78)
m_neg = M0([-1.0, 1.0], [0.0, 0.0])
tr_neg = float(np.trace(m_neg))
check('W10a: n=1, (tau_0,tau_1)=(-1,+1), sigma=0: tr M(0) = T + 1/T = -2 < 2, so the '
      'r1 clause "the trace at the apex cannot fall below 2" is false on part of the '
      'tau_j != 0 sub-class (the positivity qualifier in S2 is necessary)',
      abs(tr_neg + 2.0) < 1e-12, f'tr M(0) = {tr_neg:.12f}')
check('W10b: mu = 0 is NOT certified there, so the bottom channel is missing on that '
      'datum even though it lies on the tau_j != 0 sub-class', abs(tr_neg - 2.0) > 1e-9)
sp10 = 1e-6
grid10 = np.linspace(0.0, 1.5, int(round(1.5 / sp10)) + 1)
gv10 = _gvals(grid10, [-1.0, 1.0], [0.0, 0.0])
worst10c = float(np.max(np.abs(gv10 - (-2.0 * np.cos(2 * np.pi * grid10) - 2.0))))
zero10 = grid10[np.abs(gv10) < 1e-12]
lat10 = np.array([0.5, 1.5])
d10 = (float(np.max(np.min(np.abs(zero10[:, None] - lat10[None, :]), axis=1)))
       if len(zero10) == len(lat10) else float('inf'))
cell10 = zero10[(zero10 > 1e-12) & (zero10 < 0.5 - 1e-12)]
check('W10c: there tr M = -2cos(2 pi mu), the certified set is the TANGENTIAL set '
      'mu = 1/2 + k, and the open cell (0,1/2) is EMPTY',
      worst10c < 1e-11 and d10 < sp10 and len(cell10) == 0,
      f'analytic dev {worst10c:.2e}, certified {zero10}')
worst10d, cnt10d = 0.0, 0
for n in (1, 2, 3, 4):
    for _ in range(20):
        taus = [float(t) for t in np.exp(rng.uniform(-1.5, 1.5, size=2 * n))]
        worst10d = max(worst10d, max(0.0, 2.0 - trM0(taus, [0.0] * (2 * n))))
        cnt10d += 1
check('W10d: on positive tau data (80 sets, n = 1..4) tr M(0) >= 2 always, so the '
      'positivity qualifier in S2 is exactly the hypothesis that is needed',
      worst10d < 1e-12 and cnt10d == 80, f'worst violation {worst10d:.3e} over {cnt10d}')
worst10e, cnt10e = 0.0, 0
for _ in range(120):
    n = int(rng.integers(1, 4))
    taus = [float(t) for t in rng.uniform(-3.0, 3.0, size=2 * n)]
    if min(abs(t) for t in taus) < 1e-2:
        continue
    T = float(np.prod(taus))
    worst10e = max(worst10e, abs((trM0(taus, [0.0] * (2 * n)) - 2.0) - (T - 1.0) ** 2 / T))
    cnt10e += 1
check('W10e: tr M(0) - 2 = (T-1)^2/T on random MIXED-SIGN sigma=0 data (so mu=0 is '
      'certified iff T = 1, for any T != 0 - the identity behind S2)',
      worst10e < 1e-10 and cnt10e > 40, f'worst {worst10e:.3e} over {cnt10e} sets')
ok10f = True
for n in (1, 2, 3, 4):
    taus = []
    for j in range(n):
        t = float(np.exp(0.1 * (j + 1)))
        taus += [t, 1.0 / t]
    sig = [0.0] * (2 * n)
    ok10f = ok10f and abs(trM0(taus, sig) - 2.0) < 1e-12
    taus[0] *= 1.02
    ok10f = ok10f and abs(trM0(taus, sig) - 2.0) > 1e-6
check('W10f: mu = 0 certified on T = 1 data and NOT certified on a 2% perturbation '
      '(T != 1), n = 1..4', ok10f)

print()
print('=' * 78)
print('W11  the corrected coefficient identities and endpoint, numerically (Finding 1)')
print('=' * 78)
w_sum = w_end = w_off = w_coef = 0.0
mono_ok = True
for _ in range(40):
    a = float(np.exp(rng.uniform(-1.0, 1.5)))
    b = float(np.exp(rng.uniform(-1.0, 1.5)))
    taus, sig = [a, b], [0.0, 0.0]
    T = a * b
    A = T + 1.0 / T
    B = a / b + b / a
    D = (a * a + 1) * (b * b + 1)
    w_sum = max(w_sum, abs(A + B - D / T))
    fh = tr1(0.5, taus, sig)
    w_end = max(w_end, abs(fh + (a * a + b * b) / T), abs(fh - (2 - (a + b) ** 2 / T)))
    w_off = max(w_off, abs(fh + (a + b) ** 2 / T - 2.0))
    w_coef = max(w_coef, abs(B - D / T + (T * T + 1) / T))
    gridw = np.linspace(0.0, 0.5, 201)
    V = trM_batch(gridw, taus, sig)
    gw = V[:, 0, 0].real + V[:, 1, 1].real
    mono_ok = mono_ok and bool(np.all(np.diff(gw) < 0))
check('W11a: A + B = D/T, i.e. (T+T^-1) + (t0/t1+t1/t0) = (t0^2+1)(t1^2+1)/T, on 40 '
      'random positive (t0,t1)', w_sum < 1e-10, f'worst {w_sum:.3e}')
check('W11b: tr M(1/2) = -(t0^2+t1^2)/T = 2 - (t0+t1)^2/T (the corrected endpoint)',
      w_end < 1e-11, f'worst {w_end:.3e}')
check('W11c: TEETH - the r1 endpoint -(t0+t1)^2/T is off by exactly +2 on all 40 sets',
      w_off < 1e-11, f'worst |offset - 2| {w_off:.3e}')
check('W11d: TEETH - the r1 "second coefficient = D/T" is off by exactly (T^2+1)/T '
      'on all 40 sets', w_coef < 1e-10, f'worst {w_coef:.3e}')
check('W11e: the trace decreases strictly on [0,1/2] on all 40 sets (the corrected '
      'monotonicity chain)', mono_ok)

print()
print('=' * 78)
print(f'SUMMARY: {len(PASS)} PASS, {len(FAIL)} FAIL')
if FAIL:
    print('FAILED:', FAIL)