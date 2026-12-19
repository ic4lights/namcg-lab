# verify231_r1.py - item 231 round 1 (researcher), avenue R10.1:
# discharging ass:emergent-op, sub-step (b) only.
#
# REVISED 2026-12-17: supersedes the partial prior-run script (original bytes
# preserved as verify231_r1_partial_orig.py.bak, sha1 654c576d...).  Two
# changes: (1) the prior expect_fail polarity was INVERTED - its controls
# A-CTRL1..4 reported FAIL exactly when the real audit correctly fired on the
# injected wrong object; replaced by expect_fire with the corrected polarity
# and kept positive controls.  (2) Checks B-E implemented per the item plan.
#
# Run:  python verify231_r1.py        (seeded: random.seed(231))
# Expected final line: "ALL CHECKS PASS (n pass / 0 fail)", exit code 0.
#
# Coverage statement (exact - do not overstate):
#  A: slot audit of the COMPLETE finite term list of eq:Smicro+eq:V
#     (9 kinetic from the 3x3 D-expansion, 4 potential from Tr(M^2)):
#     world slots {g0} only, matrix slots {Tr,delta} only, no eta_tangent/
#     frame_e/composite_g/Theta object, no free world indices.  The audit is
#     mechanical: the term list is the argument; the gatekeeper must re-read
#     it against the source equations (ch03 L220-228, L240-245; ch10 L62-67).
#  B: tree-level principal symbol: Q(p) = g0^{mu nu} Tr[eta^dag M_mu^dag
#     M_nu eta], M_mu = -i p_mu I + B_mu, B_mu = -i A_mu + w_mu.  Verified
#     exactly (Gaussian-rational Fraction arithmetic): (i) top-degree (deg 2
#     in p) part = g0(p,p) Tr(eta^dag eta); (ii) full three-term identity
#     Q(p) = T + L + C; (iii) top-degree part invariant under re-randomized
#     connections.  24 configurations: dims 2x2 and 4x4; Euclidean, Lorentzian
#     and random-symmetric g0; random Hermitian Gaussian-rational connections;
#     arbitrary Gaussian-rational eta.  NOT checked: the integration-by-parts
#     step to the operator form (standard, stated); loop order (hand induction).
#  C: potential second variation: for d = H + K (H Hermitian, K anti-Hermitian,
#     Gaussian-rational, dim 4): (d+d^dag) = 2H exactly (K-cancellation),
#     Tr[((vI+d)^dag(vI+d)-v^2 I)^2] = v^2 T2 + v T3 + T4 with T2 = 4 Tr H^2,
#     T3 cubic and T4 quartic homogeneous in d => constant and linear parts
#     vanish and V^(2) = lambda v^2 Tr H^2, K-independent (appH L4579-4582).
#  D: 4D Euclidean Ricci scalar of g = Omega^2 delta for general polynomial
#     Omega(x) (2 samples, sympy, exact): R = -6 Omega^{-3} Box Omega; and the
#     appH L4968-4970 chain with Omega = 1 + sigma/v:
#     sqrt(g) R = -6 Box(sigma)/v + 6 (partial sigma)^2/v^2 - 3 Box(sigma^2)/v^2
#     pointwise, the outer two terms being divergences, so int sqrt(g) R =
#     int 6 (partial sigma)^2 / v^2 mod total derivatives.
#  E: sub-step-(a) normalisation arithmetic (verification of manuscript
#     content, not a new derivation): 6/192 = 1/32 exactly, so the induced
#     (1/16piG)*6/v^2 coefficient equals the displayed N0 LUV^2/(32 pi^2 v^2).
#     tr E(sigma) = 16 lambda (v^2 + 4 v sigma + 2 sigma^2) (appH L4972) is
#     consumed as displayed and NOT re-derived.
# NOT checked anywhere: anything beyond one loop / beyond perturbation theory /
# matrix-integral measure effects / Presentation A in general.
#
# ROUND-2 (2026-12-17, review F3): removed the verbatim duplicate of the
# Check A block (the second identical definition shadowed the first - dead
# code, output unaffected). Pre-dedup bytes preserved as
# verify231_r1_prededup.py.bak. Output invariant unchanged:
# "ALL CHECKS PASS (47 pass / 0 fail)", 13/13 controls FIRED.
import sys, random
from fractions import Fraction

