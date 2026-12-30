"""Package 321 r1, exploratory: compact-support profile at fixed physical width.

Avenue 1 of review-r2 (318): replace the global tanh ramp by a profile that is
exactly 1 on one side of the boundary, exactly 0 on the other, and transitions
inside a collar of width delta_s = c*n (fixed physical width c).  The item-228
closed form transfers verbatim to any real antisymmetric Xi = [T, chi], so the
only new work is the construction, a Richardson check and a growth run.

Conventions identical to 316/317/318:
  d-dim box lattice, n sites/axis, spacing a=1/n, physical box 1.
  Delta = kron of d copies of the n x n tridiagonal(2,-1) Laplacian (SPD).
  Shift T by m along axis 0 with weight w[y] = -0.5*(chi[y]-chi[y+m]).
  Xi = [T, chi], real antisymmetric.
  C_2 = (1/2)[Tr(Xi^2) - Tr(D^{1/2} Xi D^{-1/2} Xi)]  (item-228 trace form).

Profiles:
  sharp:   chi[y] = 1 for y < n//2, else 0.
  tanh:    chi[y] = 0.5*(1 - tanh((y-n/2)/delta_s))          (item 229).
  compact: chi[y] = 1 for y < y0, S((y1-y)/delta_s) for y0<=y<=y1, 0 for y>y1,
           with y0 = n/2 - delta_s/2, y1 = n/2 + delta_s/2, delta_s = c*n,
           S a C^inf smooth step (S(0)=0, S(1)=1, all derivatives vanish at
           the ends -> chi is C^inf across the collar junctions).

Run from the repository root:
    python -I proposals/321-a-c2-spectral-bound/explore_321.py
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
S316 = os.path.join(os.path.dirname(HERE), "316-omega-eps-quasi-free-state")
S317 = os.path.join(os.path.dirname(HERE), "317-shale-closed-form-growth-control")
S318 = os.path.join(os.path.dirname(HERE), "318-a-smooth-boundary-cut-growth")
sys.path.insert(0, S316)
sys.path.insert(0, S317)
sys.path.insert(0, S318)

from scale_316 import lap1, kron_list                      # noqa: E402
from r2_limit_318 import build_profile, sharp_chi, tanh_chi, c2_trace, shale, richardson  # noqa: E402

# ---------------------------------------------------------------- profiles
_BUMP_N = 400


def _smoothstep_table():
    """C^inf smooth step S on [0,1]: S(0)=0, S(1)=1, S' vanishes at both ends."""
    u = np.linspace(0.0, 1.0, _BUMP_N)
    phi = np.exp(-1.0 / (u * (1.0 - u) + 1e-300))
    phi[0] = 0.0
    phi[-1] = 0.0
    cdf = np.concatenate([[0.0], np.cumsum(0.5 * (phi[1:] + phi[:-1]) * (u[1] - u[0]))])
    return u, cdf / cdf[-1]


_U, _CDF = _smoothstep_table()


def smooth_step(t):
    """Evaluate the C^inf smooth step at t in [0,1] by linear interpolation."""
    t = np.clip(t, 0.0, 1.0)
    return np.interp(t, _U, _CDF)


def compact_chi(n, c):
    """Compact-support profile: exactly 1 left of the collar, exactly 0 right,
    C^inf transition inside a collar of width delta_s = c*n centred at n/2."""
    y = np.arange(n, dtype=float)
    ds = c * n
    y0 = n / 2.0 - ds / 2.0
    y1 = n / 2.0 + ds / 2.0
    chi = np.ones(n)
    inside = (y >= y0) & (y <= y1)
    chi[inside] = smooth_step((y1 - y[inside]) / ds)
    return chi


def smooth_step_c1_chi(n, c):
    """Same but with the C^1 smooth step 3t^2-2t^3 (a smoothness-class check)."""
    y = np.arange(n, dtype=float)
    ds = c * n
    y0 = n / 2.0 - ds / 2.0
    y1 = n / 2.0 + ds / 2.0
    chi = np.ones(n)
    inside = (y >= y0) & (y <= y1)
    t = (y1 - y[inside]) / ds
    chi[inside] = t * t * (3.0 - 2.0 * t)
    return chi


def m_of(n, b):
    return max(1, int(round(b * n)))


def alpha_of(ns, cs):
    return float(np.polyfit(np.log(ns), np.log(cs), 1)[0])


