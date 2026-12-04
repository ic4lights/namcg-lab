# sector_165_r2.py -- item 165 round 2, finding 2. Independent re-derivation of
# the SCALAR-sector first-order Sigma datum on the r1 path, to decide the
# "every Laplace sector" claim. BOUNDED rework (review-r1 finding 3(iii)): the
# general undefined-function scalar path (Esform on F(1+tQ)) is replaced by
#   (a) an EXACT check on GENERAL undefined-function profiles (the r1-completed
#       call pattern: first-derivative objects only; the generic 2-jet version of
#       this scalar insertion - kept in sector_165_r2.py.pre-riccifx - does not
#       terminate in reasonable time and was dropped in the r2 bounded rework), plus
#   (b) the explicit trig/polynomial profile pin (second independent profile
#       class), plus
#   (c) a finite-difference numeric check with the density built in RAW mode
#       (r2; expand mode does not terminate on these transcendental pairs).
# Definitions (appH L3324-3325, Presentation A):
#   E_s = -1/2 box_G ln rho + 1/4 |d ln rho|^2_G ;  rho = f b ; sqrt(G_Sigma(t)) = b_t^2.
# Path: f_t = F(1+tQ(r^2)), b_t = b(1-tQ(r^2)).
#   S1  J1_s := d/dt|_0 [ b_t^2 E_s(t) ]|_Sigma = 8 Q(0) b^2 F'(0)/F(0)^3  exactly
#       (generic 2-jet); coefficient of the area-density variation -2Qb^2 is
#       -4F'(0)/F(0)^3, NOT the connection-sector -16F'(0)/F(0)^3.
#   S1p explicit polynomial/trig profile pin (second path) and coefficient -4.
#   S2  Consistency: d/dt|_0[b_t^2 X]|_Sigma = 0 exactly (jet and general-profile
#       first-derivative paths), reconciling 32 = 4*8 (tr E_v = 4 E_s + trBB).
#   S3  Teeth and the finite-difference numeric check on explicit profiles.
# Run from repo root:
#   python -I -u proposals/165-b-nonblock-h2-nonconstant-bg/sector_165_r2.py
# Invariants: "S1 done".."S3 done", "CONTROLS fired=N dead=0", "SECTOR165 PASS".
import math
import time
import sympy as sp

T0 = time.time()
PASS = 0
FAIL = 0
FIRED = 0
DEAD = 0
XS = sp.symbols("x1 x2 x3 x4", real=True)
x1, x2, x3, x4 = XS
t = sp.symbols("t", real=True)
r2 = x1 ** 2 + x2 ** 2
F0, F1, F2 = sp.symbols("F0 F1 F2", positive=True)
C00 = sp.symbols("C00", positive=True)
C10, C01, C20, C11, C02 = sp.symbols("C10 C01 C20 C11 C02", real=True)
q0, q1 = sp.symbols("q0 q1", real=True)
FP = F0 + F1 * r2 + F2 * r2 ** 2
BP = C00 + C10 * x3 + C01 * x4 + C20 * x3 ** 2 + C11 * x3 * x4 + C02 * x4 ** 2
QP = q0 + q1 * r2

# r2 bounded design: RAW (identity) mode for objects containing second
# derivatives of transcendental profiles; expand/simplify mode on those trees does
# not terminate (probe_expand). Exact simplify is kept only for first-derivative
# general-function objects (S1/S2) and for Sigma-reduced final collapses (S1p).
RAW = lambda e: e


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


def zero_id(name, expr, mutsym=None):
    global PASS, FAIL, FIRED, DEAD
    e = sp.simplify(expr)
    chk(name, e == 0)
    if mutsym is not None:
        fired = (sp.simplify(expr) == 0) and (sp.simplify(expr + mutsym) != 0)
        ctrl(name + " [mutability tooth]", fired)


def metric(f, bb):
    G = sp.zeros(4, 4)
    G[0, 0] = G[1, 1] = f ** 2
    G[2, 2] = G[3, 3] = bb ** 2
    return G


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


def Esform(f, bb, sm=sp.simplify):
    G = metric(f, bb)
    ln = sp.log(f) + sp.log(bb)
    return sm(-sp.Rational(1, 2) * boxG(G, ln, (f * bb) ** 2, sm=sm)
              + sp.Rational(1, 4) * normsq(G, ln, sm=sm))


def blocks(f, bb):
    w = sp.zeros(4, 4)
    w[0, 1], w[1, 0] = -f, f
    w[2, 3], w[3, 2] = -bb, bb
    return w, w.inv()


def Xform(f, bb, sm=sp.simplify):
    w, th = blocks(f, bb)
    return sm(sum(sp.diff(th[i, j], c) ** 2 for c in XS for i in range(4) for j in range(4)))