RESULTS = []   # (name, ok, detail)

def record(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    tag = "PASS" if ok else "FAIL"
    print("[%s] %s %s" % (tag, name, detail.encode("ascii", "replace").decode()))

def expect_fire(name, detected, detail=""):
    """Positive control: `detected` is the outcome of the REAL check on a
    WRONG injected object.  The control PASSES iff the real check FIRES."""
    record(name, detected, "(control: real check %s on injected wrong object)"
           % ("FIRED" if detected else "DID NOT FIRE"))

# ------------------------------------------------------- Gaussian rationals
# z = (re, im) with re, im Fraction.  Exact arithmetic throughout.
def cadd(z, w): return (z[0]+w[0], z[1]+w[1])
def csub(z, w): return (z[0]-w[0], z[1]-w[1])
def cmul(z, w): return (z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0])
def cconj(z):   return (z[0], -z[1])
def czero():    return (Fraction(0), Fraction(0))
def cscale(z, f): return (z[0]*f, z[1]*f)
HALF = Fraction(1, 2)
NEG_I = (Fraction(0), Fraction(-1))
def rand_c():
    return (Fraction(random.randint(-9, 9)), Fraction(random.randint(-9, 9)))

def mat_zero(n): return [[czero() for _ in range(n)] for _ in range(n)]
def mat_ident(n):
    m = mat_zero(n)
    for i in range(n): m[i][i] = (Fraction(1), Fraction(0))
    return m
def mat_add(A, B): return [[cadd(A[i][j], B[i][j]) for j in range(len(A[0]))]
                           for i in range(len(A))]
def mat_mul(A, B):
    n, m, p = len(A), len(B), len(B[0])
    C = mat_zero(n)
    for i in range(n):
        Ai = A[i]
        for k in range(m):
            a = Ai[k]
            if a == czero(): continue
            Bk = B[k]
            for j in range(p): C[i][j] = cadd(C[i][j], cmul(a, Bk[j]))
    return C
def mat_conjT(A):
    n = len(A)
    return [[cconj(A[j][i]) for j in range(n)] for i in range(len(A[0]))]
def mat_trace(A):
    s = czero()
    for i in range(len(A)): s = cadd(s, A[i][i])
    return s
def hermitianize(M):
    Mt = mat_conjT(M)
    return [[cscale(cadd(M[i][j], Mt[i][j]), HALF) for j in range(len(M[0]))]
            for i in range(len(M))]
def antihermitianize(M):
    Mt = mat_conjT(M)
    return [[cscale(csub(M[i][j], Mt[i][j]), HALF) for j in range(len(M[0]))]
            for i in range(len(M))]
def rand_cmat(n, sym=None):
    M = [[rand_c() for _ in range(n)] for _ in range(n)]
    if sym == "herm": return hermitianize(M)
    if sym == "anti": return antihermitianize(M)
    return M
def inv_rational(Mr):
    """Exact inverse of a square real-Fraction matrix (Gauss-Jordan);
    None if singular."""
    n = len(Mr)
    A = [list(Mr[i]) + [(Fraction(1) if i == j else Fraction(0))
                        for j in range(n)] for i in range(n)]
    for c in range(n):
        piv = None
        for r in range(c, n):
            if A[r][c] != 0: piv = r; break
        if piv is None: return None
        A[c], A[piv] = A[piv], A[c]
        pv = A[c][c]
        A[c] = [x / pv for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c]
                A[r] = [A[r][k] - f * A[c][k] for k in range(2 * n)]
    return [row[n:] for row in A]

