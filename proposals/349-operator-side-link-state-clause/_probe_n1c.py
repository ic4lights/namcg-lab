# Probe: measure the N1c grid integrals at several resolutions and the N4c
# Q_vv counts for two translation vectors, so the assertions in group N are
# set from measurement rather than guessed.  Deleted after use.
import sympy as sp
import numpy as np
from itertools import product as iproduct

Y = [sp.Symbol("y%d" % i) for i in range(4)]
yv = sp.Matrix(Y)
I = sp.I


def std_th0():
    th = sp.zeros(4, 4)
    th[0, 1] = 1
    th[1, 0] = -1
    th[2, 3] = 1
    th[3, 2] = -1
    return th


THR = std_th0()


def moyal(f, g, th, nmax):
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
                if df == 0 or dg == 0:
                    continue
                s += coef * c * df * dg
    return sp.expand(s)


star = lambda f, g, nm: sp.expand(moyal(f, g, THR, nm) - moyal(g, f, THR, nm))


def pdeg(f):
    f = sp.expand(f)
    return -1 if f == 0 else sp.Poly(f, *Y).total_degree()


Cls = [sp.Matrix([[2, sp.Rational(1, 2), 0, 0], [sp.Rational(1, 2), -1, 0, sp.Rational(1, 3)],
                  [0, 0, sp.Rational(3, 2), sp.Rational(-1, 4)], [0, sp.Rational(1, 3), sp.Rational(-1, 4), 1]]),
       sp.Matrix([[1, 0, sp.Rational(1, 2), 0], [0, sp.Rational(-1, 2), 0, sp.Rational(1, 4)],
                  [sp.Rational(1, 2), 0, 2, sp.Rational(-1, 3)], [0, sp.Rational(1, 4), sp.Rational(-1, 3), sp.Rational(1, 2)]]),
       sp.Matrix([[-1, sp.Rational(1, 3), 0, sp.Rational(1, 2)], [sp.Rational(1, 3), 2, sp.Rational(-1, 4), 0],
                  [0, sp.Rational(-1, 4), sp.Rational(1, 2), sp.Rational(1, 3)], [sp.Rational(1, 2), 0, sp.Rational(1, 3), -2]]),
       sp.Matrix([[sp.Rational(1, 2), sp.Rational(-1, 4), 1, 0], [sp.Rational(-1, 4), 1, sp.Rational(1, 3), sp.Rational(-1, 2)],
                  [1, sp.Rational(1, 3), -1, sp.Rational(1, 4)], [0, sp.Rational(-1, 2), sp.Rational(1, 4), sp.Rational(3, 2)]])]
aq = sp.Matrix([sp.Rational(1, 2) * (yv.T * Cls[i] * yv)[0] for i in range(4)])
Wq = [sp.Rational(1, 2), 1, sp.Rational(3, 2), 2]
Aq = -THR * aq
Fq = sp.Matrix(4, 4, lambda m, n: sp.diff(Aq[n], Y[m]) - sp.diff(Aq[m], Y[n]))
sandq = sp.expand(THR.T * Fq * THR)


def p1_action(f, nm=2):
    out = sp.Integer(0)
    for l in range(4):
        out += Wq[l] * (star(Y[l], star(aq[l], f, nm), 1) + star(aq[l], star(Y[l], f, 1), nm))
        out += -2 * I * Wq[l] * star(sandq[l, 3], f, nm)
    return sp.expand(out)


AA = sp.Matrix(4, 4, lambda l, k: star(aq[l], aq[k], 2))


def p2_action(f, nm=2):
    out = sp.Integer(0)
    for l in range(4):
        out += Wq[l] * star(aq[l], star(aq[l], f, nm), nm)
        out -= 2 * Wq[l] * star(AA[l, 3], f, nm)
    return sp.expand(out)


def diff_coeffs(P, nm=2):
    s = sp.expand(P(sp.Integer(1), nm))
    r = [sp.expand(P(Y[b], nm) - Y[b] * s) for b in range(4)]
    q = sp.Matrix(4, 4, lambda b, n: sp.Rational(1, 2) * sp.expand(
        P(Y[b] * Y[n], nm) - Y[b] * P(Y[n], nm) - Y[n] * P(Y[b], nm) + Y[b] * Y[n] * s))
    return [[q[b, n] for n in range(4)] for b in range(4)], r, s


def diff_apply(q, r, s, f):
    out = s * f
    for b in range(4):
        out += r[b] * sp.diff(f, Y[b])
    for b in range(4):
        for n in range(4):
            out += q[b][n] * sp.diff(f, Y[b], Y[n])
    return sp.expand(out)


def dv_coeffs(q, r, v):
    gq = [[sp.expand(sum(sp.diff(q[b][n], Y[mu]) * v[mu] for mu in range(4)))
           for n in range(4)] for b in range(4)]
    gr = [sp.expand(sum(sp.diff(r[b], Y[mu]) * v[mu] for mu in range(4))) for b in range(4)]
    return gq, gr


def dv_apply(gq, gr, f):
    out = sum(gr[b] * sp.diff(f, Y[b]) for b in range(4))
    for b in range(4):
        for n in range(4):
            out += gq[b][n] * sp.diff(f, Y[b], Y[n])
    return sp.expand(out)


q1, r1, s1 = diff_coeffs(p1_action)
q2, r2, s2 = diff_coeffs(p2_action)

