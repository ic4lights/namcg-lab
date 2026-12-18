# verify229_r2.py - item 229, round 2
# The gauge-fixed (Faddeev-Popov) computation of the (d sigma)^2 content of
# the B_2 channel, within the item-228 H2-relaxed class, addressing
# review-r1 findings F1 (false survival mechanism), F2 (tautological ghost
# check), F3 (zero-mode wording).
#
# Run:  python -I verify229_r2.py   (exit 0; stdout byte-identical on re-run)
#
# CONVENTIONS (item-228 class, ch03 eq:Smicro / eq:Dmu-Phi / eq:V):
#   Euclidean flat scaffold (ass:aux-metric), ONE Lorentz slot,
#   Phi = Phibar + P, Phibar = r*I, r = v + sigma, A = a (Abar = 0),
#   W = D Phi = ds*I + dP - i r a - i a P,  ds = d sigma (one slot),
#   S2 = Tr(W^dag W) quadratic in (P, a).  Internal size n (n=2,3 symbolic).
#
# REALITY CONVENTION (the crux of round 2, FP1):
#   Gauge group U(n): Phi -> U Phi, U = exp(i alpha), alpha HERMITIAN
#   (n^2 real); connection law A -> U A U^dag - i (dU) U^dag (P-i, established).
#   The infinitesimal law delta A = d alpha + i[alpha, A] PRESERVES the
#   Hermitian matrices and does NOT preserve the anti-Hermitian ones, so the
#   connection fluctuation a is HERMITIAN (n^2 real per slot) for the compact
#   U(n) of appH L4604-4640.  (Item-228/verify229_r1 used a = X+iY, a general
#   complex matrix, 2n^2 real - the complexified reading; both are computed.)
#
# FLUCTUATION SPLIT (ch05 L256; appH L4577-4582):
#   P = H + K,  H = (P+P^dag)/2 Hermitian,  K = (P-P^dag)/2 anti-Hermitian.
#   Tr(P^dag P) = Tr(H^2) + Tr(K^dag K), no cross term.
#   Gauge orbit of Phibar at the background: delta P = i r alpha (anti-
#   Hermitian, i.e. the K block), delta a = d alpha (Hermitian).  For U(n)
#   the orbit is the whole K block (appH: "16 - dim G_int = 0" for U(4)).
#
# THE B_2 CHANNEL (the load-bearing item):
#   B2 = 2 ds Im Tr(a P).  For Hermitian a, Im Tr(a H) = 0 and Im Tr(a K) is
#   the only piece: B2 = 2 ds Im Tr(a K) couples to the ANTI-HERMITIAN
#   (Goldstone) block ONLY (ch05: "A_mu mixes only with the anti-Hermitian
#   part of dPhi").  On the completely-broken slice K = 0 (appH L4604-4640),
#   B2 = 0, so the B_2^2 channel -(ds^2/r^2) Tr(K^dag K) CANCELS and the
#   gauge-fixed (d sigma)^2 content of this channel is ZERO.  For the
#   complexified a the B_2^2 channel is -(ds^2/r^2) Tr(P^dag P) and its
#   slice restriction keeps only the Hermitian half.  Either way the r1
#   survival claim (delta W unchanged) is false.
#
# Controls (each must FIRE): anti-Hermitian reality is not gauge-preserved;
#   Im Tr(a H) vanishes (the B2 vertex does NOT couple to H); the B_2^2
#   channel with the H block instead of K; the survival claim
#   delta-W_gf = delta-W_slice for the Hermitian slice (detected as false);
#   the K-only channel is not the full 2n^2 trace; the wrong B1 formula in
#   the F3 block (it misses the -2 r^2 cancellation on the orbit tangent).

import random

import sympy as sp

PASS = 0
FAIL = 0
CTRL = 0


def chk(name, cond, why=""):
    global PASS, FAIL
    if cond:
        PASS += 1
        print("PASS  " + A(name))
    else:
        FAIL += 1
        print("FAIL  " + A(name) + (("   [" + A(why) + "]") if why else ""))


