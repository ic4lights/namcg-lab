# -*- coding: utf-8 -*-
"""Verification pack for proposal 210 round 2 (the scalar shift kappa of item 206).

usage: python -B verify210_r2.py [D N seed]     defaults D=60 N=3 seed=210

Model of the configuration space: a fluctuation is a pair (a, c) with a = (a_0..a_3)
Hermitian matrices on C^D (stand-in for finite-rank operators with range in D_0) and
c in R^4 (coefficients of the identity, kept separate as in infinite dimension).
The finite-rank part of Y = X + a + c is a; T_c and kappa act as in item 206.

V1  converse: T_c + kappa(mu, M) preserves Delta S for all w patterns, is affine and
    gauge covariant (Tr invariant), for random mu, M; teeth: a non-scalar shift breaks Delta S.
V2  translation quotient: T(Y + c') = T(Y) + M c'; q(T(Y)) = q(T_c(Y)) = R U a U*.
V3  norm discontinuity of Tr: ||Q_j/j||_HS = j^-1/2, ||Q_j/j|| = 1/j, Tr = 1; ||b + s 1|| >= |s|
    for finite-rank b (equality on ker b); image norm >= |mu|.  Teeth: trace-norm bound holds.
V4  truncation compatibility: ||(L(c Q_j)_k - L(c)_k) x|| -> 0 iff mu = 0 and M = R;
    diverges for mu != 0 (item-206 example), tends to ||((R-M)c)_k x|| for mu = 0, M != R.
V5  U_{alpha,n} covariance bookkeeping: U* X U = R X + C, V X V* = X + s => W X W* = X + R s;
    M s = R s for two s gives M = R on e_0, e_1; mu unconstrained (Tr invariant).
V6  U_{alpha,n} on the plane (sympy): e^{-i Lambda} (zeta.grad) e^{i Lambda} = zeta.grad + i alpha,
    e^{-i Lambda} d_theta e^{i Lambda} = d_theta + i n, commutes with zeta_1, zeta_2.
V7  finite N: real-linear maps of Herm(N) commuting with Ad V, V in U(N): commutant dimension 2,
    spanned by id and Tr(.)1; the trace-free part is preserved.
V8  review-r1 Finding 4 (naive large-N caution): finite-N covariant maps r a + s_N Tr(a) 1 with
    s_N N -> lam != 0 give mu = 0 on fixed finite-rank fluctuations but M = r + lam on the
    constant shift (a = c 1_N), so truncation compatibility (M = R = r) fails; s_N = o(1/N) passes.
"""
import sys
import numpy as np
import sympy as sp

D = int(sys.argv[1]) if len(sys.argv) > 1 else 60
NN = int(sys.argv[2]) if len(sys.argv) > 2 else 3
SEED = int(sys.argv[3]) if len(sys.argv) > 3 else 210
rng = np.random.default_rng(SEED)
PASS = FAIL = 0


def check(name, cond, info=''):
    global PASS, FAIL
    if cond:
        PASS += 1
    else:
        FAIL += 1
        print('FAIL', name, info)


def herm(n, rank=None):
    if rank is None:
        A = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        return (A + A.conj().T) / 2
    B = rng.normal(size=(n, rank)) + 1j * rng.normal(size=(n, rank))
    lam = rng.normal(size=rank)
    return (B * lam) @ B.conj().T


def unitary(n):
    A = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    Q, Rr = np.linalg.qr(A)
    return Q * (np.diag(Rr) / abs(np.diag(Rr)))


def comm(A, B):
    return A @ B - B @ A


def K(Y, w):
    """kinetic term -(1/4) sum w_m w_n Tr([Y_m,Y_n]^2) with g = 1; Y_k = (matrix, scalar)."""
    tot = 0.0
    for m in range(4):
        for n in range(4):
            Cm = comm(Y[m][0] + Y[m][1] * np.eye(Y[m][0].shape[0]), Y[n][0] + Y[n][1] * np.eye(Y[n][0].shape[0]))
            tot += -0.25 * w[m] * w[n] * np.trace(Cm @ Cm).real
    return tot


