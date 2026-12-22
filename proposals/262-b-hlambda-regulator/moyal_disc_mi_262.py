#!/usr/bin/env python3
"""Item 262: matrix-basis blocks on the Moyal plane - entropy (extensive) versus mutual information at fixed
separation (perimeter law, converging to the commutative value as theta/delta^2 -> 0).

Moyal plane [x3,x4] = i theta, a = (x3 + i x4)/sqrt(2 theta).  For matrices f,
  theta * (-Delta f)_{mn} = (2m+2n+2) f_mn - 2 sqrt((m+1)(n+1)) f_{m+1,n+1} - 2 sqrt(mn) f_{m-1,n-1}
(checked symbolically below on f = x3^2, x3 x4).  -Delta conserves alpha = m - n; each alpha >= 1 gives two identical
real chains (Re, Im of phi_{n+alpha,n}), alpha = 0 one.  Gaussian ground state of
H = 1/2 Tr(pi^2 + phi(-Delta + mu^2) phi), Nmax x Nmax matrices (chains of Nmax - alpha sites).
Blocks: A = Q_M phi Q_M (m,n < M), B = Qbar_M' phi Qbar_M' (m,n >= M').  Per chain: A = {n < M - alpha},
B = {n >= M'} (n the smaller index).  Q_M has symbol radius r_M = sqrt(2 theta M).
Comparison: commutative 2+1 free field of mass mu on a polar lattice (spacing h, extrapolated h -> 0) with
disc radius r_A = sqrt(2 theta M) and exterior radius r_B = sqrt(2 theta M').
Usage: python moyal_disc_mi_262.py [--quick]
"""
import sys
import numpy as np
import sympy as sp
from scipy.linalg import eigh_tridiagonal

QUICK = '--quick' in sys.argv
theta = 0.5
mu2 = 0.01


def check_laplacian_formula():
    # symbolic check of the matrix-basis Laplacian on truncated oscillators (interior matrix elements)
    n = 12
    a = sp.zeros(n, n)
    for k in range(n - 1):
        a[k, k + 1] = sp.sqrt(k + 1)
    ad = a.T
    th = sp.Symbol('theta', positive=True)
    x3 = sp.sqrt(th / 2) * (a + ad)
    x4 = -sp.I * sp.sqrt(th / 2) * (a - ad)
    ok = True
    for f, lap in ((x3 * x3, -2 * sp.eye(n)), (x3 * x4 + x4 * x3, sp.zeros(n, n))):  # -Delta(x3^2) = -2
        lhs = (a * (ad * f - f * ad) - (ad * f - f * ad) * a + ad * (a * f - f * a) - (a * f - f * a) * ad) / th
        for m in range(n - 3):
            for k in range(n - 3):
                v = 0
                for (dm, dn, c) in ((0, 0, 2 * m + 2 * k + 2), (1, 1, -2 * sp.sqrt((m + 1) * (k + 1))), (-1, -1, -2 * sp.sqrt(m * k))):
                    if 0 <= m + dm < n and 0 <= k + dn < n:
                        v += c * f[m + dm, k + dn]
                v = sp.simplify(v / th - lhs[m, k])
                if v != 0:
                    ok = False
                if sp.simplify(lhs[m, k] - lap[m, k]) != 0:
                    ok = False
    return ok


def gs_XP(K):
    w, U = eigh_tridiagonal(np.diag(K).copy(), np.diag(K, 1).copy())
    return 0.5 * (U / np.sqrt(w)) @ U.T, 0.5 * (U * np.sqrt(w)) @ U.T


def S_sub(X, P, idx):
    if len(idx) == 0:
        return 0.0
    ev = np.linalg.eigvals(X[np.ix_(idx, idx)] @ P[np.ix_(idx, idx)]).real
    nu = np.sqrt(np.clip(ev, 0.25, None))
    a, b = nu + 0.5, nu - 0.5
    bl = np.where(b > 1e-14, b * np.log(np.where(b > 1e-14, b, 1.0)), 0.0)
    return float((a * np.log(a) - bl).sum())


def moyal_chain(alpha, Nmax, m2=None):
    L = Nmax - alpha
    n = np.arange(L, dtype=float)
    diag = (2 * (2 * n + alpha + 1)) / theta + (mu2 if m2 is None else m2)
    off = -2 * np.sqrt((n[:-1] + 1) * (n[:-1] + alpha + 1)) / theta
    return np.diag(diag) + np.diag(off, 1) + np.diag(off, -1)


def moyal_blocks(M, Mp, Nmax, want_S=False, tol=1e-10, m2=None):
    I, SA, alpha = 0.0, 0.0, 0
    while alpha < Nmax - Mp - 5:
        X, P = gs_XP(moyal_chain(alpha, Nmax, m2))
        A = list(range(max(M - alpha, 0)))
        B = list(range(Mp, Nmax - alpha))
        sA = S_sub(X, P, A)
        Ia = sA + S_sub(X, P, B) - S_sub(X, P, A + B)
        mult = 1 if alpha == 0 else 2
        I += mult * Ia
        SA += mult * sA
        if want_S:
            if alpha >= M:
                break
        elif alpha > 5 and mult * abs(Ia) < tol * max(I, 1e-12):
            break
        alpha += 1
    return I, SA


