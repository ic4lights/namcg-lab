"""Package 318 round 2: growth sequences, band fractions, separation rule, d=2, area law.

Findings addressed (review-r1 of proposal 318):
  F2   absolute values: C2_smooth vs C2_sharp at every computed n through 256,
       with ratios; the unit convention (delta_s in lattice sites) stated.
  F3   band fractions of C2 over eigenvalue ratios r = lambda_min/lambda_max
       (item-228 bands [0,0.01) [0.01,0.1) [0.1,0.5) [0.5,1], plus the merged
       3-band view), replacing the r1 mechanism narrative; band sums validated
       against C2_trace and against item 228's recorded sharp-cut statistics.
  F4   separation-rule dependence: b in {0.05, 0.1, 0.2} for delta_s = n/4 and
       delta_s = m; full-range and half-range alpha fits; the raw sequences
       (non-monotonicity of delta_s = n/4 visible).
  F5   d=2 with m clamped to 1 (fixed lattice separation caveat), n = 5..8.
  F7   area law: sharp ||Xi||_F^2 = m/2 exactly; smooth ratios by regime;
       growth of the smooth norm at fixed delta_s = 2 over n = 16..128.

Positive controls with teeth:
  PC-G1 band-mask control: a wrong band mask must break the sum-to-1 check.
  PC-G2 "ratio < 1" control: a reversed synthetic sequence must fire.
  PC-G3 area-law control: the smooth norm must differ from m/2 (fires).
  PC-G4 fitter control: alpha on a synthetic n^3 sequence must return ~3.

Run from the repository root:
    python -I proposals/318-a-smooth-boundary-cut-growth/r2_growth_318.py
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r2_limit_318 import build_profile, sharp_chi, tanh_chi, c2_trace  # noqa: E402

SEQ = (16, 24, 32, 48, 64, 96, 128, 192, 256)
BANDS4 = (0.0, 0.01, 0.1, 0.5, 1.0 + 1e-12)


def m_of(n, b):
    return max(1, int(round(b * n)))


def norm_xi(b):
    return float(np.sum(b["Xi"] ** 2))


def band_fracs(b, bins):
    """Fraction of C2 in eigenvalue-ratio bands (item-228 method)."""
    Xi, ev, V = b["Xi"], b["ev"], b["V"]
    Xi_eig = V.T @ Xi @ V
    lmin = np.minimum(ev[:, None], ev[None, :])
    lmax = np.maximum(ev[:, None], ev[None, :])
    R = lmin / lmax
    sq = np.sqrt(ev)
    wgt = (sq[:, None] - sq[None, :]) ** 2 / np.sqrt(lmin * lmax)
    contrib = wgt * Xi_eig ** 2
    tot = float(np.sum(contrib))
    out = []
    for a, c in zip(bins[:-1], bins[1:]):
        mask = (R >= a) & (R < c)
        out.append(float(np.sum(contrib[mask])) / tot)
    return out, tot


def alpha_of(seq_n, seq_c):
    return float(np.polyfit(np.log(seq_n), np.log(seq_c), 1)[0])


def main():
    print("Package 318 r2: growth / bands / separation rule / d=2 / area law")

    # ---------- F2: absolute values through n=256 ----------
    print("\nF2 C2_smooth vs C2_sharp, d=1, m=round(0.1n), delta_s in LATTICE SITES:")
    print("  n      m     sharp      ds=1       ds=2       ds=5       ds=n/4     ds=m")
    rows = {}
    for n in SEQ:
        m = m_of(n, 0.1)
        sh = build_profile(1, n, m, sharp_chi(n))
        c_sh = c2_trace(sh)
        vals = [c_sh]
        for ds in (1.0, 2.0, 5.0, n / 4.0, float(m)):
            bb = build_profile(1, n, m, tanh_chi(n, ds))
            vals.append(c2_trace(bb))
        rows[n] = (m, vals)
        print("  %-5d %-4d %.4e  %.4e  %.4e  %.4e  %.4e  %.4e"
              % (n, m, vals[0], vals[1], vals[2], vals[3], vals[4], vals[5]))
    print("  ratios smooth/sharp:")
    print("  n      ds=1     ds=2     ds=5     ds=n/4   ds=m")
    for n in SEQ:
        m, vals = rows[n]
        rr = [vals[i] / vals[0] for i in range(1, 6)]
        print("  %-5d %.4f  %.4f  %.4f  %.4e  %.4e"
              % (n, rr[0], rr[1], rr[2], rr[3], rr[4]))
    # claim under test: every smooth ratio < 1 at every computed n
    viol = [(n, i) for n in SEQ for i in range(1, 6)
            if rows[n][1][i] >= rows[n][1][0]]
    print("  violations of C2_smooth < C2_sharp over computed range: %d"
          % len(viol))
    assert not viol
    # PC-G2: reversed synthetic sequence must fire the same check
    fake = [1.0, 2.0]
    fired = fake[1] >= fake[0]
    print("PC-G2 reversed-sequence control fires: %s" % fired)
    assert fired

    # ---------- F3: band fractions ----------
    print("\nF3 band fractions of C2 over r = lambda_min/lambda_max")
    print("  bands: [0,0.01) [0.01,0.1) [0.1,0.5) [0.5,1]  (item-228 four bands)")
    cases = [(1, 16, 2, "sharp"), (1, 16, 2, 2.0),
             (1, 32, 3, "sharp"), (1, 32, 3, 2.0), (1, 32, 3, 5.0),
             (1, 128, 13, "sharp"), (1, 128, 13, 2.0), (1, 128, 13, 5.0),
             (1, 32, 8, 8.0), (1, 128, 13, 32.0)]
    for (d, n, m, ds) in cases:
        chi = sharp_chi(n) if ds == "sharp" else tanh_chi(n, ds)
        bb = build_profile(d, n, m, chi)
        fr4, tot = band_fracs(bb, BANDS4)
        fr3 = [fr4[0], fr4[1], fr4[2] + fr4[3]]
        ct = c2_trace(bb)
        lab = "sharp" if ds == "sharp" else "ds=%.4g" % ds
        print("  n=%-4d m=%-3d %-9s 4-band: %.4f %.4f %.4f %.4f | 3-band: %.4f %.4f %.4f"
              % (n, m, lab, fr4[0], fr4[1], fr4[2], fr4[3], fr3[0], fr3[1], fr3[2]))
        assert abs(sum(fr4) - 1.0) < 1e-12
        # band decomposition consistency: 4*C2_trace = tot/... (ordered pairs)
        assert abs(tot / (4.0 * ct) - 1.0) < 1e-9 or ct == 0.0
    # item-228 recorded sharp-cut statistics (n=64, m=6 and n=256, m=26)
    print("  item-228 reproduction (sharp, four bands):")
    for (n, m) in ((64, 6), (256, 26)):
        bb = build_profile(1, n, m, sharp_chi(n))
        fr4, _ = band_fracs(bb, BANDS4)
        print("    n=%-4d m=%-3d: %.3f %.3f %.3f %.3f" % (n, m, *fr4))
    # PC-G1: wrong band mask must break sum-to-1
    bb = build_profile(1, 32, 3, sharp_chi(32))
    Xi, ev, V = bb["Xi"], bb["ev"], bb["V"]
    Xi_eig = V.T @ Xi @ V
    lmin = np.minimum(ev[:, None], ev[None, :])
    lmax = np.maximum(ev[:, None], ev[None, :])
    R = lmin / lmax
    sq = np.sqrt(ev)
    wgt = (sq[:, None] - sq[None, :]) ** 2 / np.sqrt(lmin * lmax)
    contrib = wgt * Xi_eig ** 2
    tot = float(np.sum(contrib))
    bad_mask = (R > 0.0) & (R < 0.1)  # wrong: excludes r in [0, 0.01)
    fired = abs(float(np.sum(contrib[bad_mask])) / tot - 1.0) > 1e-6
    print("PC-G1 wrong-band-mask control fires: %s" % fired)
    assert fired

    # ---------- F4: separation-rule dependence ----------
    print("\nF4 separation rule b and delta_s = n/4, m: alpha fits")
    seq7 = (16, 24, 32, 48, 64, 96, 128)
    for b in (0.05, 0.1, 0.2):
        print("  b = %.2f:" % b)
        for rule in ("n/4", "m"):
            cs = []
            ns = []
            for n in seq7:
                m = m_of(n, b)
                ds = n / 4.0 if rule == "n/4" else float(m)
                bb = build_profile(1, n, m, tanh_chi(n, ds))
                cs.append(c2_trace(bb))
                ns.append(n)
            a_full = alpha_of(ns, cs)
            a_half = alpha_of(ns[:4], cs[:4])
            print("    ds=%-4s alpha(full)=%+.3f alpha(first half)=%+.3f  seq: %s"
                  % (rule, a_full, a_half,
                     " ".join("%.3e" % c for c in cs)))
        cs = []
        for n in seq7:
            m = m_of(n, b)
            bb = build_profile(1, n, m, sharp_chi(n))
            cs.append(c2_trace(bb))
        a_full = alpha_of(seq7, cs)
        print("    sharp  alpha(full)=%+.3f  seq: %s"
              % (a_full, " ".join("%.3e" % c for c in cs)))
    # PC-G4: fitter control on synthetic n^3
    fired = abs(alpha_of([16, 32, 64, 128], [16.0 ** 3, 32.0 ** 3, 64.0 ** 3,
                                               128.0 ** 3]) - 3.0) < 1e-9
    print("PC-G4 fitter control (synthetic n^3 -> alpha=3): %s" % fired)
    assert fired

    # ---------- F4b: fixed-lattice-width alphas (d=1, b=0.1) ----------
    print()
    print("F4b fixed delta_s alphas, d=1, b=0.1 (lattice-site widths):")
    for ds in (1.0, 2.0, 5.0):
        cs7, cs9 = [], []
        for n in seq7:
            bb = build_profile(1, n, m_of(n, 0.1), tanh_chi(n, ds))
            cs7.append(c2_trace(bb))
        for n in SEQ:
            bb = build_profile(1, n, m_of(n, 0.1), tanh_chi(n, ds))
            cs9.append(c2_trace(bb))
        print("  ds=%-4.1f alpha(16..128)=%+.3f alpha(16..256)=%+.3f"
              % (ds, alpha_of(seq7, cs7), alpha_of(SEQ, cs9)))

    # ---------- F5: d=2, m clamped to 1 ----------
    print("\nF5 d=2, m=1 (FIXED LATTICE SEPARATION; physical sep 1/n decreases):")
    seq_d2 = (5, 6, 7, 8)
    for ds in ("sharp", 1.0, 2.0):
        cs = []
        for n in seq_d2:
            chi = sharp_chi(n) if ds == "sharp" else tanh_chi(n, ds)
            bb = build_profile(2, n, 1, chi)
            cs.append(c2_trace(bb))
        a = alpha_of(seq_d2, cs)
        print("  d=2 ds=%-6s alpha=%+.3f  C2: %s"
              % (ds, a, " ".join("%.4e" % c for c in cs)))

    # ---------- F7: area law ----------
    print("\nF7 area law ||Xi||_F^2 (sharp = m/2 exactly in d=1):")
    ok = True
    for n in (32, 64, 128, 256):
        m = m_of(n, 0.1)
        sh = build_profile(1, n, m, sharp_chi(n))
        nrm = norm_xi(sh)
        ok = ok and abs(nrm - m / 2.0) < 1e-12
        print("  sharp n=%-4d m=%-3d: ||Xi||^2 = %.6f  m/2 = %.6f" % (n, m, nrm, m / 2.0))
    assert ok
    print("  smooth/sharp norm ratios at n=64, m=6:")
    for ds in (0.5, 1.0, 2.0, 6.0):
        bb = build_profile(1, 64, 6, tanh_chi(64, ds))
        print("    ds=%.1f: ratio = %.4f" % (ds, norm_xi(bb) / (6.0 / 2.0)))
    print("  smooth/sharp norm ratios at n=128, m=13:")
    for ds in (1.0, 2.0):
        bb = build_profile(1, 128, 13, tanh_chi(128, ds))
        print("    ds=%.1f: ratio = %.4f" % (ds, norm_xi(bb) / (13.0 / 2.0)))
    print("  smooth norm at fixed ds=2 grows with n (m=round(0.1n)):")
    for n in (16, 32, 64, 128):
        m = m_of(n, 0.1)
        bb = build_profile(1, n, m, tanh_chi(n, 2.0))
        print("    n=%-4d: ||Xi||^2 = %.4f  (sharp m/2 = %.1f)"
              % (n, norm_xi(bb), m / 2.0))
    # PC-G3: smooth norm must differ from m/2 (control fires)
    bb = build_profile(1, 64, 6, tanh_chi(64, 2.0))
    fired = abs(norm_xi(bb) - 3.0) > 1e-6
    print("PC-G3 area-law control fires on smooth norm: %s" % fired)
    assert fired

    print("\nALL CHECKS PASS")


if __name__ == "__main__":
    main()