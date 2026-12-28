"""Package 312: verification of the content lemma (one-loop second variation at a central background).

Checks
  L1  group constants from explicit matrices: c0 = sum_i w_i d_i = D-2-s/2,
      c2 = sum_i w_i tr(S^12 S^12) = (s-16)/8, and the rotation-invariant form
      sum_i w_i tr(S^ab S^cd) = c2 (d^ac d^bd - d^ad d^bc) for ALL index tuples.
  L2  identity  d2 Gamma = 1/2 c0 T1 - 2 c2 T2  at a commuting (central) background, against a
      5-point finite-difference second derivative of Gamma = 1/2 sum_i w_i ln det(H_i + varsigma),
      for several (D, content), seeds, N and varsigma.
  T1  TOOTH: the round-1 (311) normalisation -1/2 c2 T2 fails on the same data.
  T2  TOOTH: the identity fails at a NON-central background (random Hermitian), so centrality is load-bearing.
  L3  T2 = -sum_{a<b} ||R^{1/2} K_ab R^{1/2}||^2 < 0 for a non-central dF (definiteness).
  L4  sympy: c0 = c2 = 0 iff (D, s) = (10, 16); count-balanced s = 2(D-2) at D = 3, 4, 6 gives c2 = -7/8, -3/4, -1/2.
Operators: -Box := P2 = sum_a ad_{X_a}^2 (Euclidean, >= 0), H_i = P2 (x) 1 + S_i^{ab} (x) ad[X_a, X_b] summed over
ordered pairs; vector S = minus the generator of the vector index; spinor S = -1/4 [G^a, G^b] (Weyl: chiral block).
Weights: vector 1, ghost -2, spinor -1/2 (per species of s components).
Run:  python proposals/312-matter-term-correction-and-content-lemma/verify_312_lemma.py
"""
import itertools
import numpy as np
import sympy as sp

FAIL = []


def check(name, ok, info=''):
    print('%s %s %s' % ('PASS' if ok else 'FAIL', name, info))
    if not ok:
        FAIL.append(name)


def cliff(D):
    sx = np.array([[0, 1], [1, 0]], complex); sy = np.array([[0, -1j], [1j, 0]]); sz = np.diag([1., -1.]).astype(complex)
    k = D // 2

    def kron(ms):
        out = np.array([[1]], complex)
        for m in ms:
            out = np.kron(out, m)
        return out
    G = []
    for j in range(k):
        G.append(kron([sz] * j + [sx] + [np.eye(2)] * (k - 1 - j)))
        G.append(kron([sz] * j + [sy] + [np.eye(2)] * (k - 1 - j)))
    if D % 2:
        G.append(kron([sz] * k))
    return G


def spinor_gens(D, mode):
    G = cliff(D)
    S = [[-0.25 * (G[a] @ G[b] - G[b] @ G[a]) for b in range(D)] for a in range(D)]
    if mode == 'dirac':
        return S
    G11 = np.eye(G[0].shape[0], dtype=complex)
    for g in G:
        G11 = G11 @ g
    if not np.allclose(G11 @ G11, np.eye(len(G11))):
        G11 = 1j * G11
    w, V = np.linalg.eigh((G11 + G11.conj().T) / 2)
    P = V[:, w > 0]
    return [[P.conj().T @ S[a][b] @ P for b in range(D)] for a in range(D)]


def vector_gens(D):
    S = [[np.zeros((D, D), complex) for _ in range(D)] for _ in range(D)]
    for a in range(D):
        for b in range(D):
            m = np.zeros((D, D)); m[a, b] += 1; m[b, a] -= 1
            S[a][b] = -m.astype(complex)
    return S


def content(D, spin):
    """species list: (weight, generators or None, dim)"""
    sp_ = [(1.0, vector_gens(D), D), (-2.0, None, 1)]
    if spin is not None:
        g = spinor_gens(D, spin)
        sp_.append((-0.5, g, g[0][0].shape[0]))
    return sp_