print("=== sp.Integer of a Rational ===")
V = [sp.Rational(1, 3), sp.Rational(-1, 2), sp.Rational(2, 5), 1]
try:
    print("  sp.Integer(Rational(1,3)) =", sp.Integer(V[0]))
except Exception as e:
    print("  sp.Integer(Rational(1,3)) RAISES:", type(e).__name__, e)
print("  V =", V)

print("")
print("=== N1c grid integrals, domain [-R,R), several spacings ===")
phS = (sum(Y[i] ** 2 for i in range(4)) - 4) * sp.exp(-sp.Rational(1, 2) * sum(Y[i] ** 2 for i in range(4)))
gB = sp.exp(-sp.Rational(1, 2) * sum(Y[i] ** 2 for i in range(4)))


def probe(vvec, R, st):
    Vi = [sp.Integer(x) for x in vvec]
    gq, gr = dv_coeffs(q1, r1, Vi)
    exprs = {"P_1 phi (witness)": diff_apply(q1, r1, s1, phS),
             "D_v phi (witness)": dv_apply(gq, gr, phS),
             "P_1 phi (bare)": diff_apply(q1, r1, s1, gB),
             "D_v phi (bare)": dv_apply(gq, gr, gB),
             "phi (bare)": gB}
    n = int(round(2 * R / st))
    ax = np.arange(-R, R, st)
    if len(ax) != n:
        ax = np.linspace(-R, R - st, n)
    g = np.meshgrid(*([ax] * 4), indexing="ij")
    res = {}
    for k, ex in exprs.items():
        fl = sp.lambdify(Y, ex, "numpy")
        h = np.asarray(fl(*g), dtype=float)
        d0 = float(np.sum(h)) * st ** 4
        ax2 = np.arange(-R + st / 2, R, st)
        g2 = np.meshgrid(*([ax2] * 4), indexing="ij")
        h2 = np.asarray(fl(*g2), dtype=float)
        d1 = float(np.sum(h2)) * st ** 4
        m = float(np.sum(np.abs(h))) * st ** 4
        res[k] = (abs(d0) / m, abs(d1) / m, abs(d0 - d1) / m)
    return res, n


for vtag, vv in (("V=(1/3,-1/2,2/5,1)", V), ("Vi=(1,1,-1,1)", [1, 1, -1, 1])):
    for R, st in ((12.0, 1.0), (12.0, 1.5), (8.0, 1.0), (8.0, 0.5), (6.0, 0.5)):
        res, n = probe(vv, R, st)
        print("  v=%-20s R=%4.1f st=%.2f n=%2d (%d^4 pts)" % (vtag, R, st, n, n ** 4))
        for k, (a, b, c) in res.items():
            print("      %-20s |int|/L1 %.3e   shifted %.3e   route %.3e" % (k, a, b, c))

print("")
print("=== N4c Q_vv counts for two vectors ===")


def d2(q, v):
    return [[sp.expand(sum(v[mu] * v[nu] * sp.diff(q[b][n], Y[mu], Y[nu])
                           for mu in range(4) for nu in range(4)))
             for n in range(4)] for b in range(4)]


al = [sp.Rational(1, 3), sp.Rational(-2, 5), sp.Rational(1, 7), sp.Rational(3, 2), sp.Rational(-1, 4)]
ak = [sp.Rational(-1, 2), sp.Rational(2, 3), sp.Rational(-3, 4), sp.Rational(1, 5), sp.Rational(2, 7)]
affsym = lambda c: c[4] + sum(c[i] * Y[i] for i in range(4))
aAff = sp.Matrix([affsym(al), affsym(ak),
                  affsym([sp.Rational(1, 6), 0, sp.Rational(1, 8), 0, sp.Rational(1, 9)]),
                  affsym([0, sp.Rational(-1, 6), 0, sp.Rational(1, 8), sp.Rational(1, 10)])])
AAaff = sp.Matrix(4, 4, lambda l, k: star(aAff[l], aAff[k], 2))
AAffM = -THR * aAff
FAff = sp.Matrix(4, 4, lambda m, n: sp.diff(AAffM[n], Y[m]) - sp.diff(AAffM[m], Y[n]))
sandAff = sp.expand(THR.T * FAff * THR)


def p2_aff(f, nm=2):
    out = sp.Integer(0)
    for l in range(4):
        out += Wq[l] * star(aAff[l], star(aAff[l], f, nm), nm)
        out -= 2 * Wq[l] * star(AAaff[l, 3], f, nm)
    return sp.expand(out)


q2a, r2a, s2a = diff_coeffs(p2_aff, 2)
for vtag, vv in (("Vi=(1,1,-1,1)", [sp.Integer(1), sp.Integer(1), sp.Integer(-1), sp.Integer(1)]),
                 ("V=(1/3,-1/2,2/5,1)", V)):
    Q2 = d2(q2, vv)
    QA = d2(q2a, vv)
    nz2 = sum(1 for b in range(4) for n in range(4) if Q2[b][n] != 0)
    nzA = sum(1 for b in range(4) for n in range(4) if QA[b][n] != 0)
    print("  %-20s quadratic %2d/16 nonzero deg %s | affine %2d/16 nonzero deg %s"
          % (vtag, nz2, sorted({pdeg(Q2[b][n]) for b in range(4) for n in range(4)}),
             nzA, sorted({pdeg(QA[b][n]) for b in range(4) for n in range(4)})))