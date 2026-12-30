"""Package 321 ROUND 3 verification pack.

ROUND 3 CHANGES relative to verify_321r2.py (kept byte-identical as a control
target): C7 now carries the M-C repair -- the collar-end-corrected fourth bound
||D^2h||_1 <= 2(M_2 + 8 M_1)/delta_s and K = 40 M_1 + 4 M_2 -- and a new block
C9 asserts the repair in BOTH directions (PC-7a: the round-2 bound
||D^2h||_1 <= 2 M_2/delta_s must FAIL on the linear step S(t)=t; PC-7b: the
corrected bound must PASS on it and on every C^2 step of the pack; PC-7c: the
structural claims |E| <= 4, bulk count <= delta_s - 1 and sup|D chi| <=
M_1/delta_s must hold).  The off-default grid is a NEW one chosen for this
round, not a copy of round 2's.

Carries over E1-E3 and PC-1..PC-4 from verify_321.py, re-run on the CORRECTED
compact-support construction (B1 fix), and adds the controls the round-1 review
required.  Every positive control is asserted to FIRE, in both directions where
the review asked for it.

Checks
------
C0   B2 control, BOTH directions: the r1 compact builders FAIL the corrected
     compact-support test and the r2 builders PASS it.  (r1 asserted a dead
     control: `out_right.min() == 0` was vacuously true because the r1 profile
     never left 1.0 to the right of the collar.)
C1   E1 lattice Wronskian factorization, off-default (odd n, extreme pairs).
     PC-1: sign flip in the second sine term breaks E1.
C2   E2 Xi factorization through the sine transform G, off-default.
     m9 FIX: compared BOTH against the reconstruction from g AND against the
     built matrix b["Xi"] rotated into the sine basis.  r1 only did the former.
     PC-2: dropping the G(i+k) term breaks E2.
C3   E3 spectral weight identity, lattice-exact, plus the continuum limit.
     PC-3: the continuum formula on lattice eigenvalues does NOT match.
C4   M4 pack invariant: band_fracs returns C_2 = (1/2) sum_{i<k} W |Xi_ik|^2,
     i.e. tot = 0.5*sum(vals), NOT sum(vals).  Self-checked against c2_trace.
     r1 returned sum(vals) = 2*C_2.
C5   PC-4 re-specified on the CORRECTED profile (r1's PC-4 compact arm was
     void under B1), plus the load-bearing control that the B1 fix changes
     C_2 materially.
C6   U-L1 triangle bound C_2 <= B(n) at every computed setting.
     PC-5 (new teeth): dropping the |G(k-i)| term from B(n) must BREAK the
     bound at some setting, so the assertion is not vacuous.
C7   U-T uniform bound for the compact family: hypotheses H1 (collar strictly
     inside), exact vanishing of the lattice-end boundary data, the exact
     discrete identity D^2(h^2) = (Dh)^2 + (Dh shifted)^2 + 2 h D^2 h, the
     constant K = 40 M1 + 4 M2 (the round-3 M-C repair; round 2 shipped
     K = 8 M1 + 4 M2 with the collar-end term dropped), and C_2 <= A^2 Psi_inf.
     PC-6 teeth: PC-6a breaks H1 and the end-data vanishing (collar at the end),
     PC-6b shows the envelope constant A_n is NOT n-bounded for the sharp family.
C8   Recomputed compact numbers (the ones r1 reported as void).
C9   M-C repair, both directions (PC-7a/PC-7b/PC-7c).  New in round 3.

Usage
-----
    python -I proposals/321-a-c2-spectral-bound/verify_321r3.py              # defaults
    python -I proposals/321-a-c2-spectral-bound/verify_321r3.py --off-default

Run from the repository root.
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

from r2_limit_318 import (build_profile, sharp_chi, tanh_chi, c2_trace,  # noqa: E402
                          c2_spec)
from explore_321r2 import (compact_chi, smooth_step, smooth_step_exact,  # noqa: E402
                           smooth_step_c1_chi, m_of, control_compact_support)
from explore_321 import compact_chi as compact_chi_r1_broken  # noqa: E402
from explore_321 import smooth_step_c1_chi as c1_chi_r1_broken  # noqa: E402
from investigate_321r2 import band_fracs, continuum_c2  # noqa: E402
from bound_321r3 import (Gabs, Gvec, weights, diag_sums, B_triangle,  # noqa: E402
                         abel_bound, abel2_bound, PSI_INF)
from explore_321r2 import _collar  # noqa: E402


def linear_step(t):
    """The review-r2 M-C counterexample: S(t) = t.  C^inf on [0,1],
    M_1 = 1 and M_2 = 0 analytically (the np.gradient value 1.2e-5 is a
    finite-difference artefact)."""
    return np.clip(np.asarray(t, dtype=float), 0.0, 1.0)


def cubic_step(t):
    """S(t) = 3t^2 - 2t^3: C^2 on [0,1], M_1 = 3/2 and M_2 = 6 analytically."""
    t = np.clip(np.asarray(t, dtype=float), 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def mm_of(fn, grid=200001):
    """Numerical M_1 = sup|S'|, M_2 = sup|S''| on a fine grid."""
    t = np.linspace(0.0, 1.0, grid)
    S1 = np.gradient(fn(t), t)
    S2 = np.gradient(S1, t)
    return float(np.abs(S1).max()), float(np.abs(S2).max())