# ---------------------------------------------------------------- Check A
# Slot audit of the contraction grammar of the Presentation-B action.
# Sources (re-read verbatim against the pinned files):
#  eq:Smicro  (ch03 L220-228):  S = Int sqrt(-g0) Tr( -g0^{mu nu}
#              (D_mu Phi)^dagger (D_nu Phi) - V(Phi^dagger Phi) )
#  eq:V       (ch03 L240-245):  V = (lambda/4) Tr(Phi^dagger Phi - v^2 I)^2
#  eq:D-both  (ch10 L62-67):    D_mu Phi = d_mu Phi - i A_mu Phi + omega_mu Phi
ALLOWED_WORLD = {"g0"}
ALLOWED_MATRIX = {"Tr", "delta"}
FORBIDDEN_OBJECTS = {"eta_tangent", "frame_e", "composite_g", "Theta",
                     "g_tilde", "g0var"}   # g0var: varied scaffold (ass:aux-metric)

def kinetic_terms():
    """Complete expansion of g0^{mu nu} Tr[(D_mu Phi)^dagger (D_nu Phi)]:
    D_mu Phi has three summands -> 9 products, each with exactly one g0 and
    one Tr.  No other object appears."""
    L = ["dphi", "iA", "om"]
    return [{"name": "kin_%s_%s" % (p, q), "fields": ["D†(%s)" % p, "D(%s)" % q],
             "world": ["g0"], "matrix": ["Tr"], "free_world": [],
             "forbidden": []} for p in L for q in L]

def potential_terms():
    """Complete expansion of -(lambda/4) Tr(M^2), M = Phi^dagger Phi - v^2 I:
    four monomials, zero world slots, matrix slots Tr only."""
    out = []
    for nm, fields in [("pot_M2", ["Phi dagPhi", "Phi dagPhi"]),
                       ("pot_v2a", ["v2", "Phi dagPhi"]),
                       ("pot_v2b", ["v2", "Phi dagPhi"]),
                       ("pot_v4", ["v2", "v2"])]:
        out.append({"name": nm, "fields": fields, "world": [],
                    "matrix": ["Tr"], "free_world": [], "forbidden": []})
    return out

def audit_term(t):
    v = []
    for w in t["world"]:
        if w not in ALLOWED_WORLD: v.append("world tensor %r not in {g0}" % w)
    for m in t["matrix"]:
        if m not in ALLOWED_MATRIX:
            v.append("matrix structure %r not in {Tr,delta}" % m)
    if t["free_world"]: v.append("free uncontracted world indices %r" % (t["free_world"],))
    for f in t["forbidden"]: v.append("forbidden object %r present" % f)
    if t["name"].startswith("kin_") and t["world"] != ["g0"]:
        v.append("kinetic term must carry exactly one g0^{mu nu}")
    if t["name"].startswith("pot_") and t["world"] != []:
        v.append("potential term must carry no world tensor")
    return v

def audit_grammar(terms):
    return [(t["name"], audit_term(t)) for t in terms if audit_term(t)]

def check_A():
    terms = kinetic_terms() + potential_terms()
    record("A1 term-list completeness", len(terms) == 13,
           "9 kinetic (3x3 D-expansion) + 4 potential (M^2) = 13 terms")
    viol = audit_grammar(terms)
    record("A2 slot audit of the full grammar", not viol,
           "every term: world slots = {g0} only, matrix slots = {Tr} only, "
           "no eta_tangent/frame_e/composite_g/Theta object, no free world "
           "indices (%d violations)" % len(viol))
    bad = {"name": "kin_gcomposite", "fields": ["Ddag", "D"],
           "world": ["composite_g"], "matrix": ["Tr"], "free_world": [],
           "forbidden": []}
    expect_fire("A-CTRL1 composite-metric world slot", bool(audit_grammar([bad])))
    bad2 = {"name": "kin_tie", "fields": ["e", "eta", "dphi", "dphi"],
            "world": [], "matrix": ["Tr", "eta_tangent"],
            "free_world": [], "forbidden": ["eta_tangent", "frame_e"]}
    expect_fire("A-CTRL2 tie object (eta/frame) in the grammar",
                bool(audit_grammar([bad2])))
    bad3 = {"name": "kin_nog0", "fields": ["dphi", "dphi"], "world": [],
            "matrix": ["Tr"], "free_world": ["mu", "nu"], "forbidden": []}
    expect_fire("A-CTRL3 kinetic term without g0", bool(audit_grammar([bad3])))
    bad4 = {"name": "kin_varied", "fields": ["dphi", "dphi"],
            "world": ["g0var"], "matrix": ["Tr"], "free_world": [],
            "forbidden": []}
    expect_fire("A-CTRL4 varied scaffold metric", bool(audit_grammar([bad4])))