def O_w(w):
    """random element of O(diag w) via exp of a w-antisymmetric generator times a reflection."""
    W = np.diag(w).astype(float)
    A = rng.normal(size=(4, 4))
    G = A - W @ A.T @ W            # W G^T W = -G  => exp(G) preserves W
    E = np.eye(4)
    term = np.eye(4)
    for p in range(1, 40):
        term = term @ G / p
        E = E + term
    P = np.diag([1, 1, 1, -1]) if rng.random() < 0.5 else np.eye(4)
    return E @ P


W_PATTERNS = [(-1, 1, 1, 1), (1, -1, 1, 1), (1, 1, -1, 1), (1, 1, 1, -1), (1, 1, 1, 1), (-1, -1, -1, 1), (-1, 1, -1, -1)]
d = min(D, 24)  # matrix size for the action checks (cost)

# ---------------- V1 converse ----------------
for w in W_PATTERNS:
    R = O_w(w)
    check('V1-Ow', np.allclose(R.T @ np.diag(w) @ R, np.diag(w), atol=1e-8), str(w))
    X = [(herm(d), 0.0) for _ in range(4)]
    U = unitary(d)
    Cc = rng.normal(size=4)
    mu = rng.normal(size=(4, 4))
    M = rng.normal(size=(4, 4))
    a = [herm(d, rank=3) for _ in range(4)]
    c = rng.normal(size=4)
    Y = [(X[k][0] + a[k], c[k]) for k in range(4)]

    def Tc(Y):
        out = []
        for k in range(4):
            mat = sum(R[k, l] * U @ Y[l][0] @ U.conj().T for l in range(4))
            out.append((mat, sum(R[k, l] * Y[l][1] for l in range(4)) + Cc[k]))
        return out

    def kap(a, c):
        return np.array([sum(mu[k, l] * np.trace(a[l]).real for l in range(4)) + sum((M - R)[k, l] * c[l] for l in range(4))
                         for k in range(4)])

    TY = Tc(Y)
    kv = kap(a, c)
    TYk = [(TY[k][0], TY[k][1] + kv[k]) for k in range(4)]
    K0 = K(Y, w)
    check('V1-Tc-preserves-K', abs(K(TY, w) - K0) < 1e-7 * (1 + abs(K0)), str(w))
    check('V1-kappa-preserves-K', abs(K(TYk, w) - K0) < 1e-7 * (1 + abs(K0)), str(w))
    # teeth: a non-scalar shift of the same size breaks the action
    Bad = [(TY[k][0] + (kv[k] * herm(d, rank=1) if k == 2 else 0), TY[k][1]) for k in range(4)]
    check('V1-teeth-nonscalar', abs(K(Bad, w) - K0) > 1e-6, str(w))
    # gauge covariance of kappa: Tr(V a V*) = Tr a, scalars unchanged
    V = unitary(d)
    aV = [V @ a[k] @ V.conj().T for k in range(4)]
    check('V1-kappa-invariant', np.allclose(kap(aV, c), kv, atol=1e-9))
    # affinity: kappa linear in (a, c)
    a2 = [herm(d, rank=2) for _ in range(4)]
    c2 = rng.normal(size=4)
    check('V1-kappa-linear', np.allclose(kap([a[k] + 2.5 * a2[k] for k in range(4)], c + 2.5 * c2),
                                         kap(a, c) + 2.5 * kap(a2, c2), atol=1e-9))

# ---------------- V2 translation quotient ----------------
w = (-1, 1, 1, 1)
R = O_w(w); U = unitary(d); mu = rng.normal(size=(4, 4)); M = rng.normal(size=(4, 4))


def L(a, c):
    fr = [sum(R[k, l] * U @ a[l] @ U.conj().T for l in range(4)) for k in range(4)]
    sc = np.array([sum(mu[k, l] * np.trace(a[l]).real for l in range(4)) + sum(M[k, l] * c[l] for l in range(4)) for k in range(4)])
    return fr, sc


def Lc(a, c):
    fr = [sum(R[k, l] * U @ a[l] @ U.conj().T for l in range(4)) for k in range(4)]
    return fr, R @ c


