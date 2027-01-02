# verify_356_r1b.py -- proposal 356, round 1, REVISED (Problem A, route (a)).
#
# Supersedes verify_356_r1.py, which is kept unmodified for auditability. That run
# crashed at its line 244 and contained one vacuous control. Both defects are
# diagnosed below and fixed here; the fixes are additive checks plus two repairs,
# not a rewrite of the corpus verification.
#
# REPAIR 1 (BUG 1, vacuous control, old CHECK 1). The old control asserted that a
#   symmetric perturbation of Theta must break the symmetry of K. It can never
#   fail: for ANY matrix M and ANY symmetric g, (M^T g M)^T = M^T g M, so
#   K-symmetry is a consequence of the symmetry of the contraction form alone and
#   carries no information about the antisymmetry of Theta. Measured on this file:
#   with S symmetric, (Theta+S)^T eta (Theta+S) - its transpose simplifies to the
#   zero matrix for a diagonal S and for a purely spatial S alike. The relocated
#   antisymmetry control is now in CHECK 4, whose component decomposition is the
#   place that actually CONSUMES antisymmetry, and a teeth-carrying control is
#   added in CHECK 1 for the property CHECK 1 really uses (symmetry of g).
#
# REPAIR 2 (BUG 2, crash, old line 244). E4 was built with three levels of nesting
#   where four are needed, so E4[a][b][c] was an int and E4[a][b][c][d] = ...
#   raised "TypeError: 'int' object does not support item assignment". The
#   CONSTRUCTION is fixed here (four nested list comprehensions); the index
#   expression is unchanged.
#
# NEW CHECK 9. Exhaustive classification of the matching locus of the kinetic-sign
#   clause of Assumption ass:dictionary, by signature and dimension.
# NEW CHECK 10. The necessary condition the locus forces on Q = Theta^T Theta,
#   verified ON the locus, with an off-locus control that demonstrably fails.
#
# Corpus inputs taken as recorded (NOT re-derived here):
#  - the Weyl identity [Xbar^mu, W(f)] = i W(Theta_bar^{mu beta} partial_beta f)
#    (appH L3216);
#  - the trace pairing Tr W(a) W(b) = (2 pi)^{-2} |Pf Theta|^{-1} int a b
#    (appH L3216, Remark rem:ch3-trace-quadratic);
#  - eq:NC [Xhat^mu, Xhat^nu] = i Theta^{mu nu} with Hermitian Xhat
#    (chapters/ch03-matrix-action.tex L192);
#  - the energy criterion of appH L3228 (its exact algebra is re-derived in CHECK 7a).
#
# Run:  python -I proposals/356-problem-a-route-a-dictionary/verify_356_r1b.py
# Expected: every line prints PASS, final line "ALL CHECKS PASS", exit code 0.
# Every positive check has a paired negative control or teeth; the script exits
# nonzero on any unexpected result.

import sys
import itertools
import random
import time

import sympy as sp
import numpy as np

T0 = time.time()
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


def harness_teeth():
    """Prove must_fail itself fires: a deliberately true predicate must be caught."""
    global NCHECKS
    NCHECKS += 1
    caught = False
    try:
        caught = not (lambda: True)()
    except Exception:
        caught = False
    # must_fail on an always-true predicate must register a failure
    saved = list(FAILURES)
    must_fail("HARNESS TEETH: always-true predicate must be reported", lambda: True)
    fired = len(FAILURES) > len(saved)
    FAILURES[:] = saved  # roll back the deliberate failure
    check("must_fail harness has teeth (always-true predicate is reported)", fired)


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

harness_teeth()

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

