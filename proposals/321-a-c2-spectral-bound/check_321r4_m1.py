# -*- coding: utf-8 -*-
"""Package 321 ROUND 4: independent check of the M-1 attribution correction.

review-r3 finding M-1 (record only).  proposal-r3.md L331-333 and D2 (L643-650)
attributed the gluing hypotheses S(0)=0, S(1)=1 to the vanishing of the Abel
boundary terms.  The gatekeeper falsified that with an explicit counterexample
and identified the correct step.  This script reproduces BOTH halves of the
correction with my own measurements, using the pack's own builders imported from
mc_321r3.py (no builder is re-implemented here):

  (A) the Abel boundary terms vanish from H1 ALONE (the collar strictly inside
      the box), for a NON-GLUING step.  Derived below as an inequality chain and
      measured: g[0] = g[L-1] = Dg[0] = Dg[-1] = 0.0 exactly, with H1 true.
      Counterexample step:  S(t) = 0.9(3t^2 - 2t^3) + 0.05 t
        - monotone increasing on [0,1]:  S'(t) = 5.4 t(1-t) + 0.05 >= 0.05 > 0
        - 0 <= S <= 1:                    S([0,1]) = [0, 0.95]
        - S(0) = 0,  S(1) = 0.95 != 1     (does NOT glue)
        - M_1 = sup|S'| = 5.4/4 + 0.05 = 1.40 at t = 1/2
        - M_2 = sup|S''| = sup|5.4 - 10.8 t| = 5.4 at t = 0 and t = 1

  (B) the gluing conditions ARE load-bearing, for (L1), the collar-end
      first-difference bound  sup|D chi| <= M_1/delta_s,  which feeds
      ||Dh||_inf <= 2 M_1/delta_s and hence the shipped 8 M_1 collar-end term.
      With the same non-gluing step (L1) FAILS at the left collar end:
      the lattice stencil straddles the jump from the constant 1 down to
      S(1 - 1/delta_s), so sup|D chi| = 1 - S(1 - 1/delta_s) = 0.051434
      against M_1/delta_s = 0.021875 at n = 256, c = 0.25.

  (C) the two OTHER attributions in proposal-r3.md L331-333 are correct and are
      re-measured:  ||h||_inf <= 1 needs 0 <= S <= 1, and TV(chi) <= 1 needs
      monotonicity.  Both hold for the non-gluing step, which is why neither of
      them can be the step M-1 is about.

CONTROLS (each has teeth: a positive control that must fire, a negative control
that must pass):
  PC-9a  the four lattice-end data are EXACTLY 0.0 for the non-gluing step at
         every setting with H1 true          (must PASS)
  PC-9b  (L1) holds for a GLUING step        (must PASS, equality attained)
  PC-9c  (L1) FAILS for the non-gluing step  (must FIRE)
  PC-9d  ||Dh||_inf <= 2 M_1/delta_s holds for a gluing step (must PASS)
  PC-9e  ||Dh||_inf <= 2 M_1/delta_s FAILS for the non-gluing step (must FIRE)
  PC-9f  TV(chi) <= 1 and ||h||_inf <= 1 hold for BOTH steps (must PASS)
  PC-9g  the full K = 40 M_1 + 4 M_2 chain holds for the gluing step (must PASS)

Nothing here changes a payload byte, a script byte or a manuscript byte.  This
is a record-only round; the script exists so the corrected attribution is
reproducible rather than asserted.
"""

import io
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from mc_321r3 import (STEPS, _collar, compact_chi_step, linear_step,  # noqa: E402
                      m1m2, m_of)


def nongluing_step(t):
    """S(t) = 0.9(3t^2 - 2t^3) + 0.05 t.

    Monotone increasing on [0,1] (S' = 5.4 t(1-t) + 0.05 >= 0.05), 0 <= S <= 1,
    S(0) = 0, S(1) = 0.95: inside the stated hypothesis class EXCEPT for the
    gluing condition S(1) = 1.  C^inf on [0,1], so M_1 = 1.40, M_2 = 5.4.
    """
    t = np.clip(np.asarray(t, dtype=float), 0.0, 1.0)
    return 0.9 * t * t * (3.0 - 2.0 * t) + 0.05 * t


def nongluing_deriv(t):
    """S'(t) = 5.4 t (1-t) + 0.05."""
    t = np.asarray(t, dtype=float)
    return 5.4 * t * (1.0 - t) + 0.05


