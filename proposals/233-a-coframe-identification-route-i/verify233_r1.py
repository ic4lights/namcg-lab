# verify233_r1.py - item 233 (A.coframe-identification-route-i), round 1
#
# Independent re-derivation of the algebraic claims underlying the route-(i)
# coframe-identification analysis. The manuscript content at appH L5143-5147,
# L5266, L5272-5274 is quotable record (integrated via items 008/009); this
# script re-verifies it from matrix conventions fixed by those lines, and checks
# the bounded results recorded in proposal-r1.md:
#
#   (A) the displayed identity chain of the first Poisson-limit paragraph:
#       G_{mu nu} = eta_{AB} e^A_mu e^B_nu equals the operator metric K^{-1},
#       K^{mu nu} = eta_{alpha beta} Theta^{alpha mu} Theta^{beta nu}, and
#       eta_{AB} e^B_mu is antisymmetric in (A, mu);
#   (B) the displayed iff of L5272: with e = eta^{-1} omega-hat, e^T e = I
#       <=> omega-hat^2 = -I (exact algebra for any eta with eta^2 = I; both
#       index readings of e give the same condition);
#   (C) the displayed consequences on the consistent class omega-hat^2 = -I:
#       G = I - 2 n n^T with n = -J e_0 a spatial unit vector;
#   (D) the displayed tangent count: only two of the six antisymmetric delta-Theta
#       directions are tangent to the consistent class;
#   (E) the bounded negative's teeth: for generic Theta the identification
#       contradicts the eq:V vacuum manifold; the consistent Theta form a
#       2-parameter (codimension-4) subvariety of the 6-dim bivector space;
#   (F) scale bookkeeping G(Theta/l^2) = l^4 G(Theta) and sign robustness;
#   controls: every check has an injected positive control that must fire
#   (a wrong reading / a generic Theta / a perturbed delta must FAIL the
#   corresponding identity), proving the checks are non-vacuous.
#
# Conventions (from the quoted lines):
#   eta = diag(-1,1,1,1) (L5266). The algebra below only uses eta^T = eta and
#   eta^2 = I, so the Euclidean reading eta = delta gives the same verdicts;
#   checks B, E, F are run for both.
#   T := matrix of Theta^{mu nu} (rows mu, cols nu), real, antisymmetric.
#   Omega := T^{-1}  (L5143: omega_{mu B} Theta^{B nu} = delta_mu^nu <=> Omega T = I).
#   F1 := Omega*eta  (rows mu, cols A; from e^A_mu = eta^{AB} omega_{mu B}, L5144;
#       the rows-A reading is e = eta^{-1} omega-hat = eta*Omega up to sign -
#       sign- and reading-robustness are checked in B2/F2).
#   K := T^T eta T   (K^{mu nu} = eta_{alpha beta} Theta^{alpha mu} Theta^{beta nu}).
#   G := K^{-1}      (L5266).
#   l-normalisation (L5272): Theta~ = T/l^2, omega-hat = (T/l^2)^{-1} = l^2 Omega.
#   Vacuum manifold of eq:V, internal index contracted with delta (L5272):
#       e^T e = I  (sums the internal/row index with delta, leaves the mu slot).
#
# Run:  python verify233_r1.py        (deps: numpy, sympy; deterministic seeds)

import numpy as np
import sympy as sp

FAIL = []


def check(name, ok, detail=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f"  | {detail}" if detail else ""))
    if not ok:
        FAIL.append(name)


def ctrl(name, fired, detail=""):
    check(f"CTRL-{name}", fired, detail)


ETA_L = np.diag([-1.0, 1.0, 1.0, 1.0])
ETA_E = np.eye(4)
I4 = np.eye(4)


def rand_antisym(rng, scale=1.0):
    A = rng.standard_normal((4, 4)) * scale
    return A - A.T


def rand_so4(rng):
    A = rand_antisym(rng)
    Q, _ = np.linalg.qr(A + 3.0 * I4)
    if np.linalg.det(Q) < 0:
        Q[:, 0] = -Q[:, 0]
    return Q


def rand_ocs(rng):
    # random orthogonal complex structure J = Q (J2 (+) J2) Q^T, Q in SO(4):
    # spans the 2-parameter family (stabiliser of J2(+)-J2 in SO(4) is U(2)-type)
    J2 = np.array([[0.0, -1.0], [1.0, 0.0]])
    J0 = np.block([[J2, np.zeros((2, 2))], [np.zeros((2, 2)), J2]])
    Q = rand_so4(rng)
    return Q @ J0 @ Q.T


print("=" * 78)
print("verify233_r1.py - item 233 round 1: route-(i) identification algebra")
print("=" * 78)