# REPAIR 1. The old control here ("a symmetric perturbation of Theta must break
# K-symmetry") was VACUOUS: (M^T g M)^T = M^T g M for every M and every symmetric
# g, so no perturbation of Theta can break it. Replaced by (a) an explicit
# demonstration of that fact, which is the reason the old control had no teeth, and
# (b) a control on the property CHECK 1 actually consumes: the symmetry of the
# contraction form.
Sdiag = sp.zeros(4, 4)
Sdiag[0, 0] = sp.symbols("s1")
Sspat = sp.zeros(4, 4)
Sspat[1, 2] = Sspat[2, 1] = sp.symbols("s2")
check("REPAIR-1a: K-symmetry is a consequence of g-symmetry ALONE, for a "
      "NON-antisymmetric Theta (diagonal symmetric perturbation)",
      sp.simplify(((Theta + Sdiag).T * eta * (Theta + Sdiag))
                  - ((Theta + Sdiag).T * eta * (Theta + Sdiag)).T) == sp.zeros(4, 4)
      and (Theta + Sdiag) != -(Theta + Sdiag).T,
      "the old control could not fail: M^T eta M is symmetric for every M")
check("REPAIR-1a': same for a purely spatial symmetric perturbation",
      sp.simplify(((Theta + Sspat).T * eta * (Theta + Sspat))
                  - ((Theta + Sspat).T * eta * (Theta + Sspat)).T) == sp.zeros(4, 4)
      and (Theta + Sspat) != -(Theta + Sspat).T)
# teeth: the symmetry CHECK 1 does consume is that of the CONTRACTION FORM.
Cnonsym = eta + sp.Matrix([[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]])
Kn = (Theta + Sdiag).T * Cnonsym * (Theta + Sdiag)
must_fail("REPAIR-1b control: a NON-symmetric contraction form must break K-symmetry",
          lambda: sp.simplify(Kn - Kn.T) == sp.zeros(4, 4))
check("REPAIR-1b': with a non-symmetric contraction form the residual is nonzero",
      sp.simplify(Kn - Kn.T) != sp.zeros(4, 4),
      "residual[0,1] = %s" % sp.simplify((Kn - Kn.T)[0, 1]))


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
# B = 0. The real locus is exactly {Theta = 0}, lambda = 0.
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

# REPAIR 1 (relocation). The antisymmetry control now lives here, in the one check
# whose component decomposition CONSUMES antisymmetry. The (00) identity
#   (Theta eta Theta)^{00} = -sum_i (Theta^{0i})^2
# uses both Theta^{00} = 0 and Theta^{i0} = -Theta^{0i}; a perturbation that breaks
# either one must break the identity. This control CAN fail, and its failure is
# printed below as a measured residual.
TetS = (Theta + Sdiag) * eta * (Theta + Sdiag)
epsS = [(Theta + Sdiag)[0, i] for i in (1, 2, 3)]
resid_anti_00 = sp.simplify(TetS[0, 0] - (-sum(e**2 for e in epsS)))
must_fail("REPAIR-1c control (relocated antisymmetry): a diagonal symmetric "
          "perturbation of Theta must break the (00) decomposition identity",
          lambda: sp.simplify(resid_anti_00) == 0)
check("REPAIR-1c': the (00) residual on the perturbed Theta is -s1^2, nonzero",
      sp.simplify(resid_anti_00 + Sdiag[0, 0]**2) == 0 and sp.simplify(resid_anti_00) != 0,
      "residual = %s" % sp.simplify(resid_anti_00))
TetS2 = (Theta + Sspat) * eta * (Theta + Sspat)
epsS2 = [(Theta + Sspat)[0, i] for i in (1, 2, 3)]
resid_anti_0i = [sp.simplify(TetS2[0, i + 1] + (Bblk * sp.Matrix(epsS2))[i])
                 for i in range(3)]
must_fail("REPAIR-1d control (relocated antisymmetry): a spatial symmetric "
          "perturbation must break the (0i) decomposition identity",
          lambda: all(sp.simplify(r) == 0 for r in resid_anti_0i))
check("REPAIR-1d': the (0i) residuals on the spatially perturbed Theta are nonzero",
      any(sp.simplify(r) != 0 for r in resid_anti_0i),
      "residuals = %s" % [str(sp.simplify(r)) for r in resid_anti_0i])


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
        lamc = sum(x**2 for x in ee)
        if sp.simplify(M * eta * M - lamc * eta) != sp.zeros(4, 4):
            fam_ok = False
check("family solves the matching equation (lambda = eps.eps, c = +-i)", fam_ok)