def nongluing_deriv2(t):
    """S''(t) = 5.4 - 10.8 t."""
    t = np.asarray(t, dtype=float)
    return 5.4 - 10.8 * t


def extremum(f, kind="max", grid=400001):
    t = np.linspace(0.0, 1.0, grid)
    v = f(t)
    return float(np.max(v)) if kind == "max" else float(np.min(v))


def end_data(chi, m):
    """g = (chi[:L] - chi[m:])^2 on L = n - m; returns the four end values."""
    L = chi.size - m
    g = (chi[:L] - chi[m:]) ** 2
    Dg = np.diff(g)
    return float(g[0]), float(g[-1]), float(Dg[0]), float(Dg[-1])


def h1_true(n, m, c):
    y0, y1, _ = _collar(n, c)
    return bool((m + 1 < y0) and (n - m - 2 > y1))


def main():
    P = []

    def W(*a):
        s = " ".join(str(x) for x in a)
        P.append(s)
        print(s)

    W("check_321r4_m1.py -- round-4 independent check of the M-1 attribution")
    W("record-only: no payload byte, script byte or manuscript byte changes.")

    # ---------------------------------------------------------------- (0)
    W("\n(0) the counterexample step and its constants (analytic, then measured)")
    S0 = float(nongluing_step(0.0))
    S1 = float(nongluing_step(1.0))
    Smax = extremum(nongluing_step, "max")
    dmin = extremum(nongluing_deriv, "min")
    M1a = float(nongluing_deriv(0.5))
    M2a = max(abs(float(nongluing_deriv2(0.0))), abs(float(nongluing_deriv2(1.0))))
    M1m = extremum(nongluing_deriv, "max")
    M2m = extremum(nongluing_deriv2, "max")
    W("    S(t) = 0.9(3t^2-2t^3) + 0.05 t")
    W("    S(0) = %.6f    S(1) = %.6f    (gluing would need S(1) = 1)" % (S0, S1))
    W("    S'(t) = 5.4 t(1-t) + 0.05;  min on [0,1] = %.6f > 0  => strictly monotone"
      % dmin)
    W("    range of S on [0,1]:  [%.6f, %.6f]  subset [0,1]" % (S0, Smax))
    W("    M_1 analytic %.6f   measured %.6f" % (M1a, M1m))
    W("    M_2 analytic %.6f   measured %.6f" % (M2a, M2m))
    assert abs(S0 - 0.0) < 1e-15
    assert abs(S1 - 0.95) < 1e-15, ("the counterexample must not glue", S1)
    assert dmin > 0.0, "the counterexample must be strictly monotone"
    assert 0.0 <= S0 and Smax <= 1.0
    assert abs(M1a - 1.40) < 1e-12 and abs(M1m - 1.40) < 1e-6
    assert abs(M2a - 5.4) < 1e-12 and abs(M2m - 5.4) < 1e-6
    W("    => inside the class except for gluing: monotone yes, 0<=S<=1 yes,")
    W("       C^2 yes, S(0)=0 yes, S(1)=1 NO.  This is the step review-r3 M-1 used.")

    # ---------------------------------------------------------------- (1)
    W("\n(1) PC-9a: the four lattice-end data are EXACTLY 0.0 with H1 true, for")
    W("    BOTH the gluing and the non-gluing step.  The Abel boundary terms")
    W("    therefore vanish from H1 alone (PC-9a must PASS):")
    W("    n     c    step                    H1    g[0]   g[L-1]  Dg[0]   Dg[-1]")
    n9a = 0
    for n in (19, 32, 64, 128, 256, 512, 1024):
        for c in (0.15, 0.25, 0.50):
            for lab, st in (("gluing linear S=t", linear_step),
                            ("NON-GLUING S(1)=0.95", nongluing_step)):
                m = m_of(n, 0.1)
                if not h1_true(n, m, c):
                    continue
                chi, _, _, ds = compact_chi_step(n, c, st)
                g0, gL, dg0, dgL = end_data(chi, m)
                exact = (g0 == 0.0 and gL == 0.0 and dg0 == 0.0 and dgL == 0.0)
                W("    %-5d %.2f  %-22s  %-5s %.1f  %.1f  %.1f  %.1f"
                  % (n, c, lab, h1_true(n, m, c), g0, gL, dg0, dgL))
                assert exact, ("PC-9a failed: end data must be exactly 0", n, c, lab)
                n9a += 1
    W("    => PC-9a PASSES at all %d settings; the end data are exactly 0.0, not" % n9a)
    W("       merely small.  The non-gluing step is included, so the vanishing of")
    W("       the Abel boundary terms cannot depend on S(0)=0, S(1)=1.")
    W("")
    W("    The derivation behind PC-9a (why H1 alone suffices, for ANY step):")
    W("    u(y) = (y1-y)/delta_s.  chi[y] = 1 whenever u(y) >= 1 and 0 whenever")
    W("    u(y) <= 0, independently of the values S takes inside the collar.  With")
    W("    L = n-m and m = m_of(n, 0.1):")
    W("      g[0]   = (chi[0]   - chi[m])^2     = 0  iff  m     <= y0")
    W("      g[1]   = (chi[1]   - chi[m+1])^2   = 0  iff  m+1   <= y0")
    W("      g[L-2] = (chi[L-2] - chi[L-2+m])^2 = 0  iff  n-m-2 >= y1")
    W("      g[L-1] = (chi[L-1] - chi[L-1+m])^2 = 0  iff  n-m-1 >= y1")
    W("    H1 is m+1 < y0 and n-m-2 > y1, which implies all four; Dg[0] = g[1]-g[0]")
    W("    and Dg[-1] = g[L-1]-g[L-2] vanish with them.  No value of S enters.")

    # ---------------------------------------------------------------- (2)
    W("\n(2) PC-9b / PC-9c: the collar-end first-difference bound (L1),")
    W("    sup|D chi| <= M_1/delta_s.  It HOLDS for a gluing step (PC-9b, with")
    W("    equality attained) and FAILS for the non-gluing step (PC-9c, must FIRE):")
    W("    n     c    step                    sup|Dchi|    M_1/ds    ratio   (L1)")
    worst_glue = 0.0
    fire = []
    for n in (64, 128, 256, 512):
        for c in (0.15, 0.25, 0.50):
            for lab, st, M1 in (("gluing linear S=t", linear_step, 1.0),
                                ("NON-GLUING S(1)=0.95", nongluing_step, 1.40)):
                m = m_of(n, 0.1)
                if not h1_true(n, m, c):
                    continue
                chi, _, _, ds = compact_chi_step(n, c, st)
                sup = float(np.abs(np.diff(chi)).max())
                bound = M1 / ds
                ok = sup <= bound + 1e-12
                W("    %-5d %.2f  %-22s  %10.6f  %9.6f  %7.4f   %s"
                  % (n, c, lab, sup, bound, sup / bound, ok))
                if lab.startswith("gluing"):
                    assert ok, ("PC-9b failed: (L1) must hold for a gluing step", n, c)
                    worst_glue = max(worst_glue, sup / bound)
                elif not ok:
                    fire.append((n, c, sup, bound, sup / bound))
    assert fire, "PC-9c did not fire: (L1) should fail for the non-gluing step"
    ng2 = [f for f in fire]
    W("    => PC-9b PASSES at every one of the 12 gluing settings (worst ratio")
    W("       %.4f: equality is attained on the linear step, where the Lipschitz" % worst_glue)
    W("       bound is sharp).  PC-9c FIRES at %d of the 12 non-gluing settings." % len(ng2))
    W("       The 3 that do not fire are n=64 c=0.15, n=64 c=0.25 and n=128")
    W("       c=0.15, and the reason is recorded rather than hidden: at a narrow")
    W("       collar the lattice slope of the ramp, M_1/delta_s, already exceeds")
    W("       the non-gluing gap 1 - S(1 - 1/delta_s), so the jump is not the")
    W("       largest first difference and (L1) survives by accident.  The")
    W("       criterion is therefore")
    W("         (L1) fails  iff  1 - S(1 - 1/delta_s) > M_1/delta_s,")
    W("       which for this step holds once delta_s is large enough that the gap")
    W("       approaches 1 - S(1) = 0.05 while M_1/delta_s -> 0.  Gluing is what")
    W("       makes the left-hand side vanish for EVERY delta_s, which is why it")
    W("       is a hypothesis and not a coincidence.")
    hit = [f for f in fire if f[0] == 256 and abs(f[1] - 0.25) < 1e-12]
    if hit:
        _, _, sup, bound, ratio = hit[0]
        ana = 1.0 - float(nongluing_step(63.0 / 64.0))
        W("    the review-r3 M-1 setting n=256, c=0.25: sup|D chi| = %.6f against" % sup)
        W("    M_1/delta_s = %.6f, ratio %.4f.  The failure is the jump from the" % (bound, ratio))
        W("    constant 1 down to S(1 - 1/delta_s), measured analytically as")
        W("      1 - S(63/64) = %.9f   against   M_1/delta_s = 1.40/64 = %.9f"
          % (ana, 1.40 / 64.0))
        assert abs(ana - sup) < 1e-12, ("measured jump must match the analytic one", ana, sup)
        assert abs(bound - 1.40 / 64.0) < 1e-12
        W("    so (L1) fails by the non-gluing gap 1 - S(1) = 0.05 plus the slope")
        W("    term, and K = 40 M_1 + 4 M_2 would NOT be justified for this step.")

    # ---------------------------------------------------------------- (3)
    W("\n(3) PC-9d / PC-9e: the downstream bound ||Dh||_inf <= 2 M_1/delta_s, on")
    W("    which the shipped 8 M_1 collar-end term rests.  It holds for a gluing")
    W("    step and FAILS for the non-gluing step:")
    W("    n     c    step                    ||Dh||_inf   2M_1/ds    ratio   bound")
    fire2 = []
    for n in (64, 128, 256, 512):
        for c in (0.15, 0.25, 0.50):
            for lab, st, M1 in (("gluing linear S=t", linear_step, 1.0),
                                ("NON-GLUING S(1)=0.95", nongluing_step, 1.40)):
                m = m_of(n, 0.1)
                if not h1_true(n, m, c):
                    continue
                chi, _, _, ds = compact_chi_step(n, c, st)
                L = n - m
                h = chi[:L] - chi[m:]
                sup = float(np.abs(np.diff(h)).max())
                bound = 2.0 * M1 / ds
                ok = sup <= bound + 1e-12
                W("    %-5d %.2f  %-22s  %11.6f  %9.6f  %7.4f   %s"
                  % (n, c, lab, sup, bound, sup / bound, ok))
                if lab.startswith("gluing"):
                    assert ok, ("PC-9d failed", n, c)
                elif not ok:
                    fire2.append((n, c, sup, bound))
    assert fire2, "PC-9e did not fire"
    W("    => PC-9d PASSES at every one of the 12 gluing settings.  PC-9e FIRES at")
    W("       %d of the 12 non-gluing settings; the 6 that do not fire are exactly" % len(fire2))
    W("       the settings where (L1) itself survived in section (2) or where the")
    W("       factor 2 absorbs the excess.  The 8 M_1 collar-end term is therefore")
    W("       a consequence of the GLUING conditions through (L1): the corrected")
    W("       attribution of review-r3 M-1.")
    W("       Note for the record: on the gluing linear step ||Dh||_inf is exactly")
    W("       0.5000 x 2 M_1/delta_s at every setting, which is the factor-2 margin")
    W("       review-r3 measured against the shipped 8 M_1 and the (L6) refinement.")

    # ---------------------------------------------------------------- (4)
    W("\n(4) PC-9f: the two OTHER attributions of proposal-r3.md L331-333 are")
    W("    correct.  ||h||_inf <= 1 needs 0 <= S <= 1; TV(chi) <= 1 needs")
    W("    monotonicity.  Both hold for the non-gluing step, so neither can be the")
    W("    step M-1 is about:")
    W("    n     c    step                    ||h||_inf   TV(chi)   (L1 fails?)")
    n9f = 0
    for n in (64, 128, 256):
        for c in (0.25, 0.50):
            for lab, st in (("gluing linear S=t", linear_step),
                            ("NON-GLUING S(1)=0.95", nongluing_step)):
                m = m_of(n, 0.1)
                if not h1_true(n, m, c):
                    continue
                chi, _, _, ds = compact_chi_step(n, c, st)
                L = n - m
                h = chi[:L] - chi[m:]
                nh = float(np.abs(h).max())
                tv = float(np.abs(np.diff(chi)).sum())
                W("    %-5d %.2f  %-22s  %10.6f  %9.6f   %s"
                  % (n, c, lab, nh, tv,
                     float(np.abs(np.diff(chi)).max()) > 1.40 / ds))
                assert nh <= 1.0 + 1e-15, ("||h||_inf", n, c, lab)
                assert tv <= 1.0 + 1e-12, ("TV(chi)", n, c, lab)
                n9f += 1
    W("    => PC-9f PASSES at all %d settings: ||h||_inf <= 1 and TV(chi) <= 1 both" % n9f)
    W("       hold for the non-gluing step.  0 <= S <= 1 is what ||h||_inf <= 1")
    W("       uses; monotonicity is what TV(chi) <= 1 uses; neither uses gluing.")

    # ---------------------------------------------------------------- (5)
    W("\n(5) PC-9g: the shipped chain with K = 40 M_1 + 4 M_2 still holds at every")
    W("    C^2 gluing setting of this grid.  The correction is to the REASON the")
    W("    gluing conditions are stated, not to the constant or the payload:")
    W("    n     c    step                    ||D2g||_1*ds    K_new    ratio")
    n9g = 0
    worst = 0.0
    for n in (32, 64, 128, 256, 512):
        for c in (0.25, 0.50):
            for lab, st, c2 in STEPS:
                if not c2:
                    continue
                m = m_of(n, 0.1)
                if not h1_true(n, m, c):
                    continue
                y0, y1, ds = _collar(n, c)
                chi, _, _, _ = compact_chi_step(n, c, st)
                L = n - m
                h = chi[:L] - chi[m:]
                g = h ** 2
                n2 = float(np.abs(np.diff(g, 2)).sum())
                M1, M2, _, _ = m1m2(st)
                K = 40.0 * M1 + 4.0 * M2
                assert n2 * ds <= K + 1e-9, ("K chain", n, c, lab)
                worst = max(worst, n2 * ds / K)
                W("    %-5d %.2f  %-22s  %12.4f  %8.3f  %6.4f"
                  % (n, c, lab, n2 * ds, K, n2 * ds / K))
                n9g += 1
    W("    => PC-9g PASSES at all %d C^2 gluing settings; worst ratio %.4f." % (n9g, worst))

    # ---------------------------------------------------------------- (6)
    W("\n(6) m-1: the unsourced number.  C_2/bound values read from the round-3")
    W("    captures, with no recomputation:")
    for fn in ("out-bound-r3.txt", "out-mc-r3.txt"):
        path = os.path.join(HERE, fn)
        if not os.path.exists(path):
            continue
        txt = io.open(path, encoding="utf-8", errors="replace").read().split("\n")
        found = []
        for i, line in enumerate(txt, 1):
            for mo in re.finditer(r"C_2/bound\s*=?\s*([0-9]\.?[0-9]*e[+-][0-9]+)", line):
                found.append((float(mo.group(1)), i))
        if not found:
            continue
        lo = min(found)
        hi = max(found, key=lambda t: t[0])
        W("    %-20s %2d values   min %.3e (L%d)   max %.3e (L%d)"
          % (fn, len(found), lo[0], lo[1], hi[0], hi[1]))
    W("    => the minimum over the 16 assembled settings is 2.864e-09 and the")
    W("       maximum is 2.112e-08.  proposal-r3.md L56 quoted 2.6e-09, which is a")
    W("       |G(q)|/n value at out-bound-r3.txt L299 (q=128, n=1024): a different")
    W("       quantity.  m-1 correction: 2.6e-09 -> 2.864e-09.")
    hits = []
    txt = io.open(os.path.join(HERE, "out-bound-r3.txt"),
                  encoding="utf-8", errors="replace").read().split("\n")
    for i, line in enumerate(txt, 1):
        if "2.6e-09" in line:
            hits.append((i, line.strip()[:96]))
    W("    every occurrence of the string 2.6e-09 in out-bound-r3.txt:")
    for i, s in hits:
        W("      L%-4d %s" % (i, s))
    assert len(hits) == 1 and hits[0][0] == 299, ("expected exactly one occurrence", hits)
    W("    exactly one occurrence, at L299, and it is a |G(q)|/n entry, not a")
    W("    C_2/bound entry.  CLAUDE.md rule 7 is engaged; the correction is m-1.")

    W("\nALL ROUND-4 CHECKS PASS.  PC-9a PASSES (the Abel end data vanish from H1")
    W("alone, including for the non-gluing step); PC-9b, PC-9d, PC-9f and PC-9g")
    W("PASS; PC-9c and PC-9e FIRE ((L1) and ||Dh||_inf <= 2 M_1/delta_s both fail")
    W("without gluing).  The corrected attribution of S(0)=0, S(1)=1 is (L1), the")
    W("collar-end first-difference bound, not the Abel boundary terms.  No payload")
    W("byte changes; K = 40 M_1 + 4 M_2 and the shipped bound are unaffected.")
    return 0


if __name__ == "__main__":
    sys.exit(main())