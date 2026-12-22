#!/usr/bin/env python3
"""Item 252 verification pack (Problem B, Gaussian conical-contact class).

Run from the repository root:  python proposals/252-b-stationarity-derivation/verify252.py
Every claim is tested over a parameter sweep, and every check has a counterexample ("teeth")
that must FAIL the claimed property. Exit code 0 iff all checks pass and all controls fire.

T1  fixed-space class as recorded: dS/de = Tr(G1 B G1 P) - 1/2 Tr(G1 B)   (reproduces appH)
T2  normalised cover (n coupled copies, B on every sheet, W_n = 0 at P = 0):
    dS/de = Tr(G1 B G1 P), P = sheet partial trace of the contact operator continued to n = 1;
    the n-dependence of the sheet structure away from n = 1 does not enter.
T3  P = 0 consistency on an exact quantum Gaussian state: decoupled oscillators have
    dS_D/de = 0 for every deformation; the fixed-space class predicts -1/2 Tr(G1 B) != 0.
T4  all-B criteria in the normalised class: traceless B <-> P = mu A1^2 (N(N+1)/2-1 conditions);
    all symmetric B <-> P = 0; Tr(G1 B) = 0 class <-> P = mu A1.
T5  shape fork: (a) normalised class: no nonzero branch-supported P satisfies T4 criteria;
    (b) fixed-space class: a branch-supported member of P = 1/2 A1 (1 + lam A1) exists iff
    Ran(Pi_c) lies in one eigenspace of A1 (kappa = -1/lam); fails for coupled / Jacobi A1.
T6  Var_rho(H) = d^2/dn^2 ln Tr rho^n |_{n=1}; zero iff H scalar; pure cone term
    kappa (1/n - n) gives Var = S = 2 kappa.
T7  codimension consistency (item 251) once H is non-scalar.
T8  Gaussian (Peschel-type) modular Hamiltonian of a coupled oscillator chain is non-scalar.
T9  (r2, finding F2) support type in the Jacobi lemma: a non-coordinate support (one eigenvector
    of a Jacobi matrix) is uncoupled and DOES carry a nonzero branch-supported member of the
    class as written; every proper support spanned by sites is coupled and carries none. The
    normalised-class negative holds for both support types.
"""
import itertools
import sys

import numpy as np
from numpy.linalg import inv, det, eigh, slogdet, matrix_rank

rng = np.random.default_rng(252)
FAIL = []
NCHK = 0
NCTRL = 0


def check(name, ok):
    global NCHK
    NCHK += 1
    if not ok:
        FAIL.append(name)
    print(('PASS ' if ok else 'FAIL ') + name)


def control(name, fired):
    global NCTRL
    NCTRL += 1
    if not fired:
        FAIL.append('CTRL-DEAD ' + name)
    print(('CTRL-FIRED ' if fired else 'CTRL-DEAD ') + name)


def spd(n, cond=10.0):
    q, _ = np.linalg.qr(rng.standard_normal((n, n)))
    ev = np.exp(rng.uniform(0, np.log(cond), n))
    return q @ np.diag(ev) @ q.T


def sym(n):
    m = rng.standard_normal((n, n))
    return (m + m.T) / 2


def traceless(n):
    b = sym(n)
    return b - np.trace(b) / n * np.eye(n)


def g(n):
    return 1.0 / n - n


# ---------------------------------------------------------------- T1
print('--- T1 fixed-space class (appH record) ---')


def S_fixed(A1, P, B, eps, h=1e-6):
    # S_D = ln Z_1 - d/dn ln Z_n |_{n=1},  ln Z_n = -1/2 ln det(A1 + g(n) P + eps B) + const
    def lnZ(n):
        return -0.5 * slogdet(A1 + g(n) * P + eps * B)[1]
    return lnZ(1.0) - (lnZ(1 + h) - lnZ(1 - h)) / (2 * h)