for _ in range(5):
    a = [herm(d, rank=3) for _ in range(4)]; c = rng.normal(size=4); cp = rng.normal(size=4)
    f1, s1 = L(a, c + cp); f0, s0 = L(a, c)
    check('V2-translation-equivariant', all(np.allclose(f1[k], f0[k]) for k in range(4)) and np.allclose(s1, s0 + M @ cp))
    g, _ = Lc(a, c)
    check('V2-quotient-agrees', all(np.allclose(f0[k], g[k]) for k in range(4)))
    # teeth: the scalar parts differ unless mu = 0 and M = R
    check('V2-teeth-scalar-differs', not np.allclose(s0, R @ c))

# ---------------- V3 norm discontinuity ----------------
for j in (2, 5, 10, min(D - 5, 40)):
    Q = np.zeros((D, D)); Q[:j, :j] = np.eye(j)
    a = Q / j
    check('V3-HS', abs(np.linalg.norm(a) - j ** -0.5) < 1e-12)
    check('V3-op', abs(np.linalg.norm(a, 2) - 1 / j) < 1e-12)
    check('V3-trace', abs(np.trace(a) - 1) < 1e-12)
    Ud = unitary(D)
    for s in (0.7, -1.3):
        img = 0.9 * Ud @ Q @ Ud.conj().T / j + s * np.eye(D)    # rank j < D
        check('V3-image-norm>=|mu|', np.linalg.norm(img, 2) >= abs(s) - 1e-12, (j, s))
        # equality on ker b
        b = 0.9 * Ud @ Q @ Ud.conj().T / j
        _, sv, Vh = np.linalg.svd(b)
        x = Vh[-1].conj()
        check('V3-equals-s-on-ker', np.allclose(img @ x, s * x, atol=1e-10))
    # trace norm is not violated: |Tr a| <= ||a||_1 for random finite-rank a
    A = herm(D, rank=4)
    check('V3-teeth-trace-norm', abs(np.trace(A).real) <= np.abs(np.linalg.eigvalsh(A)).sum() + 1e-9)
# teeth: if b has full rank the lower bound can fail
b = -0.7 * np.eye(5) + 0.01 * herm(5)
check('V3-teeth-fullrank', np.linalg.norm(b + 0.7 * np.eye(5), 2) < 0.7)

# ---------------- V4 truncation compatibility ----------------
Dl = D
# banded unitary: product of nearest-neighbour rotations (keeps U* x concentrated)
Ub = np.eye(Dl, dtype=complex)
for i in range(Dl - 1):
    th = rng.normal()
    G = np.eye(Dl, dtype=complex)
    G[i, i] = G[i + 1, i + 1] = np.cos(th)
    G[i, i + 1] = -np.sin(th); G[i + 1, i] = np.sin(th)
    if i % 3 == 0:
        Ub = Ub @ G