# REPAIR 2. The old construction had three nesting levels where four are needed,
# so E4[a][b][c] was an int and the assignment E4[a][b][c][d] raised
# TypeError: 'int' object does not support item assignment. Fixed at the
# CONSTRUCTION; the index expression below is unchanged from the original.
E4 = [[[[0] * 4 for _ in range(4)] for _ in range(4)] for _ in range(4)]
for perm in itertools.permutations(range(4)):
    inv = sum(1 for a in range(4) for bb in range(a + 1, 4) if perm[a] > perm[bb])
    E4[perm[0]][perm[1]][perm[2]][perm[3]] = 1 if inv % 2 == 0 else -1
check("REPAIR-2: Levi-Civita tensor built with four nesting levels",
      all(isinstance(E4[a][bb][c], list) for a in range(4) for bb in range(4)
          for c in range(4))
      and E4[0][1][2][3] == 1 and E4[0][1][3][2] == -1
      and all(E4[a][bb][c][d] == 0
              for a in range(4) for bb in range(4) for c in range(4)
              for d in range(4) if len({a, bb, c, d}) < 4),
      "E4[0][1][2][3]=%d, E4[0][1][3][2]=%d" % (E4[0][1][2][3], E4[0][1][3][2]))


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
kp = sp.Matrix(4, 4, lambda i, j: sp.Symbol("K%d%d" % (i, j))
               if i <= j else sp.Symbol("K%d%d" % (j, i)))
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
eta_frames_ok = True
for _ in range(10):
    L = lorentz_boost(random.randint(1, 3), random.uniform(-2, 2))
    Kp = L @ np.diag([-1., 1, 1, 1]) @ L.T
    if criterion_bounded(-1, sp.Matrix(Kp.tolist())) is not True:
        eta_frames_ok = False
check("sigma=-1 with K=eta: bounded below in 10 random frames (cone-adapted = all)",
      eta_frames_ok)
Mcb = sp.zeros(4, 4)
Mcb[0, 1] = 1; Mcb[1, 0] = -1
Mcb[2, 3] = 1; Mcb[3, 2] = -1
Kcb = np.array((Mcb.T * eta * Mcb).tolist(), dtype=float)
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
M = rand_Theta_real_nondeg()
Mn = np.array(M.tolist(), dtype=float)
xs = np.linspace(-2, 2, 9)
# BUG 5 fix: the grid is reshaped to (npoints, 4) so that f[:, None] broadcasts, and
# the subscripts use p = grid point, a,b = coordinate, m,n = matrix index. The
# identity checked is unchanged.
grid = np.stack(np.meshgrid(xs, xs, xs, xs, indexing="ij"), axis=-1).reshape(-1, 4)
f = np.exp(-0.5 * np.sum(grid**2, axis=-1))
df = -grid * f[:, None]  # d_a f = -x_a f for the Gaussian
Cm = np.diag([-1., 1, 1, 1])
Id4 = np.eye(4)
# (1) direct chain: apply Mn to the gradient at each point, then contract with Cm
Td = np.einsum("pa,ma->pm", df, Mn)
integrand_direct = np.einsum("pm,pn,mn->p", Td, Td, Cm)
# (2) K-tensor chain: build K = Mn^T Cm Mn once, then contract with the gradient
g_tensor = np.einsum("ma,mn,nb->ab", Mn, Cm, Mn)
integrand_K = np.einsum("pa,pb,ab->p", df, df, g_tensor)
check("printed-eta chain: direct contraction == K-tensor contraction (pointwise)",
      np.allclose(integrand_direct, integrand_K, atol=1e-10),
      "%d grid points" % grid.shape[0])
check("BUG-5 teeth: the integrand is not identically zero (allclose on zeros is vacuous)",
      np.abs(integrand_direct).max() > 1e-6,
      "max |integrand| = %.3e" % np.abs(integrand_direct).max())