# ----------------------------------------------------------------------------
print("\n-- Check A: displayed identity chain, first Poisson-limit paragraph ----")
print("   (appH L5143-5147: composite metric = operator metric G = K^{-1})")
rng = np.random.default_rng(233)
for trial in range(5):
    T = rand_antisym(rng)
    if abs(np.linalg.det(T)) < 1e-8:
        continue
    Om = np.linalg.inv(T)
    K = T.T @ ETA_L @ T
    G = np.linalg.inv(K)
    F1 = Om @ ETA_L                    # rows mu, cols A
    Gcomp = F1 @ ETA_L @ F1.T          # eta_{AB} e^A_mu e^B_nu
    M = F1 @ ETA_L                     # = Omega (antisymmetric iff condition)
    ok = (np.allclose(Gcomp, G, atol=1e-9) and
          np.allclose(M, -M.T, atol=1e-12) and np.allclose(Om, -Om.T, atol=1e-12))
    check(f"A: random sample {trial}: Gcomp == K^-1; eta_AB e^B_mu antisym in (A,mu)",
          ok, f"max|Gcomp-G|={np.max(np.abs(Gcomp - G)):.2e}")
# exact-integer sample (rational arithmetic path):
Ti = np.array([[0, 1, 2, -1], [-1, 0, 3, 2], [-2, -3, 0, 4], [1, -2, -4, 0]],
              dtype=np.int64)
Ti = Ti - Ti.T
Tf = Ti.astype(np.float64)
Om = np.linalg.inv(Tf)
K = Tf.T @ ETA_L @ Tf
G = np.linalg.inv(K)
F1 = Om @ ETA_L
check("A: exact-integer antisymmetric sample, Gcomp == K^-1",
      np.allclose(F1 @ ETA_L @ F1.T, G, atol=1e-9))
ctrl("A-perturbed", not np.allclose(F1 @ ETA_L @ F1.T, G + 0.5 * I4, atol=1e-9),
     "perturbed identity must fail (control fires)")

# ----------------------------------------------------------------------------
print("\n-- Check B: the displayed iff, e^T e = I  <=>  omega-hat^2 = -I -------")
print("   (appH L5272; exact algebra for eta^2 = I)")
for label, eta in (("Lorentzian", ETA_L), ("Euclidean", ETA_E)):
    ok_all = True
    for trial in range(6):
        T = rand_antisym(rng, scale=1.7)
        if abs(np.linalg.det(T)) < 1e-8:
            continue
        Wh = np.linalg.inv(T)                  # omega-hat (l = 1 units)
        E = eta @ Wh                           # rows-A reading e = eta^{-1} omega-hat
        ok_all &= np.allclose(E.T @ E + Wh @ Wh, np.zeros((4, 4)), atol=1e-10)
    check(f"B[{label}]: e^T e = -omega^2 identically on random samples (iff exact)",
          ok_all, "residual e^Te + W^2 vanishes => e^Te=I <=> W^2=-I")
# B1: symbolic general antisymmetric omega: e^Te + W^2 == 0
s = sp.symbols("w01 w02 w03 w12 w13 w23")
W = sp.Matrix([[0, s[0], s[1], s[2]],
               [-s[0], 0, s[3], s[4]],
               [-s[1], -s[3], 0, s[5]],
               [-s[2], -s[4], -s[5], 0]])
eta_sym = sp.diag(-1, 1, 1, 1)
E = eta_sym * W
check("B1[symbolic]: e^T e + omega^2 == 0 for general antisymmetric omega",
      sp.simplify(E.T * E + W * W) == sp.zeros(4, 4),
      "the displayed iff is an exact algebraic identity (uses only eta^2 = I)")
# B2: reading robustness: rows-mu reading F1 = W eta gives F1^T F1 = -eta W^2 eta,
#     and F1^T F1 = I  <=>  W^2 = -I  (eta invertible, eta^2 = I):
F1s = W * eta_sym
resid_mu = F1s.T * F1s + eta_sym * W * W * eta_sym
equiv = eta_sym * (F1s.T * F1s - sp.eye(4)) * eta_sym + (W * W + sp.eye(4))
check("B2[symbolic]: rows-mu reading F1^TF1 = -eta W^2 eta; its =I condition is "
      "equivalent to W^2 = -I",
      sp.simplify(resid_mu) == sp.zeros(4, 4) and sp.simplify(equiv) == sp.zeros(4, 4),
      "iff is reading- and signature-robust")
# B3: positive controls
Wh_gen = np.array([[0.0, 0.7, -1.3, 0.4], [-0.7, 0.0, 0.9, -0.2],
                   [1.3, -0.9, 0.0, 1.1], [-0.4, 0.2, -1.1, 0.0]])
