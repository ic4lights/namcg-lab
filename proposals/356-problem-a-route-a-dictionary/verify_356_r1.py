# verify_356_r1.py -- proposal 356, round 1 (Problem A, route (a))
#
# Independent verification and decomposition of:
#  (1) the kinetic-sign no-go recorded at chapters/appH-microscopic-proofs.tex
#      L11905 ("Kinetic-sign content of Assumption ass:dictionary: a no-go for
#      quadratic transfers on real data (not closure)");
#  (2) the transfer computation of the paragraph "Overall sign of the tree-level
#      transfer of the quartic term on a constant background (not closure)"
#      (appH L3208-3234);
#  (3) the R2 (Euclidean contraction, sign to Problem E) variant revived by the
#      author decision of 2026-12-31 (reports/ledger.md).
#
# Corpus inputs taken as recorded (NOT re-derived here):
#  - the Weyl identity [Xbar^mu, W(f)] = i W(Theta_bar^{mu beta} partial_beta f)
#    (appH L3216);
#  - the trace pairing Tr W(a) W(b) = (2 pi)^{-2} |Pf Theta|^{-1} int a b
#    (appH L3216, "the trace pairing of the paragraph on explicit Weyl data",
#    Remark rem:ch3-trace-quadratic);
#  - eq:NC [Xhat^mu, Xhat^nu] = i Theta^{mu nu} with Hermitian Xhat
#    (chapters/ch03-matrix-action.tex L99-106);
#  - the energy criterion of appH L3228 (its exact algebra is re-derived
#    independently in CHECK 7a below).
#
# Run:  python -I proposals/356-problem-a-route-a-dictionary/verify_356_r1.py
# Expected: every line prints PASS, final line "ALL CHECKS PASS", exit code 0.
# Every positive check has a paired negative control or teeth; the script exits
# nonzero on any unexpected result.

import sys
import itertools
import random

import sympy as sp
import numpy as np

FAILURES = []
NCHECKS = 0
random.seed(356)
np.random.seed(356)

def check(name, cond, detail=""):
    global NCHECKS
    NCHECKS += 1
    cond = bool(cond)
    if not cond:
        FAILURES.append(name)
    print("[%s] %s%s" % ("PASS" if cond else "FAIL", name,
                         ("  (" + detail + ")") if detail else ""))

def must_fail(name, fn):
    """Negative control: fn() must raise or return False, else no teeth."""
    global NCHECKS
    NCHECKS += 1
    try:
        ok = fn()
    except Exception:
        ok = False
    if ok:
        FAILURES.append(name + " (control)")
    print("[%s] control: %s" % ("PASS" if not ok else "FAIL", name))

# ---------------------------------------------------------------- setup
# eta = diag(-1,+1,+1,+1), signature (-,+,+,+), convention of the manuscript.
eta = sp.diag(-1, 1, 1, 1)

# generic real antisymmetric Theta^{mu nu}, six independent symbols
t = sp.symbols("t1:7")
Theta = sp.zeros(4, 4)
Theta[0, 1], Theta[0, 2], Theta[0, 3] = t[0], t[1], t[2]
Theta[1, 2], Theta[1, 3], Theta[2, 3] = t[3], t[4], t[5]
for i, j in itertools.combinations(range(4), 2):
    Theta[j, i] = -Theta[i, j]

# electric/magnetic data of appH L11905:
#   E_i = Theta_{0i} = -Theta^{0i}; b_i = (1/2) eps_{ijk} Theta^{jk}; pf = E^i b_i
E_upper = [Theta[0, i] for i in (1, 2, 3)]
b = [Theta[2, 3], -Theta[1, 3], Theta[1, 2]]
pf_std = Theta[0, 1] * Theta[2, 3] - Theta[0, 2] * Theta[1, 3] + Theta[0, 3] * Theta[1, 2]
pf_text = sp.simplify(sum(E_upper[i] * b[i] for i in range(3)))

print("=== CHECK 0: Pfaffian conventions (appH L11905 (iii)) ===")
check("pf == E^i b_i with E^i = Theta^{0i}, b_i = (1/2) eps_{ijk} Theta^{jk}",
      sp.simplify(pf_std - pf_text) == 0,
      "with E_i = Theta_{0i} one has pf = -E_i b_i; the identity used is pf^2")
check("pf^2 == det(Theta)", sp.simplify(pf_std**2 - Theta.det()) == 0)

