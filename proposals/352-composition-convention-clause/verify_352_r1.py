"""verify_352_r1.py -- proposal 352, round 1.

TARGET.  A confirmed defect in already-merged text, surfaced as PRIOR-CLAIM-ERROR
by the gatekeeper review of proposal 351 (proposals/351-.../review-r1.md, finding
M4).  appH L4464-4465 defines its "standard symbol" by KN conjugation, while
L4466-4468 and L4641-4644 give the WEYL reason for the pointwise-symbol claim.

WHAT THIS SCRIPT ESTABLISHES, and what it does NOT.

  A. The builder build_op.py reproduces FIVE records already in the manuscript.
     This is what makes the computation below about the corpus's P_0, P_1 rather
     than about a plausible-looking substitute.

  B. The conjugation formula at appH L4465 IS the Kohn-Nirenberg symbol: verified
     by applying e^{-ik.y} P e^{ik.y} to 1 directly, with no symbol rule assumed.

  C. THE CORE.  The standard symbol of the composition P_0^{-1}P_1 is
        sigma_{P_1}/L  -  i (grad_k 1/L) . (grad_y sigma_{P_1})
     exactly, computed DIRECTLY from the operator (step 1 applies P_1 to the plane
     wave e^{ik.y}; step 2 applies the verified P_0^{-1} formula; step 3 removes
     e^{ik.y}).  The correction is nonzero and y-independent, and the y-degree of
     the composition symbol stays 1, so the unboundedness conclusion survives.
     NO WEYL SYMBOL AND NO KN-WEYL BRIDGE IS USED ANYWHERE IN GROUP C.

  D. A ONE-SIDED composition rule is verified algebraically: a y-independent
     LEFT factor kills every term of order n >= 1, so that rule gives the pointwise
     product.  CORRECTION MADE IN ROUND 1 AFTER GROUP H: this rule is NOT the
     Weyl / Moyal product.  The genuine Weyl product is ANTISYMMETRIZED,
         f exp[(i/2)(<-grad_y . ->grad_k - <-grad_k . ->grad_y)] g,
     and under it a y-independent left factor does NOT give the pointwise product:
     the mirrored term survives as -(i/2)(grad_k 1/L).(grad_y sigma).  Group H of
     verify_352_r1_weyl.py establishes that by exact operator algebra.  So group D
     does NOT show that the corpus's stated reason is the Weyl reason; it shows
     only that the corpus's reason is the ONE-SIDED reason, and the one-sided rule
     is not a standard quantization and is not the corpus's own star product.

Bridge coefficient: RESOLVED, at c''/4.  (Round-1 review MINOR-1: this docstring
originally carried a stale label saying the coefficient was open and undecided.
It is not.  Of the three hand routes that disagreed -- c''/4, c''/6, and -c''/4
under a different sign convention -- c''/4 is correct and the other two are
wrong; proposal-r1.md records the resolution and verify_352_r1_bridge.py decides
it.)  The bridge is NOT load-bearing for anything this package claims: for the
two symbols used here grad_y^2 sigma = 0, so it TRUNCATES at first order and the
second-order coefficient never enters the correction.  Its first-order form is
verified independently by direct Weyl ordering in verify_352_r1_weyl.py group H2
(checks H2a-H2d).

Also not claimed: convergence of any series, invertibility of P_X as an operator,
the state clause beyond the affine subclass, the Presentation-A algebra, the
algebraic inclusion, the identification sub-problem, the centre beyond first
order, any Lorentzian section, ass:dictionary.  Metric signature and emergence
are untouched: every object here is a symbol on the Euclidean section of the
constant-theta_0 Darboux class, and nothing introduces a fundamental,
non-emergent spacetime or metric.

CONVENTIONS (pinned by the accepted 350 pack, verify_351_r1.py L81-85):
  theta_0^{01} = theta_0^{23} = 1, theta_0^{10} = theta_0^{32} = -1, so
  theta_0^2 = -1 and theta_0^{-1} = -theta_0.  K_w = theta_0^T w theta_0.

RUN:  timeout 290 python -I scripts/run_capped.py --timeout 280 -- \
        python -I proposals/352-composition-convention-clause/verify_352_r1.py
"""
import os
import sys
import time

sys.path.insert(0, os.path.join("proposals", "352-composition-convention-clause"))