# ---------------------------------------------------------------- Check B
# Tree-level principal symbol.  Q(p) = g0^{mu nu} Tr[eta^dag M_mu^dag M_nu
# eta] with M_mu = -i p_mu I + B_mu, B_mu = -i A_mu + w_mu (Hermitian A, w).
# Q is a COMPLEX SCALAR (a trace), polynomial in p of degree <= 2:
#   Q(p) = T + L + C,  T = g0(p,p) Tr(eta^dag eta)   [top degree, deg 2]
#                      L = i p_mu g0^{mu nu} Tr[eta^dag (B_nu - B_nu^dag) eta]
#                      C = g0^{mu nu} Tr[eta^dag B_mu^dag B_nu eta] = Q(0)
# Exact checks: deg2 := (Q(p)+Q(-p))/2 - Q(0) == T;  Q(p) == T+L+C;  deg2
# invariant under re-randomized connections (same g0, p, eta).
def rand_g0(n, kind):
    if kind == "euclid":
        return [[Fraction(int(i == j)) for j in range(n)] for i in range(n)]
    if kind == "lorentz":
        return [[Fraction(-1 if (i == j and i == 0) else (1 if i == j else 0))
                 for j in range(n)] for i in range(n)]
    M = [[Fraction(random.randint(-4, 4)) for j in range(n)] for i in range(n)]
    return [[(M[i][j] + M[j][i]) / 2 for j in range(n)] for i in range(n)]

def symbol_state(n, kind):
    for _ in range(64):
        g0 = rand_g0(n, kind)
        g0inv = inv_rational(g0)
        if g0inv is None: continue
        return {"g0inv": g0inv,
                "p": [Fraction(random.randint(-6, 6)) for _ in range(n)],
                "eta": rand_cmat(n, None)}
    return None

def symbol_run(state):
    n = len(state["p"]); g0inv = state["g0inv"]; p = state["p"]; eta = state["eta"]
    Amu = [rand_cmat(n, "herm") for _ in range(n)]
    wmu = [rand_cmat(n, "herm") for _ in range(n)]
    Bm = [[[cadd(cmul(NEG_I, Amu[mu][i][j]), wmu[mu][i][j])
            for j in range(n)] for i in range(n)] for mu in range(n)]
    etaD = mat_conjT(eta)
    def Mmat(mu, pvec):
        M = [row[:] for row in Bm[mu]]
        for i in range(n):
            M[i][i] = cadd(M[i][i], (Fraction(0), Fraction(-1) * pvec[mu]))
        return M
    def Qval(pvec):
        Ms = [Mmat(mu, pvec) for mu in range(n)]
        Md = [mat_conjT(M) for M in Ms]
        s = czero()
        for mu in range(n):
            for nu in range(n):
                w = g0inv[mu][nu]
                if w == 0: continue
                T = mat_mul(mat_mul(etaD, Md[mu]), mat_mul(Ms[nu], eta))
                s = cadd(s, cmul((w, Fraction(0)), mat_trace(T)))
        return s
    g0pp = sum(g0inv[mu][nu] * p[mu] * p[nu]
               for mu in range(n) for nu in range(n))
    T_pred = cmul((g0pp, Fraction(0)), mat_trace(mat_mul(etaD, eta)))
    L_pred = czero()
    for mu in range(n):
        for nu in range(n):
            w = g0inv[mu][nu] * p[mu]
            if w == 0: continue
            D = [[csub(Bm[nu][i][j], cconj(Bm[nu][j][i]))
                  for j in range(n)] for i in range(n)]
            L_pred = cadd(L_pred, cmul((Fraction(0), w),
                         mat_trace(mat_mul(mat_mul(etaD, D), eta))))
    C0 = Qval([Fraction(0)] * n)
    Qp = Qval(p); Qm = Qval([-x for x in p])
    deg2 = csub(cscale(cadd(Qp, Qm), HALF), C0)
    return {"Bm": Bm, "Qp": Qp, "T": T_pred, "L": L_pred, "C0": C0,
            "deg2": deg2}

