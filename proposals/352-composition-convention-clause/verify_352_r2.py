"""verify_352_r2.py -- proposal 352, ROUND 2.

Addresses the two required payload revisions in the gatekeeper review
(proposals/352-composition-convention-clause/review-r1.md) and the record MINORs
that ride along.  Round 1's groups A-G (verify_352_r1.py), H
(verify_352_r1_weyl.py) and the bridge (verify_352_r1_bridge.py) are NOT repeated
here; they are re-run unchanged and their counts are reported in proposal-r2.md.

WHAT THIS SCRIPT DOES

  R.  A RULE-FREE derivation of the composition symbol, independent of every
      composition rule in the pack.  P_0 is a constant-coefficient differential
      operator, so for any symbol s the map
          M[s] := P_0[ s(y,k) e^{ik.y} ] / e^{ik.y}
      is computed by applying the operator directly -- no KN rule, no Weyl rule,
      no bridge, no associativity.  The symbol of T = P_0^{-1}P_1 is the solution
      of M[sigma_T] = sigma_{P_1}, a linear equation whose 5x5 matching matrix has
      determinant L(k)^5.  SOLVING IT is what MAJOR-1 turns on: the constant
      coefficient of the solution contains grad_y sigma_{P_1}, so the y-derivatives
      DO fall on sigma_{P_1}.  The pointwise product does NOT solve the equation;
      its residual is exactly the correction.

  S.  POSITIVE CONTROLS FOR MAJOR-1.  A perturbation test that distinguishes the
      corrected clause from the rejected round-1 clause, plus the rule-free
      refutation of the rejected clause's literal reading.

  T.  MAJOR-2.  grad_y sigma_{P_1} vanishes identically on the hyperplane
      {k_1 = 0}, where the composition symbol is y-INDEPENDENT.  The round-1
      clause "an unbounded polynomial in y at fixed k != 0" is FALSE there; the
      round-2 scoped clause is TRUE on its whole asserted domain.

  U.  MINOR-2.  My own associativity test of the one-sided rule.  Round 1
      asserted at proposal-r1.md L279 that the rule "is not associative"; the
      gatekeeper measured no counterexample in 6055 triples.  I could supply
      neither a proof nor a counterexample, so the clause is STRUCK in
      proposal-r2.md and this group records what I measured instead.

  V.  MINOR-3 and MINOR-4.  Corpus counts recomputed here rather than taken on
      report: the real cause of the survey's byte/character label gap, and the
      real occurrence counts of the nabla macro that round 1 recorded as 102.

NOT ESTABLISHED HERE.  Nothing in this package derives a missing step of Problem
A.  No status, priority or completion label is touched.  Convergence of any
series, invertibility of P_X as an operator, the state clause beyond the affine
subclass, the Presentation-A algebra, the algebraic inclusion, the identification
sub-problem, the centre beyond first order, any Lorentzian section and
ass:dictionary are all untouched.  Metric signature and emergence are untouched:
every object here is a symbol on the Euclidean section of the constant-theta_0
Darboux class, and nothing introduces a fundamental, non-emergent spacetime or
metric.

CONVENTIONS (pinned by the accepted 350 pack): theta_0^{01}=theta_0^{23}=1,
theta_0^{10}=theta_0^{32}=-1, so theta_0^2=-1 and theta_0^{-1}=-theta_0.
K_w = theta_0^T w theta_0.  L(k) = k^T K_w k.

RUN:  python -I scripts/run_capped.py --timeout 560 -- \
        python -I proposals/352-composition-convention-clause/verify_352_r2.py
"""
import os
import random
import re
import sys
import time
from itertools import product as iproduct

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


def neq(a, b):
    """Zero test that is cheap on polynomials and correct on rational functions."""
    d = sp.expand(a - b)
    if d == 0:
        return True
    return sp.cancel(sp.together(d)) == 0


def plane_wave():
    return sp.exp(I * sum(K[j] * Y[j] for j in range(4)))


def th0_w_kw(th, w):
    return th.T * sp.diag(*w) * th


def Lsym(th, w):
    Kw = th0_w_kw(th, w)
    return sp.expand((sp.Matrix(K).T * Kw * sp.Matrix(K))[0])


