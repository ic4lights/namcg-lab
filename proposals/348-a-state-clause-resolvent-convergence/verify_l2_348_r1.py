# verify_l2_348_r1.py -- auxiliary numerical verification of the L2 sentence of
# the 348 state-clause paragraph:
#
#   "the resolvent series converges absolutely for every k != 0, uniformly on
#    the sphere after rescaling, and in L^2 on Schwartz symbols whose Fourier
#    transform vanishes at the origin."
#
# The main pack (verify_348_r1.py) verifies the sufficient criterion, the sharp
# radius r* and the root-test rate, i.e. convergence POINTWISE in k.  This
# script verifies the L2 part, which the pack does not cover:
#
#   L0  witness setup: K_w = theta_0^T W theta_0 = 1 and pi_2 = t^2 constant on
#       the sphere for the shift family (the payload's exact shift-family data)
#   L1  scale invariance of r(k) = eps (pi_1 + eps pi_2) / L   (machine precision;
#       this is what makes the bound "uniform on the sphere after rescaling")
#   L2  uniform bound q = sup_{|nu|=1} |r| < 1, with q <= (eps S_1 + eps^2 S_2)
#       / lambda_min(K_w);  TEETH: the same check fails for the singular
#       witness W3 (Da = -diag(1,0,0,0), eps = 1), where the criterion is >= 1
#   L3  L2 integrability of |phi_hat|^2 / L^2:
#         (a) convergent case phi(y) = y_1 exp(-|y|^2/2), phi_hat(0) = 0:
#             the integral factors as [int rho e^{-rho^2} drho] x [int nu_1^2 dOm],
#             both factors checked numerically, product = pi^2/4;
#             the near-origin tail T(delta) scales as delta^2 (convergent);
#         (b) TEETH: phi_hat(0) != 0 (the Gaussian) gives a LOG-divergent tail,
#             so the phi_hat(0) = 0 restriction is necessary, not cosmetic.
#   L4  Neumann partial-sum L2 error E_N = ||Q_X phi - S_N phi||^2 (radial part
#       exact = 1/2, angular part Monte Carlo): strictly decreasing and bounded
#       by the dominated-convergence bound (pi^2/4) q^{2(N+1)} / (1-q)^2; the
#       measured rate E_N^(1/(N+1)) trends to q^2.
#
# Witness W1 of the main pack, reconstructed independently here:
#   theta_0 standard (theta^{01} = theta^{23} = 1), w = 1, Da = 0.2 S4 (cyclic
#   shift), eps = 0.3.  Then K_w = 1, L(k) = |k|^2, M_2 = t^2 1 with t = 0.2.
#
# Run from the repository root:
#   python -I proposals/348-a-state-clause-resolvent-convergence/verify_l2_348_r1.py
import os
import sys
import time

import numpy as np

FAILS = []
N = [0]
T0 = time.time()


def ok(name, cond, detail=""):
    N[0] += 1
    if cond:
        print("  [PASS] %s" % name)
    else:
        print("  [FAIL] %s   %s" % (name, detail))
        FAILS.append(name)


def ctrl(name, fired, detail=""):
    N[0] += 1
    if fired:
        print("  [CTRL FIRED] %s" % name)
    else:
        print("  [CTRL VACUOUS] %s   %s" % (name, detail))
        FAILS.append("CTRL:" + name)


def hdr(t):
    print("")
    print("== %s ==   [%.1fs]" % (t, time.time() - T0))
    sys.stdout.flush()


def trapz(y, x):
    return float(np.sum((y[1:] + y[:-1]) * 0.5 * np.diff(x)))


S3 = 2.0 * np.pi ** 2          # volume of the unit 3-sphere
RHO_MAX = 12.0                 # e^{-rho^2} negligible beyond this


# ---------------------------------------------------------------- witness W1
def std_th0():
    th = np.zeros((4, 4))
    th[0, 1] = 1.0
    th[1, 0] = -1.0
    th[2, 3] = 1.0
    th[3, 2] = -1.0
    return th


