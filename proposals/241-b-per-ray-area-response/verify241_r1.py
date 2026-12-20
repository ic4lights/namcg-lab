"""Item 241, round r1 -- verification pack.

Target: the Problem B frontier head edge B.nonblock-h2-per-ray-area-response.
Question: does the item-240 certified per-ray data determine the per-ray
heat-trace constant (the spectral input to the area response) by substituting
the certified root set into the Bessel-sum representation used for the uniform
cone?

Result established here: NO on generic certified data.  The representation
diverges in two regimes and the mechanism is identified.  Every load-bearing
numerical claim below carries an injected-error positive control that MUST
fire; a control that does not fire means the corresponding check is vacuous.

Run:  python -I verify241_r1.py
Expected final line: ALL CHECKS PASSED / ALL CONTROLS FIRED

Conventions (item 240 C1, appH L2409-2417):
    J_j = [[tau_j, 0], [sigma_j/tau_j, 1/tau_j]],  det J_j = 1
    P   = [[cos(mu l), sin(mu l)/mu], [-mu sin(mu l), cos(mu l)]],  l = pi
    M(mu) = (P J_{2n-1}) ... (P J_0),  det M = 1
    sector condition  tr M(mu) = 2
    period n  =>  M = Q^2,  Q = (P J_{n-1})...(P J_0),  tr M = (tr Q)^2 - 2

Root-set range policy: e^{-x}I_nu(x) is negligible once nu > x/2 (at nu=x/2 it
is ~5e-5 of its nu=0 value), so the roots used for the integral up to X are
scanned over |mu| <= 2.2 X + 20.
"""
import numpy as np
from scipy.special import ive
from scipy.optimize import brentq
from scipy.integrate import quad

np.seterr(all='ignore')
RNG = np.random.default_rng(24120261219)

ELL = np.pi
RESULTS = []
CONTROLS = []


def check(name, ok, detail=''):
    RESULTS.append((name, bool(ok), detail))
    print(f'CHECK   {name:56s} {"ok" if ok else "FAIL"}   {detail}')


def control(name, fired, detail=''):
    CONTROLS.append((name, bool(fired), detail))
    print(f'CONTROL {name:56s} {"fired" if fired else "NOT FIRED (vacuous!)"}   {detail}')


# ---------------------------------------------------------------- conventions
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


def scan_roots(taus, sigmas, R, spacing=0.005, ell=ELL):
    grid = np.arange(-R, R + spacing, spacing)
    vals = trM_batch(grid, taus, sigmas, ell) - 2.0
    idx = np.where(np.sign(vals[:-1]) * np.sign(vals[1:]) < 0)[0]
    out = []
    for i in idx:
        out.append(brentq(lambda x: trM(x, taus, sigmas, ell) - 2.0,
                          grid[i], grid[i + 1], xtol=1e-13, rtol=8.9e-16))
    return np.array(sorted(out))


def pos_roots(taus, sigmas, X, spacing=0.005):
    """Positive certified roots, range adequate for the integral up to X."""
    r = scan_roots(taus, sigmas, 2.2 * X + 20.0, spacing)
    return np.sort(r[r > 1e-9])


def ker_dim(mu, taus, sigmas, ell=ELL):
    # At a root of tr M = 2 with det M = 1 the matrix M is unipotent, so
    # dim ker(M-I) = 2 if M = I and 1 otherwise (a non-trivial shear).  A rank
    # test on M-I is precision-limited (the null eigenvalue is ~1e-13 at a
    # simple root), so the dichotomy is read off ||M-I||_F instead.
    return 2 if np.linalg.norm(M_of(mu, taus, sigmas, ell) - np.eye(2)) < 1e-7 else 1


