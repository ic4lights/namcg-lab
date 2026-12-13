# -*- coding: utf-8 -*-
"""Verification for proposal 204 round 2 (affinity lemma, Problem A, chain 4). Mathematics unchanged from round 1 (review-r1 accepted it); round 2 changes only payload wording.

Finite-dimensional, exact-arithmetic-in-floating-point checks of the algebraic
identities the derivation uses; the infinite-dimensional statements (domain
C_c^infty(R^2 minus 0), finite-rank fluctuations) are argued in the proposal.
  N1  configuration-dependent conjugation T(Y)=U(Y) Y U(Y)^*: fixes X, preserves
      S, preserves the bracket residual up to conjugation, is a one-parameter
      group, is not affine; its linearisation differs from 1 by a gauge direction.
  N2  configuration-dependent shift T(Y)=Y+f(Y) delta 1, delta in span(e0,e1):
      same, using c_{kl}^m=0 for m in {0,1}; teeth: delta=e2 breaks the residual.
  P   covariance Delta S_X(R U a U^*)=Delta S_{X'}(a), X'=R^{-1}U^* X U;
      cubic coefficient formula; scaling separation; double-commutator witness;
      lemma: Delta S preserved  <=>  X'-X scalar (teeth on non-scalar data).
  R   point reflection X+a -> X-a: S2,S4 even, S3 odd.
Every check is run over N in {3,4,5,7}, four sign vectors w, several seeds,
unitary and antiunitary U; each has a wrong-data control that must fail.
"""
import itertools
import sys
import numpy as np
from scipy.linalg import expm

TOL = 1e-9
SIGNS = [(1, 1, 1, 1), (-1, 1, 1, 1), (1, 1, -1, 1), (1, 1, 1, -1)]
NS = [3, 4, 5, 7]
SEEDS = [1, 2, 3]
ELL = 0.7
FAIL = []


def check(cond, msg):
    if not cond:
        FAIL.append(msg)
    return cond


def herm(rng, n):
    a = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    return (a + a.conj().T) / 2


def comm(a, b):
    return a @ b - b @ a


def action(Z, w):
    """S(Z) = -1/4 sum_{mu nu} w_mu w_nu Tr([Z_mu,Z_nu]^2) (real; g_YM factor dropped)."""
    s = 0.0
    for m, n in itertools.product(range(4), range(4)):
        f = comm(Z[m], Z[n])
        s += w[m] * w[n] * np.trace(f @ f)
    return float(np.real(-0.25 * s))


def add(Z, b):
    return [z + c for z, c in zip(Z, b)]


def coeffs(X, a, w):
    """Coefficients c1..c4 of t -> S(X+ta)-S(X) (exact quartic polynomial)."""
    ts = np.array([-2.0, -1.0, 1.0, 2.0, 0.5])
    vals = np.array([action(add(X, [t * x for x in a]), w) - action(X, w) for t in ts])
    V = np.vstack([ts ** k for k in range(1, 5)]).T
    c, *_ = np.linalg.lstsq(V, vals, rcond=None)
    return c  # c[0]=S1, c[1]=S2, c[2]=S3, c[3]=S4


def s3_formula(X, a, w):
    """Manuscript form (appH L1671-1674), without 1/g^2: -1/2 sum w w Tr(k1 k2)."""
    s = 0.0
    for m, n in itertools.product(range(4), range(4)):
        k1 = comm(X[m], a[n]) + comm(a[m], X[n])
        k2 = comm(a[m], a[n])
        s += w[m] * w[n] * np.trace(k1 @ k2)
    return float(np.real(-0.5 * s))


# structure constants of A_{4,12}: [E0,E2]=E2, [E0,E3]=E3, [E1,E2]=E3, [E1,E3]=-E2
C = np.zeros((4, 4, 4))
for (k, l, m, v) in [(0, 2, 2, 1), (0, 3, 3, 1), (1, 2, 3, 1), (1, 3, 2, -1)]:
    C[k, l, m] = v
    C[l, k, m] = -v


def residual(Y, eps=1):
    """Bracket residual [Y_k,Y_l] - i ell eps c_{kl}^m Y_m for k<l."""
    out = []
    for k, l in itertools.combinations(range(4), 2):
        out.append(comm(Y[k], Y[l]) - 1j * ELL * eps * sum(C[k, l, m] * Y[m] for m in range(4)))
    return out


def rel(x, y):
    return abs(x - y) / max(1.0, abs(x), abs(y))


def n1_map(X, u, g, s=1.0):
    """T_s(Y) = e^{i s g(<u,(Y_2-X_2)u>) P_u} Y e^{-i ...}; phi is Ad e^{i r P_u}-invariant."""
    P = np.outer(u, u.conj())

    def T(Y):
        phi = g(float(np.real(u.conj() @ (Y[2] - X[2]) @ u)))
        U = expm(1j * s * phi * P)
        return [U @ y @ U.conj().T for y in Y], U
    return T


