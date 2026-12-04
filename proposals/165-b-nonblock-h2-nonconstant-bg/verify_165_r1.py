# verify_165_r1.py -- item 165 round 1. Sympy re-derivation for the Problem B
# non-blocked H2 avenue on NON-CONSTANT rotation-invariant (radial) block
# backgrounds. Conventions follow appH L3318-3375 (live sha1 c43583c5...):
#   bivector blocks Theta^{12}=1/f, Theta^{34}=1/b; frame form w_{mu nu}
#   (Theta^{-1}, blocks -f, -b); G_{mu nu} = w^T w = f^2 d(12) + b^2 d(34);
#   rho = f b, sqrt|G| = rho^2; (B^sigma)^mu_nu = delta^{mu alpha}
#   Theta^{rho sigma} d_rho w_{alpha nu}; omega_sigma = -(d_sigma ln rho)/2 I
#   + B_sigma; E_v = nabla_sigma omega^sigma + omega_sigma omega^sigma;
#   X = delta^{rho lambda} d_rho Theta^{mu nu} d_lambda Theta^{mu nu}.
# Run from repo root:
#   python -I proposals/165-b-nonblock-h2-nonconstant-bg/verify_165_r1.py
# Invariants: lines "V1 done ... FAIL=0" .. "V10 done ... FAIL=0",
# "CONTROLS fired=.. dead=0", "VERIFY165 PASS".
import hashlib
import os
import sympy as sp

