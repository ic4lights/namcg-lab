# -*- coding: utf-8 -*-
# Script 132A-r2: module-level algebra for round 2 of item 132.
#
# Convention pin (F2 / F4-epsilon; routine choice within the core; no status
# label touched; spacetime stays emergent): the printed class relations
# (appH L1616-1636) are read with standard Einstein summation, the raised
# index pair of the array R_ab{}^{cd} being the eta-eta raise of the lowered
# frame components. Then the D_e coefficient of the class-standard double
# bracket sum_a eta^{aa}[D_a,[D_a,D_x]] is the eta-WEIGHTED contraction of
# the raised array, equal to +/-Ric on every frame; this is the reading under
# which the recorded identification R_ab{}^{ae} = -Ric_b{}^e (appH L1630,
# verified incl. Schwarzschild/Kasner/de Sitter) and the finite-N Clifford
# record [D^a,[D_a,D_b]] = R_ab{}^{ae}D_e = 12 D_b (appH L1742) hold. The
# unweighted substitution trace of the LOWERED components,
#   U_xa := sum_b R_bxba,
# is retained only as a named diagnostic; its algebraic relation to the
# weighted Ricci trace (F1, sign +2) is checked frame-free at A2 and on the
# four geometric frames in script 132B-r2.
#
# Expectation for script B (replaces the r1 header line flagged in J7): the
# class-standard re-entry equals sR * Ric_b{}^e f^b (mixed), i.e. -Ric_b{}^e
# f^b at the L1630 identification sign sR = -1, on all frames and all (x,a).
#
# Checks: A1 so(3,1) closure of the S-action; A2 frame-free F1 identity with
# an injected wrong-sign positive control; A3 t_a-repair commutator algebra
# (F4-delta); A7 the L1742 Clifford model (weighted bracket uniformly 12;
# unweighted bracket non-uniform: control for the convention pin; ghost
# eigenvalues 12/8/16/4 + scalar kernel on the 16 Dirac bilinears).
# Exit 0 + "SUMMARY 132A-r2: n/n PASS" iff all pass; controls that fail to
# fire are reported as CONTROL-DEAD and fail the run.
import sys
import sympy as sp

PASS, FAIL = [], []


def chk(name, ok, extra=""):
    (PASS if ok else FAIL).append(name)
    print(("PASS " if ok else "FAIL ") + name
          + (("  " + extra) if extra else ""))


def rec(name, msg):
    print("REC " + name + ": " + msg)


def fired(name, fn):
    """Positive control: fn injects a fault into the guard under test and
    returns True iff the guard rejects the fault (raises or flags).  False
    or an unexpected error means the guard is dead (memory rule: every
    guard ships a firing control)."""
    try:
        ok = bool(fn())
    except AssertionError:
        chk("CONTROL-ERROR:" + name, False,
            "control itself raised unexpectedly")
        return False
    if ok:
        print("GUARD-FIRED " + name)
        return True
    chk("CONTROL-DEAD:" + name, False,
        "guard did not react to the injected fault")
    return False


ETA = (-1, 1, 1, 1)
n = 4


def me(p, q):
    """Metric component eta_{pq} (diagonal frame metric)."""
    return ETA[p] if p == q else 0


def Sname(p, q):
    """Canonical antisymmetric generator label: S_{pq}, p<q, with sign."""
    if p == q:
        return None, 0
    if p < q:
        return (p, q), 1
    return (q, p), -1


# ---------------- A1: S-action closes so(3,1) --------------------------
# [S_cd, D_a] = eta_ad D_c - eta_ac D_d (appH L1619) gives the vector-
# representation matrices (M_cd)^p{}_a = eta_ad d^p_c - eta_ac d^p_d:
# nonzero entries M[c,d] = eta_dd, M[d,c] = -eta_cc.
_MM = {}


def Mmat(c, d):
    key = (c, d)
    if key not in _MM:
        Mm = sp.zeros(n, n)
        Mm[c, d] = ETA[d]
        Mm[d, c] = -ETA[c]
        _MM[key] = Mm
    return _MM[key]


def so_closure():
    ok = True
    keys = [(c, d) for c in range(n) for d in range(n) if c < d]
    for (c, d) in keys:
        for (e, f) in keys:
            lhs = sp.expand(Mmat(c, d) * Mmat(e, f)
                            - Mmat(e, f) * Mmat(c, d))
            # [S_cd,S_ef] = eta_de S_cf - eta_ce S_df
            #             - eta_df S_ce + eta_cf S_de
            rhs = sp.zeros(n, n)
            for coeff, p, q in ((me(d, e), c, f), (-me(c, e), d, f),
                                (-me(d, f), c, e), (me(c, f), d, e)):
                k, s = Sname(p, q)
                if k is not None and coeff != 0:
                    rhs = rhs + coeff * s * Mmat(k[0], k[1])
            if sp.simplify(lhs - rhs) != sp.zeros(n, n):
                ok = False
                rec("A1.mismatch", str(((c, d), (e, f))))
    return ok