def n2_map(X, u, g, delta, s=1.0):
    """T_s(Y) = Y + s f(Y) delta 1, f(Y)=g(<u,(Y_2-X_2)u>) (shift-invariant if delta_2=0)."""
    n = X[0].shape[0]

    def T(Y):
        f = g(float(np.real(u.conj() @ (Y[2] - X[2]) @ u)))
        return [y + s * f * d * np.eye(n) for y, d in zip(Y, delta)]
    return T


def nonaffine(T, X, a):
    """Second difference along t: T(X+2a)-2T(X+a)+T(X); zero for every affine map."""
    y2, y1, y0 = T(add(X, [2 * x for x in a])), T(add(X, a)), T(X)
    return max(np.abs(p - 2 * q + r).max() for p, q, r in zip(y2, y1, y0))


def run_N(stats):
    for n, w, seed in itertools.product(NS, SIGNS, SEEDS):
        rng = np.random.default_rng(1000 * n + 10 * seed + SIGNS.index(w))
        X = [herm(rng, n) for _ in range(4)]
        u = rng.normal(size=n) + 1j * rng.normal(size=n)
        u /= np.linalg.norm(u)
        Y = add(X, [herm(rng, n) for _ in range(4)])
        a = [herm(rng, n) for _ in range(4)]
        for gname, g in [('sq', lambda x: x * x), ('lin', lambda x: x)]:
            T = n1_map(X, u, g)
            TX, _ = T(X)
            check(max(np.abs(p - q).max() for p, q in zip(TX, X)) < TOL, 'N1 T(X)!=X')
            TY, U = T(Y)
            check(rel(action(TY, w), action(Y, w)) < TOL, 'N1 action %s' % gname)
            rY, rT = residual(Y), residual(TY)
            check(max(np.abs(U @ p @ U.conj().T - q).max() for p, q in zip(rY, rT)) < TOL, 'N1 residual covariance')
            T2 = n1_map(X, u, g, s=0.3)
            T3 = n1_map(X, u, g, s=0.5)
            lhs, _ = T2(T3(Y)[0])
            rhs, _ = n1_map(X, u, g, s=0.8)(Y)
            check(max(np.abs(p - q).max() for p, q in zip(lhs, rhs)) < TOL, 'N1 group law')
            na = nonaffine(lambda Z: T(Z)[0], X, a)
            check(na > 1e-6, 'N1 affine?')
            stats['N1'] += 1
            # wrong-data control: replace conjugation by a non-scalar additive map -> action must change
            H = herm(rng, n)
            bad = [y + g(float(np.real(u.conj() @ (Y[2] - X[2]) @ u))) * H for y in Y]
            check(rel(action(bad, w), action(Y, w)) > 1e-6, 'N1 control did not fire')
            stats['N1ctl'] += 1
        for delta in [(1, 0, 0, 0), (0, 1, 0, 0), (0.6, -1.3, 0, 0)]:
            T = n2_map(X, u, lambda x: x * x + np.sin(x), delta)
            check(max(np.abs(p - q).max() for p, q in zip(T(X), X)) < TOL, 'N2 T(X)!=X')
            TY = T(Y)
            check(rel(action(TY, w), action(Y, w)) < TOL, 'N2 action')
            check(max(np.abs(p - q).max() for p, q in zip(residual(TY), residual(Y))) < TOL, 'N2 residual')
            check(nonaffine(T, X, a) > 1e-6, 'N2 affine?')
            inv = n2_map(X, u, lambda x: x * x + np.sin(x), delta, s=-1.0)
            check(max(np.abs(p - q).max() for p, q in zip(inv(TY), Y)) < TOL, 'N2 inverse')
            stats['N2'] += 1
        Tbad = n2_map(X, u, lambda x: x * x + np.sin(x), (0, 0, 1, 0))
        dr = max(np.abs(p - q).max() for p, q in zip(residual(Tbad(Y)), residual(Y)))
        check(dr > 1e-6, 'N2 control (delta=e2) did not fire')
        stats['N2ctl'] += 1


def lab(R, Y):
    return [sum(R[k, l] * Y[l] for l in range(4)) for k in range(4)]


def conj_op(Y, V, anti):
    """U Y U^* with U = V (unitary) or U = V K (antiunitary, K complex conjugation)."""
    return [V @ (np.conj(y) if anti else y) @ V.conj().T for y in Y]


def conj_inv(Y, V, anti):
    """U^* Y U."""
    out = [V.conj().T @ y @ V for y in Y]
    return [np.conj(y) for y in out] if anti else out