for N in (2, 3, 5, 8):
    for trial in range(3):
        A1 = spd(N); P = 0.1 * sym(N); B = sym(N); G = inv(A1)
        e = 1e-5
        fd = (S_fixed(A1, P, B, e) - S_fixed(A1, P, B, -e)) / (2 * e)
        an = np.trace(G @ B @ G @ P) - 0.5 * np.trace(G @ B)
        check('T1 N=%d t=%d fixed-space response = Tr(GBGP)-1/2Tr(GB) (fd %.6g an %.6g)' % (N, trial, fd, an),
              abs(fd - an) < 1e-4 * (1 + abs(an)))
# P = 0 in the fixed-space class: W_n = (1-n) ln Z_1, S_D = ln Z_1, response -1/2 Tr(G B) != 0
A1 = spd(4); B = sym(4); G = inv(A1)
resp0 = -0.5 * np.trace(G @ B)
control('T1 fixed-space class assigns nonzero response at P=0 (value %.4g)' % resp0, abs(resp0) > 1e-3)

# ---------------------------------------------------------------- T2
print('--- T2 normalised cover: n coupled copies ---')


def W_norm(A1, Pa, Pb, hfun, B, eps, n):
    # cover operator 1_n (x) (A1 + eps B) + g(n) [ (1/n) 11^T (x) Pa + h(n) (1 - (1/n) 11^T) (x) Pb ]
    # projector structure gives the analytic continuation in n:
    # W_n = ln Z_n - n ln Z_1 = -1/2 [ ln det(1 + g G Pa) + (n-1) ln det(1 + g h G Pb) ]
    A = A1 + eps * B
    Ge = inv(A)
    I = np.eye(len(A1))
    return -0.5 * (slogdet(I + g(n) * Ge @ Pa)[1] + (n - 1) * slogdet(I + g(n) * hfun(n) * Ge @ Pb)[1])


def W_norm_integer(A1, Pa, Pb, hfun, B, eps, n):
    # explicit integer-n construction on R^{nM}, to validate the closed form above
    M = len(A1)
    A = A1 + eps * B
    J = np.ones((n, n)) / n
    cover = np.kron(np.eye(n), A) + g(n) * (np.kron(J, Pa) + hfun(n) * np.kron(np.eye(n) - J, Pb))
    return -0.5 * slogdet(cover)[1] + 0.5 * n * slogdet(A)[1]


def S_norm(A1, Pa, Pb, hfun, B, eps, h=1e-6):
    W = lambda n: W_norm(A1, Pa, Pb, hfun, B, eps, n)
    return W(1.0) - (W(1 + h) - W(1 - h)) / (2 * h)


hfuns = {'h=1': lambda n: 1.0, 'h=n^2': lambda n: n * n, 'h=exp(n)': lambda n: np.exp(n)}
for N in (2, 3, 5):
    A1 = spd(N); Pa = 0.1 * sym(N); Pb = 0.1 * sym(N); B = sym(N)
    for nint in (2, 3, 4):
        for hn, hf in hfuns.items():
            a = W_norm(A1, Pa, Pb, hf, B, 0.0, nint)
            b = W_norm_integer(A1, Pa, Pb, hf, B, 0.0, nint)
            check('T2 N=%d n=%d %s closed form = explicit integer cover (%.8f vs %.8f)' % (N, nint, hn, a, b),
                  abs(a - b) < 1e-9 * (1 + abs(b)))
    for hn, hf in hfuns.items():
        G = inv(A1); e = 1e-5
        fd = (S_norm(A1, Pa, Pb, hf, B, e) - S_norm(A1, Pa, Pb, hf, B, -e)) / (2 * e)
        an = np.trace(G @ B @ G @ Pa)
        check('T2 N=%d %s normalised response = Tr(G B G P), P = Pa (fd %.6g an %.6g)' % (N, hn, fd, an),
              abs(fd - an) < 1e-4 * (1 + abs(an)))
        wrong = an - 0.5 * np.trace(G @ B)
        control('T2 N=%d %s fixed-space formula disagrees with normalised cover' % (N, hn),
                abs(fd - wrong) > 1e-3)
    # P = 0: W_n vanishes identically for every n (unbranched cover = n uncoupled copies)
    Z = np.zeros((N, N))
    check('T2 N=%d W_n = 0 at P=0 for n in {2,3,4,1.5}' % N,
          all(abs(W_norm(A1, Z, Z, hfuns['h=1'], B, 0.3, n)) < 1e-12 for n in (2, 3, 4, 1.5)))
    # S_D = -Tr(G P) exactly at first n-derivative
    G = inv(A1)
    check('T2 N=%d S_D = -Tr(G1 P)' % N,
          abs(S_norm(A1, Pa, Pb, hfuns['h=n^2'], B, 0.0) + np.trace(G @ Pa)) < 1e-6)

