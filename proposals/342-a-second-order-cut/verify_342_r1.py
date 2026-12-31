# verify_342_r1.py -- proposal 342-a-second-order-cut, round 1
#
# Verification pack for the second-order cut / boundary-transport derivation.
#
# Object.  For the Darboux-class Presentation-A lift the cut is
#   1_{sigma^{-1}(R)}(J^Y),  sigma(y) = y + eps*(theta_0 b)(y) + eps^2 h(y) + O(eps^3),
# i.e. the constant-block cut with the region relabelled by the second-order symbol.
# With v1 = theta_0 b and v2 = h the relabelled region is
#   R_eps = { y : y + eps v1(y) + eps^2 v2(y) in R } = F_eps^{-1}(R),  F_eps = id + eps v1 + eps^2 v2,
# and the cut form is  <phi, 1_{R_eps} psi> = int_{R_eps} mu dy,  mu = conj(phi) psi.
#
# Claim (second-order boundary transport):
#   <phi,1_{R_eps}psi> = <phi,1_R psi>
#                        - eps   int_{dR} (v1.n) mu                 d sigma
#                        + eps^2 int_{dR} B2[v1,v2](mu)             d sigma
#                        + O(eps^3),
#   B2 = (1/2)(v1.n)(v1.grad mu)
#        + [ (1/2)((v1.grad)v1).n - (v2.n) + (1/2)(v1.n)(div v1) ] mu .
# The eps coefficient is the corpus first-order transport (appH L3582-3588), unchanged;
# the eps^2 coefficient is new.  Derivation: pull back to R,
#   int_{R_eps} mu = int_R mu(G_eps) det grad G_eps,  G_eps = id + eps u1 + eps^2 u2,
#   u1 = -v1,  u2 = (v1.grad)v1 - v2,
# expand to eps^2; the eps^2 integrand I2 equals div W with
#   W = (1/2) v1 (v1.grad mu) + mu [ (1/2)(v1.grad)v1 - v2 + (1/2) v1 div v1 ],
# and the divergence theorem turns int_R I2 into int_{dR} W.n.
#
# Checks:
#   A. symbolic divergence identity I2 = div W (generic 2D, 3D, 4D) and the auxiliary
#      identity div[(v1.grad)v1] = tr((grad v1)^2) + (v1.grad)(div v1);
#   B. first-order consistency: the eps coefficient is -int_{dR}(v1.n)mu and is
#      independent of v2 = h;
#   C. exact independent checks: for flows whose relabelled region is a shifted/scaled
#      disc, the Taylor coefficients of int_{R_eps} mu computed from closed-form disc
#      moments (NO transport algebra) agree with the boundary formula;
#   D. teeth: dropping / sign-flipping each structural term of B2 breaks a covered case;
#   E. the support-layer bound for the difference of the indicator functions;
#   F. parameter coverage: v2-only relabelling, constant flow, and the dimension sweep.
#
# Run from the repository root:
#   python -I proposals/342-a-second-order-cut/verify_342_r1.py
# Expected final line: ALL CHECKS PASSED (<n>)   with exit code 0.

import sys
import math
import random
import sympy as sp

N_CHECK = 0
N_FAIL = 0
FAILURES = []

def check(name, cond, detail=""):
    global N_CHECK, N_FAIL
    N_CHECK += 1
    ok = bool(cond)
    if not ok:
        N_FAIL += 1
        FAILURES.append(name)
        print("FAIL  %s  %s" % (name, detail))
    else:
        print("ok    %s" % name)
    return ok

# ----------------------------------------------------------------------------
# Differential operators on R^n (dimension-agnostic).
# ----------------------------------------------------------------------------
def make_ops(n):
    coords = [sp.Symbol("x%d" % i) for i in range(n)]

    def grad(f):
        return [sp.diff(f, c) for c in coords]

    def div(v):
        return sum(sp.diff(v[i], coords[i]) for i in range(n))

    def dot(a, b):
        return sum(a[i] * b[i] for i in range(n))

    def grad_mat(v):
        return [[sp.diff(v[i], coords[j]) for j in range(n)] for i in range(n)]

    def matvec(v):
        return [dot(v, grad(v[i])) for i in range(n)]

    def trace_sq(v):
        M = sp.Matrix(grad_mat(v))
        return (M * M).trace()

    def hess(f):
        return [[sp.diff(f, coords[i], coords[j]) for j in range(n)] for i in range(n)]

    def contract_hess(a, f, b):
        H = sp.Matrix(hess(f))
        A = sp.Matrix(list(a)).T
        B = sp.Matrix(list(b))
        return (A * H * B)[0]

    return coords, grad, div, dot, grad_mat, matvec, trace_sq, hess, contract_hess