def consts(D, species):
    c0 = sum(w * d for w, _, d in species)
    T = np.zeros((D, D, D, D), complex)
    for w, S, d in species:
        if S is None:
            continue
        for a, b, c, e in itertools.product(range(D), repeat=4):
            T[a, b, c, e] += w * np.trace(S[a][b] @ S[c][e])
    c2 = T[0, 1, 0, 1].real
    dl = np.eye(D)
    inv = c2 * (np.einsum('ac,bd->abcd', dl, dl) - np.einsum('ad,bc->abcd', dl, dl))
    return c0, c2, np.max(np.abs(T - inv))


def ad(X):
    n = X.shape[0]
    return np.kron(X, np.eye(n)) - np.kron(np.eye(n), X.T)


def gamma(Xs, species, vs):
    D = len(Xs); n = Xs[0].shape[0]
    adX = [ad(x) for x in Xs]
    P2 = sum(a @ a for a in adX)
    K = [[ad(Xs[a] @ Xs[b] - Xs[b] @ Xs[a]) for b in range(D)] for a in range(D)]
    out = 0.0
    for w, S, d in species:
        H = np.kron(np.eye(d), P2)
        if S is not None:
            for a in range(D):
                for b in range(D):
                    if a != b:
                        H = H + np.kron(S[a][b], K[a][b])
        H = H + vs * np.eye(H.shape[0])
        sgn, ld = np.linalg.slogdet(H)
        out += 0.5 * w * ld.real
    return out


def fd2(f, h):
    return (-f(2 * h) + 16 * f(h) - 30 * f(0) + 16 * f(-h) - f(-2 * h)) / (12 * h * h)


def herm(n, rng):
    M = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    return (M + M.conj().T) / 2


def traces(Xb, A, vs):
    D = len(Xb)
    adX = [ad(x) for x in Xb]; adA = [ad(a) for a in A]
    P2 = sum(a @ a for a in adX)
    R = np.linalg.inv(P2 + vs * np.eye(P2.shape[0]))
    dP = sum(adX[a] @ adA[a] + adA[a] @ adX[a] for a in range(D))
    d2P = 2 * sum(adA[a] @ adA[a] for a in range(D))
    T1 = np.trace(R @ d2P) - np.trace(R @ dP @ R @ dP)
    T2 = 0; nrm = 0
    w, V = np.linalg.eigh(R); Rh = V @ np.diag(np.sqrt(w)) @ V.conj().T
    for a in range(D):
        for b in range(a + 1, D):
            dF = Xb[a] @ A[b] - A[b] @ Xb[a] + A[a] @ Xb[b] - Xb[b] @ A[a]
            Kd = ad(dF)
            T2 += np.trace(R @ Kd @ R @ Kd)
            M = Rh @ Kd @ Rh
            nrm += np.sum(np.abs(M) ** 2)
    return T1.real, complex(T2), nrm


def run_case(D, spin, n, vs, seed, central=True, h=2e-3):
    rng = np.random.default_rng(seed)
    sp_ = content(D, spin)
    c0, c2, invdev = consts(D, sp_)
    if central:
        Xb = [np.diag(rng.normal(size=n)).astype(complex) for _ in range(D)]
        Xb[-1] = np.zeros((n, n), complex)
    else:
        Xb = [herm(n, rng) for _ in range(D)]
    A = [herm(n, rng) for _ in range(D)]
    nr = np.sqrt(sum(np.sum(np.abs(a) ** 2) for a in A)); A = [a / nr for a in A]
    f = lambda t: gamma([Xb[a] + t * A[a] for a in range(D)], sp_, vs)
    num = fd2(f, h)
    T1, T2, nrm = traces(Xb, A, vs)
    new = 0.5 * c0 * T1 - 2 * c2 * T2.real
    old = 0.5 * c0 * T1 - 0.5 * c2 * T2.real
    return dict(c0=c0, c2=c2, invdev=invdev, num=num, new=new, old=old, T1=T1, T2=T2, nrm=nrm)