def ctrl(name, fired, why=""):
    global CTRL, FAIL
    if fired:
        CTRL += 1
        print("CTRL-FIRED  " + A(name))
    else:
        FAIL += 1
        print("CTRL-FAILED  " + A(name) + (("   [" + A(why) + "]") if why else ""))


def A(s):
    return str(s).encode("ascii", "replace").decode("ascii")


v = sp.Symbol("v", positive=True)
sig = sp.Symbol("sigma", real=True)
r = v + sig
ds = sp.Symbol("ds", real=True)          # one slot's d sigma component


# --------------------------------------------------------------------------
# Real-component builders for n x n matrices.
#   herm(n,tag):      Hermitian,      n^2 real coords (diag real, off-di conj.)
#   antiherm(n,tag):  anti-Hermitian, n^2 real coords (diag imag, off-di -conj)
#   general(n,tag):   general complex, 2n^2 real coords.
# Each returns (matrix, [coords]) so a reality can be imposed by subs({c:0}).
# --------------------------------------------------------------------------
def herm(n, tag):
    M = sp.zeros(n, n)
    coords = []
    for j in range(n):
        for k in range(j, n):
            xr = sp.Symbol("%sR%d%d" % (tag, j, k), real=True)
            coords.append(xr)
            if j == k:
                M[j, j] = xr
            else:
                xi = sp.Symbol("%sI%d%d" % (tag, j, k), real=True)
                coords.append(xi)
                M[j, k] = xr + sp.I * xi
                M[k, j] = xr - sp.I * xi
    return M, coords


def antiherm(n, tag):
    M = sp.zeros(n, n)
    coords = []
    for j in range(n):
        for k in range(j, n):
            if j == k:
                xi = sp.Symbol("%sI%d%d" % (tag, j, k), real=True)
                coords.append(xi)
                M[j, j] = sp.I * xi          # purely imaginary diagonal
            else:
                xr = sp.Symbol("%sR%d%d" % (tag, j, k), real=True)
                xi = sp.Symbol("%sI%d%d" % (tag, j, k), real=True)
                coords += [xr, xi]
                M[j, k] = xr + sp.I * xi
                M[k, j] = -xr + sp.I * xi     # K[k,j] = -conj(K[j,k])
    return M, coords


def general(n, tag):
    M = sp.zeros(n, n)
    coords = []
    for j in range(n):
        for k in range(n):
            xr = sp.Symbol("%sR%d%d" % (tag, j, k), real=True)
            xi = sp.Symbol("%sI%d%d" % (tag, j, k), real=True)
            coords += [xr, xi]
            M[j, k] = xr + sp.I * xi
    return M, coords


def trM(M):
    return sp.expand(sp.trace(M))


def fsq(M):
    """Hermitian norm Tr(M^dag M) = sum |M_ij|^2, expanded (real, >=0)."""
    return sp.expand(sp.trace(M.conjugate().T * M))


def imm(M):
    """Im Tr(M), exact for real-coordinate symbols."""
    return sp.expand(sp.im(sp.trace(M)))


def is_herm(X):
    return all(sp.simplify((X - X.conjugate().T)[j, k]) == 0
               for j in range(X.rows) for k in range(X.cols))


def is_aherm(X):
    return all(sp.simplify((X + X.conjugate().T)[j, k]) == 0
               for j in range(X.rows) for k in range(X.cols))


