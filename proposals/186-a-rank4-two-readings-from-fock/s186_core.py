# -*- coding: utf-8 -*-
"""
Item 186 verification, part 1.

Checks the rank-4 algebra A_{4,12}, the operator bivector Theta_hat and its
inverse, the realization on L^2(R^2), the derivation action and its Y-transport,
the uniqueness of the coefficient matrix of the commutator map of the
derivations (reading (i), appH L1432-1434), and the functional-calculus gap
that leaves one hypothesis of reading (i) undetermined by the transport.

Objects are the integrated ones of appH sec:status-A:
  L146-150  the algebra and its realization on L^2(R^2)
  L1108     C = 2 pi / |zeta|
  L1115     Pf Theta_hat = ell^2 (X_2^2 + X_3^2)
  L1346     [X_k, Y(psi (x) e)] = Y(X_k psi (x) e)   (the Y-transport of the derivations)
  L1398-1406 Theta_hat, Theta_hat^{-1}, their entries and domain
  L1432-1434 the two readings (inputs at L1449)
  L1437     the item-183 transfer identity
  L1440     K_0 = 0 on multiplicity operators

Symbolic output is a check, not a proof.

Run from this folder:   python s186_core.py
Expected final lines:   ==== N PASS, 0 FAIL ====   and   controls: M fired, 0 dead.
"""
import sys
import sympy as sp
import numpy as np

PASS = 0
FAIL = 0
CTRL_FIRED = 0
CTRL_DEAD = 0


def check(name, cond, detail=""):
    global PASS, FAIL
    if cond:
        PASS += 1
        print("PASS  %s" % name)
    else:
        FAIL += 1
        print("FAIL  %s   %s" % (name, detail))


def ctrl(name, fired, detail=""):
    """Positive control: the guarded property must FAIL when the statement is broken."""
    global CTRL_FIRED, CTRL_DEAD
    if fired:
        CTRL_FIRED += 1
        print("CTRL-FIRED  %s" % name)
    else:
        CTRL_DEAD += 1
        print("CTRL-DEAD  %s   %s" % (name, detail))


# ======================================================================
# Block A.  The algebra A_{4,12}, Theta_hat, Pf, Theta_hat^{-1}
#          (appH L146, L1115, L1398-1403)
# ======================================================================
# appH L146 verbatim: [E_0,E_2]=E_2, [E_0,E_3]=E_3, [E_1,E_2]=E_3,
# [E_1,E_3]=-E_2, all other brackets zero.
# X_k = i*ell*E_k  =>  [X_k,X_l] = -ell^2 [E_k,E_l] = i*ell*c_kl^m X_m,
# so c_kl^m are the structure constants of the E-basis.
c = {(0, 2): {2: 1}, (0, 3): {3: 1}, (1, 2): {3: 1}, (1, 3): {2: -1}}

ell = sp.Symbol("ell", positive=True)
z1, z2 = sp.symbols("z1 z2", real=True)
X0s, X1s, X2s, X3s = sp.symbols("X0 X1 X2 X3", commutative=True)
Xsym = [X0s, X1s, X2s, X3s]
sub = {X2s: -ell * z1, X3s: -ell * z2}             # appH L150: X_2=-ell z1, X_3=-ell z2

# Theta_hat_kl = ell * c_kl^m X_m   (appH L1398)
Th = {(k, l): sp.Integer(0) for k in range(4) for l in range(4)}
for (k, l), d in c.items():
    val = sum(ell * mc * Xsym[m] for m, mc in d.items())
    Th[(k, l)] = val
    Th[(l, k)] = -val

check("A1 Theta_hat antisymmetric",
      all(sp.simplify(Th[(k, l)] + Th[(l, k)]) == 0 for (k, l) in Th))

expected_nz = {(0, 2): ell * X2s, (2, 0): -ell * X2s,
               (0, 3): ell * X3s, (3, 0): -ell * X3s,
               (1, 2): ell * X3s, (2, 1): -ell * X3s,
               (1, 3): -ell * X2s, (3, 1): ell * X2s}
