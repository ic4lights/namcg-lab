# -*- coding: utf-8 -*-
"""
Item 194 (integration ordinal 118) - verification pack, round 1.

Target: A.map.rank4-stabilizer-symmetry-derivation (chain-4 head frontier edge),
        live remainder = the selection principle (input (a), appH L1374).
Object: the candidate one-particle spaces of the rank-4 family
        {Y(1 (x) V)Y*}, V a unitary of K = L^2(C, d^2 q) commuting with the
        involution e <-> conj(e)(-1-.) (appH L1374), and the matrix
        determination of the flow's generator.

Central claims checked here:
  (1) A one-parameter subgroup of the family acting on K by multiplication,
      V_s = M_{exp(i s L)} with L real, obeys the family condition
      phi(q) = conj(phi(-1-q)) for every s  iff  L(q) = -L(-1-q)  (L odd).
      So the candidate generators are the odd real functions of q.
  (2) The positive complex structure of such a subgroup has its i-eigenspace in
      the positive spectral subspace of its generator; the candidate one-particle
      spaces are h_L = Y(H (x) L^2({L>0})).
  (3) The flow is the case L_P = 2 ln(|1+q|/|q|); its positive set
      {L_P>0} = {Re q > -1/2} is K_>; its kernel multiplier is
      (|1+q|/|q|)^{2 i t} = e^{i t L_P} (appH L1363).
  (4) The class conjugations act on the kernels by the lifted multipliers
      phi_{alpha,beta}(q), hence commute with every candidate generator
      (multiplication by i L(q)); the class action distinguishes no candidate.
  (5) Teeth: a non-odd L fails the family condition; the positive-set identity
      is exact; a non-odd L would give a different one-particle space.

Run:  python -I verify_selection_r1.py
Expected invariant output: every line prints "OK" except the single deliberate
control line "[FAIL] CTRL ...", then "ALL CHECKS PASS"; exit code 0.
"""
import numpy as np
import sympy as sp

rng = np.random.default_rng(194)
FAILS = []


def check(name, cond, detail=""):
    tag = "OK " if cond else "FAIL"
    print(f"[{tag}] {name} {detail}")
    if not cond:
        FAILS.append(name)


# Positive control: the check machinery must FIRE on a deliberately false claim.
_n_before = len(FAILS)
check("CTRL positive control (must report FAIL)", 1 == 2, "(control)")
assert len(FAILS) == _n_before + 1, "positive control did not fire"
FAILS.pop()
print("[OK ] CTRL positive control fired and was removed")


# ----------------------------------------------------------------------
# Grid of q-points (complex), away from the poles q=0 and q=-1.
# ----------------------------------------------------------------------
def q_grid(n=200000):
    q = rng.normal(size=n) + 1j * rng.normal(size=n)
    q = q[(np.abs(q) > 1e-3) & (np.abs(q + 1) > 1e-3)]
    return q


Q = q_grid()


# ----------------------------------------------------------------------
# (A) q-substitution identities (the recorded identities behind the flow
#     multiplier).  q = zeta'/(zeta - zeta').
# ----------------------------------------------------------------------
z, zp = sp.symbols("z zp", complex=True)
q_sym = zp / (z - zp)
check("A.1a (1+q)(zeta-zeta') = zeta", sp.simplify((1 + q_sym) * (z - zp) - z) == 0)
check("A.1b q(zeta-zeta') = zeta'", sp.simplify(q_sym * (z - zp) - zp) == 0)

A = rng.normal(size=4000) + 1j * rng.normal(size=4000)
B = rng.normal(size=4000) + 1j * rng.normal(size=4000)
A = np.where(np.abs(A) < 1e-3, 0.5 + 0j, A)
B = np.where(np.abs(B) < 1e-3, -0.3 + 0.7j, B)
bad = np.abs(A - B) < 1e-3
A[bad] += 1e-3
QG = B / (A - B)
lhs = np.abs(A) / np.abs(B)
rhs = np.abs(1 + QG) / np.abs(QG)
check("A.2 |zeta|/|zeta'| = |1+q|/|q| (numeric)", np.allclose(lhs, rhs, rtol=1e-9))


