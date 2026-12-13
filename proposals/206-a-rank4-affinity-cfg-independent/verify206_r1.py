# -*- coding: utf-8 -*-
"""Verification for proposal 206 r1 (affine gauge-covariant T reduces to class P).

Checks (each with teeth that re-run the same test on wrong data):
 V1 commutant: real-linear maps on Herm(n) commuting with Ad V for all unitaries
    (and an antiunitary) form span{id, A -> Tr(A) 1}; the stabilizer of a rank-one
    projection forces F = r P_u + d (1 - P_u).  Teeth: diagonal unitaries only.
 V2 quartic extraction: the 21 functionals Tr(C_p C_q) (C_p = [b_l, b_m]) have
    exactly one linear relation, the Jacobi/Pluecker pattern; it violates Bianchi.
    Teeth: n = 2 has extra relations (witnesses need three dimensions).
 V3 Lambda^2 G = Lambda^2 eta  =>  G = +-eta (Groebner, symbolic).  Teeth: G = c eta.
 V4 Sylvester: R^T eta R = -eta has no real solution for the signatures used.
 V5 Q(R (x) Ad U b) = Q(b) for R in O(w), U unitary/antiunitary; fails off O(w).
Usage: python -B verify206_r1.py [n_list] [seed_list]
"""
import itertools
import sys
import numpy as np
import sympy as sp

NS = [int(x) for x in sys.argv[1].split(',')] if len(sys.argv) > 1 else [3, 4, 5]
SEEDS = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else [1, 2]
FAIL = []


def check(cond, tag):
    print(('PASS ' if cond else 'FAIL ') + tag)
    if not cond:
        FAIL.append(tag)


def herm_basis(n):
    B = []
    for i in range(n):
        E = np.zeros((n, n), complex); E[i, i] = 1; B.append(E)
    for i, j in itertools.combinations(range(n), 2):
        E = np.zeros((n, n), complex); E[i, j] = E[j, i] = 1; B.append(E)
        E = np.zeros((n, n), complex); E[i, j] = -1j; E[j, i] = 1j; B.append(E)
    return B


def vec(A, B):
    """real coordinates of Hermitian A in the orthogonal basis B"""
    return np.array([np.real(np.trace(E.conj().T @ A)) / np.real(np.trace(E.conj().T @ E)) for E in B])


def rand_unitary(n, rng):
    Z = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    Q, R = np.linalg.qr(Z)
    return Q * (np.diag(R) / abs(np.diag(R)))


def ad_matrix(f, B):
    return np.array([vec(f(E), B) for E in B]).T


def commutant_dim(mats):
    m = mats[0].shape[0]
    I = np.eye(m)
    big = np.vstack([np.kron(M.T, I) - np.kron(I, M) for M in mats])
    s = np.linalg.svd(big, compute_uv=False)
    return int(np.sum(s < 1e-8 * max(1.0, s[0])))


