#!/usr/bin/env python3
"""Item 262: mutual information of a free scalar on a static slice, radial lattice (3+1), no UV regulator
other than the lattice, which MI does not need once delta >> a.

Hamiltonian per (l,m) for the static slice metric h = Om_r(r)^2 dr^2 + Om_t(r)^2 r^2 dOmega^2:
  H = 1/2 int dr [ p^2/(Om_r Om_t^2 r^2) + (Om_t^2 r^2/Om_r) u'^2 + Om_r l(l+1) u^2 + Om_r Om_t^2 r^2 (mu^2+E) u^2 ]
(phi = sum u_lm(r) Y_lm; flat case Om=1 is the standard radial chain).  Lattice a = 1, r_j = j, j = 1..N,
Dirichlet at j = 0 and j = N+1.  Region A = {j <= R - d/2}, B = {j >= R + d/2} (symmetric shell about R),
or the asymmetric shell A = {j <= R - d}, B = {j >= R} (teeth).

Checks (printed as PASS/FAIL lines):
  C1 flat scaling: at fixed d, I(R) = alpha R^2 + beta R + gamma ln R + c0; kappa_d = alpha d^2/(4 pi) is
     d-independent within lattice error, and beta/(alpha d) ~ 0 for the symmetric shell (no term linear in K).
  C2 teeth: asymmetric shell gives beta/(alpha d) ~ -1 (mid-surface radius R - d/2).
  C3 anisotropic lift: Om_r(R) != Om_t(R); ratio I_pert/I_flat at fixed chart width -> Om_t^2/Om_r^2
     (= A_G/delta_G^2 ratio), NOT Om_t^2 (area alone) nor 1 (chart).
  C4 endomorphism: a localised E(r) changes I by O(d^0): d^2 (I_E - I_0) -> 0 as d decreases relative to R.
Usage: python mi_radial_262.py [--quick]
"""
import sys
import numpy as np

QUICK = '--quick' in sys.argv


def chain(N, l, Om_r, Om_t, mu2=0.0, E=None):
    j = np.arange(1, N + 1, dtype=float)
    jh = np.arange(0, N + 1, dtype=float) + 0.5  # half sites 1/2 .. N+1/2
    m = Om_r(j) * Om_t(j) ** 2 * j ** 2
    k = Om_t(jh) ** 2 * jh ** 2 / Om_r(jh)
    V = Om_r(j) * l * (l + 1) + m * (mu2 + (E(j) if E is not None else 0.0))
    K = np.diag(k[:-1] + k[1:] + V) - np.diag(k[1:-1], 1) - np.diag(k[1:-1], -1)
    s = 1.0 / np.sqrt(m)
    W = (s[:, None] * K) * s[None, :]
    w, U = np.linalg.eigh(W)
    X = 0.5 * (U / np.sqrt(w)) @ U.T
    P = 0.5 * (U * np.sqrt(w)) @ U.T
    return X, P


def S_of(X, P, idx):
    if len(idx) == 0:
        return 0.0
    ev = np.linalg.eigvals(X[np.ix_(idx, idx)] @ P[np.ix_(idx, idx)]).real
    nu = np.sqrt(np.clip(ev, 0.25, None))
    a, b = nu + 0.5, nu - 0.5
    with np.errstate(divide='ignore', invalid='ignore'):
        t = a * np.log(a) - np.where(b > 1e-14, b * np.log(np.where(b > 1e-14, b, 1.0)), 0.0)
    return float(t.sum())


def MI(R, d, N, Om_r, Om_t, mu2=0.0, E=None, asym=False, lmax=None, tol=1e-9):
    if asym:
        A = [j - 1 for j in range(1, N + 1) if j <= R - d]
        B = [j - 1 for j in range(1, N + 1) if j >= R]
    else:
        A = [j - 1 for j in range(1, N + 1) if j <= R - d / 2]
        B = [j - 1 for j in range(1, N + 1) if j >= R + d / 2]
    AB = A + B
    tot, l = 0.0, 0
    lmax = lmax or 4000
    while l <= lmax:
        X, P = chain(N, l, Om_r, Om_t, mu2, E)
        Il = S_of(X, P, A) + S_of(X, P, B) - S_of(X, P, AB)
        tot += (2 * l + 1) * Il
        if l > 5 and (2 * l + 1) * abs(Il) < tol * max(abs(tot), 1e-12):
            break
        l += 1
    return tot