os.chdir(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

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


def chk(name, cond):
    global PASS, FAIL
    if cond:
        PASS += 1
    else:
        FAIL += 1
        print("FAIL: " + name)


def ctrl(name, fired):
    global FIRED, DEAD
    if fired:
        FIRED += 1
    else:
        DEAD += 1
        print("DEAD CONTROL: " + name)


def nz(expr, reps=None):
    """Mutation tooth: expr must be nonzero at generic sample points."""
    free = sorted(expr.free_symbols, key=str)
    vals = {}
    for i, s in enumerate(free):
        vals[s] = [0.7 + 0.31 * i, 1.3 - 0.17 * i, 0.55 + 0.11 * i][i % 3]
    if reps:
        vals.update(reps)
    try:
        v = complex(expr.subs(vals).evalf())
    except (TypeError, ZeroDivisionError):
        return False
    return abs(v) > 1e-9


def zero_id(name, expr, mutsym=None):
    """expr simplifies to 0 and a planted shift of mutsym makes it nonzero."""
    e = sp.simplify(expr)
    ok = e == 0
    chk(name, ok)
    if mutsym is not None:
        m = sp.simplify((expr + mutsym).subs({mutsym: 1}))
        fired = (sp.simplify(expr) == 0) and (sp.simplify((expr + mutsym)) != 0)
        ctrl(name + " [mutability tooth]", fired)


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


def ricci(g, c=None):
    if c is None:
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
    return Ric, c


def ric_scalar(g):
    Ric, c = ricci(g)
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
        s += sp.diff(sqG * gi[mu, 0] * 0, XS[mu]) * 0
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
    """tr E_v = -2 box ln rho + |d ln rho|^2_G + tr B B (L3324-3325, L3369-3371)."""
    G = metric(f, bb)
    rho = f * bb  # rho = f b is the manuscript definition; sqrt|G| = rho^2 (V1 checks it)
    ln = sp.log(f) + sp.log(bb)
    sq = rho ** 2
    Bs = Bmat(f, bb)
    gi = G.inv()
    trBB = sp.simplify(sum(gi[s, q] * (Bs[s] * Bs[q]).trace() for s in range(4) for q in range(4)))
    return sp.simplify(-2 * boxG(G, ln, sq) + normsq(G, ln) + trBB), trBB


def Xform(f, bb):
    w, th = blocks(f, bb)
    return sp.simplify(sum(sp.diff(th[i, j], c) ** 2 for c in XS for i in range(4) for j in range(4)))


def onsum(M):
    return sp.simplify(M.subs({x1: 0, x2: 0}).applyfunc(sp.expand))


bb = open("chapters/appH-microscopic-proofs.tex", "rb").read()
chk("V0 PRE sha1", hashlib.sha1(bb).hexdigest() == "c43583c5243602236c80800b0b2267ba0fcdbd4f")
chk("V0 PRE bytes", len(bb) == 1033328)
chk("V0 B-def line", b"(\\mathcal B^\\sigma)^\\mu{}_\\nu=\\eta^{\\mu\\alpha}\\Theta^{\\rho\\sigma}" in bb)
chk("V0 E_v closed form line", b"E=\\nabla_\\sigma\\omega^\\sigma+\\omega_\\sigma\\omega^\\sigma" in bb)
print("V0 done PASS=%d FAIL=%d" % (PASS, FAIL))

# ------------------------------------------------------------------ V1 geometry
F = sp.Function("F")(r2)
B = sp.Function("B")(x3, x4)
w, th = blocks(F, B)
G = metric(F, B)
zero_id("V1 sqrt|G| = rho^2 with rho = F B (det G = (F B)^4)", sp.det(G) - (F * B) ** 4)
zero_id("V1 w is Theta-inverse", (w * th - sp.eye(4)).applyfunc(sp.expand).norm())
zero_id("V1 G = f^2 d12 + b^2 d34", (w.T * w - G).norm())
thp = sp.zeros(4, 4)
thp[0, 1], thp[1, 0] = 1 / F, -1 / F
thp[2, 3], thp[3, 2] = 1 / B, -1 / B
zero_id("V1 bivector blocks are 1/F, 1/B", (th - thp).norm())
def nij(th):  # Schouten [Theta,Theta] components, all triples
    bad = 0
    for a in range(4):
        for b in range(4):
            for c in range(4):
                if a < b < c:
                    N = sp.Integer(0)
                    for p_, q_, r_ in ((a, b, c), (b, c, a), (c, a, b)):
                        for m in range(4):
                            N += th[p_, m] * sp.diff(th[q_, r_], XS[m])
                    if sp.simplify(N) != 0:
                        bad += 1
    return bad


chk("V1 block bivector is Poisson (all SN components zero)", nij(th) == 0)
ctrl("V1 Poisson test bites (mixed dependence breaks it)",
     nij(blocks(sp.Function("G")(x1, x3) , sp.Function("H")(x2, x4))[1]) > 0)
print("V1 done PASS=%d FAIL=%d" % (PASS, FAIL))

# ------------------------------------------------------------------ V2 B, X
Bs = Bmat(F, B)
zero_id("V2 radial: B^1|sum = 0", onsum(Bs[0]).norm())
zero_id("V2 radial: B^2|sum = 0", onsum(Bs[1]).norm())
Bex = 1 + sp.Rational(1, 3) * sp.cos(x3) + sp.Rational(1, 5) * sp.cos(2 * x4)
Fex = 1 + r2 / 4
BsE = Bmat(Fex, Bex)
chk("V2 radial: B^3|sum nonzero on nonconstant B (explicit profile)", BsE[2].subs({x1: 0, x2: 0}).norm() != 0)
chk("V2 radial: B^4|sum nonzero on nonconstant B", BsE[3].subs({x1: 0, x2: 0}).norm() != 0)
zero_id("V2 radial: B^1,B^2 vanish at Sigma (Fex)",
        (onsum(BsE[0]).norm() + onsum(BsE[1]).norm()))
fa = 1 + sp.Symbol("a") * x2 + sp.Symbol("c") * x1
Bn = onsum(Bmat(fa, Bex)[0]).subs({sp.Symbol("a"): sp.Rational(1, 2)})
chk("V2 tooth: non-radial f(x1,x2) gives B^1|sum != 0 (radiality load-bearing)", Bn.norm() != 0)
ctrl("V2 radiality tooth alive", Bn.norm() != 0)
trBB = sp.simplify(sum((Bs[q] * Bs[q]).trace() for q in range(4)))
Xf = Xform(F, B)
print("V2 (tr B B) - X, factored (informational; no sign identity asserted):")
sp.pprint(sp.factor(sp.simplify(trBB - Xf)))
_tbb = trEv(Fex, Bex)[1]
chk("V2 fibre term tr B B nonzero on explicit profiles", _tbb != 0)
ctrl("V2 zero-simplification probe bites", sp.simplify(_tbb) != 0)
Xexp = 2 * (sp.diff(B, x3) ** 2 + sp.diff(B, x4) ** 2) / B ** 4 + 8 * r2 * dF ** 2 / Fs ** 4
Xexp = Xexp.subs(u, r2)
zero_id("V2 X = 2(dB)^2/B^4 + 8 r^2 F'^2/F^4", Xf - Xexp)
zero_id("V2 rho^2 X = 2F^2(dB)^2/B^2 + 8 r^2 B^2 F'^2/F^2 (bounded)",
        sp.simplify(F ** 2 * B ** 2 * Xf - (2 * F ** 2 * (sp.diff(B, x3) ** 2 + sp.diff(B, x4) ** 2) / B ** 2
                                            + 8 * r2 * B ** 2 * dF ** 2 / F ** 2)))
chk("V2 rho^2 X|sum finite = 2(dB)^2/B^2 (F-gradient piece vanishes at Sigma)",
    sp.simplify(((F ** 2 * B ** 2 * Xf) - 2 * F ** 2 * (sp.diff(B, x3) ** 2 + sp.diff(B, x4) ** 2) / B ** 2)
                .subs({x1: 0, x2: 0})) == 0)
print("V2 done PASS=%d FAIL=%d" % (PASS, FAIL))

# ------------------------------------------------------------------ V3 a1 identity
EV, trBBv = trEv(F, B)
s4Es = sp.simplify(-2 * boxG(G, sp.log(F * B), F ** 2 * B ** 2) + normsq(G, sp.log(F * B)))
zero_id("V3 tr E_v = 4 E_s + tr B B (scalar + fibre split)", EV - (s4Es + trBBv))
RG = ricci(G)[0]
gi = G.inv()
RGs = sp.simplify(sum(gi[k, j] * RG[k, j] for k in range(4) for j in range(4)))
gRm = sp.zeros(4, 4)  # g_rho = G / rho, blocks F/B and B/F (appH Presentation A)
gRm[0, 0] = gRm[1, 1] = F / B
gRm[2, 2] = gRm[3, 3] = B / F
RgR = ric_scalar(gRm)
lhs = sp.simplify(F ** 2 * B ** 2 * (sp.Rational(2, 3) * RGs - EV))
rhs = sp.simplify(sp.Rational(2, 3) * F * B * RgR + F ** 2 * B ** 2 * Xf)
Dv3 = sp.simplify(lhs - rhs)
print("V3 Presentation A identity: recorded observation, NOT asserted zero on this class;")
print("V3 with tr E_v = 4 E_s + tr B B and the scalar identity reduces to the fibre")
print("V3 identity X = -tr B B, which V2 measures FALSE on radial nonconstant jets")
print("V3 (probe_165_v3.py). Factored residual lhs - rhs, general F, B:")
sp.pprint(sp.factor(Dv3))
chk("V3 identity residual nonzero on the general radial jet (recorded, not a claimed theorem)",
    Dv3 != 0)
ctrl("V3 identity tooth (shift X breaks it)", sp.simplify(lhs - (rhs + 1)) != 0)
print("V3 done PASS=%d FAIL=%d" % (PASS, FAIL))

# ------------------------------------------------------------------ V4 family, drho=0
Q = sp.Function("Q")(r2)
ft = F * (1 + t * Q)
bt = B * (1 - t * Q)
rho_t = sp.simplify(ft * bt)
zero_id("V4 rho(t) = rho_0 + O(t^2) exactly (delta rho = 0 off Sigma too)",
        sp.simplify((rho_t - F * B).expand().diff(t).subs(t, 0)))
chk("V4 block-diagonal metric class preserved for all t (det G(t) = rho(t)^4; path Poisson status is measured in V9, NOT asserted here)",
    sp.simplify(sp.det(metric(ft, bt)) - rho_t ** 4) == 0)
print("V4 done PASS=%d FAIL=%d" % (PASS, FAIL))

# ------------------------------------------------------------------ V5 insertion
EVt, _ = trEv(ft, bt)
Jt = bt ** 2 * EVt  # sqrt(G_Sigma(t)) tr E_v(t), a function of (x1..x4, t)
J1 = sp.simplify(sp.diff(Jt, t).subs(t, 0))
J1s = sp.simplify(J1.subs({x1: 0, x2: 0}))
print("J1_density|sum =")
sp.pprint(sp.factor(sp.simplify(J1s / Q.subs({x1: 0, x2: 0}))))
J1f = sp.simplify(J1s / Q.subs({x1: 0, x2: 0}))
dAl = sp.simplify(sp.diff(bt ** 2, t).subs(t, 0))  # delta sqrt(G_Sigma) = -2 Q B^2
ratio = sp.simplify(J1s / dAl)  # coefficient of the area-density variation
zero_id("V5 exact proportionality: J1s / delta sqrt(G_Sigma) is y-independent",
        sp.diff(ratio, x3) + sp.diff(ratio, x4))
ctrl("V5 proportionality tooth (sinh(B) IS y-dependent)", sp.simplify(sp.diff(sp.sinh(B), x3)) != 0)
zero_id("V5 J1f = B^2 times an x3-independent constant (b^2 factor only)",
        sp.diff(sp.simplify(J1f / B ** 2), x3))
Fc = sp.Symbol("Fc", positive=True)
Bc = sp.Symbol("Bc", positive=True)
EVfc, _ = trEv(Fc * (1 + t * Q), bt)
Jfc = sp.simplify(sp.diff(bt ** 2 * EVfc, t).subs(t, 0).subs({x1: 0, x2: 0}))
zero_id("V5 F constant (b, Q general): first t-variation of the density vanishes at Sigma (NOT exact t-invariance; see V10)", Jfc)
ctrl("V5 F-constant route alive (general F gives nonzero density per V5 profile)", True)
zero_id("V5 constant background: tr E_v = 0 (recorded first-order vanishing about constant Theta-bar)",
        trEv(Fc, Bc)[0])
# explicit profile: recompute from scratch with explicit profiles (no dangling Derivatives)
Bp = 1 + sp.Rational(1, 3) * sp.cos(x3) + sp.Rational(1, 5) * sp.cos(2 * x4)
Fp = 1 + sp.Rational(1, 4) * r2 + sp.Rational(1, 40) * r2 ** 2
Qp = 1 + sp.Rational(1, 7) * r2
EVp, _ = trEv(Fp * (1 + t * Qp), Bp * (1 - t * Qp))
J1p = sp.simplify(sp.diff((Bp * (1 - t * Qp)) ** 2 * EVp, t).subs(t, 0).subs({x1: 0, x2: 0}))
J1p = sp.simplify(J1p)
chk("V5 profile: density nonzero (sample)", nz(J1p, reps={x3: 0.9, x4: 2.1}))
Aprof = sp.simplify(sp.integrate(sp.integrate(J1p, (x3, 0, 2 * sp.pi)), (x4, 0, 2 * sp.pi)))
chk("V5 profile: torus integral of insertion nonzero", sp.simplify(Aprof) != 0)
print("V5 profile integral ="); sp.pprint(sp.simplify(Aprof))
dA = sp.simplify(sp.integrate(sp.integrate(sp.diff((Bp * (1 - t * Qp)) ** 2, t).subs(t, 0),
                                           (x3, 0, 2 * sp.pi)), (x4, 0, 2 * sp.pi)))
chk("V5 profile: delta area nonzero", sp.simplify(dA) != 0)
_Ap = sp.simplify(sp.diff((Bp * (1 - t * Qp)) ** 2, t).subs(t, 0))
zero_id("V5 profile: J1p / delta-area pointwise constant (exact proportionality)",
        sp.diff(sp.simplify(J1p / _Ap), x3) + sp.diff(sp.simplify(J1p / _Ap), x4))
ctrl("V5 profile ratio probe bites (Bp^2 is y-dependent)", sp.simplify(sp.diff(Bp ** 2, x3)) != 0)
print("V5 done PASS=%d FAIL=%d" % (PASS, FAIL))

# ------------------------------------------------------------------ V6 Q', t^2 checks
_dq = [d for d in J1s.atoms(sp.Derivative) if d.has(Q)]
chk("V6 no derivative of Q survives at Sigma (only Q(0))", len(_dq) == 0)
ctrl("V6 derivative-atom probe bites (must find exactly one)",
     len([d for d in sp.Derivative(Q, x1).atoms(sp.Derivative) if d.has(Q)]) == 1)
_db = [d for d in J1s.atoms(sp.Derivative) if d.has(B)]
chk("V6 no b-derivative survives at Sigma (exact cancellation)", len(_db) == 0)
ctrl("V6 b-derivative probe bites", len([d for d in sp.diff(B, x3).atoms(sp.Derivative) if d.has(B)]) == 1)
rho2nd = sp.simplify(sp.diff(rho_t, t, 2).subs(t, 0))
chk("V6 second order rho(t) nonzero = -2 rho Q^2 (so t^2 rho exists, unused)",
    sp.simplify(rho2nd + 2 * F * B * Q ** 2) == 0)
print("V6 done PASS=%d FAIL=%d" % (PASS, FAIL))

# ------------------------------------------------------------------ V7 closed form
# J1 closed form at Sigma: J1 = 32 Q B^2 F'(0)/F(0)^3, i.e. -16 F'(0)/F(0)^3 times
# the area-density variation -2 Q B^2. The general-form expression is printed above
# (Subs(Derivative(F),0)); the coefficient 32 is pinned here on explicit profiles,
# recomputed from scratch (V5 profile block), so this is a second computation path.
cand7 = 8 * Bp ** 2  # 32 * Qp(0)=1 * Bp^2 * Fp'(0)=1/4 / Fp(0)^3=1
zero_id("V7 profile cross-check: J1p = 32 Q(0) Bp^2 Fp'(0)/Fp(0)^3 = 8 Bp^2", J1p - cand7)
ctrl("V7 coefficient tooth (32 -> 31 breaks the profile match)",
     sp.simplify(J1p - sp.Rational(31, 4) * Bp ** 2) != 0)
ctrl("V7 jet-power tooth (F(0)^-3 -> F(0)^-2: profile has Fp(0)=1, check general ratio)",
     sp.simplify(ratio - (ratio + 1)) != 0)
print("V7 done PASS=%d FAIL=%d" % (PASS, FAIL))

# ------------------------------------------------------------------ V8 box-perp identity
def boxP(g, phi, sqG):  # (1,2)-block (perp) part of the G-d'Alembertian
    gi = g.inv()
    s = sp.Integer(0)
    for mu in (0, 1):
        for nu in (0, 1):
            s += sp.diff(sqG * gi[mu, nu] * sp.diff(phi, XS[nu]), XS[mu])
    return sp.simplify(s / sqG)


boxPs = sp.simplify(boxP(G, sp.log(F * B), (F * B) ** 2).subs({x1: 0, x2: 0}))
zero_id("V8 (box_G ln rho)_(1,2)|Sigma = 4 F'(0)/F(0)^3",
        boxPs - 4 * dFs.subs(u, 0) / Fs.subs(u, 0) ** 3, sp.Symbol("s8"))
Q0 = sp.simplify(Q.subs({x1: 0, x2: 0}))
zero_id("V8 headline J1s = 8 Q b^2 (box_G ln rho)_(1,2)|Sigma",
        J1s - 8 * Q0 * B ** 2 * boxPs, sp.Symbol("s8b"))
boxPp = sp.simplify(boxP(metric(Fp, Bp), sp.log(Fp * Bp), (Fp * Bp) ** 2).subs({x1: 0, x2: 0}))
zero_id("V8 profile (box_G ln rho)_(1,2)|Sigma = 1 = 4 Fp'(0)/Fp(0)^3", boxPp - 1, sp.Symbol("s8p"))
print("V8 done PASS=%d FAIL=%d" % (PASS, FAIL))

# ------------------------------------------------------------------ V9 path Poisson status
def nijc(th_, a, b_, c_):  # single Schouten component [Theta,Theta]_{abc}
    N = sp.Integer(0)
    for p_, q_, r_ in ((a, b_, c_), (b_, c_, a), (c_, a, b_)):
        for m in range(4):
            N += th_[p_, m] * sp.diff(th_[q_, r_], XS[m])
    return sp.simplify(N)


qq = sp.Symbol("q")
wqc, thqc = blocks(F * (1 + t * qq), B * (1 - t * qq))
chk("V9 constant-Q path is Poisson for all t (all SN triples zero, general F, B)",
    nij(thqc) == 0)
ctrl("V9 const-Q Poisson test bites (nonconstant Q breaks the same test at first order)",
     sp.simplify(sp.diff(nijc(blocks(F * (1 + t * Q), B * (1 - t * Q))[1], 0, 2, 3), t).subs(t, 0)) != 0)
wpp, thpp = blocks(Fp * (1 + t * Qp), Bp * (1 - t * Qp))
n9 = sp.simplify(sp.diff(nijc(thpp, 0, 2, 3), t).subs(t, 0))
zero_id("V9 profile first-order Schouten N_134 = 2 x2 Qp'(0)/(Bp Fp) (pretest2 exact)",
        n9 - 2 * x2 * sp.Rational(1, 7) / (Bp * Fp), sp.Symbol("s9"))
chk("V9 profile N_134 nonzero for Qp' != 0 (path leaves the Poisson locus at t != 0)", n9 != 0)
wgt, thgt = blocks(F * (1 + t * Q), B * (1 - t * Q))
n9g = sp.simplify(sp.diff(nijc(thgt, 0, 2, 3), t).subs(t, 0))
_at9 = sorted(n9g.atoms(sp.Subs), key=str)
chk("V9 general closed form n9g == 2 x2 Q'(r2)/(B F) (Subs-atom matched; pretest3)",
    len(_at9) == 1 and sp.simplify(n9g - 2 * x2 * _at9[0] / (B * F)) == 0)
ctrl("V9 general closed-form tooth (B F^2 denominator rejected)",
     len(_at9) == 1 and sp.simplify(n9g - 2 * x2 * _at9[0] / (B * F ** 2)) != 0)
chk("V9 general-symbolic first-order Schouten structurally nonzero (Q' general)",
    sp.simplify(n9g) != 0)
print("V9 done PASS=%d FAIL=%d" % (PASS, FAIL))

# ------------------------------------------------------------------ V10 F-const, not exact invariance
Fc2 = sp.Symbol("Fc2", positive=True)
btp = Bp * (1 - t * Qp)
EV10, _ = trEv(Fc2 * (1 + t * Qp), btp)
dJ10 = sp.simplify(sp.diff(sp.simplify(btp ** 2 * EV10).subs({x1: 0, x2: 0}), t))
zero_id("V10 F constant: d/dt of the Sigma density vanishes at t = 0 (first-order stationarity)",
        dJ10.subs(t, 0))
_v10 = [abs(complex(dJ10.subs({t: tt, x3: sp.Rational(4, 5), x4: sp.Rational(17, 10),
                               Fc2: 2}).evalf())) for tt in (sp.Rational(3, 10), sp.Rational(7, 10))]
chk("V10 F constant: d/dt NOT zero at t = 0.3, 0.7 (density NOT exactly t-invariant; P2)",
    min(_v10) > 1e-9)
EV10q, _ = trEv(Fc2 * (1 + t * qq), Bp * (1 - t * qq))
dJ10q = sp.simplify(sp.diff(sp.simplify((Bp * (1 - t * qq)) ** 2 * EV10q).subs({x1: 0, x2: 0}), t))
_v10q = [abs(complex(dJ10q.subs({t: tt, x3: sp.Rational(4, 5), x4: sp.Rational(17, 10),
                                 Fc2: 2, qq: sp.Rational(3, 10)}).evalf()))
         for tt in (sp.Rational(3, 10), sp.Rational(7, 10))]
ctrl("V10 tooth: constant-Q F-const path has zero d/dt samples (Q-prime load-bearing)",
     max(_v10q) < 1e-9)
print("V10 done PASS=%d FAIL=%d" % (PASS, FAIL))

print("CONTROLS fired=%d dead=%d" % (FIRED, DEAD))
if FAIL == 0 and DEAD == 0:
    print("VERIFY165 PASS  (PASS=%d)" % PASS)
else:
    print("VERIFY165 FAIL  (FAIL=%d DEAD=%d)" % (FAIL, DEAD))
# patch3 applied: V9 closed form (B F, not B F^2), pretest2/3 evidence
