# verify_336_r1.py -- Proposal 336 (G-derived Missing-step item (iii): the
# stationarity edge eq:bdy-EE of Assumption ass:bdy-EE, ch12 L184-193).
#
# Read-only verification pack. Writes nothing; prints the battery and exits
# 0 iff all checks pass (or, under --selftest, all perturbations fire).
#
# Sections
#   A  Variational algebra of eq:bdy-EE: the volume-variation (Jacobi) identity;
#      fixed boundary volume element <=> traceless variation; the three readings
#      (U: pi=0 unconstrained; A: h_ij pi^ij = 0, the DISPLAYED equation;
#      B: traceless part of pi^ij vanishes, the LITERAL fixed-volume-element
#      reading) and their relations; the spherically symmetric tube reduction;
#      the functional discrimination between A and B.
#   B  SdS tube geometry from the corpus conventions (ch12 eq:induced, eq:K,
#      eq:BY): the K closed form computed programmatically from Christoffel
#      symbols, K_ijK^ij, the traceless part Sigma^ij = a_K E, the ch12
#      asymptotic anchors, every recorded 329 review-r2 value, the C1
#      re-derivation, the Exercise-4 reduction (dK/dLambda, dK/dM, solvability),
#      the C2 identity, and Lambda_eff at the recorded points.
#   C  Fixed-algebra stationarity structure (the Problem-B criterion transfer
#      check at the qubit level): automatic stationarity of the relative
#      entropy, the fixed-algebra first law, and the scalar-modular-exponent
#      criterion on the traceless Hermitian space.
#
# Conventions: signature (-,+,+,+); tube r = r_B in
#   g = -f dt^2 + f^-1 dr^2 + r^2 dOmega^2,  f = 1 - 2M/r - Lambda r^2/3,
# outward unit normal n^mu = (0, sqrt(f), 0, 0), n_r = 1/sqrt(f);
# K_ij = grad_(mu n_nu) pulled back (ch12 eq:K), so K = (1/2)f'/sqrt(f) + 2 sqrt(f)/r_B
# with f' = df/dr = 2M/r^2 - 2 Lambda r/3; pi^ij as in ch12 eq:BY; tau collects
# the non-geometric boundary stress, tau = h_ij T_bdy^ij + (2/sqrt|h|) h_ij dS_ent/dh_ij.
#
# Recorded 329 values cross-checked (source: proposals/329-g-dim1-boundary-to-bulk-conversion/
# review-r2.md L37 and L41, read live): de Sitter tube (M=0, Lambda=0.07, r_B=1.7):
# K = 1.09503589, K_ijK^ij = 0.64706208, R3 = 0.69204153; SdS (M=0.37, Lambda=0.11,
# r_B=1.9): K = 0.77535708, Sigma^2 = 0.06676911; flat (r_B=1, M=0): K=2, R3=2,
# K_ijK^ij=2, Sigma^2=2/3; case B (M=5/12, Lambda=-1/4, r_B=1): K=2, K_ijK^ij=1.5,
# Sigma^2=1/6; AdS (Lambda=-3/ell^2, M=0, ell=1, r_B=10): K = 3.005012.
# The recorded R = 4 Lambda and R_nn = Lambda values are NOT re-derived here (no
# 4D Ricci engine in this pack; the load-bearing C2 identity is re-derived in B5).
#
# Run:  python -I -B verify_336_r1.py            (battery)
#       python -I -B verify_336_r1.py --selftest (perturbations must fire)

import random
import sys

import sympy as sp

try:
    import numpy as np
except ImportError:  # pragma: no cover
    print("numpy is required for Section C")
    sys.exit(2)

SEED = 336
PERTURB = None  # set by --selftest; the targeted check must FAIL under it

RESULTS = []  # list of (check_id, ok, detail)


def check(cid, ok, detail=""):
    RESULTS.append((cid, bool(ok), detail))


def num(expr, subs=None, **kw):
    allsubs = {}
    if subs:
        allsubs.update(subs)
    allsubs.update({sp.Symbol(k): v for k, v in kw.items()})
    return float(sp.N(expr.subs(allsubs), 15))


def close(a, b, tol=1e-7):
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


# --------------------------------------------------------------------------
# Section A: variational algebra of eq:bdy-EE
# --------------------------------------------------------------------------