def _a1_control():
    # A generator scaled by 2 must break closure (the checker is sensitive).
    keep = dict(_MM)
    _MM[(0, 1)] = 2 * _MM[(0, 1)]
    bad = not so_closure()
    _MM.clear()
    _MM.update(keep)
    return bad


chk("A1.S-action-so-closure", so_closure(),
    "[S_cd,D_a]=eta_ad D_c-eta_ac D_d closes so(3,1) over all 15 pairs")
fired("A1.perturbed-generator-detected-control", _a1_control)

# ---------------- A2: frame-free F1 identity (+2), with wrong-sign control
Rsym = {}
for b in range(n):
    for x in range(n):
        for a in range(n):
            Rsym[(b, x, a)] = sp.Symbol('r%d%d%d' % (b, x, a))
Wt, Uw, Neg = {}, {}, {}
for x in range(n):
    for a in range(n):
        Wt[(x, a)] = sum(ETA[b] * Rsym[(b, x, a)] for b in range(n))
        Uw[(x, a)] = sum(Rsym[(b, x, a)] for b in range(n))
        Neg[(x, a)] = sum(Rsym[(b, x, a)]
                          for b in range(n) if ETA[b] == -1)


def ident_ok(d):
    return sp.expand(d) == 0


okA2 = all(ident_ok(Uw[(x, a)] - (Wt[(x, a)] + 2 * Neg[(x, a)]))
           for x in range(n) for a in range(n))
chk("A2.unweighted=weighted+2Neg-framefree", okA2,
    "U_xa = W_xa + 2*sum_{eta^bb=-1} r_bxba for all (x,a), generic r "
    "(F1 corrected sign, frame-free)")


def _a2_control():
    bad = ident_ok(Uw[(1, 1)] - (Wt[(1, 1)] - 2 * Neg[(1, 1)]))
    d = sp.expand(Uw[(1, 1)] - (Wt[(1, 1)] - 2 * Neg[(1, 1)]))
    return (not bad) and d == 4 * Rsym[(0, 1, 1)]


fired("A2.minus2-sign-rejected-control", _a2_control)

# ---------------- A3: t_a repair (F4-delta) ----------------------------
# D_a -> e_a + t_a * id (t_a a function): [e_c+t_c, e_e+t_e] =
# [e_c,e_e] + (e_c(t_e) - e_e(t_c)) * id on functions: no delta-type
# D-coefficient terms (the spurious terms of the r1 B5 model, J15).
u, v = sp.symbols('u v')
fT = sp.Function('f')(u, v)
t0 = sp.Function('t0')(u, v)
t1 = sp.Function('t1')(u, v)


class VF(object):
    """Vector field a(u,v) d/du + b(u,v) d/dv."""

    def __init__(self, a, b):
        self.a, self.b = sp.expand(a), sp.expand(b)

    def __call__(self, expr):
        return sp.expand(self.a * sp.diff(expr, u)
                         + self.b * sp.diff(expr, v))


def vfbracket(X, Y):
    return VF(X(Y.a) - Y(X.a), X(Y.b) - Y(X.b))


Xc, Ye = VF(sp.sin(v), u**2), VF(u * v, sp.cos(u))
op1 = lambda g: sp.expand(Xc(g) + t0 * g)
op2 = lambda g: sp.expand(Ye(g) + t1 * g)
comm_f = sp.expand(op1(op2(fT)) - op2(op1(fT)))
bracket_on_f = vfbracket(Xc, Ye)(fT)
dt_part = sp.expand(Xc(t1) - Ye(t0)) * fT
resid = sp.expand(comm_f - (bracket_on_f + dt_part))
chk("A3.t-repair-no-D-delta", resid == 0,
    "[e_c+t_c,e_e+t_e]f = [e_c,e_e]f + (e_c(t_e)-e_e(t_c)) f exactly: "
    "t enters only the identity component (F4-delta)")


def _a3_control():
    spurious = sp.expand(resid + t0 * fT)
    return sp.simplify(spurious) != 0


fired("A3.zero-order-contamination-detected-control", _a3_control)

