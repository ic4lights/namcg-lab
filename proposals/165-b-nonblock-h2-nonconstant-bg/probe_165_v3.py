# probe_165_v3.py -- diagnose the V3 Presentation-A identity mismatch:
# D = rho^2 ((2/3) R_G - tr E_v) - (2/3) rho R[G/rho] - rho^2 X  on explicit
# profiles. Prints D factored and compares candidate RHS variants (rho R[G/rho]
# coefficients, trE definitions) to find the exact residual.
import sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import sympy as sp

XS = sp.symbols("x1 x2 x3 x4", real=True)
x1, x2, x3, x4 = XS
r2 = x1 ** 2 + x2 ** 2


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


def chris(g):
    gi = g.inv()
    c = [[[sp.Integer(0)] * 4 for _ in range(4)] for _ in range(4)]
    for k in range(4):
        for i in range(4):
            for j in range(4):
                s = sp.Integer(0)
                for l in range(4):
                    s += gi[i, l] * sp.Rational(1, 2) * (
                        sp.diff(g[l, j], XS[k]) + sp.diff(g[l, k], XS[j]) - sp.diff(g[j, k], XS[l]))
                c[k][i][j] = sp.simplify(s)
    return c


def ricci(g):
    c = chris(g)
    Ric = sp.zeros(4, 4)
    for k in range(4):
        for j in range(4):
            s = sp.Integer(0)
            for i in range(4):
                s += sp.diff(c[i][k][j], XS[i]) - sp.diff(c[i][i][j], XS[k])
                for l in range(4):
                    s += c[i][k][j] * c[l][i][l] - c[l][k][j] * c[i][i][l]
            Ric[k, j] = sp.simplify(s)
    return Ric


def ric_scalar(g):
    Ric = ricci(g)
    gi = g.inv()
    return sp.simplify(sum(gi[k, j] * Ric[k, j] for k in range(4) for j in range(4)))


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


def Xform(f, bb):
    w, th = blocks(f, bb)
    return sp.simplify(sum(sp.diff(th[i, j], c) ** 2 for c in XS for i in range(4) for j in range(4)))


Fp = 1 + r2 / 4 + r2 ** 2 / 40
Bp = 1 + sp.Rational(1, 3) * sp.cos(x3) + sp.Rational(1, 5) * sp.cos(2 * x4)
G = metric(Fp, Bp)
rho = Fp * Bp
Bs = Bmat(Fp, Bp)
gi = G.inv()
trBB = sp.simplify(sum(gi[s, q] * (Bs[s] * Bs[q]).trace() for s in range(4) for q in range(4)))
ln = sp.log(Fp * Bp)
trEv = sp.simplify(-2 * boxG(G, ln, rho ** 2) + normsq(G, ln) + trBB)
RGs = ric_scalar(G)
gRm = sp.zeros(4, 4)
gRm[0, 0] = gRm[1, 1] = Fp / Bp
gRm[2, 2] = gRm[3, 3] = Bp / Fp
RgR = ric_scalar(gRm)
Xf = Xform(Fp, Bp)
lhs = sp.simplify(rho ** 2 * (sp.Rational(2, 3) * RGs - trEv))
rhs = sp.simplify(sp.Rational(2, 3) * rho * RgR + rho ** 2 * Xf)
D = sp.factor(sp.simplify(lhs - rhs))
print("D = lhs - rhs:")
sp.pprint(D)
# candidate residuals
print("D / (rho^2 * Xf):", sp.simplify(D / (rho ** 2 * Xf)))
print("D / rho^2:", sp.simplify(D / rho ** 2))
print("(2/3 R_G - trEv) - (2/3) R[g/rho] / 1 , diff:", sp.simplify((sp.Rational(2, 3) * RGs - trEv) - sp.Rational(2, 3) * RgR))
print("trEv vs 4*Es+trBB ok:", sp.simplify(trEv - (-2 * boxG(G, ln, rho ** 2) + normsq(G, ln) + trBB)) == 0)
# alternative: E without |d ln rho|^2 term, or R_G coefficient variants
Es = sp.simplify(-2 * boxG(G, ln, rho ** 2) + normsq(G, ln))
for tag, e in [("trEv", trEv), ("Es", Es), ("Es+trBB", Es + trBB), ("trEv-4Es", trEv - 4 * Es)]:
    l = sp.simplify(rho ** 2 * (sp.Rational(2, 3) * RGs - e))
    print("variant", tag, " D2 =", sp.factor(sp.simplify(l - rhs)))
print("PROBE V3 DONE")