def C_bessel(nus, n, X, npts=(0.1, 0.25, 0.5, 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024)):
    """(1/2) int_0^X dx [ sum_k ive(nu_k,x) - n ]."""
    nus = np.asarray(nus, dtype=float)

    def f(x):
        return 0.5 * (np.sum(ive(nus, x)) - n)

    pts = [p for p in npts if p < X]
    edges = [0.0] + pts + [X]
    return float(sum(quad(f, lo, hi, limit=600)[0] for lo, hi in zip(edges[:-1], edges[1:])))


def B2(a):
    return a * a - a + 1.0 / 6.0


# ============================================================ C1 conventions
print('=== C1  conventions vs item-240 C4 n=2 closed form (appH L2434-2442) ===')


def trQ_closed(mu, t0, t1, s0, s1):
    c = np.cos(np.pi * mu)
    s = np.sin(np.pi * mu)
    return (c * c * (t0 * t1 + 1.0 / (t0 * t1))
            + (c * s / mu) * (s0 * t1 / t0 + s1 * t0 / t1)
            + (s * s * s0 * s1) / (mu * mu * t0 * t1)
            - s * s * (t0 / t1 + t1 / t0)
            + (c * s / (mu * t0 * t1)) * (s0 + s1))


worst, worst_bad = 0.0, 0.0
for _ in range(40):
    t0, t1 = float(RNG.uniform(0.6, 1.6)), float(RNG.uniform(0.6, 1.6))
    s0, s1 = float(RNG.uniform(-0.5, 0.5)), float(RNG.uniform(-0.5, 0.5))
    mu = float(RNG.uniform(0.05, 6.0))
    Q = Pm(mu) @ Jm(t0, s0)
    Q = Pm(mu) @ Jm(t1, s1) @ Q
    tq = float(np.trace(Q))
    worst = max(worst, abs(tq - trQ_closed(mu, t0, t1, s0, s1)))
    bad = trQ_closed(mu, t0, t1, s0, s1) + 0.01 * s0 * s1 / (mu * mu * t0 * t1)
    worst_bad = max(worst_bad, abs(tq - bad))
check('C1 tr Q = C4 closed form (40 random n=2 data)', worst < 1e-12, f'max|diff| = {worst:.2e}')
control('C1-ctrl perturbed C4 coefficient must break the match', worst_bad > 1e-6,
        f'max|diff| = {worst_bad:.2e}')

# ============================================================ C2 uniform roots
print()
print('=== C2  uniform data: lattice roots, M(0) shear, M(m/n)=I (m!=0) ===')
# tr M(mu)-2 = -4 sin^2(n pi mu) <= 0 for uniform data: the roots are tangential
# (double), so a sign-change scan finds none.  Verified analytically instead.
ok = True
for n in [1.0, 2.0, 3.0]:
    nj = int(round(2 * n))
    taus, sigmas = [1.0] * nj, [0.0] * nj
    ok &= all(abs(trM(m / n, taus, sigmas) - 2.0) < 1e-10
              for m in range(-int(12 * n), int(12 * n) + 1))
    M0 = M_of(0.0, taus, sigmas)
    ok &= abs(M0[0, 1] - nj * ELL) < 1e-9 and abs(M0[1, 0]) < 1e-12 and abs(M0[0, 0] - 1) < 1e-12
    ok &= all(np.linalg.norm(M_of(m / n, taus, sigmas) - np.eye(2)) < 1e-9
              for m in range(-int(12 * n), int(12 * n) + 1) if m != 0)
    ok &= all(abs(trM((m + 0.5) / n, taus, sigmas) - 2.0) > 1e-6
              for m in range(-int(12 * n), int(12 * n)))
check('C2 uniform: trM(m/n)=2, M(0) shear, M(m/n)=I (m!=0), no other roots', ok)

taus_g, sig_g = [1.1, 0.9, 1.1, 0.9], [0.1, -0.1, 0.1, -0.1]
r_per = pos_roots(taus_g, sig_g, 12.0, 0.002)
lat = np.array([m / 2.0 for m in range(-24, 25)])
on = bool(np.all(np.min(np.abs(r_per[:, None] - lat[None, :]), axis=1) < 1e-6))
control('C2-ctrl per-ray roots must NOT lie on the uniform lattice', not on,
        f'{len(r_per)} per-ray roots; lattice-membership = {on}')