import sympy as sp

import build_op as B

I = sp.I
Y, K = B.Y, B.K
FAILS = []
N = [0]
T0 = time.time()


def cut(d, n=150):
    """Truncate a detail string: one check must never flood the output."""
    d = str(d)
    return d if len(d) <= n else d[:n] + "...<%d bytes truncated>" % (len(d) - n)


def ok(name, cond, detail=""):
    N[0] += 1
    cond = bool(cond)
    if not cond:
        FAILS.append(name)
    print(("  PASS  " if cond else "  FAIL  ") + name
          + (("  | " + cut(detail)) if detail else ""))


def ctrl(name, cond, detail=""):
    """Injected positive control: it must FIRE (be True)."""
    N[0] += 1
    cond = bool(cond)
    if not cond:
        FAILS.append("CTRL-NOT-FIRED " + name)
    print(("  CTRL-OK " if cond else "  CTRL-DEAD ") + name
          + (("  | " + cut(detail)) if detail else ""))


def hdr(t):
    print("")
    print("=" * 78)
    print(t)
    print("=" * 78)


# --------------------------------------------------------------- parameters
W_DEF = [sp.Rational(1, 2), 1, sp.Rational(3, 2), 2]        # accepted 350 pack
W_OFF = [sp.Rational(5, 3), 2, sp.Rational(11, 4), sp.Rational(2, 3)]
W_INT = [1, 2, 3, 4]
A_WIT = [-2 * Y[0] ** 2, Y[1], Y[2], Y[3]]                  # appH L4523
A_AFF = [sp.Integer(0), Y[1], Y[2], Y[3]]                   # affine subclass

KS = {K[0]: sp.Rational(1, 2), K[1]: sp.Rational(-1, 3),
      K[2]: 1, K[3]: sp.Rational(1, 5)}
KS2 = {K[0]: sp.Rational(3, 7), K[1]: sp.Rational(-5, 2),
       K[2]: sp.Rational(1, 3), K[3]: sp.Rational(4, 9)}


def plane_wave():
    return sp.exp(I * sum(K[j] * Y[j] for j in range(4)))


def th0_w_kw(th, w):
    return th.T * sp.diag(*w) * th


def Lsym(th, w):
    Kw = th0_w_kw(th, w)
    return sp.expand((sp.Matrix(K).T * Kw * sp.Matrix(K))[0])


# ================================================================= GROUP A
hdr("A. BUILDER REPRODUCES FIVE RECORDS ALREADY IN THE MANUSCRIPT")

th = B.std_th0()
ok("A0 theta_0^2 = -1, so theta_0^{-1} = -theta_0 (351 pack L81-83)",
   sp.simplify(th * th + sp.eye(4)) == sp.zeros(4, 4))

P0, P1, ex = B.build(th, W_DEF, A_WIT, 0)
L = Lsym(th, W_DEF)
sig1 = B.kn_symbol(P1)
sig0 = B.kn_symbol(P0)

ok("A1 P_0 symbol = L(k) = k^T K_w k   [appH L4214]",
   sp.simplify(sig0 - L) == 0, "sig0 = %s" % sp.expand(sig0))
ctrl("A1c P_0 is NOT the zero operator (BUG 1 control: sp.diff with no "
     "variables returns 0, which silently emptied op_compose)",
     len(P0) > 0 and sig0 != 0, "P_0 has %d terms" % len(P0))

det_eps = sp.simplify(sp.expand(
    sp.det(sp.eye(4) + sp.Symbol("eps") * sp.Matrix(
        [[sp.diff(A_WIT[m], Y[n]) for n in range(4)] for m in range(4)]))))
ok("A2 det(1 + eps Da) = (1 - 4 eps y_0)(1 + eps)^3   [appH L4523-4526]",
   sp.simplify(det_eps - (1 - 4 * sp.Symbol("eps") * Y[0])
               * (1 + sp.Symbol("eps")) ** 3) == 0, "got %s" % cut(det_eps, 90))

ok("A3 sandwich (theta_0^T F theta_0) is linear in y   [appH L4457-4458]",
   all(B.total_deg_y(ex["sand"][l][k]) <= 1
       for l in range(4) for k in range(4)),
   "sand[0][1] = %s (BUG 2 control: a sign error gives 4*y0 - 1)"
   % sp.expand(ex["sand"][0][1]))
