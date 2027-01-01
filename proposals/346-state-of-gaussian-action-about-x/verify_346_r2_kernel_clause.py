# verify_346_r2_kernel_clause.py -- proposal 346-state-of-gaussian-action-about-x, round 2.
#
# Independent confirmation of the premise of gatekeeper review-r1 Finding 1: the clause
# "with the gauge directions in its kernel" attached to the P_X weighted-Laplacian
# reduction is FALSE, and the statements that the round-2 record relies on are TRUE.
# The round-1 pack does not test this clause (review-r1: "T1 checks only c=0 and the
# reduction"); this script closes exactly that gap on the review's own concrete witness.
#
# Witness (review-r1 Finding 1, refutation C7/C3mode): 2D, theta_0^{01}=1, Darboux tuple
# X = y, u = (y^0)^4 (the review's counterexample), weights w = delta and w = (3,1).
# Conventions: gauge direction (T_y u)_k = [y^k, u]_* (the payload R5 convention; the
# corpus T_X carries an extra factor i, L2380, spanning the same space); the recorded
# S_2 operator D of appH L1362 (middle term INCLUDED); the reduced gauge-fixed operator
# P of the payload R1 (middle term removed by the background gauge term, L1366/L2341).
#
# Checks (exact polynomial arithmetic over the Moyal star product, terminating series):
#   S0  star self-tests: [y^mu, f]_* = i (theta_0 d f)^mu exactly (corpus L3713);
#       [y^l, y^k]_* = i theta_0^{lk} 1 (central, Darboux); associativity on one triple.
#   K1  gauge direction: T_y u = (0, -4i (y^0)^3) exactly (the review's value), nonzero.
#   K2  TRUE record (corpus L1365/L2358; payload R5 "it vanishes for a Darboux tuple"):
#       D_y (T_y u) = 0 exactly, for both weight sets -- gauge directions lie in the
#       kernel of the recorded S_2 operator D (middle term included).
#   K3  FALSE clause refuted: P_y (T_y u) = (0, 24i y^0) != 0 exactly, for both weight
#       sets -- the reduced operator does NOT annihilate gauge directions (on plane
#       waves the middle term acts as -L there, so P_y(T_y u) = L(q) T_y u, L(q)=q^T K_w q;
#       the plane-wave factorization D_x = L Pi is corpus L2582-2584, re-derived by the
#       gatekeeper C3mode on three witnesses; here the polynomial instance suffices).
#   K4  TRUE first clause (stays in the payload): c^{lk} = [y^l,y^k]_* - i theta_0^{lk} = 0
#       at the Darboux tuple and the c-term of P drops, so P_y = the weighted Laplacian
#       sum_l w_l ad^2_{y^l} on the witness; the central part commutes (the payload's
#       central-part drop, on the witness).
#   Teeth: K1c nonzero (no vacuous truth); K3b non-vanishing IS the refutation control;
#       M1 the middle term is exactly what annihilates the gauge direction (with it
#       dropped, D becomes the weighted Laplacian at Darboux and the kernel record fails);
#       M2 a wrong-sign mutant of the K3 value is distinguished; M3 the clause-restored
#       reading ("P_y kills gauge directions") contradicts K3a.
#
# Run from the repository root:
#   python -u -I proposals/346-state-of-gaussian-action-about-x/verify_346_r2_kernel_clause.py
# Expect: "ALL CHECKS PASS", exit 0. sympy only, no repo imports. About 20 s.
import sys
from itertools import product

import sympy as sp
from sympy import I, Matrix, diff, expand, factorial

N = [0]
FAILS = []


def ck(name, cond, detail=""):
    N[0] += 1
    print(("PASS " if cond else "FAIL ") + name + (("  " + detail) if detail else ""))
    if not cond:
        FAILS.append(name)


# ---------------------------------------------------------------- exact Moyal star product, 2D
y0, y1 = sp.symbols("y0 y1")
Y = (y0, y1)
TH = Matrix([[0, 1], [-1, 0]])          # theta_0^{01} = 1 (antisymmetric)
NMAX = 6                                 # series cap: far above any degree used below


