"""Package 317, round 1: refinement growth of the O(eps^2) mean-number coefficient
and its spectral mechanism.

Uses the closed form verified in closedform_317.py:
    C2 = (1/2) sum_{i<k} W(r_ik) |Xi_{ik}|^2,   W(r) = (1-sqrt(r))^2 / sqrt(r),
    r_ik = lambda_min(i,k) / lambda_max(i,k)  in the eigenbasis of Delta.
The weight W depends ONLY on the eigenvalue ratio r, so the growth under lattice
refinement is controlled entirely by how the matrix elements of Xi = [T,kappa]
distribute over eigenvalue ratios.  W(r) -> inf as r -> 0 (extreme IR-UV pairs),
W(1) = 0 (degenerate / diagonal pairs).

This script measures, over refinement sequences at fixed physical box:
  (S1) C2, ||Xi||_F^2 (area law m n^{d-1}/2) and ||D^{1/4}XiD^{-1/4}||_F^2;
  (S2) the log-log growth exponent alpha = d log C2 / d log n;
  (S3) the r-binned decomposition of C2 (which eigenvalue-ratio bands carry it);
  (S4) control: the whole-box region (chi = 1 everywhere) gives Xi = 0, C2 = 0.

CAVEAT recorded for the manuscript: in d=3 the feasible n keeps m = round(0.1 n)
= 1, and in d=2 it is 1 at n=6,8,12 but 2 at n=16 (round(1.6)=2), so the d=2 fit
spans MIXED separations; both are refinements at fixed lattice separation (the
physical separation m/n DECREASES with the box).  Only d=1 with m = round(0.1 n)
is a refinement at fixed PHYSICAL separation (~0.1).  Growth rates in d=2,3
therefore conflate the n-dependence with a shrinking separation and are reported
as such.

Run from the repository root:
    python -I proposals/317-shale-closed-form-growth-control/scaling_317.py
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
S316 = os.path.join(os.path.dirname(HERE), "316-omega-eps-quasi-free-state")
sys.path.insert(0, S316)
sys.path.insert(0, HERE)

from scale_316 import lap1, kron_list, shift_axis, chi_axis, kappa_axis  # noqa: E402
from closedform_317 import build, closed_forms  # noqa: E402


def W_of_r(r):
    return (1.0 - np.sqrt(r)) ** 2 / np.sqrt(r)


def spectral_decomp(b, bins=(0.0, 0.01, 0.1, 0.5, 1.0 + 1e-12)):
    """Fraction of C2 in eigenvalue-ratio bands r = lambda_min/lambda_max."""
    ev, V, Xi = b["ev"], b["V"], b["Xi"]
    Xi_eig = V.T @ Xi @ V
    lmin = np.minimum(ev[:, None], ev[None, :])
    lmax = np.maximum(ev[:, None], ev[None, :])
    R = lmin / lmax
    W = W_of_r(R)
    contrib = W * Xi_eig ** 2          # ordered-pair contributions
    tot = float(np.sum(contrib))
    out = []
    for a, c in zip(bins[:-1], bins[1:]):
        mask = (R >= a) & (R < c)
        out.append(float(np.sum(contrib[mask])) / tot if tot > 0 else 0.0)
    return out, bins


def table(d, seq, mfun, label):
    print("  [%s] d=%d" % (label, d))
    rows = []
    for n in seq:
        m = mfun(n)
        if m < 1:
            continue
        bb = build(d, n, m)
        cf = closed_forms(bb)
        rows.append((n, m, cf["C2_trace"], cf["normXi2"], cf["normW2"]))
        print("    n=%-4d m=%-3d  C2=%.6f  |Xi|^2=%.2f (area %.2f)  ||W||^2=%.4f"
              % (n, m, cf["C2_trace"], cf["normXi2"], m * n ** (d - 1) / 2.0, cf["normW2"]))
    # log-log slope over the sequence
    if len(rows) >= 2:
        ln = np.log([r[0] for r in rows])
        lc = np.log([r[2] for r in rows])
        alpha = float(np.polyfit(ln, lc, 1)[0])
        print("    fitted alpha = d log C2 / d log n = %.3f  over n in [%d,%d]"
              % (alpha, rows[0][0], rows[-1][0]))
    return rows


def main():
    print("Package 317 r1: refinement growth of C2 and its spectral mechanism")
    b = 0.1

    print("\n(S1,S2) growth at FIXED PHYSICAL separation (m = round(0.1 n)):")
    d1_phys = table(1, (8, 16, 32, 64, 128, 256), lambda n: max(1, int(round(b * n))),
                    "fixed physical separation ~0.1")
    d2_phys = table(2, (6, 8, 12, 16), lambda n: max(1, int(round(b * n))),
                    "m=round(0.1n): 1 at n=6,8,12, 2 at n=16 (mixed; caveat)")
    d3_phys = table(3, (5, 6, 8, 10), lambda n: max(1, int(round(b * n))),
                    "m=round(0.1n)=1 here: FIXED LATTICE sep (caveat)")

    print("\n(S1,S2) growth at FIXED LATTICE separation (m = 1), d=1 for contrast:")
    table(1, (16, 32, 64, 128, 256), lambda n: 1, "fixed lattice separation")

    print("\n(S3) r-banded decomposition of C2 (bands of r = lambda_min/lambda_max):")
    print("  bands: [0,0.01) [0.01,0.1) [0.1,0.5) [0.5,1]")
    for (d, n, m) in ((1, 64, 6), (1, 256, 26), (2, 12, 1), (3, 8, 1)):
        bb = build(d, n, m)
        fr, bins = spectral_decomp(bb)
        print("    d=%d n=%-4d m=%-3d  C2 fractions: %s" %
              (d, n, m, "  ".join("%.3f" % f for f in fr)))

    print("\n(S4) controls:")
    # (a) uniform region (chi = 1 everywhere) has no boundary: kappa = 0, Xi = 0, C2 = 0.
    n0 = 8
    chi_u = np.ones(n0)
    w_u = kappa_axis(n0, 0, 1, chi_u)
    T_u = shift_axis(n0, n0, 1, 0, 1, w_u)
    CH_u = np.diag(chi_axis(n0, 1, 0, frac=1.0))
    Xi_u = T_u @ CH_u - CH_u @ T_u
    bb_u = build(1, n0, 1)
    bb_u["Xi"] = Xi_u
    cf_u = closed_forms(bb_u)
    print("    (a) uniform region: max|kappa| = %.1e, |Xi|^2 = %.2e, C2 = %.2e"
          % (float(np.max(np.abs(w_u))), cf_u["normXi2"], cf_u["C2_trace"]))
    assert float(np.max(np.abs(w_u))) < 1e-15 and abs(cf_u["C2_trace"]) < 1e-12, \
        "uniform-region control did not vanish"
    # (b) r-banded fractions must sum to 1 (decomposition sanity).
    bb = build(1, 32, 3)
    fr, _ = spectral_decomp(bb)
    print("    (b) r-band fractions sum to %.12f (must be 1)" % sum(fr))
    assert abs(sum(fr) - 1.0) < 1e-12, "r-band fractions do not sum to 1"
    # (c) weight function limits: W(r) -> 0 as r -> 1, W(r) -> inf as r -> 0.
    print("    (c) W(0.999) = %.2e (->0), W(1e-6) = %.2e (->inf)"
          % (W_of_r(0.999), W_of_r(1e-6)))
    assert W_of_r(0.999) < 1e-2 and W_of_r(1e-6) > 1e2, "W(r) limit control failed"
    print("    all scaling controls PASS.")

    print("\nSUMMARY.  C2 grows under refinement in all d; the spectral weight")
    print("W(r)=(1-sqrt r)^2/sqrt r depends only on the eigenvalue ratio, so the")
    print("growth is the n-dependence of how boundary-localised Xi populates")
    print("IR-UV mode pairs.  No leading-order cancellation (W >= 0).")


if __name__ == "__main__":
    main()