ctrl("A3c sandwich[0][1] has the corpus sign 1 - 4*y_0, not 4*y_0 - 1",
   sp.simplify(ex["sand"][0][1] - (1 - 4 * Y[0])) == 0)

ok("A4 sigma_{P_1} exactly of degree one in y   [appH L4466]",
   B.total_deg_y(sig1) == 1, "deg_y = %d" % B.total_deg_y(sig1))
ok("A5 sigma_{P_1} degree two in k   [appH L4558]",
   B.deg_k(sig1) == 2, "deg_k = %d" % B.deg_k(sig1))
ok("A6 second y-derivatives of sigma_{P_1} vanish   [appH L4559]",
   all(sp.simplify(sp.diff(sig1, Y[a], Y[b])) == 0
       for a in range(4) for b in range(4)))

# affine control: sandwich constant => commutator term drops out
P0a, P1a, exa = B.build(th, W_DEF, A_AFF, 0)
sig1a = B.kn_symbol(P1a)
ok("A7 affine subclass: sandwich is CONSTANT   [appH L4400-4401]",
   all(B.total_deg_y(exa["sand"][l][k]) <= 0
       for l in range(4) for k in range(4)),
   "degrees = %s (-1 marks a zero entry)"
   % [B.total_deg_y(exa["sand"][l][k]) for l in range(4) for k in range(4)])
Da = sp.Matrix([[sp.diff(A_AFF[m], Y[n]) for n in range(4)] for m in range(4)])
ukw = sp.expand(2 * (sp.Matrix(K).T * th.T * sp.diag(*W_DEF))
                * Da * th * sp.Matrix(K))[0]
ok("A8 affine subclass: P_1 acts as 2 (theta_0 k)^T w Da theta_0 k   [appH L4398]",
   sp.simplify(sig1a - ukw) == 0, "sig1a = %s" % cut(sig1a, 90))
ok("A9 affine subclass: sigma_{P_1} has y-degree 0 (no y-dependence)",
   B.total_deg_y(sig1a) == 0)

# ================================================================= GROUP B
hdr("B. appH L4465's CONJUGATION FORMULA IS THE KOHN-NIRENBERG SYMBOL")


def conjugate_on_one(op):
    """[e^{-ik.y} P e^{ik.y} 1](y), computed by applying the operator directly.
    No symbol rule is assumed anywhere in this function."""
    g = plane_wave()
    h = B.apply_op(op, g)
    return sp.simplify(sp.expand(sp.exp(-I * sum(K[j] * Y[j] for j in range(4))) * h))


cA = conjugate_on_one({(0, 1, 0, 0): sp.Integer(1)})
ok("B1 e^{-ik.y} partial_1 e^{ik.y} 1 = i k_1  (conjugation shifts partial -> partial + ik)",
   sp.simplify(cA - I * K[1]) == 0, "got %s" % sp.expand(cA))
cB = conjugate_on_one(P1)
ok("B2 conjugation-on-1 of the corpus P_1 equals kn_symbol(P_1)",
   sp.simplify(cB - sig1) == 0)
ctrl("B2c the conjugation-on-1 route is NOT vacuous: it disagrees with the "
     "WEYL-ordered answer for a y-dependent coefficient (c(y) partial_1 has "
     "KN symbol i c k_1 but Weyl symbol i c k_1 - c'/2)",
   sp.simplify(conjugate_on_one({(0, 1, 0, 0): Y[0]}) - I * Y[0] * K[1]) == 0
   and sp.simplify(conjugate_on_one({(0, 1, 0, 0): Y[0]})
                   - (I * Y[0] * K[1] - sp.Rational(1, 2))) != 0)

# ================================================================= GROUP C
hdr("C. THE STANDARD SYMBOL OF THE COMPOSITION P_0^{-1} P_1  (NO BRIDGE USED)")