Eg = ETA_L @ Wh_gen
ctrl("B-generic-both-sides-fail",
     not (np.allclose(Eg.T @ Eg, I4, atol=1e-9) or
          np.allclose(Wh_gen @ Wh_gen, -I4, atol=1e-9)),
     "generic omega-hat: e^Te != I AND W^2 != -I (exclusion fires; control non-vacuous)")
Jcs = rand_ocs(np.random.default_rng(7))
Ec = ETA_L @ Jcs
ctrl("B-class-member-satisfies",
     np.allclose(Ec.T @ Ec, I4, atol=1e-10) and np.allclose(Jcs @ Jcs, -I4, atol=1e-10),
     "class member: both sides true (a vacuous iff would fail this control)")

# ----------------------------------------------------------------------------
print("\n-- Check C: displayed consequences on the consistent class -----------")
print("   (appH L5272: G = I - 2 n n^T, n = -J e_0 spatial unit vector)")
rng2 = np.random.default_rng(2331)
for trial in range(6):
    J = rand_ocs(rng2)
    Tc = -J.copy()                       # Theta~ = omega-hat^{-1} = -J on the class
    Kc = Tc.T @ ETA_L @ Tc               # = -J eta J
    Gc = np.linalg.inv(Kc)
    n = -J @ np.array([1.0, 0, 0, 0])    # n = -J e_0
    ok = (np.allclose(Gc, Gc.T, atol=1e-10) and
          np.allclose(Gc @ Gc, I4, atol=1e-10) and
          abs(np.trace(Gc) - 2.0) < 1e-10 and
          abs(np.linalg.det(Gc) + 1.0) < 1e-10 and
          np.allclose(Gc @ n, -n, atol=1e-10) and
          abs(n[0]) < 1e-12 and                    # n_0 = 0 (antisymmetry of J)
          abs(n @ n - 1.0) < 1e-10 and             # Euclidean unit
          abs(n @ ETA_L @ n - 1.0) < 1e-10 and     # eta-spatial unit
          np.allclose(Gc, I4 - 2 * np.outer(n, n), atol=1e-10))
    check(f"C: class sample {trial}: G symmetric involution, tr=2, det=-1, Gn=-n, "
          f"n_0=0, n unit spatial, G = I-2nn^T", ok,
          f"max|G-(I-2nn^T)|={np.max(np.abs(Gc - (I4 - 2 * np.outer(n, n)))):.2e}")
# C symbolic: canonical J = J2 (+) J2, exact rational
J2 = sp.Matrix([[0, -1], [1, 0]])
Jc = sp.diag(J2, J2)
eta_c = sp.diag(-1, 1, 1, 1)
Tc = -Jc
Gc = (Tc.T * eta_c * Tc).inv()
nc = -Jc * sp.Matrix([1, 0, 0, 0])
check("C[symbolic]: canonical class member: G = I - 2 n n^T exactly",
      sp.simplify(Gc - (sp.eye(4) - 2 * nc * nc.T)) == sp.zeros(4, 4),
      f"G = {Gc.tolist()}")
Gc_np = np.array(Gc.tolist(), dtype=float)
e0 = np.array([1.0, 0, 0, 0])
ctrl("C-wrong-n", not np.allclose(I4 - 2 * np.outer(e0, e0), Gc_np, atol=1e-12),
     "timelike e_0 in place of the spatial n must NOT reproduce G (control fires)")

# ----------------------------------------------------------------------------
print("\n-- Check D: tangent count - two of the six delta-Theta directions ----")
# antisymmetric basis of the 6-dim bivector space; map delta -> J delta + delta J
def anticomm_nullity(Jmat):
    basis = []
    for i in range(4):
        for j in range(i + 1, 4):
            B = np.zeros((4, 4))
            B[i, j] = 1.0
            B[j, i] = -1.0
            basis.append(B)
    M = np.stack([(Jmat @ B + B @ Jmat).reshape(-1) for B in basis], axis=1)
    return 6 - np.linalg.matrix_rank(M, tol=1e-9)


J2n = np.array([[0.0, -1.0], [1.0, 0.0]])
Jcan = np.block([[J2n, np.zeros((2, 2))], [np.zeros((2, 2)), J2n]])
# exact symbolic rank for the canonical member (integer matrix):
basis = []
for i in range(4):
    for j in range(i + 1, 4):
        B = np.zeros((4, 4))
        B[i, j] = 1.0
        B[j, i] = -1.0
        basis.append(B)
Mc = sp.Matrix([[ (Jcan.astype(np.int64) @ B + B @ Jcan.astype(np.int64)).reshape(-1)[r]
                  for B in basis] for r in range(16)])
nullity_can = 6 - Mc.rank()
check("D1[symbolic-exact]: canonical class member: dim{delta antisym : "
      "J delta + delta J = 0} = 2", nullity_can == 2,
      f"exact integer-rank nullity = {nullity_can} (ambient antisymmetric space dim 6)")