def check_B():
    kinds = ["euclid", "lorentz", "random"]
    nrun = 0
    for ci in range(24):
        n = 2 if ci % 2 == 0 else 4
        kind = kinds[ci % 3]
        state = symbol_state(n, kind)
        if state is None:
            record("B%d (n=%d,%s)" % (ci, n, kind), False,
                   "g0 singular after 64 redraws")
            continue
        r1 = symbol_run(state)
        ok_deg2 = (r1["deg2"] == r1["T"])
        ok_full = (r1["Qp"] == cadd(cadd(r1["T"], r1["L"]), r1["C0"]))
        r2 = symbol_run(state)          # re-randomized connections, same state
        ok_inv = (r2["deg2"] == r1["T"])
        nrun += 1
        record("B%d symbol (n=%d,%s)" % (ci, n, kind),
               ok_deg2 and ok_full and ok_inv,
               "deg2==g0(p,p)Tr(eta^dag eta); Q==T+L+C exactly; deg2 invariant "
               "under re-randomized connections")
    record("B24 configuration count", nrun == 24, "%d/24 configurations ran" % nrun)
    # Positive controls on one fresh configuration
    st = symbol_state(4, "euclid")
    r = symbol_run(st)
    bad1 = cmul((Fraction(2), Fraction(0)), r["T"])
    expect_fire("B-CTRL1 doubled top-degree prediction", not (r["deg2"] == bad1))
    bad2 = cmul((Fraction(-1), Fraction(0)), r["T"])
    expect_fire("B-CTRL2 sign-flipped prediction", not (r["deg2"] == bad2))
    # CTRL3: wrong belief that the top-degree symbol sees the connections:
    # add Tr(eta^dag B_0^dag B_0 eta) (real, generically nonzero) to T.
    etaD = mat_conjT(st["eta"])
    for _ in range(64):
        r = symbol_run(st)
        B0 = r["Bm"][0]
        X = mat_trace(mat_mul(mat_mul(etaD, mat_conjT(B0)), mat_mul(B0, st["eta"])))
        if X != czero(): break
    bad3 = cadd(r["T"], X)
    expect_fire("B-CTRL3 connection-dependent prediction", not (r["deg2"] == bad3),
                "injected real offset Tr(eta^dag B_0^dag B_0 eta) nonzero: %s"
                % (X != czero(),))

