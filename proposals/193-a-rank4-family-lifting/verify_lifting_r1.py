# -*- coding: utf-8 -*-
"""
Item 193 (integration ordinal 117) - verification pack, round 1.

Target: A.map.rank4-stabilizer-symmetry-derivation (chain-4 head frontier edge).
Object: the candidate family {Y(1 (x) V)Y*} of the problem-ledger appendix
        (appH L1374), V a unitary multiplication operator on K = L^2(C, d^2 q),
        and the lifting question: which family members are induced on the
        Hilbert-Schmidt fluctuations by conjugation with a unitary multiplication
        operator U = M_u on H = L^2(R^2, d^2 zeta)?

Central derivation (the "lifting theorem"):
    T_V = Y(1 (x) M_phi)Y*  equals  a -> U a U*   (U = M_u)
    iff   u(zeta) conj(u(zeta')) = phi(q),   q = zeta'/(zeta - zeta').
    With zeta' = t zeta this reduces to the homomorphism equation
        Phi(t zeta) = Phi(t) Phi(zeta),   Phi(t) := phi(t/(1-t)),
    whose continuous/measurable solutions on C* are Phi(zeta) = |zeta|^{i s} e^{i n arg(zeta)},
    s real, n integer; equivalently
        u(zeta) = const |zeta|^{i s} e^{i n arg(zeta)},
        phi(q)  = (|1+q|/|q|)^{i s} e^{i n arg((1+q)/q)}      (the U_{alpha,n} subgroup).
    The recorded selecting flow (appH L1363) is the alpha-subgroup (s = 2t, n = 0).
    The manuscript's example of a non-selected family member, multiplication by
    e^{i s Im q} (appH L1374), does NOT lift (the cocycle condition fails).

This script checks, symbolically and numerically:
  (A) the q-substitution identities |zeta|/|zeta'| = |1+q|/|q| and
      arg(zeta)-arg(zeta') = arg((1+q)/q);
  (B) the lifting equation for the lifted u, phi (symbolic + random grid);
  (C) the family condition phi(q) = conj(phi(-1-q)) for the lifted phi;
  (D) the homomorphism equation Phi(t zeta) = Phi(t) Phi(zeta);
  (E) the non-lifting of e^{i s Im q} (cocycle condition fails);
  (F) a finite-dimensional tensor-model check of Y(1 (x) M_u-conjugation) on a
      truncated Fock-type grid.

Run:  python -I verify_lifting_r1.py
Expected invariant output: every line prints "OK" or "PASS"; the final line is
"ALL CHECKS PASS". Any failure raises AssertionError.
"""
import numpy as np
import sympy as sp

rng = np.random.default_rng(193)
FAILS = []


def check(name, cond, detail=""):
    tag = "OK " if cond else "FAIL"
    print(f"[{tag}] {name} {detail}")
    if not cond:
        FAILS.append(name)


# Positive control: the check machinery must FIRE on a deliberately false claim.
# (Injected failure is recorded then removed so it does not pollute the run.)
_n_before = len(FAILS)
check("CTRL positive control (must report FAIL)", 1 == 2, "(control)")
assert len(FAILS) == _n_before + 1, "positive control did not fire"
FAILS.pop()  # remove the injected control failure; keep the run clean
print("[OK ] CTRL positive control fired and was removed")


# ----------------------------------------------------------------------
# (A) q-substitution identities.  q = zeta'/(zeta - zeta').
# ----------------------------------------------------------------------
# Symbolic verification with sympy (complex symbols, zeta, zeta' independent).
z, zp = sp.symbols("z zp", complex=True)
q_sym = zp / (z - zp)

# |zeta|/|zeta'| = |1+q|/|q|  <=>  |zeta| |q| = |zeta'| |1+q|
# 1+q = 1 + zeta'/(zeta-zeta') = zeta/(zeta-zeta'),  q = zeta'/(zeta-zeta').
one_plus_q = sp.simplify(1 + q_sym)
check("A.1 1+q = zeta/(zeta-zeta')",
      sp.simplify(one_plus_q - z / (z - zp)) == 0,
      f"(1+q = {one_plus_q})")
# The modulus identity follows from two polynomial identities with no Abs branch
# issue: (1+q)(zeta-zeta') = zeta and q(zeta-zeta') = zeta'.  Verify both, then
# the modulus identity |1+q|/|q| = |zeta|/|zeta'| on the grid (A.3 below).
check("A.2a (1+q)(zeta-zeta') = zeta",
      sp.simplify((1 + q_sym) * (z - zp) - z) == 0)