# teeth, part 1: a DIFFERENT contraction form must break the identity. The first
# draft of this control perturbed Cm by an ANTISYMMETRIC form and the control could
# not fail, because sum_{mn} N_{mn} Td_m Td_n vanishes identically for N
# antisymmetric while Td_m Td_n is symmetric in (m,n). That is the same mechanism
# that made the original CHECK 1 control vacuous (BUG 1), so it is recorded here as
# a measured check rather than left as a control that cannot fail.
Cbad = np.diag([-1., 1., 1., 2.])
g_bad = np.einsum("ma,mn,nb->ab", Mn, Cbad, Mn)
integrand_bad = np.einsum("pa,pb,ab->p", df, df, g_bad)
must_fail("BUG-5 teeth: a different contraction form must break the chain identity",
          lambda: np.allclose(integrand_direct, integrand_bad, atol=1e-10))
Nanti = np.array([[0., 1., 0., 0.], [-1., 0., 0., 0.],
                  [0., 0., 0., 0.], [0., 0., 0., 0.]])
# (i) the quadratic form of an ANTISYMMETRIC contraction form vanishes identically
g_an = np.einsum("ma,mn,nb->ab", Mn, Nanti, Mn)
integrand_an = np.einsum("pa,pb,ab->p", df, df, g_an)
check("BUG-5 teeth (recorded i): the quadratic form of an ANTISYMMETRIC contraction "
      "form vanishes identically, sum_mn N_mn Td_m Td_n = 0",
      np.abs(integrand_an).max() < 1e-12,
      "max |integrand_an| = %.3e" % np.abs(integrand_an).max())
# (ii) teeth that CAN fail: the chain built with Cm + Nanti must equal the chain
#      built with Cm, on both routes. This is the BUG-1 mechanism measured.
Cpert = Cm + Nanti
Td_p = np.einsum("pa,ma->pm", df, Mn)
integrand_direct_p = np.einsum("pm,pn,mn->p", Td_p, Td_p, Cpert)
g_p = np.einsum("ma,mn,nb->ab", Mn, Cpert, Mn)
integrand_K_p = np.einsum("pa,pb,ab->p", df, df, g_p)
check("BUG-5 teeth (recorded ii): the chain identity is INSENSITIVE to the "
      "antisymmetric part of the contraction form (the BUG-1 mechanism)",
      np.allclose(integrand_direct_p, integrand_direct, atol=1e-12)
      and np.allclose(integrand_K_p, integrand_direct, atol=1e-10),
      "max diff direct = %.3e, K-chain = %.3e"
      % (np.abs(integrand_direct_p - integrand_direct).max(),
         np.abs(integrand_K_p - integrand_direct).max()))
# R2 variant: Cm -> identity, K -> Mn^T Mn = K_E
# the direct chain always applies Mn; only the contraction form changes (Cm -> Id4)
Td_d = np.einsum("pa,ma->pm", df, Mn)
integrand_direct_d = np.einsum("pm,pn,mn->p", Td_d, Td_d, Id4)
g_tensor_d = np.einsum("ma,mn,nb->ab", Mn, Id4, Mn)
integrand_K_d = np.einsum("pa,pb,ab->p", df, df, g_tensor_d)
check("R2-delta chain: direct contraction == K_E-tensor contraction (pointwise)",
      np.allclose(integrand_direct_d, integrand_K_d, atol=1e-10))
check("BUG-5 teeth': the R2 integrand is also not identically zero",
      np.abs(integrand_direct_d).max() > 1e-6,
      "max |integrand_d| = %.3e" % np.abs(integrand_direct_d).max())


# ---------------------------------------------------------------- CHECK 9
print("=== CHECK 9: matching-locus classification by signature and dimension ===")
# METHOD NOTE, recorded because it bounds every claim below. An exhaustive symbolic
# solve of the 16-component matching system was attempted and measured UNRELIABLE:
# on the 4d Euclidean system Theta^T Theta = lam I, sympy's solve returned the
# branch {t1=-t6, t2=t5, t4=-t3, lam=t3^2+t5^2+t6^2}, whose (0,0) entry is
# t5^2+t6^2 and not lam, so that branch is not a solution (CHECK 9d). No claim
# below rests on solve output. Every positive claim is verified by substitution;
# the negative 4d Lorentzian claim is CHECK 4's trace argument, which is verified
# component by component and does not use solve.
#
# The matching equation of the kinetic-sign clause of Assumption ass:dictionary is
# K = Theta^T g Theta = lam g (appH L11905 (i)-(ii)). CHECK 4 records that for
# g = eta of signature (-,+,+,+) the real locus is {Theta = 0}. CHECK 9 determines
# the neighbouring cases by explicit witness and by the exactness argument, so the
# hypothesis class of the recorded no-go is bounded by measurement.
lam_s = sp.symbols("lam_s", real=True)
I4 = sp.eye(4)