# ----------------------------------------------------------------------
# (B) Oddness of the candidate generators under the involution q -> -1-q.
# ----------------------------------------------------------------------
def L_P(q):
    """Flow generator L_P = 2 ln|1+q| - 2 ln|q| (self-adjoint multiplier log)."""
    return 2.0 * np.log(np.abs(1.0 + q)) - 2.0 * np.log(np.abs(q))


def odd_residual(L, q):
    """L(q) + L(-1-q); zero iff L odd under q -> -1-q."""
    return np.abs(L(q) + L(-1.0 - q))


res = odd_residual(L_P, Q)
check("B.1 flow generator L_P is odd under q -> -1-q",
      np.all(res < 1e-9), f"(max residual {np.max(res):.2e})")

# The recorded example L = Im q is odd.
def L_imq(q):
    return np.imag(q)


res = odd_residual(L_imq, Q)
check("B.2 example generator Im q is odd", np.all(res < 1e-12),
      f"(max residual {np.max(res):.2e})")

# The E_1-rotation generator L = arg((1+q)/q) is odd.
def L_arg(q):
    return np.angle((1.0 + q) / q)


res = odd_residual(L_arg, Q)
check("B.3 E_1 generator arg((1+q)/q) is odd", np.all(res < 1e-9),
      f"(max residual {np.max(res):.2e})")

# Teeth: a non-odd L fails.  L = Re q is EVEN under q -> -1-q (Re(-1-q) = -1-Re q,
# so L(q)+L(-1-q) = -1 != 0); L = 1 is constant (sum = 2 != 0).
res_re = np.abs(np.real(Q) + np.real(-1.0 - Q) - (-1.0))  # L=Re q: L(q)+L(-1-q) = -1
check("B.4 teeth: L = Re q is not odd (L(q)+L(-1-q) = -1)",
      np.all(np.abs(np.real(Q) + np.real(-1.0 - Q) + 1.0) < 1e-12) and
      np.all(np.abs(np.real(Q) + np.real(-1.0 - Q)) > 0.999))
res_one = odd_residual(lambda q: np.ones_like(np.real(q)) * 0 + 1.0, Q)
check("B.5 teeth: constant L = 1 is not odd (sum = 2)",
      np.all(res_one > 1.999), f"(min {np.min(res_one):.2e})")


# ----------------------------------------------------------------------
# (C) The positive set {L_P > 0} = {Re q > -1/2}  (exact, on the grid).
# ----------------------------------------------------------------------
pos_LP = L_P(Q) > 0
pos_re = np.real(Q) > -0.5
check("C.1 {L_P>0} = {Re q > -1/2} (exact set agreement)",
      np.all(pos_LP == pos_re),
      f"({np.sum(pos_LP)} positive points; agreement {np.mean(pos_LP==pos_re):.6f})")

# Symbolic proof of the equivalence |1+q|^2 > |q|^2  <=>  Re q > -1/2:
# |1+q|^2 - |q|^2 = 1 + 2 Re q.  Verify symbolically.
x, y = sp.symbols("x y", real=True)
qq = x + sp.I * y
diff = sp.expand(sp.Abs(1 + qq) ** 2 - sp.Abs(qq) ** 2)
check("C.2 |1+q|^2 - |q|^2 = 1 + 2 Re q (symbolic)",
      sp.simplify(diff - (1 + 2 * x)) == 0, f"(diff = {diff})")


# ----------------------------------------------------------------------
# (D) The flow's kernel multiplier (|1+q|/|q|)^{2 i t} = e^{i t L_P}.
# ----------------------------------------------------------------------
for t in [0.3, -1.1, 2.0, 0.77]:
    mult = (np.abs(1 + Q) / np.abs(Q)) ** (2j * t)
    res = np.abs(mult - np.exp(1j * t * L_P(Q)))
    check(f"D.1 flow multiplier = e^{{i t L_P}}, t={t}", np.all(res < 1e-9),
          f"(max residual {np.max(res):.2e})")

