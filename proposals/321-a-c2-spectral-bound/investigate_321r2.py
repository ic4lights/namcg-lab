"""Package 321 ROUND 2, investigation: spectral bands (M4 fix), tanh convergence
(m7), and the continuum limit of the CORRECTED compact family.

M4 (major).  The r1 `band_fracs` returned `tot = sum_{i<k} W |Xi_ik|^2`, but
C_2 = (1/2) sum_{i<k} W |Xi_ik|^2, so every C_2 printed in the r1 band section
was exactly 2x the true value (r1 Q1 tanh 2.1718e-04 vs r1 Q2 1.085905e-04 --
the script contradicted itself).  Here `band_fracs` returns `0.5*tot` and the
pack carries an assertion of the ratio against `c2_trace`.  Band FRACTIONS (the
content of N2) are unaffected.

m7 (minor).  "convergent" overstates N1.  The tanh sequence over n=64..512 at
b=0.1 is 7.335448e-05, 1.085905e-04, 1.097486e-04, 1.009657e-04 -- bounded at
~1e-4, consistent with the continuum value 1.03e-4, NOT monotone.  Printed as
such; over n=16..256 the scatter is a factor ~6.

M2 / avenue 1.  The corrected compact family is compared with its own continuum
limit, computed by the same mode-sum method r1 used for the tanh family.  This
is the numerical content behind the round-2 reversal of A1.

Run from the repository root:
    python -I proposals/321-a-c2-spectral-bound/investigate_321r2.py
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
S316 = os.path.join(os.path.dirname(HERE), "316-omega-eps-quasi-free-state")
S318 = os.path.join(os.path.dirname(HERE), "318-a-smooth-boundary-cut-growth")
sys.path.insert(0, HERE)
sys.path.insert(0, S316)
sys.path.insert(0, S318)

from r2_limit_318 import build_profile, sharp_chi, tanh_chi, c2_trace  # noqa: E402
from explore_321r2 import (compact_chi, smooth_step, smooth_step_exact,  # noqa: E402
                           m_of)


def spec_contrib(b):
    """Ordered-pair C_2 contributions in the Delta eigenbasis (investigate r1)."""
    Xi, ev, V = b["Xi"], b["ev"], b["V"]
    Xi_eig = V.T @ Xi @ V
    sq = np.sqrt(ev)
    lmin = np.minimum(ev[:, None], ev[None, :])
    lmax = np.maximum(ev[:, None], ev[None, :])
    wgt = (sq[:, None] - sq[None, :]) ** 2 / np.sqrt(lmin * lmax)
    return wgt * Xi_eig ** 2, ev


def band_fracs(b, nbins=6):
    """M4 FIX: returns (fracs, 0.5*tot) so the second value IS C_2."""
    contrib, ev = spec_contrib(b)
    n = len(ev)
    iu = np.triu_indices(n, k=1)
    vals = contrib[iu]
    R = ev[iu[0]] / ev[iu[1]]
    tot = 0.5 * float(vals.sum())          # <-- the M4 fix (r1 returned float(vals.sum()))
    edges = np.geomspace(max(R.min(), 1e-16), 1.0, nbins + 1)
    fr = [float(vals[(R >= a) & (R < c)].sum()) / (2.0 * tot) for a, c in zip(edges[:-1], edges[1:])]
    return fr, tot


def top_blocks(b, topk=5):
    contrib, ev = spec_contrib(b)
    n = len(ev)
    iu = np.triu_indices(n, k=1)
    vals = contrib[iu]
    order = np.argsort(vals)[::-1][:topk]
    return [(int(iu[0][o]) + 1, int(iu[1][o]) + 1, float(0.5 * vals[o])) for o in order]


def continuum_c2(chi_fun, b_sep, K=400, ny=60000):
    """Continuum C_2 by mode sum: lam_k=(pi k)^2, phi_k=sqrt(2)sin(pi k x),
    C_2 = (1/2) sum_{i<k} (k-i)^2/(k i) |Xi_ik|^2 with
    Xi_ik = int g [sin(pi i x) sin(pi k(x+b)) - sin(pi k x) sin(pi i(x+b))] dx."""
    x = (np.arange(ny) + 0.5) / ny
    dy = 1.0 / ny
    chi = chi_fun(x)
    g = (chi - chi_fun(x + b_sep)) ** 2
    ks = np.arange(1, K + 1)
    A = np.sin(np.pi * np.outer(ks, x))
    B = np.sin(np.pi * np.outer(ks, x + b_sep))
    M = (A * g) @ B.T * dy
    Xi = M - M.T
    iu = np.triu_indices(K, k=1)
    ik = (ks[iu[1]] - ks[iu[0]]) ** 2 / (ks[iu[0]] * ks[iu[1]])
    return 0.5 * float(np.sum(ik * Xi[iu] ** 2))


def chi_compact_cont(x, c, step):
    """Continuum compact-support step on [0,1] from the same step function."""
    x = np.asarray(x, dtype=float)
    x0, x1 = 0.5 - c / 2.0, 0.5 + c / 2.0
    out = np.ones_like(x)
    ins = (x >= x0) & (x <= x1)
    out[ins] = step((x1 - x[ins]) / c)
    out[x > x1] = 0.0
    return out


def chi_tanh_cont(x, c):
    return 0.5 * (1.0 - np.tanh((x - 0.5) / c))


def main():
    print("Package 321 r2 investigate: bands (M4), tanh convergence (m7), continuum limits")
    print("=" * 74)

    # ---- M4 self-check: band_fracs' C_2 must equal c2_trace
    print("\n(M4) self-check: band_fracs C_2 == c2_trace, and r1's value was 2x this:")
    for (n, m, chi) in ((128, 13, tanh_chi(128, 32.0)), (128, 13, compact_chi(128, 0.25)),
                        (64, 6, sharp_chi(64))):
        bb = build_profile(1, n, m, chi)
        _, c2b = band_fracs(bb)
        c2t = c2_trace(bb)
        print("  n=%-4d m=%-3d band_fracs C2=%.8e  c2_trace=%.8e  ratio=%.6f (must be 1)"
              % (n, m, c2b, c2t, c2b / c2t))
        assert abs(c2b / c2t - 1.0) < 1e-12

    # ---- Q1: band distribution, corrected C_2 values
    print("\n(Q1) band distribution of C_2 in log bins of r = lam_i/lam_k, n=128, b=0.1, m=13:")
    for lab, chi in (("sharp", sharp_chi(128)),
                     ("compact c=0.25", compact_chi(128, 0.25)),
                     ("compact exact-C^inf", compact_chi(128, 0.25, step=smooth_step_exact)),
                     ("tanh c=0.25", tanh_chi(128, 0.25 * 128))):
        bb = build_profile(1, 128, 13, chi)
        fr, tot = band_fracs(bb, nbins=6)
        tb = top_blocks(bb, topk=5)
        print("  %-20s C2=%.6e" % (lab, tot))
        print("      bands (r low->high): %s   sum=%.4f" % (" ".join("%.3f" % f for f in fr), sum(fr)))
        print("      top blocks: %s" % " ".join("(%d,%d)" % (i, k) for i, k, _ in tb))

    print("\n  same at n=256, b=0.1, m=26:")
    for lab, chi in (("sharp", sharp_chi(256)),
                     ("compact c=0.25", compact_chi(256, 0.25)),
                     ("tanh c=0.25", tanh_chi(256, 0.25 * 256))):
        bb = build_profile(1, 256, 26, chi)
        fr, tot = band_fracs(bb, nbins=6)
        print("  %-20s C2=%.6e  bands: %s" % (lab, tot, " ".join("%.3f" % f for f in fr)))

    # ---- Q2: tanh convergence (m7 wording) and the corrected compact family
    print("\n(Q2) tanh c=0.25, b=0.1 -- m7: bounded at ~1e-4 over n=64..512,")
    print("     consistent with the continuum 1.03e-4, NOT monotone:")
    vals = {}
    for n in (16, 32, 64, 128, 256, 512):
        m = m_of(n, 0.1)
        vals[n] = c2_trace(build_profile(1, n, m, tanh_chi(n, 0.25 * n)))
    print("     n=16..512: %s" % " ".join("%d:%.6e" % (n, vals[n]) for n in (16, 32, 64, 128, 256, 512)))
    sub = [vals[n] for n in (64, 128, 256, 512)]
    print("     n=64..512: min=%.6e max=%.6e  max/min=%.3f  (non-monotone: %s)"
          % (min(sub), max(sub), max(sub) / min(sub),
             any(sub[i + 1] < sub[i] for i in range(len(sub) - 1))))
    print("     scatter over n=16..256: factor %.2f" % (max(vals[n] for n in (16, 32, 64, 128, 256))
                                                        / min(vals[n] for n in (16, 32, 64, 128, 256))))

    print("\n     corrected compact c=0.25, b=0.1 (the r1 values here were VOID, B1):")
    for n in (64, 128, 256, 512, 1024):
        m = m_of(n, 0.1)
        v = c2_trace(build_profile(1, n, m, compact_chi(n, 0.25)))
        ve = c2_trace(build_profile(1, n, m, compact_chi(n, 0.25, step=smooth_step_exact)))
        print("       n=%-5d m=%-3d C2(table step)=%.6e  C2(exact C^inf)=%.6e" % (n, m, v, ve))

    # ---- Q3: continuum limits
    # the continuum compact step uses the SAME 400-point table step function as
    # the lattice profile (explore_321r2.smooth_step), so the comparison is
    # lattice-vs-continuum of one and the same profile shape.
    print("\n(Q3) continuum C_2 (mode cutoff K) vs lattice C_2:")
    for b in (0.1, 0.2):
        for lab, fn in (("compact c=0.25 (table step)",
                         lambda x: chi_compact_cont(x, 0.25, smooth_step)),
                        ("compact c=0.25 (exact C^inf)",
                         lambda x: chi_compact_cont(x, 0.25, smooth_step_exact)),
                        ("tanh c=0.25", lambda x: chi_tanh_cont(x, 0.25))):
            row = []
            for K in ((200, 400, 800, 1600) if "tanh" not in lab else (150, 300, 600)):
                row.append((K, continuum_c2(fn, b, K=K)))
            print("  b=%.2f  %s" % (b, lab))
            print("     C2_cont: %s" % "  ".join("K=%d:%.6e" % (K, v) for K, v in row))
            for n in (256, 512, 1024):
                if "exact" in lab:
                    v = c2_trace(build_profile(1, n, m_of(n, b),
                                               compact_chi(n, 0.25, step=smooth_step_exact)))
                    print("     n=%-5d C2_lattice=%.6e" % (n, v))
                elif "table" in lab:
                    v = c2_trace(build_profile(1, n, m_of(n, b), compact_chi(n, 0.25)))
                    print("     n=%-5d C2_lattice=%.6e" % (n, v))
                else:
                    v = c2_trace(build_profile(1, n, m_of(n, b), tanh_chi(n, 0.25 * n)))
                    print("     n=%-5d C2_lattice=%.6e" % (n, v))

    print("\nDone.")
    return 0


if __name__ == "__main__":
    sys.exit(main())