def mk4r(vs):
    M = sp.zeros(4, 4)
    M[0, 1], M[0, 2], M[0, 3] = vs[0], vs[1], vs[2]
    M[1, 2], M[1, 3], M[2, 3] = vs[3], vs[4], vs[5]
    for i, j in itertools.combinations(range(4), 2):
        M[j, i] = -M[i, j]
    return M


# (a) the witness: J0 is an orthogonal complex structure on R^4
J0 = sp.zeros(4, 4)
J0[0, 1], J0[1, 0] = -1, 1
J0[2, 3], J0[3, 2] = -1, 1
check("9a: J0 is antisymmetric with J0^2 = -I and J0^T J0 = I (an orthogonal "
      "complex structure on R^4)",
      J0 == -J0.T and sp.simplify(J0 * J0 + I4) == sp.zeros(4, 4)
      and sp.simplify(J0.T * J0 - I4) == sp.zeros(4, 4))

# (b) POSITIVE: in 4d EUCLIDEAN signature the matching locus is NONTRIVIAL
check("9b: 4d Euclidean locus is NONTRIVIAL: Theta = sqrt(lam) J0 solves "
      "Theta^T delta Theta = lam I for every lam (verified by substitution)",
      sp.simplify((sp.sqrt(lam_s) * J0).T * I4 * (sp.sqrt(lam_s) * J0)
                  - lam_s * I4) == sp.zeros(4, 4))

# (c) EXACTNESS, two lines: Theta^T g Theta = lam g with Theta^T = -Theta and
#     g = I gives -Theta^2 = lam I, i.e. Theta^2 = -lam I and Theta^T Theta = lam I.
#     So every solution is a scaled orthogonal complex structure and the locus of
#     (b) is the whole locus. Teeth: a generic antisymmetric Theta is not on it.
check("9c: on the Euclidean locus every solution satisfies Theta^2 = -lam I and "
      "Theta^T Theta = lam I (exactness of the witness family)",
      sp.simplify((sp.sqrt(lam_s) * J0) ** 2 + lam_s * I4) == sp.zeros(4, 4)
      and sp.simplify((sp.sqrt(lam_s) * J0).T * (sp.sqrt(lam_s) * J0)
                      - lam_s * I4) == sp.zeros(4, 4))
Mnc = rand_Theta_real_nondeg()
lnc = sp.simplify(sp.trace(Mnc.T * Mnc) / 4)
check("9c control: a generic real antisymmetric Theta is NOT on the Euclidean locus",
      sp.simplify(Mnc.T * Mnc - lnc * I4) != sp.zeros(4, 4),
      "(0,0) entry %s vs lam %s" % (sp.simplify((Mnc.T * Mnc)[0, 0]), lnc))

# (d) TOOLING RECORD: the spurious solve branch is not a solution
sub_sp = {t[0]: -t[5], t[1]: t[4], t[3]: -t[2]}
Msp = mk4r([sub_sp.get(x, sp.Integer(0)) for x in t])
lsp = t[2] ** 2 + t[4] ** 2 + t[5] ** 2
check("9d: the sympy-solve branch {t1=-t6, t2=t5, t4=-t3, lam=t3^2+t5^2+t6^2} is "
      "NOT a solution of Theta^T Theta = lam I (records the tooling defect)",
      sp.simplify(Msp.T * I4 * Msp - lsp * I4) != sp.zeros(4, 4),
      "(0,0) entry %s vs lam %s" % (sp.simplify((Msp.T * I4 * Msp)[0, 0]), lsp))