# --------------------------------------------------------------- parameters
W_DEF = [sp.Rational(1, 2), 1, sp.Rational(3, 2), 2]        # corpus witness weights
W_OFF = [sp.Rational(5, 3), 2, sp.Rational(11, 4), sp.Rational(2, 3)]
W_INT = [1, 2, 3, 4]
MYW1 = [sp.Rational(7, 5), sp.Rational(3, 2), sp.Rational(9, 4), sp.Rational(5, 6)]
MYW2 = [3, sp.Rational(1, 2), sp.Rational(7, 3), 5]
A_WIT = [-2 * Y[0] ** 2, Y[1], Y[2], Y[3]]                  # appH L4523 witness
A_AFF = [sp.Integer(0), Y[1], Y[2], Y[3]]                   # affine subclass

KS = {K[0]: sp.Rational(1, 2), K[1]: sp.Rational(-1, 3),
      K[2]: 1, K[3]: sp.Rational(1, 5)}
KS2 = {K[0]: sp.Rational(3, 7), K[1]: sp.Rational(-5, 2),
       K[2]: sp.Rational(1, 3), K[3]: sp.Rational(4, 9)}
KS3 = {K[0]: sp.Rational(-7, 4), K[1]: sp.Rational(11, 3),
       K[2]: sp.Rational(-1, 5), K[3]: sp.Rational(2, 7)}

th = B.std_th0()
P0, P1, ex = B.build(th, W_DEF, A_WIT, 0)
L = Lsym(th, W_DEF)
sig1 = B.kn_symbol(P1)
E = plane_wave()
invL = 1 / L

# ================================================================= GROUP R
hdr("R. RULE-FREE: SOLVE P_0[sigma_T e^{ik.y}] = sigma_{P_1} e^{ik.y} FOR sigma_T")


def make_M(P0op):
    """M[s] := P_0[s(y,k) e^{ik.y}] / e^{ik.y}, by direct operator application.
    No composition rule of any kind enters this function."""
    def M(sig):
        return sp.expand(sp.simplify(B.apply_op(P0op, sp.expand(sig) * E) / E))
    return M


M = make_M(P0)

# R0: pin the map before solving anything with it, so a wrong M cannot hide.
ok("R0a M[1] = L(k), the symbol of P_0   [appH L4214]",
   neq(M(sp.Integer(1)), L), "M[1] = %s" % cut(M(1), 70))
ok("R0b M is linear: M[a s + b t] = a M[s] + b M[t]",
   all(neq(M(a1 * sig1 + b1 * Y[0] ** 2), a1 * M(sig1) + b1 * M(Y[0] ** 2))
       for a1, b1 in ((2, sp.Rational(1, 3)), (-1, 5), (sp.Rational(3, 7), 0))))
ok("R0c M is NOT the identity and NOT multiplication by L alone: M[y_0] has a "
   "k-derivative-of-L term, which is the whole content of the correction",
   sp.simplify(M(Y[0]) - L * Y[0]) != 0, "M[y_0] - L y_0 = %s"
   % cut(sp.simplify(M(Y[0]) - L * Y[0]), 40))

BASIS = [sp.Integer(1)] + list(Y)
MONO = [(0, 0, 0, 0), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]


def coeff(sig, mono):
    return sp.expand(sp.Poly(sp.expand(sig), *Y).coeff_monomial(mono))


def rule_free_solve(P0op, s1):
    """Solve M[sigma_T] = sigma_{P_1} on y-degree <= 1 symbols.  Returns
    (sigma_T, det)."""
    Ml = make_M(P0op)
    Mat = sp.Matrix([[coeff(Ml(b), m) for b in BASIS] for m in MONO])
    rhs = sp.Matrix([coeff(s1, m) for m in MONO])
    d = sp.factor(sp.expand(Mat.det()))
    sol = Mat.LUsolve(rhs)
    return sp.expand(sum(sol[j] * BASIS[j] for j in range(len(BASIS)))), d


sigT_rf, det = rule_free_solve(P0, sig1)
g0, gs = B.y_coefficients(sig1)
formula = sp.expand(sig1 / L - I * sum(sp.diff(invL, K[j]) * gs[j]
                                       for j in range(4)))