# ---------------------------------------------------------------- CHECK 1
print("=== CHECK 1: transfer tensor type (appH L11905 (i); L3218-3224) ===")
# Transfer of the quadratic commutator term with contraction form C_{mu nu}
# (C = eta as printed in eq:Smatrix; C = delta for the R2 variant) gives,
# through the recorded Weyl identity and pairing,
#   S_phi = (1/(8 pi^2 g^2)) int rho K_C^{alpha beta} d_alpha f d_beta f,
#   K_C^{alpha beta} = Theta^{mu alpha} C_{mu nu} Theta^{nu beta}.
K_eta = Theta.T * eta * Theta
check("K_eta symmetric (generic symbolic Theta)",
      sp.simplify(K_eta - K_eta.T) == sp.zeros(4, 4))
check("coefficient chain (1/2)(2 pi)^-2 == 1/(8 pi^2)",
      sp.simplify(sp.Rational(1, 2) * (1 / (2 * sp.pi)**2) - 1 / (8 * sp.pi**2)) == 0)
# teeth: a symmetric perturbation of Theta breaks both antisymmetry and K-symmetry
Ssym = sp.Matrix([[sp.symbols("s1"), 0, 0, 0],
                  [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]])
K_bad = (Theta + Ssym).T * eta * (Theta + Ssym)
must_fail("K symmetry control: symmetric perturbation of Theta must break it",
          lambda: sp.simplify(K_bad - K_bad.T) == sp.zeros(4, 4))

# ---------------------------------------------------------------- CHECK 2
print("=== CHECK 2: signature of K (appH L3227: congruent to eta) ===")
def rand_Theta_real_nondeg():
    while True:
        M = sp.zeros(4, 4)
        vals = [sp.Rational(random.randint(-5, 5), random.randint(1, 4))
                for _ in range(6)]
        M[0, 1], M[0, 2], M[0, 3], M[1, 2], M[1, 3], M[2, 3] = vals
        for i, j in itertools.combinations(range(4), 2):
            M[j, i] = -M[i, j]
        if sp.simplify(M.det()) != 0:
            return M

NINST = 10
ok_sig = 0
for _ in range(NINST):
    M = rand_Theta_real_nondeg()
    Km = M.T * eta * M
    evs = [float(v) for v in Km.eigenvals().keys()]
    neg = sum(1 for e in evs if e < -1e-9)
    pos = sum(1 for e in evs if e > 1e-9)
    if neg == 1 and pos == 3:
        ok_sig += 1
check("K has signature (-,+,+,+) on %d random real non-degenerate Theta" % NINST,
      ok_sig == NINST, "%d/%d" % (ok_sig, NINST))

# rank-2 constant-block Theta: degenerate, det K = 0, outside the no-go class
M2 = sp.zeros(4, 4)
M2[1, 2] = 2; M2[2, 1] = -2
M2[2, 3] = 3; M2[3, 2] = -3
Km2 = M2.T * eta * M2
check("rank-2 Theta: det(K) = 0 (degenerate case recorded at appH L11905 (iii))",
      sp.simplify(Km2.det()) == 0)
must_fail("signature control: rank-2 Theta must NOT give 3 positive eigenvalues",
          lambda: sum(1 for v in Km2.eigenvals() if float(v) > 0) == 3)

# ---------------------------------------------------------------- CHECK 3
print("=== CHECK 3: (K^{-1})_{00} = |b|^2 / pf(Theta)^2 (appH L11905 (iii)) ===")
Kinv = K_eta.inv()
lhs = Kinv[0, 0]
rhs = (b[0]**2 + b[1]**2 + b[2]**2) / pf_std**2
diff = sp.simplify(sp.together(lhs - rhs))
check("(K^-1)_{00} == |b|^2/pf^2 (generic symbolic Theta)", diff == 0,
      "residual = %s" % diff)
check("control: rank-2 Theta has det K = 0, identity inapplicable there",
      sp.simplify(Km2.det()) == 0)
ok_num = True
for _ in range(8):
    M = rand_Theta_real_nondeg()
    Km = M.T * eta * M
    bb = [M[2, 3], -M[1, 3], M[1, 2]]
    pp = M[0, 1] * M[2, 3] - M[0, 2] * M[1, 3] + M[0, 3] * M[1, 2]
    val = float((Km.inv())[0, 0])
    pred = float(sum(x**2 for x in bb) / pp**2)
    if abs(val - pred) > 1e-8 * max(1.0, abs(val)):
        ok_num = False