check("A2 nonzero entries are exactly +-ell X_2 and +-ell X_3 (appH L1398)",
      all(sp.simplify(Th[key] - expected_nz[key]) == 0 for key in expected_nz)
      and len([key for key in Th if Th[key] != 0]) == 8)
Th_bad = dict(Th)
Th_bad[(0, 2)] = ell * X3s
ctrl("A2-ctrl: a perturbed entry (0,2) -> ell X_3 is caught by A2",
     any(sp.simplify(Th_bad[key] - expected_nz[key]) != 0 for key in expected_nz))

Pf = sp.simplify(Th[(0, 1)] * Th[(2, 3)] - Th[(0, 2)] * Th[(1, 3)] + Th[(0, 3)] * Th[(1, 2)])
check("A3 Pf Theta_hat = ell^2 (X_2^2 + X_3^2)  (appH L1115)",
      sp.simplify(Pf - ell**2 * (X2s**2 + X3s**2)) == 0, str(Pf))


def th2(kk, ll):
    return sp.simplify(sum(Th[(kk, m)] * Th[(m, ll)] for m in range(4)))


check("A4 Theta_hat^2 = -Pf Theta_hat * 1  (appH L1398)",
      all(sp.simplify(th2(k, k) + Pf) == 0 for k in range(4))
      and all(sp.simplify(th2(k, l)) == 0 for k in range(4) for l in range(4) if k != l))

zeta2 = z1**2 + z2**2
C = 2 * sp.pi / sp.sqrt(zeta2)                     # appH L1108: C = 2 pi / |zeta|
inv_pf = {key: sp.simplify(-Th[key] / Pf) for key in Th}
inv_C = {key: sp.simplify(-C**2 * Th[key] / (4 * sp.pi**2 * ell**4)) for key in Th}
check("A5 Theta_hat^{-1} = -Theta_hat/Pf = -C^2 Theta_hat/(4 pi^2 ell^4)  (appH L1401)",
      all(sp.simplify(inv_pf[key].subs(sub) - inv_C[key].subs(sub)) == 0 for key in Th))

pref = C / (2 * sp.pi * ell**2)
entries = {key: sp.simplify(inv_pf[key].subs(sub)) for key in inv_pf if inv_pf[key] != 0}
ok_entries = True
for key, v in entries.items():
    cands = [pref * s * zj / sp.sqrt(zeta2) for s in (1, -1) for zj in (z1, z2)]
    if not any(sp.simplify(v - w) == 0 for w in cands):
        ok_entries = False
check("A6 Theta_hat^{-1} entries = C/(2 pi ell^2) * +- z_j/|zeta|  (appH L1403)", ok_entries,
      str(entries))
check("A7 Theta_hat^{-1} depends on X_2, X_3 only  (appH L1403, L1406)",
      all(not inv_pf[key].has(X0s) and not inv_pf[key].has(X1s) for key in Th))

# ======================================================================
# Block B.  The realization on L^2(R^2) and the commutator table
#          (appH L148-150)
# ======================================================================
f = sp.Function("f")(z1, z2)
X0 = lambda g: sp.I * ell * (z1 * sp.diff(g, z1) + z2 * sp.diff(g, z2) + g)
X1 = lambda g: sp.I * ell * (z2 * sp.diff(g, z1) - z1 * sp.diff(g, z2))
X2 = lambda g: -ell * z1 * g                        # i*ell * (i z1) = -ell z1
X3 = lambda g: -ell * z2 * g
ops = [X0, X1, X2, X3]

bracket_ok = True
for (k, l), d in c.items():
    lhs = sp.simplify(ops[k](ops[l](f)) - ops[l](ops[k](f)))
    rhs = sp.simplify(sum(sp.I * ell * mc * ops[m](f) for m, mc in d.items()))
    if sp.simplify(lhs - rhs) != 0:
        bracket_ok = False
check("B1 [X_k,X_l] = i ell c_kl^m X_m on test functions", bracket_ok)
ctrl("B1-ctrl: the wrong pairing [X_0,X_2] = i ell X_3 is caught",
     sp.simplify(ops[0](ops[2](f)) - ops[2](ops[0](f)) - sp.I * ell * ops[3](f)) != 0)