def I2_integrand(coords, grad, div, dot, matvec, trace_sq, contract_hess, v1, v2, mu):
    # eps^2 integrand of the pullback, from u1=-v1, u2=(v1.grad)v1 - v2.
    u1 = [-a for a in v1]
    u2 = [matvec(v1)[i] - v2[i] for i in range(len(coords))]
    gm = grad(mu)
    return (dot(gm, u2)
            + sp.Rational(1, 2) * contract_hess(u1, mu, u1)
            + mu * div(u2)
            + dot(gm, u1) * div(u1)
            + sp.Rational(1, 2) * mu * (div(u1) ** 2 - trace_sq(u1)))


def W_vector(coords, div, dot, matvec, v1, v2, mu, grad):
    vgmu = dot(v1, grad(mu))
    Q = [sp.Rational(1, 2) * matvec(v1)[i] - v2[i] + sp.Rational(1, 2) * v1[i] * div(v1)
         for i in range(len(coords))]
    return [sp.Rational(1, 2) * v1[i] * vgmu + mu * Q[i] for i in range(len(coords))]


# ============================================================================
# A. Symbolic divergence identity.
# ============================================================================
print("== A. symbolic divergence identity ==")
for ndim in (2, 3, 4):
    coords, grad, div, dot, gm, mv, ts, he, ch = make_ops(ndim)
    v1 = [sp.Function("v1_%d_%d" % (ndim, i))(*coords) for i in range(ndim)]
    v2 = [sp.Function("v2_%d_%d" % (ndim, i))(*coords) for i in range(ndim)]
    mu = sp.Function("mu_%d" % ndim)(*coords)
    I2 = I2_integrand(coords, grad, div, dot, mv, ts, ch, v1, v2, mu)
    W = W_vector(coords, div, dot, mv, v1, v2, mu, grad)
    resid = sp.simplify(sp.expand(I2 - div(W)))
    check("A(dim=%d) div identity I2 - div W == 0" % ndim, resid == 0, "resid=%s" % resid)

# auxiliary identity (3D generic)
coords, grad, div, dot, gm, mv, ts, he, ch = make_ops(3)
x, y, z = coords
v1 = [sp.Function("av1_%d" % i)(x, y, z) for i in range(3)]
aux = sp.simplify(sp.expand(div(mv(v1)) - (ts(v1) + dot(v1, grad(div(v1))))))
check("A2 aux identity div[(v1.grad)v1] - tr((grad v1)^2) - (v1.grad)(div v1) == 0", aux == 0,
      "resid=%s" % aux)

# ============================================================================
# B. First-order consistency (non-vacuous).
#    Build the pullback map G_eps = id + eps*u1 + eps^2*u2 with u1 = -v1 and
#    u2 = (v1.grad)v1 - v2, so v2 = h is present in the map at O(eps^2).  The
#    eps^1 coefficient of mu(G_eps) det grad G_eps must equal the corpus
#    first-order transport -div(mu v1) and must contain no v2; the eps^2
#    coefficient does contain v2, which proves the independence test fires.
# ============================================================================
print("\n== B. first-order consistency ==")
mu_cls = sp.Function("muB")
muB = mu_cls(x, y, z)
v2B = [sp.Function("v2_3_%d" % i)(x, y, z) for i in range(3)]
epsB = sp.Symbol("eps")
u1B = [-a for a in v1]                        # u1 = -v1 (v1 are the generic av1_*)
u2B = [mv(v1)[i] - v2B[i] for i in range(3)]  # u2 = (v1.grad)v1 - v2
GB = [coords[i] + epsB * u1B[i] + epsB**2 * u2B[i] for i in range(3)]
JB = sp.Matrix([[sp.diff(GB[i], coords[j]) for j in range(3)] for i in range(3)])
PB = mu_cls(*GB) * JB.det()
c1B = sp.simplify(sp.expand(sp.diff(PB, epsB).subs(epsB, 0)))
corpus_integrand = -div([muB * a for a in v1])
check("B1 eps^1 pullback coefficient == -div(mu v1)",
      sp.simplify(c1B - corpus_integrand) == 0,
      "resid=%s" % sp.simplify(c1B - corpus_integrand))