ok("R1 the 5x5 matching matrix has determinant L(k)^5, nonzero for k != 0, so "
   "the solution on y-degree <= 1 symbols is UNIQUE",
   sp.simplify(det - L ** 5) == 0, "det = %s" % cut(det, 70))
ok("R2 THE RULE-FREE SOLUTION equals sigma_{P_1}/L - i(grad_k 1/L).(grad_y "
   "sigma_{P_1}): the y-derivatives DO fall on sigma_{P_1}",
   neq(sigT_rf, formula), "rulefree - formula = %s" % cut(sp.simplify(sigT_rf - formula), 50))
ok("R2b the CONSTANT coefficient of the rule-free solution carries "
   "grad_y sigma_{P_1}: it is g_0/L + i sum_j g_j partial_kj(L)/L^2, not g_0/L",
   neq(coeff(sigT_rf, MONO[0]),
       g0 / L + I * sum(gs[j] * sp.diff(L, K[j]) for j in range(4)) / L ** 2),
   "constant coeff = %s" % cut(coeff(sigT_rf, MONO[0]), 90))
# The residual of the pointwise product is NOT the correction itself: M is the
# P_0-side map, so M[sigma_{P_1}/L] - sigma_{P_1} = -L * (correction)
# = -i (grad_k L / L) . (grad_y sigma_{P_1}).  Round 2 first draft asserted the
# correction itself here and the control came back CTRL-DEAD, which is the
# control doing its job.
ctrl("R2c the R2 match is NOT vacuous: the POINTWISE PRODUCT does not solve the "
     "rule-free equation, and its residual is -i(grad_k L / L).(grad_y sigma_{P_1}) "
     "= -L times the correction",
   not neq(M(sig1 / L), sig1)
   and neq(M(sig1 / L) - sig1,
           -I * sum(sp.diff(L, K[j]) / L * gs[j] for j in range(4))),
   "residual = %s" % cut(sp.simplify(M(sig1 / L) - sig1), 70))
ctrl("R2d the R2c residual is NOT the correction itself (a factor of L apart), so "
     "R2c is testing the PDE and not restating the formula",
   sp.simplify((M(sig1 / L) - sig1)
               - (-I * sum(sp.diff(invL, K[j]) * gs[j] for j in range(4)))) != 0)

ok("R3 the y-linear coefficients of sigma_T are g_j/L with no correction, so the "
   "whole correction sits in the constant coefficient",
   all(neq(coeff(sigT_rf, MONO[1 + j]), gs[j] / L) for j in range(4)))

for wname, w in (("W_DEF", W_DEF), ("W_OFF", W_OFF), ("W_INT", W_INT),
                 ("MYW1", MYW1), ("MYW2", MYW2)):
    for kappa in (0, 3):
        P0x, P1x, _ = B.build(th, w, A_WIT, kappa)
        Lx = Lsym(th, w)
        s1x = B.kn_symbol(P1x)
        _, gsx = B.y_coefficients(s1x)
        sTx, dx = rule_free_solve(P0x, s1x)
        fx = sp.expand(s1x / Lx - I * sum(sp.diff(1 / Lx, K[j]) * gsx[j]
                                          for j in range(4)))
        tag = "R4 %s kappa=%d" % (wname, kappa)
        ok("%s: det = L^5 != 0 (unique), rule-free solution = the KN formula" % tag,
           sp.simplify(dx - Lx ** 5) == 0 and neq(sTx, fx))
        ok("%s: correction nonzero and y-independent" % tag,
           sp.expand(fx - s1x / Lx) != 0 and B.total_deg_y(fx - s1x / Lx) == 0)

# ================================================================= GROUP S
hdr("S. POSITIVE CONTROLS FOR MAJOR-1 (the round-1 clause is refuted)")


def moyal_one_sided(f, g, th_, nmax):
    """ONE-SIDED rule: every y-derivative on the left factor, every k-derivative
    on the right.  NOT a standard quantization.  Same construction as group D of
    verify_352_r1.py and as the 350/351 packs."""
    s = sp.Integer(0)
    for n in range(nmax + 1):
        coef = (I / 2) ** n / sp.factorial(n)
        for al in iproduct(range(4), repeat=n):
            for be in iproduct(range(4), repeat=n):
                c = sp.Integer(1)
                for i in range(n):
                    c *= th_[al[i], be[i]]
                if c == 0:
                    continue
                df = sp.diff(f, *(Y[j] for j in al)) if n else f
                dg = sp.diff(g, *(K[j] for j in be)) if n else g
                if df == 0 or dg == 0:
                    continue
                s = sp.expand(s + coef * c * df * dg)
    return sp.expand(s)


