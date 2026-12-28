"""smooth_316.py - package 316, round 2. N2 evidence.

Question. The bounded negative N1 of proposal-r1 is computed with the SHARP
region projection 1_R. Does replacing it by a region function of fixed PHYSICAL
width reduce the Shale sum, and does monotonicity under refinement survive?

Method. Everything is the package-316 construction, unchanged except the region
function:
  lattice           d-dimensional box, n sites per axis, spacing 1/n, physical box 1
  pair separation   m = max(1, round(B*n)) with B = 0.1  (so |b| = m/n ~ B in d=1)
  region function   chi: sharp (0/1) or a linear ramp of physical width W, i.e.
                    W*n sites, centred on the same cut as the sharp case
  weight            w(y) = -1/2 (chi(y) - chi(y+m)) on pairs with chi(y) != chi(y+m)
                    (the manuscript's crossing weight; dep_316.py's threshold rule)
  deformation       Xi = [T_w, diag(chi)],  T_w the symmetric shift with weight w
  state             O = expm(eps*Xi),  beta = 1/2 (O - D^1/2 O D^-1/2)
  Shale sum         Tr( D^1/2 beta^T D^-1/2 beta )   (= <N>, verify_316.py P4)

Reported for every width:
  (a) the Shale sum at n = 32, 64, 128 and the growth factor over that range;
  (b) the residual of the identity [Xi, diag(chi)] = T_w, normalised by ||T_w||.
      For the sharp projection this is an identity (verify_316.py P1). For a
      ramp it is NOT expected to hold, because 1_R T 1_R = 0 (appH L2765) needs
      1_R to be a projection; (b) measures how far the smoothed computation sits
      outside the manuscript's own hypothesis class.

Self-check. The W = 0 column must reproduce the sharp table of proposal-r1
section 5 (d=1: 0.0386, 0.0538, 0.0711 at n = 32, 64, 128). If it does not, the
harness is wrong and no other column may be quoted.

Run:  python smooth_316.py        (also works with python -I smooth_316.py)
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import numpy as np

from scale_316 import lap1, kron_list, shift_axis

B = 0.1
EPS = 0.3
NS = (32, 64, 128)
WIDTHS = (0.0, 0.05, 0.10, 0.20)
THRESH = 1e-9


def chi_region(n, W, frac=0.5):
    """Region function on n sites: sharp (W=0) or a linear ramp of W*n sites."""
    v = np.zeros(n)
    s = W * n
    y0 = frac * n
    if s <= 0.0:
        v[: n // 2] = 1.0
        return v
    y1, y2 = y0 - s / 2.0, y0 + s / 2.0
    for y in range(n):
        if y <= y1:
            v[y] = 1.0
        elif y >= y2:
            v[y] = 0.0
        else:
            v[y] = (y2 - y) / (y2 - y1)
    return np.clip(v, 0.0, 1.0)


def crossing_weight(n, m, chi_vec):
    """w(y) = -1/2 (chi(y) - chi(y+m)) on crossing pairs (dep_316.py rule)."""
    w = np.zeros(n)
    for y in range(n - m):
        if abs(chi_vec[y] - chi_vec[y + m]) > THRESH:
            w[y] = -0.5 * (chi_vec[y] - chi_vec[y + m])
    return w


def shale_and_residual(d, n, m, eps, chi_vec):
    N = n ** d
    D = kron_list([lap1(n)] * d)
    ev, V = np.linalg.eigh(D)
    s = np.sqrt(ev)
    D12 = (V * s) @ V.T
    Dm12 = (V / s) @ V.T

    w = crossing_weight(n, m, chi_vec)
    T = shift_axis(N, n, d, 0, m, w)
    CH = np.diag(kron_list([chi_vec] + [np.ones(n)] * (d - 1)))
    Xi = T @ CH - CH @ T
    H = -1j * Xi
    lam, U = np.linalg.eigh(H)
    O = ((U * np.exp(1j * eps * lam)) @ U.conj().T).real

    beta = 0.5 * (O - D12 @ O @ Dm12)
    shale = float(np.real(np.trace(D12 @ beta.T @ Dm12 @ beta)))

    comm = Xi @ CH - CH @ Xi
    nT = max(1e-30, float(np.max(np.abs(T))))
    resid = float(np.max(np.abs(comm - T))) / nT
    return shale, resid, float(np.max(np.abs(Xi + Xi.T)))


def main():
    print("B = %.3f  eps = %.2f  d = 1  (physical box 1, spacing 1/n)" % (B, EPS))
    print("widths are PHYSICAL (ramp spans W*n sites)\n")
    table = {}
    for W in WIDTHS:
        row = []
        for n in NS:
            m = max(1, int(round(B * n)))
            cv = chi_region(n, W)
            sh, res, anti = shale_and_residual(1, n, m, EPS, cv)
            row.append((n, m, sh, res, anti))
        table[W] = row
        tag = "sharp" if W == 0.0 else "W=%.2f" % W
        print("--- %s ---" % tag)
        for n, m, sh, res, anti in row:
            print("  n=%3d  m=%2d  |b|=m/n=%.4f  sites-per-ramp=%5.1f  "
                  "Shale=%.6g  [Xi,chi]-T_w rel=%.3g  antisym=%.1e"
                  % (n, m, m / n, W * n, sh, res, anti))
        g = row[-1][2] / row[0][2]
        mono = all(row[i + 1][2] > row[i][2] for i in range(len(row) - 1))
        print("  growth factor n=%d -> n=%d : %.3f   monotone increasing: %s"
              % (NS[0], NS[-1], g, mono))
    print("\n--- prefactor reduction against sharp, at fixed physical width ---")
    for n in NS:
        base = table[0.0][[r[0] for r in table[0.0]].index(n)][2]
        out = []
        for W in WIDTHS[1:]:
            v = table[W][[r[0] for r in table[W]].index(n)][2]
            out.append("W=%.2f: %.6g (x%.3f smaller)" % (W, v, base / v))
        print("  n=%3d sharp=%.6g   %s" % (n, base, ";  ".join(out)))


if __name__ == "__main__":
    main()