# ---------------- A7: L1742 Clifford model ------------------------------
I2 = sp.eye(2)
Z2 = sp.zeros(2, 2)
sx = sp.Matrix([[0, 1], [1, 0]])
sy = sp.Matrix([[0, -sp.I], [sp.I, 0]])
sz = sp.Matrix([[1, 0], [0, -1]])
gD = [sp.Matrix(sp.BlockMatrix([[I2, Z2], [Z2, -I2]])),
      sp.Matrix(sp.BlockMatrix([[Z2, sx], [-sx, Z2]])),
      sp.Matrix(sp.BlockMatrix([[Z2, sy], [-sy, Z2]])),
      sp.Matrix(sp.BlockMatrix([[Z2, sz], [-sz, Z2]]))]
# Lorentzian (-,+,+,+) generators: gam_a = i * gamma_a^{Dirac}:
# gam_0^2 = -1 (anti-Hermitian), gam_i^2 = +1 (Hermitian).
G = [sp.simplify(sp.I * gD[i]) for i in range(4)]
cliff = all(sp.simplify(G[a] * G[b] + G[b] * G[a])
            == sp.zeros(4, 4) if a != b
            else sp.simplify(G[a] * G[a]) == ETA[a] * sp.eye(4)
            for a in range(4) for b in range(4))
chk("A7.clifford-relations", cliff, "{gamma_a,gamma_b} = 2 eta_ab")


def com(A, B):
    return sp.simplify(A * B - B * A)


def dbl(bidx, weighted):
    tot = sp.zeros(4, 4)
    for a in range(4):
        w = ETA[a] if weighted else 1
        tot = tot + w * com(G[a], com(G[a], G[bidx]))
    return sp.simplify(tot)


uniform12 = all(sp.simplify(dbl(b, True) - 12 * G[b]) == sp.zeros(4, 4)
                for b in range(4))
chk("A7.weighted-double-bracket-uniform-12", uniform12,
    "sum_a eta^aa [gamma_a,[gamma_a,gamma_b]] = 12 gamma_b for all b "
    "(appH L1742: R_ab{}^{ae}D_e = 12 D_b; Ric_b{}^e = -12 d_b^e under "
    "the L1630 identification sR = -1)")


def eig_of(Vb):
    for cand in (4, 8, 12, 16):
        if all(sp.simplify(Vb - cand * G[b]) == sp.zeros(4, 4)
               for b in range(4)):
            return cand
    return None


mixv = []
for b in range(4):
    Vb = sp.simplify(dbl(b, False))
    lam = None
    for cand in (4, 8, 12, 16):
        if sp.simplify(Vb - cand * G[b]) == sp.zeros(4, 4):
            lam = cand
    mixv.append(lam)
chk("A7.unweighted-bracket-nonuniform", mixv == [12, 4, 4, 4],
    "sum_a [gamma_a,[gamma_a,gamma_b]] = %s gamma_b: non-uniform, so the "
    "uniform 12 of L1742 pins the eta-weighted reading (F2 control)"
    % str(mixv))

# ghost spectrum on the 16 Dirac bilinears
g5 = sp.simplify(G[0] * G[1] * G[2] * G[3])
basis = [("scalar", sp.eye(4))]
for mu in range(4):
    basis.append(("vector%d" % mu, G[mu]))
for a in range(4):
    for b in range(a + 1, 4):
        basis.append(("bivector%d%d" % (a, b),
                      sp.simplify(com(G[a], G[b]))))
for mu in range(4):
    basis.append(("axial%d" % mu, sp.simplify(g5 * G[mu])))
basis.append(("pseudoscalar", g5))
EXPECT = {"scalar": 0, "pseudoscalar": 16}
for mu in range(4):
    EXPECT["vector%d" % mu] = 12
    EXPECT["axial%d" % mu] = 4
for a in range(4):
    for b in range(a + 1, 4):
        EXPECT["bivector%d%d" % (a, b)] = 8


def ghostop(T):
    tot = sp.zeros(4, 4)
    for a in range(4):
        tot = tot + ETA[a] * com(G[a], com(G[a], T))
    return sp.simplify(tot)


spec_ok = True
for nm, T in basis:
    lam = EXPECT[nm]
    if sp.simplify(ghostop(T) - lam * T) != sp.zeros(4, 4):
        spec_ok = False
        rec("A7.spectrum.fail", nm)
chk("A7.ghost-eigenvalues-12-8-16-4-kernel-scalars", spec_ok,
    "sum_a eta^aa[gamma_a,[gamma_a,.]] on End(C^4): vector 12, bivector "
    "8, pseudoscalar 16, axial 4, scalar kernel (appH L1742 record "
    "'kernel the scalars and eigenvalues 12,8,16,4')")

print("SUMMARY 132A-r2: %d/%d PASS" % (len(PASS), len(PASS) + len(FAIL)))
if FAIL:
    print("FAILED:", FAIL)
    sys.exit(1)
sys.exit(0)