one_sided = moyal_one_sided(invL, sig1, th, 4)
ok("S1 the rejected clause's literal reading gives the POINTWISE product, which "
   "does NOT solve the rule-free equation: its residual is the correction",
   neq(one_sided, sig1 / L) and not neq(M(one_sided), sig1),
   "M[pointwise] - sigma_{P_1} = %s" % cut(sp.simplify(M(one_sided) - sig1), 70))
ctrl("S1c the S1 refutation is NOT vacuous: the rule-free solution DOES solve it",
   neq(M(sigT_rf), sig1))

# S2.  PERTURBATION TEST -- the direct answer to "do the y-derivatives fall on
# sigma_{P_1}?".  Add c*y_0 to sigma_{P_1}.  The corrected clause predicts the
# composition symbol shifts by c*y_0/L - i*c*partial_k0(1/L); the rejected clause
# predicts no shift in the grad_y-dependent part at all.
c = sp.Symbol("c")
sig1_p = sp.expand(sig1 + c * Y[0])
_, gsp = B.y_coefficients(sig1_p)
formula_p = sp.expand(sig1_p / L
                      - I * sum(sp.diff(invL, K[j]) * gsp[j] for j in range(4)))
shift = sp.expand(formula_p - formula)
ok("S2 PERTURBATION: adding c*y_0 to sigma_{P_1} shifts the composition symbol by "
   "c*y_0/L - i*c*partial_k0(1/L), so the y-derivatives act on sigma_{P_1}",
   neq(shift, c * Y[0] / L - I * c * sp.diff(invL, K[0])), "shift = %s" % cut(shift, 90))
ctrl("S2c the S2 shift is NOT vacuous: it is not the pointwise shift c*y_0/L",
   sp.simplify(shift - c * Y[0] / L) != 0)
ctrl("S2d the S2 shift has no y-dependence beyond c*y_0/L, so the correction stays "
     "y-independent at every perturbation",
   B.total_deg_y(sp.expand(shift - c * Y[0] / L)) == 0)

# S3.  The corrected clause has TWO halves; each is checked separately.
corr = sp.expand(formula - sig1 / L)
lam = sp.Symbol("lam", positive=True)
ok("S3a half (a): the correction is homogeneous of k-degree -1, i.e. it is built "
   "from grad_k(1/L), so the k-derivatives fall on 1/L",
   neq(corr.subs({K[j]: lam * K[j] for j in range(4)}), lam ** (-1) * corr))

# half (b): the affine subclass has grad_y sigma_{P_1} = 0, so its composition
# symbol IS the pointwise product -- the correction is linear in grad_y sigma.
P0a, P1a, _ = B.build(th, W_DEF, A_AFF, 0)
s1a = B.kn_symbol(P1a)
La = Lsym(th, W_DEF)
corr_a = sp.expand(s1a / La - I * sum(sp.diff(1 / La, K[j]) * sp.diff(s1a, Y[j])
                                      for j in range(4)) - s1a / La)
ctrl("S3b half (b): the correction vanishes exactly when grad_y sigma_{P_1} does "
     "-- the affine subclass has y-degree 0 and hence a pointwise composition "
     "symbol, so the grad_y dependence is real and not an artifact",
   B.total_deg_y(s1a) == 0 and sp.simplify(corr_a) == 0)

# ================================================================= GROUP T
hdr("T. MAJOR-2: grad_y sigma_{P_1} VANISHES ON {k_1 = 0}")

gvec = [sp.expand(sp.diff(sig1, Y[j])) for j in range(4)]
ok("T1 grad_y sigma_{P_1} at the corpus witness = (-4 k_1^2, 0, 0, 0), matching "
   "the gatekeeper's independent measurement",
   all(neq(gvec[j], (-4 * K[1] ** 2 if j == 0 else 0)) for j in range(4)),
   "grad_y sigma_{P_1} = %s" % cut(gvec, 90))