def cyclic_S4():
    S4 = np.zeros((4, 4))
    for i in range(4):
        S4[i, (i + 1) % 4] = 1.0
    return S4


def witness(th, W, Da, eps):
    Kw = th.T @ W @ th
    M1 = th.T @ (Da.T @ W + W @ Da) @ th
    M2 = (Da @ th).T @ W @ (Da @ th)
    for M in (Kw, M1, M2):
        M += M.T
        M *= 0.5
    return Kw, M1, M2


def qf(nus, M):
    """Quadratic form nu^T M nu for each row of nus."""
    return np.einsum("ni,ij,nj->n", nus, M, nus)


def ratio(nus, Kw, M1, M2, eps):
    return eps * (qf(nus, M1) + eps * qf(nus, M2)) / qf(nus, Kw)


th1 = std_th0()
Wone = np.eye(4)
S4 = cyclic_S4()
Da1 = 0.2 * S4
eps1 = 0.3
Kw, M1, M2 = witness(th1, Wone, Da1, eps1)

hdr("L0  witness W1 setup (independent reconstruction)")
ok("L0a K_w = theta_0^T W theta_0 = identity (std theta_0 orthogonal, W = 1)",
   np.max(np.abs(Kw - np.eye(4))) < 1e-12, "max dev %.2e" % np.max(np.abs(Kw - np.eye(4))))
ok("L0b M_2 = t^2 * 1 with t = 0.2 (shift family: pi_2 constant on the sphere)",
   np.max(np.abs(M2 - 0.04 * np.eye(4))) < 1e-12,
   "max dev %.2e" % np.max(np.abs(M2 - 0.04 * np.eye(4))))

# sphere sample (uniform on S^3 via normalized Gaussians, fixed seed)
rng = np.random.default_rng(348)
NS = 400000
G = rng.standard_normal((NS, 4))
NU = G / np.linalg.norm(G, axis=1, keepdims=True)

p2s = qf(NU, M2)
ok("L0c pi_2(nu) = t^2 = 0.04 constant on the sampled sphere (spread %.2e)"
   % float(np.max(np.abs(p2s - 0.04))),
   np.max(np.abs(p2s - 0.04)) < 1e-12)

# ---------------------------------------------------------------- L1 scale invariance
hdr("L1  scale invariance of r(k) (uniformity on the sphere after rescaling)")
rk = rng.standard_normal((500, 4))
rk = rk / np.linalg.norm(rk, axis=1, keepdims=True)
r0 = ratio(rk, Kw, M1, M2, eps1)
worst = 0.0
for lam in (0.5, 2.0, 7.3, 100.0, 1.0e3):
    rl = ratio(lam * rk, Kw, M1, M2, eps1)
    dev = float(np.max(np.abs(rl - r0) / np.maximum(1.0, np.abs(r0))))
    worst = max(worst, dev)
ok("L1a r(lam k) = r(k) for lam in {0.5, 2, 7.3, 1e2, 1e3}: max rel dev %.2e" % worst,
   worst < 1e-12)
# control: an artificially broken ratio WOULD move under rescaling (teeth):
# the SAME deviation measure as L1a must exceed the 1e-12 threshold
r_bad = 2.0 * ratio(2.0 * rk, Kw, M1, M2, eps1)
dev_bad = float(np.max(np.abs(r_bad - r0) / np.maximum(1.0, np.abs(r0))))
ctrl("L1b control: the invariance test has teeth (a broken r gives dev %.2e, far "
     "above the 1e-12 threshold)" % dev_bad, dev_bad > 1e-12)