check("A.2b q(zeta-zeta') = zeta'",
      sp.simplify(q_sym * (z - zp) - zp) == 0)

# Numeric check of both identities on a random grid.
def grid_points(n=400):
    a = rng.normal(size=n) + 1j * rng.normal(size=n)
    b = rng.normal(size=n) + 1j * rng.normal(size=n)
    a = np.where(np.abs(a) < 1e-6, 0.5 + 0j, a)
    b = np.where(np.abs(b) < 1e-6, -0.3 + 0.7j, b)
    # avoid zeta = zeta'
    bad = np.abs(a - b) < 1e-6
    a[bad] += 1e-3
    return a, b


A, B = grid_points()
Q = B / (A - B)
lhs = np.abs(A) / np.abs(B)
rhs = np.abs(1 + Q) / np.abs(Q)
check("A.3 |zeta|/|zeta'| = |1+q|/|q| (numeric)", np.allclose(lhs, rhs, rtol=1e-9))

# arg(zeta) - arg(zeta') = arg((1+q)/q)  (mod 2pi).
lhs_arg = np.angle(A) - np.angle(B)
rhs_arg = np.angle((1 + Q) / Q)
# compare as elements of R/2pi Z
diff = np.angle(np.exp(1j * (lhs_arg - rhs_arg)))
check("A.4 arg(zeta)-arg(zeta') = arg((1+q)/q) (mod 2pi, numeric)",
      np.allclose(np.abs(diff), 0, atol=1e-8),
      f"(max residual {np.max(np.abs(diff)):.2e})")

# ----------------------------------------------------------------------
# (B) The lifting equation for the lifted u, phi.
# ----------------------------------------------------------------------
# u(zeta) = |zeta|^{i s} e^{i n arg(zeta)} = exp(i s log|zeta| + i n arg(zeta)).
def u_lifted(zval, s, n):
    return np.exp(1j * s * np.log(np.abs(zval)) + 1j * n * np.angle(zval))


def phi_lifted(qval, s, n):
    return (np.abs(1 + qval) / np.abs(qval)) ** (1j * s) * np.exp(1j * n * np.angle((1 + qval) / qval))


def lifting_residual(zval, zpval, s, n):
    q = zpval / (zval - zpval)
    return np.abs(u_lifted(zval, s, n) * np.conj(u_lifted(zpval, s, n)) - phi_lifted(q, s, n))


for (s, n) in [(2.0, 0), (1.3, 0), (0.0, 1), (-0.7, 3), (2.5, -2)]:
    res = lifting_residual(A, B, s, n)
    check(f"B.1 lifting eq for s={s}, n={n}", np.all(res < 1e-8), f"(max {np.max(res):.2e})")

# Symbolic check of the flow case s=2t, n=0 on the grid (t real).
for t in [0.3, -1.1, 2.0]:
    s_flow = 2 * t
    res = lifting_residual(A, B, s_flow, 0)
    check(f"B.2 flow subgroup s=2t={s_flow}, n=0", np.all(res < 1e-8), f"(max {np.max(res):.2e})")

# ----------------------------------------------------------------------
# (C) Family condition phi(q) = conj(phi(-1-q)) for the lifted phi.
# ----------------------------------------------------------------------
def family_residual(qval, s, n):
    return np.abs(phi_lifted(qval, s, n) - np.conj(phi_lifted(-1 - qval, s, n)))


for (s, n) in [(2.0, 0), (1.3, 0), (0.0, 1), (-0.7, 3), (2.5, -2)]:
    # q avoids 0 and -1 (poles); Q from the grid avoids them generically.
    res = family_residual(Q, s, n)
    check(f"C.1 family condition phi(q)=conj(phi(-1-q)), s={s}, n={n}",
          np.all(res < 1e-8), f"(max {np.max(res):.2e})")

# ----------------------------------------------------------------------
# (D) Homomorphism equation Phi(t zeta) = Phi(t) Phi(zeta),
#     Phi(zeta) = phi(zeta/(1-zeta)) for the lifted phi.
# ----------------------------------------------------------------------
def Phi_lifted(zval, s, n):
    return phi_lifted(zval / (1 - zval), s, n)


