"""verify_352_r1_bridge.py -- the KN->Weyl bridge at SECOND order, decided by
direct Weyl ordering.

Three hand routes to the second-order coefficient of
    sigma^w = exp((i/2) grad_k . grad_y) sigma^{KN}
were recorded as disagreeing (c''/4, c''/6, -c''/4) for the operator c(y) partial_0^2.
This script settles it for c = y_0^2 by INVERTING the Weyl ordering: it solves
weyl_op(candidate) = the operator, exactly as group H2 of verify_352_r1_weyl.py
does, and then compares the matched Weyl symbol with the bridge truncated at
orders 0, 1, 2, 3.

WHY THIS DOES NOT BEAR ON PROPOSAL 352.  Both symbols the proposal uses,
sigma_{P_1} and sigma_{T_1}, have vanishing second y-derivatives (group A6 and
group H4c), so (grad_k . grad_y)^n sigma = 0 for n >= 2 and the bridge TRUNCATES
at first order for them.  The second-order coefficient therefore never enters.
This script is recorded because the orchestrator asked for the disagreement to be
settled or labelled, and because a settled value is worth more than a label.

RUN:  python scripts/run_capped.py --timeout 280 -- \
        python -I proposals/352-composition-convention-clause/verify_352_r1_bridge.py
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


def ok(name, cond, detail=""):
    N[0] += 1
    cond = bool(cond)
    if not cond:
        FAILS.append(name)
    print(("  PASS  " if cond else "  FAIL  ") + name
          + (("  | " + detail) if detail else ""))


def ctrl(name, cond, detail=""):
    N[0] += 1
    cond = bool(cond)
    if not cond:
        FAILS.append("CTRL-NOT-FIRED " + name)
    print(("  CTRL-OK " if cond else "  CTRL-DEAD ") + name
          + (("  | " + detail) if detail else ""))


def ONE():
    return {(0, 0, 0, 0): sp.Integer(1)}


def Mul(g):
    return {(0, 0, 0, 0): sp.expand(g)}


def Dop(j):
    a = [0, 0, 0, 0]
    a[j] = 1
    return {tuple(a): -sp.I}


def _fkey(f):
    return tuple(sorted((a, str(c)) for a, c in f.items()))


def wo(factors):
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
    poly = sp.Poly(sp.expand(a), *(Y + K))
    out = {}
    for monom, c in poly.terms():
        facs = []
        for j in range(4):
            facs += [Mul(Y[j])] * monom[j]
            facs += [Dop(j)] * monom[4 + j]
        out = B.op_add(out, B.op_scale(sp.expand(c), wo(facs)))
    return out


def bridge(sig, order):
    """exp((i/2) grad_k . grad_y) sigma, truncated at the given order."""
    s = sp.expand(sig)
    term = sp.expand(sig)
    for n in range(1, order + 1):
        term = sp.expand((I / 2) * sum(sp.diff(term, K[j], Y[j]) for j in range(4)))
        s = sp.expand(s + term)
    return sp.expand(s)


print("=" * 78)
print("THE SECOND-ORDER BRIDGE COEFFICIENT, DECIDED BY MATCHING")
print("=" * 78)

# operator: y_0^2 partial_0^2.  KN symbol = y_0^2 (i k_0)^2 = -y_0^2 k_0^2.
op = B.op_compose(Mul(Y[0] ** 2), B.op_compose(
    {(2, 0, 0, 0): sp.Integer(1)}, {(0, 0, 0, 0): sp.Integer(1)}))
kn = sp.expand(-Y[0] ** 2 * K[0] ** 2)
ok("B0 the KN symbol of y_0^2 partial_0^2 is -y_0^2 k_0^2",
   sp.simplify(B.kn_symbol(op) - kn) == 0, "kn_symbol = %s" % B.kn_symbol(op))

# ---- match: find the Weyl symbol by INVERTING the linear map
#      {y_0^i k_0^j} -> {weyl_op(y_0^i k_0^j)}  on the operator basis
#      {y_0^p partial_0^q}, i,j,p,q in 0..2.  No symbolic coefficients enter, so
#      this is a 9x9 linear solve over the rationals.
y0, k0 = Y[0], K[0]
SYM = [y0 ** i * k0 ** j for i in (0, 1, 2) for j in (0, 1, 2)]
OPB = [(p, 0, 0, 0) for p in (0, 1, 2)]          # placeholder, replaced below
OPB = []
for q in (0, 1, 2):
    for p in (0, 1, 2):
        alpha = [0, 0, 0, 0]
        alpha[0] = q
        OPB.append((tuple(alpha), p))            # (partial_0-exponent, y_0-power)
M = [[sp.Integer(0)] * len(OPB) for _ in range(len(SYM))]
for col, sym in enumerate(SYM):
    o = weyl_op(sym)
    for row, (alpha, pw) in enumerate(OPB):
        c = o.get(alpha, 0)
        if c != 0:
            M[row][col] = sp.expand(sp.Poly(sp.expand(c), y0).coeff_monomial(y0 ** pw))
v = [sp.Integer(0)] * len(OPB)
for alpha, c in op.items():
    pw = int(sp.Poly(sp.expand(c), y0).degree())
    for row, (a2, pw2) in enumerate(OPB):
        if a2 == alpha and pw2 == pw:
            v[row] = sp.Integer(1)
cvec = sp.Matrix(M).LUsolve(sp.Matrix(v))
ok("B1 the 9x9 matching matrix is invertible, so the Weyl symbol of "
   "y_0^2 partial_0^2 is DETERMINED uniquely by matching",
   sp.Matrix(M).det() != 0, "det = %s" % sp.Matrix(M).det())
matched = sp.expand(sum(cvec[i] * SYM[i] for i in range(len(SYM))))
print("  matched sigma^w = %s" % matched)
ok("B1b the matched symbol really does reproduce the operator under weyl_op",
   all(sp.simplify(sp.expand(weyl_op(matched).get(a, 0) - op.get(a, 0))) == 0
       for a in set(list(weyl_op(matched)) + list(op))))

b0 = sp.expand(kn)
b1 = sp.expand(kn + (I / 2) * sp.diff(kn, k0, y0))
b2 = sp.expand(b1 + (I / 2) ** 2 / 2 * sp.diff(kn, k0, k0, y0, y0))
b3 = sp.expand(b2 + (I / 2) ** 3 / 6 * sp.diff(kn, k0, k0, k0, y0, y0, y0))
for tag, cand in (("order 0", b0), ("order 1", b1)):
    ctrl("B2%s the bridge truncated at %s DOES NOT reach the matched Weyl symbol "
         "(so the truncation premise really is what makes order 2 necessary here)"
         % (tag[-1], tag),
         sp.simplify(cand - matched) != 0,
         "difference = %s" % sp.simplify(sp.expand(cand - matched)))
for tag, cand in (("order 2", b2), ("order 3", b3)):
    ok("B2%s the bridge truncated at %s EQUALS the matched Weyl symbol exactly"
       % (tag[-1], tag),
       sp.simplify(cand - matched) == 0,
       "difference = %s" % sp.simplify(sp.expand(cand - matched)))

print("")
print("  the three hand routes claimed second-order coefficients; measured here:")
d2 = sp.expand(b2 - b1)
print("    bridge order-2 term        = %s" % d2)
print("    c'' with c = y_0^2 is c'' = 2, so c''/4 = %s, c''/6 = %s, -c''/4 = %s"
      % (sp.Rational(1, 2), sp.Rational(1, 3), sp.Rational(-1, 2)))

# ---- positive controls
ctrl("B3 the matching is NOT vacuous: the first-order bridge alone is NOT the "
     "Weyl symbol (the order-1 truncation fails)",
     sp.simplify(b1 - matched) != 0)
ctrl("B4 the matching is NOT vacuous: a symbol of the wrong y-degree does not "
     "reproduce the operator under weyl_op, so the solve is not over a degenerate "
     "family",
   all(sp.simplify(sp.expand(weyl_op(sp.expand(y0 * k0 ** 2)).get(a, 0)
                             - op.get(a, 0))) != 0 for a in [(2, 0, 0, 0)]))
ctrl("B5 the order-3 bridge term is genuinely zero (y_0^2 has no cubic y-part), so "
     "the series terminates at order 2 for this symbol",
     sp.simplify(b3 - b2) == 0)

# ---- and the truncation premise that makes this irrelevant for proposal 352
print("")
print("=" * 78)
print("WHY THIS DOES NOT BEAR ON PROPOSAL 352")
print("=" * 78)
th = B.std_th0()
P0, P1, ex = B.build(th, [sp.Rational(1, 2), 1, sp.Rational(3, 2), 2],
                     [-2 * Y[0] ** 2, Y[1], Y[2], Y[3]], 0)
sig1 = B.kn_symbol(P1)
L = sp.expand((sp.Matrix(K).T * (th.T * sp.diag(
    sp.Rational(1, 2), 1, sp.Rational(3, 2), 2) * th) * sp.Matrix(K))[0])
g0, gs = B.y_coefficients(sig1)
sigT = sp.expand(sig1 / L - I * sum(sp.diff(1 / L, K[j]) * gs[j] for j in range(4)))
ok("B6 grad_y^2 sigma_{P_1} = 0, so (grad_k.grad_y)^n sigma_{P_1} = 0 for n>=2 and "
   "the bridge truncates at first order for it",
   all(sp.simplify(sp.diff(sig1, Y[a], Y[b])) == 0
       for a in range(4) for b in range(4)))
ok("B7 grad_y^2 sigma_{T_1} = 0, so the bridge truncates at first order for the "
   "composition symbol too",
   all(sp.simplify(sp.diff(sigT, Y[a], Y[b])) == 0
       for a in range(4) for b in range(4)))
ctrl("B8 the truncation premise is NOT vacuous: for the y-degree-2 symbol used "
     "above it fails, which is exactly why the order-2 term was needed there",
   any(sp.simplify(sp.diff(Y[0] ** 2 * K[0] ** 2, Y[a], Y[b])) != 0
       for a in range(4) for b in range(4)))

print("")
print("=" * 78)
print("checks run : %d" % N[0])
print("failures   : %d" % len(FAILS))
for f in FAILS:
    print("   FAILED: " + f)
print("elapsed    : %.1f s" % (time.time() - T0))
print("VERDICT    : " + ("ALL PASS" if not FAILS else "FAILURES PRESENT"))
sys.exit(1 if FAILS else 0)