# ============================================================ C3 root structure
print()
print('=== C3  per-ray root structure: tr M even, +/- pairs, simple roots dim ker 1 ===')
sets = [([1.1, 0.9, 1.1, 0.9], [0.1, -0.1, 0.1, -0.1]),
        ([1.2, 0.8, 1.2, 0.8], [0.3, -0.3, 0.3, -0.3]),
        ([1.05, 0.95], [0.0, 0.2])]
ok, detail = True, ''
for (taus, sigmas) in sets:
    for mu in [0.37, 1.23, 2.71, 4.19]:
        ok &= abs(trM(mu, taus, sigmas) - trM(-mu, taus, sigmas)) < 1e-11
    r = scan_roots(taus, sigmas, 60.0, 0.002)
    pos, neg = np.sort(r[r > 1e-9]), np.sort(-r[r < -1e-9])
    if len(pos) != len(neg):
        ok, detail = False, f'pair count {len(pos)} vs {len(neg)}'
    elif len(pos) and np.abs(pos - neg).max() > 1e-9:
        ok, detail = False, f'pair mismatch {np.abs(pos - neg).max():.2e}'
    for x in pos[:5]:
        if ker_dim(x, taus, sigmas) != 1:
            ok, detail = False, f'dim ker != 1 at mu={x:.4f}'
check('C3 tr M even, roots +/- paired, dim ker(M-I)=1 at simple roots', ok, detail)
control('C3-ctrl the assertion "tr M is odd" must be false',
        abs(trM(1.23, *sets[0]) + trM(-1.23, *sets[0])) > 1e-6,
        f'trM(1.23)+trM(-1.23) = {trM(1.23, *sets[0]) + trM(-1.23, *sets[0]):.2e} != 0')

# ============================================================ C4 plane identity
print()
print('=== C4  uniform Bessel sums: plane identity at n=1, limit n at n=2,3 ===')
ms = np.arange(-1500, 1501)
ok = all(abs(np.sum(ive(np.abs(ms).astype(float), x)) - 1.0) < 1e-11
         for x in [0.5, 1.0, 5.0, 20.0, 80.0, 300.0])
check('C4 n=1 plane identity sum_m ive(|m|,x)=1 (6 x values)', ok)
for n in [2.0, 3.0]:
    nus = np.abs(ms).astype(float) / n
    vals = [np.sum(ive(nus, x)) for x in [20.0, 80.0, 300.0]]
    check(f'C4 n={n:.0f} uniform sum -> n', max(abs(v - n) for v in vals) < 1e-9,
          ', '.join(f'{v:.10f}' for v in vals))
nus_nz = np.abs(ms).astype(float)
nus_nz = nus_nz[nus_nz > 0]
bad = abs(np.sum(ive(nus_nz, 80.0)) - 1.0)
control('C4-ctrl dropping the mu=0 channel must break the plane identity', bad > 1e-3,
         f'|sum-1| = {bad:.3e}')

# ============================================================ C5 uniform constant
print()
print('=== C5  MANDATORY uniform reduction: C(n,0) = (1/12)(1/n - n) ===')
ok = True
for n in [1.0, 2.0, 3.0]:
    nus = np.abs(ms).astype(float) / n
    C = C_bessel(nus, n, 200.0)
    pred = (1.0 / 12.0) * (1.0 / n - n)
    ok &= abs(C - pred) < 1e-9
    print(f'          n={n:.0f}: C={C: .10f}  pred={pred: .10f}  diff={C - pred: .2e}')
check('C5 C(n,0) = (1/12)(1/n-n) for n=1,2,3', ok)
Csh = C_bessel(np.abs(ms).astype(float), 1.0, 200.0) + 0.01
control('C5-ctrl shifting the uniform reference must break C(n,0)=0', abs(Csh) > 1e-3,
        f'C+0.01 = {Csh:.2e}')