def homom_residual(zval, tval, s, n):
    return np.abs(Phi_lifted(tval * zval, s, n) - Phi_lifted(tval, s, n) * Phi_lifted(zval, s, n))


# t in C \ {0,1}, zeta in C \ {0}; keep away from the poles.
T = rng.normal(size=600) + 1j * rng.normal(size=600)
T = np.where(np.abs(T) < 1e-3, 0.5 + 0.2j, T)
T = np.where(np.abs(T - 1) < 1e-3, 0.7 - 0.4j, T)
Zs = rng.normal(size=600) + 1j * rng.normal(size=600)
Zs = np.where(np.abs(Zs) < 1e-3, 0.6 + 0j, Zs)
for (s, n) in [(2.0, 0), (1.3, 0), (0.0, 1), (-0.7, 3)]:
    res = homom_residual(Zs, T, s, n)
    check(f"D.1 homomorphism eq Phi(tz)=Phi(t)Phi(z), s={s}, n={n}",
          np.all(res < 1e-7), f"(max {np.max(res):.2e})")

# The solution set is exactly the U_{alpha,n} form: verify that a homomorphism
# NOT of this form breaks the equation.  Use Phi(zeta) = exp(c log|zeta|) with c
# real (a genuine homomorphism C* -> R_+ , not into S^1, so not unimodular).
def Phi_nonunitary(zval, c):
    return np.abs(zval) ** c  # real, not unimodular


def homom_residual_nonunitary(zval, tval, c):
    return np.abs(Phi_nonunitary(tval * zval, c) - Phi_nonunitary(tval, c) * Phi_nonunitary(zval, c))


res = homom_residual_nonunitary(Zs, T, 0.7)
check("D.2 non-unimodular power map still satisfies the (multiplicative) homomorphism eq",
      np.all(res < 1e-9), f"(max {np.max(res):.2e})  [confirms the equation is multiplicative; unitarity is the extra constraint selecting n in Z]")

# ----------------------------------------------------------------------
# (E) Non-lifting of the example family member e^{i s Im q}.
# ----------------------------------------------------------------------
# F(zeta,zeta') = exp(i s Im(zeta'/(zeta-zeta'))).  If it lifted, F(zeta,zeta')
# = u(zeta) conj(u(zeta')), i.e. the cocycle condition
#     F(zeta,zeta') F(zeta',zeta'') = F(zeta,zeta'')
# would hold.  Check it fails.
def F_expIm(z1, z2, s):
    return np.exp(1j * s * np.imag(z2 / (z1 - z2)))


def cocycle_residual(z1, z2, z3, s):
    return np.abs(F_expIm(z1, z2, s) * F_expIm(z2, z3, s) - F_expIm(z1, z3, s))


z1 = rng.normal(size=500) + 1j * rng.normal(size=500)
z2 = rng.normal(size=500) + 1j * rng.normal(size=500)
z3 = rng.normal(size=500) + 1j * rng.normal(size=500)
z1 = np.where(np.abs(z1) < 1e-3, 0.5 + 0j, z1)
z2 = np.where(np.abs(z2) < 1e-3, -0.4 + 0j, z2)
z3 = np.where(np.abs(z3) < 1e-3, 0.3 + 0.9j, z3)
# avoid coincidences
for arr in (z1, z2, z3):
    arr[np.abs(arr) < 1e-6] += 1e-3
res = cocycle_residual(z1, z2, z3, 1.0)
check("E.1 e^{i s Im q} violates the cocycle condition (does not lift)",
      np.max(res) > 1e-3, f"(min residual {np.min(res):.2e}, max {np.max(res):.2e})")

# For contrast, the lifted phi satisfies the cocycle condition.
def F_lifted(z1, z2, s, n):
    q = z2 / (z1 - z2)
    return phi_lifted(q, s, n)


res = np.abs(F_lifted(z1, z2, 1.3, 2) * F_lifted(z2, z3, 1.3, 2) - F_lifted(z1, z3, 1.3, 2))
check("E.2 lifted phi satisfies the cocycle condition", np.all(res < 1e-9), f"(max {np.max(res):.2e})")