# ---------------------------------------------------------------- L2 uniform bound
hdr("L2  uniform bound q = sup |r| < 1 (DCT hypothesis)")
ev1 = np.linalg.eigvalsh(M1)
ev2 = np.linalg.eigvalsh(M2)
evK = np.linalg.eigvalsh(Kw)
S1 = float(np.max(np.abs(ev1)))
S2 = float(np.max(np.abs(ev2)))
lmK = float(np.min(evK))
q_bound = (eps1 * S1 + eps1 ** 2 * S2) / lmK
rs = ratio(NU, Kw, M1, M2, eps1)
q_sample = float(np.max(np.abs(rs)))
ok("L2a criterion number reproduced: eps S_1 + eps^2 S_2 = %.4f < lambda_min(K_w) = %.4f"
   % (eps1 * S1 + eps1 ** 2 * S2, lmK), eps1 * S1 + eps1 ** 2 * S2 < lmK)
ok("L2b q_bound = (eps S_1 + eps^2 S_2)/lambda_min = %.4f < 1" % q_bound, q_bound < 1.0)
ok("L2c sampled sup |r| = %.4f <= q_bound and < 1" % q_sample,
   q_sample <= q_bound + 1e-12 and q_sample < 1.0)
# TEETH: the singular witness W3 (pack W3: L=1, pi_1=-2, pi_2=1 at k=e_1, eps=1)
th3 = std_th0()
Wthree = np.eye(4)
Da3 = np.diag([-1.0, 0.0, 0.0, 0.0])
Kw3, M13, M23 = witness(th3, Wthree, Da3, 1.0)
S13 = float(np.max(np.abs(np.linalg.eigvalsh(M13))))
S23 = float(np.max(np.abs(np.linalg.eigvalsh(M23))))
crit3 = 1.0 * S13 + 1.0 * S23
e1 = np.zeros((1, 4))
e1[0, 1] = 1.0
r_e1 = float(ratio(e1, Kw3, M13, M23, 1.0)[0])
ctrl("L2-CTRL the q<1 check fails for the singular witness W3 (criterion %.3f >= 1, "
     "|r(e_1)| = %.3f): the bound is not vacuous" % (crit3, abs(r_e1)),
     crit3 >= 1.0 and abs(r_e1) >= 1.0 - 1e-9)

# ---------------------------------------------------------------- L3 L2 integrability
hdr("L3  L2 integrability of |phi_hat|^2 / L^2 (the DCT dominating function)")
# (a) convergent case: phi(y) = y_1 exp(-|y|^2/2), |phi_hat|^2 ~ k_1^2 e^{-|k|^2}
#     I = int k_1^2 e^{-|k|^2}/|k|^4 d^4k
#       = [int_0^inf rho e^{-rho^2} drho] x [int_{S^3} nu_1^2 dOm]
#       = (1/2) x (S3 * <nu_1^2>) = (1/2) x (pi^2/2) = pi^2/4
rho_g = np.linspace(0.0, RHO_MAX, 400001)
rad_full = trapz(rho_g * np.exp(-rho_g ** 2), rho_g)
ang_avg = float(np.mean(NU[:, 0] ** 2))
I_val = rad_full * S3 * ang_avg
ok("L3a radial factor int_0^inf rho e^{-rho^2} drho = %.10f (exact 1/2)" % rad_full,
   abs(rad_full - 0.5) < 1e-9)
ok("L3b angular factor <nu_1^2> = %.6f on S^3 (exact 1/4, sampled %d directions)"
   % (ang_avg, NS), abs(ang_avg - 0.25) < 0.005)
ok("L3c product I = pi^2/4 = %.6f (measured %.6f)" % (np.pi ** 2 / 4, I_val),
   abs(I_val - np.pi ** 2 / 4) < 0.02)
# near-origin tail T(delta) = (S3 <nu_1^2>) int_0^delta rho e^{-rho^2} drho
#                        = (pi^2/2)(1/2)(1 - e^{-delta^2}) ~ (pi^2/4) delta^2
tails = []
for delta in (0.4, 0.2, 0.1):
    rg = np.linspace(0.0, delta, 200001)
    T = trapz(rg * np.exp(-rg ** 2), rg) * S3 * ang_avg
    tails.append((delta, T / delta ** 2))