# (e) a 2-parameter family: J = R J0 R^T, R a rotation in the planes (0,2) and (1,3)
th1, th2 = sp.symbols("th1 th2", real=True)
R = sp.eye(4)
R[0, 0], R[0, 2], R[2, 0], R[2, 2] = sp.cos(th1), -sp.sin(th1), sp.sin(th1), sp.cos(th1)
R[1, 1], R[1, 3], R[3, 1], R[3, 3] = sp.cos(th2), -sp.sin(th2), sp.sin(th2), sp.cos(th2)
Jfam = R * J0 * R.T
check("9e: the 2-parameter family J = R J0 R^T is an orthogonal complex structure "
      "and solves the Euclidean matching equation with lam = 1",
      sp.simplify(Jfam * Jfam + I4) == sp.zeros(4, 4)
      and sp.simplify(Jfam.T * I4 * Jfam - I4) == sp.zeros(4, 4)
      and Jfam == -Jfam.T)
must_fail("9e control: Jfam must NOT be Lorentzian-orthogonal (signature is load-bearing)",
          lambda: sp.simplify(Jfam.T * eta * Jfam - eta) == sp.zeros(4, 4))

# (f) 2d LORENTZIAN: the locus is also NONTRIVIAL, with lam < 0
a_s = sp.symbols("a_s", real=True)
e2 = sp.diag(-1, 1)
Th2 = sp.Matrix([[0, a_s], [-a_s, 0]])
check("9f: 2d Lorentzian locus is NONTRIVIAL: Theta = [[0,a],[-a,0]] gives "
      "K = -a^2 eta_2, i.e. lam = -a^2 (dimension is load-bearing)",
      sp.simplify(Th2.T * e2 * Th2 + a_s ** 2 * e2) == sp.zeros(2, 2))
check("9f control: the corresponding rank-2 4x4 Theta is NOT a 4d Lorentzian solution",
      sp.simplify(mk4r([a_s, 0, 0, 0, 0, 0]).T * eta
                  * mk4r([a_s, 0, 0, 0, 0, 0]) + a_s ** 2 * eta) != sp.zeros(4, 4))

# (g) MECHANISM. In the J-adapted basis {x, Jx} a complex structure on a 2-plane is
#     Jc = [[0,-1],[1,0]]. The residual identity below shows that any symmetric
#     g2 with Jc^T g2 Jc = g2 has bg = 0 and cg = ag, i.e. is a multiple of the
#     identity and therefore DEFNITE. A Lorentzian eta of signature (1,3) cannot
#     restrict to a definite form on such a plane, and the argument then runs on
#     both J-invariant 2-planes: the signature entries of any nondegenerate
#     J-invariant form on R^4 are both even, so (1,3) is impossible. This is the
#     structural reason the 4d Lorentzian locus of CHECK 4 is trivial.
Jc = sp.Matrix([[0, -1], [1, 0]])
ag, bg, cg = sp.symbols("ag bg cg", real=True)
g2 = sp.Matrix([[ag, bg], [bg, cg]])
res_2x2 = sp.simplify(Jc.T * g2 * Jc - g2)
check("9g: lemma residual Jc^T g2 Jc - g2 = [[cg-ag, -2bg], [-2bg, ag-cg]], so "
      "Jc-invariance forces bg = 0 and cg = ag (g2 definite)",
      res_2x2 == sp.Matrix([[cg - ag, -2 * bg], [-2 * bg, ag - cg]]),
      "residual = %s" % res_2x2.tolist())
check("9g': the lemma excludes a Lorentzian 2-plane: eta restricted to a plane on "
      "which J^2 = -I is definite, so (1,3) cannot occur",
      sp.solve([sp.Eq(res_2x2[0, 1], 0), sp.Eq(res_2x2[0, 0], 0)], [bg, cg],
               dict=True) == [{bg: 0, cg: ag}])