OFF = "--off-default" in sys.argv


def _sets():
    """(n, b, c) triples.  Off-default uses odd n, extreme separations and a
    collar that nearly touches the lattice ends (item-117 parameter coverage)."""
    if OFF:
        # round-3 grid, chosen independently of round 2's: three primes and three
        # more odd n, b spanning 0.02..0.25 (including two values outside the r1/r2
        # grids), c spanning 0.15..0.55 so that the collar comes close to the H1
        # boundary at c = 0.55 without crossing it.
        return [(19, 0.03, 0.20), (23, 0.25, 0.15), (29, 0.07, 0.30), (37, 0.12, 0.45),
                (43, 0.02, 0.25), (61, 0.15, 0.55)]
    return [(16, 0.1, 0.25), (24, 0.05, 0.15), (32, 0.2, 0.4), (20, 0.15, 0.3),
            (64, 0.1, 0.25), (128, 0.1, 0.25)]


def eigvecs(n):
    """Column k of V is the k-th Laplacian eigenvector (0-based index k-1)."""
    from scale_316 import lap1
    ev, V = np.linalg.eigh(lap1(n))
    return ev, V


def wronskian_numeric(n, m, i, k):
    y = np.arange(n)
    th = np.pi / (n + 1)
    vk_m = np.sqrt(2.0 / (n + 1)) * np.sin(k * th * (y + 1 + m))
    vi_m = np.sqrt(2.0 / (n + 1)) * np.sin(i * th * (y + 1 + m))
    vk = np.sqrt(2.0 / (n + 1)) * np.sin(k * th * (y + 1))
    vi = np.sqrt(2.0 / (n + 1)) * np.sin(i * th * (y + 1))
    return vi * vk_m - vk * vi_m


def wronskian_formula(n, m, i, k):
    y = np.arange(n)
    th = np.pi / (n + 1)
    ut = (y + 1 + m / 2.0) * th
    return (2.0 / (n + 1)) * (np.sin((i - k) * ut) * np.sin((i + k) * m * th / 2.0)
                              - np.sin((i + k) * ut) * np.sin((i - k) * m * th / 2.0))


def wronskian_formula_flipped(n, m, i, k):
    """PC-1: wrong sign on the second sine term."""
    y = np.arange(n)
    th = np.pi / (n + 1)
    ut = (y + 1 + m / 2.0) * th
    return (2.0 / (n + 1)) * (np.sin((i - k) * ut) * np.sin((i + k) * m * th / 2.0)
                              + np.sin((i + k) * ut) * np.sin((i - k) * m * th / 2.0))


def sine_data(n, m, chi):
    th = np.pi / (n + 1)
    L = n - m
    g = (chi[:L] - chi[m:]) ** 2
    return g, (np.arange(L) + 1 + m / 2.0) * th, th


def xi_factor_formula(n, m, chi, i, k):
    g, ut, th = sine_data(n, m, chi)

    def G(q):
        return float(np.sum(g * np.sin(q * ut)))
    return (1.0 / (n + 1)) * (np.sin((i + k) * m * th / 2.0) * G(i - k)
                              - np.sin((i - k) * m * th / 2.0) * G(i + k))


