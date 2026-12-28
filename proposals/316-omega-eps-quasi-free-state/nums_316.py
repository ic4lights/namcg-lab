"""nums_316.py - package 316, round 2. Every number quoted in proposal-r2 that
is not already produced by verify_316.py / scale_316.py / dep_316.py.

Gatekeeper finding M3: two numbers in proposal-r1 had no source.
  (i)  "the plain Frobenius norm ... is 0.0179 against the true 0.0153"
  (ii) the wrong-conjugation control "fails by 0.18"
This script computes those quantities at the stated points, so proposal-r2
quotes only numbers this pack produces.

It also recomputes the eps-law ratios quoted in the N1 table, and records why a
global sign flip of beta cannot be a control for the Shale sum (the sum is
quadratic in beta): the sign is carried by the LINEAR quantity beta, which is
check P3 of verify_316.py.

Run:  python nums_316.py     (also works with python -I nums_316.py)
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import numpy as np

from verify_316 import build, beta_of, shale, mean_number

PTS = ((1, 8, 2, 0.3), (1, 12, 3, 0.7), (2, 6, 1, 0.5), (3, 5, 1, 0.4))


def part_norms():
    print("=== M3(i): which norm?  point (d=1, n=8, m=2, eps=0.3) ===")
    b = build(1, 8, 2, 0.3)
    Ceps = b["Om"].T @ b["C0"] @ b["Om"]
    Nm = mean_number(b, Ceps)
    vals = [
        ("mean number from the covariance alone  <N>", Nm),
        ("correct   Tr(D^1/2 b^T D^-1/2 b)     ", shale(b, beta_of(b))),
        ("swapped   Tr(D^-1/2 b^T D^1/2 b)     ", shale(b, beta_of(b, "swapped"))),
        ("plain Frobenius  Tr(b^T b)           ", shale(b, beta_of(b), weighted=False)),
    ]
    for name, v in vals:
        print("  %s = %.10g" % (name, v))
    print("  relative gaps against <N>:")
    for name, v in vals[2:]:
        print("     %s  |diff|/<N> = %.4g" % (name.strip(), abs(v - Nm) / Nm))


def part_conjugation():
    print("\n=== M3(ii): wrong conjugation order Om J0 Om^T, at every suite point ===")
    for (d, n, m, eps) in PTS:
        b = build(d, n, m, eps)
        N = b["N"]
        Z = np.zeros((N, N))
        Je = np.block([[Z, b["M12"]], [-b["Mm12"], Z]])
        good = float(np.max(np.abs(b["Om"].T @ b["J0"] @ b["Om"] - Je)))
        bad = b["Om"] @ b["J0"] @ b["Om"].T - Je
        bad_abs = float(np.max(np.abs(bad)))
        scale = max(1e-30, float(np.max(np.abs(Je))))
        print("  (d=%d n=%2d m=%d eps=%.1f)  correct=%.3g   wrong abs=%.4g   "
              "wrong / ||J_eps||_inf = %.4g"
              % (d, n, m, eps, good, bad_abs, bad_abs / scale))


def part_eps():
    print("\n=== N1: eps-law at (d=1, n=64, m=6), sharp 1_R ===")
    eps_list = (0.05, 0.1, 0.3, 1.0)
    prev_e = prev_s = None
    for eps in eps_list:
        b = build(1, 64, 6, eps)
        s = shale(b, beta_of(b))
        if prev_s is None:
            print("  eps=%.2f  Shale=%.6g" % (eps, s))
        else:
            print("  eps=%.2f  Shale=%.6g   ratio=%.4g   eps^2 law=%.4g"
                  % (eps, s, s / prev_s, (eps / prev_e) ** 2))
        prev_e, prev_s = eps, s
    print("\n  a global sign flip of beta is invisible to the Shale sum (quadratic):")
    for (d, n, m, eps) in ((1, 8, 2, 0.3), (1, 16, 3, 0.3), (2, 6, 1, 0.3)):
        b = build(d, n, m, eps)
        bs, bp = beta_of(b), beta_of(b, "plus")
        print("  (d=%d n=%2d m=%d eps=%.1f)  Shale(beta)=%.6g  Shale(beta_plus)=%.6g"
              "  ratio=%.4g" % (d, n, m, eps, shale(b, bs), shale(b, bp),
                                shale(b, bp) / shale(b, bs)))
    print("  the sign is carried by beta itself, which verify_316.py P3 tests")
    print("  linearly: beta = -1/2 eps [D^1/2,Xi] D^-1/2 + O(eps^2).")


if __name__ == "__main__":
    part_norms()
    part_conjugation()
    part_eps()