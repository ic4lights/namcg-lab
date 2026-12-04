# pretest3_165_v9.py -- pin the general-symbolic V9 closed form using the ACTUAL
# derivative atom present in n9g (Subs(Derivative(Q(xi),xi),xi,r2) form): test
# n9g == 2 x2 (atom)/(B F). Profile side already pinned True in pretest2.
import sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import sympy as sp

XS = sp.symbols("x1 x2 x3 x4", real=True)
x1, x2, x3, x4 = XS
t = sp.symbols("t", real=True)
r2 = x1 ** 2 + x2 ** 2


def blocks(f, bb):
    w = sp.zeros(4, 4)
    w[0, 1], w[1, 0] = -f, f
    w[2, 3], w[3, 2] = -bb, bb
    return w, w.inv()


def nijc(th, a, b, c):
    N = sp.Integer(0)
    for p_, q_, r_ in ((a, b, c), (b, c, a), (c, a, b)):
        for m in range(4):
            N += th[p_, m] * sp.diff(th[q_, r_], XS[m])
    return sp.simplify(N)


F = sp.Function("F")(r2)
B = sp.Function("B")(x3, x4)
Q = sp.Function("Q")(r2)
wgt, thgt = blocks(F * (1 + t * Q), B * (1 - t * Q))
n9g = sp.simplify(sp.diff(nijc(thgt, 0, 2, 3), t).subs(t, 0))
at = sorted(n9g.atoms(sp.Subs), key=str)
print("n9g Subs atoms:", len(at))
tgt = 2 * x2 * at[0] / (B * F)
print("V9 general n9g == 2 x2 (dQ atom)/(B F):", sp.simplify(n9g - tgt) == 0)
tgt2 = 2 * x2 * at[0] / (B * F ** 2)
print("V9 general n9g == 2 x2 (dQ atom)/(B F^2):", sp.simplify(n9g - tgt2) == 0)
print("PRETEST3 DONE")