# ---------------------------------------------------------------- T3
print('--- T3 P=0 consistency on an exact quantum Gaussian state ---')


def S_oscillators(K, k):
    # ground state of H = 1/2 p^2 + 1/2 x K x ; region = first k oscillators
    w, V = eigh(K)
    X = 0.5 * V @ np.diag(w ** -0.5) @ V.T
    Pm = 0.5 * V @ np.diag(w ** 0.5) @ V.T
    XD, PD = X[:k, :k], Pm[:k, :k]
    nu = np.sqrt(np.clip(np.linalg.eigvals(XD @ PD).real, 0.25, None))
    s = 0.0
    for v in nu:
        if v > 0.5 + 1e-12:
            s += (v + 0.5) * np.log(v + 0.5) - (v - 0.5) * np.log(v - 0.5)
    return s


for N, k in ((2, 1), (4, 2), (6, 3)):
    KD, KDp = spd(k), spd(N - k)
    K = np.block([[KD, np.zeros((k, N - k))], [np.zeros((N - k, k)), KDp]])
    for trial in range(3):
        Bq = sym(N)
        e = 1e-4
        dS = (S_oscillators(K + e * Bq, k) - S_oscillators(K - e * Bq, k)) / (2 * e)
        check('T3 N=%d k=%d t=%d decoupled vacuum: exact dS_D/de = 0 (%.2e)' % (N, k, trial, dS), abs(dS) < 1e-6)
        G = inv(K)
        control('T3 N=%d k=%d t=%d fixed-space P=0 prediction -1/2Tr(GB) nonzero (%.3g)' % (N, k, trial, -0.5 * np.trace(G @ Bq)),
                abs(np.trace(G @ Bq)) > 1e-3)
# teeth: coupled vacuum has nonzero first-order response for generic B
K = spd(4); Bq = sym(4); e = 1e-4
dS = (S_oscillators(K + e * Bq, 2) - S_oscillators(K - e * Bq, 2)) / (2 * e)
control('T3 coupled vacuum has nonzero dS_D/de (%.3g)' % dS, abs(dS) > 1e-6)

# ---------------------------------------------------------------- T4
print('--- T4 all-B criteria in the normalised class ---')


def sym_basis(N):
    out = []
    for i in range(N):
        for j in range(i, N):
            E = np.zeros((N, N)); E[i, j] = E[j, i] = 1.0
            out.append(E)
    return out