for n in (2, 3):
    print()
    print("=" * 74)
    print("n = %d" % n)
    print("=" * 74)

    # ------------------------------------------------------------------
    # FP1  reality convention: which reality of A is preserved by the
    # gauge law  delta A = d alpha + i[alpha, A]  (alpha Hermitian)?
    # ------------------------------------------------------------------
    al, alcrd = herm(n, "al")            # gauge parameter, Hermitian
    dal, dalcrd = herm(n, "dl")           # d alpha, Hermitian (independent slot)
    Aher, _ = herm(n, "Ah")          # candidate connection, Hermitian
    Aah, _ = antiherm(n, "Aa")       # candidate connection, anti-Hermitian

    dA_h = dal + sp.I * (al * Aher - Aher * al)     # delta A, Hermitian A
    dA_a = dal + sp.I * (al * Aah - Aah * al)       # delta A, antiherm A
    chk("FP1a  delta A = d al + i[al,A] preserves HERMITIAN A (al,dal Hermitian)",
        is_herm(dA_h),
        "the connection fluctuation a is Hermitian (n^2 real) for compact U(n)")
    herm_aa = sp.simplify((dA_a + dA_a.conjugate().T) / 2)
    chk("FP1b  delta A of an anti-Hermitian A is NEITHER Hermitian NOR anti-"
        "Hermitian: [al,Aah] is Hermitian, so i[al,Aah] is anti-Hermitian and "
        "the Hermitian part of delta A is exactly d al != 0",
        all(sp.simplify((herm_aa - dal)[j, k]) == 0 for j in range(n)
            for k in range(n))
        and not is_aherm(dA_a) and not is_herm(dA_a),
        "an anti-Hermitian A is mapped out of itself (delta A has nonzero "
        "Hermitian part d al); Hermitian is the stable reality, so a is "
        "Hermitian for the compact gauge group")

    # ------------------------------------------------------------------
    # FP2  the B_2 vertex couples to the ANTI-HERMITIAN (Goldstone) block.
    # ------------------------------------------------------------------
    H, Hcrd = herm(n, "H")
    K, Kcrd = antiherm(n, "K")
    P = H + K
    aherm, ac = herm(n, "aa")        # a Hermitian (the stable reality)

    b2_full = imm(aherm * P)          # Im Tr(a P)
    b2_K = imm(aherm * K)             # Im Tr(a K)
    b2_H = imm(aherm * H)             # Im Tr(a H)
    chk("FP2a  Im Tr(a H) = 0 for a, H Hermitian (B2 sees no H block)",
        sp.simplify(b2_H) == 0,
        "Tr(aH) is real for Hermitian a, H")
    chk("FP2b  Im Tr(a P) = Im Tr(a K)  (B2 couples to Goldstone K only)",
        sp.simplify(b2_full - b2_K) == 0,
        "ch05 L256: A_mu mixes only with the anti-Hermitian part of dPhi")
    chk("FP2c  Im Tr(a K) is not identically zero (the coupling is genuine)",
        sp.simplify(b2_K) != 0,
        "the B2 vertex is a real coupling to K, not vacuous")
    K0 = {c: 0 for c in Kcrd}
    chk("FP2d  B2 = 2 ds Im Tr(a P) vanishes on the slice K = 0",
        sp.simplify(2 * ds * b2_full.subs(K0)) == 0,
        "the completely-broken slice K=0 (appH L4604-4640) kills the B2 vertex")

    # ------------------------------------------------------------------
    # FP3  the B_2^2 channel (a-elimination) for Hermitian a.
    #   Isolate the B2 source sector:  S_a = r^2 Tr(a^dag a) + 2 ds Im Tr(a K).
    #   For Hermitian a, Im Tr(aK) = -i Tr(aK) (Tr(aK) pure imaginary), so the
    #   linear term = Tr(S a) with S = -2 i ds K (Hermitian).  Completing the
    #   square (minimiser a* = -S/(2 r^2)) gives the ds^2 residual; it must be
    #   -(ds^2/r^2) Tr(K^dag K)  (K block ONLY, not the full P).
    # ------------------------------------------------------------------
    S = -2 * sp.I * ds * K
    chk("FP3a  B2 source S = -2 i ds K is Hermitian (pairs with Hermitian a)",
        is_herm(S),
        "the source paired with a Hermitian a is itself Hermitian")
    a_star = -S / (2 * r ** 2)
    resid_b2 = sp.expand(r ** 2 * fsq(a_star) + trM(S * a_star))
    target = -(ds ** 2 / r ** 2) * fsq(K)
    chk("FP3b  B2^2 residual = -(ds^2/r^2) Tr(K^dag K)  (K block only)",
        sp.simplify(resid_b2 - target) == 0,
        "the a-elimination of the Hermitian-a B2 vertex yields the K-block "
        "endomorphism -(ds^2/r^2) 1, NOT the full -(ds^2/r^2) Tr(P^dag P)")
    # contrast: complexified a (general complex), source J2 = i ds P^dag.
    # Parameterise the complexified P by its Hermitian + anti-Hermitian parts
    # (2n^2 real coords = n^2 H + n^2 K), so the K=0 slice is a subs.
    Hc, Hcc = herm(n, "Hc")
    Kc, Kcc = antiherm(n, "Kc")
    Pc = Hc + Kc
    J2 = sp.I * ds * Pc.conjugate().T
    resid_c = sp.expand(-(trM(J2.conjugate().T * J2)) / r ** 2)
    target_c = -(ds ** 2 / r ** 2) * fsq(Pc)
    chk("FP3c  complexified a: B2^2 residual = -(ds^2/r^2) Tr(P^dag P) (full P)",
        sp.simplify(resid_c - target_c) == 0,
        "item-228 C-r reading (a = X+iY general complex): the channel is the "
        "full-P endomorphism")

    # ------------------------------------------------------------------
    # FP4  the gauge-fixed (d sigma)^2 content of the B2 channel.
    # ------------------------------------------------------------------
    gf_herm = sp.simplify(resid_b2.subs(K0))
    chk("FP4a  Hermitian a: gauge-fixed B2^2 (d sigma)^2 content = 0 on K=0",
        gf_herm == 0,
        "COMPLETE cancellation: the B2 channel is tied to the Goldstone K block, "
        "which is pure gauge orbit for U(n) (appH L4604-4640) and removed by K=0")
    gf_cplx = sp.simplify(resid_c.subs({c: 0 for c in Kcc}))
    half = -(ds ** 2 / r ** 2) * fsq(Hc)
    chk("FP4b  complexified a: slice K=0 keeps -(ds^2/r^2) Tr(H^2) (one half)",
        sp.simplify(gf_cplx - half) == 0,
        "the K (Goldstone) half of -(ds^2/r^2)Tr(P^dag P) is gauge; the "
        "Hermitian half survives -> delta-W_gf = (1/2) delta-W_slice")
    cross = sp.expand(fsq(Pc) - fsq(Hc) - fsq(Kc))
    chk("FP4c  Tr(P^dag P) = Tr(H^2) + Tr(K^dag K), no H-K cross term",
        sp.simplify(cross) == 0,
        "appH L4580-4582 split; the B2^2 channel splits into Hermitian + "
        "Goldstone halves with no mixing")

    # ------------------------------------------------------------------
    # FP5  ghost operator at the background (honest E5) and orbit structure.
    # ------------------------------------------------------------------
    # Slice F = K (anti-Hermitian part of P).  Ghost operator at the background
    # (P=0, a=0): v_g(al) = (delta P, delta a) = (i r al, d al); F depends on P
    # only, and i r al is already anti-Hermitian, so M_gh(al) = i r al.
    Mgh = sp.I * r * al
    chk("FP5a  ghost operator M_gh = i r . 1 at background is field- and "
        "ds-independent",
        (not Mgh.has(ds)) and (not Mgh.has(H)) and (not Mgh.has(K)),
        "honest replacement for the tautological r1 E5, at background level "
        "only (review-r1 F2): M_gh = i r carries no ds and no fluctuation; "
        "the FULL gauge-fixed determinant's (d sigma)^2 content (gauge "
        "condition, Jacobian, ghost couplings to sigma) is NOT computed here "
        "and stays an unresolved input")
    # the map al -> i r al scales the Frobenius norm by r (r times the identity
    # under the Hermitian->anti-Hermitian identification), so it is invertible
    # for r != 0 and det M_gh = r^{n^2} up to a constant phase.
    chk("FP5b  ghost map scales norm: Tr(M_gh^dag M_gh) = r^2 Tr(al^dag al) "
        "(invertible for r != 0, det = r^{n^2} up to phase)",
        sp.simplify(fsq(Mgh) - r ** 2 * fsq(al)) == 0,
        "the slice is valid (M_gh invertible at r = v+sigma != 0); the ghost "
        "determinant is n^2 Vol ln r up to a constant phase")
    dlog = sp.diff(sp.log(r), sig)
    chk("FP5c  ln r carries no (d sigma) (ghost volume term is derivative-free)",
        sp.simplify(dlog - 1 / r) == 0 and not sp.diff(sp.log(r), sig).has(ds),
        "the volume terms ln r carry no (d sigma); the (d sigma)^2 content "
        "computed in this package sits in the B2 matter channel; the full FP "
        "determinant (gauge-condition Jacobian away from the vacuum, "
        "ghost-sigma couplings) is not computed (review-r1 F2)")
    chk("FP5d  orbit direction delta P = i r al is anti-Hermitian (spans K)",
        is_aherm(Mgh),
        "the gauge orbit of Phibar is the K block; for U(4) dim = 16 = all of K "
        "(appH: 16 - dim G_int = 0), so K=0 removes every orbit direction")

    # ------------------------------------------------------------------
    # F3  wording: the orbit tangent is NOT an off-shell kernel vector of S2.
    #   v_g = (P, dP, a) = (i r al, i r dal, dal),  al, dal Hermitian.
    #   Route (i), convention-free: scale the fluctuations by t and take the
    #     t^2 coefficient of Tr(W^dag W).  W(t v_g) = ds I + t i r dal - i r t
    #     dal - i (t dal)(t i r al) = ds I + r t^2 dal al (the linear terms
    #     cancel exactly on the orbit tangent), so S2(v_g) = [t^2] Tr(W^dag W).
    #   Route (ii), decomposed form:  S2 = r^2 Tr(a^dag a) + B1 + B2 +
    #     Tr(dP^dag dP)  with  B1 = -i r Tr(dP^dag a - a^dag dP)  and
    #     B2 = 2 ds Im Tr(a P)  (degree-2 extraction of Tr(W^dag W); the
    #     full identity is the r1 A0-A4 verified content, cited not re-proved).
    #     On v_g:  r^2 Tr(a^dag a) + B1(v_g) + Tr(dP^dag dP)
    #             = r^2 Tr(dal^2) - 2 r^2 Tr(dal^2) + r^2 Tr(dal^2) = 0,
    #     leaving only the cross channel B2(v_g) = 2 ds r Tr(al dal).
    #   Both routes must give the review-r1 F3 closed form 2 ds r Tr(al dal).
    # ------------------------------------------------------------------
    tv = sp.Symbol("t", real=True)   # real so conjugate(t) collapses in Poly
    W_t = (ds * sp.eye(n) + tv * sp.I * r * dal - sp.I * r * (tv * dal)
           - sp.I * (tv * dal) * (tv * sp.I * r * al))
    TrW_t = sp.expand((W_t.conjugate().T * W_t).trace())
    S2g_i = sp.expand(sp.Poly(TrW_t, tv).coeff_monomial(tv ** 2))
    Pg = sp.I * r * al
    dPg = sp.I * r * dal
    ag = dal
    B1g = sp.expand(-sp.I * r * trM(dPg.conjugate().T * ag
                                    - ag.conjugate().T * dPg))
    B2g = sp.expand(2 * ds * imm(ag * Pg))
    S2g_ii = sp.expand(r ** 2 * fsq(ag) + B1g + B2g + fsq(dPg))
    expectedF3 = 2 * ds * r * trM(al * dal)
    chk("F3a-i  t-scaling route from the definition of W: S2(v_g) = 2 ds r "
        "Tr(al dal)  ([t^2] of Tr(W(t v_g)^dag W(t v_g)))",
        sp.simplify(S2g_i - expectedF3) == 0,
        "the linear-in-t terms cancel on the orbit tangent; only the ds cross "
        "channel survives at order t^2")
    chk("F3a-ii  decomposed route (B1 = -i r Tr(dP^dag a - a^dag dP)): same "
        "closed form; the r^2 pieces cancel pairwise on the tangent",
        sp.simplify(S2g_ii - expectedF3) == 0,
        "matches the review-r1 F3 formula S2(v_g) = 2 ds r Tr(alpha d alpha)")
    # numeric spot-check at the review test point (v=2, sigma=1/3 -> r=7/3,
    # ds=2/5; alpha=diag(1..n), d alpha=I):  S2(v_g) = (28/15) Tr(alpha).
    An = sp.diag(*[sp.Integer(k + 1) for k in range(n)])
    Wt_n = (sp.Rational(2, 5) * sp.eye(n) + tv * sp.I * sp.Rational(7, 3)
            * sp.eye(n) - sp.I * sp.Rational(7, 3) * (tv * sp.eye(n))
            - sp.I * (tv * sp.eye(n))
            * (tv * sp.I * sp.Rational(7, 3) * An))
    S2_n = sp.Poly(sp.expand((Wt_n.conjugate().T * Wt_n).trace()),
                   tv).coeff_monomial(tv ** 2)
    f3num = sp.Rational(28, 15) * (n * (n + 1) // 2)
    chk("F3b  numeric at the review test point (r=7/3, ds=2/5, alpha=diag(1..n),"
        " d alpha=I): S2(v_g) = (28/15) Tr(alpha) = %s != 0" % A(f3num),
        sp.simplify(S2_n - f3num) == 0 and S2_n != 0,
        "reproduces the review-r1 F3 value (28/15) Tr(alpha beta) at its test "
        "point; the orbit tangent is not an off-shell kernel vector of S2; "
        "orbit flatness of the full action involves the nonlinear orbit curve "
        "and degree-1 terms (review-r1 F3)")

    # ------------------------------------------------------------------
    # NUM  numeric coverage at two off-default parameter points (teeth against
    #   builder/substitution bugs that an all-symbolic pass could miss):
    #   point 1 = r1 seed-229 regime (v=3/2, sigma=-1/5 -> r=13/10, ds=2/3);
    #   point 2 = review test point (v=2, sigma=1/3 -> r=7/3, ds=2/5);
    #   point 3 = r1 seed-971 regime (v=2/5 < 1, sigma=-3/10 -> r=1/10 small,
    #   ds=-1/2 < 0).  Random rational coordinates, fixed seed per n.
    # ------------------------------------------------------------------
    random.seed(2290 + n)
    allcrd = alcrd + dalcrd + Hcrd + Kcrd + ac
    numpts = [(sp.Rational(3, 2), sp.Rational(-1, 5), sp.Rational(2, 3)),
              (sp.Rational(2), sp.Rational(1, 3), sp.Rational(2, 5)),
              (sp.Rational(2, 5), sp.Rational(-3, 10), sp.Rational(-1, 2))]
    for pi, (vn, sn, dsn) in enumerate(numpts, start=1):
        sub = {v: vn, sig: sn, ds: dsn}
        sub.update({s: sp.Rational(random.randint(-9, 9), 4) for s in allcrd})
        e1 = sp.simplify((imm(aherm * P) - imm(aherm * K)).subs(sub))
        e2 = sp.simplify((resid_b2 - target).subs(sub))
        e3 = sp.simplify((S2g_i - expectedF3).subs(sub))
        e4 = sp.simplify((S2g_ii - expectedF3).subs(sub))
        oknum = all(sp.simplify(e) == 0 and not e.free_symbols
                    for e in (e1, e2, e3, e4))
        chk("NUM%d (n=%d, v=%s, sigma=%s, ds=%s)  FP2b, FP3b, F3a-i, F3a-ii "
            "hold numerically at this off-default point"
            % (pi, n, A(vn), A(sn), A(dsn)),
            oknum,
            "numeric teeth at negative ds and small r; the symbolic checks "
            "cover all parameter values, this guards the builders and the "
            "substitutions")

    # ------------------------------------------------------------------
    # CTRL block (each must FIRE)
    # ------------------------------------------------------------------
    print()
    print("-" * 74)
    print("Controls (n = %d)" % n)
    print("-" * 74)

    # CTRL-1: anti-Hermitian reality is NOT gauge-stable (the wrong reality).
    ctrl("CTRL-1  anti-Hermitian a is not preserved by the gauge law "
         "(wrong reality detected)",
         not is_aherm(dA_a),
         "if a were anti-Hermitian the gauge law would leave the space; "
         "Hermitian is the stable reality for compact U(n)")

    # CTRL-2: the B2 coupling is NOT to the Hermitian block (wrong target).
    ctrl("CTRL-2  Im Tr(a H) = 0: the B2 vertex does NOT couple to H "
         "(wrong-block control)",
         sp.simplify(b2_H) == 0,
         "a B2 vertex written against H instead of K would vanish identically; "
         "the coupling is structurally to the Goldstone block")

    # CTRL-3: the B2^2 channel with the H block instead of K is wrong.
    Sh = -2 * sp.I * ds * H
    a_star_h = -Sh / (2 * r ** 2)
    resid_h = sp.expand(r ** 2 * fsq(a_star_h) + trM(Sh * a_star_h))
    ctrl("CTRL-3  B2^2 residual with H instead of K != -(ds^2/r^2)Tr(K^dag K)",
         sp.simplify(resid_h - target) != 0,
         "the channel endomorphism sits on K, not H; swapping the block gives a "
         "different object")

    # CTRL-4: the r1 survival claim delta-W_gf = delta-W_slice is FALSE for the
    # Hermitian slice (0 != full).  This is the refuted mechanism (F1).
    fullP = -(ds ** 2 / r ** 2) * fsq(P)
    ctrl("CTRL-4  delta-W survival claim (gf = slice full-P) is false: "
         "0 != -(ds^2/r^2)Tr(P^dag P)",
         sp.simplify(gf_herm - fullP) != 0,
         "review-r1 F1: the projected Schur residual is not orbit-invariant; "
         "the gauge-fixed B2 content is 0 (Hermitian) or one half (complex), "
         "never the full slice value")

    # CTRL-5: the K-only channel is NOT the full 2n^2 trace (overcount control).
    ctrl("CTRL-5  Tr(K^dag K) != Tr(P^dag P): the channel is Goldstone-only, "
         "counting it as the full 32 overcounts",
         sp.simplify(fsq(K) - fsq(P)) != 0,
         "the B2^2 endomorphism lives on n^2 (K) real components, not 2n^2; "
         "the slice/complex readings differ by exactly the Goldstone half")

    # CTRL-6: the WRONG B1 form -i r Tr(dP^dag a + dP a) (the bug in the first
    # r2 draft of the F3 block) gives a different S2(v_g): the r^2 pieces do
    # not cancel on the tangent.  Formula control with teeth for F3a.
    B1_wrong = sp.expand(-sp.I * r * trM(dPg.conjugate().T * ag + dPg * ag))
    S2_wrong = sp.expand(r ** 2 * fsq(ag) + B1_wrong + B2g + fsq(dPg))
    ctrl("CTRL-6  wrong B1 form -i r Tr(dP^dag a + dP a): S2(v_g) != 2 ds r "
         "Tr(al dal) (misses the -2 r^2 cancellation on the tangent)",
         sp.expand(S2_wrong - expectedF3) != 0,
         "the '+' variant leaves spurious 2 r^2 fsq(dal) terms; only "
         "B1 = -i r Tr(dP^dag a - a^dag dP) reproduces the review-r1 F3 "
         "closed form")

print()
print("=" * 74)
import sys
print("SUMMARY  pass=%d  fail=%d  controls_fired=%d" % (PASS, FAIL, CTRL))
print("=" * 74)
sys.exit(1 if FAIL else 0)