def section_A():
    # --- A1 Jacobi / volume-variation identity -----------------------------
    # d/deps det(h + eps D)|_0 = det(h) h^ij D_ij  (hence d sqrt|h| =
    # (1/2) sqrt|h| h^ij D_ij for either signature).
    hs = sp.symbols("h11 h12 h13 h22 h23 h33")
    ds = sp.symbols("d11 d12 d13 d22 d23 d33")
    H = sp.Matrix([[hs[0], hs[1], hs[2]],
                   [hs[1], hs[3], hs[4]],
                   [hs[2], hs[4], hs[5]]])
    D = sp.Matrix([[ds[0], ds[1], ds[2]],
                   [ds[1], ds[3], ds[4]],
                   [ds[2], ds[4], ds[5]]])
    e = sp.symbols("eps")
    lin = sp.det(H + e * D).series(e, 0, 2).removeO().coeff(e, 1)
    rhs = sp.det(H) * (H.inv() * D).trace()
    resid = sp.simplify(lin - rhs)
    if PERTURB == "A1":  # factor-2 error injected
        resid = sp.simplify(lin - 2 * rhs)
    check("A1", resid == 0,
          "d det(h+eps D)/deps|_0 - det(h) h^ij D_ij = 0 (symbolic 3x3)")

    # --- A2 fixed volume element <=> traceless variation --------------------
    random.seed(SEED)
    ok_a2 = True
    for _ in range(6):
        Hh = sp.diag(*[sp.Rational(random.randint(3, 20), 5) for _ in range(3)])
        M0 = sp.Matrix([[sp.Rational(random.randint(-4, 4), 2) for _ in range(3)]
                        for _ in range(3)])
        D0 = sp.simplify((M0 + M0.T) / 2)
        tr = (Hh.inv() * D0).trace()
        if PERTURB == "A2":  # skip the projection: claim the unprojected D preserves volume
            D = D0
        else:
            D = sp.simplify(D0 - (tr / 3) * Hh)  # Tr(H^-1 D) = 0 exactly
        if sp.simplify((Hh.inv() * D).trace()) != 0:
            ok_a2 = False
        eps = 1e-6
        vp = float(sp.sqrt(sp.det(Hh + eps * D)))
        vm = float(sp.sqrt(sp.det(Hh - eps * D)))
        if abs((vp - vm) / (2 * eps)) > 1e-8:
            ok_a2 = False
    # tooth: a non-traceless variation must move the volume element
    Ht = sp.eye(3)
    Dn = sp.diag(sp.Integer(1), 0, 0)
    eps = 1e-6
    vp = float(sp.sqrt(sp.det(Ht + eps * Dn)))
    vm = float(sp.sqrt(sp.det(Ht - eps * Dn)))
    fd = abs((vp - vm) / (2 * eps))
    if not (fd > 0.1):
        ok_a2 = False
    check("A2", ok_a2,
          "6 random traceless variations: |d sqrt|h|| = 0; non-traceless tooth moves it")

    # --- A3 the three readings (orthonormal frame h = diag(-1,1,1)) ---------
    hid = sp.diag(-1, 1, 1)
    him = hid.inv()

    def readA(P):  # h_ij pi^ij = 0  (displayed eq:bdy-EE)
        return sp.simplify((hid * P).trace())

    def readB(P):  # pi^ij - (1/3) h^ij h_kl pi^kl = 0 (literal fixed-volume reading)
        tr = (hid * P).trace()
        return sp.simplify(P - (tr / 3) * him) == sp.zeros(3, 3)

    pA = sp.diag(0, 1, -1)   # A true, B false
    pB = hid                # B true, A false (pi^ij = h^ij)
    p0 = sp.zeros(3, 3)     # both true (= U)
    pN = sp.diag(1, 0, 0)   # both false
    ok_a3 = (readA(pA) == 0) and not readB(pA)
    ok_a3 = ok_a3 and readB(pB) and (readA(pB) != 0)
    ok_a3 = ok_a3 and (readA(p0) == 0) and readB(p0)
    ok_a3 = ok_a3 and (readA(pN) != 0) and not readB(pN)
    # A and B together <=> pi = 0 (symbolic, general symmetric pi)
    ps = sp.symbols("p11 p12 p13 p22 p23 p33")
    P = sp.Matrix([[ps[0], ps[1], ps[2]],
                   [ps[1], ps[3], ps[4]],
                   [ps[2], ps[4], ps[5]]])
    tr = (hid * P).trace()  # = -p11 + p22 + p33
    eqs = [sp.Eq(tr, 0)]
    R = P - (tr / 3) * him
    eqs += [sp.Eq(R[i, j], 0) for i in range(3) for j in range(i, 3)]
    sol = sp.solve(eqs, list(ps), dict=True)
    trivial = (sol == []) or all(
        len(s) == 6 and all(sp.simplify(v) == 0 for v in s.values()) for s in sol)
    ok_a3 = ok_a3 and trivial
    if PERTURB == "A3":  # claim: reading A implies reading B
        ok_a3 = ok_a3 and bool(readB(pA))
    check("A3", ok_a3,
          "diag(0,1,-1): A true B false; pi=h: B true A false; solve(A,B) = {0} only")

    # --- A4 symmetric-tube reduction ----------------------------------------
    f, rB, P_, Q_, a_, c_, s2 = sp.symbols("f r P Q a c s2", positive=True)
    xixi = sp.diag(1, 0, 0)                       # xi^i xi^j, xi = dt
    hbar = sp.diag(-1 / f, 1 / rB ** 2, 1 / (rB ** 2 * s2))  # h^ij
    hlow = sp.diag(-f, rB ** 2, rB ** 2 * s2)     # h_ij
    # A4a: q^ij = h^ij + f^-1 xi xi is the inverse sphere metric
    q = sp.simplify(hbar + xixi / f)
    ok_a4a = (sp.simplify(q[0, 0]) == 0
              and sp.simplify(q[1, 1] - 1 / rB ** 2) == 0
              and sp.simplify(q[2, 2] - 1 / (rB ** 2 * s2)) == 0)
    check("A4a", ok_a4a, "q^ij = h^ij + f^-1 xi xi = diag(0, 1/r^2, 1/(r^2 s^2))")

    # A4b: pi = P xi xi + Q h  =>  h_ij pi^ij = -P f + 3Q
    Pi = P_ * xixi + Q_ * hbar
    tr_tube = sp.simplify((hlow * Pi).trace())
    ok_a4b = sp.simplify(tr_tube - (-P_ * f + 3 * Q_)) == 0
    check("A4b", ok_a4b, "h_ij pi^ij = -P f + 3Q (symbolic)")

    # A4c: traceless part = P E with E = xi xi + (f/3) h^ij
    trnum = -P_ * f + 3 * Q_
    PT = sp.simplify(Pi - (trnum / 3) * hbar)  # CONTRAVARIANT projection
    E = sp.simplify(xixi + (f / 3) * hbar)
    ok_a4c = all(sp.simplify(PT[i, j] - P_ * E[i, j]) == 0
                 for i in range(3) for j in range(3))
    check("A4c", ok_a4c, "pi^ij - (1/3) h^ij (h_kl pi^kl) = P (xi xi + (f/3) h^ij)")

    # A4d: E != 0 for f > 0, hence reading B <=> P = 0
    ok_a4d = (sp.simplify(E[0, 0] - sp.Rational(2, 3)) == 0
              and sp.simplify(E[1, 1] - f / (3 * rB ** 2)) == 0
              and sp.simplify(E[1, 1]) != 0)
    check("A4d", ok_a4d, "E^tt = 2/3, E^thth = f/(3 r^2) != 0 for f>0: B <=> P = 0")

    # A4e: invariant tensors on the tube form a 2-dim space, basis {xi xi, h}
    T = a_ * xixi + c_ * q
    solPQ = sp.solve([sp.Eq(T[0, 0], P_ - Q_ / f),
                      sp.Eq(T[1, 1], Q_ / rB ** 2),
                      sp.Eq(T[2, 2], Q_ / (rB ** 2 * s2))], [P_, Q_], dict=True)
    ok_a4e = (bool(solPQ) and sp.simplify(solPQ[0][P_] - (a_ + c_ / f)) == 0
              and sp.simplify(solPQ[0][Q_] - c_) == 0)
    if PERTURB == "A4":  # claim: the invariant space is 3-dimensional
        # The (t,theta) cross tensor W (W^{t theta} = 1/2, others 0) would have
        # to lie in span{xi xi, h}: the tt and thth components force P = Q = 0,
        # then the t-theta component forces 1/2 = 0. Claim it is solvable.
        solW = sp.solve([sp.Eq(0, P_), sp.Eq(0, Q_ / rB ** 2),
                         sp.Eq(sp.Rational(1, 2), 0)], [P_, Q_], dict=True)
        ok_a4e = ok_a4e and (solW != [])
    check("A4e", ok_a4e,
          "a xi xi + c q = P xi xi + Q h with P = a + c/f, Q = c (invertible map)")

    # A5 functional discrimination: B fixes the electric invariant, leaves the
    # trace free; A fixes the trace.
    aK_d, bK_d = sp.symbols("aK bK")
    trK = -f * aK_d + 3 * bK_d  # trace of K^ij = aK xi xi + bK h
    # B fixes aK (C5: aK = 8 pi G tau_E); the trace then still varies with bK:
    ok_a5 = sp.diff(trK.subs(aK_d, sp.Symbol("aKdata")), bK_d) == 3
    # A fixes the trace: trK = 0 determines bK from aK
    ok_a5 = ok_a5 and (sp.solve(sp.Eq(trK, 0), bK_d)[0] == f * aK_d / 3)
    check("A5", ok_a5,
          "B leaves tr K free in bK (d/d bK = 3); A fixes tr K = 0 -> bK = f aK/3")