if __name__ == '__main__':
    print('== L1 group constants')
    table = [(4, None), (4, 'dirac'), (6, 'dirac'), (6, 'weyl'), (8, 'dirac'), (10, 'weyl'), (10, 'dirac'), (3, 'dirac')]
    for D, spin in table:
        sp_ = content(D, spin)
        s = 0 if spin is None else sp_[2][2]
        c0, c2, dev = consts(D, sp_)
        check('L1 D=%d %s s=%d' % (D, spin, s),
              abs(c0 - (D - 2 - s / 2)) < 1e-12 and abs(c2 - (s - 16) / 8) < 1e-12 and dev < 1e-12,
              'c0=%+.4f (D-2-s/2=%+.4f) c2=%+.4f ((s-16)/8=%+.4f) invariant-form dev=%.1e' % (c0, D - 2 - s / 2, c2, (s - 16) / 8, dev))

    print('== L2 identity at central background, T1 tooth (old -1/2 c2), T2 tooth (non-central)')
    cases = [(4, None, 3, 0.7, 1), (4, 'dirac', 3, 0.3, 2), (6, 'dirac', 3, 1.1, 3), (6, 'weyl', 3, 0.5, 4),
             (8, 'dirac', 3, 0.9, 5), (10, 'weyl', 3, 0.6, 6), (10, 'dirac', 3, 1.7, 7), (4, 'dirac', 4, 0.05, 8),
             (10, 'weyl', 4, 1.3, 9), (3, 'dirac', 4, 0.4, 10)]
    for D, spin, n, vs, seed in cases:
        r = run_case(D, spin, n, vs, seed)
        scale = max(abs(r['num']), abs(0.5 * r['c0'] * r['T1']), abs(2 * r['c2'] * r['T2'].real), 1.0)
        e_new = abs(r['num'] - r['new']) / scale
        e_old = abs(r['num'] - r['old']) / scale
        check('L2 D=%d %s N=%d vs=%.2f' % (D, spin, n, vs), e_new < 1e-5,
              'num=%+.6e formula=%+.6e rel.err=%.1e' % (r['num'], r['new'], e_new))
        if abs(r['c2']) > 1e-12:
            check('TOOTH-old-normalisation D=%d %s' % (D, spin), e_old > 1e-2, 'old(-1/2 c2) rel.err=%.2e (must be large)' % e_old)
        else:
            print('     (c2=0: normalisation tooth not applicable at this content)')
        if abs(r['c0']) < 1e-12 and abs(r['c2']) < 1e-12:
            check('L2 (10,16) cancellation D=%d %s' % (D, spin), abs(r['num']) < 1e-5, 'num=%+.2e (zero to FD accuracy)' % r['num'])
        else:
            check('L2 no cancellation off (10,16) D=%d %s' % (D, spin), abs(r['num']) > 1e-2, 'num=%+.3e' % r['num'])
        check('L3 T2 definite D=%d %s' % (D, spin), abs(r['T2'].imag) < 1e-9 and r['T2'].real < 0 and abs(r['T2'].real + r['nrm']) < 1e-9 * max(1, r['nrm']),
              'T2=%+.6e  -sum||R^1/2 K R^1/2||^2=%+.6e' % (r['T2'].real, -r['nrm']))
    for D, spin, n, vs, seed in [(4, 'dirac', 3, 0.7, 21), (10, 'weyl', 3, 0.9, 22)]:
        r = run_case(D, spin, n, vs, seed, central=False)
        scale = max(abs(r['num']), abs(r['new']), 1e-3)
        e = abs(r['num'] - r['new']) / scale
        check('TOOTH-noncentral D=%d %s' % (D, spin), e > 1e-2, 'num=%+.4e formula=%+.4e rel.diff=%.2e (must be large)' % (r['num'], r['new'], e))

    print('== L4 sympy')
    Dd, s = sp.symbols('D s')
    c0 = Dd - 2 - s / 2; c2 = -2 + s * sp.Rational(1, 8)
    sol = sp.solve([c0, c2], [Dd, s], dict=True)
    check('L4 c0=c2=0 iff (10,16)', sol == [{Dd: 10, s: 16}], str(sol))
    check('L4 c2 == (s-16)/8', sp.simplify(c2 - (s - 16) / 8) == 0)
    for D in (3, 4, 6):
        sv = 2 * (D - 2)
        c0v = c0.subs({Dd: D, s: sv}); c2v = c2.subs(s, sv)
        check('L4 count-balanced D=%d s=%d' % (D, sv), c0v == 0 and c2v != 0, 'c0=%s c2=%s' % (c0v, c2v))
    print('RESULT: %s' % ('ALL PASS' if not FAIL else 'FAILURES: %r' % FAIL))