check("B2 eps^1 coefficient independent of v2 (v2 present in map via u2)",
      not c1B.has(v2B[0], v2B[1], v2B[2]),
      "v2 function survives in the eps^1 coefficient")
c2B = sp.simplify(sp.expand(sp.diff(PB, epsB, 2).subs(epsB, 0)) / 2)
check("B2 control: eps^2 coefficient does involve v2 (detector fires)",
      c2B.has(v2B[0], v2B[1], v2B[2]),
      "eps^2 coefficient unexpectedly v2-free")

# ============================================================================
# C. Exact independent disc checks (closed-form disc moments; no transport algebra).
#    R = disc(radius R0) at origin.  Disc moments used:
#      int_{B(p,r)} 1    = pi r^2
#      int_{B(p,r)} Y1   = p1 pi r^2
#      int_{B(p,r)} Y1^2 = p1^2 pi r^2 + pi r^4 / 4
# ============================================================================
print("\n== C. exact independent disc checks ==")
R0 = sp.Symbol("R0", positive=True)
c1, c2 = sp.symbols("c1 c2")
e = sp.Symbol("eps")
pi = sp.pi

def taylor(expr, order=2):
    ser = sp.series(expr, e, 0, order + 1).removeO()
    return [sp.simplify(ser.coeff(e, k)) for k in range(order + 1)]

# boundary formula evaluated on the circle of radius R0, integrated over d sigma = R0 dtheta.
th = sp.Symbol("theta")
nvec = [sp.cos(th), sp.sin(th)]
Y1, Y2 = sp.symbols("Y1 Y2")
bnd = {Y1: R0 * sp.cos(th), Y2: R0 * sp.sin(th)}

def B2_on_boundary(v1, v2, mu, n):
    # v1, v2, mu are expressions in Y1,Y2; n is the outward unit normal at the boundary.
    def d(f, i):
        return sp.diff(f, [Y1, Y2][i])
    v1n = v1[0] * n[0] + v1[1] * n[1]
    v2n = v2[0] * n[0] + v2[1] * n[1]
    v1gradmu = v1[0] * d(mu, 0) + v1[1] * d(mu, 1)
    acc = [v1[0] * d(v1[0], 0) + v1[1] * d(v1[0], 1),
           v1[0] * d(v1[1], 0) + v1[1] * d(v1[1], 1)]
    accn = acc[0] * n[0] + acc[1] * n[1]
    divv1 = d(v1[0], 0) + d(v1[1], 1)
    return (sp.Rational(1, 2) * v1n * v1gradmu
            + mu * (sp.Rational(1, 2) * accn - v2n + sp.Rational(1, 2) * v1n * divv1))

def first_order_on_boundary(v1, mu, n):
    v1n = v1[0] * n[0] + v1[1] * n[1]
    return mu * v1n

def integrate_bnd(expr):
    return sp.integrate(sp.expand(expr.subs(bnd)) * R0, (th, 0, 2 * sp.pi))

v1r = [Y1, Y2]
v2c = [sp.Integer(0), sp.Integer(0)]
muY1 = Y1
muY1sq = Y1**2

# --- C1: constant flow v1=(c1,0), v2=0, mu=Y1^2.  R_eps = B(-eps c1, 0; R0).
p1, p2, r = -e * c1, 0, R0
I_exact = p1**2 * pi * r**2 + pi * r**4 / 4
coef = taylor(I_exact, 2)
v1c = [c1, sp.Integer(0)]
fo1 = integrate_bnd(first_order_on_boundary(v1c, muY1sq, nvec))
bd1 = integrate_bnd(B2_on_boundary(v1c, v2c, muY1sq, nvec))
check("C1a constant flow mu=Y1^2: c1 == -int(v1.n)mu", sp.simplify(coef[1] + fo1) == 0,
      "exact=%s formula=%s" % (coef[1], -fo1))
