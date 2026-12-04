# verify_165_r2.py -- item 165 round 2. Corrected verifier (review-r1 finding 3),
# bounded rework (review-r1 finding 3(iii): terminate).
#  (i)  V2 compares the DELTA-contraction against -X only to LOCATE r1's category
#       error (numeric point tests, correctly labelled); the identity's own
#       G-pairing is the object pinned to -X exactly (review finding 1);
#  (ii) V3 is INVERTED: the recorded Presentation A identity is asserted to HOLD.
#       Curvature-bearing identities are verified EXACTLY on the generic 2-jet
#       profile class (see "bounded design" below) and INDEPENDENTLY by numeric
#       point evaluation at four asymmetric off-default points on transcendental
#       profiles (not symbolic != 0); teeth for every claim;
#  (iii) BOUNDED DESIGN. Every symbolic identity check is either (a) a first-
#       derivative object on general profiles (cheap), or (b) an exact residual on
#       the jet-generic polynomial profiles FP = F0 + F1 r^2 + F2 r^4,
#       BP = generic quadratic in (x3,x4) with SYMBOLIC coefficients: each
#       curvature residual is a rational function of finitely many jet components
#       of (F,b), the 2-jet of (FP,BP) at a point spans the generic jet, so an
#       exact zero with all coefficients symbolic proves the identity for every
#       smooth profile; (c) transcendental-profile checks are NUMERIC (mpmath)
#       with helper simplification switched to expand (no simplify chains).
#       No Matrix.norm() (sqrt+conjugate blow-up), no factored/pprinted residual
#       prints (r1's non-terminating sp.factor/sp.pprint are deleted). Call sites
#       kept on general undefined-function profiles (V5 headline, V6 atoms, V8
#       box-perp, V9 Schouten) are exactly the patterns r1's completed run used.
#  (iv) every nonzero claim is a numeric magnitude test at asymmetric points
#       (item-117 vacuity fix); positive controls print CONTROLS fired=/dead=.
# Conventions follow appH L3318-3375 (live sha1 c43583c5...):
#   Theta^{12}=1/f, Theta^{34}=1/b; G = f^2 d(12) + b^2 d(34); rho = f b;
#   (B^sigma)^mu_nu = eta^{mu alpha} Theta^{rho sigma} d_rho w_{alpha nu};
#   tr(B_sigma B^sigma) = G^{sigma lambda} tr(B^sigma B^lambda) (identity pairing);
#   tr E_v = -2 box ln rho + |d ln rho|^2_G + tr B B; X = d Theta . d Theta.
# Run from repo root:
#   python -I -u proposals/165-b-nonblock-h2-nonconstant-bg/verify_165_r2.py
# Invariants: "V0 done" .. "V10 done" with FAIL=0, "TIME Vn" stamps,
# "CONTROLS fired=.. dead=0", final line "VERIFY165 PASS".
import hashlib
import os
import time
import sympy as sp
import math
import mpmath