ctrl("T1c the T1 gradient is NOT identically zero: at KS (k_1 = -1/3) its only "
     "nonzero entry is -4/9, so the scoping condition has content",
   sp.simplify(gvec[0].subs(KS)) == sp.Rational(-4, 9)
   and all(sp.simplify(gvec[j].subs(KS)) == 0 for j in (1, 2, 3)))

HP = {K[1]: 0, K[0]: sp.Rational(2, 5), K[2]: sp.Rational(-3, 4), K[3]: 1}
# ROUND-2 FIX: k_1 is zeroed BY CONSTRUCTION on this hyperplane, so the
# "nonzero k" test must range over the other three components only.  The first
# draft tested all four and reported FAIL on a point that was in fact correct.
hp_nonzero = all(sp.simplify(HP[K[j]]) != 0 for j in (0, 2, 3))
g_hp = [sp.expand(sp.simplify(g.subs(HP))) for g in gvec]
ok("T2 on the hyperplane {k_1 = 0} at a NONZERO k, grad_y sigma_{P_1} = 0",
   hp_nonzero and all(sp.simplify(g) == 0 for g in g_hp),
   "k = %s, grad_y sigma_{P_1} = %s" % (cut(HP, 60), cut(g_hp, 40)))

sigT_hp = sp.expand(sigT_rf.subs(HP))
ok("T3 on that hyperplane the composition symbol is y-INDEPENDENT (deg_y = 0), "
   "so it is bounded in y",
   B.total_deg_y(sigT_hp) == 0, "deg_y = %d" % B.total_deg_y(sigT_hp))
ctrl("T4 THE ROUND-1 CLAUSE IS FALSE THERE: 'an unbounded polynomial in y at "
     "fixed k != 0' fails at this nonzero k on {k_1 = 0}",
   B.total_deg_y(sigT_hp) == 0 and sp.simplify(L.subs(HP)) != 0,
   "k != 0 (L = %s) but deg_y = 0" % cut(sp.expand(L.subs(HP)), 40))

scan_bad = []
n_on_hp = n_off_hp = 0
for wname, w in (("W_DEF", W_DEF), ("W_OFF", W_OFF), ("MYW1", MYW1), ("MYW2", MYW2)):
    for kappa in (0, 1, 2, 3):
        _, P1x, _ = B.build(th, w, A_WIT, kappa)
        s1x = B.kn_symbol(P1x)
        _, gsx = B.y_coefficients(s1x)
        Lx = Lsym(th, w)
        # on the hyperplane: the scoped claim asserts nothing, but the symbol must
        # really be y-constant there (otherwise the scope clause is incomplete)
        if all(sp.simplify(g.subs(HP)) == 0 for g in gsx):
            n_on_hp += 1
            if B.total_deg_y(sp.expand(s1x.subs(HP) / Lx.subs(HP))) != 0:
                scan_bad.append((wname, kappa, "on-HP symbol not y-constant"))
        # off the hyperplane: y-degree exactly 1 and a nonzero y-gradient
        for kpt in (KS, KS2, KS3):
            if sp.simplify(kpt[K[1]]) == 0:
                continue
            n_off_hp += 1
            if B.total_deg_y(sp.expand(s1x.subs(kpt))) != 1:
                scan_bad.append((wname, kappa, "off-HP degree %d"
                                 % B.total_deg_y(s1x.subs(kpt))))
            elif sp.simplify(B.y_coefficients(s1x.subs(kpt))[1][0]) == 0:
                scan_bad.append((wname, kappa, "off-HP g_0 vanishes"))
ok("T5 the round-2 SCOPED clause holds on its whole asserted domain: on "
   "{k_1 = 0} the symbol is y-constant in all %d (weight, label) configurations, "
   "and off it, in all %d (weight, label, k) configurations, it has y-degree "
   "exactly 1 and a nonzero y-gradient, hence is unbounded in y"
   % (n_on_hp, n_off_hp),
   not scan_bad and n_on_hp == 16 and n_off_hp == 48,
   "%d violations: %s" % (len(scan_bad), cut(scan_bad[:4], 90)))