check("numeric spot checks on 8 random instances", ok_num)
# second strict witness in the g^(0) frame: K^{00} = |eps|^2 > 0
check("K^{00} == sum_i (Theta^{0i})^2 (generic symbolic)",
      sp.simplify(K_eta[0, 0] - sum(t[i]**2 for i in range(3))) == 0)

# ---------------------------------------------------------------- CHECK 4
print("=== CHECK 4: real matching locus: Theta eta Theta = lambda eta has only Theta=0 ===")
# Component decomposition, verified symbolically for generic Theta:
#   (Theta eta Theta)^{00} = - sum_i (Theta^{0i})^2
#   (Theta eta Theta)^{0i} = -(B eps)^i        (eps_i = Theta^{0i})
#   (Theta eta Theta)^{ij} = eps_i eps_j + (B^2)^{ij}
# Matching to lambda eta forces lambda = |eps|^2, B eps = 0,
#   B^2 = |eps|^2 delta - eps eps^T.
# Trace: tr(B^2) = -2 sum_{i<j} (B^{ij})^2 <= 0 (equality iff B = 0);
#        tr(|eps|^2 delta - eps eps^T) = 2|eps|^2 >= 0.
# Over the reals the two traces can be equal only if both vanish: eps = 0,
# B = 0. The real locus is exactly {Theta = 0}, lambda = 0. (The trace equality
# is an argument, not a symbolic identity; the two trace formulas below are the
# verified inputs.)
Tet = Theta * eta * Theta
eps_vec = [Theta[0, i] for i in (1, 2, 3)]
Bblk = sp.Matrix([[0, Theta[1, 2], Theta[1, 3]],
                  [-Theta[1, 2], 0, Theta[2, 3]],
                  [-Theta[1, 3], -Theta[2, 3], 0]])
B2 = Bblk * Bblk
decomp_ok = sp.simplify(Tet[0, 0] - (-sum(e**2 for e in eps_vec))) == 0
for i in range(3):
    decomp_ok &= sp.simplify(Tet[0, i + 1] + (Bblk * sp.Matrix(eps_vec))[i]) == 0
for i, j in itertools.combinations(range(3), 2):
    decomp_ok &= sp.simplify(Tet[i + 1, j + 1]
                             - (eps_vec[i] * eps_vec[j] + B2[i, j])) == 0
check("component decomposition of Theta eta Theta (symbolic, generic)", decomp_ok)
trB2_direct = sp.simplify(sum(B2[i, i] for i in range(3)))
trB2_form = -2 * (Bblk[0, 1]**2 + Bblk[0, 2]**2 + Bblk[1, 2]**2)
check("tr(B^2) == -2 sum_{i<j} (B^{ij})^2 <= 0, equality iff B = 0",
      sp.simplify(trB2_direct - trB2_form) == 0)
Mrhs = sum(t[i]**2 for i in range(3)) * sp.eye(3) \
    - sp.Matrix(eps_vec) * sp.Matrix(eps_vec).T
check("tr(|eps|^2 delta - eps eps^T) == 2|eps|^2 >= 0 (generic symbolic)",
      sp.simplify(sp.trace(Mrhs) - 2 * sum(t[i]**2 for i in range(3))) == 0)
# teeth: a nonzero real Theta does NOT satisfy the matching equation
Mreal = rand_Theta_real_nondeg()
TetR = Mreal * eta * Mreal
lam = sp.simplify(sp.trace(TetR * eta) / sp.trace(eta * eta))
resid = sp.simplify(TetR - lam * eta)
check("control: random real Theta has nonzero matching residual",
      resid != sp.zeros(4, 4))

# ---------------------------------------------------------------- CHECK 5
print("=== CHECK 5: complex locus = the (anti-)self-dual class (appH L11905 (ii)) ===")
# Family: eps in C^3, B = c * dual(eps) with c = +- i, i.e. B^{ij} = c eps^{ijk} eps_k.
# Claim: Theta eta Theta = (eps.eps) eta (lambda = eps_i eps_i, complex sum of
# squares) and Theta is an eigen-2-form of the Lorentzian Hodge star with
# eigenvalue +- i. Exhaustiveness: B eps = 0 <=> eps x b = 0 (verified below),
# so b || eps, and the B^2 equation then forces c^2 = -1.
i_ = sp.I
def make_Theta_complex(eps, c):
    M = sp.zeros(4, 4)
    e1, e2, e3 = eps
    M[0, 1], M[0, 2], M[0, 3] = e1, e2, e3
    M[1, 2] = c * e3
    M[1, 3] = -c * e2
    M[2, 3] = c * e1
    for a, bb in itertools.combinations(range(4), 2):
        M[bb, a] = -M[a, bb]
    return M