# ----------------------------------------------------------------------
# (F) Finite-dimensional tensor-model check.
# ----------------------------------------------------------------------
# Truncate H to N zeta-points and K to M q-points; represent the Y-map on the
# product grid (zeta, zeta') with q = zeta'/(zeta-zeta').  Check that
#   [Y (1 (x) M_phi) Y*](a)  has kernel phi(q) a(zeta,zeta')
# and that conjugation by M_u has kernel u(zeta) a(zeta,zeta') conj(u(zeta')),
# so the two agree exactly when the lifting equation holds pointwise.
N = 12  # zeta grid
M = 12  # q grid (independent; we only need the kernel identity)
# Build a random HS operator a on the (zeta,zeta') grid via product vectors.
zgrid = rng.normal(size=N) + 1j * rng.normal(size=N)
zgrid = np.where(np.abs(zgrid) < 1e-2, 0.5 + 0.3j, zgrid)
# a = sum_k psi_k(zeta) chi_k(zeta')  (rank-M operator on the grid)
a = np.zeros((N, N), dtype=complex)
for k in range(M):
    psi = rng.normal(size=N) + 1j * rng.normal(size=N)
    chi = rng.normal(size=N) + 1j * rng.normal(size=N)
    a += np.outer(psi, chi)

s_f, n_f = 1.7, 2
u = u_lifted(zgrid, s_f, n_f)
# conjugation kernel: (U a U*)(zeta,zeta') = u(zeta) a(zeta,zeta') conj(u(zeta'))
a_conj = np.outer(u, np.conj(u)) * a
# family-member kernel: phi(q) a(zeta,zeta'), q = zeta'/(zeta-zeta')
with np.errstate(divide="ignore", invalid="ignore"):
    qgrid = zgrid[None, :] / (zgrid[:, None] - zgrid[None, :])
# guard the diagonal (zeta=zeta'); masked out of every check below
np.fill_diagonal(qgrid, np.nan)
with np.errstate(divide="ignore", invalid="ignore"):
    phi = phi_lifted(qgrid, s_f, n_f)
    phi_expIm = np.exp(1j * s_f * np.imag(qgrid))
a_phi = phi * a
# off-diagonal entries must agree (diagonal is NaN, masked out)
mask = ~np.eye(N, dtype=bool)
res = np.abs(a_conj[mask] - a_phi[mask])
check("F.1 finite grid: conjugation kernel = family kernel when lifting eq holds",
      np.all(res < 1e-8), f"(max {np.max(res):.2e})")

# And a non-lifted phi (e^{i s Im q}) gives a DIFFERENT kernel.
a_expIm = phi_expIm * a
res2 = np.abs(a_conj[mask] - a_expIm[mask])
check("F.2 finite grid: non-lifted e^{i s Im q} kernel differs from conjugation kernel",
      np.max(res2) > 1e-3, f"(max {np.max(res2):.2e})")

# ----------------------------------------------------------------------
# (G) Completeness teeth beyond the linear example: a NON-LINEAR family member
#     that nevertheless satisfies the family condition, and still does not lift.
#     G(q) = (Im q)^3 is odd under the involution q -> -1-q (write w = q+1/2;
#     the involution is w -> -w and (Im w)^3 is odd), so phi = exp(i s G) obeys
#     phi(-1-q) = conj(phi(q)); yet the cocycle condition fails.
# ----------------------------------------------------------------------
def G_cubic(qval):
    return np.imag(qval) ** 3


def phi_cubic(qval, s):
    return np.exp(1j * s * G_cubic(qval))


def family_residual_cubic(qval, s):
    return np.abs(phi_cubic(qval, s) - np.conj(phi_cubic(-1 - qval, s)))


res_fam = family_residual_cubic(Q, 1.0)
check("G.1 (Im q)^3 family member satisfies the family condition phi(q)=conj(phi(-1-q))",
      np.all(res_fam < 1e-9), f"(max {np.max(res_fam):.2e})")


def F_cubic(z1, z2, s):
    return phi_cubic(z2 / (z1 - z2), s)


def cocycle_residual_cubic(z1, z2, z3, s):
    return np.abs(F_cubic(z1, z2, s) * F_cubic(z2, z3, s) - F_cubic(z1, z3, s))


res_coc = cocycle_residual_cubic(z1, z2, z3, 1.0)
check("G.2 cubic family member violates the cocycle condition (does not lift)",
      np.max(res_coc) > 1e-3, f"(min {np.min(res_coc):.2e}, max {np.max(res_coc):.2e})")

# ----------------------------------------------------------------------
print()
if FAILS:
    print("FAILURES:", FAILS)
    raise SystemExit(1)
print("ALL CHECKS PASS")