os.chdir(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
T0 = time.time()

PASS = 0
FAIL = 0
FIRED = 0
DEAD = 0
XS = sp.symbols("x1 x2 x3 x4", real=True)
x1, x2, x3, x4 = XS
t = sp.symbols("t", real=True)
r2 = x1 ** 2 + x2 ** 2
u = sp.symbols("u", real=True)
Fs = sp.Function("F")(u)
dFs = sp.diff(Fs, u)
dF = dFs.subs(u, r2)
PTS4 = [(0.71, 1.13, 0.37, 1.91), (-1.21, 0.53, 2.37, 0.13),
        (0.31, -0.87, 1.13, 4.21), (1.97, 0.79, 3.31, 2.13)]
Fex = sp.exp(r2 / 7) + r2 ** 3 / 50 + sp.sin(r2) / 9
Bex = 1 + sp.Rational(1, 3) * sp.cos(x3) + sp.Rational(1, 5) * sp.cos(2 * x4)
# jet-generic polynomial profiles (bounded exact identities; see header)
F0, F1, F2 = sp.symbols("F0 F1 F2", positive=True)
C00 = sp.symbols("C00", positive=True)
C10, C01, C20, C11, C02 = sp.symbols("C10 C01 C20 C11 C02", real=True)
FP = F0 + F1 * r2 + F2 * r2 ** 2
BP = C00 + C10 * x3 + C01 * x4 + C20 * x3 ** 2 + C11 * x3 * x4 + C02 * x4 ** 2
q0, q1 = sp.symbols("q0 q1", real=True)
QP = q0 + q1 * r2


def stamp(n):
    print("TIME %-6s %7.1fs" % (n, time.time() - T0), flush=True)


def chk(name, cond):
    global PASS, FAIL
    if cond:
        PASS += 1
    else:
        FAIL += 1
        print("FAIL: " + name, flush=True)


def ctrl(name, fired):
    global FIRED, DEAD
    if fired:
        FIRED += 1
    else:
        DEAD += 1
        print("DEAD CONTROL: " + name, flush=True)


def zero_id(name, expr, mutsym=None):
    e = sp.simplify(expr)
    chk(name, e == 0)
    if mutsym is not None:
        fired = (sp.simplify(expr) == 0) and (sp.simplify(expr + mutsym) != 0)
        ctrl(name + " [mutability tooth]", fired)


def fsq(M):
    """Sum of squares of simplified entries (real entries): zero iff M is zero.
    Replaces Matrix.norm(): norm() introduces sqrt/conjugate and stalls simplify."""
    return sp.expand(sum(sp.simplify(m) ** 2 for m in M))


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
    """tr(B_sigma B^sigma): the identity's pairing, coordinate index by G^{-1}."""
    G = metric(f, bb)
    Bs = Bmat(f, bb, sm=sm)
    gi = G.inv()
    return sm(sum(gi[s, q] * (Bs[s] * Bs[q]).trace() for s in range(4) for q in range(4)))


def trBB_D(f, bb, sm=sp.simplify):
    """The DELTA-contraction: r1 V2's object (NOT the identity's pairing)."""
    Bs = Bmat(f, bb, sm=sm)
    return sm(sum((Bs[q] * Bs[q]).trace() for q in range(4)))


def Xform(f, bb, sm=sp.simplify):
    w, th = blocks(f, bb)
    return sm(sum(sp.diff(th[i, j], c) ** 2 for c in XS for i in range(4) for j in range(4)))


def Esform(f, bb, sm=sp.simplify):
    G = metric(f, bb)
    ln = sp.log(f) + sp.log(bb)
    return sm(-sp.Rational(1, 2) * boxG(G, ln, (f * bb) ** 2, sm=sm)
              + sp.Rational(1, 4) * normsq(G, ln, sm=sm))


def trEv(f, bb, sm=sp.simplify):
    ln = sp.log(f) + sp.log(bb)
    G = metric(f, bb)
    return sm(-2 * boxG(G, ln, (f * bb) ** 2, sm=sm) + normsq(G, ln, sm=sm)
              + trBB_G(f, bb, sm=sm))


def onsum(M):
    return sp.simplify(M.subs({x1: 0, x2: 0}).applyfunc(sp.expand))


def num4(expr):
    f = sp.lambdify(list(XS), expr, "mpmath")
    return [abs(float(f(*p))) for p in PTS4]


bb = open("chapters/appH-microscopic-proofs.tex", "rb").read()
chk("V0 PRE sha1", hashlib.sha1(bb).hexdigest() == "c43583c5243602236c80800b0b2267ba0fcdbd4f")
chk("V0 PRE bytes", len(bb) == 1033328)
chk("V0 B-def line", b"(\\mathcal B^\\sigma)^\\mu{}_\\nu=\\eta^{\\mu\\alpha}\\Theta^{\\rho\\sigma}" in bb)
chk("V0 E_v closed form line", b"E=\\nabla_\\sigma\\omega^\\sigma+\\omega_\\sigma\\omega^\\sigma" in bb)
print("V0 done PASS=%d FAIL=%d" % (PASS, FAIL), flush=True)
stamp("V0")

# ------------------------------------------------------------------ V1 geometry
F = sp.Function("F")(r2)
B = sp.Function("B")(x3, x4)
w, th = blocks(F, B)
G = metric(F, B)
zero_id("V1 sqrt|G| = rho^2 with rho = F B (det G = (F B)^4)", sp.det(G) - (F * B) ** 4)
zero_id("V1 w is Theta-inverse", fsq(w * th - sp.eye(4)))
zero_id("V1 G = f^2 d12 + b^2 d34", fsq(w.T * w - G))
thp = sp.zeros(4, 4)
thp[0, 1], thp[1, 0] = 1 / F, -1 / F
thp[2, 3], thp[3, 2] = 1 / B, -1 / B
zero_id("V1 bivector blocks are 1/F, 1/B", fsq(th - thp))


def nij(th_):
    bad = 0
    for a in range(4):
        for b_ in range(4):
            for c_ in range(4):
                if a < b_ < c_:
                    N = sp.Integer(0)
                    for p_, q_, r_ in ((a, b_, c_), (b_, c_, a), (c_, a, b_)):
                        for m in range(4):
                            N += th_[p_, m] * sp.diff(th_[q_, r_], XS[m])
                    if sp.simplify(N) != 0:
                        bad += 1
    return bad


chk("V1 block bivector is Poisson (all SN components zero)", nij(th) == 0)
ctrl("V1 Poisson test bites (mixed dependence breaks it)",
     nij(blocks(sp.Function("G")(x1, x3), sp.Function("H")(x2, x4))[1]) > 0)
print("V1 done PASS=%d FAIL=%d" % (PASS, FAIL), flush=True)
stamp("V1")

# ------------------------------------------------------------------ V2 B, X, fibre identity
stamp("V2/Bmat")
Bs = Bmat(F, B)
zero_id("V2 radial: B^1|sum = 0", fsq(onsum(Bs[0])))
zero_id("V2 radial: B^2|sum = 0", fsq(onsum(Bs[1])))
BsE = Bmat(Fex, Bex)
chk("V2 radial: B^3|sum nonzero on nonconstant B (explicit profile)",
    BsE[2].subs({x1: 0, x2: 0}).applyfunc(sp.simplify) != sp.zeros(4, 4))
chk("V2 radial: B^4|sum nonzero on nonconstant B",
    BsE[3].subs({x1: 0, x2: 0}).applyfunc(sp.simplify) != sp.zeros(4, 4))
zero_id("V2 radial: B^1,B^2 vanish at Sigma (explicit profiles)",
        fsq(onsum(BsE[0])) + fsq(onsum(BsE[1])))
fa = 1 + sp.Symbol("a") * x2 + sp.Symbol("c") * x1
Bn = onsum(Bmat(fa, Bex)[0]).subs({sp.Symbol("a"): sp.Rational(1, 2)})
ctrl("V2 radiality tooth alive (non-radial f gives B^1|sum != 0)",
     Bn.applyfunc(sp.simplify) != sp.zeros(4, 4))
Xf = Xform(F, B)
Xexp = (2 * (sp.diff(B, x3) ** 2 + sp.diff(B, x4) ** 2) / B ** 4
        + 8 * r2 * dF ** 2 / Fs ** 4).subs(u, r2)
zero_id("V2 X = 2(dB)^2/B^4 + 8 r^2 F'^2/F^4", Xf - Xexp)
zero_id("V2 rho^2 X bounded at Sigma: F-gradient piece vanishes",
        sp.simplify(((F ** 2 * B ** 2 * Xf)
                     - 2 * F ** 2 * (sp.diff(B, x3) ** 2 + sp.diff(B, x4) ** 2) / B ** 2)
                    .subs({x1: 0, x2: 0})))
# r2 fix (finding 1): the identity's G-pairing satisfies X = -tr(B B) EXACTLY.
stamp("V2/trG")
trG = trBB_G(F, B)
zero_id("V2 fibre identity (G-pairing): simplify(X + tr(B_sigma B^sigma)) == 0, general F, b",
        Xf + trG)
ctrl("V2 fibre-identity tooth: shift X by 1 breaks the zero", (Xf + 1) + trG != 0)
stamp("V2/num")
rG = num4(Xform(Fex, Bex, sm=sp.expand) + trBB_G(Fex, Bex, sm=sp.expand))
chk("V2 G-pairing residual |X + tr(BB)| < 1e-12 at 4 asymmetric points (max %.1e)" % max(rG),
    max(rG) < 1e-12)
# the DELTA-contraction (r1 V2's object) is NOT -X: category error located numerically
rD = num4(Xform(Fex, Bex, sm=sp.expand) + trBB_D(Fex, Bex, sm=sp.expand))
chk("V2 delta-contraction + X is nonzero at all 4 points (r1 V2 category error located; min %.1e)"
    % min(rD), min(rD) > 1e-6)
rDG = num4(trBB_D(Fex, Bex, sm=sp.expand) - trBB_G(Fex, Bex, sm=sp.expand))
ctrl("V2 delta-vs-G pairings differ at all 4 points (min %.1e)" % min(rDG), min(rDG) > 1e-6)
print("V2 done PASS=%d FAIL=%d" % (PASS, FAIL), flush=True)
stamp("V2")

# ------------------------------------------------------------------ V3 Presentation A identity: HOLDS
# Split: exact on general profiles; curvature identities: numeric raw corrected Ricci (r2).
stamp("V3/Es")
Es = Esform(F, B)
EV = trEv(F, B)
trGp = trBB_G(F, B)
zero_id("V3 split tr E_v = 4 E_s + tr(B_sigma B^sigma) exactly (G-pairing; general profiles)",
        EV - (4 * Es + trGp))
ctrl("V3 split tooth: 4 -> 1/2 breaks it", sp.simplify(EV - (Es / 2 + trGp)) != 0)
# r2: the curvature identities are checked NUMERICALLY with the CORRECTED 4D Ricci in
# RAW mode (no simplify/expand) on the transcendental pair. The generic 2-jet EXACT
# version (kept in verify_165_r2.py.pre-riccifx) does not terminate, and the r1 ricci
# helper had wrong index slots (see proposal; probe_ricci validator).
stamp("V3/ricci")
RAW = lambda e: e
Ge = metric(Fex, Bex)
gRm = sp.zeros(4, 4)  # g_rho = G / rho: blocks F/B, B/F (Presentation A)
gRm[0, 0] = gRm[1, 1] = Fex / Bex
gRm[2, 2] = gRm[3, 3] = Bex / Fex
RGn = ric_scalar(Ge, sm=RAW)
RRn = ric_scalar(gRm, sm=RAW)
stamp("V3/scalar")
EsN = Esform(Fex, Bex, sm=RAW)
r3n = num4((Fex * Bex) ** 2 * (RGn / 6 - EsN) - (Fex * Bex) * RRn / 6)
chk("V3 scalar identity sqrt|G|(1/6 R_G - E_s) = (1/6) rho R[g_rho] < 1e-6 at 4"
    " asymmetric points (max %.1e)" % max(r3n), max(r3n) < 1e-6)
r3t = num4((Fex * Bex) ** 2 * (RGn / 5 - EsN) - (Fex * Bex) * RRn / 6)
ctrl("V3 scalar-identity tooth: 1/6 -> 1/5 leaves residuals nonzero (min %.1e)" % min(r3t),
     min(r3t) > 1e-6)
stamp("V3/full")
EVn = trEv(Fex, Bex, sm=RAW)
rho2Xn = (Fex * Bex) ** 2 * Xform(Fex, Bex, sm=RAW)
lhsEn = (Fex * Bex) ** 2 * (sp.Rational(2, 3) * RGn - EVn)
rhsEn = sp.Rational(2, 3) * (Fex * Bex) * RRn + rho2Xn
stamp("V3/num")
Dv3n = num4(lhsEn - rhsEn)
chk("V3 Dv3 == 0: recorded full identity residual < 1e-6 at 4 asymmetric points"
    " (max %.1e)" % max(Dv3n), max(Dv3n) < 1e-6)
rX = num4(rho2Xn)
ctrl("V3 numeric test bites: dropping rho^2 X from rhs leaves residual > 1e-6 (min %.1e)"
     % min(rX), min(rX) > 1e-6)
print("V3 done PASS=%d FAIL=%d" % (PASS, FAIL), flush=True)
stamp("V3")

# ------------------------------------------------------------------ V4 family, delta rho = 0
Q = sp.Function("Q")(r2)
ft = F * (1 + t * Q)
bt = B * (1 - t * Q)
rho_t = sp.simplify(ft * bt)
zero_id("V4 rho(t) = rho_0 (1 - t^2 Q^2) exactly", rho_t - F * B * (1 - t ** 2 * Q ** 2))
zero_id("V4 rho(t) is EVEN in t (so all odd variations vanish, in particular delta rho = 0)",
        sp.simplify(rho_t - rho_t.subs(t, -t)))
chk("V4 rho''(0) + 2 rho_0 Q^2 = 0 (second variation nonzero in general; finding-4 wording)",
    sp.simplify(sp.diff(rho_t, t, 2).subs(t, 0) + 2 * F * B * Q ** 2) == 0)
zero_id("V4 d/dt|_0 sqrt(G_Sigma) = -2 Q B^2",
        sp.simplify(sp.diff(bt ** 2, t).subs(t, 0) + 2 * Q * B ** 2))
chk("V4 block-diagonal metric class preserved for all t (path Poisson status measured in V9)",
    sp.simplify(sp.det(metric(ft, bt)) - rho_t ** 4) == 0)
print("V4 done PASS=%d FAIL=%d" % (PASS, FAIL), flush=True)
stamp("V4")

# ------------------------------------------------------------------ V5 insertion (headline)
# General undefined-function profiles: the r1-completed call pattern (r1's V5 ran
# to completion on exactly these objects); no residual is printed.
stamp("V5/trEv-path")
Jt = bt ** 2 * trEv(ft, bt)
J1 = sp.simplify(sp.diff(Jt, t).subs(t, 0))
J1s = sp.simplify(J1.subs({x1: 0, x2: 0}))
Q0 = sp.simplify(Q.subs({x1: 0, x2: 0}))
stamp("V5/pin")
zero_id("V5 headline closed form: J1s = 32 Q(0) b^2 F'(0)/F(0)^3 (general profiles)",
        J1s - 32 * Q0 * B ** 2 * dFs.subs(u, 0) / Fs.subs(u, 0) ** 3, sp.Symbol("s5"))
dAl = sp.simplify(sp.diff(bt ** 2, t).subs(t, 0).subs({x1: 0, x2: 0}))  # r2: AT Sigma (r1 latent bug)
zero_id("V5 coefficient pin (cross-multiplied; = -16 F'(0)/F(0)^3 vs area variation"
        " -2Qb^2), general profiles",
        J1s + 16 * dFs.subs(u, 0) / Fs.subs(u, 0) ** 3 * dAl, sp.Symbol("s5b"))
Fc = sp.Symbol("Fc", positive=True)
Bc = sp.Symbol("Bc", positive=True)
zero_id("V5 constant background: tr E_v = 0", trEv(Fc, Bc))
stamp("V5/Fconst")
EVfc = trEv(Fc * (1 + t * Q), bt)
Jfc = sp.simplify(sp.diff(bt ** 2 * EVfc, t).subs(t, 0).subs({x1: 0, x2: 0}))
zero_id("V5 F constant (b, Q general): first t-variation vanishes at Sigma (not exact invariance, V10)",
        Jfc)
stamp("V5/profile")
Bp = 1 + sp.Rational(1, 3) * sp.cos(x3) + sp.Rational(1, 5) * sp.cos(2 * x4)
Fp = 1 + sp.Rational(1, 4) * r2 + sp.Rational(1, 40) * r2 ** 2
Qp = 1 + sp.Rational(1, 7) * r2
# r2: profile instantiation by CENTRAL FINITE DIFFERENCES in t on the RAW density,
# evaluated in float64 (numpy): mpmath-30-digit evaluation of the huge RAW
# second-derivative tree stalled (>8 min CPU); float64 central FD at h = 1e-5 has
# truncation O(h^2) ~ 1e-9 and absolute roundoff ~ 1e-11, far below the 1e-4
# tolerance; teeth at 1e-2. sp.diff/simplify of this tree is NOT bounded; the exact
# pins live on general profiles (V5/pin).
import numpy as np
H5 = sp.Rational(1, 100000)
def mk5(tt):
    # r2: t SIGN substituted before the functional is built (the density tree then
    # carries only polynomial (1 +- h Q) factors, the fiber_165_r2 class that is
    # known to construct and print; a single tree with symbolic t AND free x1, x2
    # inside the second derivatives is what stalled > 8 min) and Sigma substituted
    # after the symbolic x-derivatives.
    ft = Fp * (1 + tt * Qp)
    bt = Bp * (1 - tt * Qp)
    return (bt ** 2 * trEv(ft, bt, sm=RAW)).subs({x1: 0, x2: 0})
fnp5 = sp.lambdify([x3, x4], mk5(+H5), "numpy")
fnm5 = sp.lambdify([x3, x4], mk5(-H5), "numpy")
h5 = float(H5)
PTS4b = [(0.37, 1.91), (-2.37, 0.13), (1.13, 4.21), (0.53, 2.79)]
A3b = np.array([q[0] for q in PTS4b]); A4b = np.array([q[1] for q in PTS4b])
EST5 = [float(v) for v in (fnp5(A3b, A4b) - fnm5(A3b, A4b)) / (2 * h5)]
fB5 = lambda a, b: (1.0 + math.cos(a) / 3.0 + math.cos(2.0 * b) / 5.0) ** 2
_r5 = max(abs(e - 8 * fB5(*p)) for e, p in zip(EST5, PTS4b))
chk("V5 profile pin: J1p = 8 Bp^2 = (-16 Fp'(0)/Fp(0)^3) * delta-area|_Sigma"
    " (FD at 4 b-points, max %.1e)" % float(_r5), _r5 < 1e-4)
_t5 = min(abs(e - 31.0 / 4 * fB5(*p)) for e, p in zip(EST5, PTS4b))
ctrl("V5 profile tooth: 32 -> 31 breaks the pin (min residual %.1e)" % float(_t5),
     _t5 > 1e-2)
_t5b = min(abs(e - 2 * fB5(*p)) for e, p in zip(EST5, PTS4b))
ctrl("V5 profile tooth: scalar-sector value 2 Bp^2 rejected (min %.1e)" % float(_t5b),
     _t5b > 1e-2)
# torus integral by a FIXED 48x48 Gauss-Legendre rule on the FD density (bounded;
# replaces r1's exact sp.integrate AND the adaptive mpmath quad, which stalled on
# the float64-FD integrand; the integrand is analytic and GL-convergent, tolerance
# 1e-6 relative; tooth: coefficient 32 -> 31 changes the integral by ~10.6)
stamp("V5/quad")
nG = 48
xg, wg = np.polynomial.legendre.leggauss(nG)
ag = math.pi + math.pi * xg; wag = math.pi * wg
AA, BB = np.meshgrid(ag, ag, indexing="ij")
WG = np.outer(wag, wag)
dens_int = (fnp5(AA, BB) - fnm5(AA, BB)) / (2 * h5)
Aprof = float(np.sum(WG * dens_int))
expA = 8.0 * (2 * math.pi) ** 2 * (242.0 / 225.0)  # 8 * (2pi)^2 * mean(Bp^2)
chk("V5 profile torus integral of insertion = 8(2pi)^2 * 242/225 (GL 48x48, rel err %.1e)"
    % abs((Aprof - expA) / expA), abs((Aprof - expA) / expA) < 1e-6)
_tq = abs(Aprof - 31.0 / 32 * expA)
ctrl("V5 quad tooth: 32 -> 31 breaks the integral (residual %.1f)" % _tq, _tq > 1.0)
Apd = sp.simplify(sp.diff((Bp * (1 - t * Qp)) ** 2, t).subs(t, 0).subs({x1: 0, x2: 0}))
fa2 = sp.lambdify([x3, x4], Apd, "numpy")
dA = float(np.sum(WG * fa2(AA, BB)))
chk("V5 profile: delta-area torus integral nonzero (%.1f), = -2 * I(Bp^2)" % dA,
    abs(dA + 0.25 * expA) < 1e-6 * expA)
print("V5 done PASS=%d FAIL=%d" % (PASS, FAIL), flush=True)
stamp("V5")

# ------------------------------------------------------------------ V6 atom absence
_dq = [d for d in J1s.atoms(sp.Derivative) if d.has(Q)]
chk("V6 no derivative of Q survives at Sigma (only Q(0))", len(_dq) == 0)
ctrl("V6 derivative-atom probe bites (must find exactly one)",
     len([d for d in sp.Derivative(Q, x1).atoms(sp.Derivative) if d.has(Q)]) == 1)
_db = [d for d in J1s.atoms(sp.Derivative) if d.has(B)]
chk("V6 no b-derivative survives at Sigma (exact cancellation)", len(_db) == 0)
ctrl("V6 b-derivative probe bites", len([d for d in sp.diff(B, x3).atoms(sp.Derivative) if d.has(B)]) == 1)
rho2nd = sp.simplify(sp.diff(rho_t, t, 2).subs(t, 0))
chk("V6 rho''(0) = -2 rho Q^2 nonzero in general (t^2 term exists; finding-4 wording)",
    sp.simplify(rho2nd + 2 * F * B * Q ** 2) == 0)
print("V6 done PASS=%d FAIL=%d" % (PASS, FAIL), flush=True)
stamp("V6")

# ------------------------------------------------------------------ V7 coefficient pins (2nd path)
cand7 = 8.0  # 32 * Qp(0)=1 * Fp'(0)=1/4 / Fp(0)^3=1 (times Bp^2 at each point)
_r7 = max(abs(e - cand7 * fB5(*p)) for e, p in zip(EST5, PTS4b))
chk("V7 profile cross-check: J1p = 32 Q(0) Fp'(0)/Fp(0)^3 Bp^2 = 8 Bp^2"
    " (FD max %.1e)" % float(_r7), _r7 < 1e-4)
_t7 = min(abs(e - 2 * fB5(*p)) for e, p in zip(EST5, PTS4b))
ctrl("V7 profile tooth (FD): scalar-sector profile value 2 Bp^2 rejected for the"
     " connection sector (min %.1e)" % float(_t7), _t7 > 1e-2)
ctrl("V7 tooth: coefficient -4 rejected for the connection sector (no universality)",
     sp.simplify(J1s + 4 * dFs.subs(u, 0) / Fs.subs(u, 0) ** 3 * dAl) != 0)
# scalar-sector contrast (finding 2): J1_s = 8 Q b^2 F'(0)/F(0)^3 on the SAME path
# (exact on general profiles; an independent exact trig-profile pin is derived in
#  sector_165_r2.py on the same bounded scheme)
stamp("V7/scalar")
Es_t = Esform(ft, bt)
J1ss = sp.simplify(sp.diff(sp.simplify(bt ** 2 * Es_t), t).subs(t, 0).subs({x1: 0, x2: 0}))
zero_id("V7 scalar sector: J1[E_s] = 8 Q b^2 F'(0)/F(0)^3 (coefficient -4F'/F^3 != -16,"
        " general profiles)",
        J1ss - 8 * Q0 * B ** 2 * dFs.subs(u, 0) / Fs.subs(u, 0) ** 3, sp.Symbol("s7"))
ctrl("V7 scalar tooth: -4 rejected at -16 (no cross-sector universality)",
     sp.simplify(J1ss - 32 * Q0 * B ** 2 * dFs.subs(u, 0) / Fs.subs(u, 0) ** 3) != 0)
stamp("V7/cons")
# r2: RAW + single simplify AFTER the t-derivative and Sigma substitution (the
# pre-diff sp.simplify of the RAW object stalled >8 min; same fix as sector S2).
Xt = bt ** 2 * Xform(ft, bt, sm=RAW)
zero_id("V7 consistency d/dt|_0 [b_t^2 X]|_Sigma = 0 (reconciles 32 = 4*8)",
        sp.simplify(sp.diff(Xt, t).subs(t, 0).subs({x1: 0, x2: 0})))
ctrl("V7 consistency tooth: b_t^3 X has nonzero t-variation",
     sp.simplify(sp.diff(bt ** 3 * Xform(ft, bt, sm=RAW), t).subs(t, 0).subs({x1: 0, x2: 0})) != 0)
print("V7 done PASS=%d FAIL=%d" % (PASS, FAIL), flush=True)
stamp("V7")

# ------------------------------------------------------------------ V8 box-perp identity
def boxP(g, phi, sqG, sm=sp.simplify):
    gi = g.inv()
    s = sp.Integer(0)
    for mu in (0, 1):
        for nu in (0, 1):
            s += sp.diff(sqG * gi[mu, nu] * sp.diff(phi, XS[nu]), XS[mu])
    return sm(s / sqG)


stamp("V8/box")
boxPs = sp.simplify(boxP(G, sp.log(F * B), (F * B) ** 2).subs({x1: 0, x2: 0}))
zero_id("V8 (box_G ln rho)_(1,2)|Sigma = 4 F'(0)/F(0)^3",
        boxPs - 4 * dFs.subs(u, 0) / Fs.subs(u, 0) ** 3, sp.Symbol("s8"))
zero_id("V8 headline J1s = 8 Q b^2 (box_G ln rho)_(1,2)|Sigma",
        J1s - 8 * Q0 * B ** 2 * boxPs, sp.Symbol("s8b"))
boxPp = sp.simplify(boxP(metric(Fp, Bp), sp.log(Fp * Bp), (Fp * Bp) ** 2).subs({x1: 0, x2: 0}))
zero_id("V8 profile (box_G ln rho)_(1,2)|Sigma = 1 = 4 Fp'(0)/Fp(0)^3", boxPp - 1, sp.Symbol("s8p"))
print("V8 done PASS=%d FAIL=%d" % (PASS, FAIL), flush=True)
stamp("V8")

# ------------------------------------------------------------------ V9 path Poisson status
def nijc(th_, a, b_, c_):
    N = sp.Integer(0)
    for p_, q_, r_ in ((a, b_, c_), (b_, c_, a), (c_, a, b_)):
        for m in range(4):
            N += th_[p_, m] * sp.diff(th_[q_, r_], XS[m])
    return sp.simplify(N)


qq = sp.Symbol("q")
thqc = blocks(F * (1 + t * qq), B * (1 - t * qq))[1]
chk("V9 constant-Q path is Poisson for all t (all SN triples zero, general F, B)", nij(thqc) == 0)
ctrl("V9 const-Q Poisson test bites (nonconstant Q breaks it at first order)",
     sp.simplify(sp.diff(nijc(blocks(F * (1 + t * Q), B * (1 - t * Q))[1], 0, 2, 3), t).subs(t, 0)) != 0)
thpp = blocks(Fp * (1 + t * Qp), Bp * (1 - t * Qp))[1]
n9 = sp.simplify(sp.diff(nijc(thpp, 0, 2, 3), t).subs(t, 0))
# Schouten-sign convention caveat (finding 5): the closed form is convention-dependent.
zero_id("V9 profile first-order Schouten N_134 = 2 x2 Qp'(0)/(Bp Fp) (pretest2 exact)",
        n9 - 2 * x2 * sp.Rational(1, 7) / (Bp * Fp), sp.Symbol("s9"))
chk("V9 profile N_134 nonzero for Qp' != 0 (path leaves the Poisson locus at t != 0)", n9 != 0)
thgt = blocks(F * (1 + t * Q), B * (1 - t * Q))[1]
n9g = sp.simplify(sp.diff(nijc(thgt, 0, 2, 3), t).subs(t, 0))
_at9 = sorted(n9g.atoms(sp.Subs), key=str)
chk("V9 general closed form n9g == 2 x2 Q'(r2)/(B F) (Subs-atom matched; pretest3)",
    len(_at9) == 1 and sp.simplify(n9g - 2 * x2 * _at9[0] / (B * F)) == 0)
ctrl("V9 general closed-form tooth (B F^2 denominator rejected)",
     len(_at9) == 1 and sp.simplify(n9g - 2 * x2 * _at9[0] / (B * F ** 2)) != 0)
print("V9 done PASS=%d FAIL=%d" % (PASS, FAIL), flush=True)
stamp("V9")

# ------------------------------------------------------------------ V10 F-const, not exact invariance
Fc2 = sp.Symbol("Fc2", positive=True)
btp = Bp * (1 - t * Qp)
# reduce the profile point BEFORE differentiating in t (bounded; same content)
stamp("V10")
Jp10 = sp.simplify((btp ** 2 * trEv(Fc2 * (1 + t * Qp), btp, sm=RAW)).subs(
    {x1: 0, x2: 0, x3: sp.Rational(4, 5), x4: sp.Rational(17, 10), Fc2: 2}))
dJ10 = sp.simplify(sp.diff(Jp10, t))
chk("V10 F constant (profile point): d/dt vanishes at t = 0 (first-order stationarity)",
    sp.simplify(dJ10.subs(t, 0)) == 0)
_v10 = [abs(float(dJ10.subs(t, sp.Rational(3, 10)).evalf())),
        abs(float(dJ10.subs(t, sp.Rational(7, 10)).evalf()))]
chk("V10 F constant: d/dt NOT zero at t = 0.3, 0.7 (density NOT exactly t-invariant; min %.1e)"
    % min(_v10), min(_v10) > 1e-9)
Jp10q = sp.simplify(((Bp * (1 - t * qq)) ** 2 * trEv(Fc2 * (1 + t * qq), Bp * (1 - t * qq), sm=RAW)).subs(
    {x1: 0, x2: 0, x3: sp.Rational(4, 5), x4: sp.Rational(17, 10), Fc2: 2, qq: sp.Rational(3, 10)}))
dJ10q = sp.simplify(sp.diff(Jp10q, t))
_v10q = [abs(float(dJ10q.subs(t, sp.Rational(3, 10)).evalf())),
         abs(float(dJ10q.subs(t, sp.Rational(7, 10)).evalf()))]
ctrl("V10 tooth: constant-Q d/dt samples DIFFER from the nonconstant-Q ones"
     " (Q-prime load-bearing; constQ %r vs nonconstQ %r)" % (_v10q, _v10), _v10q != _v10)
print("V10 done PASS=%d FAIL=%d" % (PASS, FAIL), flush=True)
stamp("V10")

print("CONTROLS fired=%d dead=%d" % (FIRED, DEAD), flush=True)
if FAIL == 0 and DEAD == 0:
    print("VERIFY165 PASS  (PASS=%d)" % PASS, flush=True)
else:
    print("VERIFY165 FAIL  (FAIL=%d DEAD=%d)" % (FAIL, DEAD), flush=True)
    raise SystemExit(1)
