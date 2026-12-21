"""Item 244 round 1 - exploration A.

Question: what spectral input replaces the uniform-cone mu = 0 channel on per-ray
data whose open zero cell is empty?

Conventions frozen from proposals/242-b-apex-channel-completion/verify242_r1.py
and proposals/241-b-per-ray-area-response/:
    ell = pi
    P(mu)  = [[cos(mu ell), sin(mu ell)/mu], [-mu^2 sin(mu ell)/mu, cos(mu ell)]]
    J(tau,sigma) = [[tau, 0], [sigma/tau, 1/tau]]
    M(mu)  = (P J_{2n-1}) ... (P J_0)
    sector condition  tr M(mu) = 2
    d_k = dim ker(M(mu_k) - I)   (= 2 iff M = I, else 1)
    C_bessel = (1/2) int_0^X [ sum_k d_k e^{-x} I_{mu_k}(x) - n ] dx

Run:  python -I explore244_a.py
"""
import numpy as np
from scipy.optimize import brentq

np.seterr(all='ignore')
ELL = np.pi


# ---------------------------------------------------------------- monodromy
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


def trM(mu, taus, sigmas, ell=ELL):
    return float(np.real(np.trace(M_of(mu, taus, sigmas, ell))))


def f_of(mu, taus, sigmas, ell=ELL):
    return trM(mu, taus, sigmas, ell) - 2.0


def trM_batch(mus, taus, sigmas, ell=ELL):
    mus = np.asarray(mus, dtype=float)
    c = np.cos(mus * ell)
    s = np.where(np.abs(mus) < 1e-13, ell, np.sin(np.where(mus == 0, 1.0, mus) * ell)
                 / np.where(mus == 0, 1.0, mus))
    P = np.empty((mus.size, 2, 2), dtype=complex)
    P[:, 0, 0] = c
    P[:, 0, 1] = s
    P[:, 1, 0] = -mus * mus * s
    P[:, 1, 1] = c
    M = np.broadcast_to(np.eye(2, dtype=complex), (mus.size, 2, 2)).copy()
    for j in range(len(taus)):
        M = np.matmul(P, np.matmul(Jm(taus[j], sigmas[j]), M))
    return (M[:, 0, 0] + M[:, 1, 1]).real


def f_batch(mus, taus, sigmas, ell=ELL):
    return trM_batch(mus, taus, sigmas, ell) - 2.0


def deg(taus, sigmas, mu, tol=1e-7, ell=ELL):
    M = M_of(mu, taus, sigmas, ell)
    off = abs(M[0, 1]) + abs(M[1, 0])
    diag = abs(M[0, 0] - 1.0) + abs(M[1, 1] - 1.0)
    return 2 if (off < tol and diag < tol) else 1


# ------------------------------------------------------- certified root set
def certified(taus, sigmas, R, h=2e-4, ell=ELL):
    """All certified roots in [-R, R] with the tangential ones included.

    A sign-change scan misses the double roots (M = I), so the scan looks for
    local minima of |f| and refines each one by Newton on f, falling back to
    bisection on f' when f is tangential.
    """
    grid = np.arange(-R, R + h, h)
    vals = f_batch(grid, taus, sigmas, ell)
    a = np.abs(vals)
    idx = np.where((a[1:-1] <= a[:-2]) & (a[1:-1] <= a[2:]) & (a[1:-1] < 1e-3))[0] + 1
    out = []
    eps = 1e-6
    for i in idx:
        lo, hi = grid[i - 1], grid[i + 1]
        x = grid[i]
        found = False
        for _ in range(300):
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


def certified_pos(taus, sigmas, R, **kw):
    r = certified(taus, sigmas, R, **kw)
    return np.array([x for x in r if x > 1e-12])


# ------------------------------------------------------------- Bessel sums
def Dsum(nus, ds, x):
    if len(nus) == 0:
        return 0.0
    nus = np.asarray(nus, dtype=float)
    ds = np.asarray(ds, dtype=float)
    # e^{-x} I_nu(x) = ive(nu,x) * exp(-nu^2/(2x)) * exp(nu^2/(2x)) ... use logs
    # ive(nu,x) = exp(-x) I_nu(x) * exp(-nu) is NOT the right scaling; use direct
    from scipy.special import iv
    return float(np.sum(ds * np.exp(-x + np.log(iv(nus, x)))))


def uniform_ref(n, x, mmax=None):
    if mmax is None:
        mmax = int(np.ceil(12.0 * n * np.sqrt(max(x, 1.0)))) + 20
    ms = np.arange(-mmax, mmax + 1)
    return Dsum(np.abs(ms) / n, np.ones(len(ms)), x)


# --------------------------------------------------------------- families
def fam_uniform(n, eta, sigma=0.0):
    return [np.exp(eta)] * (2 * n), [sigma] * (2 * n)


def fam_dilation(n, d):
    tt = [1 + d if j % 2 == 0 else 1 - d for j in range(2 * n)]
    return tt, [0.0] * (2 * n)


def report(tag, taus, sigmas, n, R=40.0, h=2e-4, verbose=True):
    r = certified_pos(taus, sigmas, R, h=h)
    ds = np.array([deg(taus, sigmas, float(m)) for m in r]) if len(r) else np.array([])
    cell = 1.0 / (2.0 * n)
    h0 = f_of(0.0, taus, sigmas)
    mu1 = r[0] if len(r) else float('nan')
    if verbose:
        print(f'  {tag}: n={n}  trM(0)-2={h0:+.6f}  cell=(0,{cell:.4f})  '
              f'#roots(0,{R}]="{len(r)}"  mu_1={mu1:.6f}  occupied={len(r)>0 and r[0]<cell}')
    return r, ds


if __name__ == '__main__':
    print('=' * 90)
    print('A1  the uniform cone reference sum_m e^-x I_|m|/n (x) equals n')
    print('=' * 90)
    for n in [1, 2, 3, 4]:
        for x in [1.0, 5.0, 20.0, 100.0, 400.0]:
            v = uniform_ref(n, x)
            print(f'  n={n}  x={x:7.1f}  ref = {v:.12f}   (ref - n) = {v-n:+.3e}')
    print()
    print('=' * 90)
    print('A2  certified sets and bottom data')
    print('=' * 90)
    for n in [1, 2, 3]:
        report(f'uniform eta=0 (recorded)', *fam_uniform(n, 0.0), n)
    for n, eta in [(2, 0.3), (2, 0.5), (2, 1.0), (3, 1.0), (2, 2.0), (4, 1.0)]:
        report(f'uniform eta={eta}', *fam_uniform(n, eta), n)
    for n, d in [(1, 0.2), (1, 0.1), (2, 0.2)]:
        report(f'dilation d={d}', *fam_dilation(n, d), n)