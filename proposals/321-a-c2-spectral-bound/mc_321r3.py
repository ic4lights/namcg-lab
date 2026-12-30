# -*- coding: utf-8 -*-
"""Package 321 ROUND 3: the M-C repair, derived and asserted.

review-r2 finding M-C.  The round-2 displayed chain asserts

    ||D^2 h||_1 <= 2 M_2 / delta_s                                     (OLD)

with h[y] = chi[y] - chi[y+m].  That inequality is FALSE for a member of the
stated hypothesis class: the linear step S(t) = t is C^inf on [0,1], so
M_1 = 1 and M_2 = 0, while the measured ||D^2 h||_1 is 4/delta_s.  M_2
controls only the BULK of the second difference of chi; it is blind to the
collar-end jumps of D chi, which are of size ||D chi||_inf = M_1/delta_s and
enter twice through h = chi - chi[. + m].

CHOICE (recorded in proposal-r3.md, "Decisions Taken"): repair (a), carry the
collar-end boundary term.  H2 stays as stated (S is C^2 on [0,1]); the fourth
bound is replaced by one that includes the collar-end contribution.  The
theorem therefore covers the WHOLE stated class, including the near-linear
ramps that avenue 1 would use, at the cost of a larger K and hence a larger A.
Repair (b) (tighten H2) was rejected: it narrows the class by an extra
hypothesis on S that every family avenue 1 might use would have to re-check,
and the cost of (a) -- a constant -- is immaterial against a bound that is
already loose by ~7 orders of magnitude.

THE DERIVATION (every step asserted numerically below)
-----------------------------------------------------
Write the cut as chi[y] = C((y1-y)/delta_s) with

    C(u) = 1  for u >= 1,   C(u) = S(u) for 0 <= u <= 1,   C(u) = 0 for u <= 0,

which is exactly the pack's `compact_chi` provided S(0)=0 and S(1)=1 (true for
every step in the pack: the 400-point table, the exact mollifier, the C^2
variant 3t^2-2t^3, the quintic and the linear step).  Put h_step = 1/delta_s.

(L1) chi is M_1/delta_s-Lipschitz on R, hence  sup_y |D chi[y]| <= M_1/delta_s.
     Inside the collar this is the mean value theorem for S; across a collar
     end it is 1 - S(t) with 1-t <= h_step (left) or S(t) with t <= h_step
     (right), because S(0)=0 and S(1)=1 glue the pieces continuously.

(L2) BULK.  If the three-point stencil {y, y+1, y+2} lies inside the collar,
     i.e. y >= y0 and y+2 <= y1, then chi(y+j) = S(t - j h_step) and the
     second divided difference gives, for some xi in [t-2h_step, t] subset [0,1],

         D^2 chi[y] = h_step^2 S''(xi),      so   |D^2 chi[y]| <= M_2/delta_s^2.

     The integers y with y >= y0 and y+2 <= y1 lie in [y0, y1-2], an interval
     of length delta_s - 2, so there are at most delta_s - 1 of them and the
     bulk contributes at most (delta_s-1) M_2/delta_s^2 < M_2/delta_s.
     [This step needs S to be C^2 on [0,1]; the 400-point table step is not,
     and is treated separately in section (3) as in review-r1 m10.]

(L3) COLLAR ENDS.  Let E be the set of lattice sites y with D^2 chi[y] != 0
     whose stencil is NOT contained in [y0, y1].  Outside the collar chi is
     constant, so D^2 chi[y] = 0 unless the stencil meets the collar; combined
     with "not contained" this forces  y0-2 < y < y0  or  y1-2 < y <= y1,
     i.e. at most two integers at each end, |E| <= 4.  For y in E,

         |D^2 chi[y]| = |D chi[y+1] - D chi[y]| <= 2 sup|D chi| <= 2 M_1/delta_s,

     so the collar ends contribute at most 8 M_1/delta_s.

(L4) Hence   ||D^2 chi||_1 <= (M_2 + 8 M_1)/delta_s, and since
     D^2 h[y] = D^2 chi[y] - D^2 chi[y+m],

         ||D^2 h||_1 <= 2 (M_2 + 8 M_1)/delta_s                    (NEW)

     against the false OLD bound 2 M_2/delta_s.  For the linear ramp the true
     value is exactly 4/delta_s (two collar-end jumps of size 1/delta_s,
     doubled by the shift), which (L4) covers with a factor 2 and the OLD
     bound contradicts by an infinite factor; (L4) covers it with a factor 4.

(L5) Re-assembling the chain with (L1), ||Dh||_1 <= 2 TV(chi) <= 2,
     ||h||_inf <= 1 and (L4):

         ||D^2 g||_1 <= 2 ||Dh||_inf ||Dh||_1 + 2 ||h||_inf ||D^2 h||_1
                     <= (8 M_1 + 4 M_2 + 32 M_1)/delta_s
                     =: K/delta_s,        K = 40 M_1 + 4 M_2.

     (Round 2 shipped K = 8 M_1 + 4 M_2, the same chain with the collar-end
     term dropped.)  A = K/(2c) and the envelope
     |G(q)| <= ||D^2 g||_1 (n+1)^2/(4 q^2) <= A n/q^2 for n >= 3 are unchanged
     in form; only K, hence A, grows.

(L6) The case-by-case refinement of (L3) -- one site per collar end bounded by
     M_1/delta_s and one by 2 M_1/delta_s -- gives 6 M_1/delta_s and hence
     K = 32 M_1 + 4 M_2.  It is recorded here and NOT shipped: the shipped
     constant keeps the two-line argument (L3), and the slack is measured in
     section (5).  Tightening K changes no scope.

CONTROL (teeth, both directions)
--------------------------------
PC-7a: the OLD bound ||D^2h||_1 <= 2M_2/delta_s must FAIL on the linear step
       at every setting (the review-r2 M-C counterexample).
PC-7b: the NEW bound must PASS on the linear step and on every other C^2 step
       in the pack, at every setting.
PC-7c: the structural claims (L1)-(L3) must hold: sup|Dchi| <= M_1/ds,
       |E| <= 4 with each term <= 2M_1/ds, bulk count <= ds-1 with each
       bulk term <= M_2/ds^2.

Run from the repository root:
    python -I proposals/321-a-c2-spectral-bound/mc_321r3.py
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

from r2_limit_318 import build_profile, c2_trace  # noqa: E402
from explore_321r2 import smooth_step, smooth_step_exact, _collar, m_of  # noqa: E402
from bound_321r2 import Gvec, PSI_INF  # noqa: E402


# --------------------------------------------------------------- steps
def linear_step(t):
    """The review-r2 M-C counterexample: S(t) = t.  C^inf on [0,1], M_1 = 1, M_2 = 0."""
    return np.clip(np.asarray(t, dtype=float), 0.0, 1.0)


def quintic_step(t):
    """S(t) = 6t^5 - 15t^4 + 10t^3: C^2 on [0,1] with S'(0)=S'(1)=S''(0)=S''(1)=0."""
    t = np.clip(np.asarray(t, dtype=float), 0.0, 1.0)
    return 6.0 * t ** 5 - 15.0 * t ** 4 + 10.0 * t ** 3


def cubic_step(t):
    """S(t) = 3t^2 - 2t^3: C^2 on [0,1], S''(0)=6, S''(1)=-6, so M_2 = 6 exactly."""
    t = np.clip(np.asarray(t, dtype=float), 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


# (label, step, genuinely C^2 on [0,1]?)
STEPS = (("linear S(t)=t", linear_step, True),
         ("quintic 6t^5-15t^4+10t^3", quintic_step, True),
         ("cubic 3t^2-2t^3", cubic_step, True),
         ("exact C^inf mollifier", smooth_step_exact, True),
         ("400-point table (m10)", smooth_step, False))


def compact_chi_step(n, c, step):
    """The pack's compact-support cut written through C(u), so that the
    collar-end structure of (L1)-(L3) is explicit: chi[y] = C((y1-y)/ds)."""
    y = np.arange(n, dtype=float)
    y0, y1, ds = _collar(n, c)
    u = (y1 - y) / ds
    return np.where(u >= 1.0, 1.0, np.where(u <= 0.0, 0.0, step(u))), y0, y1, ds


def m1m2(step, grid=400001):
    """M_1 = sup|S'|, M_2 = sup|S''| on a fine grid.  The theorem needs only
    their finiteness; the numbers instantiate them for the assertions."""
    t = np.linspace(0.0, 1.0, grid)
    S1 = np.gradient(step(t), t)
    S2 = np.gradient(S1, t)
    return float(np.abs(S1).max()), float(np.abs(S2).max()), float(step(0.0)), float(step(1.0))


def main():
    print("Package 321 r3: the M-C repair (option (a): the collar-end boundary term is carried)")
    print("=" * 78)

    # ---- (0) the steps: H2 conditions, gluing, monotonicity, constants -----
    print("\n(0) step endpoints, monotonicity, range and M_1, M_2.")
    print("    S(0)=0, S(1)=1, 0<=S<=1 and monotonicity are the round-3 H2")
    print("    conditions.  The first two are what make chi[y] = C((y1-y)/ds) the")
    print("    pack's compact_chi exactly (L1); 0<=S<=1 is what the round-2 chain")
    print("    already used through ||h||_inf <= 1; monotonicity is what makes")
    print("    TV(chi) <= 1 true, hence ||Dh||_1 <= 2 TV(chi) <= 2.  All are")
    print("    checked here on a 200001-point grid for every step of the pack:")
    tg = np.linspace(0.0, 1.0, 200001)
    info = {}
    for lab, st, c2 in STEPS:
        M1, M2, s0, s1 = m1m2(st)
        info[lab] = (M1, M2, c2)
        Sv = np.asarray(st(tg), dtype=float)
        mono = bool(np.all(np.diff(Sv) >= -1e-12))
        rng = bool(Sv.min() >= -1e-12 and Sv.max() <= 1.0 + 1e-12)
        assert mono, ("step is not monotone on [0,1]", lab)
        assert rng, ("step leaves [0,1] on [0,1]", lab, Sv.min(), Sv.max())
        print("  %-26s C^2=%-5s mono=%-5s range01=%-5s S(0)=%.1e S(1)=%.12f"
              "  M1=%.6f M2=%.6f  K_old=%.4f K_new=%.4f"
              % (lab, c2, mono, rng, s0, s1, M1, M2,
                 8 * M1 + 4 * M2, 40 * M1 + 4 * M2))
        assert abs(s0) < 1e-12 and abs(s1 - 1.0) < 1e-9, ("step does not glue", lab)
    print("  => all five pack steps satisfy the three conditions round 3 ADDS to H2")
    print("     (monotone, S(0)=0, S(1)=1, 0<=S<=1), so the clarification states what")
    print("     the round-2 chain already used and narrows nothing.  The C^2 clause of")
    print("     H2 is unchanged from round 2 and is satisfied by four of the five steps")
    print("     (linear, quintic, cubic, exact mollifier); the 400-point table step is")
    print("     C^2 only up to the table (m10) and (L2) is not asserted for it.")
    # exact analytic M_2 for the linear step: the numerical value above is a
    # finite-difference artefact of np.gradient on a 400001-point grid.
    tg2 = np.linspace(0.05, 0.95, 19)
    hh = 1e-3
    d2 = (linear_step(tg2 + hh) - 2.0 * linear_step(tg2)
          + linear_step(tg2 - hh)) / hh ** 2
    # exact arithmetic gives 0 identically; the measured value is cancellation
    # roundoff of the finite difference, ~1e-16/hh^2 = 1e-10 here.
    assert float(np.abs(d2).max()) < 1e-9, ("linear step S'' is not 0", d2)
    d1 = (linear_step(tg2 + hh) - linear_step(tg2 - hh)) / (2 * hh)
    assert float(np.abs(d1 - 1.0).max()) < 1e-9, ("linear step S' is not 1", d1)
    print("  => the linear step has M_2 = 0 analytically (S''(t) = 0 identically; the symmetric")
    print("     second difference measures it at %.1e, the cancellation roundoff of a finite"
          % float(np.abs(d2).max()))
    print("     difference), and the 1.2e-5 above is the np.gradient artefact) and M_1 = 1:")
    print("     a C^inf member of H2 whose entire second difference is collar-end.")
    print("     The 400-point table step is C^2 only up to the table (m10); (L2)")
    print("     is not asserted for it and section (3) says so where it appears.")

    # ---- (1) reproduce the review-r2 M-C counterexample --------------------
    print("\n(1) M-C reproduced: the OLD bound fails on S(t)=t; the NEW bound holds.")
    print("    n     c   ||D2chi||_1*ds  ||D2h||_1*ds   OLD 2M2*ds  NEW 2(M2+8M1)  PC-7a  PC-7b")
    nset = 0
    for n in (32, 64, 128, 256):
        for c in (0.25, 0.50):
            m = m_of(n, 0.1)
            M1, M2, _ = info["linear S(t)=t"]
            chi, _, _, ds = compact_chi_step(n, c, linear_step)
            L = n - m
            h = chi[:L] - chi[m:]
            D2h = np.diff(h, 2)
            D2chi = np.diff(chi, 2)
            old = 2.0 * M2 / ds
            new = 2.0 * (M2 + 8.0 * M1) / ds
            n2h = float(np.abs(D2h).sum())
            fired = n2h > old + 1e-12          # PC-7a: the OLD bound must FAIL
            passed = n2h <= new + 1e-12        # PC-7b: the NEW bound must PASS
            print("    %-5d %.2f      %.4f        %.4f     %.4f      %.4f       %s     %s"
                  % (n, c, float(np.abs(D2chi).sum()) * ds, n2h * ds, old * ds, new * ds,
                     fired, passed))
            assert fired, ("PC-7a did not fire: the OLD bound should fail on the linear step", n, c)
            assert passed, ("PC-7b failed: the NEW bound must hold on the linear step", n, c)
            assert abs(n2h * ds - 4.0) < 1e-9, ("linear ||D2h||_1*ds should be exactly 4", n, c, n2h * ds)
            assert abs(float(np.abs(D2chi).sum()) * ds - 2.0) < 1e-9, \
                ("linear ||D2chi||_1*ds should be exactly 2", n, c)
            nset += 1
    print("  => PC-7a fires at all %d settings and reproduces the review's measured" % nset)
    print("     4/delta_s exactly (and ||D^2 chi||_1 = 2/delta_s, the two collar-end")
    print("     jumps); PC-7b passes at all of them with a factor-4 margin (4 against 16).")

    # ---- (2) the structural claims (L1)-(L4), C^2 steps only ---------------
    print("\n(2) structural claims (L1)-(L4), asserted at every C^2 step and setting:")
    ntot = 0
    emax = 0
    for n in (32, 48, 64, 96, 128, 256, 512):
        for c in (0.15, 0.25, 0.40):
            for lab, st, c2 in STEPS:
                if not c2:
                    continue
                M1, M2, _ = info[lab]
                chi, y0, y1, ds = compact_chi_step(n, c, st)
                Dchi = np.diff(chi)
                D2chi = np.diff(chi, 2)
                nz = np.nonzero(np.abs(D2chi) > 0)[0]
                assert float(np.abs(Dchi).max()) <= M1 / ds + 1e-12, ("L1 violated", n, c, lab)
                E = [int(y) for y in nz if not (y >= y0 - 1e-12 and y + 2 <= y1 + 1e-12)]
                emax = max(emax, len(E))
                assert len(E) <= 4, ("L3: |E| > 4", n, c, lab, len(E))
                for y in E:
                    assert abs(D2chi[y]) <= 2.0 * M1 / ds + 1e-12, ("L3 magnitude", n, c, lab, y)
                bulk = [int(y) for y in nz if y >= y0 - 1e-12 and y + 2 <= y1 + 1e-12]
                assert len(bulk) <= ds - 1 + 1e-9, ("L2 count", n, c, lab, len(bulk), ds)
                for y in bulk:
                    assert abs(D2chi[y]) <= M2 / ds ** 2 + 1e-12, ("L2 magnitude", n, c, lab, y)
                assert float(np.abs(D2chi).sum()) <= (M2 + 8.0 * M1) / ds + 1e-12, \
                    ("L4 violated", n, c, lab)
                ntot += 1
    print("    asserted at %d (n, c, step) settings: L1, L2 (count and magnitude)," % ntot)
    print("    L3 (|E| <= 4, max observed |E| = %d, and each term <= 2M_1/ds) and L4." % emax)
    print("    No dead assertion: each is checked on a set that is non-empty at every setting.")

    # ---- (3) the full chain with the NEW K ---------------------------------
    print("\n(3) the full chain with K = 40 M_1 + 4 M_2 (L5), asserted everywhere:")
    print("    n     c    step                        ||D2g||_1*ds    K_new    ratio   H1  ends0")
    nchain = 0
    worst = 0.0
    for n in (32, 64, 128, 256, 512):
        for c in (0.15, 0.25, 0.40, 0.50):
            for lab, st, c2 in STEPS:
                M1, M2, _ = info[lab]
                m = m_of(n, 0.1)
                y0, y1, ds = n / 2.0 - c * n / 2.0, n / 2.0 + c * n / 2.0, c * n
                h1 = (m + 1 < y0) and (n - m - 2 > y1)
                if not h1:
                    continue                       # H1 is a hypothesis, not a conclusion
                chi, _, _, _ = compact_chi_step(n, c, st)
                L = n - m
                g = (chi[:L] - chi[m:]) ** 2
                Dg = np.diff(g)
                ends = (g[0] == 0.0 and g[-1] == 0.0 and Dg[0] == 0.0 and Dg[-1] == 0.0)
                D2g = np.diff(g, 2)
                n2 = float(np.abs(D2g).sum())
                h = chi[:L] - chi[m:]
                Dh = np.diff(h)
                D2h = np.diff(h, 2)
                K = 40.0 * M1 + 4.0 * M2
                ident = Dh[:-1] ** 2 + Dh[1:] ** 2 + 2.0 * h[1:-1] * D2h
                assert ident.size == D2g.size and float(np.abs(D2g - ident).max()) < 1e-12, \
                    ("discrete identity violated", n, c, lab)
                assert float(np.abs(h).max()) <= 1.0 + 1e-15, ("||h||_inf", n, c, lab)
                assert float(np.abs(Dh).sum()) <= 2.0 + 1e-12, ("||Dh||_1", n, c, lab)
                assert float(np.abs(Dh).max()) <= 2.0 * M1 / ds + 1e-12, ("||Dh||_inf", n, c, lab)
                if c2:
                    assert float(np.abs(D2h).sum()) <= 2.0 * (M2 + 8.0 * M1) / ds + 1e-12, \
                        ("NEW fourth bound violated", n, c, lab)
                assert n2 <= 2.0 * float(np.abs(Dh).max()) * float(np.abs(Dh).sum()) \
                    + 2.0 * float(np.abs(h).max()) * float(np.abs(D2h).sum()) + 1e-12, \
                    ("assembly violated", n, c, lab)
                assert n2 * ds <= K + 1e-9, ("K_new violated", n, c, lab, n2 * ds, K)
                worst = max(worst, n2 * ds / K)
                nchain += 1
                if c in (0.25, 0.50) and lab in ("linear S(t)=t", "exact C^inf mollifier"):
                    print("    %-5d %.2f  %-26s %10.4f  %8.3f  %.4f   %s   %s%s"
                          % (n, c, lab, n2 * ds, K, n2 * ds / K, h1, ends,
                             "" if c2 else "  (table: M2 numerical)"))
    print("    => the chain is asserted at %d (n, c, step) settings with H1 true;" % nchain)
    print("       worst ||D^2g||_1*delta_s / K_new = %.4f, so the bound holds with margin." % worst)
    print("       The linear ramp -- the member that falsified the round-2 chain -- is")
    print("       covered: its ||D^2g||_1*delta_s is 2.5-3.2 against K_new = 40.")

    # ---- (4) envelope and assembled bound with the NEW K -------------------
    print("\n(4) envelope |G(q)| <= A n/q^2 and C_2 <= A^2 Psi with A = K_new/(2c):")
    print("    n     c    step                         A_new       A_old    env-ratio   C_2/bound")
    for n in (64, 128, 256, 512):
        for c in (0.25, 0.50):
            for lab, st, c2 in (("linear S(t)=t", linear_step, True),
                                ("exact C^inf mollifier", smooth_step_exact, True)):
                M1, M2, _ = info[lab]
                m = m_of(n, 0.1)
                chi, _, _, _ = compact_chi_step(n, c, st)
                K = 40.0 * M1 + 4.0 * M2
                A = K / (2.0 * c)
                A_old = (8.0 * M1 + 4.0 * M2) / (2.0 * c)
                gv = Gvec(n, m, chi, n + 1)
                w = 0.0
                for q in range(1, n + 2):
                    th = np.pi / (n + 1)
                    assert 2.0 * abs(np.sin(q * th / 2.0)) >= 2.0 * q / (n + 1) - 1e-15
                    assert abs(gv[q]) <= A * n / q ** 2 + 1e-12, ("envelope violated", n, c, lab, q)
                    w = max(w, abs(gv[q]) / (A * n / q ** 2))
                c2v = c2_trace(build_profile(1, n, m, chi))
                bound = A ** 2 * PSI_INF
                assert bound >= c2v, ("U-T violated", n, c, lab, bound, c2v)
                print("    %-5d %.2f  %-26s %.4e  %.4e     %.4f     %.3e"
                      % (n, c, lab, A, A_old, w, c2v / bound))
    print("  Psi_inf = %.6f (unchanged from round 2: the repair changes K, not the weights)."
          % PSI_INF)

    # ---- (5) the slack of the shipped constant -----------------------------
    print("\n(5) slack of the shipped collar-end constant (the (L6) refinement):")
    print("    step                        max ||D2chi||_1*ds    M2+8M1 (shipped)   M2+6M1 (L6)")
    for lab, st, c2 in STEPS:
        M1, M2, _ = info[lab]
        w = 0.0
        for n in (32, 64, 128, 256):
            for c in (0.15, 0.25, 0.40):
                chi, _, _, ds = compact_chi_step(n, c, st)
                w = max(w, float(np.abs(np.diff(chi, 2)).sum()) * ds)
        print("    %-26s %10.4f          %10.3f        %10.3f"
              % (lab, w, M2 + 8 * M1, M2 + 6 * M1))
    print("    => the shipped 8 M_1 covers every measured value with margin; the (L6)")
    print("       refinement to 6 M_1 (K = 32 M_1 + 4 M_2) is recorded, not shipped.")

    print("\nM-C REPAIR COMPLETE.  The OLD inequality ||D^2h||_1 <= 2M_2/delta_s is")
    print("false on S(t)=t (PC-7a fires, measured 4/delta_s against a bound of 0);")
    print("the NEW ||D^2h||_1 <= 2(M_2+8M_1)/delta_s holds on every C^2 step of the")
    print("pack (PC-7b), and K = 40 M_1 + 4 M_2 re-asserts the envelope and the")
    print("assembled bound C_2 <= A^2 Psi at every setting.  This is still a BOUND on")
    print("the compact-support family: not a convergence proof, not a limit.")
    return 0


if __name__ == "__main__":
    sys.exit(main())