print('== V1 commutant of the conjugation action')
for n in NS:
    for seed in SEEDS:
        rng = np.random.default_rng(seed)
        B = herm_basis(n)
        Us = [rand_unitary(n, rng) for _ in range(4)]
        mats = [ad_matrix(lambda A, U=U: U @ A @ U.conj().T, B) for U in Us]
        mats.append(ad_matrix(lambda A: A.conj(), B))  # antiunitary: complex conjugation
        d = commutant_dim(mats)
        check(d == 2, 'V1 n=%d seed=%d commutant dim %d == 2 (id, Tr(.)1)' % (n, seed, d))
        # the two known solutions really commute
        ids = [np.eye(n * n), np.array([vec(np.trace(E).real * np.eye(n), B) for E in B]).T]
        ok = all(np.allclose(P @ M, M @ P) for P in ids for M in mats)
        check(ok, 'V1 n=%d seed=%d id and A->Tr(A)1 commute with every Ad V' % (n, seed))
        # teeth: diagonal unitaries only -> strictly larger commutant
        Ds = [np.diag(np.exp(1j * rng.normal(size=n))) for _ in range(4)]
        dd = commutant_dim([ad_matrix(lambda A, U=U: U @ A @ U.conj().T, B) for U in Ds])
        check(dd > 2, 'V1-TEETH n=%d seed=%d diagonal-only commutant dim %d > 2' % (n, seed, dd))
        # stabilizer of u = e_0: operators commuting with all V fixing span(u)
        Vs = []
        for _ in range(4):
            V = np.zeros((n, n), complex)
            V[0, 0] = np.exp(1j * rng.normal())
            V[1:, 1:] = rand_unitary(n - 1, rng)
            Vs.append(V)
        cons = np.vstack([np.kron(np.eye(n), V) - np.kron(V.T, np.eye(n)) for V in Vs])
        k = int(np.sum(np.linalg.svd(cons, compute_uv=False) < 1e-8))
        check(k == 2, 'V1 n=%d seed=%d stabilizer commutant {r P_u + d(1-P_u)} dim %d == 2' % (n, seed, k))
        Vd = np.diag(np.exp(1j * rng.normal(size=n)))  # one diagonal element fixing u
        consT = np.kron(np.eye(n), Vd) - np.kron(Vd.T, np.eye(n))
        kT = int(np.sum(np.linalg.svd(consT, compute_uv=False) < 1e-8))
        check(kT > 2, 'V1-TEETH n=%d seed=%d one diagonal stabilizer element leaves dim %d > 2' % (n, seed, kT))

print('== V2 quartic-term coefficient extraction')
PAIRS = list(itertools.combinations(range(4), 2))           # 6 pairs p = (l, m), l < m
PQ = [(a, b) for a in range(6) for b in range(a, 6)]        # 21 unordered pairs (p <= q)
EPS = {(PAIRS.index((0, 1)), PAIRS.index((2, 3))): 1,       # Jacobi / Pluecker pattern
       (PAIRS.index((0, 2)), PAIRS.index((1, 3))): -1,
       (PAIRS.index((0, 3)), PAIRS.index((1, 2))): 1}


def rand_herm(n, rng):
    Z = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    return (Z + Z.conj().T) / 2


def functionals(bs):
    C = [bs[l] @ bs[m] - bs[m] @ bs[l] for (l, m) in PAIRS]
    return np.array([np.real(np.trace(C[a] @ C[b])) * (1 if a == b else 2) for (a, b) in PQ])


def sample_rank(n, rng, K=80):
    S = np.array([functionals([rand_herm(n, rng) for _ in range(4)]) for _ in range(K)])
    s = np.linalg.svd(S, compute_uv=False)
    r = int(np.sum(s > 1e-9 * s[0]))
    return r, np.linalg.svd(S)[2][-1]


for n in NS:
    for seed in SEEDS:
        rng = np.random.default_rng(100 + seed)
        r, nv = sample_rank(n, rng)
        check(r == 20, 'V2 n=%d seed=%d rank of the 21 functionals = %d == 20' % (n, seed, r))
        pat = np.zeros(21)
        for (a, b), s in EPS.items():
            pat[PQ.index((a, b))] = s
        cos = abs(nv @ pat) / np.linalg.norm(pat)
        check(cos > 1 - 1e-8, 'V2 n=%d seed=%d the single relation is the Jacobi pattern (|cos| = %.12f)' % (n, seed, cos))
for n in NS:
    rng = np.random.default_rng(200 + n)
    Sd = np.array([functionals([np.diag(rng.normal(size=n)).astype(complex) for _ in range(4)]) for _ in range(40)])
    rd = int(np.sum(np.linalg.svd(Sd, compute_uv=False) > 1e-9))
    check(rd < 20, 'V2-TEETH n=%d commuting (diagonal) samples give rank %d < 20' % (n, rd))
    r, nv = sample_rank(n, rng)
    wrong = np.zeros(21)
    for (a, b), s_ in EPS.items():
        wrong[PQ.index((a, b))] = 1          # Jacobi pattern with the middle sign flipped
    cw = abs(nv @ wrong) / np.linalg.norm(wrong)
    check(cw < 0.9, 'V2-TEETH n=%d sign-flipped pattern is not the relation (|cos| = %.4f)' % (n, cw))

