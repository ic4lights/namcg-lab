#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Verification pack for package 329-g-dim1-boundary-to-bulk-conversion, round 1.

Target: Problem G-derived, Missing-step item (iv) -- the mass-dimension-one
boundary-to-bulk conversion for eq:Leff (frontier id G.dim1).

This script RE-DERIVES, from the corpus definitions of chapters/ch12-hbev.tex
only, the relations labelled C1-C5 in the external lead, verifies the R3
two-tube counterexample, and checks the R4 dimension bookkeeping. It does NOT
import any text or derivation from the external document; every corpus input is
cited by equation label and LF line number in proposal-r1.md.

Corpus inputs used (all in chapters/ch12-hbev.tex, LF line numbers):
  eq:induced   L76-79    h_ij = g_mu nu e^mu_i e^nu_j
  eq:K         L81-86    K_ij = grad_(mu n_nu) e^mu_i e^nu_j,  K = h^ij K_ij
  eq:GHY-again L89-94    S_GHY = (1/8 pi G) int sqrt|h| K
  eq:SHBEV     L112-121  S_HBEV = int sqrt|h| ( K/(8 pi G) - T_bdy - S_ent )
  eq:Sent-exp  L146-155  S_ent = a0 LUV^3 + a1 LUV R^(h) + a2 phi^2 LUV + ...
  eq:BY        L171-179  pi^ij = (1/8 pi G)(K^ij - K h^ij) - T_bdy^ij
                              - (2/sqrt|h|) delta S_ent / delta h_ij
  ass:bdy-EE / eq:bdy-EE L184-193   h_ij pi^ij = 0   (the DISPLAYED trace eq.)
  thm:Leff / eq:Leff  L202-227  Lambda_eff/(8 pi G) = <S_ent^(IR)> - T_bdy^(IR)
  dimensional remark L245-267  [Lambda_eff]=2, [G_eff]=-2, boundary data dim 3
  K sign anchor L195-196  K = 2/r_B + O(r_B^-3) asymptotically flat (K>0)

Conventions fixed by the corpus:
  * metric signature (-,+,+,+); 4D bulk, 3D timelike boundary (tube).
  * the tube has a SPACELIKE outward unit normal n^mu, n.mu n_mu = +1 (epsilon=+1).
  * K_ij follows eq:K with NO epsilon factor and NO sign flip; the corpus anchor
    L195-196 (K = 2/r_B > 0 for the outward normal in flat space) fixes the sign.
  * G = G_eff.

