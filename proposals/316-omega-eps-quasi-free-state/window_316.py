"""window_316.py - package 316, round 2. Within-class test of the growth.

Question. N1 of proposal-r1 computes ONE member of the manuscript's admissible
class: appH L2902 allows any real antisymmetric bounded Xi with
[Xi, 1_R(J)] = T_w for a bounded weight w on the crossing pairs, and the
package used the crossing weight w(y) = -1/2 (chi(y) - chi(y+m)) on ALL such
pairs. Does the growth under refinement come from the sharpness of 1_R, or from
the fact that in d=1 the crossing set itself has 2*m ~ 0.2*n elements?

This script stays INSIDE the class. 1_R remains the sharp projection, so
1_R T 1_R = 0 (appH L2765) still holds and [Xi, 1_R] = T_w is still an identity
(checked below, residual 0). The only change is the weight: w is restricted to
the crossing pairs whose midpoint lies within a FIXED PHYSICAL window of
delta around the boundary, and set to zero on the rest. This is still "a bounded
weight w on the crossing pairs" in the sense of appH L2902.

Counting. In d=1 the crossing pairs are those (y, y+m) straddling the boundary,
y in [n/2 - m, n/2), so about m = 0.1*n of them. With a fixed physical window
delta the weighted pairs number about 2*delta*n, which still grows linearly in n
provided 2*delta < 0.1. The script reports the actual count.

Run:  python window_316.py     (also works with python -I window_316.py)
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import numpy as np

from scale_316 import lap1, kron_list, shift_axis

B = 0.1
EPS = 0.3
NS = (32, 64, 128)
DELTAS = (None, 0.02, 0.005)   # None = all crossing pairs (the N1 computation)


def crossing_weight_window(n, m, delta):
    """w(y) = -1/2 (chi(y)-chi(y+m)) on crossing pairs with midpoint inside a
    physical window delta of the boundary at n/2; delta=None keeps all."""
    chi = np.zeros(n)
    chi[: n // 2] = 1.0
    w = np.zeros(n)
    cnt = 0
    for y in range(n - m):
        if chi[y] != chi[y + m]:
            if delta is None or abs(y + m / 2.0 - n / 2.0) <= delta * n:
                w[y] = -0.5 * (chi[y] - chi[y + m])
                cnt += 1
    return w, cnt


def run(d, n, m, eps, w):
    N = n ** d
    D = kron_list([lap1(n)] * d)
    ev, V = np.linalg.eigh(D)
    s = np.sqrt(ev)
    D12 = (V * s) @ V.T
    Dm12 = (V / s) @ V.T
    T = shift_axis(N, n, d, 0, m, w)
    chi = np.zeros(n)
    chi[: n // 2] = 1.0
    CH = np.diag(kron_list([chi] + [np.ones(n)] * (d - 1)))
    Xi = T @ CH - CH @ T
    comm = Xi @ CH - CH @ Xi
    nT = max(1e-30, float(np.max(np.abs(T))))
    resid = float(np.max(np.abs(comm - T))) / nT
    H = -1j * Xi
    lam, U = np.linalg.eigh(H)
    O = ((U * np.exp(1j * eps * lam)) @ U.conj().T).real
    beta = 0.5 * (O - D12 @ O @ Dm12)
    shale = float(np.real(np.trace(D12 @ beta.T @ Dm12 @ beta)))
    return shale, resid, float(np.max(np.abs(Xi + Xi.T)))


def main():
    print("B = %.3f  eps = %.2f  d = 1  sharp 1_R (INSIDE the appH L2902 class)"
          % (B, EPS))
    print("delta = fixed PHYSICAL window around the boundary; None = all crossing pairs\n")
    for delta in DELTAS:
        tag = "all pairs" if delta is None else "delta=%.3f" % delta
        print("--- weight restricted to %s ---" % tag)
        row = []
        for n in NS:
            m = max(1, int(round(B * n)))
            w, cnt = crossing_weight_window(n, m, delta)
            sh, res, anti = run(1, n, m, EPS, w)
            row.append((n, cnt, sh, res, anti))
            print("  n=%3d  m=%2d  weighted pairs=%4d  Shale=%.6g  "
                  "[Xi,1_R]-T_w rel=%.3g  antisym=%.1e" % (n, m, cnt, sh, res, anti))
        g = row[-1][2] / row[0][2]
        mono = all(row[i + 1][2] > row[i][2] for i in range(len(row) - 1))
        print("  growth factor n=%d -> n=%d : %.3f   monotone increasing: %s"
              % (NS[0], NS[-1], g, mono))


if __name__ == "__main__":
    main()