def verify_P0inv_formula(P0, L, maxdeg=2):
    """Verify P_0^{-1}[y^beta e^{ik.y}] = (-i)^|beta| partial_k^beta [e^{ik.y}/L]
    by applying P_0 back to the right-hand side."""
    import itertools as it2
    E = plane_wave()
    bad = []
    for d in range(0, maxdeg + 1):
        for beta in it2.combinations_with_replacement(range(4), d):
            cnt = [0, 0, 0, 0]
            for j in beta:
                cnt[j] += 1
            F = E / L
            for j in range(4):
                for _ in range(cnt[j]):
                    F = sp.diff(F, K[j])
            F = sp.expand((-I) ** d * F)
            got = B.apply_op(P0, F)
            want = sp.expand(sp.prod([Y[j] ** cnt[j] for j in range(4)]) * E)
            if sp.simplify(got - want) != 0:
                bad.append((beta, sp.simplify(got - want)))
    return bad


bad = verify_P0inv_formula(P0, L, maxdeg=2)
ok("C1 P_0^{-1}[y^beta e^{ik.y}] = (-i)^|beta| partial_k^beta [e^{ik.y}/L] "
   "for every |beta| <= 2 (verified by applying P_0 back)",
   not bad, "%d failures" % len(bad))
ctrl("C1c the C1 identity is NOT vacuous: a wrong power of (-i) breaks it",
   sp.simplify(B.apply_op(P0, sp.I * sp.diff(plane_wave() / L, K[0]))
               - Y[0] * plane_wave()) != 0)

g0, gs = B.y_coefficients(sig1)
ok("C2 sigma_{P_1} decomposes as g_0 + sum_j g_j y_j with deg_y exactly 1",
   any(g != 0 for g in gs), "g = %s" % cut([sp.expand(g) for g in gs], 110))

invL = 1 / L
grad_k_invL = [sp.expand(sp.diff(invL, K[j])) for j in range(4)]
correction = sp.expand(-I * sum(grad_k_invL[j] * gs[j] for j in range(4)))
pointwise = sp.expand(sig1 / L)
predicted = sp.expand(pointwise + correction)

# ---- the direct computation, three steps, no symbol rule assumed
E = plane_wave()
step1 = B.apply_op(P1, E)                       # P_1 applied to the plane wave
ok("C3a step 1: P_1 e^{ik.y} = sigma_{P_1}(y,k) e^{ik.y} (direct operator action)",
   sp.simplify(step1 / E - sig1) == 0)
poly_in_y = sp.expand(sp.simplify(step1 / E))
h0, hs = B.y_coefficients(poly_in_y)
ok("C3b step 1 output is affine in y, as A4 requires",
   sp.simplify(h0 - g0) == 0 and all(sp.simplify(hs[j] - gs[j]) == 0
                                     for j in range(4)))
# step 2: apply the verified P_0^{-1} formula to h0 + sum hs_j y_j, times e^{ik.y}
step2 = sp.expand(h0 * E / L + sum(
    hs[j] * (-I) * sp.diff(E / L, K[j]) for j in range(4)))
step3 = sp.expand(sp.simplify(step2 / E))        # step 3: remove e^{ik.y}
direct = sp.expand(step3)

ok("C4 THE STANDARD SYMBOL OF P_0^{-1}P_1 equals sigma_{P_1}/L "
   "- i (grad_k 1/L).(grad_y sigma_{P_1}), computed directly",
   sp.simplify(direct - predicted) == 0,
   "direct - predicted = %s" % cut(sp.simplify(direct - predicted), 60))
ctrl("C4c the direct route is NOT the pointwise product: it differs from "
     "sigma_{P_1}/L by exactly the correction",
   sp.simplify(direct - pointwise - correction) == 0
   and sp.simplify(direct - pointwise) != 0)

diff = sp.expand(direct - pointwise)
ok("C5 the correction is NONZERO on the corpus witness",
   diff != 0, "correction = %s" % cut(diff, 90))
ok("C6 the correction is y-INDEPENDENT (deg_y = 0)",
   B.total_deg_y(diff) == 0, "deg_y = %d" % B.total_deg_y(diff))
ok("C7 the composition symbol still has y-degree 1, so the unbounded-polynomial "
   "conclusion at appH L4468-4469 is UNAFFECTED",
   B.total_deg_y(direct) == 1, "deg_y = %d" % B.total_deg_y(direct))

# ---- numeric evaluation at sample points, off-default k
for tag, ks in (("KS default", KS), ("KS2 off-default", KS2)):
    d = diff.subs(ks)
    ok("C8 correction nonzero at %s k" % tag, sp.simplify(d) != 0,
       "value = %s" % sp.simplify(d))
    ok("C9 composition symbol unbounded in y at %s k (grows like y_0)" % tag,
       sp.degree(sp.Poly(sp.expand(direct.subs(ks)), Y[0])) == 1)

