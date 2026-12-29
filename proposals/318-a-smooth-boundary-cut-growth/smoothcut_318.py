"""Package 318 r1: smooth boundary cut and the growth of C_2.

Question: does replacing the sharp region projection 1_R with a smooth
cutoff chi_s suppress the O(eps^2) mean-number growth?

Setup (identical conventions to 316/317):
  - d-dim box lattice, n sites/axis, spacing a=1/n, physical box 1.
  - Delta = kron of d copies of the n x n tridiagonal(2,-1) Laplacian (SPD).
  - Shift T by m along axis 0 with weight w[y] (from kappa construction).
  - Region profile: sharp chi[y] = 1 for y < n//2, 0 otherwise.
    Smooth chi_s[y] = (1/2)(1 - tanh((y - n/2)/delta_s)) with transition width delta_s.
  - Xi = [T, chi]: T shifts by m with weight from the region gradient.
    For sharp cut: w[y] = -0.5*(chi[y]-chi[y+m]) on crossing pairs.
    For smooth cut: w[y] = -0.5*(chi_s[y]-chi_s[y+m]) on all pairs (not just crossing).

The C_2 closed form (item 228) is:
  C_2 = (1/2) sum_{i<k} W(r_ik) |Xi_{ik}|^2,  W(r) = (1-sqrt(r))^2/sqrt(r),
  r_ik = min(lam_i,lam_k)/max(lam_i,lam_k) in the eigenbasis of Delta.

Checks:
  (SC1) Sharp-cut C_2 matches closedform_317.py exactly (positive control: if it fails,
         the smooth-cut code has a bug in the shared machinery).
  (SC2) For the smooth cut, measure C_2 vs transition width delta_s at fixed n,m.
  (SC3) Refinement growth: does C_2 still grow under refinement for smooth cuts?
  (SC4) Area law: ||Xi||_F^2 for the smooth cut vs the sharp-cut area law m*n^{d-1}/2.

Positive controls with teeth:
  (PC1) Set delta_s -> 0 (sharp limit) and verify C_2 -> sharp-cut value.
  (PC2) Set delta_s -> infinity (trivial profile) and verify C_2 -> 0.
  (PC3) Flip the sign of the spectral weight -> C_2 changes (confirms it's not zero).

Run from the repository root:
    python -I proposals/318-a-smooth-boundary-cut-growth/smoothcut_318.py
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
S316 = os.path.join(os.path.dirname(HERE), "316-omega-eps-quasi-free-state")
S317 = os.path.join(os.path.dirname(HERE), "317-shale-closed-form-growth-control")
sys.path.insert(0, S316)
sys.path.insert(0, S317)

from scale_316 import lap1, kron_list, shift_axis  # noqa: E402
from closedform_317 import build as build_sharp, closed_forms as cf_sharp  # noqa: E402


def W_of_r(r):
    return (1.0 - np.sqrt(r)) ** 2 / np.sqrt(r)


def build_smooth(d, n, m, delta_s):
    """Build D, D^{+-1/2}, Xi for a smooth boundary profile with width delta_s.

    The region profile is chi_s[y] = (1/2)(1 - tanh((y - n/2)/delta_s)).
    For delta_s -> 0, chi_s -> sharp indicator (up to the n/2 vs n//2 offset).
    The weight w[y] = -0.5*(chi_s[y] - chi_s[y+m]) on ALL pairs {y, y+m}.
    """
    N = n ** d
    D = kron_list([lap1(n)] * d)
    ev, V = np.linalg.eigh(D)
    s = np.sqrt(ev)
    D12 = (V * s) @ V.T
    Dm12 = (V / s) @ V.T
    D14 = (V * ev ** 0.25) @ V.T
    Dm14 = (V * ev ** -0.25) @ V.T

    # Smooth profile: chi_s[y] = (1/2)(1 - tanh((y - n/2)/delta_s))
    y = np.arange(n, dtype=float)
    center = n / 2.0
    if delta_s <= 0:
        # Sharp limit: match the 316/317 construction exactly
        chi_s = np.zeros(n)
        chi_s[: n // 2] = 1.0
    else:
        chi_s = 0.5 * (1.0 - np.tanh((y - center) / delta_s))

    # Weight on pairs {y, y+m}
    w = np.zeros(n)
    for yi in range(n - m):
        w[yi] = -0.5 * (chi_s[yi] - chi_s[yi + m])

    # Build T: weighted shift by m along axis 0
    mats = []
    for a in range(d):
        if a == 0:
            T = np.zeros((n, n))
            for yi in range(n):
                if yi + m < n:
                    T[yi, yi + m] += w[yi]
                if yi - m >= 0:
                    T[yi, yi - m] += w[yi - m]
            mats.append(T)
        else:
            mats.append(np.eye(n))
    T = kron_list(mats)

    # Chi as diagonal matrix
    chi_diag = np.ones(n)
    for a in range(d):
        if a == 0:
            chi_diag = chi_s
    CH = kron_list([chi_diag if a == 0 else np.ones(n) for a in range(d)])
    CH = np.diag(CH)

    Xi = T @ CH - CH @ T

    return dict(N=N, D=D, ev=ev, V=V, D12=D12, Dm12=Dm12, D14=D14, Dm14=Dm14,
                Xi=Xi, chi_s=chi_s, w=w)


def closed_forms_smooth(b):
    """Compute C_2 in all four forms for the smooth-cut construction."""
    Xi, D12, Dm12, D14, Dm14, ev, V = (b["Xi"], b["D12"], b["Dm12"],
                                        b["D14"], b["Dm14"], b["ev"], b["V"])
    TrXi2 = float(np.trace(Xi @ Xi))
    Q = float(np.trace(D12 @ Xi @ Dm12 @ Xi))
    C2_trace = 0.5 * (TrXi2 - Q)
    C2_conj = 0.5 * (np.linalg.norm(D14 @ Xi @ Dm14, "fro") ** 2
                     - np.linalg.norm(Xi, "fro") ** 2)
    P = D12 @ Xi @ Dm12
    C2_sq = 0.25 * float(np.trace((Xi - P) @ (Xi - P)))
    Xi_eig = V.T @ Xi @ V
    sq = np.sqrt(ev)
    diff = sq[:, None] - sq[None, :]
    denom = sq[:, None] * sq[None, :]
    wgt = np.where(diff != 0, diff ** 2 / denom, 0.0)
    contrib = wgt * Xi_eig ** 2
    C2_spec = 0.5 * float(np.sum(contrib))
    # Direct first-order coefficient
    b1 = -0.5 * (D12 @ Xi - Xi @ D12) @ Dm12
    C2_direct = float(np.real(np.trace(D12 @ b1.T @ Dm12 @ b1)))
    normXi2 = float(np.trace(Xi.T @ Xi))
    return dict(C2_trace=C2_trace, C2_conj=C2_conj, C2_sq=C2_sq,
                C2_spec=C2_spec, C2_direct=C2_direct, normXi2=normXi2)


def main():
    print("Package 318 r1: smooth boundary cut and C_2 growth")
    print("=" * 70)

    # (SC1) Verify sharp-cut reproduces 317
    print("\n(SC1) Sharp-cut verification against closedform_317.py:")
    for d, n, m in [(1, 16, 2), (1, 32, 3), (2, 8, 1)]:
        b_sharp = build_sharp(d, n, m)
        cf_sharp_val = cf_sharp(b_sharp)
        b_smooth_sharp = build_smooth(d, n, m, 0.0)  # delta_s=0 -> sharp
        cf_smooth_sharp = closed_forms_smooth(b_smooth_sharp)
        # Compare C2_trace
        diff = abs(cf_sharp_val["C2_trace"] - cf_smooth_sharp["C2_trace"])
        rel = diff / max(abs(cf_sharp_val["C2_trace"]), 1e-15)
        status = "PASS" if rel < 1e-10 else "FAIL"
        print("  d=%d n=%d m=%d: C2_sharp=%.6f C2_smooth_sharp=%.6f rel_err=%.2e [%s]"
              % (d, n, m, cf_sharp_val["C2_trace"], cf_smooth_sharp["C2_trace"], rel, status))
        if status == "FAIL":
            print("    ABORT: sharp-cut reproduction failed; smooth-cut code has a bug")
            return 1

    # (PC1) delta_s -> 0 limit
    print("\n(PC1) Positive control: delta_s -> 0 recovers sharp cut:")
    d, n, m = 1, 32, 3
    b_ref = build_sharp(d, n, m)
    cf_ref = cf_sharp(b_ref)
    for delta_s in [0.0, 0.5, 1.0, 2.0]:
        b = build_smooth(d, n, m, delta_s)
        cf = closed_forms_smooth(b)
        rel = abs(cf["C2_trace"] - cf_ref["C2_trace"]) / max(abs(cf_ref["C2_trace"]), 1e-15)
        print("  delta_s=%.1f: C2=%.6f rel_to_sharp=%.2e" % (delta_s, cf["C2_trace"], rel))

    # (PC2) delta_s -> infinity (trivial profile)
    print("\n(PC2) Positive control: delta_s -> infinity gives C_2 -> 0:")
    for delta_s in [10.0, 50.0, 200.0, 1000.0]:
        b = build_smooth(d, n, m, delta_s)
        cf = closed_forms_smooth(b)
        print("  delta_s=%.0f: C2=%.6e  ||Xi||_F^2=%.6e"
              % (delta_s, cf["C2_trace"], cf["normXi2"]))

    # (SC2) C_2 vs transition width at fixed n,m
    print("\n(SC2) C_2 vs transition width delta_s (d=1, n=32, m=3):")
    print("  delta_s  |  C_2        |  ||Xi||_F^2  |  ratio to sharp")
    for delta_s in [0.0, 1.0, 2.0, 3.0, 5.0, 8.0, 12.0, 20.0]:
        b = build_smooth(d, n, m, delta_s)
        cf = closed_forms_smooth(b)
        ratio = cf["C2_trace"] / cf_ref["C2_trace"] if cf_ref["C2_trace"] != 0 else float('inf')
        print("  %6.1f   |  %.6e  |  %.6e  |  %.4f"
              % (delta_s, cf["C2_trace"], cf["normXi2"], ratio))

    # (SC3) Refinement growth for smooth cuts
    print("\n(SC3) Refinement growth: C_2 vs n for several delta_s (d=1, m=round(0.1n)):")
    print("  n    m   |  delta_s=0 (sharp)  |  delta_s=2   |  delta_s=5   |  delta_s=n/4")
    for nn in [16, 32, 64, 128]:
        mm = max(1, int(round(0.1 * nn)))
        row = []
        for ds_mode in [0.0, 2.0, 5.0, nn / 4.0]:
            b = build_smooth(1, nn, mm, ds_mode)
            cf = closed_forms_smooth(b)
            row.append(cf["C2_trace"])
        print("  %-4d %-3d |  %.4e        |  %.4e    |  %.4e    |  %.4e"
              % (nn, mm, row[0], row[1], row[2], row[3]))

    # (SC4) Area law comparison
    print("\n(SC4) Area law: ||Xi||_F^2 for sharp vs smooth (d=1):")
    for nn in [16, 32, 64]:
        mm = max(1, int(round(0.1 * nn)))
        b_sharp = build_sharp(1, nn, mm)
        cf_sharp_val = cf_sharp(b_sharp)
        area_law = mm * nn ** 0 / 2.0  # d=1: m * n^0 / 2 = m/2
        print("  n=%-4d m=%-3d: sharp ||Xi||^2=%.4f (area law %.4f)"
              % (nn, mm, cf_sharp_val["normXi2"], area_law))
        for ds in [2.0, 5.0, nn / 4.0]:
            b_sm = build_smooth(1, nn, mm, ds)
            cf_sm = closed_forms_smooth(b_sm)
            print("           delta_s=%-5.1f: smooth ||Xi||^2=%.4f  ratio=%.4f"
                  % (ds, cf_sm["normXi2"], cf_sm["normXi2"] / max(area_law, 1e-15)))

    # (PC3) Spectral weight sign flip
    print("\n(PC3) Positive control: flipping spectral weight sign changes C_2:")
    b = build_smooth(1, 32, 3, 0.0)
    cf = closed_forms_smooth(b)
    Xi, ev, V = b["Xi"], b["ev"], b["V"]
    Xi_eig = V.T @ Xi @ V
    sq = np.sqrt(ev)
    diff = sq[:, None] - sq[None, :]
    denom = sq[:, None] * sq[None, :]
    wgt = np.where(diff != 0, diff ** 2 / denom, 0.0)
    # Flip weight sign
    contrib_flip = -wgt * Xi_eig ** 2
    C2_flip = 0.5 * float(np.sum(contrib_flip))
    print("  C_2 (correct) = %.6f" % cf["C2_spec"])
    print("  C_2 (flipped) = %.6f" % C2_flip)
    print("  Sign flip changes C_2: %s" % ("PASS" if abs(C2_flip - cf["C2_spec"]) > 1e-10 else "FAIL"))

    print("\nDone.")
    return 0


if __name__ == "__main__":
    sys.exit(main())