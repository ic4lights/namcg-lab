# -*- coding: utf-8 -*-
"""
Item 186 verification, part 2.

Checks (i) the Hilbert-Schmidt trace factorization and its divergence on the
fluctuation space, (ii) the Fock trace of a second-quantized operator, (iii) the
non-multiplicativity of dGamma_F (the ordering datum a Fock-space K_0 would
need), (iv) the modular normalization that forces the charge into the form
dGamma_F of a one-particle operator, and (v) the symbol-level consequences of
the integrated spread formula that the one-particle reading consumes.

Objects are the integrated ones of appH sec:status-A:
  L1191     modular group/conjugation of M(E) for E standard: Gamma_F(Delta_E^{it}), Gamma_F(J_E)
  L1205     ln Delta_{M_0} = (2 pi/ell) dGamma_F(X_0)
  L1310     k = -(1/ell)(+- X_0 + gamma_2 X_2 + gamma_3 X_3) on H_-
  L1340-1342 the unitary Y and the multiplicity space K = L^2(C, d^2 q)
  L1419-1427 the spread formula, S_kl d_k d_l f = ell^2 (u_20 - u_02), K_0[ln h_P] = i
  L1429-1430 K_0 is i times a symmetric operator; the real charge is -i K_0
  L1434     the two readings (inputs at L1449)
  L1437     the item-183 transfer identity
  L1443     -i K_0[H] = k exactly when H = 2k + c*1
  L1469     the charge is independent of the measurable field upsilon -> e_upsilon

Symbolic output is a check, not a proof.

Run from this folder:   python s186_fock.py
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
    global CTRL_FIRED, CTRL_DEAD
    if fired:
        CTRL_FIRED += 1
        print("CTRL-FIRED  %s" % name)
    else:
        CTRL_DEAD += 1
        print("CTRL-DEAD  %s   %s" % (name, detail))


# ======================================================================
# Block G.  The Hilbert-Schmidt trace on the fluctuation space factorizes,
#          and the K-factor contributes Tr_K(1) = infinity.
#          (appH L1340-1342: Y: H (x) K -> HS(H); L1437: the transfer puts
#           the K-factor of the transferred charge at the identity.)
# ======================================================================
rng = np.random.default_rng(186)
dH = 3


def trace_factorization(mK):
    """Tr_{HS}(A (x) 1_K) = Tr_H(A) * dim K, computed as an actual HS trace."""
    A = rng.normal(size=(dH, dH)) + 1j * rng.normal(size=(dH, dH))
    IK = np.eye(mK)
    M = np.kron(A, IK)
    return np.trace(M), np.trace(A) * mK


okG = True
for mK in (1, 2, 5, 17):
    tHS, tF = trace_factorization(mK)
    if not np.isclose(tHS, tF):
        okG = False
check("G1 Tr_{HS}(A (x) 1_K) = Tr_H(A) * dim K", okG)

# the K-factor factor grows without bound when Tr_H(A) != 0
A0 = rng.normal(size=(dH, dH)) + 1j * rng.normal(size=(dH, dH))
trA = np.trace(A0)
growth = [abs(np.trace(np.kron(A0, np.eye(mK)))) for mK in (1, 10, 100, 1000)]
check("G2 the HS trace of the transferred charge grows like dim K when Tr_H(A) != 0",
      np.all(np.diff(growth) > 0) and abs(growth[-1] - abs(trA) * 1000) < 1e-6 * abs(trA) * 1000,
      str(growth))
ctrl("G2-ctrl: a traceless A gives HS trace 0 at every dim K (so G2 has teeth)",
      all(abs(np.trace(np.kron(A0 - trA / dH * np.eye(dH), np.eye(mK)))) < 1e-9
          for mK in (1, 10, 100)))

# the divergence is in the K-factor alone, independent of H
# the divergence is in the K-factor alone, independent of H: the transfer
# L1437 puts the K-factor of the transferred charge at the identity, whose
# trace is dim K, unbounded because K = L^2(C, d^2 q) is infinite-dimensional.
dims = (1, 10, 1000)
traceK = [float(np.trace(np.eye(mK))) for mK in dims]
check("G3 the K-factor trace equals dim K and is unbounded as dim K grows",
      all(traceK[i] == dims[i] for i in range(len(dims)))
      and all(traceK[i + 1] > traceK[i] for i in range(len(dims) - 1)),
      str(list(zip(dims, traceK))))

# ======================================================================
# Block H.  The Fock trace of a second-quantized operator.
#          On Sym^n of a d-dimensional one-particle space with
#          h = diag(a,b) (d=2),  Tr_{Sym^n}(dGamma_F(h)) = n(n+1)/2 * Tr(h).
#          The sum over n diverges, and the n=1 term is the one-particle trace.
#          (appH L1185-1191: the Bose Fock space, Gamma_F, dGamma_F.)
# ======================================================================
def dGamma_diag(h_eigs, n):
    """Diagonal of dGamma_F(h) on Sym^n of C^d for h diagonal: eigenvalues
    (n-k)*h_1 + k*h_2 for the basis |n-k, k>, k=0..n (d=2)."""
    return np.array([(n - k) * h_eigs[0] + k * h_eigs[1] for k in range(n + 1)])


a, b = 1.3, -0.7
he = np.array([a, b])
tr_h = a + b
okH = True
for n in range(1, 7):
    ev = dGamma_diag(he, n)
    if not np.isclose(ev.sum(), n * (n + 1) / 2 * tr_h):
        okH = False
check("H1 Tr_{Sym^n}(dGamma_F(h)) = n(n+1)/2 * Tr(h) for n=1..6 (d=2)", okH)
partials = [sum(dGamma_diag(he, n).sum() for n in range(0, N + 1)) for N in (1, 5, 20, 100)]
check("H2 the Fock trace diverges as the particle number is increased",
      all(partials[i + 1] > partials[i] for i in range(len(partials) - 1))
      and partials[-1] > 1e4 * partials[0], str(partials))
ctrl("H2-ctrl: h = 0 gives Fock trace 0 at every N (so H2 has teeth)",
      all(dGamma_diag(np.array([0.0, 0.0]), n).sum() == 0 for n in range(0, 8)))
# the n=1 term is the one-particle trace, not the Fock trace
check("H3 the n=1 term is Tr(h), so the Fock trace is not the one-particle trace",
      np.isclose(dGamma_diag(he, 1).sum(), tr_h)
      and not np.isclose(partials[2], tr_h))
# nonlinearity in h: the Fock trace is a symmetric function of the eigenvalues,
# and Tr_F(dGamma_F(h1+h2)) != Tr_F(dGamma_F(h1)) + Tr_F(dGamma_F(h2)) at fixed N
# once n >= 2 contributes (the sum is linear in Tr h here, so test the operator
# form instead: dGamma_F is linear in h, but the Fock TRACE is not the one-particle trace)
h1 = np.array([1.0, 0.0])
h2 = np.array([0.0, 1.0])
N = 3
lhs = sum(dGamma_diag(h1 + h2, n).sum() for n in range(N + 1))
rhs = sum(dGamma_diag(h1, n).sum() + dGamma_diag(h2, n).sum() for n in range(N + 1))
check("H4 the truncated Fock trace is additive in h at fixed N (linear in Tr h)",
      np.isclose(lhs, rhs))

# ======================================================================
# Block I.  dGamma_F is NOT multiplicative: a Fock-space K_0 built from
#          products of lifted operators differs from the lift of the
#          one-particle product by the symmetrization (contraction) terms,
#          i.e. by a new ordering datum.
#          (appH L1185: dGamma_F is the generator map of Gamma_F.)
# ======================================================================
d = 2
# Sym^2(C^2) basis: |11>, (|12>+|21>)/sqrt2, |22>
basis2 = np.array([[1, 0, 0, 0],
                   [0, 1 / np.sqrt(2), 1 / np.sqrt(2), 0],
                   [0, 0, 0, 1]]).T          # 4 x 3, columns orthonormal


def sym_basis(n, d):
    """Orthonormal basis of Sym^n(C^d) as rows of a (d^n x dim) matrix."""
    from itertools import combinations_with_replacement
    multis = list(combinations_with_replacement(range(d), n))
    cols = []
    for mono in multis:
        # symmetrized tensor product of the basis vectors
        vecs = []
        from itertools import permutations
        for perm in set(permutations(mono)):
            v = np.zeros(d**n)
            idx = 0
            for p in perm:
                idx = idx * d + p
            v[idx] = 1.0
            vecs.append(v)
        cols.append(np.sum(vecs, axis=0) / np.sqrt(len(vecs)))
    return np.array(cols).T                    # d^n x dim, orthonormal


def dGamma(A, n, d):
    """dGamma_F(A) restricted to Sym^n(C^d), as a (dim x dim) matrix."""
    B = sym_basis(n, d)
    # A acts on each tensor factor: sum_i 1^{i-1} (x) A (x) 1^{n-i}
    total = np.zeros((d**n, d**n), dtype=complex)
    for i in range(n):
        op = np.zeros((d**n, d**n), dtype=complex)
        # build A on factor i by embedding
        for idx in range(d**n):
            digits = [(idx // d**(n - 1 - j)) % d for j in range(n)]
            new = list(digits)
            new[i] = None
            for j in range(n):
                if j == i:
                    continue
            # action: replace digit i by sum_k A[digit_i, k] * k
            di = digits[i]
            for k in range(d):
                # standard column-ket convention: A acts on factor i by
                # |a> -> sum_k A[k,a] |k>, so the matrix element is A[k, di]
                coef = A[k, di]
                if coef == 0:
                    continue
                nd = list(digits)
                nd[i] = k
                nidx = 0
                for j in range(n):
                    nidx = nidx * d + nd[j]
                op[nidx, idx] += coef
        total += op
    return B.T @ total @ B



def sym_tensor(A, B, d, n=2):
    """(A (x) B + B (x) A) on the full tensor space C^{d^n}."""
    out = np.zeros((d**n, d**n), dtype=complex)
    for idx in range(d**n):
        dig = [(idx // d**(n - 1 - j)) % d for j in range(n)]
        for k in range(d**n):
            dink = [(k // d**(n - 1 - j)) % d for j in range(n)]
            # matrix element <dig| (A(x)B + B(x)A) |dink>, stored at [idx, k]
            out[idx, k] = A[dig[0], dink[0]] * B[dig[1], dink[1]]                 + B[dig[0], dink[0]] * A[dig[1], dink[1]]
    return out


A2 = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
B2 = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
dgA = dGamma(A2, 2, d)
dgB = dGamma(B2, 2, d)
dgAB = dGamma(A2 @ B2, 2, d)
diff = dgA @ dgB - dgAB
Bs2 = sym_basis(2, d)
diff_restricted = Bs2.T @ sym_tensor(A2, B2, d, 2) @ Bs2
check("I1 dGamma_F(A)dGamma_F(B) - dGamma_F(AB) = (A(x)B + B(x)A)|_{Sym^2}",
      np.allclose(diff, diff_restricted, atol=1e-9), str(np.abs(diff - diff_restricted).max()))
check("I2 dGamma_F is NOT multiplicative on Sym^2: the difference is nonzero",
      np.abs(diff).max() > 1e-6, str(np.abs(diff).max()))
# teeth: on the ONE-PARTICLE sector the lift IS multiplicative, so the
# difference is a genuine n >= 2 (contraction) effect, not an artifact of dGamma
dgA1 = dGamma(A2, 1, d)
dgB1 = dGamma(B2, 1, d)
dgAB1 = dGamma(A2 @ B2, 1, d)
ctrl("I2-ctrl: on Sym^1 the lift is multiplicative, so the difference is an n>=2 effect",
     np.abs(dgA1 @ dgB1 - dgAB1).max() < 1e-9 and np.abs(diff).max() > 1e-6)
# the same on Sym^3
A3 = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
B3 = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
dgA3 = dGamma(A3, 3, d)
dgB3 = dGamma(B3, 3, d)
dgAB3 = dGamma(A3 @ B3, 3, d)
check("I3 non-multiplicativity persists on Sym^3",
      np.abs(dgA3 @ dgB3 - dgAB3).max() > 1e-6)
# and it is present even for SCALAR one-particle operators, because
# dGamma_F(1) = N (the particle-number operator) on Sym^n, n >= 2:
# the contraction does not need a noncommutative A, B
lam, mu = 0.7, -1.2
dgS = dGamma(lam * np.eye(d), 2, d) @ dGamma(mu * np.eye(d), 2, d)     - dGamma(lam * mu * np.eye(d), 2, d)
check("I4 the contraction is present even for scalar operators: dGamma_F(1) = N on Sym^n",
      np.allclose(dgS, np.eye(3) * (2 * 1 * lam * mu), atol=1e-9), str(dgS))

# ======================================================================
# Block J.  The modular normalization forces the charge into the form
#          dGamma_F of a one-particle operator.
#          (appH L1191: modular group of M(E) is Gamma_F(Delta_E^{it});
#           L1205: ln Delta_{M_0} = (2 pi/ell) dGamma_F(X_0);
#           L1307/L1456: the comparison requires 2 pi (-i K_0) = -ln Delta_M.)
# ======================================================================
ell_s = sp.Symbol("ell", positive=True)
X0s, X2s, X3s = sp.symbols("X0 X2 X3", commutative=True)
# L1205: ln Delta_{M_0} = (2 pi/ell) dGamma_F(X_0)
# L1307: 2 pi (-i K_0) = -ln Delta_{M_0}
#   =>  -i K_0 = -(1/(2 pi)) * (2 pi/ell) dGamma_F(X_0) = dGamma_F(-X_0/ell)
charge = sp.simplify(-1 / (2 * sp.pi) * (2 * sp.pi / ell_s) * X0s)
check("J1 -i K_0 = dGamma_F(-X_0/ell) from L1205 + L1307",
      sp.simplify(charge + X0s / ell_s) == 0, str(charge))
# L1310: k = -(1/ell)(+- X_0 + gamma_2 X_2 + gamma_3 X_3); upper sign, gamma=0 gives -X_0/ell
k_upper = -X0s / ell_s
check("J2 the upper-sign charge k of L1310 equals -X_0/ell (gamma_2=gamma_3=0)",
      sp.simplify(k_upper - charge) == 0)
# so the comparison -i K_0 = dGamma_F(k) is consistent with the modular side
check("J3 -i K_0 = dGamma_F(k) on the modular side (upper sign, gamma=0)",
      sp.simplify(charge - k_upper) == 0)

# ======================================================================
# Block K.  Symbol-level consequences of the integrated spread formula
#          (appH L1419-1427, L1443) that the one-particle reading consumes.
# ======================================================================
x0, x1, x2, x3 = sp.symbols("x0 x1 x2 x3", real=True)
eps = lambda f: x0 * sp.diff(f, x0) + x1 * sp.diff(f, x1) + x2 * sp.diff(f, x2) + x3 * sp.diff(f, x3)
# L1462: f_k = -(1/ell)(+- x_0 + gamma_2 x_2 + gamma_3 x_3)
g2, g3 = sp.symbols("gamma2 gamma3", real=True)
fk = -(x0 + g2 * x2 + g3 * x3) / ell_s
check("K1 eps f_k = f_k (f_k homogeneous of degree 1)",
      sp.simplify(eps(fk) - fk) == 0)
# L1421: S_kl d_k d_l f = ell^2 (u_20 - u_02); with S = ell^2 diag(1/2,-1/2,0,0)
# (appH L162), S_kl d_k d_l f = (ell^2/2)(d_0^2 - d_1^2) f
f_gen = (sp.Function("u20")(x2, x3) * x0**2 + sp.Function("u02")(x2, x3) * x1**2
         + sp.Function("u11")(x2, x3) * x0 * x1 + sp.Function("u10")(x2, x3) * x0
         + sp.Function("u01")(x2, x3) * x1 + sp.Function("u00")(x2, x3))
S_term = (ell_s**2 / 2) * (sp.diff(f_gen, x0, 2) - sp.diff(f_gen, x1, 2))
check("K2 S_kl d_k d_l f = ell^2 (u_20 - u_02)  (appH L1421)",
      sp.simplify(S_term - ell_s**2 * (sp.Function("u20")(x2, x3) - sp.Function("u02")(x2, x3))) == 0)
# for f_k and for ln h_P the S-term vanishes (u_20 = u_02 = 0)
check("K3 the S-term vanishes for f_k and for any f independent of (x0,x1)",
      sp.simplify((ell_s**2 / 2) * (sp.diff(fk, x0, 2) - sp.diff(fk, x1, 2))) == 0)
# L1427: eps ln Pf Theta = 2, with Pf Theta = ell^2 (x_2^2 + x_3^2) (appH L150)
Pf = ell_s**2 * (x2**2 + x3**2)
check("K4 eps ln Pf Theta = 2  (appH L1427)", sp.simplify(eps(sp.log(Pf)) - 2) == 0)
# hence K_0[ln h_P] = i for every order (the S-term vanishes)
check("K5 K_0[ln h_P] = i for every order",
      sp.simplify(sp.I / 2 * eps(sp.log(Pf)) - sp.I) == 0)
# L1443 / L1461: -i K_0[2k + c] = k, i.e. K_0[2 f_k + c] = i f_k
fH = 2 * fk + sp.Symbol("c", real=True)
check("K6 K_0[2 f_k + c] = i f_k (so -i K_0[2k+c] = k)  (appH L1443, L1461)",
      sp.simplify(sp.I / 2 * eps(fH) - sp.I * fk) == 0)
# K_0 of a constant is 0
check("K7 K_0[constant] = 0", sp.simplify(sp.I / 2 * eps(sp.Symbol("c2", real=True))) == 0)
# the reversal-symmetric average of the six orders on H = c_k X_k is (i/2) H,
# independent of the order weight o  (appH L1423 + L1409)
o = sp.Symbol("o", real=True)
c0, c1, c2, c3 = sp.symbols("c0 c1 c2 c3", real=True)
H = c0 * X0s + c1 * sp.Symbol("X1") + c2 * X2s + c3 * X3s
X1s = sp.Symbol("X1")
H = c0 * X0s + c1 * X1s + c2 * X2s + c3 * X3s
# printed order (i/2)H - ell c_0 ; reverse (i/2)H + ell c_0 ; other four (i/2)H
K0_rev = o * (sp.I / 2 * H - ell_s * c0) + o * (sp.I / 2 * H + ell_s * c0) \
    + (1 - 2 * o) * (sp.I / 2 * H)
check("K8 the reversal-symmetric K_0 on c_k X_k is (i/2)H, independent of o  (appH L1423)",
      sp.simplify(K0_rev - sp.I / 2 * H) == 0)
ctrl("K8-ctrl: the printed order alone is NOT order-independent (it carries -ell c_0)",
      sp.simplify((sp.I / 2 * H - ell_s * c0) - sp.I / 2 * H) != 0)

print()
print("==== %d PASS, %d FAIL ====" % (PASS, FAIL))
print("controls: %d fired, %d dead" % (CTRL_FIRED, CTRL_DEAD))
sys.exit(1 if (FAIL or CTRL_DEAD) else 0)