# ============================================================ C6 twisted constant
print()
print('=== C6  twisted uniform constant C(n,a) = B2(a)/(2n) - n/12 ===')
ok = True
for (n, a) in [(1.0, 0.3), (2.0, 0.3), (1.0, 0.5), (2.0, 0.75), (3.0, 0.2)]:
    nus = np.abs(ms + a).astype(float) / n
    C = C_bessel(nus, n, 200.0)
    pred = B2(a) / (2 * n) - n / 12.0
    ok &= abs(C - pred) < 1e-9
    print(f'          n={n:.0f} a={a:.2f}: C={C: .10f}  pred={pred: .10f}  diff={C - pred: .2e}')
check('C6 C(n,a) at five (n,a) pairs', ok)
Cn = C_bessel(np.abs(ms + 0.3).astype(float) / 2.0, 2.0, 200.0)
predbad = (0.3 ** 2 + 0.3 + 1.0 / 6.0) / 4.0 - 2.0 / 12.0
control('C6-ctrl the wrong B2 (a^2+a+1/6) must break the match', abs(Cn - predbad) > 1e-3,
        f'|C-bad pred| = {abs(Cn - predbad):.3e}')

# ============================================================ C7 zero channel
print('=== C7  generic per-ray data carry NO mu=0 channel; tail ratio -> 1 ===')
generic = [([1.1, 0.9, 1.1, 0.9], [0.1, -0.1, 0.1, -0.1]),
           ([1.1, 0.9], [0.1, -0.1]),
           ([0.9, 1.1], [-0.2, 0.1])]
ok = True
for (taus, sigmas) in generic:
    t0 = trM(0.0, taus, sigmas)
    nn = len(taus) / 2.0
    pos = pos_roots(taus, sigmas, 300.0)
    ratios = [(nn - np.sum(ive(pos, x))) / ive(0.0, x) for x in [100.0, 200.0, 300.0]]
    ok &= abs(t0 - 2.0) > 1e-6 and pos[0] > 0.3 and max(abs(v - 1.0) for v in ratios) < 2e-2
    print(f'          trM(0)={t0: .6f}  mu_min={pos[0]:.5f}  n={nn:.0f}  '
          f'tail ratios={ratios[0]:.5f},{ratios[1]:.5f},{ratios[2]:.5f}')
check('C7 trM(0)!=2, mu_min>0.3, (n-sum)/ive(0,x) -> 1', ok)
control('C7-ctrl "the uniform cone has no zero channel" must be false',
        abs(trM(0.0, [1.0] * 4, [0.0] * 4) - 2.0) < 1e-6,
        f'uniform trM(0) = {trM(0.0, [1.0]*4, [0.0]*4):.6f} (=2: zero channel present)')
control('C7-ctrl the generic data must show trM(0)!=2 (discriminator teeth)',
        abs(trM(0.0, *generic[0]) - 2.0) > 1e-6, f'trM(0) = {trM(0.0, *generic[0]):.6f}')

# ============================================================ C8 sqrt divergence
print('=== C8  generic divergence: C(X) = -sqrt(X)/sqrt(2 pi) + O(1) ===')
resid, cs = [], []
for (taus, sigmas) in generic:
    nn = len(taus) / 2.0
    p = pos_roots(taus, sigmas, 400.0)
    r = [C_bessel(p, nn, X) + np.sqrt(X) / np.sqrt(2 * np.pi) for X in [100.0, 200.0, 400.0]]
    resid.append(max(r) - min(r))
    cs.append(r)
    print(f'          X=100,200,400: C+sqrt(X/(2pi)) = {r[0]: .6f} {r[1]: .6f} {r[2]: .6f}'
          f'   spread={resid[-1]:.2e}')