def rand_O(rng, w):
    eta = np.diag(w).astype(float)
    A = rng.normal(size=(4, 4))
    A = A - A.T
    R = expm(eta @ A)
    R = np.diag(rng.choice([-1.0, 1.0], size=4)) @ R
    assert np.abs(R.T @ eta @ R - eta).max() < 1e-9
    return R


def rand_U(rng, n):
    q, r = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
    return q * (np.diag(r) / np.abs(np.diag(r)))


def run_lin(stats):
    """N1 with g(x)=x: dT_X(a) = a + i <u,a_2 u> [P_u, X], a gauge direction."""
    for n, seed in itertools.product(NS, SEEDS):
        rng = np.random.default_rng(77 + 13 * n + seed)
        X = [herm(rng, n) for _ in range(4)]
        a = [herm(rng, n) for _ in range(4)]
        u = rng.normal(size=n) + 1j * rng.normal(size=n)
        u /= np.linalg.norm(u)
        P = np.outer(u, u.conj())
        T = n1_map(X, u, lambda x: x)
        h = 1e-5
        dp = T(add(X, [h * x for x in a]))[0]
        dm = T(add(X, [-h * x for x in a]))[0]
        lam = float(np.real(u.conj() @ a[2] @ u))
        pred = [x + 1j * lam * comm(P, y) for x, y in zip(a, X)]
        err = max(np.abs((p - m) / (2 * h) - q).max() for p, m, q in zip(dp, dm, pred))
        check(err < 1e-6, 'N1 linearisation')
        wrong = max(np.abs((p - m) / (2 * h) - q).max() for p, m, q in zip(dp, dm, a))
        check(wrong > 1e-6 or abs(lam) < 1e-9, 'N1 linearisation control')
        stats['lin'] += 1


def run_struct(stats):
    check(all(C[k, l, m] == 0 for k in range(4) for l in range(4) for m in (0, 1)),
          'structure constants with m in {0,1}')
    check(any(C[k, l, 2] != 0 for k in range(4) for l in range(4)), 'struct control')
    stats['struct'] += 1


def dS(X, b, w):
    return action(add(X, b), w) - action(X, w)


def run_P(stats):
    for n, w, seed in itertools.product(NS, SIGNS, SEEDS):
        rng = np.random.default_rng(5000 + 100 * n + 10 * seed + SIGNS.index(w))
        X = [herm(rng, n) for _ in range(4)]
        a = [herm(rng, n) for _ in range(4)]
        for anti in (False, True):
            R, V = rand_O(rng, w), rand_U(rng, n)
            b = lab(R, conj_op(a, V, anti))
            Xp = lab(np.linalg.inv(R), conj_inv(X, V, anti))
            check(rel(dS(X, b, w), dS(Xp, a, w)) < 1e-8, 'P covariance anti=%s' % anti)
            stats['cov'] += 1
        c = coeffs(X, a, w)
        check(rel(c[2], s3_formula(X, a, w)) < 1e-7, 'S3 = manuscript formula')
        D = [herm(rng, n) for _ in range(4)]
        check(rel(s3_formula(add(X, D), a, w) - s3_formula(X, a, w), s3_formula(D, a, w)) < 1e-8,
              'S3 linear in background')
        stats['s3'] += 1
        for j, k in [(0, 1), (2, 3), (1, 2), (3, 0)]:
            A, B = herm(rng, n), herm(rng, n)
            for s in (0.3, -1.7):
                aa = [np.zeros((n, n), complex) for _ in range(4)]
                aa[j], aa[k] = A, s * B
                lin = w[j] * w[k] * np.trace(D[k] @ comm(A, comm(A, B))).real
                quad = -w[j] * w[k] * np.trace(comm(D[j], B) @ comm(A, B)).real
                check(rel(s3_formula(D, aa, w), quad * s * s + lin * s) < 1e-8, 'two-component split')
            stats['split'] += 1
        # double-commutator witness: D_k non-scalar -> explicit a with S3(a;D) != 0
        k, j = 2, 0
        ev, U_ = np.linalg.eigh(D[k])
        u_, v_ = U_[:, 0], U_[:, -1]
        w1, w2 = (u_ + v_) / np.sqrt(2), (u_ - v_) / np.sqrt(2)
        A = np.outer(w1, w1.conj())
        B = np.outer(w1, w2.conj()) + np.outer(w2, w1.conj())
        Bp = 1j * (np.outer(w1, w2.conj()) - np.outer(w2, w1.conj()))
        check(np.abs(comm(A, comm(A, B)) - B).max() < TOL and np.abs(comm(A, comm(A, Bp)) - Bp).max() < TOL,
              '[P,[P,B]]=B')
        check(abs(np.trace(D[k] @ B).real - (ev[0] - ev[-1])) < 1e-8, 'witness value')
        Dsc = [d if i != k else 0.37 * np.eye(n) for i, d in enumerate(D)]
        check(abs(np.trace(Dsc[k] @ B)) < TOL, 'witness control: scalar D_k gives 0')
        stats['witness'] += 1


