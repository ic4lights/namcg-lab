"""Package 318 r1: growth exponent analysis for smooth vs sharp cuts.

Extract the log-log growth exponent alpha = d log C_2 / d log n for various
fixed transition widths delta_s, and for delta_s scaling with n.

Run from the repository root:
    python -I proposals/318-a-smooth-boundary-cut-growth/growth_analysis_318.py
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
S316 = os.path.join(os.path.dirname(HERE), "316-omega-eps-quasi-free-state")
sys.path.insert(0, HERE)
sys.path.insert(0, S316)

from smoothcut_318 import build_smooth, closed_forms_smooth  # noqa: E402


def fit_alpha(d, seq, mfun, delta_s_fun):
    """Fit alpha = d log C_2 / d log n over a refinement sequence."""
    rows = []
    for n in seq:
        m = mfun(n)
        if m < 1:
            continue
        ds = delta_s_fun(n)
        b = build_smooth(d, n, m, ds)
        cf = closed_forms_smooth(b)
        rows.append((n, m, ds, cf["C2_trace"]))
    if len(rows) < 2:
        return None, rows
    ln = np.log([r[0] for r in rows])
    lc = np.log([r[3] for r in rows])
    alpha = float(np.polyfit(ln, lc, 1)[0])
    return alpha, rows


def main():
    print("Package 318 r1: growth exponent alpha for smooth vs sharp cuts (d=1)")
    print("=" * 80)

    # Fixed physical separation: m = round(0.1*n)
    mfun = lambda n: max(1, int(round(0.1 * n)))
    seq = (16, 24, 32, 48, 64, 96, 128)

    print("\nAlpha for various fixed delta_s (in lattice sites):")
    print("  delta_s  |  alpha    |  C_2 at n=16   |  C_2 at n=128")
    for ds in [0.0, 1.0, 2.0, 3.0, 5.0, 8.0]:
        alpha, rows = fit_alpha(1, seq, mfun, lambda n, ds=ds: ds)
        if alpha is not None:
            c16 = next(r[3] for r in rows if r[0] == 16)
            c128 = next(r[3] for r in rows if r[0] == 128)
            print("  %6.1f   |  %+.3f   |  %.4e       |  %.4e" % (ds, alpha, c16, c128))

    print("\nAlpha for delta_s scaling with n:")
    print("  delta_s rule  |  alpha    |  C_2 at n=16   |  C_2 at n=128")
    for name, dsfun in [
        ("delta_s = n/16", lambda n: n / 16.0),
        ("delta_s = n/8", lambda n: n / 8.0),
        ("delta_s = n/4", lambda n: n / 4.0),
        ("delta_s = m", lambda n: max(1, int(round(0.1 * n)))),
        ("delta_s = 2m", lambda n: 2 * max(1, int(round(0.1 * n)))),
        ("delta_s = sqrt(n)", lambda n: np.sqrt(n)),
    ]:
        alpha, rows = fit_alpha(1, seq, mfun, dsfun)
        if alpha is not None:
            c16 = next(r[3] for r in rows if r[0] == 16)
            c128 = next(r[3] for r in rows if r[0] == 128)
            print("  %-14s |  %+.3f   |  %.4e       |  %.4e" % (name, alpha, c16, c128))

    # d=2 comparison
    print("\n--- d=2 comparison (n <= 8, m=1) ---")
    mfun2 = lambda n: 1
    seq2 = (5, 6, 7, 8)
    print("\nAlpha for fixed delta_s (d=2):")
    for ds in [0.0, 1.0, 2.0]:
        alpha, rows = fit_alpha(2, seq2, mfun2, lambda n, ds=ds: ds)
        if alpha is not None:
            c5 = next(r[3] for r in rows if r[0] == 5)
            c8 = next(r[3] for r in rows if r[0] == 8)
            print("  delta_s=%.1f: alpha=%+.3f  C2(n=5)=%.4e  C2(n=8)=%.4e" % (ds, alpha, c5, c8))

    print("\nDone.")
    return 0


if __name__ == "__main__":
    sys.exit(main())