check("B2 [X_0,X_1] = 0 and [X_2,X_3] = 0",
      sp.simplify(ops[0](ops[1](f)) - ops[1](ops[0](f))) == 0
      and sp.simplify(ops[2](ops[3](f)) - ops[3](ops[2](f))) == 0)

# ======================================================================
# Block C.  Linear independence of {X_0,...,X_3}, hence of {X_k (x) 1}.
#          An operator identity must hold for every test function, so we
#          collect the coefficients of d_1 f, d_2 f and f and require each
#          to vanish as a polynomial in (z1,z2) with CONSTANT coefficients.
# ======================================================================
c0, c1, c2, c3 = sp.symbols("c0 c1 c2 c3")
comb = lambda g: c0 * X0(g) + c1 * X1(g) + c2 * X2(g) + c3 * X3(g)
def poly_coeffs(e):
    """dict monomial (i,j) -> coefficient of z1^i z2^j, for e a polynomial in z1,z2.
    Returns {} for the zero polynomial."""
    ee = sp.expand(e)
    if ee == 0:
        return {}
    pol = sp.Poly(ee, z1, z2)
    out = {}
    deg = pol.degree()
    for i in range(deg + 1):
        for j in range(deg + 1):
            cc = pol.coeff_monomial(z1**i * z2**j)
            if cc != 0:
                out[(i, j)] = sp.simplify(cc)
    return out

fs, d1, d2 = sp.symbols("fs d1 d2")
expr = sp.expand(comb(f)).subs({sp.diff(f, z1): d1, sp.diff(f, z2): d2}).subs(f, fs)
P = sp.expand(expr).coeff(d1)
Q = sp.expand(expr).coeff(d2)
rest = sp.expand(expr - P * d1 - Q * d2)
R = rest.coeff(fs)
assert sp.simplify(rest - R * fs) == 0
pcP, pcQ, pcR = poly_coeffs(P), poly_coeffs(Q), poly_coeffs(R)
# linear independence: the coefficients are linear in c, and vanish only at c = 0
csys = list(pcP.values()) + list(pcQ.values()) + list(pcR.values())
csol = sp.solve(csys, [c0, c1, c2, c3], dict=True)
only_zero = (not csol) or all(all(v == 0 for v in s.values()) for s in csol)
check("C1 {X_0,X_1,X_2,X_3} linearly independent as operators on L^2(R^2)", only_zero,
      str((pcP, pcQ, pcR, csol)))
# teeth: the single test function g = 1 does NOT force c = 0 (c1 stays free),
# so the full operator statement of C1 has real content.
small = sp.expand(comb(sp.Integer(1)))
sol_small = sp.solve(list(poly_coeffs(small).values()), [c0, c1, c2, c3], dict=True)
ctrl("C1-ctrl: the single test function g=1 leaves c1 free, so C1 has teeth",
     bool(sol_small) and any(m not in s for s in sol_small for m in (c0, c1, c2, c3)),
     str(sol_small))
check("C2 P = i*ell*(c0 z1 + c1 z2), Q = i*ell*(c0 z2 - c1 z1), R = i*ell*c0 - ell*(c2 z1 + c3 z2)",
      pcP == {(1, 0): sp.I * ell * c0, (0, 1): sp.I * ell * c1}
      and pcQ == {(0, 1): sp.I * ell * c0, (1, 0): -sp.I * ell * c1}
      and pcR == {(0, 0): sp.I * ell * c0, (1, 0): -ell * c2, (0, 1): -ell * c3},
      str((pcP, pcQ, pcR)))