ratios = [r for d, r in tails]   # tails already stores (delta, ratio)
mono = all(ratios[i] < ratios[i + 1] for i in range(len(ratios) - 1))
ok("L3d near-origin tail T(delta)/delta^2 rises monotonically to pi^2/4 as delta->0: "
   + ", ".join("d=%.1f:%.4f" % (d, r) for d, r in tails) + " (limit %.4f)"
   % (np.pi ** 2 / 4), mono and abs(ratios[-1] - np.pi ** 2 / 4) < 0.05)
# (b) TEETH: phi_hat(0) != 0 (Gaussian) -> log-divergent tail
#     A(eps) = int_eps^1 e^{-rho^2}/rho drho ~ -log(eps) + C  (slope 1 in -log eps)
A = {}
es = (0.1, 0.03, 0.01, 0.003, 0.001)
for e in es:
    rg = np.linspace(e, 1.0, 300001)
    A[e] = trapz(np.exp(-rg ** 2) / rg, rg)
slopes = [(A[es[i]] - A[es[i + 1]]) / (np.log(es[i + 1]) - np.log(es[i]))
          for i in range(len(es) - 1)]
slope = float(np.mean(slopes))
ctrl("L3-CTRL phi_hat(0) != 0 diverges logarithmically: slope dA/d(-log eps) = %.4f "
     "(exact 1) over eps = 0.1..1e-3, so the phi_hat(0) = 0 restriction is necessary"
     % slope, abs(slope - 1.0) < 0.05)

# ---------------------------------------------------------------- L4 partial-sum error
hdr("L4  Neumann partial-sum L2 error E_N (radial part exact, angular Monte Carlo)")
# E_N = (1/2) * int_{S^3} nu_1^2 |r|^{2(N+1)} / |1+r|^2 dOm
#     = (1/2) * S3 * E_nu[ nu_1^2 |r|^{2(N+1)} / |1+r|^2 ]
v1sq = NU[:, 0] ** 2
absr = np.abs(rs)
Es = []
for Nm in range(7):
    integrand = v1sq * absr ** (2 * (Nm + 1)) / (1 + rs) ** 2
    Es.append(0.5 * S3 * float(np.mean(integrand)))
dec = all(Es[i + 1] < Es[i] for i in range(len(Es) - 1))
bounds = [(np.pi ** 2 / 4) * q_bound ** (2 * (Nm + 1)) / (1 - q_bound) ** 2
          for Nm in range(7)]
bounded = all(Es[i] <= bounds[i] * (1 + 1e-9) for i in range(7))
rate = [Es[i] ** (1.0 / (i + 1)) for i in range(4)]
q2 = q_bound ** 2
ok("L4a E_N strictly decreasing for N = 0..6: " + ", ".join("%.3e" % e for e in Es), dec)
ok("L4b E_N <= DCT bound (pi^2/4) q^{2(N+1)}/(1-q)^2 for N = 0..6 (bound_0 = %.3e)"
   % bounds[0], bounded)
ok("L4c measured rate E_N^(1/(N+1)) for N = 1..3 stays within x3 of q^2 = %.4f: %s"
   % (q2, ", ".join("%.4f" % r for r in rate[1:])),
   all(0.3 * q2 <= r <= 3.0 * q2 for r in rate[1:]))

# ---------------------------------------------------------------- summary
print("")
print("checks / controls run : %d" % N[0])
print("failures              : %d" % len(FAILS))
for f_ in FAILS:
    print("   FAILED: %s" % f_)
print("elapsed               : %.1fs" % (time.time() - T0))
if FAILS:
    print("RESULT                : FAIL")
    sys.exit(1)
print("RESULT                : ALL CHECKS AND CONTROLS PASS")
sys.exit(0)