ctrl("T5c the T5 degree predicate has teeth: applied to the affine subclass, "
     "whose sigma_{P_1} has y-degree 0, it reports a violation",
   B.total_deg_y(sp.expand(s1a.subs(KS))) != 1,
   "affine subclass deg_y = %d" % B.total_deg_y(s1a))

ok("T6 {k_1 = 0} minus the origin is a nonempty set of k with L(k) != 0, so the "
   "round-1 quantifier 'k != 0' really does include points where unboundedness "
   "fails",
   sp.simplify(L.subs(HP)) != 0, "L(k)|_{k_1=0} = %s" % cut(sp.expand(L.subs(HP)), 50))
ctrl("T6c the T6 point is not a degeneracy of L that hides the failure: at k = 0 "
     "L vanishes, which is why the origin is excluded from the claim",
   sp.simplify(L.subs({K[j]: 0 for j in range(4)})) == 0
   and sp.simplify(L.subs(HP)) != 0)

# ================================================================= GROUP U
hdr("U. MINOR-2: MY OWN ASSOCIATIVITY TEST OF THE ONE-SIDED RULE")

# Round 1 asserted at proposal-r1.md L279 that the one-sided rule "is not
# associative".  I can supply neither a proof nor a counterexample, so the clause
# is STRUCK in proposal-r2.md.  This group records what I measured.  Design
# differs from the gatekeeper's (one-dimensional triples at orders 8 and 10):
# four-dimensional triples at nmax = 3, plus the corpus pair (1/L, sigma_{P_1}).
rng = random.Random(20270101)
SY = Y + K


def rnd_poly(deg):
    out = sp.Integer(0)
    for _ in range(rng.randint(1, 3)):
        d = rng.randint(1, deg)
        v = SY[rng.randrange(len(SY))]
        cf = sp.Rational(rng.randint(-3, 3), rng.randint(1, 3))
        out += cf * v ** d + sp.Rational(rng.randint(-2, 2))
    return sp.expand(out)


def diff0(f, g):
    d = sp.expand(f - g)
    if d == 0:
        return True
    return sp.cancel(sp.together(d)) == 0


# ROUND-2 REWRITE.  The first draft of this group tested associativity of the
# one-sided rule at a single truncation order (nmax = 3) over a mixed operand set
# and reported 2 "counterexamples".  That test is NOT valid as stated, and the
# reason matters more than the answer: the implemented rule is a SERIES TRUNCATED
# at nmax.  For operands on which the series terminates below nmax the truncated
# answer IS the rule's answer, and a violation is real.  For operands on which it
# does not terminate -- 1/L is rational in k, so its k-derivatives never vanish --
# the nmax = 3 answer is the truncated rule's, not the rule's, and no
# associativity claim can be read off it.  Degree also grows under composition,
# so high-degree random operands are inexact at nmax = 3 too.
#
# The groups below are therefore split by whether the truncation is exact, and
# every violation found at nmax = 3 is re-tested at nmax = 5: a violation that
# survives is a property of the rule, one that disappears is a truncation
# artifact.  A standalone probe of the two first-draft counterexamples was run
# capped at 420 s and produced no recoverable output (buffered through a pipe and
# killed at the cap); it is recorded as DROPPED in proposal-r2.md and replaced by
# the in-script re-test below, which is what actually settles the question.


def assoc_ok(f, g, h, nmax):
    return diff0(moyal_one_sided(moyal_one_sided(f, g, th, nmax), h, th, nmax),
                 moyal_one_sided(f, moyal_one_sided(g, h, th, nmax), th, nmax))


SMALL_P = [sp.Integer(1), Y[0], K[0], Y[0] * K[1], K[0] ** 2]   # total degree <= 2
CORPUS_M = [sp.Integer(1), Y[0], K[0], Y[0] * Y[1], K[0] ** 2, sig1]

nP = nQ = nR = nX = 0
violP = violQ = violR = violX = []
survP = survQ = survX = []

for a in SMALL_P:
    for b in SMALL_P:
        for cc in SMALL_P:
            nP += 1
            if not assoc_ok(a, b, cc, 3):
                violP.append((a, b, cc))
                if not assoc_ok(a, b, cc, 5):
                    survP.append((a, b, cc))
