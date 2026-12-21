"""Item 244 round 1 - verification script.

TARGET  edge B.nonblock-h2-empty-cell-spectral-input
        "what spectral input replaces the missing uniform-cone channel on
         per-ray transmission data where the cell is empty"

FAMILY  constant-tau vanishing-jump data on the flat cone of angle 2 pi n:
            tau_j = e^eta,  sigma_j = 0,  rays chi_j = j pi,  j = 0..2n-1.
        This family contains the recorded datum (eta = 0, appH L2296 / L2525)
        and the item-243 counterexample interval (eta > eta*(n), appH L2524),
        on which the open zero cell (0, 1/(2n)) is EMPTY while tr M(0) > 2.

CONVENTIONS FROZEN from
    proposals/241-b-per-ray-area-response/verify241_r1.py
    proposals/242-b-apex-channel-completion/verify242_r1.py
    proposals/243-b-zero-cell-occupation-generic/verify243_r1.py
        ell = pi
        P(mu)   = [[cos(mu ell), sin(mu ell)/mu], [-mu^2 sin(mu ell)/mu, cos(mu ell)]]
        J(tau,sigma) = [[tau, 0], [sigma/tau, 1/tau]]
        M(mu)   = (P J_{2n-1}) ... (P J_0)
        sector condition  tr M(mu) = 2
        d_mu    = dim ker(M(mu) - I)
        C_ray(X) = (1/2) int_0^X [ sum_{mu>=0} d_mu e^{-x} I_mu(x) - n ] dx
                 (appH eq:per-ray-bessel-sum)

RUN  python -I verify244_r1.py          (exit 0 = all checks PASS, controls fired)
"""
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import numpy as np
from scipy.special import ive
from scipy.optimize import brentq

np.seterr(all='ignore')

ELL = np.pi
START = time.time()
BUDGET_S = 240.0

RESULTS = []
CONTROLS = []


def cap():
    return time.time() - START < BUDGET_S


def check(tag, ok, detail=''):
    RESULTS.append((tag, bool(ok), detail))
    print(('  PASS  ' if ok else '  FAIL  ') + tag + ('   ' + detail if detail else ''))
    return bool(ok)


def control(tag, fired, detail=''):
    """A positive control: an injected corruption that MUST break the check."""
    CONTROLS.append((tag, bool(fired), detail))
    print(('  CTRL-FIRED  ' if fired else '  CTRL-SILENT  ') + tag +
          ('   ' + detail if detail else ''))
    return bool(fired)


# ===================================================================== monodromy
def Pm(mu, ell=ELL):
    mu = float(mu)
    c = np.cos(mu * ell)
    s = ell if abs(mu) < 1e-14 else np.sin(mu * ell) / mu
    return np.array([[c, s], [-mu * mu * s, c]])


def Jm(tau, sigma):
    return np.array([[tau, 0.0], [sigma / tau, 1.0 / tau]])


def M_of(mu, taus, sigmas, ell=ELL):
    M = np.eye(2, dtype=complex)
    for j in range(len(taus)):
        M = Pm(mu, ell) @ Jm(taus[j], sigmas[j]) @ M
    return M


def mult_direct(taus, sigmas, mu, ell=ELL, tol=1e-6):
    """d_mu = dim ker(M - I), read off from the singular values of M - I.

    M = I  <=>  BOTH singular values vanish.  A parabolic M has rank(M - I) = 1,
    hence a one-dimensional kernel, however large its nilpotent part.  The test
    is relative to ||M||_F because the round-off in the product A^{2n} grows
    with mu (measured: ~1.6e-8 at mu = 7.7 on the n = 4 family, against a
    parabolic nilpotent part of size 7.6e1 at the same mu).
    """
    M = M_of(mu, taus, sigmas, ell)
    sv = np.linalg.svd(M - np.eye(2), compute_uv=False)
    scale = max(1.0, float(np.linalg.norm(M)))
    return 2 if sv[0] < tol * scale else 1


def trA_half(mu, n, eta):
    """tr A / 2 for A = P(mu) J on the constant-tau family; exact classification.

    tr A = 2 cosh(eta) cos(pi mu);  |tr A / 2| < 1 elliptic, = 1 parabolic.
    """
    return float(np.cosh(eta) * np.cos(np.pi * mu))