x = np.exp(-0.25 * np.arange(Dl)) * (1 + 0.3 * rng.normal(size=Dl)); x = x / np.linalg.norm(x)
R = O_w((-1, 1, 1, 1)); c = rng.normal(size=4)
cases = {
    'class (mu=0, M=R)': (np.zeros((4, 4)), R.copy()),
    'item-206 example (mu_02=1, M=R)': (np.eye(4)[:, [0]] @ np.eye(4)[[2], :], R.copy()),
    'mu=0, M!=R': (np.zeros((4, 4)), R + np.diag([0.5, 0, 0, 0])),
}
js = list(range(4, Dl + 1, max(1, Dl // 12))) + [Dl]
for name, (mu, M) in cases.items():
    errs = []
    for j in js:
        Q = np.zeros((Dl, Dl)); Q[:j, :j] = np.eye(j)
        UQ = Ub @ Q @ Ub.conj().T
        err = 0.0
        for k in range(4):
            Lk = sum(R[k, l] * c[l] for l in range(4)) * UQ + j * sum(mu[k, l] * c[l] for l in range(4)) * np.eye(Dl)
            target = sum(M[k, l] * c[l] for l in range(4)) * np.eye(Dl)
            err += np.linalg.norm((Lk - target) @ x) ** 2
        errs.append(err ** 0.5)
    if name.startswith('class'):
        check('V4-class-converges', errs[-1] < 1e-10 and errs[-1] <= errs[0], errs)
        check('V4-class-monotone-tail', all(errs[i + 1] <= errs[i] + 1e-12 for i in range(len(errs) - 1)), errs)
    elif name.startswith('item-206'):
        bnd = 2 * np.linalg.norm(R @ c)
        check('V4-example-lower-bound', all(errs[i] >= js[i] * abs(c[2]) - bnd - 1e-9 for i in range(len(js))), errs)
        check('V4-example-slope', abs(errs[-1] / Dl - abs(c[2])) <= bnd / Dl + 1e-9, (errs[-1] / Dl, abs(c[2])))
    else:
        lim = abs(0.5 * c[0]) * np.linalg.norm(x)
        check('V4-MneR-limit', abs(errs[-1] - lim) < 1e-9, (errs[-1], lim))
        check('V4-MneR-nonzero', errs[-1] > 1e-6)

# ---------------- V5 U_{alpha,n} covariance bookkeeping ----------------
# operators represented as coefficient vectors on the basis (X_0, X_1, X_2, X_3, 1)
for trial in range(6):
    R = O_w(W_PATTERNS[trial % len(W_PATTERNS)]) if trial < 4 else rng.normal(size=(4, 4))
    Cc = rng.normal(size=4)
    ell, alpha, n = 0.7 + rng.random(), rng.normal(), int(rng.integers(-3, 4))
    s = ell * np.array([alpha, -n, 0, 0])

    def Ustar_X_U(k):            # U* X_k U = R_k^l X_l + C_k
        v = np.zeros(5); v[:4] = R[k]; v[4] = Cc[k]; return v

    def V_X_Vstar(l):            # V X_l V* = X_l + s_l
        v = np.zeros(5); v[l] = 1; v[4] = s[l]; return v

    Rinv = np.linalg.inv(R)

    def U_X_Ustar(l):            # U X_l U* = (R^-1)_l^k (X_k - C_k)
        v = np.zeros(5); v[:4] = Rinv[l]; v[4] = -Rinv[l] @ Cc; return v

    def apply(op, vec):          # apply a linear conjugation map to a combination
        out = np.zeros(5); out[4] += vec[4]
        for l in range(4):
            out += vec[l] * op(l)
        return out

    for k in range(4):
        v = Ustar_X_U(k)                     # U* X_k U
        v = apply(V_X_Vstar, v)              # V (.) V*
        v = apply(U_X_Ustar, v)              # U (.) U*
        target = np.zeros(5); target[k] = 1; target[4] = (R @ s)[k]
        check('V5-WXW*=X+Rs', np.allclose(v, target, atol=1e-10), (trial, k))
    # teeth: dropping the C_k terms in one of the two steps breaks it when C != 0
    v = apply(lambda l: np.r_[Rinv[l], 0.0], apply(V_X_Vstar, Ustar_X_U(0)))
    check('V5-teeth-C', not np.allclose(v[4], (R @ s)[0]))
# M s = R s for (alpha, n) = (1, 0), (0, 1) fixes columns 0, 1 of M; columns 2, 3 free
R = O_w((-1, 1, 1, 1)); M = R.copy(); M[:, 2:] += rng.normal(size=(4, 2))
for s in (np.array([1.0, 0, 0, 0]), np.array([0, -1.0, 0, 0])):
    check('V5-columns01', np.allclose(M @ s, R @ s))
check('V5-teeth-columns23-free', not np.allclose(M, R))

# ---------------- V6 U_{alpha,n} on the plane ----------------
r, th, al, nn = sp.symbols('r theta alpha n', real=True, positive=False)
rp = sp.symbols('r', positive=True)
f = sp.Function('f')(rp, th)
Lam = al * sp.log(rp) + nn * th
E = sp.exp(sp.I * Lam)
dil = lambda g: rp * sp.diff(g, rp)            # zeta . grad in polar coordinates
rot = lambda g: sp.diff(g, th)
check('V6-dilation-shift', sp.simplify(sp.exp(-sp.I * Lam) * dil(E * f) - dil(f) - sp.I * al * f) == 0)
check('V6-rotation-shift', sp.simplify(sp.exp(-sp.I * Lam) * rot(E * f) - rot(f) - sp.I * nn * f) == 0)
z1 = rp * sp.cos(th)
check('V6-commutes-zeta', sp.simplify(sp.exp(-sp.I * Lam) * z1 * E * f - z1 * f) == 0)
# teeth: a non-constant phase in the radial direction (alpha ln r -> alpha r) does not give a constant shift
Bad = sp.exp(sp.I * al * rp)
check('V6-teeth', sp.simplify(sp.exp(-sp.I * al * rp) * dil(Bad * f) - dil(f) - sp.I * al * f) != 0)

# ---------------- V7 finite-N commutant ----------------
def herm_basis(n):
    B = []
    for i in range(n):
        E = np.zeros((n, n), complex); E[i, i] = 1; B.append(E)
    for i in range(n):
        for j in range(i + 1, n):
            E = np.zeros((n, n), complex); E[i, j] = E[j, i] = 1; B.append(E / np.sqrt(2))
            E = np.zeros((n, n), complex); E[i, j] = -1j; E[j, i] = 1j; B.append(E / np.sqrt(2))
    return B


for n in sorted({2, NN, NN + 1}):
    B = herm_basis(n); dim = len(B)
    coords = lambda A: np.array([np.trace(b.conj().T @ A).real for b in B])
    rows = []
    for _ in range(4):
        V = unitary(n)
        Ad = np.array([coords(V @ b @ V.conj().T) for b in B]).T   # matrix of Ad V
        # L Ad - Ad L = 0, L as dim x dim real matrix, vectorized row-major
        rows.append(np.kron(np.eye(dim), Ad.T) - np.kron(Ad, np.eye(dim)))
    A = np.vstack(rows)
    sv = np.linalg.svd(A, compute_uv=False)
    null = int((sv < 1e-9).sum())
    check('V7-commutant-dim2', null == 2, (n, null))
    Id = np.eye(dim)
    T1 = np.array([coords(np.trace(b).real * np.eye(n)) for b in B]).T
    for Lm in (Id, T1):
        check('V7-basis-in-commutant', np.allclose(A @ Lm.reshape(-1), 0, atol=1e-9))
    # analogue of kappa: s Tr(a) 1 vanishes on trace-free a
    a = herm(n); a = a - np.trace(a) / n * np.eye(n)
    check('V7-tracefree-killed', abs(np.trace(a)) < 1e-12)
    # teeth: a non-covariant map (transpose-like coordinate swap) is not in the commutant
    P = np.eye(dim)[::-1]
    check('V7-teeth', not np.allclose(A @ P.reshape(-1), 0, atol=1e-6))

# ---------------- V8 naive large-N limit (review-r1 Finding 4) ----------------
r8 = float(rng.uniform(0.5, 2.0)); lam = float(rng.uniform(0.3, 1.5)) * (1 if rng.random() < 0.5 else -1)
j8 = 3
f8 = herm(j8)                       # a fixed finite-rank fluctuation, embedded in C^N
c8 = float(rng.uniform(0.5, 2.0))   # constant-shift coefficient
for sN_name, sN in (('lam/N', lambda n: lam / n), ('lam/N^2', lambda n: lam / n ** 2)):
    mus, Ms = [], []
    for n in (10, 100, 1000, 10000):
        # map on a fixed finite-rank fluctuation: scalar part s_N Tr f -> mu-part
        mus.append(abs(sN(n) * np.trace(f8).real))
        # map on the constant shift c 1_N: r c 1_N + s_N N c 1_N -> effective M c
        Ms.append(r8 * c8 + sN(n) * n * c8)
    check('V8-mu-to-0-' + sN_name, mus[-1] < 1e-3 * (1 + mus[0]) and mus[-1] < mus[0])
    M_lim = Ms[-1] / c8
    if sN_name == 'lam/N':
        check('V8-M-equals-R-plus-lam', abs(M_lim - (r8 + lam)) < 1e-9, (M_lim, r8, lam))
        check('V8-Tr-violated', abs(M_lim - r8) > 0.2)
    else:
        check('V8-o(1/N)-gives-M=R', abs(M_lim - r8) < 1e-3, (M_lim, r8))

print('VERIFY210-R2', 'PASS' if FAIL == 0 else 'FAIL', '%d PASS, %d FAIL   (D=%d N=%d seed=%d)' % (PASS, FAIL, D, NN, SEED))
sys.exit(0 if FAIL == 0 else 1)