# ---------------------------------------------------------------- Check C
# Potential second variation at Phi = v I + d, d = H + K (H Hermitian, K
# anti-Hermitian).  M := Phi^dag Phi - v^2 I = v(d + d^dag) + d^dag d = v S + dd
# with S = d + d^dag = 2H (K cancels exactly) and dd = d^dag d (deg 2 in d).
# Tr M^2 = v^2 T2 + 2 v T3 + T4, T2 = Tr S^2 = 4 Tr H^2, T3 = Tr[S dd] (cubic),
# T4 = Tr[dd^2] (quartic): constant and linear parts in d vanish and the
# quadratic part of V = (lambda/4) Tr M^2 is lambda v^2 Tr H^2, K-independent
# (appH L4579-4582, verified as manuscript content).
def check_C():
    n = 4
    for ci in range(3):
        H = hermitianize(rand_cmat(n, None))
        K = antihermitianize(rand_cmat(n, None))
        d = mat_add(H, K)
        S = mat_add(d, mat_conjT(d))
        twoH = [[cscale(H[i][j], Fraction(2)) for j in range(n)] for i in range(n)]
        ok_S = all(S[i][j] == twoH[i][j] for i in range(n) for j in range(n))
        dd = mat_mul(mat_conjT(d), d)
        T2 = mat_trace(mat_mul(S, S))
        T3 = mat_trace(mat_mul(S, dd))
        T4 = mat_trace(mat_mul(dd, dd))
        TrH2 = mat_trace(mat_mul(H, H))
        ok_T2 = (T2 == cmul((Fraction(4), Fraction(0)), TrH2))
        d2 = [[cscale(d[i][j], Fraction(2)) for j in range(n)] for i in range(n)]
        S2 = mat_add(d2, mat_conjT(d2)); dd2 = mat_mul(mat_conjT(d2), d2)
        T2b = mat_trace(mat_mul(S2, S2)); T3b = mat_trace(mat_mul(S2, dd2))
        T4b = mat_trace(mat_mul(dd2, dd2))
        ok_hom = (T2b == cmul((Fraction(4), Fraction(0)), T2)
                  and T3b == cmul((Fraction(8), Fraction(0)), T3)
                  and T4b == cmul((Fraction(16), Fraction(0)), T4))
        S0 = mat_add(H, mat_conjT(H))
        ok_K = (all(S0[i][j] == twoH[i][j] for i in range(n) for j in range(n))
                and mat_trace(mat_mul(S0, S0)) == T2)
        record("C%d potential second variation" % ci, ok_S and ok_T2 and ok_hom and ok_K,
               "S=2H (K cancels); T2=4TrH^2; T3,T4 homogeneous cubic/quartic in d "
               "(=> const and linear parts vanish); quadratic part of V = "
               "lambda v^2 Tr H^2, K-independent (appH L4579-4582)")
    # Controls
    Hb = antihermitianize(rand_cmat(n, None))
    db = mat_add(Hb, rand_cmat(n, None))   # inject non-anti-Hermitian K
    Sb = mat_add(db, mat_conjT(db))
    twoHb = [[cscale(Hb[i][j], Fraction(2)) for j in range(n)] for i in range(n)]
    fires1 = not all(Sb[i][j] == twoHb[i][j] for i in range(n) for j in range(n))
    expect_fire("C-CTRL1 non-anti-Hermitian K injection (S != 2H)", fires1)
    Hc = hermitianize(rand_cmat(n, None))
    Kc = rand_cmat(n, None)               # NOT antihermitized
    dc = mat_add(Hc, Kc)
    Sc = mat_add(dc, mat_conjT(dc))
    twoHc = [[cscale(Hc[i][j], Fraction(2)) for j in range(n)] for i in range(n)]
    fires2 = not all(Sc[i][j] == twoHc[i][j] for i in range(n) for j in range(n))
    expect_fire("C-CTRL2 wrong Hermitian projection (S != 2H)", fires2)

