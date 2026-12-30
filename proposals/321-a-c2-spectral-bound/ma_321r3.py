# -*- coding: utf-8 -*-
"""Package 321 round 3: independent check of the M-A reflection fold.

review-r2 finding M-A says the round-2 payload clause "with \\(n\\) replaced by
\\(r(q)\\)" is false as written: the reflection identity folds the ARGUMENT,
|G(q)| = |G(r(q))| with r(q) = min(q, 2(n+1)-q), and the envelope is then applied
at r(q) with n UNCHANGED.  Reading the clause literally substitutes r(q) for n
everywhere in the displayed envelope, including the (n+1)^2 numerator and the
delta_s = c n that produces A = K/(2c).

This script measures both readings on the full reflected range q in [1, 2n-1] for
the compact-support family, and asserts:

  PC-8a  the reflection identity |G(q)| = |G(r(q))| to machine precision, at
         every q, for every setting;
  PC-8b  the INTENDED reading |G(q)| <= A n / r(q)^2 holds at every q, with
         margin < 1;
  PC-8c  the LITERAL reading |G(q)| <= A r(q) / q^2 FAILS, i.e. its worst ratio
         exceeds 1 at every setting -- so the control has teeth and the
         round-2 clause is not merely ambiguous but false.

The round-3 payload ships the intended reading ("with \\(q\\) replaced by
\\(r(q)\\)").

Run from the repository root:
    python -I proposals/321-a-c2-spectral-bound/ma_321r3.py
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
S316 = os.path.join(os.path.dirname(HERE), "316-omega-eps-quasi-free-state")
S318 = os.path.join(os.path.dirname(HERE), "318-a-smooth-boundary-cut-growth")
for p in (HERE, S316, S318):
    sys.path.insert(0, p)

from explore_321r2 import smooth_step_exact, _collar, m_of  # noqa: E402
from bound_321r2 import Gvec  # noqa: E402
from mc_321r3 import linear_step, compact_chi_step, m1m2  # noqa: E402


def main():
    print("Package 321 r3: M-A, the reflection fold measured under both readings")
    print("=" * 78)
    print("envelope   |G(q)| <= ||D^2 g||_1 (n+1)^2/(4 q^2) <= A n/q^2,  A = K/(2c),")
    print("           K = 40 M_1 + 4 M_2 (the round-3 collar-end-corrected constant)")
    print("fold       r(q) = min(q, 2(n+1)-q);  |G(q)| = |G(r(q))| exactly")
    print("intended   bound at q is  A n / r(q)^2          (n unchanged)")
    print("literal    bound at q is  A r(q) / q^2          (n -> r(q) everywhere)")

    worst_int, worst_lit, worst_id = 0.0, 0.0, 0.0
    rows = []
    for n in (32, 64, 128, 256):
        for c in (0.25, 0.50):
            for lab, st in (("linear S(t)=t", linear_step),
                            ("exact C^inf mollifier", smooth_step_exact)):
                M1, M2, _s0, _s1 = m1m2(st)
                K = 40.0 * M1 + 4.0 * M2
                A = K / (2.0 * c)
                m = m_of(n, 0.1)
                chi, y0, y1, ds = compact_chi_step(n, c, st)
                assert abs(ds - c * n) < 1e-12 and y0 < y1
                gv = Gvec(n, m, chi, 2 * n - 1)
                assert len(gv) == 2 * n, len(gv)
                q = np.arange(1, 2 * n)
                r = np.minimum(q, 2 * (n + 1) - q)
                gq = np.abs(gv[q])
                # PC-8a: the reflection identity, on the whole reflected range
                iden = float(np.abs(gq - np.abs(gv[r])).max())
                # PC-8b / PC-8c: both readings, restricted to q > n+1 where they differ
                hi = q > n + 1
                assert int(hi.sum()) == n - 2, int(hi.sum())   # q = n+2 .. 2n-1
                ri = float((gq[hi] / (A * n / r[hi] ** 2)).max())
                rl = float((gq[hi] / (A * r[hi] / q[hi] ** 2)).max())
                # the same two readings over the WHOLE range q = 1 .. 2n-1
                rif = float((gq / (A * n / r ** 2)).max())
                rlf = float((gq / (A * r / q ** 2)).max())
                assert iden < 1e-12, ("reflection identity failed", n, c, lab, iden)
                assert ri <= 1.0 and rif <= 1.0, ("intended reading failed", n, c, lab, ri, rif)
                assert rl > 1.0 and rlf > 1.0, ("PC-8c control did not fire", n, c, lab, rl, rlf)
                worst_id = max(worst_id, iden)
                worst_int = max(worst_int, rif)
                worst_lit = max(worst_lit, rlf)
                rows.append((n, c, lab, A, iden, rif, rlf))

    print("\n  worst ratios over the WHOLE reflected range q = 1 .. 2n-1")
    print("  n     c    step                        A        |G(q)-G(r(q))|_max"
          "   intended max   literal max")
    for n, c, lab, A, iden, ri, rl in rows:
        print("  %-5d %-4.2f %-26s %8.3f   %.2e            %7.4f      %8.1f"
              % (n, c, lab, A, iden, ri, rl))
    print("\n  => PC-8a the reflection identity holds to %.2e at every q of every"
          " setting" % worst_id)
    print("  => PC-8b the intended reading holds with worst ratio %.4f <= 1" % worst_int)
    print("  => PC-8c the literal reading FAILS, worst ratio %.1f (review-r2 M-A"
          " measured 184.9 at n=64)" % worst_lit)
    print("     The round-2 clause is therefore false as written, not merely")
    print("     ambiguous; the round-3 payload ships 'with \\(q\\) replaced by \\(r(q)\\)'.")
    print("\nM-A CHECK COMPLETE.  This is a bound on the compact-support family:")
    print("not a convergence proof, not a limit, and it closes nothing in Problem A.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())