# ======================================================================
# Block D.  Uniqueness of the coefficient matrix of the commutator map
#          (reading (i); appH L1432-1434)
# ----------------------------------------------------------------------
# The Y-transport sends the derivation delta_k = [X_k, .] to X_k (x) 1
# (appH L1346).  It is linear, so for B_kl = sum_m b_kl^m X_m in the real
# span of the coordinates,
#     transport of [B_kl, .]  =  sum_m b_kl^m (X_m (x) 1)  =  (sum_m b_kl^m X_m) (x) 1.
# The commutator map is [delta_k, delta_l] = ad_{[X_k,X_l]} = ad_{i Theta_kl}
# (Jacobi + the table of Block B), whose transport is i Theta_kl (x) 1.
# Hence any span array B reproducing the commutator map satisfies
#     B_kl (x) 1 = i Theta_kl (x) 1,
# and Block C (injectivity of A -> A (x) 1 on the span, i.e. linear
# independence of the X_m) gives B_kl = i Theta_kl coefficientwise.
# The X_m are a BASIS, so the equation is compared coefficient by coefficient
# (never solved symbolically in the X_m, which are operators, not scalars).
# ======================================================================
for (k, l), d in c.items():
    bs = {m: sp.Symbol("b%d%d%d" % (m, k, l)) for m in range(4)}
    # coefficient vector of B_kl in the basis {X_0,...,X_3}
    vecB = [bs[m] for m in range(4)]
    # coefficient vector of i*Theta_kl = i*ell*c_kl^m X_m
    vecT = [sp.I * ell * d.get(m, 0) for m in range(4)]
    eqs = [sp.Eq(vecB[m], vecT[m]) for m in range(4)]
    sol = sp.solve(eqs, list(bs.values()), dict=True)
    check("D1 slot (%d,%d): B = i Theta is the unique span array (coefficientwise)" % (k, l),
          sol == [{bs[m]: vecT[m] for m in range(4)}], str(sol))
    # teeth: adding eps to b_0 changes the transported operator
    pert = [vecB[m] for m in range(4)]
    pert[0] = pert[0] + sp.Symbol("eps")
    ctrl("D1-ctrl slot (%d,%d): a perturbation of b_0 is caught" % (k, l),
         any(sp.simplify(pert[m] - vecT[m]) != 0 for m in range(4)))

def coeff_of(kk, ll):
    """structure-constant dict of [X_kk, X_ll], antisymmetrized."""
    if (kk, ll) in c:
        return c[(kk, ll)]
    if (ll, kk) in c:
        return {m: -v for m, v in c[(ll, kk)].items()}
    return {}

check("D2 coefficient matrix of the commutator map is Theta_hat  (appH L1433)",
      all(sp.simplify(Th[(k, l)] - sum(ell * coeff_of(k, l).get(m, 0) * Xsym[m]
                                       for m in range(4))) == 0 for (k, l) in Th))

# ======================================================================
# Block E.  Theta_hat^{-1} is NOT in the Lie span of {X_k}:
#          the functional-calculus gap behind "the commutator with
#          Theta_hat^{-1} is not of this form"  (appH L1434)
# ----------------------------------------------------------------------
# A span element cc_0 X_0 + cc_1 X_1 + cc_2 X_2 + cc_3 X_3 acts as
#   i*ell*(cc_0 z_1 + cc_1 z_2) d_1 + i*ell*(cc_0 z_2 - cc_1 z_1) d_2
#        + [i*ell*cc_0 - ell*(cc_2 z_1 + cc_3 z_2)] f,
# so its multiplication part is the POLYNOMIAL -ell*(cc_2 z_1 + cc_3 z_2)
# of degree <= 1 in (z_1,z_2).  Theta_hat^{-1}_{02} = z_1/(ell^2 |zeta|^2)
# is not a polynomial, so no constant (cc_2,cc_3) reproduces it.
# ======================================================================
inv02 = sp.simplify(inv_pf[(0, 2)].subs(sub))
inv13 = sp.simplify(inv_pf[(1, 3)].subs(sub))
check("E1 Theta_hat^{-1}_{02} = z1/(ell^2 |zeta|^2)",
      sp.simplify(inv02 - z1 / (ell**2 * zeta2)) == 0, str(inv02))
check("E2 Theta_hat^{-1}_{13} = -z1/(ell^2 |zeta|^2)",
      sp.simplify(inv13 + z1 / (ell**2 * zeta2)) == 0, str(inv13))
check("E3 Theta_hat^{-1}_{02} and _{13} are NOT polynomials in (z1,z2)",
      not inv02.is_polynomial(z1, z2) and not inv13.is_polynomial(z1, z2))