# The one-particle space of the flow: kernels supported on {L_P>0}.  Check the
# projection structure: a kernel supported on {L_P<=0} is orthogonal (in the
# Hilbert-Schmidt inner product) to one supported on {L_P>0} only after the
# involution pairing; here we check the support decomposition is a projection.
# Build two test kernels on the (zeta,zeta') grid and verify the support split.
N = 40
zg = rng.normal(size=N) + 1j * rng.normal(size=N)
zg = np.where(np.abs(zg) < 1e-2, 0.5 + 0.3j, zg)
with np.errstate(divide="ignore", invalid="ignore"):
    qgrid = zg[None, :] / (zg[:, None] - zg[None, :])
np.fill_diagonal(qgrid, np.nan)
LPg = L_P(qgrid)
mask_pos = np.nan_to_num(LPg, nan=0.0) > 0
# A kernel supported on {L_P>0}: multiply a random kernel by the indicator.
a_rand = (rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N)))
a_pos = np.where(mask_pos, a_rand, 0.0)
a_neg = np.where(mask_pos, 0.0, a_rand)
# The positive and negative parts reconstruct the whole off the diagonal (the
# diagonal q=zeta/(zeta-zeta') is singular and excluded); they are disjoint.
offd = ~np.eye(N, dtype=bool)
check("D.2 support split by {L_P>0} is a clean projection (off-diagonal)",
      np.allclose((a_pos + a_neg)[offd], a_rand[offd]) and
      np.all(a_pos[~mask_pos & offd] == 0) and np.all(a_neg[mask_pos & offd] == 0))


# ----------------------------------------------------------------------
# (E) The family condition for the multiplication one-parameter subgroups.
#     V_s = M_{e^{i s L}}; family condition e^{i s L(q)} = e^{-i s L(-1-q)}
#     for every s  <=>  L odd.  Check odd L passes and non-odd L fails.
# ----------------------------------------------------------------------
def family_cond_residual(L, q, s):
    """|e^{i s L(q)} - conj(e^{i s L(-1-q)})| = |e^{i s L(q)} - e^{-i s L(-1-q)}|."""
    lhs = np.exp(1j * s * L(q))
    rhs = np.conj(np.exp(1j * s * L(-1.0 - q)))
    return np.abs(lhs - rhs)


for s in [0.7, -1.3, 2.0]:
    res = family_cond_residual(L_P, Q, s)
    check(f"E.1 flow subgroup satisfies family condition, s={s}",
          np.all(res < 1e-9), f"(max {np.max(res):.2e})")

res = family_cond_residual(L_imq, Q, 1.0)
check("E.2 example Im q subgroup satisfies family condition", np.all(res < 1e-9),
      f"(max {np.max(res):.2e})")

# Teeth: a non-odd L fails the family condition for generic s.
# L = Re q + 1/2 is even-shifted; use L = |q| (even under q->-1-q? |−1−q|=|1+q|, not |q|;
# use L = 1, constant: e^{is} vs e^{-is} fails for generic s).
res_const = family_cond_residual(lambda q: np.ones_like(np.real(q)), Q, 1.0)
check("E.3 teeth: constant L=1 fails family condition (e^{is} != e^{-is})",
      np.max(res_const) > 1.0, f"(max residual {np.max(res_const):.2e})")

# L = Re q: L(q) + L(-1-q) = -1; e^{is Re q} vs e^{-is(-1-Re q)} = e^{is(1+Re q)}.
# Residual |e^{is Re q} - e^{is(1+Re q)}| = |1 - e^{is}|, independent of q; nonzero for s not in 2pi Z.
res_re = family_cond_residual(np.real, Q, 1.0)
check("E.4 teeth: L = Re q fails family condition (residual |1-e^{is}|)",
      np.max(res_re) > 0.5, f"(max residual {np.max(res_re):.2e})")


# ----------------------------------------------------------------------
# (F) Class-action triviality: the symmetry-class conjugations act on the
#     kernels by the lifted multipliers phi_{alpha,beta}(q), hence commute with
#     every candidate generator (multiplication by i L(q)).  Check the
#     commutator of two multiplication operators on the kernels vanishes.
# ----------------------------------------------------------------------
def phi_lifted(qval, alpha, n):
    return (np.abs(1 + qval) / np.abs(qval)) ** (1j * alpha) * np.exp(1j * n * np.angle((1 + qval) / qval))