# --------------------------------------------------------------------------
# Section B: SdS tube geometry, anchors, C1, Exercise 4, C2
# --------------------------------------------------------------------------

def section_B():
    r, M, Lam, ell, rB, u = sp.symbols("r M Lam ell rB u", positive=True)
    f = 1 - 2 * M / r - Lam * r ** 2 / 3
    fp = sp.diff(f, r)                      # = 2M/r^2 - 2 Lambda r/3
    fB = f.subs(r, rB)
    fpB = fp.subs(r, rB)
    sqf = sp.sqrt(fB)
    K = fpB / (2 * sqf) + 2 * sqf / rB      # corpus convention (ch12 eq:K)
    KijKij = fpB ** 2 / (4 * fB) + 2 * fB / rB ** 2
    R3 = 2 / rB ** 2
    Sig2 = sp.simplify(KijKij - K ** 2 / 3)
    aK = (rB - 3 * M) / (rB ** 2 * fB ** sp.Rational(3, 2))

    # --- B1 K closed form, computed programmatically from Christoffels ------
    s2 = sp.symbols("s2", positive=True)
    n_r = 1 / sqf
    G_r_tt = sp.Rational(1, 2) * fB * fpB            # Gamma^r_tt = (1/2) f f'
    G_r_thth = -sp.Rational(1, 2) * fB * 2 * rB      # Gamma^r_thth = -f r
    G_r_phph = -sp.Rational(1, 2) * fB * 2 * rB * s2  # Gamma^r_phph = -f r s^2
    K_tt = -G_r_tt * n_r
    K_thth = -G_r_thth * n_r
    K_phph = -G_r_phph * n_r
    K_prog = sp.simplify(K_tt / (-fB) + K_thth / rB ** 2 + K_phph / (rB ** 2 * s2))
    ok_b1 = sp.simplify(K_prog - K) == 0
    if PERTURB == "B1":
        ok_b1 = sp.simplify(K_prog + K) == 0
    check("B1", ok_b1,
          "K = (1/2)f'/sqrt f + 2 sqrt f / r_B from Christoffels + n_r = 1/sqrt f")

    # --- B1b K_ij K^ij -------------------------------------------------------
    Kt_t = K_tt / (-fB)        # mixed: f'/(2 sqrt f)
    Kth_th = K_thth / rB ** 2  # mixed: sqrt f / r_B
    KijKij_prog = sp.simplify(Kt_t ** 2 + 2 * Kth_th ** 2)
    ok_b1b = sp.simplify(KijKij_prog - KijKij) == 0
    check("B1b", ok_b1b, "K_ij K^ij = (1/4) f'^2/f + 2 f / r_B^2")

    # --- B1c Sigma^ij = a_K E on the tube (C5 symmetric-tube content) --------
    Ktt = K_tt / fB ** 2                    # K^tt = -f'/(2 f^{3/2})
    Kthth = K_thth / rB ** 4                # K^thth = sqrt f / r_B^3
    Ett = sp.Rational(2, 3)
    Ethth = fB / (3 * rB ** 2)
    S_tt = sp.simplify(Ktt - (K / 3) * (-1 / fB))
    S_thth = sp.simplify(Kthth - (K / 3) * (1 / rB ** 2))
    ok_b1c = (sp.simplify(sp.radsimp(S_tt - aK * Ett)) == 0
              and sp.simplify(sp.radsimp(S_thth - aK * Ethth)) == 0)
    check("B1c", ok_b1c,
          "Sigma^ij = a_K E, a_K = (r_B - 3M)/(r_B^2 f^{3/2}) (both components)")

    # --- B2 anchors and expansions -------------------------------------------
    # B2a flat M=0: K r_B = 2 exactly
    ok_b2a = sp.simplify(K.subs({M: 0, Lam: 0}) * rB - 2) == 0
    check("B2a", ok_b2a, "flat M=0: K = 2/r_B exactly")

    # B2b flat M != 0 series: 2/r - M/r^2 + 0/r^3 + (M^3/2)/r^4
    Kf = K.subs(Lam, 0)
    sf = sp.series(Kf.subs(rB, 1 / u), u, 0, 5)
    cf = [sp.simplify(sp.expand(sf.coeff(u, k))) for k in range(5)]
    exp_cf = [0, 2, -M, 0, M ** 3 / 2]
    if PERTURB == "B2":  # drop the mass term: claim u^2 coefficient is 0
        exp_cf = [0, 2, 0, 0, M ** 3 / 2]
    ok_b2b = all(sp.simplify(cf[k] - exp_cf[k]) == 0 for k in range(5))
    check("B2b", ok_b2b,
          "flat: K = 2/r - M/r^2 + 0/r^3 + (M^3/2)/r^4; the ch12 anchor "
          "'2/r_B + O(r_B^-3)' holds only for M=0 (recorded observation)")

    # B2c AdS M=0 series: 3/ell + (ell/2)/r^2 + 0/r^3 + (ell^3/8)/r^4
    Ka = K.subs({M: 0, Lam: -3 / ell ** 2})
    sa = sp.series(Ka.subs(rB, 1 / u), u, 0, 5)
    ca = [sp.simplify(sp.expand(sa.coeff(u, k))) for k in range(5)]
    exp_ca = [3 / ell, 0, ell / 2, 0, ell ** 3 / 8]
    ok_b2c = all(sp.simplify(ca[k] - exp_ca[k]) == 0 for k in range(5))
    check("B2c", ok_b2c, "AdS M=0: K = 3/ell + ell/(2 r^2) + 0/r^3 + (ell^3/8)/r^4")

    # B2d AdS M != 0: mass first enters at r^-5 with coefficient -M ell^3
    Kb = K.subs(Lam, -3 / ell ** 2)
    sb = sp.series(Kb.subs(rB, 1 / u), u, 0, 6)
    c3 = sp.simplify(sp.expand(sb.coeff(u, 3)))
    c5 = sp.simplify(sp.expand(sb.coeff(u, 5)))
    ok_b2d = (c3 == 0 and sp.simplify(c5 + M * ell ** 3) == 0)
    check("B2d", ok_b2d,
          "AdS M!=0: u^3 coefficient 0, u^5 coefficient -M ell^3: the mass is "
          "suppressed to O(r_B^-5) in AdS (vs O(r_B^-2) in flat)")

    # B2e recorded 329 values (review-r2 L37, L41)
    p_deS = {M: 0, Lam: sp.Rational(7, 100), rB: sp.Rational(17, 10)}
    ok_b2e1 = (close(num(K, p_deS), 1.09503589)
               and close(num(KijKij, p_deS), 0.64706208)
               and close(num(R3, p_deS), 0.69204153))
    check("B2e1", ok_b2e1, "de Sitter (0, 0.07, 1.7): K, K_ijK^ij, R3 reproduce 329")

    p_SdS = {M: sp.Rational(37, 100), Lam: sp.Rational(11, 100),
             rB: sp.Rational(19, 10)}
    ok_b2e2 = (close(num(K, p_SdS), 0.77535708)
               and close(num(Sig2, p_SdS), 0.06676911))
    check("B2e2", ok_b2e2, "SdS (0.37, 0.11, 1.9): K, Sigma^2 reproduce 329")

    p_flat = {M: 0, Lam: 0, rB: 1}
    ok_b2e3 = (sp.simplify(K.subs(p_flat) - 2) == 0
               and sp.simplify(R3.subs(p_flat) - 2) == 0
               and sp.simplify(KijKij.subs(p_flat) - 2) == 0
               and sp.simplify(Sig2.subs(p_flat) - sp.Rational(2, 3)) == 0)
    check("B2e3", ok_b2e3, "flat (r_B=1, M=0): K=2, R3=2, K_ijK^ij=2, Sigma^2=2/3 exact")

    p_cB = {M: sp.Rational(5, 12), Lam: sp.Rational(-1, 4), rB: 1}
    ok_b2e4 = (sp.simplify(K.subs(p_cB) - 2) == 0
               and sp.simplify(KijKij.subs(p_cB) - sp.Rational(3, 2)) == 0
               and sp.simplify(Sig2.subs(p_cB) - sp.Rational(1, 6)) == 0)
    check("B2e4", ok_b2e4, "case B (5/12, -1/4, 1): K=2, K_ijK^ij=3/2, Sigma^2=1/6 exact")

    p_AdS = {M: 0, Lam: -1, rB: 10}  # ell = 1
    ok_b2e5 = close(num(K.subs(Lam, -3 / ell ** 2).subs(p_AdS), {ell: 1}), 3.005012, 1e-6)
    check("B2e5", ok_b2e5, "AdS (ell=1, M=0, r_B=10): K = 3.005012 reproduces 329")

    # --- B3 C1 re-derivation --------------------------------------------------
    G_, tau_ = sp.symbols("G tau", positive=True)
    Ksym = sp.symbols("K")  # real, unrestricted sign (solution K = -4 pi G tau < 0)
    hpi = (1 / (8 * sp.pi * G_)) * (Ksym - 3 * Ksym) - tau_
    solC1 = sp.solve(sp.Eq(sp.simplify(hpi), 0), Ksym)
    ok_b3 = solC1 == [-4 * sp.pi * G_ * tau_]
    if PERTURB == "B3":  # coefficient error: -K/(2 pi G) - tau
        solC1 = sp.solve(sp.Eq(-Ksym / (2 * sp.pi * G_) - tau_, 0), Ksym)
        ok_b3 = solC1 == [-4 * sp.pi * G_ * tau_]
    check("B3", ok_b3,
          "reading A with eq:BY: h_ij pi^ij = -K/(4 pi G) - tau = 0 <=> K = -4 pi G tau")

    # --- B4 Exercise-4 reduction ---------------------------------------------
    dK_dLam = sp.simplify(sp.diff(K, Lam))
    dK_dM = sp.simplify(sp.diff(K, M))
    closed_dLam = (9 * M + Lam * rB ** 3 - 4 * rB) / (6 * fB ** sp.Rational(3, 2))
    closed_dM = (3 * M - rB) / (rB ** 3 * fB ** sp.Rational(3, 2))
    if PERTURB == "B4":  # the wrong (pre-correction) formula
        resid_lam = sp.simplify(dK_dLam + (rB / 3 + M / 6) / sqf - closed_dLam)
        ok_b4a = resid_lam == 0
    else:
        ok_b4a = sp.simplify(dK_dLam - closed_dLam) == 0
    nz_lam = num(dK_dLam, p_SdS)
    ok_b4a = ok_b4a and nz_lam < 0
    check("B4a", ok_b4a,
          "dK/dLambda = (9M + Lam r_B^3 - 4 r_B)/(6 f^{3/2}) != 0 at the SdS point "
          "(numeric %.6f): Lambda locally solvable" % nz_lam)

    ok_b4b = sp.simplify(dK_dM - closed_dM) == 0
    ok_b4b = ok_b4b and sp.simplify(dK_dM + aK / rB) == 0  # dK/dM = -a_K/r_B
    ok_b4b = ok_b4b and sp.simplify(dK_dM.subs(rB, 3 * M)) == 0  # photon-sphere locus
    nz_m = num(dK_dM, p_SdS)
    ok_b4b = ok_b4b and nz_m != 0
    check("B4b", ok_b4b,
          "dK/dM = (3M - r_B)/(r_B^3 f^{3/2}) = -a_K/r_B; zero locus r_B = 3M "
          "(photon sphere); nonzero at the SdS point (numeric %.6f)" % nz_m)

    # B4c implicit-function round trip at the SdS point (G = 1)
    K0 = num(K, p_SdS)
    tau_val = -K0 / (4 * sp.pi)  # G = 1
    target = float(-4 * sp.pi * 1.0 * tau_val)
    M0 = 0.37

    def KofL(Lval, Mval):
        return float(K.subs({M: Mval, Lam: Lval, rB: sp.Rational(19, 10)}))

    def bisect(Mval):
        # K decreasing in Lambda on (-0.5, 0.4) with f > 0 there
        lo, hi = -0.5, 0.4
        for _ in range(200):
            mid = (lo + hi) / 2
            if KofL(mid, Mval) > target:
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2

    L_rt = bisect(M0)
    ok_b4c1 = abs(L_rt - 0.11) < 1e-9
    slope_pred = nz_m / -nz_lam  # = -(dK/dM)/(dK/dLam)
    dM = 1e-4
    L1 = bisect(M0 + dM)
    slope_fd = (L1 - 0.11) / dM
    ok_b4c2 = abs(slope_fd - slope_pred) < 1e-3
    check("B4c", ok_b4c1 and ok_b4c2,
          "bisection round trip recovers Lambda=0.11 to 1e-9; finite-difference "
          "slope matches -(dK/dM)/(dK/dLam) to 1e-3 (dM=1e-4)")

    # --- B5 C2 identity -------------------------------------------------------
    resid = sp.Rational(1, 2) * R3 - sp.Rational(1, 3) * K ** 2 \
        + sp.Rational(1, 2) * Sig2 - Lam
    resid_exp = sp.expand(resid)
    ok_b5 = sp.simplify(resid_exp) == 0
    if PERTURB == "B5":
        ok_b5 = sp.simplify(resid_exp + K / 3) == 0
    check("B5", ok_b5,
          "(1/2)R^(3) - (1/3)K^2 + (1/2)Sigma^2 = Lam identically on the family "
          "(independent re-derivation of 329 C2 through this pack's pipeline)")

    # --- B6 Lambda_eff at the recorded points ---------------------------------
    Lam_eff = sp.Rational(1, 2) * R3 - sp.Rational(1, 3) * K ** 2 \
        + sp.Rational(1, 2) * Sig2
    pts = [
        (p_deS, sp.Rational(7, 100)),
        (p_SdS, sp.Rational(11, 100)),
        (p_flat, 0),
        (p_cB, sp.Rational(-1, 4)),
    ]
    ok_b6 = all(close(num(Lam_eff, pts_), float(lv), 1e-9) for pts_, lv in pts)
    # AdS point: Lam = -3/ell^2 = -3 at ell=1
    Lam_eff_AdS = Lam_eff.subs(Lam, -3 / ell ** 2).subs({ell: 1})
    ok_b6 = ok_b6 and close(num(Lam_eff_AdS, {rB: 10, M: 0}), -3.0, 1e-9)
    check("B6", ok_b6,
          "Lambda_eff = Lam at all five recorded points (0.07, 0.11, 0, -1/4, -3)")