def polar_MI(rA, rB, h, Rmax, tol=1e-10):
    N = int(round(Rmax / h))
    r = h * np.arange(1, N + 1)
    rh = h * (np.arange(0, N + 1) + 0.5)
    A = [i for i in range(N) if r[i] <= rA + 1e-9]
    B = [i for i in range(N) if r[i] >= rB - 1e-9]
    I, alpha = 0.0, 0
    while True:
        m = r
        V = alpha ** 2 / r + mu2 * r
        K = np.diag(rh[:-1] / h ** 2 + rh[1:] / h ** 2 + V) - np.diag(rh[1:-1] / h ** 2, 1) - np.diag(rh[1:-1] / h ** 2, -1)
        s = 1 / np.sqrt(m)
        X, P = gs_XP((s[:, None] * K) * s[None, :])
        Ia = S_sub(X, P, A) + S_sub(X, P, B) - S_sub(X, P, A + B)
        mult = 1 if alpha == 0 else 2
        I += mult * Ia
        if alpha > 3 and mult * abs(Ia) < tol * I:
            break
        alpha += 1
    return I


def main():
    print('L0 matrix-basis Laplacian formula (symbolic, interior elements): %s' % ('PASS' if check_laplacian_formula() else 'FAIL'))
    # E1 entropy of the in-in block alone: extensive (reproduces the integrated disc numbers' behaviour)
    Nmax = 1600
    Ms = [16, 32] if QUICK else [16, 32, 64]
    print('# E1 S(Q_M phi Q_M), Nmax=%d, theta = 1/2; item-258 normalisation (its chain = 1/4 of this one, so its mu^2=0.01 is 0.04 here)' % Nmax)
    SM = []
    for M in Ms:
        _, SA = moyal_blocks(M, M + 1, Nmax, want_S=True, m2=0.04)
        SM.append(SA / M)
        print('   M=%4d  S/M = %.3f' % (M, SA / M))
    ref = {16: 0.443, 32: 0.451, 64: 0.456}
    ok1 = all(abs(round(SM[i], 3) - ref[M]) < 1e-9 for i, M in enumerate(Ms))
    print('E1 S/M reproduces the integrated disc values (0.443, 0.451, 0.456 at M=16,32,64) to 3 decimals: %s' % ('PASS' if ok1 else 'FAIL'))
    # E2 MI at fixed chart separation delta between Q_M and Qbar_M'
    print('# E2 MI(Q_M phi Q_M : Qbar_M\' phi Qbar_M\') at fixed separation; compare commutative disc MI')
    res = []
    deltas = [1.0, 2.0] if QUICK else [1.0, 2.0, 3.0]
    Mlist = [64, 144] if QUICK else [64, 144]
    hs = [0.1, 0.05, 0.025]
    for delta in deltas:
        for M in Mlist:
            rA = np.sqrt(2 * theta * M)
            Mp = int(round((rA + delta) ** 2 / (2 * theta)))
            rB = np.sqrt(2 * theta * Mp)
            Nm = Mp + 900
            Ib, _ = moyal_blocks(M, Mp, Nm)
            Rmax = rB + 15.0
            Ich = [polar_MI(rA, rB, h, Rmax) for h in hs]
            Ic = np.polyval(np.polyfit(hs, Ich, 2), 0.0)  # quadratic extrapolation h -> 0
            res.append((delta, M, rA, rB - rA, Ib, Ic))
            print('   delta=%.1f M=%4d r_A=%6.3f d_true=%.4f  I_block=%.5f  I_comm(h->0)=%.5f [h=.1,.05,.025: %s]  ratio=%.4f  theta/d^2=%.3f'
                  % (delta, M, rA, rB - rA, Ib, Ic, ' '.join('%.5f' % x for x in Ich), Ib / Ic, theta / (rB - rA) ** 2))
    # perimeter law: at fixed delta, I_block / r_A is ~ constant (not ~ r_A as an extensive law would give)
    ok_per = True
    for delta in deltas:
        rows = [x for x in res if x[0] == delta]
        sl = np.polyfit(np.log([x[2] for x in rows]), np.log([x[4] for x in rows]), 1)[0]
        print('   delta=%.1f: slope d ln I_block / d ln r_A = %.3f (perimeter law 1, extensive 2)' % (delta, sl))
        ok_per &= abs(sl - 1) < 0.15
    print('E2 block MI obeys the perimeter law at fixed separation (|slope - 1| < 0.15): %s' % ('PASS' if ok_per else 'FAIL'))
    # convergence to the commutative (Jordan) value as theta/delta^2 decreases, at each M
    ok3 = True
    for M in Mlist:
        rows = sorted([x for x in res if x[1] == M], key=lambda x: x[0])
        devs = np.array([abs(x[4] / x[5] - 1) for x in rows])
        tq = np.array([theta / x[3] ** 2 for x in rows])
        p = np.polyfit(np.log(tq), np.log(devs), 1)[0]
        print('   M=%d: |I_block/I_comm - 1| = %s at theta/d^2 = %s ; power p in dev ~ (theta/d^2)^p: %.3f'
              % (M, ' '.join('%.4f' % d for d in devs), ' '.join('%.3f' % t for t in tq), p))
        ok3 &= bool(np.all(np.diff(devs) < 0)) and p > 0.3
    print('E3 block MI -> commutative MI as theta/delta^2 -> 0 (deviation monotone decreasing, power > 0.3): %s'
          % ('PASS' if ok3 else 'FAIL'))
    print('E3b block MI <= commutative MI (cf. the planar monotonicity of the Jordan comparison): %s'
          % ('PASS' if all(x[4] <= x[5] * 1.005 for x in res) else 'FAIL'))


if __name__ == '__main__':
    main()