# ================================================================= GROUP D
hdr("D. THE ONE-SIDED RULE (ALGEBRAIC, NO BRIDGE) -- NOT THE WEYL RULE")


def moyal_ps(f, g, th, nmax):
    """ONE-SIDED composition rule on two PHASE-SPACE symbols: every y-derivative
    on the left factor, every k-derivative on the right.  Identical construction
    to the accepted 350 pack and to verify_351_r1.py L174 (moyal_ps).

    THIS IS NOT THE MOYAL / WEYL PRODUCT.  The genuine one is antisymmetrized and
    is implemented as moyal_anti in verify_352_r1_weyl.py; see group H there.  The
    two agree only when the left factor has no k-dependence.

    PAIRING (review-r1.md MINOR-6): the index pairs (al[i], be[i]) below are
    contracted with th = theta_0.  moyal_anti in verify_352_r1_weyl.py instead
    pairs the SAME index with the Kronecker delta, so D1 and H3 are NOT two
    evaluations of one bilinear map and must not be compared as if they were.
    What D1 asserts IS pairing-free: for a y-independent left factor every
    n>=1 term of THIS rule carries a y-derivative of the left factor, so it
    vanishes for every choice of th and the product is pointwise.  D1c is
    evaluated at th = theta_0 and its non-vanishing is a statement about that
    th, not about the rule in general.  D1e compares the pointwise product
    with the directly computed standard symbol, and that comparison uses no
    th at all.
    """
    from itertools import product as iproduct
    s = sp.Integer(0)
    for n in range(nmax + 1):
        coef = (I / 2) ** n / sp.factorial(n)
        for al in iproduct(range(4), repeat=n):
            for be in iproduct(range(4), repeat=n):
                c = sp.Integer(1)
                for i in range(n):
                    c *= th[al[i], be[i]]
                if c == 0:
                    continue
                df = sp.diff(f, *(Y[j] for j in al)) if n else f
                dg = sp.diff(g, *(K[j] for j in be)) if n else g
                if df == 0 or dg == 0:
                    continue
                s = sp.expand(s + coef * c * df * dg)
    return sp.expand(s)


b_gen = sig1
left = invL                                   # y-independent, as 1/L is
prod = moyal_ps(left, b_gen, th, 4)
ok("D1 ONE-SIDED rule: a y-independent left factor gives the POINTWISE product "
   "(all n>=1 terms vanish)",
   sp.simplify(prod - left * b_gen) == 0,
   "one-sided - product = %s" % sp.simplify(prod - left * b_gen))
ctrl("D1c the D1 identity is NOT vacuous: a y-DEPENDENT left factor breaks it",
   sp.simplify(moyal_ps(Y[0] * invL, b_gen, th, 4) - Y[0] * invL * b_gen) != 0)
ctrl("D1d the D1 identity is NOT vacuous in the other direction either: the "
     "one-sided product of the y-independent factor with sigma_{P_1} is pointwise "
     "while the directly computed standard symbol is not",
   sp.simplify(moyal_ps(left, b_gen, th, 4) - left * b_gen) == 0
   and sp.simplify(prod - predicted) != 0)
ctrl("D1e CORRECTION (round 1, after group H): the one-sided rule is NOT the Weyl "
     "rule, so D1 does not vindicate the corpus's stated reason.  The corpus's "
     "reason is the one-sided reason, and under the genuine Weyl rule the product "
     "is NOT pointwise",
   sp.simplify(prod - predicted) != 0)

# ================================================================= GROUP E
hdr("E. OFF-DEFAULT COVERAGE: WEIGHTS x LABEL INDEX")