fam_ok = True
for c in (i_, -i_):
    for ee in ([sp.symbols("z1"), 0, 0], [0, sp.symbols("z2"), 0],
               [sp.symbols("z3"), 0, 0],
               [sp.symbols("z1"), sp.symbols("z2"), sp.symbols("z3")]):
        M = make_Theta_complex(ee, c)
        lam = sum(x**2 for x in ee)
        if sp.simplify(M * eta * M - lam * eta) != sp.zeros(4, 4):
            fam_ok = False
check("family solves the matching equation (lambda = eps.eps, c = +-i)", fam_ok)

# Lorentzian Hodge star on 2-forms, (*F)_{mu nu} = (1/2) e_{mu nu rho sigma} F^{rho sigma}
E4 = [[[0] * 4 for _ in range(4)] for _ in range(4)]
for perm in itertools.permutations(range(4)):
    inv = sum(1 for a in range(4) for bb in range(a + 1, 4) if perm[a] > perm[bb])
    E4[perm[0]][perm[1]][perm[2]][perm[3]] = 1 if inv % 2 == 0 else -1
def hodge_star_lorentz(M):
    Sm = sp.zeros(4, 4)
    for mu in range(4):
        for nu in range(4):
            s = 0
            for rho in range(4):
                for sig in range(4):
                    s += E4[mu][nu][rho][sig] * M[rho, sig]
            Sm[mu, nu] = sp.Rational(1, 2) * s
    return eta * Sm * eta

Mgen = rand_Theta_real_nondeg()
st1 = hodge_star_lorentz(Mgen)
st2 = hodge_star_lorentz(st1)
check("control: *^2 = -1 on 2-forms (Lorentzian); no real (A)SD 2-forms exist",
      sp.simplify(st2 + Mgen) == sp.zeros(4, 4))
dual_ok = True
for c in (i_, -i_):
    ee = [sp.symbols("z1"), sp.symbols("z2"), sp.symbols("z3")]
    M = make_Theta_complex(ee, c)
    Sm = hodge_star_lorentz(M)
    if not any(sp.simplify(Sm - s * sp.I * M) == sp.zeros(4, 4) for s in (1, -1)):
        dual_ok = False
check("family members are eigen-2-forms of * with eigenvalue in {+i,-i}", dual_ok)
# exhaustiveness teeth: c not +-i leaves a nonzero matching residual
z1, z2, z3 = sp.symbols("z1:4")
Moff = make_Theta_complex([z1, z2, z3], sp.Rational(1, 2) + i_ / 3)
lamoff = z1**2 + z2**2 + z3**2
resoff = sp.simplify(Moff * eta * Moff - lamoff * eta)
check("control: c not +-i leaves a nonzero matching residual",
      resoff != sp.zeros(4, 4))
# kernel identity used in the exhaustiveness argument
cross = sp.Matrix([eps_vec[1] * b[2] - eps_vec[2] * b[1],
                   eps_vec[2] * b[0] - eps_vec[0] * b[2],
                   eps_vec[0] * b[1] - eps_vec[1] * b[0]])
check("identity: (B eps)^i == (eps x b)^i (generic symbolic)",
      sp.simplify((Bblk * sp.Matrix(eps_vec)) - cross) == sp.zeros(3, 1))

# ---------------------------------------------------------------- CHECK 6
print("=== CHECK 6: R2 (Euclidean contraction, sign to E): K_E = -Theta^2 ===")
K_E = -(Theta * Theta)
check("K_E = -Theta^2 symmetric (generic symbolic)",
      sp.simplify(K_E - K_E.T) == sp.zeros(4, 4))
pd_ok = True
for _ in range(NINST):
    M = rand_Theta_real_nondeg()
    KE = -(M * M)
    if not all(float(v) > 0 for v in KE.eigenvals().keys()):
        pd_ok = False
check("K_E positive definite on %d random real non-degenerate Theta" % NINST, pd_ok)
KE2 = -(M2 * M2)
check("control: rank-2 Theta gives K_E with nontrivial kernel",
      sp.simplify(KE2.det()) == 0)