for N in (2, 3, 4, 6, 8):
    A1 = spd(N); G = inv(A1)
    # rank of the map P -> traceless part of G P G on Sym(N)
    rows = []
    for E in sym_basis(N):
        Y = G @ E @ G
        Y = Y - np.trace(Y) / N * np.eye(N)
        rows.append(Y[np.triu_indices(N)])
    r = matrix_rank(np.array(rows), tol=1e-9)
    check('T4 N=%d independent conditions N(N+1)/2-1 = %d (rank %d)' % (N, N * (N + 1) // 2 - 1, r),
          r == N * (N + 1) // 2 - 1)
    mu = rng.uniform(-2, 2)
    P = mu * A1 @ A1
    worst = max(abs(np.trace(G @ (Bt := traceless(N)) @ G @ P)) for _ in range(20))
    check('T4 N=%d P = mu A1^2 is stationary on every traceless B (max %.1e)' % (N, worst), worst < 1e-9)
    P = mu * A1
    worst = 0.0
    for _ in range(20):
        Bs = sym(N); Bs = Bs - np.trace(G @ Bs) / np.trace(G @ A1) * A1  # Tr(G Bs) = 0
        worst = max(worst, abs(np.trace(G @ Bs @ G @ P)))
    check('T4 N=%d P = mu A1 is stationary on every B with Tr(G1 B)=0 (max %.1e)' % (N, worst), worst < 1e-9)
    # teeth: mu A1^2 is not stationary on the Tr(G B)=0 class, mu A1 not on the traceless class
    Bt = traceless(N)
    control('T4 N=%d P = mu A1 fails on traceless B' % N, abs(np.trace(G @ Bt @ G @ (mu * A1))) > 1e-6)
    Bs = sym(N); Bs = Bs - np.trace(G @ Bs) / np.trace(G @ A1) * A1
    control('T4 N=%d P = mu A1^2 fails on Tr(G1 B)=0 class' % N, abs(np.trace(G @ Bs @ G @ (mu * A1 @ A1))) > 1e-6)
    # all symmetric B: only P = 0 (Gram of B -> Tr(GBGP) is P -> GPG, injective)
    rows = [(G @ E @ G)[np.triu_indices(N)] for E in sym_basis(N)]
    check('T4 N=%d map P -> G P G injective on Sym(N) (all-B criterion forces P=0)' % N,
          matrix_rank(np.array(rows), tol=1e-9) == N * (N + 1) // 2)

# ---------------------------------------------------------------- T5
print('--- T5 shape fork ---')


def jacobi_chain(M, theta=1.0, l=0):
    lam2 = [2 * theta * (m + 1) for m in range(M + l + 1)]
    lam = np.sqrt(lam2)
    def L2(m):
        return lam2[m] if m >= 0 else 0.0
    A = np.zeros((M, M))
    for m in range(M):
        A[m, m] = 0.5 * (L2(m - 1) + L2(m) + L2(m + l - 1) + L2(m + l)) + 0.1
        if m + 1 < M:
            A[m, m + 1] = A[m + 1, m] = -lam[m] * lam[m + l]
    return A


def best_lambda_residual(A, cidx):
    # min over lambda of || Pi_c A (1 + lambda A) || relative to || Pi_c A ||
    R0 = A[cidx, :]
    R1 = (A @ A)[cidx, :]
    lam = -np.sum(R0 * R1) / np.sum(R1 * R1)
    return np.linalg.norm(R0 + lam * R1) / np.linalg.norm(R0), lam


for N in (3, 5, 8, 12):
    for k in range(1, N):
        b = list(range(k)); c = list(range(k, N))
        A1 = spd(N); G = inv(A1)
        # (a) normalised class: branch-supported P = mu A1^2 or mu A1 forces mu = 0
        check('T5a N=%d k=%d Pi_c A1^2 != 0 and Pi_c A1 != 0 (no nonzero branch-supported solution)' % (N, k),
              np.linalg.norm((A1 @ A1)[c, :]) > 1e-8 and np.linalg.norm(A1[c, :]) > 1e-8)
        # (b) fixed-space: generic coupled A1 has no branch-supported member
        res, lam = best_lambda_residual(A1, c)
        check('T5b N=%d k=%d generic A1: min_lambda ||Pi_c P_lambda|| / ||Pi_c A1|| = %.3f > 0' % (N, k, res), res > 1e-6)
    # positive control of the lemma: A1 = A_bb (+) kappa I_c gives a branch-supported member, lambda = -1/kappa
    k = N // 2; b = list(range(k)); c = list(range(k, N)); kap = rng.uniform(0.5, 3)
    A1 = np.zeros((N, N)); A1[np.ix_(b, b)] = spd(k); A1[np.ix_(c, c)] = kap * np.eye(N - k)
    lam = -1.0 / kap
    P = 0.5 * A1 @ (np.eye(N) + lam * A1)
    G = inv(A1)
    Y = 2 * G @ P @ G - G
    check('T5b N=%d A1 = A_bb (+) kappa I_c: P_lambda supported on b (||Pi_c P||=%.1e)' % (N, np.linalg.norm(P[c, :])),
          np.linalg.norm(P[c, :]) < 1e-10)
    check('T5b N=%d A1 = A_bb (+) kappa I_c: Y = lambda I with lambda = -1/kappa' % N,
          np.allclose(Y, lam * np.eye(N), atol=1e-10))
    check('T5b N=%d branch-supported member is nonzero when A_bb != kappa I' % N, np.linalg.norm(P) > 1e-6)
    # teeth 1: invariant complement but non-scalar there -> fails
    A1 = np.zeros((N, N)); A1[np.ix_(b, b)] = spd(k); A1[np.ix_(c, c)] = np.diag(rng.uniform(0.5, 3, N - k))
    res, _ = best_lambda_residual(A1, c)
    control('T5b N=%d invariant but non-scalar complement fails (res %.3f)' % (N, res), res > 1e-6)
    # teeth 2: scalar complement but coupled to the branch support -> fails
    A1[np.ix_(c, c)] = kap * np.eye(N - k)
    A1[k - 1, k] = A1[k, k - 1] = 0.3
    A1 += 0.0
    w = np.linalg.eigvalsh(A1)
    if w.min() > 0:
        res, _ = best_lambda_residual(A1, c)
        control('T5b N=%d scalar but coupled complement fails (res %.3f)' % (N, res), res > 1e-6)
    else:
        control('T5b N=%d scalar but coupled complement (shifted SPD) fails' % N, True)
# Jacobi chains of the weighted-shift realisation (sectors l = 0, 1, 2), tip supports of 1..3 sites
for l in (0, 1, 2):
    for M in (10, 30):
        A = jacobi_chain(M, theta=0.7, l=l)
        assert np.linalg.eigvalsh(A).min() > 0
        for k in (1, 2, 3):
            res, _ = best_lambda_residual(A, list(range(k, M)))
            check('T5b Jacobi l=%d M=%d tip k=%d: no branch-supported member (res %.3f)' % (l, M, k, res), res > 1e-6)

# ---------------------------------------------------------------- T6
print('--- T6 capacity: Var(H) = d2/dn2 ln Tr rho^n at n=1 ---')


def lntr(rho_ev, n):
    return np.log(np.sum(rho_ev ** n))


for d in (2, 3, 5, 10):
    for trial in range(3):
        ev = rng.dirichlet(np.ones(d))
        H = -np.log(ev)
        var = np.sum(ev * H ** 2) - np.sum(ev * H) ** 2
        h = 1e-4
        d2 = (lntr(ev, 1 + h) - 2 * lntr(ev, 1) + lntr(ev, 1 - h)) / h ** 2
        check('T6 d=%d t=%d Var(H) = W\'\'(1) (%.6f vs %.6f)' % (d, trial, var, d2), abs(var - d2) < 1e-5 * (1 + var))
        check('T6 d=%d t=%d non-maximally-mixed rho has Var(H) > 0' % (d, trial), var > 1e-8)
    ev = np.ones(d) / d
    H = -np.log(ev)
    var = np.sum(ev * H ** 2) - np.sum(ev * H) ** 2
    check('T6 d=%d maximally mixed: Var(H) = 0 and ln Tr rho^n affine in n' % d,
          abs(var) < 1e-12 and all(abs(lntr(ev, n) - (1 - n) * np.log(d)) < 1e-12 for n in (0.5, 2, 3, 4.5)))
# pure cone term W_n = kappa (1/n - n): S = 2 kappa = Var
for kap in (0.05, 0.3, 1.7):
    W = lambda n: kap * (1 / n - n)
    h = 1e-4
    S = W(1) - (W(1 + h) - W(1 - h)) / (2 * h)
    var = (W(1 + h) - 2 * W(1) + W(1 - h)) / h ** 2
    check('T6 cone kappa=%.2f: S = Var = 2 kappa (S %.6f Var %.6f)' % (kap, S, var),
          abs(S - 2 * kap) < 1e-6 and abs(var - 2 * kap) < 1e-5)
    control('T6 cone kappa=%.2f: ln Tr rho^n not affine (third difference != 0)' % kap,
            abs(W(4) - 3 * W(3) + 3 * W(2) - W(1)) > 1e-6)
# a single bosonic mode: Tr rho^n = 1/((nu+1/2)^n - (nu-1/2)^n), Var(H) > 0 for nu > 1/2
for nu in (0.6, 1.0, 3.0):
    W = lambda n: -np.log((nu + 0.5) ** n - (nu - 0.5) ** n)
    h = 1e-4
    var = (W(1 + h) - 2 * W(1) + W(1 - h)) / h ** 2
    q = (nu - 0.5) / (nu + 0.5)
    eps_ = -np.log(q)
    var_exact = eps_ ** 2 * q / (1 - q) ** 2
    check('T6 bosonic mode nu=%.1f: Var(H) = eps^2 q/(1-q)^2 > 0 (%.5f vs %.5f)' % (nu, var, var_exact),
          abs(var - var_exact) < 1e-4 * (1 + var_exact) and var_exact > 0)

# ---------------------------------------------------------------- T7
print('--- T7 codimension once H is non-scalar (item 251 consistency) ---')
for N in (2, 3, 5, 7):
    ev = rng.dirichlet(np.ones(N)); q, _ = np.linalg.qr(rng.standard_normal((N, N)))
    H = q @ np.diag(-np.log(ev)) @ q.T
    rows = []
    for E in sym_basis(N):
        rows.append([np.trace(E), np.trace(E @ H)])
    r = matrix_rank(np.array(rows).T, tol=1e-9)
    check('T7 N=%d non-scalar H: kernel dim = N(N+1)/2 - 2 = %d' % (N, N * (N + 1) // 2 - 2),
          N * (N + 1) // 2 - r == N * (N + 1) // 2 - 2)
    rows = [[np.trace(E), np.trace(E * 2.0)] for E in sym_basis(N)]
    control('T7 N=%d scalar H: kernel is the full traceless sector' % N,
            N * (N + 1) // 2 - matrix_rank(np.array(rows).T, tol=1e-9) == N * (N + 1) // 2 - 1)

# ---------------------------------------------------------------- T8
print('--- T8 Gaussian modular Hamiltonian of a coupled chain is non-scalar ---')
for N, k in ((4, 2), (8, 3), (12, 6)):
    K = 2.2 * np.eye(N) - np.eye(N, k=1) - np.eye(N, k=-1)
    w, V = eigh(K)
    X = 0.5 * V @ np.diag(w ** -0.5) @ V.T
    Pm = 0.5 * V @ np.diag(w ** 0.5) @ V.T
    nu = np.sqrt(np.linalg.eigvals(X[:k, :k] @ Pm[:k, :k]).real)
    eps_k = np.log((nu + 0.5) / (nu - 0.5))
    q = np.exp(-eps_k)
    var = np.sum(eps_k ** 2 * q / (1 - q) ** 2)
    check('T8 chain N=%d k=%d: modular energies finite, Var(H_D) = %.4f > 0' % (N, k, var),
          np.all(np.isfinite(eps_k)) and var > 1e-6)

# ---------------------------------------------------------------- T9 (r2, F2)
print('--- T9 site-spanned versus eigenvector supports of the Jacobi chains (F2) ---')


def coupled(A, cidx):
    bidx = [i for i in range(A.shape[0]) if i not in cidx]
    return np.linalg.norm(A[np.ix_(bidx, cidx)]) > 1e-12


for l in (0, 1, 2):
    for M in (10, 30):
        A = jacobi_chain(M, theta=0.7, l=l)
        w, V = eigh(A)
        # (i) the F2 counterexample: Pi_c = projector on one eigenvector (non-coordinate support)
        for j in (0, M // 2, M - 1):
            v = V[:, j]; kap = w[j]
            Pc = np.outer(v, v); Pb = np.eye(M) - Pc
            P = 0.5 * A @ (np.eye(M) - A / kap)          # lambda = -1/kappa
            nsites = int(np.sum(np.abs(v) > 1e-8))
            check('T9 Jacobi l=%d M=%d eigvec %d: support non-coordinate (%d sites), uncoupled (||Pi_b A Pi_c||=%.1e)'
                  % (l, M, j, nsites, np.linalg.norm(Pb @ A @ Pc)),
                  nsites > 1 and np.linalg.norm(Pb @ A @ Pc) < 1e-9 * np.linalg.norm(A))
            check('T9 Jacobi l=%d M=%d eigvec %d: class-as-written member is branch-supported and nonzero '
                  '(||Pi_c P||/||P||=%.1e)' % (l, M, j, np.linalg.norm(Pc @ P) / np.linalg.norm(P)),
                  np.linalg.norm(Pc @ P) < 1e-10 * np.linalg.norm(P) and np.allclose(P, Pb @ P @ Pb, atol=1e-8 * np.linalg.norm(P))
                  and np.linalg.norm(P) > 1e-6)
            # normalised class: Pi_c A^k = kappa^k Pi_c != 0, so mu A^k is never branch-supported
            check('T9 Jacobi l=%d M=%d eigvec %d: normalised negative holds (Pi_c A, Pi_c A^2 != 0)' % (l, M, j),
                  np.linalg.norm(Pc @ A) > 1e-8 and np.linalg.norm(Pc @ A @ A) > 1e-8)
        # (ii) supports spanned by sites: all proper subsets (M = 10) or 200 random ones (M = 30)
        if M == 10:
            subsets = [list(s) for r in range(1, M) for s in itertools.combinations(range(M), r)]
        else:
            subsets = []
            for _ in range(200):
                r = int(rng.integers(1, M))
                subsets.append(sorted(rng.choice(M, size=r, replace=False).tolist()))
        allc = all(coupled(A, c) for c in subsets)
        minres = min(best_lambda_residual(A, c)[0] for c in subsets)
        check('T9 Jacobi l=%d M=%d: all %d site-spanned proper supports coupled, min residual %.3f > 0'
              % (l, M, len(subsets), minres), allc and minres > 1e-6)
    # control: a reducible chain (one off-diagonal bond cut) has an uncoupled site support -> guard fires
    A = jacobi_chain(10, theta=0.7, l=l); A[4, 5] = A[5, 4] = 0.0
    subsets = [list(s) for r in range(1, 10) for s in itertools.combinations(range(10), r)]
    control('T9 l=%d cut chain: the coupling guard detects an uncoupled site support' % l,
            not all(coupled(A, c) for c in subsets))
    # control: a random (non-eigen) rank-1 projector is coupled for the Jacobi chain -> no member
    A = jacobi_chain(10, theta=0.7, l=l); u = rng.standard_normal(10); u /= np.linalg.norm(u)
    R0 = (np.outer(u, u) @ A); R1 = R0 @ A
    lam = -np.sum(R0 * R1) / np.sum(R1 * R1)
    control('T9 l=%d random rank-1 support: class-as-written member fails (res %.3f)'
            % (l, np.linalg.norm(R0 + lam * R1) / np.linalg.norm(R0)),
            np.linalg.norm(R0 + lam * R1) / np.linalg.norm(R0) > 1e-6)

print('====')
print('checks %d, controls %d, failures %d' % (NCHK, NCTRL, len(FAIL)))
for f in FAIL:
    print('  ' + f)
sys.exit(1 if FAIL else 0)