for deg, n in ((1, 20), (2, 40)):
    for _ in range(n):
        f, g, h = rnd_poly(deg), rnd_poly(deg), rnd_poly(deg)
        nQ += 1
        if not assoc_ok(f, g, h, 3):
            violQ.append((f, g, h))
            if not assoc_ok(f, g, h, 5):
                survQ.append((f, g, h))
for m in CORPUS_M:
    nR += 1
    if not assoc_ok(invL, sig1, m, 3):
        violR.append((m,))
for _ in range(16):
    f, g, h = rnd_poly(4), rnd_poly(4), rnd_poly(4)
    nX += 1
    if not assoc_ok(f, g, h, 3):
        violX.append((f, g, h))
        if not assoc_ok(f, g, h, 5):
            survX.append((f, g, h))

print("  class P  monomials, total degree <= 2 (EXACT regime)   : %3d triples, "
      "%d violations at nmax=3, %d survive to nmax=5" % (nP, len(violP), len(survP)))
print("  class Q  random, total degree <= 2   (EXACT regime)   : %3d triples, "
      "%d violations at nmax=3, %d survive to nmax=5" % (nQ, len(violQ), len(survQ)))
print("  class X  random, total degree <= 4   (INEXACT at nmax=3): %3d triples, "
      "%d violations at nmax=3, %d survive to nmax=5" % (nX, len(violX), len(survX)))
print("  class R  corpus pair (1/L, sigma_P_1) (INEXACT, no re-test): %3d triples, "
      "%d violations at nmax=3" % (nR, len(violR)))
for tag, s in (("P", survP), ("Q", survQ), ("X", survX)):
    for tri in s[:3]:
        print("    class %s survivor: %s" % (tag, cut(tri, 130)))
print("  CLASS R DISCLOSURE: 1/L is rational in k, so the one-sided series does "
      "not terminate for it and the nmax=3 answer is the TRUNCATED rule's.  No "
      "associativity claim is read off class R in either direction.")

ok("U1 EXACT regime: in %d polynomial-monomial triples (class P) and %d "
   "low-degree random triples (class Q), every nmax=3 associativity violation "
   "disappears at nmax=5, so NO valid counterexample to associativity of the "
   "one-sided rule was found and the round-1 claim that it 'is not associative' "
   "remains unsupported and is struck in proposal-r2.md"
   % (nP, nQ),
   not survP and not survQ,
   "survivors P=%d Q=%d" % (len(survP), len(survQ)))
ctrl("U1c the associativity comparison has teeth: the same lhs-rhs test applied "
     "to a deliberately NON-associative bilinear operation catches all 4 probe "
     "triples, so U1 passing is not a vacuous pass",
   len([1 for a, b, cc in ((Y[0], Y[1], Y[2]), (K[0], Y[0], K[1]),
                           (sp.Integer(2), Y[0], Y[1]), (invL, sig1, Y[3]))
        if not diff0(sp.expand(sp.expand(a * b + a) * cc + (a * b + a)),
                     sp.expand(a * sp.expand(b * cc + b) + a))]) == 4,
   "4/4 caught")
print("  note: class X (%d triples, degree <= 4) is reported, not asserted -- %d "
      "violations at nmax=3, %d surviving to nmax=5.  Degree grows under "
      "composition, so nmax=3 is not exact there and the group exists to show "
      "that a single-order test can manufacture a counterexample."
      % (nX, len(violX), len(survX)))


# ================================================================= GROUP V
hdr("V. MINOR-3 AND MINOR-4: CORPUS COUNTS, RECOMPUTED")

chap = os.path.join("chapters")
files = sorted(f for f in os.listdir(chap) if f.endswith(".tex"))
raw_total = char_total = crlf_total = nonascii_extra = 0
na_hits = []
texts = {}
for f in files:
    b = open(os.path.join(chap, f), "rb").read()
    raw_total += len(b)
    t = b.decode("utf-8")
    texts[f] = t
    char_total += len(t)
    crlf_total += t.count("\r\n")
    for i, ch in enumerate(t):
        if ord(ch) > 127:
            nonascii_extra += len(ch.encode("utf-8")) - 1
            na_hits.append((f, t.count("\n", 0, i) + 1, "U+%04X" % ord(ch)))
print("  bytes %d, decoded chars %d, CRLF pairs %d, non-ASCII chars %d (+%d bytes)"
      % (raw_total, char_total, crlf_total, len(na_hits), nonascii_extra))