# signature obstruction: K_E (positive definite) is never proportional to a
# Lorentzian g^(0) (one negative eigenvalue); proportionality would transfer
# eigenvalue signs.
obs = True
for _ in range(6):
    M = rand_Theta_real_nondeg()
    KE = -(M * M)
    evsKE = [float(v) for v in KE.eigenvals().keys()]
    evsg0 = [float(v) for v in eta.eigenvals().keys()]
    if not (all(e > 0 for e in evsKE) and any(e < 0 for e in evsg0)):
        obs = False
check("signature obstruction: K_E (pos def) cannot equal c g^(0) (indefinite)", obs)

# ---------------------------------------------------------------- CHECK 7
print("=== CHECK 7: energy criterion (appH L3228-3229) ===")
# (a) exact algebra: for L = sigma K'^{ab} d_a f d_b f,
#     H = pi d_0 f - L with pi = 2 sigma (K'^{00} d_0 f + K'^{0i} d_i f)
#     equals sigma K'^{00} (d_0 f)^2 - sigma K'^{ij} d_i f d_j f
#     (the cross terms cancel exactly). Verify symbolically.
s_ = sp.symbols("s_")
kp = sp.Matrix(4, 4, lambda i, j: sp.Symbol("K%dd" % (str(i) + str(j)))
               if i <= j else sp.Symbol("K%dd" % (str(j) + str(i))))
d0 = sp.symbols("d0")
dfv = sp.symbols("df1:4")
dfull = sp.Matrix([d0] + list(dfv))
Lden = s_ * sum(kp[a, bb] * dfull[a] * dfull[bb]
                for a in range(4) for bb in range(4))
pi = sp.diff(Lden, d0)
H = sp.simplify(pi * d0 - Lden)
H_target = sp.simplify(s_ * kp[0, 0] * d0**2
                       - s_ * sum(kp[i + 1, j + 1] * dfv[i] * dfv[j]
                                  for i in range(3) for j in range(3)))
check("(a) H == sigma K'^{00} (d_0 f)^2 - sigma K'^{ij} d_i f d_j f (cross terms cancel)",
      sp.simplify(H - H_target) == 0)

def criterion_bounded(sigma, Kp_mat):
    K00 = float(Kp_mat[0, 0])
    if abs(K00) < 1e-12:
        return None
    if sigma * K00 <= 0:
        return False
    evs = [float(v) for v in Kp_mat[1:, 1:].eigenvals().keys()]
    return all(sigma * e <= 1e-9 for e in evs)

def lorentz_boost(axis, rapidity):
    B = np.eye(4)
    c = np.cosh(rapidity); s = np.sinh(rapidity)
    B[0, axis] = -s; B[axis, 0] = -s
    B[0, 0] = c; B[axis, axis] = c
    return B

# random Lorentzian K of the transfer type
Knum = None
for _ in range(10):
    vals = [random.uniform(-2, 2) for _ in range(6)]
    M = np.array([[0, vals[0], vals[1], vals[2]],
                  [-vals[0], 0, vals[3], vals[4]],
                  [-vals[1], -vals[3], 0, vals[5]],
                  [-vals[2], -vals[4], -vals[5], 0]], dtype=float)
    Km = M.T @ np.diag([-1., 1, 1, 1]) @ M
    ev = np.linalg.eigvalsh(Km)
    if (ev < 0).sum() == 1 and (ev > 0).sum() == 3:
        Knum = Km
        break
check("random transfer K of Lorentzian signature constructed", Knum is not None)
allframes_fail = True
interlace_ok = True
for _ in range(40):
    L = lorentz_boost(random.randint(1, 3), random.uniform(-2, 2))
    Kp = L @ Knum @ L.T
    if criterion_bounded(+1, sp.Matrix(Kp.tolist())):
        allframes_fail = False
    evs_sp = np.linalg.eigvalsh(Kp[1:, 1:])
    if (evs_sp > 1e-9).sum() < 2:
        interlace_ok = False
check("sigma=+1: energy not bounded below in 40 random frames", allframes_fail)
check("interlacing: spatial block of K' has >= 2 positive eigenvalues in all 40 frames",
      interlace_ok)
# sigma=-1 for K = eta: every frame bounded below (K' = eta by Lorentz invariance)
eta_frames_ok = True
for _ in range(10):
    L = lorentz_boost(random.randint(1, 3), random.uniform(-2, 2))
    Kp = L @ np.diag([-1., 1, 1, 1]) @ L.T
    if criterion_bounded(-1, sp.Matrix(Kp.tolist())) is not True:
        eta_frames_ok = False