def star(f, g):
    """f star g = sum_n (i/2)^n/n! theta^{a1 b1}...theta^{an bn} (d_a1..d_an f)(d_b1..d_bn g),
    exact and terminating for polynomials (cap NMAX). For this theta, theta^{ab} = 0 unless
    b = 1 - a, so the (a,b) double sum reduces exactly to 2^n terms per order n."""
    out = f * g
    for n in range(1, NMAX + 1):
        acc = sp.Integer(0)
        for a in product(range(2), repeat=n):
            b = tuple(1 - aj for aj in a)
            coef = sp.Integer(1)
            for j in range(n):
                coef *= TH[a[j], b[j]]
            if coef == 0:
                continue
            df = f
            for j in range(n):
                df = diff(df, Y[a[j]])
            dg = g
            for j in range(n):
                dg = diff(dg, Y[b[j]])
            acc += coef * df * dg
        if acc != 0:
            out = expand(out + (I / 2) ** n / factorial(n) * acc)
    return expand(out)


def comm(f, g):
    return expand(star(f, g) - star(g, f))


print("verify_346_r2_kernel_clause.py -- round-2 confirmation of review-r1 Finding 1")
print("sympy %s" % sp.__version__)

# ---------------------------------------------------------------- S0 star self-tests
print("\n== S0  star self-tests (exact) ==")
f = y0 ** 2 + y0 * y1
ck("S0a [y^0, f]_* = i theta_0^{01} d_1 f = i d_1 f exactly (corpus L3713)",
   expand(comm(y0, f) - I * diff(f, y1)) == 0)
ck("S0b [y^1, f]_* = i theta_0^{10} d_0 f = -i d_0 f exactly",
   expand(comm(y1, f) + I * diff(f, y0)) == 0)
ck("S0c [y^0, y^1]_* = i exactly", expand(comm(y0, y1) - I) == 0)
ck("S0d associativity (f star g) star h = f star (g star h) on one triple",
   expand(star(star(f, y0 ** 2), y1) - star(f, star(y0 ** 2, y1))) == 0)

# ---------------------------------------------------------------- operators at the Darboux tuple X = y
u = y0 ** 4                               # the review's counterexample profile
Tu = Matrix([comm(y0, u), comm(y1, u)])   # (T_y u)_k = [y^k, u]_*


def D_a(a, w):
    """Recorded S_2 operator (appH L1362), middle term INCLUDED:
    (D a)_k = sum_l w_l ([y_l,[y_l,a_k]] - [y_k,[y_l,a_l]] - 2[[y_l,y_k],a_l])."""
    res = []
    for k in range(2):
        s = sp.Integer(0)
        for l in range(2):
            t1 = comm(Y[l], comm(Y[l], a[k]))
            t2 = comm(Y[k], comm(Y[l], a[l]))
            t3 = 2 * comm(comm(Y[l], Y[k]), a[l])
            s += w[l] * (t1 - t2 - t3)
        res.append(expand(s))
    return Matrix(res)


def D_nomid_a(a, w):
    """D with the middle term DROPPED (the c-part -2[[y_l,y_k],a_l] kept): at a Darboux
    tuple the c-part vanishes, so this is the weighted Laplacian -- tooth M1."""
    res = []
    for k in range(2):
        s = sp.Integer(0)
        for l in range(2):
            t1 = comm(Y[l], comm(Y[l], a[k]))
            t3 = 2 * comm(comm(Y[l], Y[k]), a[l])
            s += w[l] * (t1 - t3)
        res.append(expand(s))
    return Matrix(res)


def P_full_a(a, w):
    """Reduced gauge-fixed operator P_y with the c-term KEPT (payload R1):
    (P a)_k = sum_l w_l ([y_l,[y_l,a_k]] - 2[c^{lk},a_l]),
    c^{lk} = [y^l,y^k]_* - i theta_0^{lk}."""
    res = []
    for k in range(2):
        s = sp.Integer(0)
        for l in range(2):
            c = expand(comm(Y[l], Y[k]) - I * TH[l, k])
            s += w[l] * (comm(Y[l], comm(Y[l], a[k])) - 2 * comm(c, a[l]))
        res.append(expand(s))
    return Matrix(res)