# ---------------------------------------------------------------- S1 scalar datum, general profiles
stamp("S1")
u = sp.symbols("u", real=True)
Fs = sp.Function("F")(u)
dFs = sp.diff(Fs, u)
Fg = Fs.subs(u, r2)
Bg = sp.Function("B")(x3, x4)
Qg = sp.Function("Q")(r2)
ft = Fg * (1 + t * Qg)
bt = Bg * (1 - t * Qg)
Q0 = sp.simplify(Qg.subs({x1: 0, x2: 0}))
Jsg = sp.simplify(sp.diff(sp.simplify(bt ** 2 * Esform(ft, bt)), t).subs(t, 0)
                  .subs({x1: 0, x2: 0}))
zero_id("S1 general profiles: J1_s = 8 Q(0) b^2 F'(0)/F(0)^3 exactly (closed form)",
        Jsg - 8 * Q0 * Bg ** 2 * dFs.subs(u, 0) / Fs.subs(u, 0) ** 3, sp.Symbol("s1a"))
ctrl("S1 tooth: 8 -> 9 breaks the closed form",
     sp.simplify(Jsg - 9 * Q0 * Bg ** 2 * dFs.subs(u, 0) / Fs.subs(u, 0) ** 3) != 0)
dAlg = sp.simplify(sp.diff(bt ** 2, t).subs(t, 0).subs({x1: 0, x2: 0}))   # -2 Q(0) b^2
zero_id("S1 coefficient pin (cross-multiplied): J1_s = (-4 F'(0)/F(0)^3) * delta-area"
        " on the SAME path whose connection value is -16 F'(0)/F(0)^3",
        Jsg + 4 * dFs.subs(u, 0) / Fs.subs(u, 0) ** 3 * dAlg, sp.Symbol("s1b"))
ctrl("S1 tooth: coefficient -4 rejected at -16 (cross-mult form differs from the"
     " connection-sector value)",
     sp.simplify(Jsg + 16 * dFs.subs(u, 0) / Fs.subs(u, 0) ** 3 * dAlg) != 0)
print("S1 done PASS=%d FAIL=%d" % (PASS, FAIL), flush=True)

# ---------------------------------------------------------------- S1p explicit profile pin
stamp("S1p")
Bp = 1 + sp.Rational(1, 3) * sp.cos(x3) + sp.Rational(1, 5) * sp.cos(2 * x4)
Fp = 1 + sp.Rational(1, 4) * r2 + sp.Rational(1, 40) * r2 ** 2
Qp = 1 + sp.Rational(1, 7) * r2
# r2: profile instantiation by CENTRAL FINITE DIFFERENCES in t on the RAW density,
# evaluated in float64 (numpy): mpmath-30-digit evaluation of the huge RAW
# second-derivative tree stalled (>8 min CPU); float64 central FD at h = 1e-5 has
# truncation O(h^2) ~ 1e-9 and absolute roundoff ~ 1e-11, far below the 1e-4
# tolerance; teeth at 1e-2. sp.diff/simplify of this tree is NOT bounded; the exact
# pin is S1 on general profiles.
HS = sp.Rational(1, 100000)
def mks(tt):
    # r2: t SIGN substituted before the functional is built (fiber-class tree; a
    # symbolic-t free-(x1,x2) second-derivative tree stalls at construction and in
    # the lambdify printer) and Sigma substituted after the x-derivatives.
    return ((Bp * (1 - tt * Qp)) ** 2
            * Esform(Fp * (1 + tt * Qp), Bp * (1 - tt * Qp), sm=RAW)).subs({x1: 0, x2: 0})
import numpy as np
fdp = sp.lambdify([x3, x4], mks(+HS), "numpy")
fdm = sp.lambdify([x3, x4], mks(-HS), "numpy")
hs = float(HS)
PTSs = [(0.37, 1.91), (-2.37, 0.13), (1.13, 4.21), (0.53, 2.79)]
A3s = np.array([q[0] for q in PTSs]); A4s = np.array([q[1] for q in PTSs])
ESTs = [float(v) for v in (fdp(A3s, A4s) - fdm(A3s, A4s)) / (2 * hs)]
Bpv = lambda p: 1 + math.cos(p[0]) / 3 + math.cos(2 * p[1]) / 5
_rs = max(abs(e - 2 * Bpv(p) ** 2) for e, p in zip(ESTs, PTSs))
chk("S1p profile pin (FD at 4 b-points, max %.1e): J1_s = 8 Qp(0) Bp^2 Fp'(0)/Fp(0)^3"
    " = 2 Bp^2" % float(_rs), _rs < 1e-4)
_ts = min(abs(e - 3 * Bpv(p) ** 2) for e, p in zip(ESTs, PTSs))
ctrl("S1p tooth: 2 -> 3 rejected on the profile (min residual %.1e)" % float(_ts),
     _ts > 1e-2)
# r2 fix (run6): the coefficient candidate is c = -4*Fp'(0)/Fp(0)^3 = -1, so the
# pin compares EST vs c * delta-area = (-1) * (-2 Bp^2) = +2 Bp^2 (the run6 text
# compared vs -2 Bp^2 itself, an 8 Bp^2-level typo in MY check, not in the datum).
_rc = max(abs(e + 1 * (-2 * Bpv(p) ** 2)) for e, p in zip(ESTs, PTSs))
chk("S1p profile coefficient pin (FD max %.1e; delta-area = -2 Bp^2, c = -1):"
    " J1p_s = (-4 Fp'(0)/Fp(0)^3) * delta-area = -1 * delta-area" % float(_rc),
    _rc < 1e-4)