def run_lemma(stats):
    """Delta S_X(R U a U^*) = Delta S_X(a) for all a  <=>  X'-X scalar."""
    for n, w, seed in itertools.product(NS, SIGNS, SEEDS):
        rng = np.random.default_rng(9000 + 100 * n + 10 * seed + SIGNS.index(w))
        a = [herm(rng, n) for _ in range(4)]
        Z = [herm(rng, n) for _ in range(4)]
        for anti in (False, True):
            m = 2 if anti else 3
            R = np.diag(rng.choice([-1.0, 1.0], size=4))
            if m == 3:
                R = np.eye(4)
            V0 = rand_U(rng, n)
            ks = rng.integers(0, m, size=n)
            ks[0], ks[1] = 0, 1  # V is never scalar, so the control below has non-scalar D
            V = V0 @ np.diag(np.exp(2j * np.pi * ks / m)) @ V0.conj().T
            if anti:
                V = V0 @ V0.T  # (V K)^2 = V conj(V) = 1 for V = V0 V0^T
            X, cur = [zz.copy() for zz in Z], Z
            for _ in range(m - 1):
                cur = lab(R, conj_op(cur, V, anti))
                X = add(X, cur)
            check(max(np.abs(p - q).max() for p, q in zip(lab(R, conj_op(X, V, anti)), X)) < 1e-8, 'X fixed by RU')
            sc = [0.3 * i * np.eye(n) for i in range(4)]
            for XX in (X, add(X, sc)):
                ok = rel(dS(XX, lab(R, conj_op(a, V, anti)), w), dS(XX, a, w)) < 1e-8
                check(ok, 'lemma: stabiliser (scalar D) preserves Delta S')
            E = [np.zeros((n, n), complex) for _ in range(4)]
            E[1] = herm(rng, n)
            Xb = add(X, E)
            Dc = [d - e for d, e in zip(lab(np.linalg.inv(R), conj_inv(Xb, V, anti)), Xb)]
            check(max(np.abs(d - np.trace(d) / n * np.eye(n)).max() for d in Dc) > 1e-6,
                  'lemma control data has non-scalar D')
            c1 = coeffs(Xb, lab(R, conj_op(a, V, anti)), w)
            c0 = coeffs(Xb, a, w)
            check(abs(c1[2] - c0[2]) > 1e-6, 'lemma control: non-scalar D breaks S3')
            stats['lemma'] += 1


def run_reflection(stats):
    """X+a -> X-a (R=-1, U=1, C=2X): S2 and S4 even, S3 odd; excluded only through S3."""
    for n, w, seed in itertools.product(NS, SIGNS, SEEDS):
        rng = np.random.default_rng(31 + 7 * n + seed + 100 * SIGNS.index(w))
        X = [herm(rng, n) for _ in range(4)]
        a = [herm(rng, n) for _ in range(4)]
        cp, cm = coeffs(X, a, w), coeffs(X, [-x for x in a], w)
        check(rel(cp[1], cm[1]) < 1e-7 and rel(cp[3], cm[3]) < 1e-7, 'reflection S2,S4 even')
        check(rel(cp[2], -cm[2]) < 1e-7, 'reflection S3 odd')
        check(abs(cp[2]) > 1e-6, 'reflection control: S3 nonzero')
        stats['refl'] += 1


if __name__ == '__main__':
    stats = {k: 0 for k in ['N1', 'N1ctl', 'N2', 'N2ctl', 'lin', 'struct', 'cov', 's3',
                            'split', 'witness', 'lemma', 'refl']}
    run_struct(stats)
    run_N(stats)
    run_lin(stats)
    run_P(stats)
    run_lemma(stats)
    run_reflection(stats)
    print('counts:', stats)
    # self-test of the harness: a deliberately false check must be recorded
    n_before = len(FAIL)
    check(False, 'harness control')
    harness_ok = len(FAIL) == n_before + 1
    FAIL.pop()
    print('harness control fires:', harness_ok)
    print('N1 (field-dependent conjugation): T(X)=X, S preserved, residual covariant, group, non-affine')
    print('N2 (field-dependent e0/e1 shift): T(X)=X, S preserved, residual invariant, invertible, non-affine;'
          ' delta=e2 control breaks residual')
    print('P: covariance dS_X(RUaU*)=dS_{X\'}(a); S3 formula; two-component split; witness; lemma <=> scalar D')
    print('R: point reflection keeps S2,S4, flips S3')
    if FAIL or not harness_ok:
        print('FAILURES (%d):' % len(FAIL), sorted(set(FAIL))[:10])
        print('VERIFY204-R2 FAIL')
        sys.exit(1)
    print('VERIFY204-R2 PASS')