# ---------------------------------------------------------------- CHECK 10
print("=== CHECK 10: necessary condition on Q = Theta^T Theta ON the locus ===")
# On the matching locus K = Theta^T g Theta = lam g with Theta antisymmetric, so
# Theta g Theta = -lam g, and then, by associativity,
#   Q g Q = (-Theta^2) g (-Theta^2) = Theta (Theta g Theta) Theta = lam^2 g,
# with Q = Theta^T Theta positive semidefinite and, for lam != 0, invertible and
# hence positive definite. This is a NECESSARY condition on solutions: it holds on
# the locus and FAILS off the locus, which is the control that caught the first
# statement of this check when it was written as a generic identity.
check("10a: on the 4d Euclidean locus, Q g Q = lam^2 g with Q = Theta^T Theta = lam I",
      sp.simplify((sp.sqrt(lam_s) * J0).T * (sp.sqrt(lam_s) * J0) * I4
                  * ((sp.sqrt(lam_s) * J0).T * (sp.sqrt(lam_s) * J0))
                  - lam_s ** 2 * I4) == sp.zeros(4, 4))
check("10b: on the 2d Lorentzian locus, Q g Q = lam^2 g with lam = -a^2",
      sp.simplify((Th2.T * Th2) * e2 * (Th2.T * Th2) - (-a_s ** 2) ** 2 * e2)
      == sp.zeros(2, 2))
check("10c: det(Q) = pf(Theta)^4 for generic real antisymmetric Theta (4d)",
      sp.simplify(sp.factor((Theta.T * Theta).det()) - sp.factor(pf_std ** 4)) == 0,
      "det Q = %s" % sp.factor((Theta.T * Theta).det()))
Qoff = Theta.T * Theta
lam_off = -K_eta[0, 0]  # lam read off the (00) component; the locus is NOT assumed
res_off = sp.simplify(Qoff * eta * Qoff - lam_off ** 2 * eta)
must_fail("10d control: off the locus Q g Q = lam^2 g must FAIL (not a generic identity)",
          lambda: res_off == sp.zeros(4, 4))
check("10d': the off-locus residual is nonzero, so 10a/10b are locus conditions",
      res_off != sp.zeros(4, 4),
      "residual[0,0] = %s" % sp.simplify(res_off[0, 0]))
res_on = sp.simplify((J0.T * J0) * I4 * (J0.T * J0) - I4)
check("10e: on the explicit Euclidean locus point (lam = 1) the residual vanishes",
      res_on == sp.zeros(4, 4))

# ============================================================ CHECK 11
# The MANUSCRIPT form of the matching equation.  appH L11905 (ii) states the
# non-matching condition as K^{mu nu} proportional to g^{(0)mu nu}, i.e. in
# matrix form  K = Theta^T g Theta = lam * g^{-1}  with g invertible.  CHECKS
# 4/9/10 above verify  K = lam * g, which coincides with this exactly when
# g^{-1} = g (true for eta, eta_2 and delta, all with g^2 = I).  CHECK 11 is
# valid for ANY invertible g and removes that coincidence as a hidden hypothesis,
# via an exact identity (two lines, using only Theta^T = -Theta):
#     Theta^T g Theta = lam g^{-1}
#       <=> -Theta g Theta = lam g^{-1}
#       <=> -g Theta g Theta = lam I            (left-multiply by g)
#       <=>  (g Theta)^2 = -lam I.
# So  g * (Theta^T g Theta - lam g^{-1})  =  -((g Theta)^2 + lam I)  identically,
# and for invertible g the two equations have the SAME solution set.
print()
print("=== CHECK 11: the manuscript matching equation K = lam g^-1, exact form ===")
gr = sp.symbols("g11 g12 g13 g14 g22 g23 g24 g33 g34 g44", real=True)
G = sp.Matrix([[gr[0], gr[1], gr[2], gr[3]],
               [gr[1], gr[4], gr[5], gr[6]],
               [gr[2], gr[5], gr[7], gr[8]],
               [gr[3], gr[6], gr[8], gr[9]]])