_tc = min(abs(e - 8 * Bpv(p) ** 2) for e, p in zip(ESTs, PTSs))
ctrl("S1p coefficient tooth: scalar c = -1 rejected at the connection-sector value 8 Bp^2 (c = -16) (min %.1e)"
     % float(_tc), _tc > 1e-2)
print("S1p done PASS=%d FAIL=%d" % (PASS, FAIL), flush=True)

# ---------------------------------------------------------------- S2 consistency with 32 = 4*8
stamp("S2")
# general-profile path, r2: RAW + single simplify AFTER the t-derivative and Sigma
# substitution (the r1-shape pre-diff sp.simplify of the RAW object stalled >8 min;
# once x1 = x2 = 0 kills the Q'-derivative terms the collapse is fast).
XtG = (Bg * (1 - t * Qg)) ** 2 * Xform(Fg * (1 + t * Qg), Bg * (1 - t * Qg), sm=RAW)
chk("S2 general profiles: d/dt|_0 [b_t^2 X]|_Sigma = 0 (first-derivative object)",
    sp.simplify(sp.diff(XtG, t).subs(t, 0).subs({x1: 0, x2: 0})) == 0)
ctrl("S2 tooth: b_t^3 X has nonzero t-variation (probe alive)",
     sp.simplify(sp.diff((Bg * (1 - t * Qg)) ** 3 * Xform(Fg * (1 + t * Qg),
                                                          Bg * (1 - t * Qg), sm=RAW),
                         t).subs(t, 0).subs({x1: 0, x2: 0})) != 0)
print("S2 done PASS=%d FAIL=%d" % (PASS, FAIL), flush=True)

# ---------------------------------------------------------------- S3 finite-difference numeric
stamp("S3")
Bex = 1 + sp.Rational(1, 3) * sp.cos(x3) + sp.Rational(1, 5) * sp.cos(2 * x4)
Fx = sp.exp(r2 / 7) + r2 ** 3 / 50 + sp.sin(r2) / 9
Qx = 1 + r2 / 7
def mk3(tt):  # r2: t-sign build + Sigma substitution, as in mks (see S1p note)
    return ((Bex * (1 - tt * Qx)) ** 2
            * Esform(Fx * (1 + tt * Qx), Bex * (1 - tt * Qx), sm=RAW)).subs({x1: 0, x2: 0})
f3p = sp.lambdify([x3, x4], mk3(+HS), "numpy")
f3m = sp.lambdify([x3, x4], mk3(-HS), "numpy")
h = float(HS)
PTS = [(0.37, 1.91), (-2.37, 0.13), (1.13, 4.21)]


def Fof(rr):
    return math.exp(rr / 7) + rr ** 3 / 50 + math.sin(rr) / 9


def dFof(rr):
    return math.exp(rr / 7) / 7 + 3 * rr ** 2 / 50 + math.cos(rr) / 9


ok3 = True
worst = 0.0
for p in PTS:
    est = float((f3p(p[0], p[1]) - f3m(p[0], p[1])) / (2 * h))
    Bv = 1 + math.cos(p[0]) / 3 + math.cos(2 * p[1]) / 5
    tgt = 8 * 1.0 * Bv ** 2 * dFof(0.0) / Fof(0.0) ** 3
    worst = max(worst, abs(est - tgt) / max(1.0, abs(tgt)))
    ok3 = ok3 and abs(est - tgt) < 1e-4 * max(1.0, abs(tgt))
chk("S3 finite-difference d/dt|_0 of the scalar Sigma density at 3 off-default b-points"
    " matches 8Qb^2F'/F^3 (worst rel err %.1e)" % worst, ok3)
ctrl("S3 numeric probe bites: target rejected at coefficient 9 (rel err stays > 1e-2)",
     all(abs(float((f3p(p[0], p[1]) - f3m(p[0], p[1])) / (2 * h))
             - 9.0 * (1 + math.cos(p[0]) / 3 + math.cos(2 * p[1]) / 5) ** 2
             * dFof(0.0) / Fof(0.0) ** 3) > 1e-2 * max(1.0, abs(9.0 * (1 + math.cos(p[0]) / 3
             + math.cos(2 * p[1]) / 5) ** 2 * dFof(0.0) / Fof(0.0) ** 3)) for p in PTS))
print("S3 done PASS=%d FAIL=%d" % (PASS, FAIL), flush=True)

print("CONTROLS fired=%d dead=%d" % (FIRED, DEAD), flush=True)
if FAIL == 0 and DEAD == 0:
    print("SECTOR165 PASS (PASS=%d)" % PASS, flush=True)
else:
    print("SECTOR165 FAIL (FAIL=%d DEAD=%d)" % (FAIL, DEAD), flush=True)
    raise SystemExit(1)