for h in na_hits:
    print("    %s L%d  %s" % h)
# the widest non-ASCII character actually present, in UTF-8 bytes
na_width = max([len(chr(int(c[2:], 16)).encode("utf-8")) for _f, _l, c in na_hits]
             or [0])
ok("V1 MINOR-3: the survey labelled a CHARACTER count as bytes.  Measured cause of "
   "the %d-byte gap: %d non-ASCII characters, each stored in %d-byte UTF-8 but "
   "decoded as 1 character, so each opens a %d-byte gap.  NOT the %d CRLF "
   "pairs as the review's MINOR-3 reason states (a CRLF pair is 2 bytes and 2 "
   "decoded characters, so it cannot produce a gap)"
   % (raw_total - char_total, len(na_hits), na_width, na_width - 1, crlf_total),
   raw_total - char_total == nonascii_extra and len(na_hits) == 3
   and crlf_total > 0)

nv_sub = sum(t.count("\\nabla") for t in texts.values())
nv_appH = texts["appH-microscopic-proofs.tex"].count("\\nabla")
# TWO "word-boundary" predicates give two different numbers, and the difference is
# itself the content of review-r1.md MINOR-4.  Python's word-boundary operator
# treats the underscore as a WORD character, so nabla-boundary does NOT match the
# 85 occurrences of nabla-underscore (as in nabla-mu); a negative lookahead on
# letters does match them.
nv_b = sum(len(re.findall(r"\\nabla\b", t)) for t in texts.values())
nv_la = sum(len(re.findall(r"\\nabla(?![A-Za-z])", t)) for t in texts.values())
nv_us = sum(len(re.findall(r"\\nabla_", t)) for t in texts.values())
nv_k = sum(len(re.findall(r"\\nabla_k(?![A-Za-z])", t)) for t in texts.values())
nv_y = sum(len(re.findall(r"\\nabla_y(?![A-Za-z])", t)) for t in texts.values())
print("  \\nabla substring %d (%d in appH); boundary %d; nabla_ %d; "
      "lookahead %d; \\nabla_k %d; \\nabla_y %d"
      % (nv_sub, nv_appH, nv_b, nv_us, nv_la, nv_k, nv_y))
ok("V2 MINOR-4: round 1 recorded 102 hits for the nabla macro and that number is "
   "wrong.  Measured %d substring occurrences (%d in appH).  The 130 the "
   "review reports and "
   "the 215 are BOTH right and measure different predicates: the word-boundary "
   "operator treats the underscore as a word character, so it misses the %d "
   "nabla-underscore occurrences, while a letter lookahead counts them.  %d - %d = "
   "%d.  The substantive claim is unaffected: nabla_k has 0 prior hits under "
   "either predicate"
   % (nv_sub, nv_appH, nv_us, nv_sub, nv_b, nv_sub - nv_b),
   nv_sub != 102 and nv_b == 130 and nv_la == nv_sub and nv_us == nv_sub - nv_b)
ok("V3 the substantive parts of round-1 D6 survive the correction: \\nabla_k has "
   "0 prior hits, \\nabla_y has %d" % nv_y, nv_k == 0 and nv_y >= 1,
   "\\nabla_k = %d, \\nabla_y = %d" % (nv_k, nv_y))
for term in ("Kohn", "Nirenberg", "Kohn-Nirenberg", "anti-Weyl",
             "standard symbol", "the standard rule"):
    hits = sum(t.count(term) for t in texts.values())
    print("  %-18s %d" % (term, hits))
    if term == "the standard rule":
        ok("V4 MAJOR-1(iii): 'the standard rule' has %d prior hits in chapters/, "
           "confirming the round-1 payload's definite article named a convention "
           "the corpus never fixed" % hits, hits == 0)

# ================================================================= SUMMARY
hdr("SUMMARY")
print("checks run : %d" % N[0])
print("failures   : %d" % len(FAILS))
for f in FAILS:
    print("  FAILED: %s" % f)
print("elapsed    : %.1f s" % (time.time() - T0))
print("VERDICT    : %s" % ("ALL PASS" if not FAILS else "%d FAILURE(S)" % len(FAILS)))
sys.exit(1 if FAILS else 0)