Sigma convention (RE-DERIVED, corrects the external lead's transcription):
  The external lead transcribed "Sigma^ij = K^ij - K h^ij". That convention
  gives a -K^2 coefficient in the Hamiltonian constraint. The -(1/3) K^2
  coefficient of the lead's own C2 requires Sigma^ij to be the TRACELESS part
  of K^ij,  Sigma^ij = K^ij - (1/3) K h^ij.  Both decompositions are verified
  below (checks C2a/C2b); they are algebraically equivalent restatements of the
  same constraint.

Run:
  python verify_329_r1.py            # full battery
  python verify_329_r1.py --selftest # inject perturbations; controls must FIRE
"""

import sys
import sympy as sp

# ----------------------------------------------------------------------------
# 0.  Symbolic setup
# ----------------------------------------------------------------------------
t, r, th, ph = sp.symbols('t r theta phi', real=True)
M, Lam, G, rB = sp.symbols('M Lambda G r_B', real=True)
COORDS4 = (t, r, th, ph)
R3sym, Sigma2sym, Tnn, tau = sp.symbols('R3 Sigma2 T_nn tau')
K = sp.symbols('K')  # module-level symbol for the C1/C3/C4 algebra


def f_sds(rr, m=M, lam=Lam):
    """Schwarzschild-de Sitter lapse-squared (corpus eq:fr-with-L, r0->0)."""
    return 1 - 2*m/rr - lam*rr**2/3


def metric_sds(rr, m=M, lam=Lam):
    f = f_sds(rr, m, lam)
    return sp.diag(-f, 1/f, rr**2, rr**2*sp.sin(th)**2)


def christoffel(g, cs):
    n = len(cs)
    ginv = g.inv()
    Gam = [[[sp.Integer(0) for _ in cs] for _ in cs] for _ in cs]
    for lam in range(n):
        for mu in range(n):
            for nu in range(n):
                s = sp.Integer(0)
                for sig in range(n):
                    s += ginv[lam, sig]*(sp.diff(g[mu, sig], cs[nu])
                                         + sp.diff(g[nu, sig], cs[mu])
                                         - sp.diff(g[mu, nu], cs[sig]))
                Gam[lam][mu][nu] = sp.simplify(s/2)
    return Gam


def ricci_full(g, cs):
    """R_{sigma nu} = d_lam Gam^lam_{sigma nu} - d_nu Gam^lam_{lam sigma}
                    + Gam^lam_{lam k} Gam^k_{sigma nu} - Gam^lam_{nu k} Gam^k_{lam sigma}."""
    n = len(cs)
    Gam = christoffel(g, cs)
    Ric = [[sp.Integer(0) for _ in cs] for _ in cs]
    for sig in range(n):
        for nu in range(n):
            s = sp.Integer(0)
            for lam in range(n):
                s += sp.diff(Gam[lam][sig][nu], cs[lam])
                s -= sp.diff(Gam[lam][lam][sig], cs[nu])
            for k in range(n):
                for lam in range(n):
                    s += Gam[lam][lam][k]*Gam[k][sig][nu]
                    s -= Gam[lam][nu][k]*Gam[k][lam][sig]
            Ric[sig][nu] = sp.simplify(s)
    return Ric


def ricci_scalar_from(g, cs):
    ginv = g.inv()
    Ric = ricci_full(g, cs)
    n = len(cs)
    s = sp.Integer(0)
    for a in range(n):
        for b in range(n):
            s += ginv[a, b]*Ric[a][b]
    return sp.simplify(s)


# ----------------------------------------------------------------------------
# 1.  Tube geometry at r = rB for a general SdS bulk.
#     Returns R3 (intrinsic scalar of h), K, KijKij (= K_ij K^ij),
#     Rnn (= R_mu nu n^mu n^nu), R4 (4D Ricci scalar), mixed K^i_j.
# ----------------------------------------------------------------------------
def tube_geometry(m=M, lam=Lam, rb=rB):
    f = f_sds(r, m, lam)
    g = metric_sds(r, m, lam)
    fb = f.subs(r, rb)                    # f(rB)

    # --- 4D curvature -------------------------------------------------------
    R4 = ricci_scalar_from(g, COORDS4)
    Rric = ricci_full(g, COORDS4)

    # --- unit spacelike normal at r = rb ------------------------------------
    # n^mu = (0, n^r, 0, 0) with g_rr (n^r)^2 = 1 => n^r = sqrt(f);
    # n_r = g_rr n^r = 1/sqrt(f).
    sqrtfb = sp.sqrt(fb)
    n_r = 1/sqrtfb                        # lowered normal r-component
    n_r_sq = fb                           # (n^r)^2 = f  -> for R_mu nu n^mu n^nu

    Gam = christoffel(g, COORDS4)
    it, ir, ith, iph = 0, 1, 2, 3

    def Kr(a, b):
        return Gam[ir][a][b].subs(r, rb)  # Gamma^r_{ab} at r = rB

    Ktt = sp.simplify(-Kr(it, it)*n_r)
    Kthth = sp.simplify(-Kr(ith, ith)*n_r)
    Kphp = sp.simplify(-Kr(iph, iph)*n_r)
    Ktth = sp.simplify(-Kr(it, ith)*n_r)
    Ktph = sp.simplify(-Kr(it, iph)*n_r)
    Kthph = sp.simplify(-Kr(ith, iph)*n_r)

    # induced metric h_ij on the tube, coords (t, th, ph)
    gb = g.subs(r, rb)
    h = sp.Matrix([[gb[0, 0], 0, 0],
                   [0, gb[2, 2], 0],
                   [0, 0, gb[3, 3]]])
    hinv = h.inv()
    Kij = sp.Matrix([[Ktt, Ktth, Ktph],
                     [Ktth, Kthth, Kthph],
                     [Ktph, Kthph, Kphp]])
    Km = hinv*Kij                          # mixed K^i_j
    K = sp.simplify(Km.trace())
    KijKij = sp.simplify((Km*Km).trace())  # K^i_j K^j_i = K_ij K^ij

    # intrinsic scalar curvature of h (3D Lorentzian), coords (t, th, ph)
    R3 = ricci_scalar_from(h, (t, th, ph))

    # R_mu nu n^mu n^nu = R_rr (n^r)^2 = R_rr * f   (n has only an r component)
    Rnn = sp.simplify(Rric[ir][ir].subs(r, rb)*n_r_sq)

    # off-diagonal K must vanish (staticity + spherical symmetry) -- a control
    offdiag_max = max(abs(Ktth), abs(Ktph), abs(Kthph))

    return dict(R3=R3, K=K, KijKij=KijKij, Rnn=Rnn, R4=R4, Km=Km, h=h,
                fb=fb, Ktt=Ktt, Kthth=Kthth, Kphp=Kphp, offdiag=offdiag_max)


# ----------------------------------------------------------------------------
# 2.  The checks
# ----------------------------------------------------------------------------
RESULTS = []


def check(name, expr, expected):
    diff = sp.simplify(expr - expected)
    ok = (diff == 0)
    RESULTS.append((name, ok, diff))
    return ok


def run_battery():
    nfail = 0

    # ========================================================================
    # C2: Gauss-Codazzi identity on the tube (epsilon = +1):
    #     R3 - K^2 + KijKij = R4 - 2 Rnn
    # and the vacuum Hamiltonian constraint
    #     Lam = R3/2 - K^2/2 + KijKij/2,
    # plus the two Sigma decompositions.
    # ========================================================================
    cases = {
        "flat (M=0,Lam=0)": (sp.Integer(0), sp.Integer(0)),
        "de Sitter (M=0,Lam=L)": (sp.Integer(0), Lam),
        "Schwarzschild (Lam=0)": (M, sp.Integer(0)),
        "SdS general (M,L)": (M, Lam),
    }
    for label, (m, lam) in cases.items():
        tg = tube_geometry(m, lam)
        # control: off-diagonal K vanishes
        if not check(f"C2-control-offdiagK [{label}]", tg['offdiag'], 0):
            nfail += 1
        lhs = tg['R3'] - tg['K']**2 + tg['KijKij']
        rhs = tg['R4'] - 2*tg['Rnn']
        if not check(f"C2-GaussCodazzi [{label}]", lhs, rhs):
            nfail += 1
        lhs_h = tg['R3']/2 - tg['K']**2/2 + tg['KijKij']/2
        if not check(f"C2-Hamiltonian-vacuum [{label}]", lhs_h, lam):
            nfail += 1
        # Sigma = TRACELESS part: Sigma^2 = KijKij - K^2/3 ; Lam = R3/2 - K^2/3 + Sigma^2/2
        Sigma2 = sp.simplify(tg['KijKij'] - tg['K']**2/3)
        lhs_s = tg['R3']/2 - tg['K']**2/3 + Sigma2/2
        if not check(f"C2b-Sigma-traceless [{label}]", lhs_s, lam):
            nfail += 1
        # Sigma = K^ij - K h^ij (lead transcription): Sigma1^2 = KijKij + K^2 ;
        # then Lam = R3/2 - K^2 + Sigma1^2/2  (the -K^2 form)
        Sigma1_2 = sp.simplify(tg['KijKij'] + tg['K']**2)
        lhs_s1 = tg['R3']/2 - tg['K']**2 + Sigma1_2/2
        if not check(f"C2a-Sigma-KminusKh [{label}]", lhs_s1, lam):
            nfail += 1

    # ========================================================================
    # C1: trace of eq:BY + eq:bdy-EE  =>  K = -4 pi G tau.
    # ========================================================================
    hi_i = sp.Integer(3)                       # h^i_i = 3 (3D boundary)
    hKK = sp.simplify(K - hi_i*K)              # h_ij(K^ij - K h^ij) = -2K
    if not check("C1-trace-adjusted-trace=-2K", hKK, -2*K):
        nfail += 1
    Ksol = sp.solve(sp.Rational(1, 1)/(8*sp.pi*G)*hKK - tau, K)[0]
    if not check("C1-K=-4piGtau", Ksol, -4*sp.pi*G*tau):
        nfail += 1

    # ========================================================================
    # C3: substitute C1 into C2 (traceless Sigma).
    # ========================================================================
    c1_sub = (-4*sp.pi*G*tau)**2/3             # K^2/3 with K = -4 pi G tau
    c3 = R3sym/2 - c1_sub + Sigma2sym/2 + 8*sp.pi*G*Tnn
    if not check("C3-substitute-C1-into-C2", c3,
                 R3sym/2 - sp.Rational(16, 3)*sp.pi**2*G**2*tau**2
                 + Sigma2sym/2 + 8*sp.pi*G*Tnn):
        nfail += 1

    # ========================================================================
    # C4: divided-by-8piG form; conversion identity K/6 = -(2pi/3) G tau.
    # ========================================================================
    if not check("C4-conversion-K/6",
                 sp.simplify((-4*sp.pi*G*tau)/6 - (-(2*sp.pi/3)*G*tau)), 0):
        nfail += 1
    tau_term_C3 = -(sp.Rational(16, 3)*sp.pi**2*G**2*tau**2)/(8*sp.pi*G)  # = -(2pi/3) G tau^2
    tau_term_conv = (K/6)*tau
    # identity: tau_term_C3 = (K/6) tau ON the trace condition K = -4 pi G tau
    if not check("C4-tau2-as-(K/6)tau",
                 sp.simplify((tau_term_C3 - tau_term_conv).subs(K, -4*sp.pi*G*tau)), 0):
        nfail += 1

    # ========================================================================
    # C5: fixed-volume-element reading => traceless part of pi^ij vanishes,
    # i.e. Sigma^ij = 8 pi G (tau^ij - h^ij tau/3). Its trace is empty (0=0),
    # so K is NOT fixed: complementary to, not equivalent with, eq:bdy-EE.
    # ========================================================================
    tau_tilde_trace = sp.simplify(tau - sp.Rational(1, 3)*hi_i*tau)
    if not check("C5-traceless-part-trace-zero", tau_tilde_trace, 0):
        nfail += 1
    Sigma_trace_under_C5 = sp.simplify(0 - 8*sp.pi*G*tau_tilde_trace)
    if not check("C5-K-unfixed", Sigma_trace_under_C5, 0):
        nfail += 1

    # ========================================================================
    # R3: two-tube counterexample at r_B = 1.
    #   A: M=0,    Lam=0     (flat)
    #   B: M=5/12, Lam=-1/4  (SdS)
    # Both: K=2, R3=2, tau=-1/(2 pi G). Sigma^2: 2/3 vs 1/6. Lam_eff: 0 vs -1/4.
    # ========================================================================
    rb1 = sp.Integer(1)
    tgA = tube_geometry(sp.Integer(0), sp.Integer(0), rb1)
    tgB = tube_geometry(sp.Rational(5, 12), sp.Rational(-1, 4), rb1)

    for nm, ok in [("R3-A-K=2", check("R3-A-K=2", tgA['K'], 2)),
                   ("R3-B-K=2", check("R3-B-K=2", tgB['K'], 2)),
                   ("R3-A-R3=2", check("R3-A-R3=2", tgA['R3'], 2)),
                   ("R3-B-R3=2", check("R3-B-R3=2", tgB['R3'], 2))]:
        nfail += (not ok)

    tauA = sp.simplify(-tgA['K']/(4*sp.pi*G))
    tauB = sp.simplify(-tgB['K']/(4*sp.pi*G))
    nfail += (not check("R3-tau=-1/(2piG)", sp.simplify(tauA + 1/(2*sp.pi*G)), 0))
    nfail += (not check("R3-tauA=tauB", sp.simplify(tauA - tauB), 0))

    SigA2 = sp.simplify(tgA['KijKij'] - tgA['K']**2/3)
    SigB2 = sp.simplify(tgB['KijKij'] - tgB['K']**2/3)
    nfail += (not check("R3-A-Sigma2=2/3", SigA2, sp.Rational(2, 3)))
    nfail += (not check("R3-B-Sigma2=1/6", SigB2, sp.Rational(1, 6)))

    LamA = sp.simplify(tgA['R3']/2 - tgA['K']**2/2 + tgA['KijKij']/2)
    LamB = sp.simplify(tgB['R3']/2 - tgB['K']**2/2 + tgB['KijKij']/2)
    nfail += (not check("R3-A-Lam_eff=0", LamA, 0))
    nfail += (not check("R3-B-Lam_eff=-1/4", LamB, sp.Rational(-1, 4)))
    nfail += (not check("R3-Sigma2-distinguishes", sp.simplify(SigA2 - SigB2),
                        sp.Rational(1, 2)))

    # ========================================================================
    # R4: dimension bookkeeping (declarative integers; [X] = mass dimension).
    # ========================================================================
    nfail += (not check("R4-[Gtau]=[K]=1", (-2) + 3, 1))
    nfail += (not check("R4-[G^2tau^2]=2", -4 + 6, 2))
    nfail += (not check("R4-[SigmaSigma]=2", 1 + 1, 2))
    nfail += (not check("R4-[GTnn]=2", -2 + 4, 2))

    return nfail


# ----------------------------------------------------------------------------
# 3.  Self-test: injected perturbations must make controls FIRE.
# ----------------------------------------------------------------------------
def selftest():
    fired = 0
    total = 0

    def expect_fire(name, expr, expected):
        nonlocal fired, total
        total += 1
        diff = sp.simplify(expr - expected)
        did_fire = (diff != 0)
        fired += int(did_fire)
        print(f"  [selftest] {name}: {'FIRED (good)' if did_fire else 'DID NOT FIRE (bad)'}")

    print("Self-test: injected perturbations (each must FIRE):")

    # (a) wrong sign in C1
    expect_fire("C1 sign flip", 4*sp.pi*G*tau, -4*sp.pi*G*tau)
    # (b) wrong Sigma coefficient (the K^ij - K h^ij trap misapplied)
    expect_fire("C2b wrong K^2 coefficient",
                R3sym/2 - K**2 + Sigma2sym/2,
                R3sym/2 - K**2/3 + Sigma2sym/2)
    # (c) wrong boundary dimension h^i_i = 2
    expect_fire("C1 wrong boundary dim", K - 2*K, -2*K)
    # (d) R3 counterexample: perturb case B Sigma^2 target 1/6 -> 2/3
    tgB = tube_geometry(sp.Rational(5, 12), sp.Rational(-1, 4), sp.Integer(1))
    SigB2 = sp.simplify(tgB['KijKij'] - tgB['K']**2/3)
    expect_fire("R3-B Sigma2 wrong target", SigB2, sp.Rational(2, 3))
    # (e) dimension bookkeeping
    expect_fire("R4 wrong [Gtau]", (-2) + 3, 0)
    # (f) Gauss-Codazzi with wrong sign on Rnn
    tg = tube_geometry(sp.Integer(0), Lam)
    expect_fire("C2 wrong Rnn sign",
                tg['R3'] - tg['K']**2 + tg['KijKij'],
                tg['R4'] + 2*tg['Rnn'])
    # (g) Hamiltonian constraint with wrong overall Lambda (M=0,Lam=0 -> 1)
    tg0 = tube_geometry(sp.Integer(0), sp.Integer(0))
    expect_fire("C2 wrong vacuum Lam target",
                tg0['R3']/2 - tg0['K']**2/2 + tg0['KijKij']/2, 1)

    print(f"Self-test: {fired}/{total} perturbations fired (all must fire).")
    return fired == total


# ----------------------------------------------------------------------------
# 4.  Main
# ----------------------------------------------------------------------------
def main():
    do_selftest = '--selftest' in sys.argv
    print("="*72)
    print("verify_329_r1.py -- Problem G-derived, Missing-step item (iv)")
    print("="*72)

    ok_st = True
    if do_selftest:
        ok_st = selftest()
        print()

    nfail = run_battery()
    total = len(RESULTS)
    npass = sum(1 for _, ok, _ in RESULTS if ok)
    print("-"*72)
    print(f"BATTERY: {npass}/{total} checks passed, {nfail} failed.")
    for name, ok, diff in RESULTS:
        flag = "PASS" if ok else "FAIL"
        extra = "" if ok else f"  residual={diff}"
        print(f"  [{flag}] {name}{extra}")
    print("-"*72)
    if do_selftest:
        print(f"SELFTEST: {'ALL PERTURBATIONS FIRED' if ok_st else 'SOME PERTURBATION DID NOT FIRE'}")
    print("INVARIANTS (expected values):")
    print("  C2 Gauss-Codazzi   R3 - K^2 + KijKij = R4 - 2 Rnn        : exact (4 cases)")
    print("  C2 Hamiltonian(vac) Lam = R3/2 - K^2/2 + KijKij/2        : reproduces Lam")
    print("  C2b Sigma traceless Lam = R3/2 - K^2/3 + Sigma^2/2       : exact")
    print("  C1 trace condition  K = -4 pi G tau                      : exact")
    print("  C3 converted        Lam = R3/2 - (16pi^2/3)G^2tau^2 + Sigma^2/2 + 8piG T_nn")
    print("  C4 conversion       K/6 = -(2pi/3) G tau                 : exact")
    print("  R3 counterexample   K=2,R3=2,tau=-1/(2piG); Sig^2 2/3 vs 1/6; Lam 0 vs -1/4")
    print("  R4 dimensions       [tau]=3,[G]=-2,[K]=1; all C3 terms dim 2")
    ok_all = (nfail == 0) and (not do_selftest or ok_st)
    print("="*72)
    print("RESULT:", "ALL CHECKS PASS" if ok_all else "FAILURES PRESENT")
    return 0 if ok_all else 1


if __name__ == '__main__':
    sys.exit(main())