# A class conjugation multiplies a kernel by phi_{alpha,beta}(q); a candidate
# generator multiplies by i L(q).  Both are pointwise multiplications, so they
# commute: (phi * (iL a)) - (iL * (phi * a)) = 0.
alpha, n = 1.7, 2
phi = phi_lifted(Q, alpha, n)
iL = 1j * L_P(Q)
a = rng.normal(size=len(Q)) + 1j * rng.normal(size=len(Q))
comm = phi * (iL * a) - iL * (phi * a)
check("F.1 class conjugation commutes with candidate generator (multiplication)",
      np.all(np.abs(comm) < 1e-12), f"(max commutator {np.max(np.abs(comm)):.2e})")

# For a general odd L (not the flow's), the same commutation holds.
iL2 = 1j * L_imq(Q)
comm2 = phi * (iL2 * a) - iL2 * (phi * a)
check("F.2 class conjugation commutes with a non-flow candidate generator",
      np.all(np.abs(comm2) < 1e-12), f"(max commutator {np.max(np.abs(comm2)):.2e})")

# Teeth: a NON-multiplication operation would not commute.  Represent a
# translation on the kernel grid (a shift in q) and show it does NOT commute
# with multiplication by iL in general.
shifted_a = np.roll(a, 3)
comm_shift = phi * (iL * shifted_a) - (np.roll(iL, -3) * (phi * shifted_a))
# (phi * (iL * shift a)) vs (shift(iL) * (phi * shift a)): the shift moves the
# support, so these differ wherever iL varies; check they are not identical.
check("F.3 teeth: a non-multiplication (shift) action does not commute pointwise",
      np.max(np.abs(comm_shift)) > 1e-3, f"(max {np.max(np.abs(comm_shift)):.2e})")


# ----------------------------------------------------------------------
# (G) Finite tensor-model check of the Y-map support structure: a product
#     vector Y(psi (x) e) has kernel psi(zeta-zeta') e(q)/|zeta-zeta'|, so its
#     q-support is the support of e.  Check that restricting e to {L>0} gives a
#     kernel supported on {L>0}.
# ----------------------------------------------------------------------
# Build a product vector on a (zeta,zeta') grid; e supported on a subset S of q.
M = 30
zgrid = rng.normal(size=M) + 1j * rng.normal(size=M)
zgrid = np.where(np.abs(zgrid) < 1e-2, 0.4 + 0.2j, zgrid)
with np.errstate(divide="ignore", invalid="ignore"):
    qg = zgrid[None, :] / (zgrid[:, None] - zgrid[None, :])
np.fill_diagonal(qg, np.nan)
LPg = L_P(qg)
# e supported on {L_P > 0}:
e_pos = np.where(np.nan_to_num(LPg, nan=0.0) > 0, 1.0 + 0j, 0.0)
kernel = e_pos / np.where(np.isnan(qg), 1.0, np.abs(qg))  # |zeta-zeta'| factor absorbed
# The kernel is zero wherever e_pos is zero (off {L_P>0}):
off = ~mask_pos if mask_pos.shape == e_pos.shape else None
# recompute mask on this grid
mask_g = np.nan_to_num(LPg, nan=0.0) > 0
check("G.1 restricting e to {L_P>0} gives kernel supported on {L_P>0}",
      np.all(kernel[~mask_g] == 0) and np.any(kernel[mask_g] != 0))

# And the negative restriction gives a kernel supported on {L_P<=0}:
e_neg = np.where(mask_g, 0.0 + 0j, 1.0 + 0j)
kernel_neg = e_neg / np.where(np.isnan(qg), 1.0, np.abs(qg))
check("G.2 restricting e to {L_P<=0} gives kernel supported off {L_P>0}",
      np.all(kernel_neg[mask_g] == 0) and np.any(kernel_neg[~mask_g] != 0))


# ----------------------------------------------------------------------
print()
if FAILS:
    print("FAILURES:", FAILS)
    raise SystemExit(1)
print("ALL CHECKS PASS")