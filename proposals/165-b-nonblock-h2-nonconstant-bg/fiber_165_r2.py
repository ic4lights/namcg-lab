# fiber_165_r2.py -- item 165 round 2, finding 1 (gatekeeper review-r1). BOUNDED
# rework (review-r1 finding 3(iii)): curvature-bearing exact checks run on the
# generic 2-jet polynomial profiles FP = F0 + F1 r^2 + F2 r^4, BP = generic
# quadratic in (x3,x4) with SYMBOLIC coefficients (each residual is rational in
# finitely many jet components of (F,b), and the 2-jet of (FP,BP) spans the
# generic jet, so an exact symbolic zero proves the identity for all smooth
# profiles); transcendental-profile checks are NUMERIC (mpmath) with helper
# simplification switched to expand. No Matrix.norm(), no factored residual
# prints. Reproduces the finding-1 retraction: under the pairing of the recorded
# Presentation A identity (tr(B_sigma B^sigma) with the coordinate index
# contracted by G^{-1} -- the pairing the manuscript's E = nabla omega + omega
# omega uses), the fibre identity  X = -tr(B_sigma B^sigma)  HOLDS exactly on
# the radial nonconstant block class. Checks:
#   W0  the DELTA-contraction (r1 V2's object) is NOT -X (category error located);
#   W1  G-pairing tr(B B) + X = 0 EXACTLY, general F(r^2), b(x3,x4) (simplify;
#       first-derivative object, the r1-completed call pattern);
#   W1n numeric point evaluation of the same on explicit profiles at asymmetric
#       off-Sigma points (protects against a simplify artifact in either direction);
#   W2  tr E_v = 4 E_s + trBB(G) exactly on general profiles (r1 split, re-run);
#   W3  scalar identity sqrt|G|(1/6 R_G - E_s) = (1/6) rho R[g_rho]: NUMERIC at 4
#       asymmetric points on transcendental profiles with the CORRECTED 4D Ricci in
#       RAW mode (r2; 2-jet exact curvature check not feasible, see W3 NOTE);
#   W4  full recorded identity sqrt|G| tr(1/6 R_G - E_v) = (4/6) rho R[g_rho] +
#       rho^2 X: NUMERIC at the same points, same raw curvature, subexpressions
#       built once (W1+W2+W3 give the algebra; the identity is checked directly).
# Run from repo root:
#   python -I -u proposals/165-b-nonblock-h2-nonconstant-bg/fiber_165_r2.py
# Invariants: "W0 done".."W4 done", "CONTROLS fired=N dead=0", "FIBER165 PASS".
import time
import sympy as sp

T0 = time.time()
PASS = 0
FAIL = 0
FIRED = 0
DEAD = 0
XS = sp.symbols("x1 x2 x3 x4", real=True)
x1, x2, x3, x4 = XS
r2 = x1 ** 2 + x2 ** 2
u = sp.symbols("u", real=True)
F0, F1, F2 = sp.symbols("F0 F1 F2", positive=True)
C00 = sp.symbols("C00", positive=True)
C10, C01, C20, C11, C02 = sp.symbols("C10 C01 C20 C11 C02", real=True)
FP = F0 + F1 * r2 + F2 * r2 ** 2
BP = C00 + C10 * x3 + C01 * x4 + C20 * x3 ** 2 + C11 * x3 * x4 + C02 * x4 ** 2
Bex = 1 + sp.Rational(1, 3) * sp.cos(x3) + sp.Rational(1, 5) * sp.cos(2 * x4)
Fex = sp.exp(r2 / 7) + r2 ** 3 / 50 + sp.sin(r2) / 9
PTS = [(0.71, 1.13, 0.37, 1.91), (-1.21, 0.53, 2.37, 0.13),
       (0.31, -0.87, 1.13, 4.21), (1.97, 0.79, 3.31, 2.13)]


def stamp(n):
    print("TIME %-8s %7.1fs" % (n, time.time() - T0), flush=True)


def chk(name, cond):
    global PASS, FAIL
    if cond:
        PASS += 1
        print("  ok: " + name, flush=True)
    else:
        FAIL += 1
        print("FAIL: " + name, flush=True)


def ctrl(name, fired):
    global FIRED, DEAD
    if fired:
        FIRED += 1
        print("  control FIRED: " + name, flush=True)
    else:
        DEAD += 1
        print("DEAD CONTROL: " + name, flush=True)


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


def chris(g, sm=sp.simplify):
    gi = g.inv()
    c = [[[sp.Integer(0)] * 4 for _ in range(4)] for _ in range(4)]
    for k in range(4):
        for i in range(4):
            for j in range(4):
                s = sp.Integer(0)
                for l in range(4):
                    s += gi[i, l] * sp.Rational(1, 2) * (
                        sp.diff(g[l, j], XS[k]) + sp.diff(g[l, k], XS[j]) - sp.diff(g[j, k], XS[l]))
                c[k][i][j] = sm(s)
    return c


