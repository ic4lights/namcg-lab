# pretest_165_v89.py -- atom-form pretest for the V8 (box-perp identity) and
# V9a (path first-order Schouten) checks before patching verify_165_r1.py.
# Confirms sympy Subs/Derivative atom forms match the pinned closed forms on
# BOTH the general symbolic profiles and the explicit profile family.
import sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import sympy as sp

XS = sp.symbols("x1 x2 x3 x4", real=True)
x1, x2, x3, x4 = XS
t = sp.symbols("t", real=True)
r2 = x1 ** 2 + x2 ** 2
u = sp.symbols("u", real=True)
Fs = sp.Function("F")(u)
dFs = sp.diff(Fs, u)


def blocks(f, bb):
    w = sp.zeros(4, 4)
    w[0, 1], w[1, 0] = -f, f
    w[2, 3], w[3, 2] = -bb, bb
    return w, w.inv()


def metric(f, bb):
    G = sp.zeros(4, 4)
    G[0, 0] = G[1, 1] = f ** 2
    G[2, 2] = G[3, 3] = bb ** 2
    return G


def boxP(g, phi, sqG):
    gi = g.inv()
    s = sp.Integer(0)
    for mu in (0, 1):
        for nu in (0, 1):
            s += sp.diff(sqG * gi[mu, nu] * sp.diff(phi, XS[nu]), XS[mu])
    return sp.simplify(s / sqG)


def nijcomp(th, a, b, c):
    N = sp.Integer(0)
    for p_, q_, r_ in ((a, b, c), (b, c, a), (c, a, b)):
        for m in range(4):
            N += th[p_, m] * sp.diff(th[q_, r_], XS[m])
    return sp.simplify(N)


# ---- general symbolic side (matches verify's F, B, Q atoms)
F = sp.Function("F")(r2)
B = sp.Function("B")(x3, x4)
Q = sp.Function("Q")(r2)
G = metric(F, B)
boxPs = sp.simplify(boxP(G, sp.log(F * B), (F * B) ** 2).subs({x1: 0, x2: 0}))
tgt = 4 * dFs.subs(u, 0) / Fs.subs(u, 0) ** 3
print("V8 general boxP|sum ="); sp.pprint(boxPs)
print("V8 general target  ="); sp.pprint(tgt)
print("V8 general diff zero:", sp.simplify(boxPs - tgt) == 0)

Fp = 1 + r2 / 4 + r2 ** 2 / 40
Bp = 1 + sp.Rational(1, 3) * sp.cos(x3) + sp.Rational(1, 5) * sp.cos(2 * x4)
Qp = 1 + sp.Rational(1, 7) * r2
boxPp = sp.simplify(boxP(metric(Fp, Bp), sp.log(Fp * Bp), (Fp * Bp) ** 2).subs({x1: 0, x2: 0}))
print("V8 profile boxP|sum =", boxPp, "(expect 1: 4*(1/4)/1^3)")
print("V8 profile diff zero:", sp.simplify(boxPp - 1) == 0)

# ---- V9a: first-order Schouten of the profile path vs 2 x2 Q'/(B F^2)
wpp, thpp = blocks(Fp * (1 + t * Qp), Bp * (1 - t * Qp))
n9 = sp.simplify(sp.diff(nijcomp(thpp, 0, 2, 3), t).subs(t, 0))
tgt9 = 2 * x2 * sp.Rational(1, 7) / (Bp * Fp ** 2)  # Qp = 1 + r2/7
print("V9a n9 ="); sp.pprint(sp.factor(n9))
print("V9a diff zero:", sp.simplify(n9 - tgt9) == 0)

# general-symbolic n9 sign/form (probe said 2 x2 Q'(r2)/(B F^2))
wgt, thgt = blocks(F * (1 + t * Q), B * (1 - t * Q))
n9g = sp.simplify(sp.diff(nijcomp(thgt, 0, 2, 3), t).subs(t, 0))
print("V9a general n9 ="); sp.pprint(sp.factor(n9g))
print("V9a general n9 structurally nonzero:", sp.simplify(n9g) != 0)

# ---- V9b: constant-q path Poisson for all t (general F,B)
wqc, thqc = blocks(F * (1 + t * sp.Symbol("q")), B * (1 - t * sp.Symbol("q")))
print("V9b const-q path all SN zero:", nijcomp(thqc, 0, 1, 2) == 0 and nijcomp(thqc, 0, 1, 3) == 0
      and nijcomp(thqc, 0, 2, 3) == 0 and nijcomp(thqc, 1, 2, 3) == 0)

# ---- V10 form: F-const profile density t-derivative, zero at t=0, nonzero at t=1
def Bmat(f, bb):
    w, th = blocks(f, bb)
    out = []
    for sig in range(4):
        M = sp.zeros(4, 4)
        for mu in range(4):
            for nu in range(4):
                e = sp.Integer(0)
                for rr in range(4):
                    e += th[rr, sig] * sp.diff(w[mu, nu], XS[rr])
                M[mu, nu] = sp.simplify(e)
        out.append(M)
    return out


def boxG(g, phi, sqG):
    gi = g.inv()
    s = sp.Integer(0)
    for mu in range(4):
        for nu in range(4):
            s += sp.diff(sqG * gi[mu, nu] * sp.diff(phi, XS[nu]), XS[mu])
    return sp.simplify(s / sqG)


def normsq(g, phi):
    gi = g.inv()
    return sp.simplify(sum(gi[mu, nu] * sp.diff(phi, XS[mu]) * sp.diff(phi, XS[nu])
                            for mu in range(4) for nu in range(4)))


def trEv(f, bb):
    Gm = metric(f, bb)
    rho = f * bb
    ln = sp.log(f) + sp.log(bb)
    Bs = Bmat(f, bb)
    gi = Gm.inv()
    trBB = sp.simplify(sum(gi[s, q] * (Bs[s] * Bs[q]).trace() for s in range(4) for q in range(4)))
    return sp.simplify(-2 * boxG(Gm, ln, rho ** 2) + normsq(Gm, ln) + trBB)


Fc2 = sp.Symbol("Fc2", positive=True)
btp = Bp * (1 - t * Qp)
EV10 = trEv(Fc2 * (1 + t * Qp), btp)
dJ10 = sp.simplify(sp.diff(sp.simplify(btp ** 2 * EV10).subs({x1: 0, x2: 0}), t))
print("V10 dJ10 at t=0 zero:", sp.simplify(dJ10.subs(t, 0)) == 0)
v = dJ10.subs({t: sp.Rational(7, 10), x3: sp.Rational(4, 5), x4: sp.Rational(17, 10)}).evalf()
print("V10 dJ10 sample at t=0.7 (must be nonzero):", v)
print("PRETEST DONE")