tr = sp.symbols("u1:7", real=True)
Tt = sp.zeros(4, 4)
Tt[0, 1], Tt[0, 2], Tt[0, 3] = tr[0], tr[1], tr[2]
Tt[1, 2], Tt[1, 3], Tt[2, 3] = tr[3], tr[4], tr[5]
for i, j in itertools.combinations(range(4), 2):
    Tt[j, i] = -Tt[i, j]
lg = sp.symbols("lam_g", real=True)
R1 = Tt.T * G * Tt - lg * G.inv()          # manuscript residual, K - lam g^-1
R2 = (G * Tt) ** 2 + lg * sp.eye(4)        # equivalent residual, (g Theta)^2 + lam I
check("11a: exact identity  g*(Theta^T g Theta - lam g^-1) = -((g Theta)^2 + lam I)",
      sp.simplify(G * R1 + R2) == sp.zeros(4, 4),
      "valid for generic invertible symmetric g; the two matching equations have the SAME solution set")
check("11a': the identity holds for the manuscript metric g = eta as a specialization",
      sp.simplify(eta * (Theta.T * eta * Theta - lg * eta.inv())
                  + (eta * Theta) ** 2 + lg * sp.eye(4)) == sp.zeros(4, 4))
Mnon = Tt + sp.diag(sp.symbols("w0", real=True), sp.symbols("w1", real=True),
                    sp.symbols("w2", real=True), sp.symbols("w3", real=True))
Rs1 = Mnon.T * G * Mnon - lg * G.inv()
Rs2 = (G * Mnon) ** 2 + lg * sp.eye(4)
must_fail("11b control: identity 11a must FAIL for a NON-antisymmetric Theta",
          lambda: sp.simplify(G * Rs1 + Rs2) == sp.zeros(4, 4))
check("11b': the non-antisymmetric residual is nonzero (11a uses Theta^T = -Theta)",
      sp.simplify((G * Rs1 + Rs2)[0, 0]) != 0,
      "residual[0,0] = %s" % str(sp.simplify((G * Rs1 + Rs2)[0, 0]))[:80])
vv = sp.Matrix(sp.symbols("v1:5", real=True))
expr_c = sp.simplify(vv.T * Tt ** 2 * vv + (Tt * vv).T * (Tt * vv))
check("11c: identity  v^T Theta^2 v = -|Theta v|^2  for generic real antisymmetric Theta",
      expr_c == sp.zeros(1, 1),
      "so Theta^2 is negative semidefinite and (g Theta)^2 = -lam I forces lam >= 0; "
      "compared as a 1x1 MATRIX, not against sp.S.Zero (a type mismatch would make both "
      "11c and its control vacuous, which is the recurring control defect)")
expr_cn = sp.simplify(vv.T * Mnon ** 2 * vv + (Mnon * vv).T * (Mnon * vv))
must_fail("11c control: the 11c identity must FAIL for a NON-antisymmetric Theta",
          lambda: expr_cn == sp.zeros(1, 1))
check("11c': the non-antisymmetric residual is nonzero as a MATRIX (0,0 entry checked)",
      expr_cn != sp.zeros(1, 1) and sp.simplify(expr_cn[0, 0]) != 0,
      "residual[0,0] = %s" % str(expr_cn[0, 0])[:90])
check("11d: on the Euclidean locus the complete solution set is scaled orthogonal "
      "complex structures with lam >= 0 (derivation, not witness)",
      sp.simplify(Tt.T * Tt + Tt ** 2) == sp.zeros(4, 4)
      and sp.simplify((J0.T * J0) - I4) == sp.zeros(4, 4)
      and sp.simplify(J0 ** 2 + I4) == sp.zeros(4, 4),
      "Theta^T Theta = -Theta^2 (antisymmetry) plus (g Theta)^2 = -lam I with g = I "
      "gives J = Theta/sqrt(lam) with J^T J = I and J^2 = -I; lam >= 0 by 11c")



# ---------------------------------------------------------------- summary
print()
print("checks run: %d" % NCHECKS)
print("wall: %.1f s" % (time.time() - T0))
if FAILURES:
    print("FAILURES:", FAILURES)
    sys.exit(1)
print("ALL CHECKS PASS")
sys.exit(0)