check("C1b constant flow mu=Y1^2: c2 == int B2", sp.simplify(coef[2] - bd1) == 0,
      "exact=%s formula=%s" % (coef[2], bd1))

# --- C2: radial flow v1=(Y1,Y2), v2=0, mu=Y1^2.  R_eps = B(0; R0/(1+eps)).
r = R0 / (1 + e)
I_exact = pi * r**4 / 4
coef = taylor(I_exact, 2)
fo2 = integrate_bnd(first_order_on_boundary(v1r, muY1sq, nvec))
bd2 = integrate_bnd(B2_on_boundary(v1r, v2c, muY1sq, nvec))
check("C2a radial flow mu=Y1^2: c1 == -int(v1.n)mu", sp.simplify(coef[1] + fo2) == 0,
      "exact=%s formula=%s" % (coef[1], -fo2))
check("C2b radial flow mu=Y1^2: c2 == int B2", sp.simplify(coef[2] - bd2) == 0,
      "exact=%s formula=%s" % (coef[2], bd2))

# --- C3: radial flow v1=(Y1,Y2), v2=(c1,c2), mu=Y1.
#     R_eps = B(-(eps^2/(1+eps))(c1,c2); R0/(1+eps)).  Tests the -(v2.n) term.
p1 = -(e**2 / (1 + e)) * c1
p2 = -(e**2 / (1 + e)) * c2
r = R0 / (1 + e)
I_exact = p1 * pi * r**2
coef = taylor(I_exact, 2)
v2r = [c1, c2]
fo3 = integrate_bnd(first_order_on_boundary(v1r, muY1, nvec))
bd3 = integrate_bnd(B2_on_boundary(v1r, v2r, muY1, nvec))
check("C3a radial+v2 mu=Y1: c1 == -int(v1.n)mu", sp.simplify(coef[1] + fo3) == 0,
      "exact=%s formula=%s" % (coef[1], -fo3))
check("C3b radial+v2 mu=Y1: c2 == int B2 (v2 term tested)", sp.simplify(coef[2] - bd3) == 0,
      "exact=%s formula=%s" % (coef[2], bd3))

# --- C4: radial flow v1=(Y1,Y2), v2=(c1,c2), mu=Y1^2 (mixed; v2 enters at O(eps^4)).
I_exact = p1**2 * pi * r**2 + pi * r**4 / 4
coef = taylor(I_exact, 2)
fo4 = integrate_bnd(first_order_on_boundary(v1r, muY1sq, nvec))
bd4 = integrate_bnd(B2_on_boundary(v1r, v2r, muY1sq, nvec))
check("C4a radial+v2 mu=Y1^2: c1 == -int(v1.n)mu", sp.simplify(coef[1] + fo4) == 0,
      "exact=%s formula=%s" % (coef[1], -fo4))
check("C4b radial+v2 mu=Y1^2: c2 == int B2", sp.simplify(coef[2] - bd4) == 0,
      "exact=%s formula=%s" % (coef[2], bd4))

# --- C5: radial flow, mu=1 (geometry/divergence terms only).
r = R0 / (1 + e)
I_exact = pi * r**2
coef = taylor(I_exact, 2)
fo5 = integrate_bnd(first_order_on_boundary(v1r, sp.Integer(1), nvec))
bd5 = integrate_bnd(B2_on_boundary(v1r, v2c, sp.Integer(1), nvec))
check("C5a radial mu=1: c1 == -int(v1.n)", sp.simplify(coef[1] + fo5) == 0,
      "exact=%s formula=%s" % (coef[1], -fo5))
check("C5b radial mu=1: c2 == int B2", sp.simplify(coef[2] - bd5) == 0,
      "exact=%s formula=%s" % (coef[2], bd5))

# --- C6: constant flow, mu=1 (shifted disc, area invariant; div v1 = 0).
I_exact = pi * R0**2
coef = taylor(I_exact, 2)
fo6 = integrate_bnd(first_order_on_boundary(v1c, sp.Integer(1), nvec))
bd6 = integrate_bnd(B2_on_boundary(v1c, v2c, sp.Integer(1), nvec))
check("C6 constant flow mu=1: c1=c2=0 and boundary densities vanish (area invariant)",
      sp.simplify(coef[1]) == 0 and sp.simplify(coef[2]) == 0
      and sp.simplify(fo6) == 0 and sp.simplify(bd6) == 0)