# --------------------------------------------------------------------------
# Section C: fixed-algebra stationarity structure (Problem-B criterion transfer)
# --------------------------------------------------------------------------

def section_C():
    rng = np.random.default_rng(SEED)

    # --- C1 qubit family: automatic stationarity + first law -----------------
    I2 = np.eye(2, dtype=complex)
    sx = np.array([[0, 1], [1, 0]], dtype=complex)
    sy = np.array([[0, -1j], [1j, 0]], dtype=complex)
    sz = np.array([[1, 0], [0, -1]], dtype=complex)
    n = rng.normal(size=3)
    n = n / np.linalg.norm(n)
    rho0 = (I2 + 0.6 * (n[0] * sx + n[1] * sy + n[2] * sz)) / 2
    w0, V0 = np.linalg.eigh(rho0)
    H0 = -(V0 @ np.diag(np.log(w0)) @ V0.conj().T)  # = -ln rho0

    def entropy(rho):
        w = np.linalg.eigvalsh(rho)
        w = np.clip(w, 1e-300, None)
        return float(-(w * np.log(w)).sum())

    G1 = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
    X0 = (G1 + G1.conj().T) / 2
    X = 0.05 * X0 / np.linalg.norm(X0)
    G2 = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
    Y0 = (G2 + G2.conj().T) / 2
    Y = 0.05 * Y0 / np.linalg.norm(Y0)

    def rho_of(e):
        R = rho0 + e * X + e ** 2 * Y
        return R / np.trace(R).real

    def Sigma(e):
        R = rho_of(e)
        return -entropy(R) + float(np.trace(R @ H0).real)

    # C1a: Sigma(0) = 0, Sigma'(0) = 0, Sigma >= 0 on a grid (relative entropy)
    ok_c1a = abs(Sigma(0.0)) < 1e-12
    h = 1e-5
    dSigma = (Sigma(h) - Sigma(-h)) / (2 * h)
    ok_c1a = ok_c1a and abs(dSigma) < 1e-6
    grid = (0.02, 0.06, 0.1, -0.02, -0.06, -0.1)
    ok_c1a = ok_c1a and all(Sigma(e) > -1e-11 for e in grid)
    ok_c1a = ok_c1a and all(np.linalg.eigvalsh(rho_of(e)).min() > 0.05 for e in grid)
    check("C1a", ok_c1a,
          "Sigma(eps) = S(rho_eps||rho0): Sigma(0)=0, Sigma'(0)=0, Sigma>=0, "
          "rho_eps positive on the grid (automatic stationarity)")

    # C1b: fixed-algebra first law dS/deps|_0 = Tr(rho0' H0),
    # rho0' = X - rho0 Tr(X)  (the normalized-family derivative, traceless)
    rho_prime = X - rho0 * float(np.trace(X).real)
    direction = rho_prime  # correct: the projected (traceless) direction
    if PERTURB == "C1":  # forget the trace projection: use X itself
        direction = X
    first_law_check = float(np.trace(direction @ H0).real)
    h2 = 1e-6
    dS_num = (entropy(rho_of(h2)) - entropy(rho_of(-h2))) / (2 * h2)
    ok_c1b = abs(dS_num - first_law_check) < 1e-6
    check("C1b", ok_c1b,
          "dS/deps|_0 = Tr(rho0' H0) with rho0' = X - rho0 Tr(X); Tr(X) = %.4f, "
          "S(rho0) = %.4f" % (float(np.trace(X).real), entropy(rho0)))

    # --- C2 scalar-modular-exponent criterion --------------------------------
    def traceless_basis(n):
        mats = []
        for i in range(n):
            for j in range(i + 1, n):
                E = np.zeros((n, n), complex)
                E[i, j] = E[j, i] = 1
                mats.append(E / np.sqrt(2))
                E2 = np.zeros((n, n), complex)
                E2[i, j] = 1j
                E2[j, i] = -1j
                mats.append(E2 / np.sqrt(2))
        for k in range(1, n):  # standard diagonal Gell-Mann: diag(1..1,-k)/sqrt(k(k+1))
            d = np.zeros(n)
            d[:k] = 1
            d[k] = -k
            mats.append(np.diag(d) / np.sqrt(k * (k + 1)))
        return mats

    for n in (2, 3):
        basis = traceless_basis(n)
        assert len(basis) == n * n - 1
        rng2 = np.random.default_rng(SEED + 100 + n)
        G = rng2.normal(size=(n, n)) + 1j * rng2.normal(size=(n, n))
        Hn = (G + G.conj().T) / 2
        Hn = Hn / np.linalg.norm(Hn)
        pair = np.array([float(np.trace(b @ Hn).real) for b in basis])
        rank = int(np.linalg.matrix_rank(pair.reshape(1, -1)))
        expected_rank = 2 if PERTURB == "C2" else 1
        ok = (rank == expected_rank
              and len(basis) - rank == n * n - 2
              and np.abs(pair).max() > 1e-10)
        # scalar H0: all pairings vanish
        Hisca = np.eye(n, dtype=complex)
        ok = ok and all(abs(float(np.trace(b @ Hisca).real)) < 1e-12 for b in basis)
        check("C2-n%d" % n, ok,
              "traceless Hermitian space dim %d; functional rank %d for non-scalar "
              "H0 -> kernel codim 1; H0 scalar -> all pairings 0"
              % (len(basis), rank))