def KN(G):
    """Kulkarni-Nomizu form on bivectors: (Lambda^2 G)_{(ab),(cd)} = G_ac G_bd - G_ad G_bc"""
    return lambda a, b, c, d: G[a, c] * G[b, d] - G[a, d] * G[b, c]


def bianchi_eps(F):
    # cyclic sum F_{0123} + F_{0231} + F_{0312}; the Jacobi pattern gives 1 + 1 + 1 = 3
    return F(0, 1, 2, 3) + F(0, 2, 3, 1) + F(0, 3, 1, 2)


eps_tensor = lambda a, b, c, d: float(np.linalg.det(np.eye(4)[[a, b, c, d]]))
check(abs(bianchi_eps(eps_tensor) - 3) < 1e-12, 'V2 the Jacobi pattern violates Bianchi (cyclic sum 3)')
for seed in SEEDS:
    rng = np.random.default_rng(300 + seed)
    Gr = rng.normal(size=(4, 4)); Gr = Gr + Gr.T
    check(abs(bianchi_eps(KN(Gr))) < 1e-12, 'V2 seed=%d Lambda^2 G of a random symmetric G satisfies Bianchi' % seed)
    Ga = rng.normal(size=(4, 4))  # teeth: non-symmetric G breaks it generically
    check(abs(bianchi_eps(KN(Ga))) > 1e-6, 'V2-TEETH seed=%d non-symmetric G violates Bianchi' % seed)

print('== V3 Lambda^2 G = Lambda^2 eta forces G = +-eta (symbolic)')
gs = sp.symbols('g00 g01 g02 g03 g11 g12 g13 g22 g23 g33')
Gs = sp.Matrix(4, 4, lambda i, j: gs[[0, 1, 2, 3, 1, 4, 5, 6, 2, 5, 7, 8, 3, 6, 8, 9][4 * i + j]])


def lam2_eqs(G, eta):
    F, E = KN(G), KN(eta)
    return [sp.expand(F(*p, *q) - E(*p, *q)) for (a, b) in PQ for p, q in [(PAIRS[a], PAIRS[b])]]


for w in [(1, 1, -1, 1), (1, 1, 1, 1), (-1, -1, 1, -1)]:
    eta = sp.diag(*w)
    sols = sp.solve(lam2_eqs(Gs, eta), gs, dict=True)
    mats = [Gs.subs(s_) for s_ in sols]
    ok = len(mats) == 2 and any(M == eta for M in mats) and any(M == -eta for M in mats)
    check(ok, 'V3 w=%s: solutions of Lambda^2 G = Lambda^2 eta are exactly G = +eta, -eta (%d found)' % (w, len(mats)))
    # teeth: the same solver on Lambda^2 G = 4 Lambda^2 eta returns G = +-2 eta, not +-eta
    eq4 = [sp.expand(KN(Gs)(*PAIRS[a], *PAIRS[b]) - 4 * KN(eta)(*PAIRS[a], *PAIRS[b])) for (a, b) in PQ]
    sols4 = sp.solve(eq4, gs, dict=True)
    m4 = [Gs.subs(s_) for s_ in sols4]
    check(all(M != eta and M != -eta for M in m4) and any(M == 2 * eta for M in m4),
          'V3-TEETH w=%s: Lambda^2 G = 4 Lambda^2 eta gives G = +-2 eta (the solver sees the scale)' % (w,))

print('== V4 Sylvester: R^T eta R = -eta has no real solution')
for w in [(1, 1, -1, 1), (1, 1, 1, 1)]:
    pos, neg = sum(1 for x in w if x > 0), sum(1 for x in w if x < 0)
    check((pos, neg) != (neg, pos), 'V4 w=%s inertia (%d,%d) differs from that of -eta (%d,%d)' % (w, pos, neg, neg, pos))