def trM_batch(mus, taus, sigmas, ell=ELL):
    mus = np.asarray(mus, dtype=float)
    c = np.cos(mus * ell)
    safe = np.where(mus == 0.0, 1.0, mus)
    s = np.where(mus == 0.0, ell, np.sin(safe * ell) / safe)
    P = np.empty((mus.size, 2, 2), dtype=complex)
    P[:, 0, 0] = c
    P[:, 0, 1] = s
    P[:, 1, 0] = -mus * mus * s
    P[:, 1, 1] = c
    M = np.broadcast_to(np.eye(2, dtype=complex), (mus.size, 2, 2)).copy()
    for j in range(len(taus)):
        M = np.matmul(P, np.matmul(Jm(taus[j], sigmas[j]), M))
    return (M[:, 0, 0] + M[:, 1, 1]).real


def f_of(mu, taus, sigmas, ell=ELL):
    return float(np.real(np.trace(M_of(mu, taus, sigmas, ell)))) - 2.0


def certified(taus, sigmas, R, h=2e-4, ell=ELL):
    """Certified roots of tr M = 2 in [-R, R], tangential roots included.

    A sign-change scan misses the double roots (M = I) and, at eta = 0, every
    root is tangential (frontier standing caveat 2).  The scan therefore takes
    local minima of |f| on a fine grid, refines by Newton on f, and falls back
    to bisection on f' when the root is tangential.
    """
    grid = np.arange(-R, R + h, h)
    a = np.abs(trM_batch(grid, taus, sigmas, ell) - 2.0)
    idx = np.where((a[1:-1] <= a[:-2]) & (a[1:-1] <= a[2:]) & (a[1:-1] < 0.5))[0] + 1
    eps = 1e-6
    out = []
    for i in idx:
        lo, hi = grid[i - 1], grid[i + 1]
        x = float(grid[i])
        found = False
        for _ in range(200):
            fx = f_of(x, taus, sigmas, ell)
            dfx = (f_of(x + eps, taus, sigmas, ell)
                   - f_of(x - eps, taus, sigmas, ell)) / (2 * eps)
            if abs(dfx) < 1e-13:
                break
            xn = x - fx / dfx
            if not (lo - 1.0 <= xn <= hi + 1.0):
                break
            if abs(xn - x) < 1e-15:
                x = xn
                found = abs(f_of(x, taus, sigmas, ell)) < 1e-10
                break
            x = xn
        if not found:
            try:
                d = lambda t: (f_of(t + eps, taus, sigmas, ell)
                               - f_of(t - eps, taus, sigmas, ell)) / (2 * eps)
                if d(lo) * d(hi) < 0:
                    xr = brentq(d, lo, hi, xtol=1e-14)
                    found = abs(f_of(xr, taus, sigmas, ell)) < 1e-10
                    x = xr
            except Exception:
                pass
        if found:
            out.append(float(x))
    out.sort()
    keep = []
    for r in out:
        if not keep or abs(r - keep[-1]) > 1e-6:
            keep.append(r)
    return np.array(keep)


# ============================================================== closed-form data
def u_k(k, n, eta):
    """Base offsets u_k in (0,1) of the certified set at eta != 0."""
    z = np.cos(np.pi * np.asarray(k, dtype=float) / n) / np.cosh(eta)
    return np.atleast_1d(np.arccos(np.clip(z, -1.0, 1.0)) / np.pi)


PARABOLIC = None  # set per n: {0, n}


def roots_mults(n, eta, Nper=300, parabolic=(0, None)):
    """Positive certified roots with multiplicities, from the closed form.

    elliptic sector 0 < k < n :  tr A = 2 cos(pi k/n),  M = A^{2n} = I,  d = 2
    parabolic sector k in {0,n}: tr A = +-2, A != +-I, M parabolic,     d = 1
    """
    pset = {0, n} if parabolic[1] is None else set(parabolic[1]) | {parabolic[0]}
    us = u_k(np.arange(n + 1), n, eta)
    d = {}
    for k in range(n + 1):
        a = float(us[k])
        w = 1.0 if k in pset else 2.0
        for mu in a + 2 * np.arange(0, Nper + 1):
            key = round(float(mu), 10)
            d[key] = d.get(key, 0.0) + w
        for mu in 2 * np.arange(1, Nper + 1) - a:
            key = round(float(mu), 10)
            d[key] = d.get(key, 0.0) + w
    return sorted(d.items())