# ---------------------------------------------------------------- Check D
# 4D Euclidean Ricci scalar of g = Omega^2 delta for general polynomial
# Omega(x): R = -6 Omega^{-3} Box Omega.  Then the appH L4968-4970 chain with
# Omega = 1 + sigma/v:  sqrt(g) R = -6 Box(sigma)/v + 6 (partial sigma)^2/v^2
# - 3 Box(sigma^2)/v^2 pointwise; the outer terms are divergences, so
# int sqrt(g) R = int 6 (partial sigma)^2/v^2 mod total derivatives.
def check_D():
    import sympy as sp
    x = sp.symbols("x0:4", real=True)

    def conformal_ricci(Omega):
        DO = [sp.diff(Omega, x[a]) for a in range(4)]
        G = [[[sp.Rational(0)] * 4 for _ in range(4)] for _ in range(4)]
        for l in range(4):
            for mu in range(4):
                for nu in range(4):
                    G[l][mu][nu] = (DO[mu] * int(l == nu) + DO[nu] * int(l == mu)
                                    - DO[l] * int(mu == nu)) / Omega
        Rdiag = []
        for mu in range(4):
            acc = sp.Rational(0)
            for rho in range(4):
                t1 = sp.diff(G[rho][mu][mu], x[rho])
                t2 = sp.diff(G[rho][mu][rho], x[mu])
                s3 = sum(G[rho][rho][lam] * G[lam][mu][mu] for lam in range(4))
                s4 = sum(G[rho][mu][lam] * G[lam][rho][mu] for lam in range(4))
                acc = acc + t1 - t2 + s3 - s4
            Rdiag.append(acc)
        R = sum(Rdiag) / Omega**2
        boxO = sum(sp.diff(Omega, x[a], 2) for a in range(4))
        return R, boxO

    ra, rb, rc, rd = (sp.Rational(1, 3), sp.Rational(-2, 5),
                      sp.Rational(1, 7), sp.Rational(3, 4))
    Om1 = 1 + ra * x[0]**2 + rb * x[1] * x[2] + rc * x[0] * x[3]
    Om2 = 1 + ra * x[1]**2 + rb * x[0] * x[1] + rc * x[3]**2 + rd * x[2] * x[0]
    for nm, Om in [("D1", Om1), ("D2", Om2)]:
        R, boxO = conformal_ricci(Om)
        id_ok = sp.cancel(sp.together(R + 6 * boxO / Om**3)) == 0
        wrong = sp.cancel(sp.together(R + 5 * boxO / Om**3))
        record(nm + " Ricci conformal identity", id_ok,
               "R[g = Omega^2 delta] = -6 Omega^{-3} Box Omega exactly "
               "(sympy, polynomial Omega)")
        expect_fire(nm + "-CTRL wrong curvature coefficient 5", wrong != 0)
    # sigma chain (appH L4968-4970)
    v = sp.symbols("v", positive=True)
    sig = sp.Rational(1, 2) * x[0]**2 + sp.Rational(-1, 3) * x[1] * x[2] + x[3]**2
    Om = 1 + sig / v
    R, _ = conformal_ricci(Om)
    sqg = Om**4
    lap = lambda f: sum(sp.diff(f, x[a], 2) for a in range(4))
    rhs = -6 * lap(sig) / v + 6 * sum(sp.diff(sig, x[a])**2 for a in range(4)) / v**2 \
          - 3 * lap(sig**2) / v**2
    diff = sp.expand(sp.numer(sp.together(sqg * R - rhs)))
    record("D3 sigma chain identity", diff == 0,
           "sqrt(g) R = -6 Box(sigma)/v + 6 (partial sigma)^2/v^2 - 3 Box(sigma^2)/v^2 "
           "pointwise; outer two terms are divergences => int sqrt(g) R = int "
           "6 (partial sigma)^2/v^2 mod total derivatives (appH L4968-4970)")

# ---------------------------------------------------------------- Check E
def check_E():
    ok = (Fraction(6, 192) == Fraction(1, 32))
    record("E1 sub-step-(a) normalisation arithmetic", ok,
           "6/192 = 1/32 exactly: induced (1/16piG_eff)*6/v^2 with "
           "1/(16piG_eff) = N0 LUV^2/(192 pi^2) equals the displayed "
           "N0 LUV^2/(32 pi^2 v^2) (appH L4975-4977), in magnitude; sign per "
           "the stated Euclidean-section convention. tr E(sigma) consumed as "
           "displayed (appH L4972), not re-derived")
    expect_fire("E-CTRL1 wrong denominator 193", not (Fraction(6, 193) == Fraction(1, 32)))
    expect_fire("E-CTRL2 dropped factor 6", not (Fraction(1, 192) == Fraction(1, 32)))

if __name__ == "__main__":
    random.seed(231)
    check_A()
    check_B()
    check_C()
    check_D()
    check_E()
    npass = sum(1 for _, ok, _ in RESULTS if ok)
    nfail = sum(1 for _, ok, _ in RESULTS if not ok)
    if nfail == 0:
        print("ALL CHECKS PASS (%d pass / 0 fail)" % npass)
    else:
        print("FAILURES PRESENT (%d pass / %d fail)" % (npass, nfail))
    sys.exit(0 if nfail == 0 else 1)