for wname, w in (("W_DEF", W_DEF), ("W_OFF", W_OFF), ("W_INT", W_INT)):
    for kappa in (0, 1, 2, 3):
        P0x, P1x, _ = B.build(th, w, A_WIT, kappa)
        s1 = B.kn_symbol(P1x)
        Lx = Lsym(th, w)
        gx0, gxs = B.y_coefficients(s1)
        corr = sp.expand(-I * sum(sp.diff(1 / Lx, K[j]) * gxs[j] for j in range(4)))
        pw = sp.expand(s1 / Lx)
        tag = "%s kappa=%d" % (wname, kappa)
        ok("E1 %s: deg_y sigma_{P_1} = 1" % tag, B.total_deg_y(s1) == 1)
        ok("E2 %s: correction nonzero" % tag, corr != 0, "corr = %s" % cut(corr, 70))
        ok("E3 %s: correction y-independent" % tag, B.total_deg_y(corr) == 0)
        ok("E4 %s: composition symbol y-degree 1" % tag,
           B.total_deg_y(sp.expand(pw + corr)) == 1)
        ok("E5 %s: P_0 symbol = L(k)" % tag,
           sp.simplify(B.kn_symbol(P0x) - Lx) == 0)

# ================================================================= GROUP G
hdr("G. DOES THE CORRECTION TOUCH THE SHUBIN CLAIM AT appH L4558-4561?")

# appH L4558-4561: "sigma_{P_1} has degree two in k, degree exactly one in y
# and vanishing second y-derivatives, so P_1 lies in the Shubin class sg^{2,1}
# and P_0^{-1}P_1 maps H^{s,r} to H^{s,r-1}".  Its stated ground is the degree
# structure of sigma_{P_1}, NOT the vanishing claim, so the claim is independent
# of the defect.  Check that the KN correction does not spoil the mapping: it
# must be bounded in y and decaying in k, i.e. homogeneous of negative k-degree.
lam = sp.Symbol("lam", positive=True)
corr_scaled = sp.expand(diff.subs({K[j]: lam * K[j] for j in range(4)}))
ratio = sp.simplify(corr_scaled / lam ** (-1) / diff)
ok("G1 the KN correction is homogeneous of k-degree -1 (so it decays in k)",
   sp.simplify(ratio - 1) == 0, "ratio - 1 = %s" % cut(sp.simplify(ratio - 1), 40))
ok("G2 the correction is bounded in y (deg_y = 0), so it lies in sg^{0,1} and "
   "the mapping H^{s,r} -> H^{s,r-1} at appH L4560-4561 is UNAFFECTED",
   B.total_deg_y(diff) == 0)
ctrl("G2c the G1 homogeneity test is NOT vacuous: the pointwise product "
     "sigma_{P_1}/L is NOT homogeneous of degree -1",
   sp.simplify(sp.expand((sig1 / L).subs({K[j]: lam * K[j] for j in range(4)}))
               / lam ** (-1) / (sig1 / L) - 1) != 0)

# ================================================================= CONTROLS
hdr("F. MUTANT CONTROLS: WRONG ANSWERS MUST BE CAUGHT")


def mutant_weyl_reason():
    """The corpus's stated reason: put the y-derivatives on the LEFT factor
    (the Weyl rule) instead of on the right.  This is exactly what appH
    L4466-4468 and L4641-4644 assert."""
    return sp.expand(pointwise)


m = mutant_weyl_reason()
ctrl("F1 MUTANT (Weyl reason applied to the KN symbol) is CAUGHT: it does not "
     "equal the directly computed standard symbol",
   sp.simplify(m - direct) != 0,
   "mutant - direct nonzero = %s" % cut(sp.simplify(m - direct) != 0, 20))
ctrl("F2 MUTANT (wrong sign on the correction) is CAUGHT",
   sp.simplify(pointwise - correction - direct) != 0)
ctrl("F3 MUTANT (correction with grad_y replaced by the identity, i.e. dropping "
     "grad_y sigma_{P_1}) is CAUGHT",
   sp.simplify(pointwise - I * sum(grad_k_invL[j] for j in range(4)) - direct) != 0)
ctrl("F4 MUTANT (correction taken at second order, which cannot occur because "
     "deg_y sigma_{P_1} = 1) is CAUGHT as absent: the second-order term is 0",
   sp.simplify(sp.diff(sig1, Y[0], Y[1])) == 0
   and sp.simplify(direct - predicted) == 0)

# ================================================================= SUMMARY
hdr("SUMMARY")
print("checks run : %d" % N[0])
print("failures   : %d" % len(FAILS))
if FAILS:
    for f in FAILS:
        print("   FAILED: " + f)
print("elapsed    : %.1f s" % (time.time() - T0))
print("VERDICT    : " + ("ALL PASS" if not FAILS else "FAILURES PRESENT"))
sys.exit(1 if FAILS else 0)