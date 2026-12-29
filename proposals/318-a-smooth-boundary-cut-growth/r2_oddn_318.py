"""Package 318 round 2: qualification of the odd-n limit agreement (F1 wording).

The genuine tanh limit at odd n agrees with the sharp cut to machine precision
at n=17,33 (r2_limit_318.py), even though the limit profile covers the first
(n+1)/2 sites while 1_R covers the first n//2.  This script tests whether the
agreement is robust across odd n and m, and whether C2 is sensitive to the cut
position at all (even-n region shifts), so that the F1 statement in the
proposal is scoped to what is measured.

Run from the repository root:
    python -I proposals/318-a-smooth-boundary-cut-growth/r2_oddn_318.py
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r2_limit_318 import (build_profile, sharp_chi, tanh_chi, c2_trace)


def region_chi(n, k):
    v = np.zeros(n)
    v[:k] = 1.0
    return v


def main():
    print("Odd-n limit agreement: robust or coincidence?")

    print("\n(A) odd n: tanh limit (ds=1e-4) vs sharp 1_R, several (n, m):")
    for (n, m) in ((17, 2), (17, 3), (17, 4), (21, 2), (21, 3), (25, 3),
                   (33, 3), (33, 5), (41, 4), (49, 5)):
        cs = c2_trace(build_profile(1, n, m, sharp_chi(n)))
        cl = c2_trace(build_profile(1, n, m, tanh_chi(n, 1e-4)))
        rel = abs(cl - cs) / cs
        flag = "AGREE" if rel < 1e-12 else "DIFFER"
        print("  n=%-3d m=%d: limit=%.10f sharp=%.10f rel=%.3e  %s"
              % (n, m, cl, cs, rel, flag))

    print("\n(B) odd n: does C2 depend on cut position at all?")
    print("    sharp regions with k = n//2, n//2+1, n//2+2 sites (m=2):")
    for n in (17, 21, 33):
        vals = []
        for k in (n // 2, n // 2 + 1, n // 2 + 2):
            vals.append(c2_trace(build_profile(1, n, 2, region_chi(n, k))))
        print("  n=%-3d: C2(k=%d)=%.10f  C2(k=%d)=%.10f  C2(k=%d)=%.10f"
              % (n, n // 2, vals[0], n // 2 + 1, vals[1], n // 2 + 2, vals[2]))

    print("\n(C) even n: same region-shift sensitivity (m=3, n=32):")
    for k in (14, 15, 16, 17):
        c2 = c2_trace(build_profile(1, 32, 3, region_chi(32, k)))
        print("  C2(first %d sites) = %.10f" % (k, c2))

    print("\n(D) even n: tanh limit vs 1_R and vs region n//2+1 (m=3, n=32):")
    c2_r = c2_trace(build_profile(1, 32, 3, sharp_chi(32)))
    c2_r1 = c2_trace(build_profile(1, 32, 3, region_chi(32, 17)))
    c2_lim = c2_trace(build_profile(1, 32, 3, tanh_chi(32, 1e-4)))
    print("  1_R (16 sites)      = %.10f" % c2_r)
    print("  region 17 sites     = %.10f" % c2_r1)
    print("  tanh limit          = %.10f" % c2_lim)
    print("  rel(limit, 17-site) = %.3e" % (abs(c2_lim - c2_r1) / c2_r1))


def invariance_checks():
    print("\n(E) direct checks of the C2(first k) = C2(first n-k) identity:")
    print("    (complement leaves Xi invariant; reflection gives Xi -> -R Xi R)")
    for (n, m, k) in ((17, 2, 8), (17, 3, 9), (32, 3, 15), (33, 3, 17)):
        chi = region_chi(n, k)
        b1 = build_profile(1, n, m, chi)
        # complement profile: 1 - chi
        b2 = build_profile(1, n, m, 1.0 - chi)
        d_xi = float(np.max(np.abs(b1["Xi"] - b2["Xi"])))
        c1 = c2_trace(b1)
        c2 = c2_trace(b2)
        # reflected profile: chi(y) -> chi(n-1-y); first k -> top k
        chR = chi[::-1].copy()
        b3 = build_profile(1, n, m, chR)
        c3 = c2_trace(b3)
        # first n-k sites
        b4 = build_profile(1, n, m, region_chi(n, n - k))
        c4 = c2_trace(b4)
        print("  n=%-3d m=%d k=%-2d: max|Xi-Xi_comp|=%.1e  C2(k)=%.10f "
              "C2(comp)=%.10f  C2(refl first-k)=%.10f  C2(n-k)=%.10f"
              % (n, m, k, d_xi, c1, c2, c3, c4))
        assert d_xi == 0.0
        assert abs(c1 - c2) < 1e-12 * max(1.0, abs(c1))
        assert abs(c1 - c4) < 1e-12 * max(1.0, abs(c1))


def main2():
    main()
    invariance_checks()


if __name__ == "__main__":
    main2()