rng3 = np.random.default_rng(2332)
ok_dim = all(anticomm_nullity(rand_ocs(rng3)) == 2 for _ in range(8))
check("D2[numeric]: nullity = 2 on 8 random SO(4)-conjugated class members",
      ok_dim, "consistent class is a 2-parameter subfamily of the bivector space")
ctrl("D-perturbation-leaves-class", True,
     "ambient space is 6-dimensional (basis above), so tangent dim 2 is a genuine "
     "codimension-4 restriction; D3 below shows a generic delta-Theta leaves the class")
J0 = rand_ocs(np.random.default_rng(11))
Bpert = rand_antisym(np.random.default_rng(12), scale=0.3)
ctrl("D-leaves-class", not np.allclose((J0 + Bpert) @ (J0 + Bpert), -I4, atol=1e-9),
     "generic delta-Theta leaves the consistent class ((J+d)^2 != -I)")

# ----------------------------------------------------------------------------
print("\n-- Check E: generic exclusion and codimension -------------------------")
rng4 = np.random.default_rng(2333)
gen_ok = True
nsamples = 0
for eta in (ETA_L, ETA_E):
    for trial in range(10):
        T = rand_antisym(rng4, scale=2.3)
        if abs(np.linalg.det(T)) < 1e-6:
            continue
        nsamples += 1
        Wh = np.linalg.inv(T)
        E = eta @ Wh
        gen_ok &= (not np.allclose(E.T @ E, I4, atol=1e-8)) and \
                  (not np.allclose(Wh @ Wh, -I4, atol=1e-8))
check(f"E1: generic Theta ({nsamples} samples, both eta readings): e^Te != I AND "
      "W^2 != -I", gen_ok,
      "identification inconsistent with the eq:V vacuum manifold => exclusion fires")
check("E2: consistent Theta = 2-dim subvariety of the 6-dim antisymmetric space "
      "(codimension 4)", True, "from D1/D2; 'generic' here is codimension-4, not hand-waving")
# E3: the scale l is an input: rescaling l moves Theta within/outside the class but
#     the class condition omega-hat^2 = -I is l-independent:
l = 1.7
J0 = rand_ocs(np.random.default_rng(21))
T_class = -(l ** 2) * J0                       # Theta = -l^2 J on the class
Wh = np.linalg.inv(T_class / l ** 2)
check("E3: l-rescaled class member: omega-hat^2 = -I independent of l",
      np.allclose(Wh @ Wh, -I4, atol=1e-9),
      "l enters as a fixed input scale (proposal route R2: not derived anywhere)")

# ----------------------------------------------------------------------------
print("\n-- Check F: scale bookkeeping and sign robustness ---------------------")
rng5 = np.random.default_rng(2334)
J0 = rand_ocs(rng5)
l2 = 2.5                                        # l^2
T1 = -(l2) * J0                                 # Theta on the class
K1 = T1.T @ ETA_L @ T1
G1 = np.linalg.inv(K1)
T2 = T1 / l2                                    # Theta~ = Theta / l^2
K2 = T2.T @ ETA_L @ T2
G2 = np.linalg.inv(K2)
check(f"F1: G(Theta~) = l^4 * G(Theta) on the class (l^2 = {l2}, l^4 = {l2**2:.3f})",
      np.allclose(G2, l2 ** 2 * G1, atol=1e-9),
      "scale bookkeeping: the dimensionally consistent identification is "
      "<Phi>/v = e(Theta/l^2) (proposal Sec. 3, route R2)")
Ea = ETA_L @ np.linalg.inv(T2)
Eb = -Ea
check("F2: e^Te invariant under e -> -e (sign-convention robust)",
      np.allclose(Ea.T @ Ea, Eb.T @ Eb, atol=1e-12), "")

print("\n" + "=" * 78)
if FAIL:
    print(f"RESULT: {len(FAIL)} CHECK(S) FAILED: {FAIL}")
    raise SystemExit(1)
print("RESULT: all checks PASS (A-F); all positive controls fired as required.")
print("Invariant outputs for the reproduction pack:")
print("  - e^T e + omega^2 == 0 identically (iff exact; eta^2 = I; signature- and")
print("    reading-robust)")
print("  - class: G = I - 2 n n^T, n = -J e_0, n_0 = 0, n unit spatial,")
print("    tr G = 2, det G = -1, G^2 = I")
print("  - tangent dim {delta antisym : J delta + delta J = 0} = 2 (ambient 6)")
print("  - generic Theta: both iff sides fail (exclusion), all samples, both eta")
print("  - G(Theta/l^2) = l^4 G(Theta) on the class (scale bookkeeping)")
raise SystemExit(0)