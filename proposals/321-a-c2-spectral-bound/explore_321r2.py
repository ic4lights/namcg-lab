"""Package 321 ROUND 2, exploratory: the CORRECTED compact-support profile.

Addresses review-r1 findings B1, B2, M1, M2, M3, m10, m13.

B1 (blocking).  The r1 builders `compact_chi` and `smooth_step_c1_chi` in
explore_321.py never set chi = 0 to the right of the collar: they build a
pulse 1 -> 0 -> 1, not the named compact-support step 1 -> 0.  Every r1
compact number (N3(compact), N4, the compact rows of the growth table, the Q1
band numbers, PC-4's compact arm) is therefore void.  The r2 builders below
add `chi[y > y1] = 0.0`; the r1 builders are imported unchanged and kept only
as the object the B2 control must FIRE on.

B2 (blocking).  The r1 pack's control (0) asserted `out_right.min() == 0.0` on
a slice containing 23 ones and a single zero -- a dead control.  The r2 control
asserts `chi[-1] == 0.0` and `chi[ceil(y1)+1:].max() == 0.0`, which FAIL on the
r1 code and PASS on the r2 code.  Both directions are asserted here.

M2.  N3(compact) and N4 are recomputed on the corrected profiles; the
C^inf-vs-C^1 direction is re-examined and explained.

M3.  The growth-table fit range is stated as it is computed (n = 16..256 and
n = 32..256), and the degenerate single-site-collar point at n=16 for
c=0.10 is reported separately rather than folded into a headline exponent.

m10.  The "C^inf" step is labelled for what it is: a 400-point trapezoid table
with linear interpolation.  An EXACT C^inf step
S(t) = B(t)/(B(t)+B(1-t)), B(t) = exp(-1/t) for t>0 and 0 otherwise, is
constructed and compared; it is genuinely C^inf with all derivatives vanishing
at both ends, at no interpolation cost.

m13.  Separation clamping: m = max(1, round(b n)) gives m = 1 at n = 16, 24 for
b = 0.05, so the first two points of that family are not a fixed-physical-
separation family.  Flagged where it matters.

Conventions identical to 316/317/318 (d=1 box lattice, n sites, spacing 1/n,
Delta = n x n tridiagonal(2,-1) Laplacian, Xi = [T, diag chi], m = max(1,round(bn)),
C_2 = (1/2)[Tr Xi^2 - Tr(D^{1/2} Xi D^{-1/2} Xi)]).

Run from the repository root:
    python -I proposals/321-a-c2-spectral-bound/explore_321r2.py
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
# the r1 (BROKEN) builders, imported unchanged so the B2 control fires on them
from explore_321 import compact_chi as compact_chi_r1_broken  # noqa: E402
from explore_321 import smooth_step_c1_chi as c1_chi_r1_broken  # noqa: E402

# ---------------------------------------------------------------- steps
_BUMP_N = 400


def _smoothstep_table():
    """C^inf UP TO A 400-POINT TABLE (m10): trapezoid CDF of the bump, then
    linear interpolation.  All derivatives vanish at the ends only in the
    continuum; the sampled sequence is piecewise-linear between knots."""
    u = np.linspace(0.0, 1.0, _BUMP_N)
    phi = np.exp(-1.0 / (u * (1.0 - u) + 1e-300))
    phi[0] = 0.0
    phi[-1] = 0.0
    cdf = np.concatenate([[0.0], np.cumsum(0.5 * (phi[1:] + phi[:-1]) * (u[1] - u[0]))])
    return u, cdf / cdf[-1]


_U, _CDF = _smoothstep_table()


def smooth_step(t):
    t = np.clip(np.asarray(t, dtype=float), 0.0, 1.0)
    return np.interp(t, _U, _CDF)


def _bump(t):
    t = np.asarray(t, dtype=float)
    out = np.zeros_like(t)
    m = t > 0.0
    out[m] = np.exp(-1.0 / t[m])
    return out


def smooth_step_exact(t):
    """EXACT C^inf step: S(t) = B(t)/(B(t)+B(1-t)), B(t)=exp(-1/t) for t>0 else 0.
    S(0)=0, S(1)=1, and every derivative of S vanishes at both ends (the standard
    mollifier step).  No table, no interpolation."""
    t = np.clip(np.asarray(t, dtype=float), 0.0, 1.0)
    num = _bump(t)
    den = num + _bump(1.0 - t)
    return np.where(den > 0.0, num / np.where(den > 0.0, den, 1.0), 0.0)


def _collar(n, c):
    ds = c * n
    return n / 2.0 - ds / 2.0, n / 2.0 + ds / 2.0, ds


def compact_chi(n, c, step=None):
    """CORRECTED compact-support step (B1 fix): exactly 1 left of the collar,
    S((y1-y)/delta_s) inside, exactly 0 right of the collar."""
    y = np.arange(n, dtype=float)
    y0, y1, ds = _collar(n, c)
    chi = np.ones(n)
    inside = (y >= y0) & (y <= y1)
    s = smooth_step if step is None else step
    chi[inside] = s((y1 - y[inside]) / ds)
    chi[y > y1] = 0.0                      # <-- the B1 fix
    return chi


def smooth_step_c1_chi(n, c):
    """C^1 variant 3t^2-2t^3, corrected the same way (B1 fix applied to it too)."""
    y = np.arange(n, dtype=float)
    y0, y1, ds = _collar(n, c)
    chi = np.ones(n)
    inside = (y >= y0) & (y <= y1)
    t = (y1 - y[inside]) / ds
    chi[inside] = t * t * (3.0 - 2.0 * t)
    chi[y > y1] = 0.0                      # <-- the B1 fix
    return chi


def m_of(n, b):
    return max(1, int(round(b * n)))


def alpha_of(ns, cs):
    return float(np.polyfit(np.log(ns), np.log(cs), 1)[0])


# ---------------------------------------------------------------- B2 control
def control_compact_support(chi, n, c):
    """The control review-r1 B2 requires.  It must FAIL on the r1 builders and
    PASS on the r2 builders.  Returns (chi[-1]==0, tail max ==0, both)."""
    _, y1, _ = _collar(n, c)
    ok_last = bool(chi[-1] == 0.0)
    tail = chi[int(np.ceil(y1)) + 1:]
    ok_tail = bool(tail.max() == 0.0) if tail.size else True
    return ok_last, ok_tail, (ok_last and ok_tail)


def main():
    print("Package 321 r2 explore: CORRECTED compact-support profile")
    print("=" * 74)

    # ---- (0) B2: the control fires on the r1 code and passes on the r2 code
    print("\n(0) B2 control on the compact-support construction:")
    for n in (64, 128, 256):
        for c in (0.1, 0.25, 0.5):
            old = compact_chi_r1_broken(n, c)
            new = compact_chi(n, c)
            o1, o2, of = control_compact_support(old, n, c)
            n1, n2, nf = control_compact_support(new, n, c)
            print("  n=%-4d c=%.2f  r1(broken): chi[-1]=%.6f tail.max=%.6f -> control fires (must be True): %s"
                  "  | r2(corrected): chi[-1]=%.6f tail.max=%.6f -> passes: %s"
                  % (n, c, old[-1], old[int(np.ceil(_collar(n, c)[1])) + 1:].max(), (not of),
                     new[-1], new[int(np.ceil(_collar(n, c)[1])) + 1:].max(), nf))
            assert (not of), "B2 control does NOT fire on the r1 code -- the control is dead"
            assert nf, "B2 control fails on the r2 corrected code"
    # the C^1 variant had the identical bug
    old1 = c1_chi_r1_broken(128, 0.25)
    o1, o2, of1 = control_compact_support(old1, 128, 0.25)
    n1, n2, nf1 = control_compact_support(smooth_step_c1_chi(128, 0.25), 128, 0.25)
    print("  C^1 variant: r1 chi[-1]=%.6f control fires: %s | r2 chi[-1]=%.6f passes: %s"
          % (old1[-1], (not of1), smooth_step_c1_chi(128, 0.25)[-1], nf1))
    assert (not of1) and nf1
    # tanh non-compactness control (kept from r1)
    chit = tanh_chi(64, 0.25 * 64)
    fired = not (chit[:20].max() == 1.0 and chit[-20:].min() == 0.0)
    print("  control (kept): tanh profile is not exactly 0/1 at the edges: %s" % fired)
    assert fired
    # exact-C^inf step endpoints
    e0, e1 = smooth_step_exact(0.0), smooth_step_exact(1.0)
    print("  exact C^inf step: S(0)=%.1e S(1)=%.12f (must be 0 and 1)" % (e0, e1))
    assert e0 == 0.0 and abs(e1 - 1.0) < 1e-12
    # m10: the 400-point table error against the table's OWN continuum limit.
    # (The exact mollifier step is a DIFFERENT C^inf step, 5.8e-2 away, not a
    # refinement of the table; comparing them would misreport the table error.)
    ts = np.linspace(0.0, 1.0, 200001)
    uF, cF = np.linspace(0.0, 1.0, 200000), None
    phi = np.exp(-1.0 / (uF * (1.0 - uF) + 1e-300))
    phi[0] = 0.0
    phi[-1] = 0.0
    cF = np.concatenate([[0.0], np.cumsum(0.5 * (phi[1:] + phi[:-1]) * (uF[1] - uF[0]))])
    cF = cF / cF[-1]
    print("  m10: max|S_400 - S_200000| over 200001 points = %.4e (the table error)"
          % float(np.max(np.abs(smooth_step(ts) - np.interp(ts, uF, cF)))))
    n_, c_ = 128, 0.25
    y0_, y1_, ds_ = _collar(n_, c_)
    yy = np.arange(n_, dtype=float)
    ins_ = (yy >= y0_) & (yy <= y1_)
    tt_ = np.clip((y1_ - yy[ins_]) / ds_, 0.0, 1.0)
    print("  m10: at the %d lattice collar sites of n=128, c=0.25: max|dS| = %.4e"
          % (int(ins_.sum()),
             float(np.max(np.abs(smooth_step(tt_) - np.interp(tt_, uF, cF))))))
    print("  m10: the exact mollifier step differs from the table step by %.3e -- a DIFFERENT"
          % float(np.max(np.abs(smooth_step(ts) - smooth_step_exact(ts)))))
    print("       C^inf step, not a refinement of the table.")

    # ---- (1) structure of the profile difference g: what B1 actually changed
    print("\n(1) structure of g = (chi_y - chi_{y+m})^2, b=0.1 (B1 diagnostic):")
    for n in (64, 128, 256):
        m = m_of(n, 0.1)
        for lab, ch in (("r1 broken pulse", compact_chi_r1_broken(n, 0.25)),
                        ("r2 corrected step", compact_chi(n, 0.25)),
                        ("sharp", sharp_chi(n))):
            g = (ch[:n - m] - ch[m:]) ** 2
            nz = np.nonzero(g > 0)[0]
            print("  n=%-4d %-18s supp len=%-4d max g=%.6f  sum g=%.4f  #(g>0.9)=%d"
                  % (n, lab, len(nz), g.max(), g.sum(), int((g > 0.9).sum())))
        gt = (tanh_chi(n, 0.25 * n)[:n - m] - tanh_chi(n, 0.25 * n)[m:]) ** 2
        print("  n=%-4d %-18s supp = all %d  max g=%.6f  sum g=%.4f (exponential tails)"
              % (n, "tanh c=0.25", n, gt.max(), gt.sum()))

    # ---- (2) Richardson transfer still holds on the corrected profile
    print("\n(2) Richardson transfer of the item-228 closed form (corrected profile):")
    for (n, b, c) in ((16, 0.1, 0.25), (32, 0.1, 0.25), (24, 0.05, 0.15), (32, 0.2, 0.4)):
        m = m_of(n, b)
        bb = build_profile(1, n, m, compact_chi(n, c))
        ct, cr = c2_trace(bb), None
        from r2_limit_318 import richardson
        cr = richardson(bb)
        rel = abs(cr - ct) / max(abs(ct), 1e-15)
        print("  n=%-3d b=%.2f c=%.2f: C2_trace=%.8f C2_rich=%.8f rel=%.2e" % (n, b, c, ct, cr, rel))
        assert rel < 1e-6, "Richardson transfer failed on the corrected profile"

    # ---- (3) M3: growth table with the fit range stated as computed
    seq = (16, 24, 32, 48, 64, 96, 128, 192, 256)
    print("\n(3) M3 growth table.  Fit ranges stated explicitly; the r1 claim of")
    print("    'a log-log fit over n = 32..256' was wrong -- the r1 seq is 16..256.")
    for b in (0.05, 0.1, 0.2):
        print("  b = %.2f   m = round(bn) = %s%s"
              % (b, [m_of(n, b) for n in seq],
                 "   <-- m13: m clamped to 1 at n=16,24" if b == 0.05 else ""))
        cs = [c2_trace(build_profile(1, n, m_of(n, b), sharp_chi(n))) for n in seq]
        print("    sharp        a(16..256)=%+.3f  a(32..256)=%+.3f  a(<=128)=%+.3f  C2: %s"
              % (alpha_of(seq, cs), alpha_of(seq[2:], cs[2:]), alpha_of(seq[:7], cs[:7]),
                 " ".join("%.3e" % v for v in cs)))
        for c in (0.1, 0.25, 0.5):
            cs = [c2_trace(build_profile(1, n, m_of(n, b), compact_chi(n, c))) for n in seq]
            print("    compact c=%.2f a(16..256)=%+.3f  a(32..256)=%+.3f  a(<=128)=%+.3f  C2: %s"
                  % (c, alpha_of(seq, cs), alpha_of(seq[2:], cs[2:]), alpha_of(seq[:7], cs[:7]),
                     " ".join("%.3e" % v for v in cs)))
            if c == 0.1:
                # M3: the n=16 point has delta_s = 1.6, a single-site collar
                ds = 0.1 * 16
                y0, y1, _ = _collar(16, 0.1)
                ins = int(np.sum((np.arange(16) >= y0) & (np.arange(16) <= y1)))
                print("      M3 degenerate point: n=16, c=0.10 has delta_s=%.1f spanning %d site(s);"
                      % (ds, ins))
                print("      excluding n=16 gives a(24..256)=%+.3f (vs %+.3f including it)"
                      % (alpha_of(seq[1:], cs[1:]), alpha_of(seq, cs)))
        cs = [c2_trace(build_profile(1, n, m_of(n, b), tanh_chi(n, 0.25 * n))) for n in seq]
        print("    tanh  c=0.25 a(16..256)=%+.3f  a(32..256)=%+.3f  a(<=128)=%+.3f  C2: %s"
              % (alpha_of(seq, cs), alpha_of(seq[2:], cs[2:]), alpha_of(seq[:7], cs[:7]),
                 " ".join("%.3e" % v for v in cs)))

    # ---- (4) M6: the tanh exponent, scoped to b and to the fit range
    print("\n(4) M6: tanh c=0.25 fitted exponent by b, on both computed ranges.")
    print("    appH L3158 records (-0.24, -0.01, +0.13) for b=0.05,0.1,0.2 over n<=128.")
    seq7 = (16, 24, 32, 48, 64, 96, 128)
    for b in (0.05, 0.1, 0.2):
        cs = [c2_trace(build_profile(1, n, m_of(n, b), tanh_chi(n, 0.25 * n))) for n in seq7]
        print("    b=%.2f: a(16..128, seq7)=%+.3f   a(16..256)=%+.3f"
              % (b, alpha_of(seq7, cs),
                 alpha_of(seq, [c2_trace(build_profile(1, n, m_of(n, b), tanh_chi(n, 0.25 * n)))
                                for n in seq])))

    # ---- (5) M2 / N4: smoothness-class control on the CORRECTED profiles
    print("\n(5) M2/N4 smoothness-class control on the corrected profiles, b=0.1:")
    for c in (0.25,):
        for n in (32, 64, 128):
            m = m_of(n, 0.1)
            c_inf = c2_trace(build_profile(1, n, m, compact_chi(n, c)))
            c_1 = c2_trace(build_profile(1, n, m, smooth_step_c1_chi(n, c)))
            c_ex = c2_trace(build_profile(1, n, m, compact_chi(n, c, step=smooth_step_exact)))
            print("  n=%-4d C2(table-C^inf)=%.6e  C2(C^1)=%.6e  rel=%.3f  |  C2(exact-C^inf)=%.6e"
                  % (n, c_inf, c_1, abs(c_inf - c_1) / max(c_inf, 1e-15), c_ex))

    # ---- (6) exact-C^inf variant growth (m10 follow-up)
    print("\n(6) exact-C^inf step variant, b=0.1, c=0.25, n=16..1024:")
    big = (16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512, 768, 1024)
    cs = [c2_trace(build_profile(1, n, m_of(n, 0.1), compact_chi(n, 0.25, step=smooth_step_exact)))
          for n in big]
    print("    C2: %s" % " ".join("%.4e" % v for v in cs))
    print("    a(16..1024)=%+.3f  a(64..1024)=%+.3f  a(256..1024)=%+.3f"
          % (alpha_of(big, cs), alpha_of(big[4:], cs[4:]), alpha_of(big[8:], cs[8:])))

    # ---- (7) ||Xi||_F^2 and the area-law comparison
    print("\n(7) ||Xi||_F^2 and C_2 for the corrected compact profile, b=0.1:")
    for c in (0.1, 0.25, 0.5):
        for n in (32, 64, 128, 256):
            m = m_of(n, 0.1)
            bb = build_profile(1, n, m, compact_chi(n, c))
            print("  c=%.2f n=%-4d m=%-3d ||Xi||^2=%.4e  C2=%.4e  sharp m/2=%.2f"
                  % (c, n, m, float(np.sum(bb["Xi"] ** 2)), c2_trace(bb), m / 2.0))

    print("\nDone (exploratory).  B1 fixed; B2 control fires on r1 and passes on r2.")
    return 0


if __name__ == "__main__":
    sys.exit(main())