def ricci(g, c=None, sm=sp.simplify):
    if c is None:
        c = chris(g, sm=sm)
    Ric = sp.zeros(4, 4)
    for k in range(4):
        for j in range(4):
            s = sp.Integer(0)
            for i in range(4):
                s += sp.diff(c[j][i][k], XS[i]) - sp.diff(c[j][i][i], XS[k])
                for l in range(4):
                    s += c[j][i][k] * c[l][l][i] - c[i][l][k] * c[l][i][j]
            Ric[k, j] = sm(s)
    return Ric, c


def ric_scalar(g, sm=sp.simplify):
    Ric, c = ricci(g, sm=sm)
    gi = g.inv()
    return sm(sum(gi[k, j] * Ric[k, j] for k in range(4) for j in range(4)))


def Bmat(f, bb, sm=sp.simplify):
    w, th = blocks(f, bb)
    out = []
    for sig in range(4):
        M = sp.zeros(4, 4)
        for mu in range(4):
            for nu in range(4):
                e = sp.Integer(0)
                for rr in range(4):
                    e += th[rr, sig] * sp.diff(w[mu, nu], XS[rr])
                M[mu, nu] = sm(e)
        out.append(M)
    return out


def boxG(g, phi, sqG, sm=sp.simplify):
    gi = g.inv()
    s = sp.Integer(0)
    for mu in range(4):
        for nu in range(4):
            s += sp.diff(sqG * gi[mu, nu] * sp.diff(phi, XS[nu]), XS[mu])
    return sm(s / sqG)


def normsq(g, phi, sm=sp.simplify):
    gi = g.inv()
    return sm(sum(gi[mu, nu] * sp.diff(phi, XS[mu]) * sp.diff(phi, XS[nu])
                  for mu in range(4) for nu in range(4)))


def trBB_G(f, bb, sm=sp.simplify):
    """tr(B_sigma B^sigma): fibre trace, coordinate index paired by G^{-1}."""
    G = metric(f, bb)
    Bs = Bmat(f, bb, sm=sm)
    gi = G.inv()
    return sm(sum(gi[s, q] * (Bs[s] * Bs[q]).trace() for s in range(4) for q in range(4)))


def trBB_D(f, bb, sm=sp.simplify):
    """The DELTA-contraction: r1 V2's object (not the identity's pairing)."""
    Bs = Bmat(f, bb, sm=sm)
    return sm(sum((Bs[q] * Bs[q]).trace() for q in range(4)))


def Xform(f, bb, sm=sp.simplify):
    w, th = blocks(f, bb)
    return sm(sum(sp.diff(th[i, j], c) ** 2 for c in XS for i in range(4) for j in range(4)))


def Esform(f, bb, sm=sp.simplify):
    """E_s = -1/2 box_G ln rho + 1/4 |d ln rho|^2_G, L3324-3325."""
    G = metric(f, bb)
    ln = sp.log(f) + sp.log(bb)
    return sm(-sp.Rational(1, 2) * boxG(G, ln, (f * bb) ** 2, sm=sm)
              + sp.Rational(1, 4) * normsq(G, ln, sm=sm))


F = sp.Function("F")(r2)
B = sp.Function("B")(x3, x4)
G = metric(F, B)
Xf = Xform(F, B)

# ---------------------------------------------------------------- W0 category error located
stamp("W0")
dG = sp.simplify(trBB_G(F, B) + Xf)          # the true object
dD = sp.simplify(trBB_D(F, B) + Xf)          # r1 V2's delta-contraction object
chk("W0 delta-contraction + X is NOT zero (r1 V2 object differs from the identity's)", dD != 0)
ctrl("W0 delta-vs-G pairing differ (delta - G nonzero)",
     sp.simplify(trBB_D(F, B) - trBB_G(F, B)) != 0)
print("W0 done PASS=%d FAIL=%d" % (PASS, FAIL), flush=True)

# ---------------------------------------------------------------- W1 fibre identity, exact
stamp("W1")
chk("W1 G-pairing: simplify(X + tr(B_sigma B^sigma)) == 0 exactly, general F, b", dG == 0)
ctrl("W1 tooth: shift X by 1 breaks the zero (detector alive)",
     sp.simplify((Xf + 1) + trBB_G(F, B)) != 0)
print("W1 done PASS=%d FAIL=%d" % (PASS, FAIL), flush=True)

# ---------------------------------------------------------------- W1n numeric, asymmetric points
stamp("W1n")
tG = sp.lambdify(list(XS), trBB_G(Fex, Bex, sm=sp.expand) + Xform(Fex, Bex, sm=sp.expand), "mpmath")
vals = [abs(tG(*p)) for p in PTS]
chk("W1n numeric |X + tr(BB)| < 1e-12 at 4 asymmetric off-Sigma points (min|max = %.2e|%.2e)"
    % (min(vals), max(vals)), max(vals) < 1e-12)
tD = sp.lambdify(list(XS), trBB_D(Fex, Bex, sm=sp.expand) + Xform(Fex, Bex, sm=sp.expand), "mpmath")
chk("W1n control: same numeric test on the DELTA object gives nonzero residuals (test bites)",
    max(abs(tD(*p)) for p in PTS) > 1e-6)