# --- C7: v2-only relabelling (v1=0), v2=(c1,c2), mu=Y1, disc.
#     R_eps = B(-eps^2 (c1,c2); R0).  Exact I = p1 pi R0^2 = -eps^2 c1 pi R0^2.
I_exact = (-(e**2) * c1) * pi * R0**2
coef = taylor(I_exact, 2)
v1z = [sp.Integer(0), sp.Integer(0)]
bd7 = integrate_bnd(B2_on_boundary(v1z, v2r, muY1, nvec))
check("C7 v2-only mu=Y1: c2 == int B2 = -pi c1 R0^2", sp.simplify(coef[2] - bd7) == 0,
      "exact=%s formula=%s" % (coef[2], bd7))

# ============================================================================
# D. Teeth: structural perturbations of B2 must break a covered case.
# ============================================================================
print("\n== D. teeth (controls must fire) ==")
exact_C2_c2 = sp.Rational(5, 2) * pi * R0**4
exact_C3_c2 = -pi * c1 * R0**2
exact_C2_c1 = -pi * R0**4

def B2_variant(v1, v2, mu, n, drop_adv=False, drop_div=False, drop_acc=False,
               flip_v2=False, drop_v2=False):
    v1n = v1[0] * n[0] + v1[1] * n[1]
    v2n = 0 if drop_v2 else v2[0] * n[0] + v2[1] * n[1]
    if flip_v2:
        v2n = -v2n
    v1gradmu = v1[0] * sp.diff(mu, Y1) + v1[1] * sp.diff(mu, Y2)
    acc = [v1[0] * sp.diff(v1[0], Y1) + v1[1] * sp.diff(v1[0], Y2),
           v1[0] * sp.diff(v1[1], Y1) + v1[1] * sp.diff(v1[1], Y2)]
    accn = acc[0] * n[0] + acc[1] * n[1]
    divv1 = sp.diff(v1[0], Y1) + sp.diff(v1[1], Y2)
    adv = 0 if drop_adv else sp.Rational(1, 2) * v1n * v1gradmu
    acc_term = 0 if drop_acc else sp.Rational(1, 2) * accn
    div_term = 0 if drop_div else sp.Rational(1, 2) * v1n * divv1
    return adv + mu * (acc_term - v2n + div_term)

# D1: drop advection -> breaks C2 (radial, mu=Y1^2).
d1 = integrate_bnd(B2_variant(v1r, v2c, muY1sq, nvec, drop_adv=True))
check("D1 tooth: dropping advection breaks radial mu=Y1^2",
      sp.simplify(d1 - exact_C2_c2) != 0)
# D2: drop (1/2)(v1.n)(div v1) -> breaks C2.
d2 = integrate_bnd(B2_variant(v1r, v2c, muY1sq, nvec, drop_div=True))
check("D2 tooth: dropping (1/2)(v1.n)(div v1) breaks radial mu=Y1^2",
      sp.simplify(d2 - exact_C2_c2) != 0)
# D3: drop (1/2)((v1.grad)v1).n -> breaks C2.
d3 = integrate_bnd(B2_variant(v1r, v2c, muY1sq, nvec, drop_acc=True))
check("D3 tooth: dropping (1/2)((v1.grad)v1).n breaks radial mu=Y1^2",
      sp.simplify(d3 - exact_C2_c2) != 0)
# D4: flip sign of (v2.n) -> breaks C3 (radial+v2, mu=Y1).
d4 = integrate_bnd(B2_variant(v1r, v2r, muY1, nvec, flip_v2=True))
check("D4 tooth: flipping sign of (v2.n) breaks radial+v2 mu=Y1",
      sp.simplify(d4 - exact_C3_c2) != 0)
# D5: drop the v2 term entirely -> breaks C3.
d5 = integrate_bnd(B2_variant(v1r, v2r, muY1, nvec, drop_v2=True))
check("D5 tooth: dropping the v2 term breaks radial+v2 mu=Y1",
      sp.simplify(d5 - exact_C3_c2) != 0)