def P_lap_a(a, w):
    """The weighted Laplacian sum_l w_l ad^2_{y^l} applied componentwise (payload R1,
    Darboux form): (Lap a)_k = sum_l w_l [y_l,[y_l,a_k]]."""
    res = []
    for k in range(2):
        s = sp.Integer(0)
        for l in range(2):
            s += w[l] * comm(Y[l], comm(Y[l], a[k]))
        res.append(expand(s))
    return Matrix(res)


WITNESSES = [("w=delta", (1, 1)), ("w=(3,1)", (3, 1))]

print("\n== K1  the gauge direction T_y u (nonzero: no vacuous truth) ==")
ck("K1a (T_y u)_0 = [y^0,(y^0)^4]_* = 0 exactly", expand(Tu[0]) == 0)
ck("K1b (T_y u)_1 = [y^1,(y^0)^4]_* = -4i (y^0)^3 exactly (review value)",
   expand(Tu[1] - (-4 * I * y0 ** 3)) == 0, "got %s" % Tu[1])
ck("K1c tooth: T_y u != 0", Tu != Matrix([0, 0]))

for wname, w in WITNESSES:
    print("\n== K2/K3/M  witness %s, X = y, u = (y^0)^4 ==" % wname)
    DTu = D_a(Tu, w)
    ck("K2[%s] TRUE record: D_y (T_y u) = 0 exactly (gauge directions in ker D, appH L1365/L2358)" % wname,
       DTu == Matrix([0, 0]), "got %s" % (DTu.tolist(),))
    PTu = P_full_a(Tu, w)
    ck("K3a[%s] P_y (T_y u) = (0, 24i y^0) exactly (review value)" % wname,
       PTu == Matrix([0, 24 * I * y0]), "got %s" % (PTu.tolist(),))
    ck("K3b[%s] FALSE clause refuted: P_y does NOT annihilate the gauge direction" % wname,
       PTu != Matrix([0, 0]))
    ck("M2[%s] tooth: the wrong-sign mutant (0, -24i y^0) is distinguished" % wname,
       PTu != Matrix([0, -24 * I * y0]))
    ck("M1[%s] tooth: D with the middle term dropped equals the weighted Laplacian at Darboux "
       "and does NOT annihilate the gauge direction (the kernel record needs the middle term)" % wname,
       D_nomid_a(Tu, w) == P_full_a(Tu, w) and D_nomid_a(Tu, w) == P_lap_a(Tu, w)
       and P_lap_a(Tu, w) != Matrix([0, 0]),
       "D_nomid got %s" % (D_nomid_a(Tu, w).tolist(),))
    ck("M3[%s] tooth: the clause-restored claim 'P_y kills gauge directions' contradicts K3a" % wname,
       not (PTu == Matrix([0, 0])))

print("\n== K4  TRUE first clause (stays): Darboux c=0 and P_y = weighted Laplacian ==")
ck("K4a c^{lk} = [y^l,y^k]_* - i theta_0^{lk} = 0 for all l,k (Darboux tuple)",
   all(expand(comm(Y[l], Y[k]) - I * TH[l, k]) == 0 for l in range(2) for k in range(2)))
for wname, w in WITNESSES:
    ck("K4b[%s] the c-term of P drops: P_full (T_y u) = P_lap (T_y u)" % wname,
       P_full_a(Tu, w) == P_lap_a(Tu, w))
ck("K4c the central part of [y^l,y^k]_* commutes with everything on the witness "
   "(the payload's central-part drop)",
   all(expand(comm(I, g)) == 0 for g in (Tu[0], Tu[1], y0 ** 3)))

print("\n== summary ==")
print("checks: %d total, %d PASS, %d FAIL" % (N[0], N[0] - len(FAILS), len(FAILS)))
for name in FAILS:
    print("  FAILED: " + name)
if not FAILS:
    print("ALL CHECKS PASS")
    sys.exit(0)
sys.exit(1)