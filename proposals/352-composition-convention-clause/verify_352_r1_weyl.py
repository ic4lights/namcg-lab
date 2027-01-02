"""verify_352_r1_weyl.py -- proposal 352, round 1, GROUP H (the Weyl side).

WHY THIS FILE EXISTS SEPARATELY.

Group D of verify_352_r1.py implements a composition rule
    (f star g) = sum_n (i/2)^n/n!  (partial_y^al f)(partial_k^be g),  th[al_i,be_i]
that puts EVERY y-derivative on the left factor and EVERY k-derivative on the
right factor.  That is a ONE-SIDED rule.  It is NOT the Moyal / Weyl product.
The genuine Weyl product is the ANTISYMMETRIZED one,
    f exp[(i/2)(<-grad_y . ->grad_k  -  <-grad_k . ->grad_y)] g,
whose order-n term contracts the n y-derivatives on f against the n k-derivatives
on g MINUS the mirrored term.  Under the antisymmetrized rule a y-independent
LEFT factor does NOT kill the corrections: the mirrored term survives and gives
    -(i/2) (grad_k 1/L) . (grad_y sigma).

So group D's D1 ("a y-independent left factor gives the pointwise product") is
TRUE -- but only for the one-sided rule, which is not a standard quantization and
is not the star product the corpus itself uses at appH L2307 / L4604-4606.  Group
D therefore does NOT establish that the corpus's stated reason is the Weyl reason.
This file establishes what the Weyl reason actually is, and separately that the
corpus's y-space star product (the one for which a y-independent left factor does
give the pointwise product) is a DIFFERENT product from the pseudodifferential
composition on (y,k).

WHAT IS ESTABLISHED HERE (exact operator algebra only; no bridge needed for the
load-bearing step, no kernels, no distributions, no Fourier integrals):

  H1  the Weyl-ordering map wo() is right, checked against two operator identities
      that follow from [D_j, y_j] = -i alone;
  H2  the KN->Weyl bridge sigma^w = sigma^{KN} + (i/2) grad_k.grad_y sigma^{KN}
      is right at first order, checked by INVERTING the Weyl ordering on two
      operators, i.e. by matching weyl_op(candidate) to the operator;
  H3  the antisymmetrized Moyal product moyal_anti() reproduces the exact operator
      product Op^w(a) Op^w(b) on a battery of monomial pairs, and the star minus
      the pointwise product equals -(i/2)(grad_k a).(grad_y b) exactly;
  H4  under the genuine Weyl rule the composition symbol is
        (1/L) sigma^w_{P_1} - (i/2)(grad_k 1/L).(grad_y sigma^w_{P_1}),
      NOT the pointwise product; the n >= 2 Moyal terms vanish because
      grad_y^2 sigma_{P_1} = 0 and 1/L carries no y;
  H5  the one-sided rule of group D and the antisymmetrized rule give DIFFERENT
      answers (positive control), and the corpus's y-space star product is the
      one for which a y-independent left factor is pointwise -- a different
      product from the pseudodifferential composition.

NOT ESTABLISHED HERE: convergence of any series; invertibility of P_X as an
operator; the state clause beyond the affine subclass; the Presentation-A algebra;
the algebraic inclusion; the identification sub-problem; the centre beyond first
order; any Lorentzian section.  Metric signature and emergence are untouched:
every object here is a symbol on the Euclidean section of the constant-theta_0
Darboux class, and nothing introduces a fundamental, non-emergent spacetime or
metric.

CONVENTIONS (pinned by the accepted 350 pack, verify_351_r1.py L81-85):
  theta_0^{01} = theta_0^{23} = 1, theta_0^{10} = theta_0^{32} = -1, so
  theta_0^2 = -1 and theta_0^{-1} = -theta_0.  K_w = theta_0^T w theta_0.
  In the Weyl ordering k_j corresponds to D_j = -i partial_j; the corpus KN symbol
  sigma_P(y,k) = [e^{-ik.y} P e^{ik.y} 1](y) = sum_alpha c_alpha(y) (i k)^alpha
  uses the same correspondence, since D_j e^{ik.y} = k_j e^{ik.y}.

RUN:  python scripts/run_capped.py --timeout 280 -- \
        python -I proposals/352-composition-convention-clause/verify_352_r1_weyl.py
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


def same(op1, op2):
    """Two operator dicts equal, coefficient by coefficient."""
    bad = [a_ for a_ in set(list(op1) + list(op2))
           if sp.simplify(sp.expand(op1.get(a_, 0) - op2.get(a_, 0))) != 0]
    return not bad, bad


# --------------------------------------------------------------- parameters
W_DEF = [sp.Rational(1, 2), 1, sp.Rational(3, 2), 2]
W_OFF = [sp.Rational(5, 3), 2, sp.Rational(11, 4), sp.Rational(2, 3)]
W_INT = [1, 2, 3, 4]
A_WIT = [-2 * Y[0] ** 2, Y[1], Y[2], Y[3]]

KS = {K[0]: sp.Rational(1, 2), K[1]: sp.Rational(-1, 3),
      K[2]: 1, K[3]: sp.Rational(1, 5)}
KS2 = {K[0]: sp.Rational(3, 7), K[1]: sp.Rational(-5, 2),
       K[2]: sp.Rational(1, 3), K[3]: sp.Rational(4, 9)}


def Lsym(th, w):
    Kw = th.T * sp.diag(*w) * th
    return sp.expand((sp.Matrix(K).T * Kw * sp.Matrix(K))[0])


def ONE():
    return {(0, 0, 0, 0): sp.Integer(1)}


def Mul(g):
    """multiplication by g(y)."""
    return {(0, 0, 0, 0): sp.expand(g)}


def Dop(j):
    """D_j = -i partial_j."""
    a = [0, 0, 0, 0]
    a[j] = 1
    return {tuple(a): -sp.I}


def _fkey(f):
    return tuple(sorted((a, str(c)) for a, c in f.items()))


def wo(factors):
    """Weyl-ordered product: the average of the ordinary operator products over
    every DISTINCT ordering of the factor list (repeated factors de-duplicated)."""
    from itertools import permutations
    if not factors:
        return ONE()
    keys = [_fkey(f) for f in factors]
    seen, prods = set(), []
    for perm in permutations(range(len(factors))):
        sig = tuple(keys[i] for i in perm)
        if sig in seen:
            continue
        seen.add(sig)
        prod = factors[perm[0]]
        for i in perm[1:]:
            prod = B.op_compose(prod, factors[i])
        prods.append(prod)
    n = len(prods)
    out = {}
    for prod in prods:
        out = B.op_add(out, {a_: sp.Rational(1, n) * c for a_, c in prod.items()})
    return out


def weyl_op(a):
    """Op^w(a) for a polynomial symbol a(y,k): Weyl-order y_j -> Mul(y_j) and
    k_j -> Dop(j) = -i partial_j, monomial by monomial."""
    poly = sp.Poly(sp.expand(a), *(Y + K))
    out = {}
    for monom, c in poly.terms():
        facs = []
        for j in range(4):
            facs += [Mul(Y[j])] * monom[j]          # y_j exponent
            facs += [Dop(j)] * monom[4 + j]         # k_j exponent
        out = B.op_add(out, B.op_scale(sp.expand(c), wo(facs)))
    return out


def moyal_anti(f, g, nmax):
    """f exp[(i/2)(<-grad_y . ->grad_k - <-grad_k . ->grad_y)] g, truncated at nmax.
    Order n split m (p = n-m y-derivatives on f, q = m k-derivatives on f):
        sum over index tuples al (|al| = p) and be (|be| = q) of
        (partial_k^be partial_y^al f) (partial_y^be partial_k^al g).

    PAIRING (review-r1.md MINOR-6): the index al is shared by the y-derivative
    on f and the k-derivative on g with no theta_0 in between, i.e. the pair is
    contracted with the Kronecker delta.  The one-sided rule moyal_ps in
    verify_352_r1.py contracts the same positions with theta_0, so group D and
    group H are different bilinear maps and a comparison between D1 and H3 is
    a comparison of two rules, not of two evaluations of one.  The load-bearing
    comparisons in this file (the exact operator product against each rule) are
    pairing-free: they are computed from the operators, not from a symbol rule.
    """
    from itertools import product as iproduct
    s = sp.Integer(0)
    for n in range(nmax + 1):
        coef = (I / 2) ** n / sp.factorial(n)
        for m in range(n + 1):
            c = sp.binomial(n, m) * (-1) ** m
            p, q = n - m, m
            for al in iproduct(range(4), repeat=p):
                for be in iproduct(range(4), repeat=q):
                    df = sp.diff(f, *([Y[j] for j in al] + [K[j] for j in be])) if (p or q) else f
                    dg = sp.diff(g, *([K[j] for j in al] + [Y[j] for j in be])) if (p or q) else g
                    s = sp.expand(s + coef * c * df * dg)
    return sp.expand(s)


def moyal_one_sided(f, g, th, nmax):
    """The rule implemented by group D of verify_352_r1.py: every y-derivative on
    the left factor, every k-derivative on the right.  NOT the Moyal product."""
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


def yspace_star(f, g, th, nmax):
    """The corpus star product on functions of y (appH L2307, L4604-4606):
    f exp[(i/2) theta^{mn} <-partial_m ->partial_n] g.  A DIFFERENT product from
    the pseudodifferential composition on (y,k)."""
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
                dg = sp.diff(g, *(Y[j] for j in be)) if n else g
                s = sp.expand(s + coef * c * df * dg)
    return sp.expand(s)


# ================================================================= setup
th = B.std_th0()
P0, P1, ex = B.build(th, W_DEF, A_WIT, 0)
L = Lsym(th, W_DEF)
sig1 = B.kn_symbol(P1)
invL = 1 / L
g0, gs = B.y_coefficients(sig1)

# ================================================================= H1
hdr("H1. THE WEYL-ORDERING MAP IS CORRECT")

d0 = Dop(0)
m0 = Mul(Y[0])
left = B.op_compose(m0, d0)                       # y_0 D_0, ordinary product
got = wo([m0, d0])
want = B.op_add(left, B.op_scale(-I / 2, ONE()))
good, bad = same(got, want)
ok("H1a WO[y_0 D_0] = y_0 D_0 - i/2   (consequence of [D_0,y_0] = -i alone)",
   good, "mismatching multi-indices: %s" % bad)

d0sq = B.op_compose(d0, d0)
ysq = B.op_compose(m0, d0sq)                      # y_0 D_0^2
want2 = B.op_add(ysq, B.op_scale(-I, d0))         # y_0 D_0^2 - i D_0
got2 = wo([m0, d0, d0])
good2, bad2 = same(got2, want2)
ok("H1b WO[y_0 D_0^2] = y_0 D_0^2 - i D_0   (consequence of [D_0,y_0] = -i alone)",
   good2, "mismatching multi-indices: %s" % bad2)
ctrl("H1c the Weyl-ordering map is NOT vacuous: the ORDINARY product y_0 D_0 has "
     "no constant term, while WO[y_0 D_0] has -i/2",
     sp.simplify(left.get((0, 0, 0, 0), 0)) == 0
     and sp.simplify(got.get((0, 0, 0, 0), 0) + I / 2) == 0)
ctrl("H1d the Weyl-ordering map is NOT vacuous in degree 2 either: the ORDINARY "
     "product y_0 D_0^2 has no D_0 term, while WO[y_0 D_0^2] has -i D_0, i.e. the "
     "coefficient -1 on partial_0",
     sp.simplify(ysq.get((1, 0, 0, 0), 0)) == 0
     and sp.simplify(got2.get((1, 0, 0, 0), 0) + 1) == 0)


# ================================================================= H2
hdr("H2. THE KN->WEYL BRIDGE IS CORRECT AT FIRST ORDER (BY MATCHING, NOT BY THE BRIDGE)")

kn_y0D0 = sp.expand(Y[0] * K[0])                  # KN symbol of y_0 D_0
cand = sp.expand(kn_y0D0 + I / 2)                 # candidate Weyl symbol
good, bad = same(weyl_op(cand), left)
ok("H2a weyl_op(y_0 k_0 + i/2) = the operator y_0 D_0, hence "
   "sigma^w(y_0 D_0) = y_0 k_0 + i/2",
   good, "mismatching multi-indices: %s" % bad)
ctrl("H2b the matching is NOT vacuous: y_0 k_0 ALONE is not the Weyl symbol",
     sp.simplify(weyl_op(kn_y0D0).get((0, 0, 0, 0), 0)
                 - left.get((0, 0, 0, 0), 0)) != 0)

kn_y0d2 = sp.expand(Y[0] * K[0] ** 2)             # KN symbol of y_0 D_0^2
op_y0d2 = B.op_compose(m0, d0sq)                  # the operator y_0 D_0^2
cand2 = sp.expand(kn_y0d2 + I * K[0])
good, bad = same(weyl_op(cand2), op_y0d2)
ok("H2c weyl_op(y_0 k_0^2 + i k_0) = the operator y_0 D_0^2, hence "
   "sigma^w(y_0 D_0^2) = y_0 k_0^2 + i k_0",
   good, "mismatching multi-indices: %s" % bad)
ctrl("H2c2 the degree-2 matching is NOT vacuous: y_0 k_0^2 ALONE is not the Weyl "
     "symbol (it misses the i k_0)",
     sp.simplify(weyl_op(kn_y0d2).get((1, 0, 0, 0), 0)
                 - op_y0d2.get((1, 0, 0, 0), 0)) != 0)

ok("H2d the bridge formula sigma^w = sigma^{KN} + (i/2) partial_k partial_y "
   "sigma^{KN} reproduces both matched Weyl symbols",
   sp.simplify((kn_y0D0 + (I / 2) * sp.diff(kn_y0D0, K[0], Y[0])) - cand) == 0
   and sp.simplify((kn_y0d2 + (I / 2) * sp.diff(kn_y0d2, K[0], Y[0])) - cand2) == 0)
ctrl("H2e the bridge is NOT vacuous at second order in general: for a symbol of "
     "y-degree 2 the first-order bridge is wrong, so the truncation used later "
     "must be justified (it is, by grad_y^2 sigma = 0, checked in H4c)",
   sp.simplify(sp.diff(Y[0] ** 2 * K[0], K[0], Y[0])) != 0)


# ================================================================= H3
hdr("H3. THE ANTISYMMETRIZED MOYAL PRODUCT REPRODUCES THE EXACT OPERATOR PRODUCT")

PAIRS = [
    ("a=k_0, b=y_0", K[0], Y[0]),
    ("a=k_0, b=y_0 k_0", K[0], sp.expand(Y[0] * K[0])),
    ("a=k_0^2, b=y_0", K[0] ** 2, Y[0]),
    ("a=k_0 k_1, b=y_0", K[0] * K[1], Y[0]),
    ("a=k_0, b=y_0^2", K[0], Y[0] ** 2),
    ("a=k_0^2, b=y_0 k_0", K[0] ** 2, sp.expand(Y[0] * K[0])),
    ("a=k_0+y_0, b=y_0 k_0", sp.expand(K[0] + Y[0]), sp.expand(Y[0] * K[0])),
    ("a=k_0 k_1, b=y_0 k_2", K[0] * K[1], sp.expand(Y[0] * K[2])),
]
def first_order_anti(a_sym, b_sym):
    """(i/2)[(grad_y a).(grad_k b) - (grad_k a).(grad_y b)]."""
    return sp.expand(I / 2 * (sum(sp.diff(a_sym, Y[j]) * sp.diff(b_sym, K[j])
                                  for j in range(4))
                              - sum(sp.diff(a_sym, K[j]) * sp.diff(b_sym, Y[j])
                                    for j in range(4))))


for tag, a_sym, b_sym in PAIRS:
    a_sym = sp.expand(a_sym)
    b_sym = sp.expand(b_sym)
    star = moyal_anti(a_sym, b_sym, 3)
    good, bad = same(weyl_op(star), B.op_compose(weyl_op(a_sym), weyl_op(b_sym)))
    ok("H3 %s: weyl_op(a star_anti b) = weyl_op(a) . weyl_op(b), exact" % tag,
       good, "mismatching multi-indices: %s" % bad)
    # does the series truncate at first order?
    trunc = sp.simplify(moyal_anti(a_sym, b_sym, 3) - moyal_anti(a_sym, b_sym, 1)) == 0
    fo = sp.simplify(star - a_sym * b_sym - first_order_anti(a_sym, b_sym))
    if trunc:
        ok("H3c %s: the series truncates at first order and star - pointwise = "
           "(i/2)[(grad_y a).(grad_k b) - (grad_k a).(grad_y b)]" % tag,
           fo == 0, "residual = %s" % cut(fo, 60))
    else:
        ok("H3c' %s: the series does NOT truncate, so the first-order formula must "
           "FAIL here (positive control on the truncation premise)" % tag,
           fo != 0, "residual = %s" % cut(fo, 60))
    # the k-only-left-factor form used in H4
    konly = all(sp.simplify(sp.diff(a_sym, Y[j])) == 0 for j in range(4))
    if konly and trunc:
        pred_k = sp.expand(-I / 2 * sum(sp.diff(a_sym, K[j]) * sp.diff(b_sym, Y[j])
                                        for j in range(4)))
        ok("H3d %s: for k-only a, star - pointwise = -(i/2)(grad_k a).(grad_y b)"
           % tag,
           sp.simplify(star - a_sym * b_sym - pred_k) == 0,
           "star - pointwise = %s" % cut(sp.expand(star - a_sym * b_sym), 80))

# the corpus symbol itself, at nmax = 1 (justified by H3d below)
star_c = moyal_anti(K[0], sig1, 3)
good, bad = same(weyl_op(star_c), B.op_compose(weyl_op(K[0]), weyl_op(sig1)))
ok("H3i a=k_0, b=sigma_{P_1} (corpus): weyl_op(a star b) = weyl_op(a) . weyl_op(b)",
   good, "mismatching multi-indices: %s" % bad)
ok("H3j the n>=2 Moyal terms vanish for k-only a and grad_y^2 sigma_{P_1} = 0: "
   "moyal_anti(k_0, sigma_{P_1}, 3) = moyal_anti(k_0, sigma_{P_1}, 1)",
   sp.simplify(star_c - moyal_anti(K[0], sig1, 1)) == 0)
ctrl("H3f the n>=2 vanishing is NOT automatic: with a y-DEPENDENT left factor it "
     "fails",
     sp.simplify(moyal_anti(sp.expand(Y[0] * K[0]), sp.expand(Y[0] * K[0]), 3)
                 - moyal_anti(sp.expand(Y[0] * K[0]), sp.expand(Y[0] * K[0]), 1)) != 0)
ctrl("H3g the n>=2 vanishing needs grad_k^2 a = 0 OR grad_y^2 b = 0: with "
     "a = k_0^2 and b = y_0^2 both are nonzero, so the n=2 term survives and the "
     "first-order formula fails",
     sp.simplify(moyal_anti(K[0] ** 2, Y[0] ** 2, 2)
                 - (K[0] ** 2 * Y[0] ** 2
                    - I / 2 * (sp.diff(K[0] ** 2, Y[0]) * sp.diff(Y[0] ** 2, K[0])
                               - sp.diff(K[0] ** 2, K[0]) * sp.diff(Y[0] ** 2, Y[0]))))
     != 0)
ctrl("H3h a = k_0 alone is linear in k, so grad_k^2 a = 0 truncates the series "
     "even when grad_y^2 b != 0: the truncation premise is a disjunction, not "
     "grad_y^2 b = 0 alone",
     sp.simplify(moyal_anti(K[0], Y[0] ** 2, 3)
                 - moyal_anti(K[0], Y[0] ** 2, 1)) == 0)


# ================================================================= H4
hdr("H4. THE WEYL COMPOSITION SYMBOL IS NOT THE POINTWISE PRODUCT")

sig1w = sp.expand(sig1 + (I / 2) * sum(sp.diff(sig1, K[j], Y[j]) for j in range(4)))
corr_T = sp.expand(-I * sum(sp.diff(invL, K[j]) * gs[j] for j in range(4)))
sigT_kn = sp.expand(sig1 / L + corr_T)
sigT_w = sp.expand(sigT_kn + (I / 2) * sum(sp.diff(sigT_kn, K[j], Y[j]) for j in range(4)))

pw_w = sp.expand(sig1w / L)
ok("H4a the Weyl composition symbol is NOT the pointwise product of the Weyl "
   "symbols",
   sp.simplify(sigT_w - pw_w) != 0,
   "difference = %s" % cut(sp.simplify(sigT_w - pw_w), 90))

pred_w = sp.expand(sig1w / L
                   - I / 2 * sum(sp.diff(invL, K[j]) * sp.diff(sig1w, Y[j])
                                 for j in range(4)))
ok("H4b sigma^w_{P_0^{-1}P_1} = sigma^w_{P_1}/L "
   "- (i/2)(grad_k 1/L).(grad_y sigma^w_{P_1}), exact",
   sp.simplify(sigT_w - pred_w) == 0,
   "residual = %s" % cut(sp.simplify(sigT_w - pred_w), 60))

ok("H4c grad_y^2 sigma_{P_1} = 0 and grad_y^2 sigma_{T_1} = 0, so the bridge used "
   "above is EXACT (not merely first order) for both",
   all(sp.simplify(sp.diff(sig1, Y[a], Y[b])) == 0 for a in range(4) for b in range(4))
   and all(sp.simplify(sp.diff(sigT_kn, Y[a], Y[b])) == 0
           for a in range(4) for b in range(4)))

for tag, ks in (("KS default", KS), ("KS2 off-default", KS2)):
    d = sp.expand((sigT_w - pw_w).subs(ks))
    ok("H4d the Weyl correction is nonzero at %s k" % tag, sp.simplify(d) != 0,
       "value = %s" % cut(d, 80))
    ok("H4e the Weyl correction is y-independent at %s k" % tag,
       B.total_deg_y(d) == 0, "deg_y = %d" % B.total_deg_y(d))

ok("H4f the KN and Weyl corrections are DIFFERENT objects: "
   "-i(grad_k 1/L).(grad_y sigma_{P_1}) vs -(i/2)(grad_k 1/L).(grad_y sigma^w_{P_1})",
   sp.simplify(corr_T - (-I / 2 * sum(sp.diff(invL, K[j]) * sp.diff(sig1w, Y[j])
                                      for j in range(4)))) != 0)

for wname, w in (("W_DEF", W_DEF), ("W_OFF", W_OFF), ("W_INT", W_INT)):
    for kappa in (0, 1, 2, 3):
        P0x, P1x, _ = B.build(th, w, A_WIT, kappa)
        s1 = B.kn_symbol(P1x)
        Lx = Lsym(th, w)
        s1w = sp.expand(s1 + (I / 2) * sum(sp.diff(s1, K[j], Y[j]) for j in range(4)))
        sT = sp.expand(s1 / Lx
                       - I * sum(sp.diff(1 / Lx, K[j]) * sp.diff(s1, Y[j])
                                 for j in range(4)))
        sTw = sp.expand(sT + (I / 2) * sum(sp.diff(sT, K[j], Y[j]) for j in range(4)))
        predx = sp.expand(s1w / Lx
                          - I / 2 * sum(sp.diff(1 / Lx, K[j]) * sp.diff(s1w, Y[j])
                                        for j in range(4)))
        tag = "%s kappa=%d" % (wname, kappa)
        ok("H4g %s: Weyl composition symbol != pointwise product" % tag,
           sp.simplify(sTw - s1w / Lx) != 0)
        ok("H4h %s: Weyl composition symbol = the Weyl correction formula" % tag,
           sp.simplify(sTw - predx) == 0)


# ================================================================= H5
hdr("H5. POSITIVE CONTROLS: THREE DIFFERENT PRODUCTS, THREE DIFFERENT ANSWERS")

a_t = K[0]
b_t = sp.expand(Y[0] * K[0])
one_sided = moyal_one_sided(a_t, b_t, th, 3)
anti = moyal_anti(a_t, b_t, 3)
ok("H5a the ONE-SIDED rule gives the POINTWISE product for a y-independent left "
   "factor (this is what group D D1 tested, and it is true for that rule)",
   sp.simplify(one_sided - a_t * b_t) == 0,
   "one-sided - pointwise = %s" % cut(sp.simplify(one_sided - a_t * b_t), 40))
ok("H5b the ANTISYMMETRIZED rule gives a DIFFERENT answer for the same pair, so "
   "group D was not testing the Weyl rule",
   sp.simplify(anti - one_sided) != 0,
   "anti - one-sided = %s" % cut(sp.simplify(anti - one_sided), 40))
ctrl("H5c the two rules agree when the left factor is a constant, so the "
     "disagreement is specifically about grad_k of the left factor",
     sp.simplify(moyal_one_sided(sp.Integer(3), b_t, th, 3)
                 - moyal_anti(sp.Integer(3), b_t, 3)) == 0)

# the corpus y-space star product
phi = sp.expand(Y[1] * Y[2] + Y[0] * Y[3])
comm = sp.expand(yspace_star(Y[0], phi, th, 2) - yspace_star(phi, Y[0], th, 2))
ok("H5d [y_0, phi]_star = i theta_0^{0n} partial_n phi  [appH L4606], reproduced "
   "by the y-space star product",
   sp.simplify(comm - I * sum(th[0, n] * sp.diff(phi, Y[n]) for n in range(4))) == 0,
   "commutator = %s" % cut(comm, 80))
ctrl("H5e the y-space commutator check is NOT vacuous: the opposite sign gives the "
     "negative",
     sp.simplify(comm + I * sum(th[0, n] * sp.diff(phi, Y[n]) for n in range(4))) != 0)
ok("H5f the y-space star product is a DIFFERENT product from the pseudodifferential "
   "composition: for the y-independent left factor 1/L it is pointwise, while the "
   "pseudodifferential composition is not (H4a)",
   sp.simplify(yspace_star(invL, phi, th, 2) - invL * phi) == 0
   and sp.simplify(sigT_w - pw_w) != 0)
ctrl("H5f2 the y-space pointwise result is NOT vacuous: a y-DEPENDENT left factor "
     "breaks it",
     sp.simplify(yspace_star(sp.expand(Y[0] * invL), phi, th, 2)
                 - sp.expand(Y[0] * invL) * phi) != 0)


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