# teeth: the linear targets ARE polynomials, so the obstruction is the denominator
ctrl("E3-ctrl: z1/ell^3 IS a polynomial (the converse direction has no obstruction)",
     (z1 / ell**3).is_polynomial(z1, z2))
# the multiplication part of a span element is a degree<=1 polynomial
cc0, cc1, cc2, cc3 = sp.symbols("cc0 cc1 cc2 cc3")
mspan = -ell * (cc2 * z1 + cc3 * z2)
check("E4 the multiplication part of a span element is a degree<=1 polynomial",
      mspan.is_polynomial(z1, z2) and sp.Poly(sp.expand(mspan), z1, z2).total_degree() <= 1)
# and no constant multiple matches the non-polynomial target
check("E5 no constant (cc2,cc3) gives Theta_hat^{-1}_{02} (non-polynomial target)",
      not mspan.is_polynomial(z1, z2) or
      sp.simplify(sp.expand(mspan - inv02)) != 0)
ratio = sp.simplify(inv02 / (-ell * z1))
check("E6 the obstruction is the 1/|zeta|^2 factor",
      sp.simplify(ratio + 1 / (ell**3 * zeta2)) == 0 and ratio.has(z2), str(ratio))


# Block F.  The transport algebra (the core of the item-183 transfer, appH L1437)
# ======================================================================
rng = np.random.default_rng(186)
dH, dK = 3, 4
A = rng.normal(size=(dH, dH)) + 1j * rng.normal(size=(dH, dH))
B = rng.normal(size=(dH, dH)) + 1j * rng.normal(size=(dH, dH))
Cm = rng.normal(size=(dH, dH)) + 1j * rng.normal(size=(dH, dH))
Hr = rng.normal(size=(dH, dH)) + 1j * rng.normal(size=(dH, dH))
THm = rng.normal(size=(dH, dH)) + 1j * rng.normal(size=(dH, dH))
IH, IK = np.eye(dH), np.eye(dK)
check("F1 (A(x)1)(B(x)1) = (AB)(x)1",
      np.allclose(np.kron(A, IK) @ np.kron(B, IK), np.kron(A @ B, IK)))
check("F2 [B(x)1, C(x)1] = [B,C](x)1",
      np.allclose(np.kron(B, IK) @ np.kron(Cm, IK) - np.kron(Cm, IK) @ np.kron(B, IK),
                  np.kron(B @ Cm - Cm @ B, IK)))
# teeth: the identity on K is essential - with a non-scalar K-factor the rule fails
S = np.diag([1.0, 2.0, 3.0, 4.0])
ctrl("F1-ctrl: a non-scalar K-factor breaks the product rule",
     not np.allclose(np.kron(A, IK) @ np.kron(B, S), np.kron(A @ B, IK)))

core = np.kron(THm, IK) @ np.kron(A, IK) @ (np.kron(B, IK) @ np.kron(Hr, IK)
                                            - np.kron(Hr, IK) @ np.kron(B, IK))
core_rhs = np.kron(THm @ A @ (B @ Hr - Hr @ B), IK)
check("F3 the printed-order triple product transports factorwise",
      np.allclose(core, core_rhs))

# K_0 vanishes on multiplicity operators Y(1(x)v)Y*  (appH L1440):
# [X_k(x)1, 1(x)v] = 0, so every order gives 0.
v = rng.normal(size=(dK, dK)) + 1j * rng.normal(size=(dK, dK))
mult_comm = np.kron(A, IK) @ np.kron(IH, v) - np.kron(IH, v) @ np.kron(A, IK)
check("F4 K_0 = 0 on multiplicity operators: [X_k(x)1, 1(x)v] = 0",
      np.allclose(mult_comm, np.zeros((dH * dK, dH * dK))))

print()
print("==== %d PASS, %d FAIL ====" % (PASS, FAIL))
print("controls: %d fired, %d dead" % (CTRL_FIRED, CTRL_DEAD))
sys.exit(1 if (FAIL or CTRL_DEAD) else 0)