print("W1n done PASS=%d FAIL=%d" % (PASS, FAIL), flush=True)

# ---------------------------------------------------------------- W2 split tr E_v = 4 E_s + trBB
stamp("W2")
EV = sp.simplify(-2 * boxG(G, sp.log(F * B), (F * B) ** 2) + normsq(G, sp.log(F * B))
                 + trBB_G(F, B))             # = definition trace (r1 trEv)
s4Es = sp.simplify(4 * Esform(F, B))
chk("W2 tr E_v = 4 E_s + tr(B_sigma B^sigma) exactly (G-pairing, general profiles)",
    sp.simplify(EV - (s4Es + trBB_G(F, B))) == 0)
ctrl("W2 tooth: 4 -> 1/2 Es breaks the split",
     sp.simplify(EV - (Esform(F, B) / 2 + trBB_G(F, B))) != 0)
print("W2 done PASS=%d FAIL=%d" % (PASS, FAIL), flush=True)

# ---------------------------------------------------------------- W3 scalar identity (numeric, CORRECTED curvature)
# r2 NOTE: the generic 2-jet EXACT curvature check (r1 design, kept in
# fiber_165_r2.py.pre-riccifx) is abandoned: 4D Christoffel on a symbolic 2-jet metric
# does not terminate. The r1 ricci helper was also WRONG (wrong index slots - see the
# proposal and probe_ricci validator); the helper here is the validated one. Strategy:
# correct 4D Ricci in RAW mode (no simplify/expand at all; lambdify eats the raw
# difference) evaluated at 4 asymmetric points on the transcendental pair.
stamp("W3")
RAW = lambda e: e
GE = metric(Fex, Bex)
gRm = sp.zeros(4, 4)  # g_rho = G/rho: blocks F/B, B/F (Presentation A)
gRm[0, 0] = gRm[1, 1] = Fex / Bex
gRm[2, 2] = gRm[3, 3] = Bex / Fex
RGs = ric_scalar(GE, sm=RAW)
RgR = ric_scalar(gRm, sm=RAW)
Es = Esform(Fex, Bex, sm=RAW)
w3e = (Fex * Bex) ** 2 * (RGs / 6 - Es) - (Fex * Bex) * RgR / 6
f3 = sp.lambdify(list(XS), w3e, "mpmath")
r3 = [abs(f3(*p)) for p in PTS]
chk("W3 scalar identity sqrt|G|(1/6 R_G - E_s) = (1/6) rho R[g_rho] < 1e-6 at 4"
    " asymmetric points on transcendental profiles (max = %.2e)" % max(r3), max(r3) < 1e-6)
f3t = sp.lambdify(list(XS), (Fex * Bex) ** 2 * (RGs / 5 - Es) - (Fex * Bex) * RgR / 6, "mpmath")
r3t = [abs(f3t(*p)) for p in PTS]
ctrl("W3 tooth: 1/6 -> 1/5 leaves all residuals nonzero (min = %.2e)" % min(r3t),
     min(r3t) > 1e-6)
print("W3 done PASS=%d FAIL=%d" % (PASS, FAIL), flush=True)

# ---------------------------------------------------------------- W4 full recorded identity
# (numeric; raw CORRECTED curvature from W3; the r1 2-jet exact block removed - see W3 NOTE)
stamp("W4/num")
Ge = GE
RGn = RGs   # raw corrected 4D Ricci, built once in W3
RRn = RgR
EVn = (-2 * boxG(Ge, sp.log(Fex * Bex), (Fex * Bex) ** 2, sm=RAW)
                  + normsq(Ge, sp.log(Fex * Bex), sm=RAW)
                  + trBB_G(Fex, Bex, sm=RAW))
rho2Xn = (Fex * Bex) ** 2 * Xform(Fex, Bex, sm=RAW)
lhsEn = (Fex * Bex) ** 2 * (sp.Rational(2, 3) * RGn - EVn)
rhsEn = sp.Rational(2, 3) * (Fex * Bex) * RRn + rho2Xn
f4 = sp.lambdify(list(XS), lhsEn - rhsEn, "mpmath")
r4 = [abs(f4(*p)) for p in PTS]
chk("W4 full recorded identity residual < 1e-6 at 4 asymmetric points on transcendental"
    " profiles (max = %.2e)" % max(r4), max(r4) < 1e-6)
fx = sp.lambdify(list(XS), rho2Xn, "mpmath")
rx = [abs(fx(*p)) for p in PTS]
ctrl("W4 numeric tooth: rho^2 X is nonzero at the points (dropping it leaves a residual;"
     " min = %.2e)" % min(rx), min(rx) > 1e-6)
print("W4 done PASS=%d FAIL=%d" % (PASS, FAIL), flush=True)

print("CONTROLS fired=%d dead=%d" % (FIRED, DEAD), flush=True)
if FAIL == 0 and DEAD == 0:
    print("FIBER165 PASS (PASS=%d)" % PASS, flush=True)
else:
    print("FIBER165 FAIL (FAIL=%d DEAD=%d)" % (FAIL, DEAD), flush=True)
    raise SystemExit(1)