# --------------------------------------------------------------------------
# runner
# --------------------------------------------------------------------------

N_CHECKS = 31  # A: 9 (A1, A2, A3, A4a-e, A5)
#               B: 18 (B1, B1b, B1c, B2a-d, B2e1-5, B3, B4a-c, B5, B6)
#               C: 4 (C1a, C1b, C2-n2, C2-n3)


def run_battery(quiet=False):
    global RESULTS
    RESULTS = []
    section_A()
    section_B()
    section_C()
    n_fail = sum(1 for _, ok, _ in RESULTS if not ok)
    n = len(RESULTS)
    if not quiet:
        for cid, ok, detail in RESULTS:
            print("[%s] %s -- %s" % ("ok" if ok else "FAIL", cid, detail))
        print("BATTERY: %d/%d checks passed, %d failed." % (n - n_fail, n, n_fail))
        if n_fail == 0:
            print("RESULT: ALL CHECKS PASS")
        else:
            print("RESULT: FAILURES PRESENT")
    return n, n_fail


PERTURBATIONS = [
    ("A1", "A1", "factor-2 error in the Jacobi/volume-variation identity"),
    ("A2", "A2", "claim an unprojected (non-traceless) variation preserves the volume"),
    ("A3", "A3", "claim reading A implies reading B (counterexample diag(0,1,-1))"),
    ("A4", "A4e", "claim the tube invariant-tensor space is 3-dimensional"),
    ("B1", "B1", "sign-flipped K closed form"),
    ("B2", "B2b", "drop the -M/r_B^2 mass term from the flat expansion"),
    ("B3", "B3", "C1 coefficient error K = -2 pi G tau"),
    ("B4", "B4a", "wrong dK/dLambda formula -(r_B/3 + M/6)/sqrt f"),
    ("B5", "B5", "C2 identity broken by a spurious K/3 term"),
    ("C1", "C1b", "first law with the unprojected variation direction"),
    ("C2", "C2-n2", "scalar-criterion rank claim broken (rank 2)"),
]


def run_selftest():
    global PERTURB
    fired = 0
    for tag, target, desc in PERTURBATIONS:
        PERTURB = tag
        _, n_fail = run_battery(quiet=True)
        failed_ids = {cid for cid, ok, _ in RESULTS if not ok}
        PERTURB = None
        if target in failed_ids:
            fired += 1
            print("[fired] %s: %s -> targeted check %s FAILED" % (tag, desc, target))
        else:
            print("[DEAD]  %s: %s -> targeted check %s did NOT fail (%d failures)"
                  % (tag, desc, target, n_fail))
    total = len(PERTURBATIONS)
    print("SELFTEST: %d/%d perturbations fired." % (fired, total))
    if fired == total:
        print("SELFTEST: ALL PERTURBATIONS FIRED")
        return 0
    print("SELFTEST: INCOMPLETE")
    return 1


def main():
    if "--selftest" in sys.argv:
        sys.exit(run_selftest())
    n, n_fail = run_battery()
    if n != N_CHECKS:
        print("WARNING: expected %d checks, ran %d" % (N_CHECKS, n))
    sys.exit(0 if n_fail == 0 and n == N_CHECKS else 1)


if __name__ == "__main__":
    main()