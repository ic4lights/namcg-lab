# pretest2_165_v9.py -- confirm the exact closed form of the first-order Schouten
# component of the path: n9 = 2 x2 Q'(r2)/(B F) (F to the FIRST power; the pretest
# factorization shows the F^2 guess was off by one power).
import sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import sympy as sp

XS = sp.symbols("x1 x2 x3 x4", real=True)
x1, x2, x3, x4 = XS
t = sp.symbols("t", real=True)
r2 = x1 ** 2 + x2 ** 2
u = sp.symbols("u", real=True)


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


Bp = 1 + sp.Rational(1, 3) * sp.cos(x3) + sp.Rational(1, 5) * sp.cos(2 * x4)
Fp = 1 + r2 / 4 + r2 ** 2 / 40
Qp = 1 + sp.Rational(1, 7) * r2
wpp, thpp = blocks(Fp * (1 + t * Qp), Bp * (1 - t * Qp))
n9 = sp.simplify(sp.diff(nijc(thpp, 0, 2, 3), t).subs(t, 0))
print("V9 profile n9 - 2 x2 (1/7)/(Bp Fp) == 0 :", sp.simplify(n9 - 2 * x2 * sp.Rational(1, 7) / (Bp * Fp)) == 0)
print("V9 profile n9 - 2 x2 (1/7)/(Bp Fp^2) == 0:", sp.simplify(n9 - 2 * x2 * sp.Rational(1, 7) / (Bp * Fp ** 2)) == 0)

F = sp.Function("F")(r2)
B = sp.Function("B")(x3, x4)
Q = sp.Function("Q")(r2)
wgt, thgt = blocks(F * (1 + t * Q), B * (1 - t * Q))
n9g = sp.simplify(sp.diff(nijc(thgt, 0, 2, 3), t).subs(t, 0))
tgtg = 2 * x2 * sp.Subs(sp.Derivative(Q, u), u, r2) / (B * F)
print("V9 general n9 - 2 x2 Q'(r2)/(B F) == 0 :", sp.simplify(n9g - tgtg) == 0)
print("PRETEST2 DONE")