check("sigma=-1 with K=eta: bounded below in 10 random frames (cone-adapted = all)",
      eta_frames_ok)
# the constant-block transfer example: cones of K and g^(0) DISJOINT, so no
# sigma=-1 frame exists at all; report the sampled behaviour (do not assert).
Mcb = sp.zeros(4, 4)
Mcb[0, 1] = 1; Mcb[1, 0] = -1
Mcb[2, 3] = 1; Mcb[3, 2] = -1
Kcb = np.array([[float(x) for x in row] for row in (Mcb.T * eta * Mcb)])
print("      constant-block K diag = %s" % np.diag(Kcb).tolist())
pos_on_timecone = True
for _ in range(200):
    w = np.array([random.uniform(-3, 3) for _ in range(4)])
    if w @ np.diag([-1., 1, 1, 1]) @ w < -1e-9:  # eta-timelike
        if w @ Kcb @ w <= 0:
            pos_on_timecone = False
check("constant-block K: K(w,w) > 0 on 200 sampled eta-timelike w (cones disjoint)",
      pos_on_timecone)
cb_frames_fail = True
for _ in range(30):
    L = lorentz_boost(random.randint(1, 3), random.uniform(-2, 2))
    Kp = L @ Kcb @ L.T
    if Kp[0, 0] < 0:
        cb_frames_fail = False
check("constant-block K: no random Lorentz frame has K'^{00} < 0 (30 sampled)",
      cb_frames_fail)

# ---------------------------------------------------------------- CHECK 8
print("=== CHECK 8: transfer-chain tensor contraction (printed eta vs R2 delta) ===")
C_eta = eta
C_delta = sp.eye(4)
K_from_eta = sp.zeros(4, 4)
K_from_delta = sp.zeros(4, 4)
for a in range(4):
    for bb in range(4):
        K_from_eta[a, bb] = sp.simplify(sum(
            C_eta[m, n] * Theta[m, a] * Theta[n, bb]
            for m in range(4) for n in range(4)))
        K_from_delta[a, bb] = sp.simplify(sum(
            C_delta[m, n] * Theta[m, a] * Theta[n, bb]
            for m in range(4) for n in range(4)))
check("C=eta contraction reproduces K = Theta^T eta Theta",
      sp.simplify(K_from_eta - K_eta) == sp.zeros(4, 4))
check("C=delta contraction reproduces K_E = -Theta^2",
      sp.simplify(K_from_delta - K_E) == sp.zeros(4, 4))
# pointwise numeric consistency of the two contraction orders
M = rand_Theta_real_nondeg()
Mn = np.array([[float(x) for x in row] for row in M])
xs = np.linspace(-2, 2, 9)
grid = np.stack(np.meshgrid(xs, xs, xs, xs, indexing="ij"), axis=-1)
f = np.exp(-0.5 * np.sum(grid**2, axis=-1))
df = -grid * f  # d_a f = -x_a f for the Gaussian
Cm = np.diag([-1., 1, 1, 1])
Td = np.einsum("ma,ak->mk", Mn, df)
integrand_direct = np.einsum("mn,mx,nx->x", Cm, Td, Td)
g_tensor = np.einsum("ma,mn,nb->ab", Mn, Cm, Mn)
integrand_K = np.einsum("ab,ax,bx->x", g_tensor, df, df)
check("printed-eta chain: direct contraction == K-tensor contraction (pointwise)",
      np.allclose(integrand_direct, integrand_K, atol=1e-10))
Td_d = np.einsum("ma,ak->mk", np.eye(4), df)
integrand_direct_d = np.einsum("mn,mx,nx->x", np.eye(4), Td_d, Td_d)
g_tensor_d = np.einsum("ma,mn,nb->ab", Mn, np.eye(4), Mn)
integrand_K_d = np.einsum("ab,ax,bx->x", g_tensor_d, df, df)
check("R2-delta chain: direct contraction == K_E-tensor contraction (pointwise)",
      np.allclose(integrand_direct_d, integrand_K_d, atol=1e-10))

# ---------------------------------------------------------------- summary
print()
print("checks run: %d" % NCHECKS)
if FAILURES:
    print("FAILURES:", FAILURES)
    sys.exit(1)
print("ALL CHECKS PASS")
sys.exit(0)