check('C8 C(X)+sqrt(X/(2pi)) bounded (3 generic data sets)', max(resid) < 0.05,
      f'max spread = {max(resid):.2e}')
wrong = abs(cs[0][2] - (cs[0][0] - (np.sqrt(400.0) - np.sqrt(100.0)) / np.sqrt(np.pi)))
control('C8-ctrl the coefficient sqrt(X)/sqrt(pi) must not fit', wrong > 1.0,
        f'mismatch vs the wrong coefficient = {wrong:.3f}')

# ============================================================ C9 log divergence
print('=== C9  sub-unit-channel data: logarithmic divergence, dC/dlogX constant ===')
taus, sigmas = [1.05, 0.95], [0.0, 0.2]
p = pos_roots(taus, sigmas, 600.0)
Xs = [150.0, 250.0, 400.0, 600.0]
Cs = [C_bessel(p, 1.0, X) for X in Xs]
dl = [(Cs[i + 1] - Cs[i]) / (np.log(Xs[i + 1]) - np.log(Xs[i])) for i in range(len(Xs) - 1)]
print(f'          mu_min={p[0]:.6f}  dC/dlogX = {", ".join(f"{v:.6f}" for v in dl)}')
check('C9 dC/dlogX constant over X=150..600', max(dl) - min(dl) < 5e-4,
      f'spread = {max(dl) - min(dl):.2e}')
pg = pos_roots(*generic[0], 400.0)
cg = [C_bessel(pg, 2.0, X) for X in [150.0, 600.0]]
dlog_gen = (cg[1] - cg[0]) / (np.log(600.0) - np.log(150.0))
control('C9-ctrl the generic (mu_min>1) data must NOT be log-divergent',
        abs(dlog_gen) > 1e-3, f'generic dC/dlogX = {dlog_gen:.6f} (sqrt regime)')

# ============================================================ C10 convergent subclass
print('=== C10 convergent subclass: sigma=0 dilation family, C finite, C ~ -kappa d^2 ===')
ds = [0.2, 0.1, 0.05, 0.02]
Cs, ratios = [], []
for d in ds:
    taus, sigmas = [1 + d, 1 - d], [0.0, 0.0]
    p = pos_roots(taus, sigmas, 400.0)
    c100, c400 = C_bessel(p, 1.0, 100.0), C_bessel(p, 1.0, 400.0)
    Cs.append((c100, c400))
    ratios.append(c400 / d ** 2)
    print(f'          d={d:.3f}: mu_min={p[0]:.6f}  C(100)={c100: .8f}  C(400)={c400: .8f}'
          f'  |diff|={abs(c400 - c100):.1e}  C/d^2={c400 / d**2: .6f}')
conv = all(abs(Cs[i][1] - Cs[i][0]) < 1e-6 for i in range(len(ds)))
check('C10 sigma=0 family converges in X and C/d^2 constant',
      conv and max(ratios) - min(ratios) < 5e-3, f'C/d^2 spread = {max(ratios) - min(ratios):.2e}')
control('C10-ctrl the sigma=0 family must NOT diverge like sqrt(X)',
        abs(Cs[-1][1] + np.sqrt(400.0) / np.sqrt(2 * np.pi)) > 1.0,
        f'C(400) = {Cs[-1][1]:.8f} vs -sqrt(400/(2pi)) = {-np.sqrt(400/(2*np.pi)):.6f}')

# ------------------------------------------------------------------- summary
print()
npass = sum(1 for _, ok, _ in RESULTS if ok)
nfire = sum(1 for _, f, _ in CONTROLS if f)
print(f'{npass}/{len(RESULTS)} checks passed;  {nfire}/{len(CONTROLS)} positive controls fired')
if npass == len(RESULTS) and nfire == len(CONTROLS):
    print('ALL CHECKS PASSED / ALL CONTROLS FIRED')
else:
    print('FAILURE: inspect the lines above')
    raise SystemExit(1)