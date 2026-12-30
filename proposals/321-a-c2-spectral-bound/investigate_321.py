"""Package 321 r1, investigation 2: where does C_2 come from, and does the
analytic (tanh) global-ramp profile converge under refinement?

Motivation from explore_321.py:
  - compact-support profile at fixed physical width GROWS like the sharp cut
    (alpha +0.3..+1.0), so avenue 1's premise (alpha near 0) is falsified;
  - the tanh (analytic global ramp) at fixed physical width has C_2 ~ 1e-4 and
    a near-zero fitted exponent (item 229).

(Q1) band distribution of C_2 for sharp vs compact vs tanh, and how it moves.
(Q2) tanh C_2 under refinement to n=512 (convergence check).
(Q3) continuum-limit C_2 for the tanh via the mode-sum with lam_k=(pi k)^2.

Run from the repository root:
    python -I proposals/321-a-c2-spectral-bound/investigate_321.py
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
S316 = os.path.join(os.path.dirname(HERE), "316-omega-eps-quasi-free-state")
S317 = os.path.join(os.path.dirname(HERE), "317-shale-closed-form-growth-control")
S318 = os.path.join(os.path.dirname(HERE), "318-a-smooth-boundary-cut-growth")
sys.path.insert(0, HERE)
sys.path.insert(0, S316)
sys.path.insert(0, S317)
sys.path.insert(0, S318)

from r2_limit_318 import build_profile, sharp_chi, tanh_chi, c2_trace  # noqa: E402
from explore_321 import compact_chi, m_of  # noqa: E402


def spec_contrib(b):
    """Ordered-pair C_2 contributions in the Delta eigenbasis."""
    Xi, ev, V = b["Xi"], b["ev"], b["V"]
    Xi_eig = V.T @ Xi @ V
    sq = np.sqrt(ev)
    lmin = np.minimum(ev[:, None], ev[None, :])
    lmax = np.maximum(ev[:, None], ev[None, :])
    wgt = (sq[:, None] - sq[None, :]) ** 2 / np.sqrt(lmin * lmax)
    return wgt * Xi_eig ** 2, ev


def band_fracs(b, nbins=6):
    contrib, ev = spec_contrib(b)
    n = len(ev)
    iu = np.triu_indices(n, k=1)
    vals = contrib[iu]
    R = ev[iu[0]] / ev[iu[1]]  # i<k so lam_i<lam_k, R in (0,1)
    tot = float(vals.sum())
    edges = np.geomspace(max(R.min(), 1e-16), 1.0, nbins + 1)
    fr = [float(vals[(R >= a) & (R < c)].sum()) / tot for a, c in zip(edges[:-1], edges[1:])]
    return fr, tot, R, vals


def top_blocks(b, topk=5):
    contrib, ev = spec_contrib(b)
    n = len(ev)
    iu = np.triu_indices(n, k=1)
    vals = contrib[iu]
    order = np.argsort(vals)[::-1][:topk]
    return [(int(iu[0][o]) + 1, int(iu[1][o]) + 1, float(vals[o])) for o in order]


def continuum_c2_tanh(b_separation, K=300, ny=40000):
    """Continuum C_2 for the analytic tanh profile, b_separation = b.

    chi(y) = 0.5*(1-tanh((y-0.5)/c)) with c=0.25 (fixed physical width).
    lam_k=(pi k)^2, phi_k=sqrt(2)sin(pi k y).
    Xi_ik = int g(y)[sin(pi i y)sin(pi k(y+b)) - sin(pi k y)sin(pi i(y+b))] dy,
    g = (chi(y)-chi(y+b))^2.  C_2 = (1/2) sum_{i<k}(k-i)^2/(k i)|Xi_ik|^2.
    """
    c = 0.25
    b = b_separation
    y = (np.arange(ny) + 0.5) / ny
    dy = 1.0 / ny
    chi = 0.5 * (1.0 - np.tanh((y - 0.5) / c))
    chi_b = 0.5 * (1.0 - np.tanh((y + b - 0.5) / c))
    g = (chi - chi_b) ** 2
    ks = np.arange(1, K + 1)
    A = np.sin(np.pi * np.outer(ks, y))       # [K,ny]  sin(pi k y)
    B = np.sin(np.pi * np.outer(ks, y + b))   # [K,ny]  sin(pi k (y+b))
    M = (A * g) @ B.T * dy                    # M[i,k] = int g sin(pi i y) sin(pi k(y+b))
    Xi = M - M.T                              # antisymmetric
    iu = np.triu_indices(K, k=1)
    ik = (ks[iu[1]] - ks[iu[0]]) ** 2 / (ks[iu[0]] * ks[iu[1]])
    return 0.5 * float(np.sum(ik * Xi[iu] ** 2))


def main():
    print("Package 321 r1 investigate: spectral distribution and tanh convergence")
    print("=" * 72)

    print("\n(Q1) band distribution of C_2, r=lam_i/lam_k in log bins, n=128, b=0.1, m=13:")
    for lab, chi in (("sharp", sharp_chi(128)),
                     ("compact c=0.25", compact_chi(128, 0.25)),
                     ("tanh c=0.25", tanh_chi(128, 0.25 * 128))):
        bb = build_profile(1, 128, 13, chi)
        fr, tot, R, vals = band_fracs(bb, nbins=6)
        print("  %-14s C2=%.4e" % (lab, tot))
        print("      bands (r low->high):", " ".join("%.3f" % f for f in fr))
        tb = top_blocks(bb, topk=5)
        print("      top blocks:", " ".join("(i=%d,k=%d,%.1e)" % t for t in tb))

    print("\n  same at n=256, b=0.1, m=26 (does the distribution move with n?):")
    for lab, chi in (("sharp", sharp_chi(256)),
                     ("compact c=0.25", compact_chi(256, 0.25)),
                     ("tanh c=0.25", tanh_chi(256, 0.25 * 256))):
        bb = build_profile(1, 256, 26, chi)
        fr, tot, R, vals = band_fracs(bb, nbins=6)
        print("  %-14s C2=%.4e" % (lab, tot), " ".join("%.3f" % f for f in fr))
        tb = top_blocks(bb, topk=5)
        print("      top blocks:", " ".join("(i=%d,k=%d,%.1e)" % t for t in tb))

    print("\n(Q2) tanh c=0.25 (delta_s=n/4) C_2 under refinement, b=0.1:")
    prev = None
    for n in (64, 128, 256, 512):
        m = m_of(n, 0.1)
        bb = build_profile(1, n, m, tanh_chi(n, 0.25 * n))
        v = c2_trace(bb)
        print("  n=%-5d m=%-3d C2=%.6e" % (n, m, v))
    print("  compact c=0.25 for comparison:")
    for n in (64, 128, 256, 512):
        m = m_of(n, 0.1)
        bb = build_profile(1, n, m, compact_chi(n, 0.25))
        print("  n=%-5d m=%-3d C2=%.6e" % (n, m, c2_trace(bb)))

    print("\n(Q3) continuum-limit C_2 (K=300 modes) for the tanh, b=0.1:")
    cc = continuum_c2_tanh(0.1)
    print("  C2_cont(tanh, K=300) = %.6e" % cc)
    for K in (150, 300, 600):
        print("  C2_cont(tanh, K=%d) = %.6e" % (K, continuum_c2_tanh(0.1, K=K)))

    print("\nDone.")
    return 0


if __name__ == "__main__":
    sys.exit(main())