"""Parameter-dependence checks for package 316 (working file).

(1) eps-dependence of the Shale sum: is it quadratic in eps for small eps, and
    does it grow for every eps != 0?
(2) robustness of the divergence to a smoothed region function chi (the sharp
    1_R(J) of the cut is replaced by a smooth ramp of width s sites).

NOTE (round 2). Part (2) smooths in SITES, at d=3, n=8 only, and does not hold
a physical width fixed. It is NOT the evidence for the smoothing statement of
proposal-r1 N2; that is `smooth_316.py`, which holds the physical width fixed
and reproduces the sharp baseline. This file is kept as it was run in round 1.
"""
import os
import sys

# `python -I dep_316.py` does not put the script directory on sys.path; add it
# so the documented command and the -I form both work.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import numpy as np
from scale_316 import lap1, kron_list, shift_axis, chi_axis, kappa_axis

EPS_LIST = (0.05, 0.1, 0.3, 1.0)


def chi_smooth(n, frac=0.5, s=1.0):
    """chi(y) = 1 for y < frac*n, ramping to 0 over s sites."""
    v = np.zeros(n)
    y0 = frac * n
    for y in range(n):
        t = (y0 - y) / max(s, 1e-12)
        v[y] = 1.0 / (1.0 + np.exp(-6.0 * t)) if s > 0 else (1.0 if y < y0 else 0.0)
    return v


def shale_for(d, n, m, eps, chi_vec, w):
    N = n ** d
    D = kron_list([lap1(n)] * d)
    ev, V = np.linalg.eigh(D)
    s = np.sqrt(ev)
    D12 = (V * s) @ V.T
    Dm12 = (V / s) @ V.T
    T = shift_axis(N, n, d, 0, m, w)
    CH = np.diag(kron_list([chi_vec] + [np.ones(n)] * (d - 1)))
    Xi = T @ CH - CH @ T
    H = -1j * Xi
    lam, U = np.linalg.eigh(H)
    O = ((U * np.exp(1j * eps * lam)) @ U.conj().T).real
    beta = 0.5 * (O - D12 @ O @ Dm12)
    return float(np.real(np.trace(D12 @ beta.T @ Dm12 @ beta)))


def main():
    b = 0.1
    print("--- eps dependence, sharp chi ---")
    for d, n in ((1, 64), (3, 8)):
        m = max(1, int(round(b * n)))
        chi_vec = np.zeros(n)
        chi_vec[: n // 2] = 1.0
        w = kappa_axis(n, 0, m, chi_vec)
        for eps in EPS_LIST:
            print("d=%d n=%d eps=%.2f shale=%.6g" %
                  (d, n, eps, shale_for(d, n, m, eps, chi_vec, w)))
    print("--- smoothed chi, d=3 n=8, eps=0.3 (widths in SITES) ---")
    n = 8
    m = max(1, int(round(b * n)))
    for s in (0.0, 1.0, 2.0):
        cv = chi_smooth(n, 0.5, s) if s > 0 else None
        if cv is None:
            cv = np.zeros(n)
            cv[: n // 2] = 1.0
        # weight from the same crossing rule
        w = np.zeros(n)
        for y in range(n - m):
            if abs(cv[y] - cv[y + m]) > 1e-9:
                w[y] = -0.5 * (cv[y] - cv[y + m])
        print("smooth width s=%.1f  shale=%.6g" % (s, shale_for(3, n, m, 0.3, cv, w)))


if __name__ == "__main__":
    main()