wsplit = (1, 1, -1, -1)
check(sum(1 for x in wsplit if x > 0) == sum(1 for x in wsplit if x < 0),
      'V4-TEETH split signature (2,2) would admit R^T eta R = -eta (label swap), so the step needs w not split')
Rsw = np.array([[0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, 1, 0, 0]], float)
check(np.allclose(Rsw.T @ np.diag(wsplit) @ Rsw, -np.diag(wsplit)), 'V4-TEETH explicit anti-isometry for (2,2)')

print('== V5 quartic term under b -> R (x) Ad U b')


def Q(bs, w):
    return sum(w[m] * w[v] * np.real(np.trace(np.linalg.matrix_power(bs[m] @ bs[v] - bs[v] @ bs[m], 2)))
               for m in range(4) for v in range(4))


def apply_RU(R, bs, U, anti=False):
    cs = [U @ (b.conj() if anti else b) @ U.conj().T for b in bs]
    return [sum(R[k, l] * cs[l] for l in range(4)) for k in range(4)]


def lorentz(w, rng):
    """random element of O(w): exp of a w-antisymmetric generator, times a label reflection"""
    eta = np.diag(w).astype(float)
    A = rng.normal(size=(4, 4)); A = A - A.T
    Xg = np.linalg.inv(eta) @ A           # eta Xg antisymmetric -> Xg in so(w)
    from scipy.linalg import expm
    return expm(0.7 * Xg) @ np.diag([1, -1, 1, 1])


for n in NS:
    for seed in SEEDS:
        rng = np.random.default_rng(400 + seed + 10 * n)
        bs = [rand_herm(n, rng) for _ in range(4)]
        U = rand_unitary(n, rng)
        for w in [(1, 1, -1, 1), (1, 1, 1, 1)]:
            R = lorentz(w, rng)
            check(np.allclose(R.T @ np.diag(w) @ R, np.diag(w)), 'V5 n=%d seed=%d w=%s R in O(w)' % (n, seed, w))
            for anti in (False, True):
                d = Q(apply_RU(R, bs, U, anti), w) - Q(bs, w)
                check(abs(d) < 1e-8 * max(1, abs(Q(bs, w))),
                      'V5 n=%d seed=%d w=%s anti=%s Q invariant (diff %.2e)' % (n, seed, w, anti, d))
            # identity Q(R b) = 2 sum_pq (Lambda^2 G)_pq Tr(C_p C_q), G = R^T eta R, for a generic R
            Rg = rng.normal(size=(4, 4))
            G = Rg.T @ np.diag(w) @ Rg
            lhs = Q(apply_RU(Rg, bs, np.eye(n)), w)
            C = [bs[l] @ bs[m] - bs[m] @ bs[l] for (l, m) in PAIRS]
            rhs = 2 * sum(KN(G)(*PAIRS[a], *PAIRS[b]) * np.real(np.trace(C[a] @ C[b]))
                          for a in range(6) for b in range(6))
            check(abs(lhs - rhs) < 1e-8 * max(1, abs(lhs)), 'V5 n=%d seed=%d w=%s Q(Rb) = 2 sum Lambda^2G Tr(CC)' % (n, seed, w))
            # teeth: R off O(w) (a rescaling, and an isometry of the wrong signature) breaks Q
            for Rbad, tag in [(np.diag([1.2, 1, 1, 1]), 'rescaled'), (lorentz((1, 1, 1, 1) if w[2] < 0 else (1, 1, -1, 1), rng), 'wrong-signature')]:
                d = Q(apply_RU(Rbad, bs, U), w) - Q(bs, w)
                check(abs(d) > 1e-6, 'V5-TEETH n=%d seed=%d w=%s %s R breaks Q (diff %.3e)' % (n, seed, w, tag, d))

print('SUMMARY: %d failures' % len(FAIL))
print('VERIFY206-R1', 'PASS' if not FAIL else 'FAIL')
sys.exit(1 if FAIL else 0)