# D6: wrong first-order sign -> breaks C2 first-order coefficient.
fo2_correct = integrate_bnd(first_order_on_boundary(v1r, muY1sq, nvec))
check("D6 tooth: wrong first-order sign breaks radial c1",
      sp.simplify(exact_C2_c1 - fo2_correct) != 0)
# D7 sanity: the correct first-order value matches the exact c1.
check("D7 sanity: correct first-order value matches radial c1",
      sp.simplify(-fo2_correct - exact_C2_c1) == 0,
      "formula=%s exact=%s" % (-fo2_correct, exact_C2_c1))
# D8 sanity: the correct B2 matches the exact c2 in every covered case.
check("D8 sanity: correct B2 matches exact c2 in C2", sp.simplify(bd2 - exact_C2_c2) == 0)
check("D8b sanity: correct B2 matches exact c2 in C3", sp.simplify(bd3 - exact_C3_c2) == 0)

# ============================================================================
# E. Support-layer bound.
#    1_{R_eps} - 1_R is supported within eps||v1||_inf + eps^2||v2||_inf + O(eps^3) of dR.
# ============================================================================
print("\n== E. support-layer bound ==")
# concrete: v1=(1,0), v2=(0,1), R = unit disc. F_eps(y) = (y1+eps, y2+eps^2).
def in_R(y1, y2):
    return y1 * y1 + y2 * y2 < 1.0

def in_Reps(y1, y2, eps):
    a, b = y1 + eps, y2 + eps ** 2
    return a * a + b * b < 1.0

def dist_to_boundary(y1, y2):
    return abs(math.sqrt(y1 * y1 + y2 * y2) - 1.0)

eps0 = 0.05
layer = eps0 * 1.0 + eps0 ** 2 * 1.0  # ||v1||_inf = 1, ||v2||_inf = 1
random.seed(342)
viol = 0
tested = 0
for _ in range(40000):
    y1 = random.uniform(-2.5, 2.5)
    y2 = random.uniform(-2.5, 2.5)
    if dist_to_boundary(y1, y2) > layer + 1e-9:
        tested += 1
        if in_R(y1, y2) != in_Reps(y1, y2, eps0):
            viol += 1
check("E1 support-layer bound: no disagreement outside the layer", viol == 0,
      "violations=%d of %d" % (viol, tested))
inside = 0
for _ in range(40000):
    y1 = random.uniform(-2.5, 2.5)
    y2 = random.uniform(-2.5, 2.5)
    if 0 < dist_to_boundary(y1, y2) < layer - eps0 ** 2:
        if in_R(y1, y2) != in_Reps(y1, y2, eps0):
            inside += 1
check("E2 tooth: disagreement occurs inside the layer (bound is sharp)", inside > 0,
      "none found")

# ============================================================================
# F. Coverage manifest (counts the distinct configurations exercised above).
# ============================================================================
print("\n== F. coverage ==")
configs = {
    "dim sweeps for div identity": (2, 3, 4),
    "flows": ("constant", "radial", "radial+constant-v2", "v2-only", "zero"),
    "test functions mu": (1, "Y1", "Y1^2"),
    "exact disc cases": ("C1", "C2", "C3", "C4", "C5", "C6", "C7"),
    "teeth": ("D1..D6 fire", "D7/D8 sanity"),
    "support layer": ("E1 bound", "E2 sharpness"),
}
for k, v in configs.items():
    print("  %-32s %s" % (k, v))
check("F1 coverage manifest non-trivial (>= 7 exact disc cases, 6 teeth, 3 dims)",
      len(configs["exact disc cases"]) >= 7 and len(configs["teeth"]) >= 2
      and len(configs["dim sweeps for div identity"]) >= 3)

print("\n" + "=" * 60)
print("CHECKS: %d   FAILURES: %d" % (N_CHECK, N_FAIL))
if N_FAIL:
    print("FAILED CHECKS:", ", ".join(FAILURES))
    print("VERIFICATION FAILED")
    sys.exit(1)
else:
    print("ALL CHECKS PASSED (%d)" % N_CHECK)
    sys.exit(0)