def D_of(x, mus, ws):
    """sum_mu w_mu e^{-x} I_mu(x), vectorised over a scalar or array x.

    Roots with |mu| > x_max + 12 sqrt(x_max) + 5 contribute less than 1e-300
    here: e^{-x} I_mu(x) <= e^{-x} (x/2)^mu / Gamma(mu+1) and the ratio
    e^{-x} I_{x+c}(x) falls off like e^{-c^2/(2x)} past the turning point.
    """
    x = np.atleast_1d(np.asarray(x, dtype=float))
    xm = float(np.max(x))
    keep = np.abs(mus) < xm + 12.0 * np.sqrt(xm) + 5.0
    m = mus[keep]
    w = ws[keep]
    if len(m) == 0:
        return np.zeros_like(x)
    # ive(v, x) = exp(-x) I_v(x), numerically stable for x > 0
    return np.sum(w[None, :] * ive(m[None, :], x[:, None]), axis=1)


def C_ray_of(X, mus, ws, n, pts=3000):
    """(1/2) int_0^X [D(x) - n] dx on a grid graded toward x = 0.

    The integrand behaves like x^{-1/2} at the origin when a mu = 0 channel is
    missing, so a uniform grid would be wasteful and least accurate there.
    """
    xs = X * np.linspace(0.0, 1.0, pts) ** 2
    g = D_of(xs, mus, ws) - n
    return float(0.5 * np.trapezoid(g, xs))


def pair_sum(a, x, N=3000):
    """S(a,x) = sum_{j>=0} e^{-x} I_{a+2j}(x) + sum_{j>=0} e^{-x} I_{(2-a)+2j}(x).

    This is the sum over the POSITIVE certified roots attached to one offset a
    in (0,1); the spectral representation eq:per-ray-bessel-sum runs over
    mu_k >= 0 only, so no negative order is ever used (ive(v,x) for v < 0 and
    non-integer v is the divergent second solution, not I_|v|).
    """
    j = np.arange(0, N)
    m1 = a + 2 * j
    m2 = (2.0 - a) + 2 * j
    m = m1[m1 > 0.0]
    return float(np.sum(ive(m, x)) + np.sum(ive(m2, x)))


def eta_star(n):
    return brentq(lambda e: np.cosh(e) * np.cos(np.pi / (2 * n)) - 1.0, 1e-12, 5.0)