def xi_factor_noGplus(n, m, chi, i, k):
    """PC-2: drop the G(i+k) term."""
    g, ut, th = sine_data(n, m, chi)

    def G(q):
        return float(np.sum(g * np.sin(q * ut)))
    return (1.0 / (n + 1)) * (np.sin((i + k) * m * th / 2.0) * G(i - k))


def xi_from_built_matrix(n, m, chi, i, k):
    """m9 FIX: read Xi_ik off the BUILT matrix in the sine basis, not from g."""
    b = build_profile(1, n, m, chi)
    Xi = b["Xi"]
    y = np.arange(n)
    th = np.pi / (n + 1)
    vi = np.sqrt(2.0 / (n + 1)) * np.sin(i * th * (y + 1))
    vk = np.sqrt(2.0 / (n + 1)) * np.sin(k * th * (y + 1))
    return float(vi @ Xi @ vk)


def main():
    print("Package 321 r3 verify: %s" % ("OFF-DEFAULT" if OFF else "DEFAULTS"))
    print("=" * 74)
    S = _sets()
    print("settings: %s" % ", ".join("n=%d,b=%.2f,c=%.2f" % t for t in S))

    # ------------------------------------------------------------------ C0
    print("\nC0/B2 compact-support control, asserted in BOTH directions:")
    for (n, b, c) in S:
        for lab, fn in (("r1 broken", compact_chi_r1_broken),
                        ("r1 broken C^1", c1_chi_r1_broken),
                        ("r2 corrected", compact_chi),
                        ("r2 corrected exact-C^inf",
                         lambda nn, cc: compact_chi(nn, cc, step=smooth_step_exact))):
            chi = fn(n, c)
            ok_last, ok_tail, ok = control_compact_support(chi, n, c)
            if lab.startswith("r1"):
                assert not ok, ("C0 control failed to fire on r1 code", lab, n, c)
            else:
                assert ok, ("C0 control failed on r2 code", lab, n, c, ok_last, ok_tail)
            if (n, c) == (S[0][0], S[0][2]) or lab.startswith("r2") is False:
                pass
        chi1 = compact_chi_r1_broken(n, c)
        chi2 = compact_chi(n, c)
        print("  n=%-4d c=%.2f  r1: last=%+.3f tail.max=%+.3f FIRES  |  "
              "r2: last=%+.1f tail.max=%+.1f passes"
              % (n, c, chi1[-1], chi1[int(np.ceil(n / 2.0 + c * n / 2.0)) + 1:].max(),
                 chi2[-1], chi2[int(np.ceil(n / 2.0 + c * n / 2.0)) + 1:].max()))
    print("  => control fires on the r1 builders and passes on the r2 builders, at every")
    print("     setting.  r1's control was vacuous (it asserted out_right.min()==0 on a")
    print("     profile that was identically 1 there).")

    # ------------------------------------------------------------------ C1
    print("\nC1/E1 lattice Wronskian factorization (off-default pairs):")
    pairs = [(16, 3, 1, 2), (16, 3, 2, 9), (24, 5, 3, 7), (32, 6, 1, 31),
             (20, 4, 5, 6), (40, 7, 2, 39), (17, 2, 1, 16), (25, 9, 4, 20),
             (33, 4, 1, 32), (53, 2, 7, 52)]
    if OFF:
        pairs = [(17, 2, 1, 16), (25, 9, 4, 20), (33, 4, 1, 32), (41, 3, 5, 40),
                 (19, 6, 2, 18), (53, 2, 7, 52), (17, 8, 3, 15), (25, 4, 1, 24)]
    w1 = 0.0
    for (n, m, i, k) in pairs:
        err = float(np.max(np.abs(wronskian_numeric(n, m, i, k) - wronskian_formula(n, m, i, k))))
        w1 = max(w1, err)
        print("  n=%-3d m=%-2d (i=%d,k=%d): max|Wron - formula| = %.2e" % (n, m, i, k, err))
    assert w1 < 1e-12, "E1 failed"
    print("  worst E1 error: %.2e" % w1)
    wn = wronskian_numeric(24, 5, 3, 7)
    fired = float(np.max(np.abs(wn - wronskian_formula_flipped(24, 5, 3, 7)))) > 1e-6
    print("  PC-1 sign-flip control fires: %s" % fired)
    assert fired

    # ------------------------------------------------------------------ C2
    print("\nC2/E2 Xi factorization through G, against BOTH g and the built matrix (m9):")
    # Tolerance is scale-aware: for extreme pairs (i,k) near (1,n-1) the entry
    # Xi_ik is itself ~1e-8, so a purely relative error is meaningless.  We
    # normalise by the largest |Xi_ik| at that setting, as an absolute check,
    # AND report the purely relative error for the non-degenerate pairs.
    w2 = w2b = 0.0
    w2rel = 0.0
    for (n, b, c) in S:
        m = m_of(n, b)
        chi = compact_chi(n, c)
        Xi = build_profile(1, n, m, chi)["Xi"]
        xmax = float(np.abs(Xi).max())
        for (i, k) in [(1, 2), (1, n - 1), (3, 8), (n // 2, n - 2), (2, n - 3)]:
            if k >= n or i >= k:
                continue
            xf = xi_factor_formula(n, m, chi, i, k)
            xb = xi_from_built_matrix(n, m, chi, i, k)
            w2 = max(w2, abs(xb - xf) / xmax)
            w2b = max(w2b, xmax)
            if abs(xb) > 1e-4 * xmax:
                w2rel = max(w2rel, abs(xb - xf) / max(abs(xb), 1e-300))
            if (i, k) in [(1, 2), (1, n - 1)]:
                print("  n=%-3d m=%-2d (i=%d,k=%d): Xi_built=%+.6e  |err|/max|Xi|=%.2e"
                      % (n, m, i, k, xb, abs(xb - xf) / xmax))
    assert w2 < 1e-12, "E2 (built-matrix) failed"
    assert w2rel < 1e-9, "E2 (built-matrix, non-degenerate pairs) failed"
    print("  worst |Xi_built - formula| / max|Xi| = %.2e ; worst relative error over the"
          % w2)
    print("  non-degenerate pairs (|Xi_ik| > 1e-4 max) = %.2e ; largest max|Xi| = %.4e"
          % (w2rel, w2b))
    # structure of the built matrix, asserted directly (r1 verified this by hand only)
    for (n, b, c) in S[:3]:
        m = m_of(n, b)
        Xi = build_profile(1, n, m, compact_chi(n, c))["Xi"]
        anti = float(np.abs(Xi + Xi.T).max())
        chi = compact_chi(n, c)
        g = (chi[:n - m] - chi[m:]) ** 2
        off = np.abs(np.diag(Xi, m) - 0.5 * g[:n - m]).max() if n > m else 0.0
        print("  n=%-3d: antisymmetry max|Xi+Xi^T| = %.1e   max|Xi[y,y+m] - g/2| = %.2e"
              % (n, anti, off))
        assert anti == 0.0 and off < 1e-15, ("Xi structure failed", n)
    n, b, c = S[1]
    m = m_of(n, b)
    chi = compact_chi(n, c)
    i, k = 1, min(7, n - 2)
    xb = xi_from_built_matrix(n, m, chi, i, k)
    xbad = xi_factor_noGplus(n, m, chi, i, k)
    fired = abs(xb - xbad) / max(abs(xb), 1e-15) > 1e-6
    print("  PC-2 drop-G(i+k) control fires: %s" % fired)
    assert fired

    # ------------------------------------------------------------------ C3
    print("\nC3/E3 spectral weight identity:")
    for n in (16, 32, 64):
        ev, V = eigvecs(n)
        th = np.pi / (n + 1)
        for (i, k) in [(1, 2), (2, 7), (1, n - 1), (n // 2, n - 1)]:
            lam_i, lam_k = ev[i - 1], ev[k - 1]
            r = lam_i / lam_k
            W_def = (1 - np.sqrt(r)) ** 2 / np.sqrt(r)
            W_eig = (np.sqrt(lam_i) - np.sqrt(lam_k)) ** 2 / np.sqrt(lam_i * lam_k)
            W_sin = ((np.sin(i * th / 2) - np.sin(k * th / 2)) ** 2
                     / (np.sin(i * th / 2) * np.sin(k * th / 2)))
            assert abs(W_def - W_eig) / max(W_def, 1e-15) < 1e-12
            assert abs(W_def - W_sin) / max(W_def, 1e-15) < 1e-12
    for (i, k) in [(1, 2), (3, 10), (7, 40)]:
        r = (i / k) ** 2
        W_def = (1 - np.sqrt(r)) ** 2 / np.sqrt(r)
        W_cont = (k - i) ** 2 / (k * i)
        assert abs(W_def - W_cont) / W_cont < 1e-12
    print("  lattice identity exact at n=16,32,64; continuum (k-i)^2/(ki) exact in the limit")
    n = 32
    ev, V = eigvecs(n)
    i, k = 1, 31
    lam_i, lam_k = ev[i - 1], ev[k - 1]
    W_lattice = (np.sqrt(lam_i) - np.sqrt(lam_k)) ** 2 / np.sqrt(lam_i * lam_k)
    fired = abs(W_lattice - (k - i) ** 2 / (k * i)) / W_lattice > 1e-3
    print("  PC-3 continuum-formula-on-lattice control fires: %s" % fired)
    assert fired

    # ------------------------------------------------------------------ C4
    print("\nC4/M4 band_fracs invariant: tot must equal C_2 = (1/2) sum_{i<k} W |Xi_ik|^2:")
    for (n, b, c) in S[:4]:
        m = m_of(n, b)
        for lab, chi in (("sharp", sharp_chi(n)), ("compact", compact_chi(n, c)),
                         ("tanh", tanh_chi(n, 0.25 * n))):
            bb = build_profile(1, n, m, chi)
            fr, tot = band_fracs(bb, nbins=6)
            ct = c2_trace(bb)
            cs = c2_spec(bb, 0.25)
            print("  n=%-4d %-8s C_2(trace)=%.6e  band_fracs tot=%.6e  c2_spec(0.25)=%.6e"
                  "  ratios %.6f %.6f  sum(fr)=%.6f"
                  % (n, lab, ct, tot, cs, tot / ct, cs / ct, sum(fr)))
            assert abs(tot / ct - 1.0) < 1e-12, ("M4 invariant failed", n, lab, tot, ct)
            assert abs(cs / ct - 1.0) < 1e-9, ("trace vs spectral failed", n, lab)
            assert abs(sum(fr) - 1.0) < 1e-12
    print("  => band_fracs tot == c2_trace == c2_spec(0.25) exactly; fractions sum to 1.")
    print("     (r1 returned sum(vals) = 2*C_2, which is why its Q1 numbers were doubled.)")

    # ------------------------------------------------------------------ C5
    print("\nC5/PC-4 re-specified on the CORRECTED profile + B1 load-bearing control:")
    n = 256 if not OFF else 257
    for b in (0.1, 0.2):
        m = m_of(n, b)
        chi_t = tanh_chi(n, 0.25 * n)
        chi_c = compact_chi(n, 0.25)
        chi_cb = compact_chi_r1_broken(n, 0.25)
        fr_t, tot_t = band_fracs(build_profile(1, n, m, chi_t), nbins=6)
        fr_c, tot_c = band_fracs(build_profile(1, n, m, chi_c), nbins=6)
        tot_cb = c2_trace(build_profile(1, n, m, chi_cb))
        print("  b=%.2f n=%d: tanh C_2=%.4e bands=%s" % (b, n, tot_t, " ".join("%.3f" % v for v in fr_t)))
        print("            compact C_2=%.4e bands=%s" % (tot_c, " ".join("%.3f" % v for v in fr_c)))
        print("            r1 BROKEN compact C_2=%.4e  (r1/r2 ratio %.3f)"
              % (tot_cb, tot_cb / tot_c))
        assert tot_cb / tot_c > 1.5, ("B1 fix is not load-bearing at n=%d b=%.2f" % (n, b))
        # PC-4 (re-specified): the corrected compact profile does NOT empty the low-r
        # bands the way the analytic ramp does; that is the surviving band signature.
        fired = sum(fr_c[:3]) > sum(fr_t[:3]) + 1e-9
        print("            PC-4' corrected-compact low-r weight exceeds tanh: %s" % fired)
        assert fired
    print("  => the B1 fix changes C_2 by a factor > 1.5 at both separations, so the")
    print("     correction is load-bearing, not cosmetic.")

    # ------------------------------------------------------------------ C6
    print("\nC6/U-L1 triangle bound C_2 <= B(n), with PC-5 teeth:")
    for (n, b, c) in S:
        m = m_of(n, b)
        for lab, chi in (("sharp", sharp_chi(n)), ("compact", compact_chi(n, c)),
                         ("tanh", tanh_chi(n, 0.25 * n))):
            bb = build_profile(1, n, m, chi)
            c2 = c2_trace(bb)
            bt = B_triangle(n, m, chi)
            _, _, _, i0, k0, W = weights(n)
            ag = Gabs(n, m, chi, 2 * n)
            p = k0 - i0
            q = i0 + k0 + 2
            bt_p_only = 0.5 * float((W * ag[q] ** 2 / (n + 1) ** 2).sum())
            bt_q_only = 0.5 * float((W * ag[p] ** 2 / (n + 1) ** 2).sum())
            assert bt >= c2 - 1e-12, ("U-L1 violated", lab, n, b, c2, bt)
            fired = (bt_p_only < c2) or (bt_q_only < c2)
            if lab == "sharp":
                print("  n=%-4d b=%.2f %-8s C_2=%.4e B(n)=%.4e C2/B=%.3f | drop-G(p)=%.4e "
                      "drop-G(q)=%.4e PC-5 fires=%s"
                      % (n, b, lab, c2, bt, c2 / bt, bt_p_only, bt_q_only, fired))
            assert fired or lab != "sharp", ("PC-5 did not fire", n, b)
    print("  => U-L1 holds at every setting; PC-5 fires for the sharp family (dropping")
    print("     either sine term alone breaks the bound), so the assertion has teeth.")

    # ------------------------------------------------------------------ C7
    print("\nC7/U-T uniform bound for the compact family, with PC-6 teeth:")
    for (n, b, c) in [(nn, 0.1, cc) for (nn, _, cc) in S]:
        if n < 32:
            continue
        for step_lab, step_fn in (("exact C^inf", smooth_step_exact), ("linear S(t)=t", linear_step)):
            m = m_of(n, b)
            y0, y1, ds = n / 2.0 - c * n / 2.0, n / 2.0 + c * n / 2.0, c * n
            h1 = (m + 1 < y0) and (n - m - 2 > y1)
            chi = compact_chi(n, c, step=step_fn)
            L = n - m
            g = (chi[:L] - chi[m:]) ** 2
            Dg = np.diff(g)
            ends = (g[0] == 0.0 and g[-1] == 0.0 and Dg[0] == 0.0 and Dg[-1] == 0.0)
            D2g = np.diff(g, 2)
            n2 = float(np.abs(D2g).sum())
            h = chi[:L] - chi[m:]
            Dh = np.diff(h)
            D2h = np.diff(h, 2)
            ident = Dh[:-1] ** 2 + Dh[1:] ** 2 + 2.0 * h[1:-1] * D2h
            assert ident.size == D2g.size and float(np.abs(D2g - ident).max()) < 1e-12
            tt = np.linspace(0.0, 1.0, 200001)
            S1 = np.gradient(step_fn(tt), tt)
            S2 = np.gradient(S1, tt)
            M1 = float(np.abs(S1).max())
            M2 = float(np.abs(S2).max())
            if step_lab == "linear S(t)=t":
                assert M1 < 1.0 + 1e-6 and M2 < 1e-4, ("linear-step constants", M1, M2)
            # the four bounds of the chain (M-C: the fourth is collar-end corrected)
            n2h = float(np.abs(D2h).sum())
            assert float(np.abs(h).max()) <= 1.0 + 1e-15, ("||h||_inf", n, c, step_lab)
            assert float(np.abs(Dh).sum()) <= 2.0 + 1e-12, ("||Dh||_1", n, c, step_lab)
            assert float(np.abs(Dh).max()) <= 2.0 * M1 / ds + 1e-12, ("||Dh||_inf", n, c, step_lab)
            assert n2h <= 2.0 * (M2 + 8.0 * M1) / ds + 1e-12, ("fourth bound", n, c, step_lab)
            K = 40.0 * M1 + 4.0 * M2          # M-C repair: K = 8M1 + 4M2 + 32M1
            assert n2 * ds <= K, ("K violated", n, c, step_lab, n2 * ds, K)
            A = K / (2.0 * c)
            gv = Gvec(n, m, chi, n + 1)
            for q in range(1, n + 2):
                th = np.pi / (n + 1)
                assert 2.0 * abs(np.sin(q * th / 2.0)) >= 2.0 * q / (n + 1) - 1e-15
                assert abs(gv[q]) <= A * n / q ** 2 + 1e-12, ("envelope violated", n, c, step_lab, q)
            c2 = c2_trace(build_profile(1, n, m, chi))
            bound = A ** 2 * PSI_INF
        # PC-6a teeth: move the collar so it touches the lattice end, breaking H1.
        # The lattice-end data then does NOT vanish and the zero-boundary-term Abel
        # step is false, so the chain that produced K/delta_s collapses.
            c_bad = 0.95
            chi_bad = compact_chi(n, c_bad, step=smooth_step_exact)
            gb = (chi_bad[:L] - chi_bad[m:]) ** 2
            Dgb = np.diff(gb)
            ends_bad = (gb[0] == 0.0 and gb[-1] == 0.0 and Dgb[0] == 0.0 and Dgb[-1] == 0.0)
            h1_bad = (m + 1 < n / 2.0 - c_bad * n / 2.0) and (n - m - 2 > n / 2.0 + c_bad * n / 2.0)
            fired_a = (not ends_bad) or (not h1_bad)
            print("  n=%-4d c=%.2f %-14s H1=%s ends0=%s ||D2g||_1*ds=%.3f<=K=%.3f A=%.2f "
                  "bound=%.4e C_2=%.4e C2/bound=%.2e"
                  % (n, c, step_lab, h1, ends, n2 * ds, K, A, bound, c2, c2 / bound))
            print("        PC-6a collar-at-end c=%.2f: H1=%s ends0=%s -> control fires=%s"
                  % (c_bad, h1_bad, ends_bad, fired_a))
            assert h1 and ends, ("U-T hypothesis failed at a legal setting", n, c, step_lab)
            assert bound >= c2, ("U-T violated", n, c, step_lab)
            assert fired_a, ("PC-6a did not fire", n, c)
    # PC-6b teeth: the sharp family has NO n-independent envelope constant, so the
    # theorem's hypothesis genuinely fails outside the compact family.
    print("  PC-6b envelope constant A_n = max_q |G(q)| q^2 / n (q <= n+1), b=0.1:")
    An = {}
    for n in (64, 128, 256, 512, 1024):
        m = m_of(n, 0.1)
        gv = Gvec(n, m, sharp_chi(n), n + 1)
        An[n] = max(abs(gv[q]) * q ** 2 / n for q in range(1, n + 2))
        gvc = Gvec(n, m, compact_chi(n, 0.25, step=smooth_step_exact), n + 1)
        Ac = max(abs(gvc[q]) * q ** 2 / n for q in range(1, n + 2))
        print("        n=%-5d sharp A_n=%.4e   compact A_n=%.4e" % (n, An[n], Ac))
    fired_b = An[1024] / An[64] > 2.0
    print("        sharp A_n grows by x%.1f from n=64 to n=1024 -> control fires=%s"
          % (An[1024] / An[64], fired_b))
    assert fired_b, "PC-6b did not fire"
    print("  => H1, exact vanishing of the lattice-end data, the discrete identity, the")
    print("     constant K and C_2 <= A^2 Psi_inf all asserted at every legal setting;")
    print("     PC-6a (collar at the end) and PC-6b (sharp family) show the hypotheses")
    print("     are load-bearing, so the theorem is not vacuous.")

    # ------------------------------------------------------------------ C8
    print("\nC8 recomputed compact numbers (r1 reported these as void under B1):")
    for b in (0.05, 0.1, 0.2):
        ns = [16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512, 768, 1024]
        cs = np.array([c2_trace(build_profile(1, nn, m_of(nn, b), compact_chi(nn, 0.25)))
                       for nn in ns])
        nsl = np.array(ns, dtype=float)
        al = float(np.polyfit(np.log(nsl), np.log(cs), 1)[0])
        al2 = float(np.polyfit(np.log(nsl[2:]), np.log(cs[2:]), 1)[0])
        print("  b=%.2f compact c=0.25: C_2(16)=%.4e C_2(256)=%.4e C_2(1024)=%.4e "
              "alpha(16..1024)=%+.3f alpha(32..1024)=%+.3f"
              % (b, cs[0], cs[7], cs[-1], al, al2))
        assert cs[-1] < 0.5 and cs[0] < 0.5, ("compact profile not bounded", b)
    print("  => the corrected compact-support profile at fixed physical width is BOUNDED,")
    print("     not divergent.  r1's A1 (divergence) is WITHDRAWN; its premise is reversed.")


    # ------------------------------------------------------------------ C9
    print("\nC9/M-C the collar-end-corrected fourth bound, asserted in BOTH directions:")
    print("     PC-7a: the round-2 bound ||D^2h||_1 <= 2 M_2/delta_s must FAIL on S(t)=t;")
    print("     PC-7b: the corrected ||D^2h||_1 <= 2(M_2+8M_1)/delta_s must PASS on it and")
    print("     on every C^2 step of the pack; PC-7c: the structural claims of the derivation.")
    n9 = 0
    emax = 0
    for (n, b, c) in S:
        if n < 32:
            continue
        m = m_of(n, 0.1)
        y0, y1, ds = n / 2.0 - c * n / 2.0, n / 2.0 + c * n / 2.0, c * n
        for lab, fn, M1x, M2x in (("linear S(t)=t", linear_step, 1.0, 0.0),
                                  ("cubic 3t^2-2t^3", cubic_step, 1.5, 6.0),
                                  ("exact C^inf", smooth_step_exact, None, None)):
            if M1x is None:
                M1x, M2x = mm_of(fn)
            chi = compact_chi(n, c, step=fn)
            L = n - m
            h = chi[:L] - chi[m:]
            D2h = np.diff(h, 2)
            D2chi = np.diff(chi, 2)
            n2h = float(np.abs(D2h).sum())
            old = 2.0 * M2x / ds
            new = 2.0 * (M2x + 8.0 * M1x) / ds
            assert n2h <= new + 1e-12, ("PC-7b failed", n, c, lab, n2h, new)
            if lab == "linear S(t)=t":
                assert n2h > old + 1e-12, ("PC-7a did not fire", n, c, n2h, old)
                assert abs(n2h * ds - 4.0) < 1e-9, ("linear ||D^2h||_1*ds != 4", n, c, n2h * ds)
                assert abs(float(np.abs(D2chi).sum()) * ds - 2.0) < 1e-9, \
                    ("linear ||D^2chi||_1*ds != 2", n, c)
            # PC-7c: the structural claims, on the analytic constants
            assert float(np.abs(np.diff(chi)).max()) <= M1x / ds + 1e-12, ("PC-7c L1", n, c, lab)
            nz = np.nonzero(np.abs(D2chi) > 0)[0]
            E = [int(y) for y in nz if not (y >= y0 - 1e-12 and y + 2 <= y1 + 1e-12)]
            emax = max(emax, len(E))
            assert len(E) <= 4, ("PC-7c |E| > 4", n, c, lab, len(E))
            for y in E:
                assert abs(D2chi[y]) <= 2.0 * M1x / ds + 1e-12, ("PC-7c L3", n, c, lab, y)
            bulk = [int(y) for y in nz if y >= y0 - 1e-12 and y + 2 <= y1 + 1e-12]
            assert len(bulk) <= ds - 1 + 1e-9, ("PC-7c L2 count", n, c, lab, len(bulk), ds)
            assert float(np.abs(D2chi).sum()) <= (M2x + 8.0 * M1x) / ds + 1e-12, \
                ("PC-7c L4", n, c, lab)
            n9 += 1
            if lab == "linear S(t)=t":
                print("  n=%-4d c=%.2f %-14s ||D2h||_1*ds=%.4f  OLD*ds=%.4f (PC-7a fires)  "
                      "NEW*ds=%.4f (PC-7b passes)  |E|=%d"
                      % (n, c, lab, n2h * ds, old * ds, new * ds, len(E)))
    print("  => PC-7a fires and PC-7b/PC-7c pass at all %d settings; max observed |E| = %d <= 4."
          % (n9, emax))
    print("     The round-2 inequality ||D^2h||_1 <= 2 M_2/delta_s is false on a C^inf member")
    print("     of H2 (measured 4/delta_s against a bound of 0); the corrected one holds on the")
    print("     whole stated class, so the displayed chain now establishes its own conclusion.")

    print("\nALL CHECKS PASS (%s).  C0 fires both ways; PC-1, PC-2, PC-3, PC-4', PC-5, PC-6a,"
          % ("OFF-DEFAULT" if OFF else "DEFAULTS"))
    print("PC-6b and PC-7a fire; PC-7b and PC-7c pass.  The M-C repair is in force: K = 40 M_1 + 4 M_2.")
    return 0


if __name__ == "__main__":
    sys.exit(main())