one = lambda r: np.ones_like(r)


def fit_R(Rs, Is, d):
    Rs = np.asarray(Rs, float)
    M = np.vstack([Rs ** 2, Rs, np.log(Rs), np.ones_like(Rs)]).T
    coef, *_ = np.linalg.lstsq(M, np.asarray(Is), rcond=None)
    return coef


def main():
    mu2 = 1e-4
    out = []
    ds = [4, 6, 8] if QUICK else [4, 6, 8, 10]
    Rs = [24, 32, 40, 48, 56] if QUICK else [24, 32, 40, 48, 56, 64, 72]
    kap = {}
    print('# C1/C2 flat radial lattice, mu^2 = %g' % mu2)
    for d in ds:
        Is, Ia = [], []
        for R in Rs:
            N = int(R + 60 + 4 * d)
            Is.append(MI(R, d, N, one, one, mu2))
            Ia.append(MI(R, d, N, one, one, mu2, asym=True))
        a, b, g, c0 = fit_R(Rs, Is, d)
        aa, ba, ga, ca = fit_R(Rs, Ia, d)
        kap[d] = a * d ** 2 / (4 * np.pi)
        print('d=%2d  sym: kappa_d=%.5f  beta/(alpha d)=%+.4f  gamma=%+.4f | asym: kappa_d=%.5f beta/(alpha d)=%+.4f'
              % (d, kap[d], b / (a * d), g, aa * d ** 2 / (4 * np.pi), ba / (aa * d)))
        out.append((d, kap[d], b / (a * d), ba / (aa * d)))
    kv = np.array([kap[d] for d in ds])
    # lattice width: the entangling surfaces sit half a site outside the last/first site, delta_eff = d - c;
    # fit alpha = 4 pi kappa / (d - c)^p and report p (must be ~2) and the spread of kappa at the fitted c
    best = None
    for c in np.linspace(0.0, 2.0, 2001):
        y = np.log(kv) - 2 * np.log(np.array(ds, float)) + 2 * np.log(np.array(ds, float) - c)
        r = np.ptp(y)
        if best is None or r < best[0]:
            best = (r, c)
    c = best[1]
    de = np.array(ds, float) - c
    kc = kv * (de / np.array(ds, float)) ** 2
    p = -np.polyfit(np.log(de), np.log(kv / np.array(ds, float) ** 2), 1)[0]
    spread = (kc.max() - kc.min()) / kc.mean()
    print('kappa_d (nominal d) values', ' '.join('%.5f' % x for x in kv))
    print('fitted offset c = %.3f (delta_eff = d - c); kappa at delta_eff:' % c, ' '.join('%.5f' % x for x in kc),
          ' mean %.5f  relative spread %.4f ; power of delta_eff in alpha: -%.3f' % (kc.mean(), spread, p))
    print('C1b offset c within [0.5, 1.5] (half a site on each side): %s' % ('PASS' if 0.5 <= c <= 1.5 else 'FAIL'))
    print('C1c alpha ~ delta_eff^-p with |p - 2| < 0.05: %s' % ('PASS' if abs(p - 2) < 0.05 else 'FAIL'))
    sym_ok = all(abs(o[2]) < 0.15 for o in out)
    asym_ok = all(abs(o[3] + 1) < 0.25 for o in out)
    print('C1 kappa at delta_eff d-independent within 2%%: %s' % ('PASS' if spread < 0.02 else 'FAIL'))
    print('C1 symmetric shell |beta/(alpha d)| < 0.15 (no term linear in K): %s' % ('PASS' if sym_ok else 'FAIL'))
    print('C2 teeth: asymmetric shell beta/(alpha d) within 0.25 of -1: %s' % ('PASS' if asym_ok else 'FAIL'))

    # C3 anisotropic lift at R = 48, perturbation centred at R, width w
    R, w, eps = 48, 24.0, 0.25
    Om_r = lambda r: 1.0 + eps * np.exp(-((r - R) / w) ** 2)
    Om_t = lambda r: 1.0 - 0.6 * eps * np.exp(-((r - R) / w) ** 2)
    pred_full = (Om_t(np.array([R]))[0] / Om_r(np.array([R]))[0]) ** 2
    pred_area = Om_t(np.array([R]))[0] ** 2
    print('# C3 anisotropic lift, R=%d, w=%g, Om_r(R)=%.4f, Om_t(R)=%.4f' % (R, w, Om_r(np.array([R]))[0], Om_t(np.array([R]))[0]))
    print('   predicted ratio A_G/delta_G^2 : %.4f ; area-only : %.4f ; chart : 1' % (pred_full, pred_area))
    rats = []
    for d in ([4, 6, 8] if QUICK else [4, 6, 8, 10]):
        N = int(R + 60 + 4 * d)
        I0 = MI(R, d, N, one, one, mu2)
        I1 = MI(R, d, N, Om_r, Om_t, mu2)
        rats.append(I1 / I0)
        print('   d=%2d  I_flat=%.5f  I_pert=%.5f  ratio=%.4f' % (d, I0, I1, I1 / I0))
    rr = rats[0]
    ok3 = abs(rr - pred_full) < 0.25 * abs(pred_full - pred_area) and abs(rr - pred_full) < abs(rr - pred_area)
    print('C3 ratio at smallest d closer to A_G/delta_G^2 than to area-only or chart: %s' % (
        'PASS' if ok3 and abs(rr - pred_full) < abs(rr - 1) else 'FAIL'))
    # C4 endomorphism: weak localised E near R (E d^2 << 1), same flat metric; the change of I is of
    # dimension two (O(E d^0) up to logs), so its ratio to I ~ d^-2 must fall roughly like d_eff^2
    E = lambda r: 0.002 * np.exp(-((r - R) / 12.0) ** 2)
    print('# C4 endomorphism E = 0.002 exp(-((r-R)/12)^2)')
    vals = []
    for d in ([4, 6, 8] if QUICK else [4, 6, 8, 10]):
        N = int(R + 60 + 4 * d)
        I0 = MI(R, d, N, one, one, mu2)
        IE = MI(R, d, N, one, one, mu2, E=E)
        vals.append((d, I0, IE, (IE - I0) / I0))
        print('   d=%2d  I_0=%.5f  I_E=%.5f  rel.change=%+.6f' % (d, I0, IE, (IE - I0) / I0))
    de = np.array([v[0] for v in vals], float) - c
    dI = np.array([v[2] - v[1] for v in vals])
    I0v = np.array([v[1] for v in vals])
    M = np.vstack([de ** -2, np.log(de), np.ones_like(de)]).T
    a_E, b_E, c_E = np.linalg.lstsq(M, dI, rcond=None)[0]
    a_0 = np.linalg.lstsq(M, I0v, rcond=None)[0][0]
    print('   fit dI = a/delta^2 + b ln delta + c :  a = %+.4f, b = %+.4f ; area coefficient of I_0: a_0 = %.3f ; a/a_0 = %+.4f'
          % (a_E, b_E, a_0, a_E / a_0))
    # teeth for the C4 fit: the anisotropic metric change of C3 does change the delta^-2 coefficient
    dIm = []
    for d in ([4, 6, 8] if QUICK else [4, 6, 8, 10]):
        N = int(R + 60 + 4 * d)
        dIm.append(MI(R, d, N, Om_r, Om_t, mu2) - MI(R, d, N, one, one, mu2))
    a_m = np.linalg.lstsq(M, np.array(dIm), rcond=None)[0][0]
    print('   teeth: same fit for the C3 metric change: a/a_0 = %+.4f (predicted %+.4f)' % (a_m / a_0, pred_full - 1))
    print('C4 E leaves the delta^-2 coefficient unchanged (|a_E/a_0| < 5%% of the metric teeth |a_m/a_0|): %s'
          % ('PASS' if abs(a_E / a_0) < 0.05 * abs(a_m / a_0) else 'FAIL'))
    print('C4-teeth the fit detects a delta^-2 change when there is one (|a/a_0 - pred| < 0.02): %s'
          % ('PASS' if abs(a_m / a_0 - (pred_full - 1)) < 0.02 else 'FAIL'))

if __name__ == '__main__':
    main()
