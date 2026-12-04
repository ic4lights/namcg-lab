# probe_Rraw.py -- T4/T2 with R[g_rho] computed DIRECTLY (raw 4D Christoffel, sm=identity)
# instead of the wrong product/Liouville surrogate (g_rho is doubly warped: A=f/b on the
# 12-block depends on x12 only, C=b/f on 34 on x34, but the FULL 4D Ricci of g_rho has
# warp cross terms the surrogate drops). Trusted RG (verified vs corrected 4D ricci at
# 1e-17 in probe_ricci) + fixed boxR/nR/E. Expect T4raw,T2raw ~ 1e-30; surrogate-vs-raw
# difference = the missing warp cross term, recorded.
import time, sympy as sp, mpmath as mp
mp.mp.dps = 40
T0 = time.time()
def log(s):
    print("%.1fs %s" % (time.time() - T0, s), flush=True)
x1, x2, x3, x4 = sp.symbols("x1 x2 x3 x4", real=True)
XS = (x1, x2, x3, x4)
r2 = x1 ** 2 + x2 ** 2
Fp = 1 + r2 / 4 + r2 ** 2 / 40
Bp = 1 + sp.cos(x3) / 3 + sp.cos(2 * x4) / 5
Fex = sp.exp(r2 / 7) + r2 ** 3 / 50 + sp.sin(r2) / 9
Bex = 1 + sp.cos(x3) / 3 + sp.cos(2 * x4) / 5
PTS = [(0.71, 1.13, 0.37, 1.91), (-1.21, 0.53, 2.37, 0.13),
       (0.31, -0.87, 1.13, 4.21), (1.97, 0.79, 3.31, 2.13)]


def chris_raw(g):
    n = 4
    gi = g.inv()
    c = [[[sp.Integer(0)] * n for _ in range(n)] for _ in range(n)]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                s = sp.Integer(0)
                for l in range(n):
                    s += gi[i, l] * sp.Rational(1, 2) * (
                        sp.diff(g[l, j], XS[k]) + sp.diff(g[l, k], XS[j]) - sp.diff(g[j, k], XS[l]))
                c[k][i][j] = s
    return c


def ric_scalar_raw(g):
    c = chris_raw(g)
    Ric = sp.zeros(4, 4)
    for k in range(4):
        for j in range(4):
            s = sp.Integer(0)
            for i in range(4):
                s += sp.diff(c[j][i][k], XS[i]) - sp.diff(c[j][i][i], XS[k])
                for l in range(4):
                    s += c[j][i][k] * c[l][l][i] - c[i][l][k] * c[l][i][j]
            Ric[k, j] = s
    gi = g.inv()
    return sum(gi[k, j] * Ric[k, j] for k in range(4) for j in range(4))


def gz(diag):
    G = sp.zeros(4, 4)
    for i in range(4):
        G[i, i] = diag[i]
    return G


d2 = lambda e: sum(sp.diff(e, v, 2) for v in (x1, x2))
d4 = lambda e: sum(sp.diff(e, v, 2) for v in (x3, x4))
for tag, F_, B_ in [("Fp,Bp", Fp, Bp), ("Fex,Bex", Fex, Bex)]:
    log("=== %s ===" % tag)
    rho = F_ * B_
    lnf, lnb, lnr = sp.log(F_), sp.log(B_), sp.log(rho)
    RG = -2 * d2(lnf) / F_ ** 2 - 2 * d4(lnb) / B_ ** 2       # trusted, verified 1e-17
    Rsurr = -(B_ / F_) * d2(lnf) - (F_ / B_) * d4(lnb)        # WRONG surrogate
    gGm = gz([F_ ** 2, F_ ** 2, B_ ** 2, B_ ** 2])
    RrawG = ric_scalar_raw(gGm)
    log("  R[G] raw vs trusted: %s" % " ".join(
        "%.1e" % abs(sp.lambdify(list(XS), sp.Abs(RrawG - RG), "mpmath")(*p)) for p in PTS))
    gR = gz([F_ / B_, F_ / B_, B_ / F_, B_ / F_])
    Rraw = ric_scalar_raw(gR)
    log("  R[g_rho] raw done")
    gF12 = sum(sp.diff(lnf, v) * sp.diff(lnr, v) for v in (x1, x2))
    gB34 = sum(sp.diff(lnb, v) * sp.diff(lnr, v) for v in (x3, x4))
    boxR = (B_ / F_) * (d2(lnr) - gF12) + (F_ / B_) * (d4(lnr) - gB34)
    nR = (B_ / F_) * sum(sp.diff(lnr, v) ** 2 for v in (x1, x2)) \
         + (F_ / B_) * sum(sp.diff(lnr, v) ** 2 for v in (x3, x4))
    boxGd = d2(lnr) / F_ ** 2 + d4(lnr) / B_ ** 2
    nGd = sum(sp.diff(lnr, v) ** 2 for v in (x1, x2)) / F_ ** 2 \
          + sum(sp.diff(lnr, v) ** 2 for v in (x3, x4)) / B_ ** 2
    E = -sp.Rational(1, 2) * boxGd + sp.Rational(1, 4) * nGd
    T4 = RG - (Rraw - 3 * boxR - sp.Rational(3, 2) * nR) / rho
    T2 = rho ** 2 * (RG / 6 - E) - rho * Rraw / 6
    T2s = rho ** 2 * (RG / 6 - E) - rho * Rsurr / 6
    Tc = Rraw - Rsurr
    for nm, ex in [("T4 raw-Rrho", T4), ("T2 raw-Rrho", T2),
                   ("T2 surrogate (expected nonzero)", T2s),
                   ("warp cross = Rraw - surrogate", Tc)]:
        fn = sp.lambdify(list(XS), ex, "mpmath")
        log("  %s abs: %s" % (nm, " ".join("%.2e" % abs(fn(*p)) for p in PTS)))
log("RRAW DONE")