# ======================================================================== checks
def main():
    print('=' * 100)
    print('V1  closed-form certified set == brute-force certified set of tr M = 2')
    print('=' * 100)
    v1_ok = True
    for n, eta in [(2, 0.3), (2, 1.0), (3, 0.5), (3, 1.0), (4, 0.7), (1, 0.5)]:
        taus = [np.exp(eta)] * (2 * n)
        sig = [0.0] * (2 * n)
        R = 4.0
        bf = certified(taus, sig, R, h=2e-4)
        # roots_mults returns the POSITIVE certified roots; the brute-force scan
        # covers [-R, R], so compare on the positive half and check the symmetry.
        an = np.array([m for m, _ in roots_mults(n, eta, Nper=40)])
        an = np.array(sorted(set(np.round(an[an <= R], 8))))
        bfp = np.array(sorted(set(np.round(bf[bf > 1e-9], 6))))
        sym = np.allclose(np.sort(-bf), np.sort(bf), atol=1e-6)
        ok = (len(an) == len(bfp) and np.allclose(an, bfp, atol=1e-5) and sym)
        v1_ok &= check(f'V1 n={n} eta={eta}', ok,
                       f'{len(an)} analytic vs {len(bfp)} brute (positive half), '
                       f'set symmetric: {sym}')
        if not cap():
            print('  [CAPPED] V1 stopped early')
            break
    an_c, bfs_c = an, bfp
    control('V1 ctrl (shifting the analytic set by 0.01 must break the match)',
            not (len(an_c) == len(bfs_c) and np.allclose(an_c + 0.01, bfs_c, atol=1e-5)))
    control('V1 ctrl (deleting one analytic root must break the count)',
            len(an_c) - 1 != len(bfs_c))

    print()
    print('=' * 100)
    print('V2  multiplicity rule: d = 2 on the elliptic sector, d = 1 on k in {0,n}')
    print('=' * 100)
    v2_ok = True
    for n, eta in [(2, 0.3), (2, 1.0), (3, 0.5), (3, 1.0), (4, 0.7)]:
        taus = [np.exp(eta)] * (2 * n)
        sig = [0.0] * (2 * n)
        rm = roots_mults(n, eta, Nper=40)
        bad = 0
        nchk = 0
        for mu, w in rm:
            if mu > 6.0:
                continue
            nchk += 1
            if abs(mult_direct(taus, sig, mu) - w) > 0.5:
                bad += 1
        v2_ok &= check(f'V2 n={n} eta={eta}', bad == 0,
                       f'{nchk} roots, {bad} mismatches')
        if not cap():
            print('  [CAPPED] V2 stopped early')
            break
    # positive control: the WRONG rule (d = 2 everywhere) must fail
    taus, sig = [np.exp(0.3)] * 4, [0.0] * 4
    rm = roots_mults(2, 0.3, Nper=20)
    bad_wrong = sum(1 for mu, w in rm if mu < 6.0
                    and abs(mult_direct(taus, sig, mu) - 2.0) > 0.5)
    control('V2 ctrl (uniform d=2 rule must fail)', bad_wrong > 0,
            f'{bad_wrong} roots contradict d=2 everywhere')

    print()
    print('=' * 100)
    print('V3  pair-sum lemma:  S(a,x) = 1/2 + O(e^{-2x}) for a in (0,1)')
    print('=' * 100)
    v3_ok = True
    for a in [0.07, 0.25, 0.4, 0.61, 0.9]:
        for x in [5.0, 20.0, 60.0]:
            val = pair_sum(a, x)
            tol = 4.0 * np.exp(-2 * x) + 1e-12
            v3_ok &= check(f'V3 a={a} x={x}', abs(val - 0.5) < tol,
                           f'S = {val:.12f}, S - 1/2 = {val-0.5:+.2e}, tol {tol:.1e}')
        if not cap():
            print('  [CAPPED] V3 stopped early')
            break
    j = np.arange(0, 3000)
    m1 = 0.4 + 2 * j
    one = float(np.sum(ive(m1[m1 > 0], 20.0)))
    control('V3 ctrl (single lattice, mirror dropped, must NOT give 1/2)',
            abs(one - 0.5) > 0.05, f'one lattice at a=0.4 gives {one:.6f}')
    m3 = 0.4 + 3 * np.arange(0, 2000)
    control('V3 ctrl (spacing-3 lattice must NOT give 1/2)',
            abs(float(np.sum(ive(m3, 20.0))) - 0.5) > 0.05,
            f'spacing 3 gives {float(np.sum(ive(m3, 20.0))):.6f}')

    print('=' * 100)
    print('V4  Bessel integrand D(x) = n + O(e^{-2x}) on the constant-tau family')
    print('=' * 100)
    v4_ok = True
    for n, eta in [(1, 0.2), (1, 1.0), (2, 0.1), (2, 0.3), (2, 1.0), (2, 2.0),
                   (3, 0.3), (3, 1.0), (4, 0.5), (5, 0.4)]:
        rm = roots_mults(n, eta, Nper=300)
        mus = np.array([m for m, _ in rm])
        ws = np.array([w for _, w in rm])
        for x in [5.0, 20.0, 60.0]:
            val = float(D_of(np.array([x]), mus, ws)[0])
            # the O(e^{-2x}) term is genuine at x = 5 (e^{-10} = 4.5e-5)
            tol = 1e-9 if x >= 20.0 else 4.0 * np.exp(-2 * x)
            ok = abs(val - n) < tol
            v4_ok &= check(f'V4 n={n} eta={eta} x={x}', ok,
                           f'D = {val:.12f}, D - n = {val-n:+.2e}, tol {tol:.1e}')
        if not cap():
            print('  [CAPPED] V4 stopped early')
            break
    # positive control: the weight-2-everywhere sum must give n+1, not n
    rm = roots_mults(2, 0.3, Nper=300)
    mus2 = np.array([m for m, _ in rm])
    ws2 = np.full_like(mus2, 2.0)
    v = float(D_of(np.array([20.0]), mus2, ws2)[0])
    control('V4 ctrl (all weights 2 must give n+1 = 3, breaking D = n)',
            abs(v - 3.0) < 1e-9 and abs(v - 2.0) > 1e-9, f'D_w2(20) = {v:.12f}')

    print()
    print('=' * 100)
    print('V5  C_ray converges on the constant-tau family, incl. eta > eta*(n)')
    print('=' * 100)
    v5_ok = True
    for n, etas in [(1, [0.0, 0.5, 1.0]), (2, [0.0, 0.3, 1.0, 2.0]),
                    (3, [0.3, 1.0]), (4, [0.5]), (5, [0.4])]:
        for eta in etas:
            rm = roots_mults(n, eta, Nper=300)
            mus = np.array([m for m, _ in rm])
            ws = np.array([w for _, w in rm])
            vals = [C_ray_of(X, mus, ws, n, pts=3000) for X in [20.0, 100.0, 400.0]]
            drift = abs(vals[-1] - vals[-2])
            ok = drift < 1e-4
            v5_ok &= check(f'V5 n={n} eta={eta}', ok,
                           f'C(20)={vals[0]:+.8f} C(100)={vals[1]:+.8f} '
                           f'C(400)={vals[2]:+.8f} drift={drift:.2e}')
            if not cap():
                break
        if not cap():
            print('  [CAPPED] V5 stopped early')
            break
    # positive control: the item-241 data set (uniform lattice minus the mu=0
    # atom) must NOT converge -- its C_ray must drift like -sqrt(X)/sqrt(2pi)
    n = 2
    mus = np.array([m / n for m in range(1, 600)])
    ws = np.full_like(mus, 2.0)
    c20 = C_ray_of(20.0, mus, ws, n, pts=3000)
    c400 = C_ray_of(400.0, mus, ws, n, pts=3000)
    control('V5 ctrl (uniform lattice minus the mu=0 atom must diverge)',
            abs(c400 - c20) > 1.0, f'C(20)={c20:+.4f} C(400)={c400:+.4f}')

    print()
    print('=' * 100)
    print('V6  reproduction of the item-241 recorded coefficient -1/sqrt(2 pi)')
    print('=' * 100)
    # Data set of item 241 / appH L2487: the uniform certified lattice with the
    # mu = 0 atom REMOVED.  For n = 1 every order is an integer, the plane
    # identity of V7 holds exactly, and D(x) = 1 - e^{-x} I_0(x) EXACTLY, so
    # C_ray(X) = -(1/2) int_0^X e^{-x} I_0(x) dx is an exact yardstick for the
    # general machinery.  For n >= 2 the non-integer orders carry a small-x
    # Schlafli-type correction, so the machinery and the yardstick may differ by
    # a CONSTANT (the uniform C_ray), not by anything growing in X.
    target = -1.0 / np.sqrt(2 * np.pi)
    xs = np.linspace(0.0, 1.0, 40000)

    def yardstick(X):
        xg = X * xs ** 2
        return -0.5 * float(np.trapezoid(ive(0.0, xg), xg))

    # --- V6a: n = 1, exact identity -----------------------------------------
    Xs1 = [50.0, 100.0, 200.0, 400.0]
    M1 = int(2.0 * 1.6 * max(Xs1)) + 8
    mus1 = np.arange(1, M1 + 1).astype(float)
    ws1 = np.full_like(mus1, 2.0)
    d1 = [abs(C_ray_of(X, mus1, ws1, 1, pts=16000) - yardstick(X)) for X in Xs1]
    # trapezoid is second order in pts: measured deviations fall 4x per doubling
    # (-3.9e-6, -9.8e-7, -2.4e-7, -6.1e-8 at pts = 2000..16000, X = 100).
    check('V6a n=1 machinery == exact yardstick', max(d1) < 1e-5,
          'max |mach - ref| = ' + ', '.join(f'{d:.2e}' for d in d1))

    # --- V6b: n = 2, constant offset ----------------------------------------
    n = 2
    Xs = [50.0, 100.0, 200.0, 400.0]
    M = int(2.0 * 1.6 * max(Xs)) + 8
    mus = np.arange(1, M + 1).astype(float) / float(n)
    ws = np.full_like(mus, 2.0)
    mach, ref, ratios, diffs, prods = [], [], [], [], []
    for X in Xs:
        c = C_ray_of(X, mus, ws, n, pts=16000)
        r = yardstick(X)
        mach.append(c)
        ref.append(r)
        ratios.append(c / np.sqrt(X))
        diffs.append(c - target * np.sqrt(X))
        # if the coefficient were wrong by delta this product would grow like
        # delta * sqrt(X) without bound; a correct coefficient leaves it bounded
        prods.append((ratios[-1] - target) * np.sqrt(X))
    off = [m - r for m, r in zip(mach, ref)]
    check('V6b n=2 machinery - yardstick is CONSTANT in X',
          max(off) - min(off) < 1e-5,
          'offset = ' + ', '.join(f'{o:+.6f}' for o in off)
          + f'  (= the uniform C_ray, V5 n=2 eta=0)')
    check('V6 coefficient of sqrt(X)', max(prods) - min(prods) < 0.01,
          '(C_ray/sqrt X - target) * sqrt X = '
          + ', '.join(f'{q:.6f}' for q in prods)
          + f'; target {target:.6f}; raw ratios '
          + ', '.join(f'{r:.6f}' for r in ratios))
    check('V6 bounded O(1) remainder (appH L2485)',
          max(diffs) - min(diffs) < 0.01,
          'C_ray + sqrt(X)/sqrt(2pi) = '
          + ', '.join(f'{d:+.6f}' for d in diffs))
    control('V6 ctrl (a wrong target 1/sqrt(pi) must fail)',
            max(abs(r + 1.0 / np.sqrt(np.pi)) for r in ratios) > 1e-3)
    mus0 = np.concatenate([[0.0], mus])
    ws0 = np.concatenate([[1.0], ws])
    c4 = C_ray_of(400.0, mus0, ws0, n, pts=16000)
    c1 = C_ray_of(100.0, mus0, ws0, n, pts=16000)
    control('V6 ctrl (restoring the mu=0 atom must make C_ray converge)',
            abs(c4 - c1) < 0.01 and abs(c4) < 1.0,
            f'with the atom: C(100)={c1:+.6f} C(400)={c4:+.6f}; '
            f'without it: C(400)={mach[-1]:+.6f}')

    print('=' * 100)
    print('V7  uniform reference: the plane identity and the uniform integrand')
    print('=' * 100)
    # appH L2488: sum_{m in Z} e^{-x} I_|m|(x) = 1 at n = 1
    mus = np.array([float(m) for m in range(-3000, 3001)])
    ws = np.ones_like(mus)
    ok = all(abs(float(D_of(np.array([x]), mus, ws)[0]) - 1.0) < 1e-11
             for x in [0.5, 2.0, 10.0, 50.0])
    check('V7 plane identity n=1 (appH L2488)', ok)
    control('V7 ctrl (dropping the m=0 term must break it)',
            abs(float(D_of(np.array([10.0]), mus[mus != 0], ws[mus != 0])[0]) - 1.0) > 1e-6)
    # uniform cone at general n: D_uniform(x) = e^{-x}[I_0 + 2 sum_{m>=1} I_{m/n}]
    # appH L2482: the uniform sum is e^{-x}[I_0(x) + 2 sum_{m>=1} I_{m/n}(x)],
    # i.e. mu_k >= 0 with d_0 = 1 and d_{m/n} = 2 for m >= 1.
    for n in [1, 2, 3]:
        hi = int((60.0 + 12.0 * np.sqrt(60.0) + 5.0) * n) + 1
        m = np.arange(0, hi + 1)
        mus = m / float(n)
        ws = np.where(m == 0, 1.0, 2.0)
        vals = [float(D_of(np.array([x]), mus, ws)[0]) for x in [5.0, 20.0, 60.0]]
        # the non-integer orders m/n carry a genuine O(e^{-2x}) Schlafli-type
        # correction at small x; it is absent by x >= 20.
        tol = [4.0 * np.exp(-10.0), 1e-9, 1e-9]
        ok = all(abs(v - n) < t for v, t in zip(vals, tol))
        check(f'V7 uniform integrand n={n}', ok,
              'D = ' + ', '.join(f'{v:.12f}' for v in vals) + f'  (-> n = {n})')

    print()
    print('=' * 100)
    print('V8  the item-243 threshold eta*(n) and the empty-cell interval')
    print('=' * 100)
    for n in [2, 3, 4, 5, 10]:
        es = eta_star(n)
        approx = np.pi / (2 * n) + np.pi ** 3 / (48 * n ** 3)
        # appH L2524 states eta*(n) = pi/(2n) + pi^3/(48n^3) + O(n^-5); the
        # remainder is not small at n = 2, so the check is relative.
        check(f'V8 n={n} eta*', abs(es - approx) < 0.02 * es,
              f'eta* = {es:.6f}, pi/(2n)+pi^3/(48n^3) = {approx:.6f}, '
              f'rel diff {abs(es-approx)/es:.2e} (appH L2524)')
        mu1 = float(np.arccos(1.0 / np.cosh(es)) / np.pi)
        check(f'V8 n={n} cell boundary', abs(mu1 - 1.0 / (2 * n)) < 1e-12,
              f'mu1(eta*) = {mu1:.9f} = 1/(2n) = {1/(2*n):.9f}')
    for n in [2, 3, 5]:
        e = eta_star(n) * 1.2
        mu1 = float(np.arccos(1.0 / np.cosh(e)) / np.pi)
        T = np.exp(2 * n * e)
        empty = mu1 > 1.0 / (2 * n)
        rm = roots_mults(n, e, Nper=200)
        mus = np.array([m for m, _ in rm])
        ws = np.array([w for _, w in rm])
        c = [C_ray_of(X, mus, ws, n, pts=3000) for X in [20.0, 200.0]]
        ok = empty and T > np.exp(np.pi) and abs(c[-1] - c[-2]) < 1e-4
        check(f'V8 n={n} counterexample interval', ok,
              f'mu1={mu1:.6f} > 1/(2n)={1/(2*n):.6f} (cell EMPTY), '
              f'T={T:.3f} > e^pi={np.exp(np.pi):.3f}, C_ray drift={c[-1]-c[-2]:.2e}')
    control('V8 ctrl (eta below eta* must occupy the cell)',
            float(np.arccos(1.0 / np.cosh(eta_star(3) * 0.5)) / np.pi) < 1.0 / 6.0)

    print()
    print('=' * 100)
    print()
    print('=' * 100)
    print('V9  mechanism:  D(x) = sum_k w_k S(u_k,x) = 2*(1/2) + (n-1)*2*(1/2) = n')
    print('=' * 100)
    v9_ok = True
    for n, eta in [(2, 0.3), (3, 1.0), (4, 0.7), (5, 0.4)]:
        us = u_k(np.arange(n + 1), n, eta)
        w = np.array([1.0 if k in (0, n) else 2.0 for k in range(n + 1)])
        inside = bool(np.all(us > 0.0) and np.all(us < 1.0))
        pred = float(np.sum(w * 0.5))
        rm = roots_mults(n, eta, Nper=300)
        mus = np.array([m for m, _ in rm])
        ws = np.array([wt for _, wt in rm])
        got = float(D_of(np.array([40.0]), mus, ws)[0])
        ok = inside and abs(pred - n) < 1e-12 and abs(got - pred) < 1e-9
        v9_ok &= check(f'V9 n={n} eta={eta}', ok,
                       f'all u_k in (0,1): {inside}; sum w_k/2 = {pred:.6f} = n; '
                       f'direct D(40) = {got:.12f}')
        if not cap():
            print('  [CAPPED] V9 stopped early')
            break
    n, eta = 2, 0.3
    wrong = float(np.sum(np.full(n + 1, 2.0) * 0.5))
    control('V9 ctrl (all weights 2 must give n+1, breaking D = n)',
            abs(wrong - (n + 1)) < 1e-12 and abs(wrong - n) > 1e-12,
            f'all-2 decomposition gives {wrong:.1f}')

    print()
    print('=' * 100)
    tot = len(RESULTS)
    npass = sum(1 for _, o, _ in RESULTS if o)
    nctl = len(CONTROLS)
    nfire = sum(1 for _, f, _ in CONTROLS if f)
    print(f'SUMMARY  checks {npass}/{tot} PASS   controls {nfire}/{nctl} FIRED   '
          f'elapsed {time.time()-START:.1f}s')
    if npass != tot:
        print('  failing:', [t for t, o, _ in RESULTS if not o])
    if nfire != nctl:
        print('  silent controls:', [t for t, f, _ in CONTROLS if not f])
    return 0 if (npass == tot and nfire == nctl) else 1


if __name__ == '__main__':
    sys.exit(main())