# ---------------------------------------------------------------- checks
def main():
    print("Package 321 r1 explore: compact-support profile at fixed physical width")
    print("=" * 72)

    # (0) sanity: the compact profile is exactly 0/1 outside the collar
    chi = compact_chi(64, 0.25)
    ds = 0.25 * 64
    y0, y1 = 32 - ds / 2, 32 + ds / 2
    out_left = chi[: int(np.floor(y0)) + 1]
    out_right = chi[int(np.ceil(y1)):]
    print("(0) compact chi: max left-of-collar = %.6f (must be 1), "
          "min right-of-collar = %.6f (must be 0)" % (out_left.max(), out_right.min()))
    assert out_left.max() == 1.0 and out_right.min() == 0.0
    # positive control: a global-ramp (tanh) profile is NOT exactly 0/1 outside
    chit = tanh_chi(64, 0.25 * 64)
    fired = not (chit[:20].max() == 1.0 and chit[-20:].min() == 0.0)
    print("    control: tanh profile is not exactly 0/1 at the edges: %s" % fired)
    assert fired

    # (1) Richardson: the item-228 closed form transfers to the compact Xi
    print("\n(1) Richardson transfer of the closed form to the compact Xi:")
    for (n, b, c) in ((16, 0.1, 0.25), (32, 0.1, 0.25), (24, 0.05, 0.15), (32, 0.2, 0.4)):
        m = m_of(n, b)
        bb = build_profile(1, n, m, compact_chi(n, c))
        ct = c2_trace(bb)
        cr = richardson(bb)
        rel = abs(cr - ct) / max(abs(ct), 1e-15)
        print("  n=%-3d b=%.2f c=%.2f: C2_trace=%.8f C2_rich=%.8f rel=%.2e"
              % (n, b, c, ct, cr, rel))
        assert rel < 1e-6, "Richardson transfer failed"

    # (2) growth runs: compact vs sharp vs tanh at fixed physical width
    print("\n(2) growth of C_2 under refinement, d=1, m=round(b n):")
    seq = (16, 24, 32, 48, 64, 96, 128, 192, 256)
    for b in (0.05, 0.1, 0.2):
        print("  b = %.2f:" % b)
        # sharp reference
        cs_sh = [c2_trace(build_profile(1, n, m_of(n, b), sharp_chi(n))) for n in seq]
        a_sh = alpha_of(seq, cs_sh)
        print("    sharp        alpha=%+.3f  C2: %s" % (a_sh, " ".join("%.3e" % v for v in cs_sh)))
        for c in (0.1, 0.25, 0.5):
            cs = [c2_trace(build_profile(1, n, m_of(n, b), compact_chi(n, c))) for n in seq]
            a = alpha_of(seq, cs)
            a_h = alpha_of(seq[:5], cs[:5])
            print("    compact c=%.2f alpha=%+.3f (first half %+.3f)  C2: %s"
                  % (c, a, a_h, " ".join("%.3e" % v for v in cs)))
        for c in (0.25,):
            cs = [c2_trace(build_profile(1, n, m_of(n, b), tanh_chi(n, c * n))) for n in seq]
            a = alpha_of(seq, cs)
            print("    tanh  c=%.2f alpha=%+.3f  C2: %s"
                  % (c, a, " ".join("%.3e" % v for v in cs)))

    # (3) area law / norm for the compact profile
    print("\n(3) ||Xi||_F^2 and C_2 for the compact profile, b=0.1:")
    for c in (0.1, 0.25, 0.5):
        for n in (32, 64, 128, 256):
            m = m_of(n, 0.1)
            bb = build_profile(1, n, m, compact_chi(n, c))
            nrm = float(np.sum(bb["Xi"] ** 2))
            print("  c=%.2f n=%-4d m=%-3d ||Xi||^2=%.4e  C2=%.4e  sharp m/2=%.2f"
                  % (c, n, m, nrm, c2_trace(bb), m / 2.0))

    # (4) smoothness-class check: C^inf vs C^1 step
    print("\n(4) smoothness-class check (C^inf vs C^1 step), b=0.1, c=0.25:")
    for n in (32, 64, 128):
        m = m_of(n, 0.1)
        c_inf = c2_trace(build_profile(1, n, m, compact_chi(n, 0.25)))
        c_1 = c2_trace(build_profile(1, n, m, smooth_step_c1_chi(n, 0.25)))
        print("  n=%-4d C2(C^inf)=%.6e  C2(C^1)=%.6e  rel diff=%.2e"
              % (n, c_inf, c_1, abs(c_inf - c_1) / max(c_inf, 1e-15)))

    print("\nDone (exploratory).")
    return 0


if __name__ == "__main__":
    sys.exit(main())