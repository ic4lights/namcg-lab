#!/usr/bin/env python3
"""Package 282 verification: the Jordan cut on nonconstant backgrounds through a Darboux tuple.

Run from the repository root:  python proposals/282-a-nonconstant-jordan-cut/verify_282.py
Checks are checks, not proofs. Every block has counterexample teeth (a mutation that must FAIL).
Blocks:
  V1  finite matrices: Jordan/ad identities, unitary covariance of J, ad and spectral projections,
      exact first variation of the Hilbert-Schmidt distance along a unitary orbit (stationarity
      condition h_{mu nu}[Y^mu, X^nu] = 0), symmetric-h requirement (teeth).
  V2  2D Moyal, exact on polynomials: J_X annihilates-affine (J_X f = X f for affine f), quadratic-X
      closed forms of J_X and ad_X, [J_X1,J_X2] = (1/4) ad_C, nonconstant C for quadratic X (teeth),
      third-order ad remainder for cubic X (teeth).
  V3  4D Moyal symbolic: linear-order commutator i theta + i theta F theta, first-order Darboux family
      x + theta dG, Laplacian identity K^{ab} d_a d_b = -h_{mu nu} ad_mu ad_nu, Lorenz identity.
  V4  4D Fourier grid, first order: unique minimiser of the HS distance, P_perp A depends on F only,
      gauge invariance, reduction (pure gauge -> Y = X), h-dependence (teeth), indefinite h -> no
      minimum (teeth); parameter sweep over seeds, theta_0 and h.
"""
import itertools
import sys

import numpy as np
import sympy as sp
from scipy.linalg import expm

RESULTS = []


def ok(name, cond, detail=''):
    RESULTS.append((name, bool(cond)))
    print('%-4s %s %s' % ('PASS' if cond else 'FAIL', name, detail))


def tooth(name, fails, detail=''):
    """A counterexample control: the mutated statement must fail."""
    RESULTS.append(('TOOTH ' + name, bool(fails)))
    print('%-4s TOOTH %s %s' % ('PASS' if fails else 'FAIL', name, detail))


# ------------------------------------------------------------------ V1 finite matrices
def herm(rng, n):
    a = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    return (a + a.conj().T) / 2


def L(a):
    return np.kron(a, np.eye(a.shape[0]))


def R(a):
    return np.kron(np.eye(a.shape[0]), a.T)   # row-major vec: vec(phi a) = (I kron a^T) vec(phi)


def J(a):
    return (L(a) + R(a)) / 2


def AD(a):
    return L(a) - R(a)


def comm(a, b):
    return a @ b - b @ a


def V1():
    print('--- V1 finite matrices')
    worst = 0.0
    for seed in range(6):
        for n in (3, 5, 7):
            rng = np.random.default_rng(100 * seed + n)
            A, B = herm(rng, n), herm(rng, n)
            C = comm(A, B)
            worst = max(worst,
                        np.abs(comm(J(A), J(B)) - AD(C) / 4).max(),
                        np.abs(comm(J(A), AD(B)) - (L(C) + R(C)) / 2).max(),
                        np.abs(comm(AD(A), AD(B)) - AD(C)).max())
    ok('V1.1 [J_A,J_B]=(1/4)ad_C, [J_A,ad_B]=(L_C+R_C)/2, [ad_A,ad_B]=ad_C', worst < 1e-10, 'max %.1e' % worst)

    worst, worstP, teeth = 0.0, 0.0, 1e9
    for seed in range(6):
        n = 5
        rng = np.random.default_rng(7 + seed)
        Y, G = herm(rng, n), herm(rng, n)
        U = expm(1j * G)
        AdU = np.kron(U, U.conj())             # phi -> U phi U^*
        UYU = U @ Y @ U.conj().T
        worst = max(worst, np.abs(J(UYU) - AdU @ J(Y) @ AdU.conj().T).max(),
                    np.abs(AD(UYU) - AdU @ AD(Y) @ AdU.conj().T).max())
        # spectral projection of J onto a half-line, transported by Ad_U
        def proj(M, cut=0.1):
            w, V = np.linalg.eigh(M)
            return V @ np.diag((w > cut).astype(float)) @ V.conj().T
        worstP = max(worstP, np.abs(proj(J(UYU)) - AdU @ proj(J(Y)) @ AdU.conj().T).max())
        wrong = np.kron(U, U)                  # mutated implementer (phi -> U phi U^T)
        teeth = min(teeth, np.abs(J(UYU) - wrong @ J(Y) @ wrong.conj().T).max())
    ok('V1.2 J_{UYU*}=Ad_U J_Y Ad_U^*, ad likewise', worst < 1e-10, 'max %.1e' % worst)
    ok('V1.3 1_R(J_{UYU*})=Ad_U 1_R(J_Y) Ad_U^*', worstP < 1e-8, 'max %.1e' % worstP)
    tooth('V1.2 phi->U phi U^T does not intertwine', teeth > 1e-2, 'min dev %.2e' % teeth)

    # exact first variation of S(Y) = sum h_{mu nu} Tr((Y^mu-X^mu)(Y^nu-X^nu)) along Y -> e^{i eps G} Y e^{-i eps G}
    worst, teeth = 0.0, 1e9
    for seed in range(8):
        n, d = 4, 4
        rng = np.random.default_rng(300 + seed)
        X = [herm(rng, n) for _ in range(d)]
        Y = [herm(rng, n) for _ in range(d)]
        G = herm(rng, n)
        hm = rng.normal(size=(d, d)); hm = hm + hm.T
        def S(eps, hh):
            U = expm(1j * eps * G)
            Ye = [U @ y @ U.conj().T for y in Y]
            return sum(hh[m, v] * np.trace((Ye[m] - X[m]) @ (Ye[v] - X[v])) for m in range(d) for v in range(d)).real
        e = 1e-5
        num = (S(e, hm) - S(-e, hm)) / (2 * e)
        formula = (-2j * sum(hm[m, v] * np.trace(G @ comm(Y[m], X[v])) for m in range(d) for v in range(d))).real
        worst = max(worst, abs(num - formula) / (1 + abs(formula)))
        ha = rng.normal(size=(d, d)); ha = ha - ha.T          # antisymmetric part: h[Y,Y] no longer drops
        hn = hm + ha
        numn = (S(e, hn) - S(-e, hn)) / (2 * e)
        formn = (-2j * sum(hn[m, v] * np.trace(G @ comm(Y[m], X[v])) for m in range(d) for v in range(d))).real
        teeth = min(teeth, abs(numn - formn) / (1 + abs(formn)))
    ok('V1.4 dS = -2i sum h Tr(G [Y^mu,X^nu]) (symmetric h)', worst < 1e-6, 'max rel %.1e' % worst)
    tooth('V1.4 formula fails for non-symmetric weights', teeth > 1e-3, 'min rel dev %.2e' % teeth)

    # gauge covariance of the stationarity operator
    rng = np.random.default_rng(5)
    n, d = 4, 4
    X = [herm(rng, n) for _ in range(d)]; Y = [herm(rng, n) for _ in range(d)]
    hm = np.diag([1.0, 2.0, 0.5, 1.5]); U = expm(1j * herm(rng, n))
    Z = lambda Ys, Xs: sum(hm[m, v] * comm(Ys[m], Xs[v]) for m in range(d) for v in range(d))
    dev = np.abs(Z([U @ y @ U.conj().T for y in Y], [U @ x @ U.conj().T for x in X]) - U @ Z(Y, X) @ U.conj().T).max()
    ok('V1.5 h[UYU*,UXU*] = U h[Y,X] U*', dev < 1e-10, '%.1e' % dev)


# ------------------------------------------------------------------ Moyal (exact on polynomials)
def moyal(f, g, xs, th, nmax=None):
    """Exact Moyal product of polynomials: sum_n (i/2)^n/n! th^{a1b1}..th^{anbn} d_a.. f d_b.. g."""
    d = len(xs)
    deg = min(sp.Poly(f, *xs).total_degree(), sp.Poly(g, *xs).total_degree()) if nmax is None else nmax
    out = f * g
    for n in range(1, deg + 1):
        term = 0
        for idx in itertools.product(range(d), repeat=2 * n):
            a, b = idx[:n], idx[n:]
            coef = 1
            for k in range(n):
                coef *= th[a[k]][b[k]]
            if coef == 0:
                continue
            fa, gb = f, g
            for k in range(n):
                fa = sp.diff(fa, xs[a[k]]); gb = sp.diff(gb, xs[b[k]])
            term += coef * fa * gb
        out += (sp.I / 2) ** n / sp.factorial(n) * term
    return sp.expand(out)


def V2():
    print('--- V2 2D Moyal (exact on polynomials)')
    x1, x2, t = sp.symbols('x1 x2 theta', real=True)
    xs = (x1, x2)
    th = [[0, t], [-t, 0]]
    rng = np.random.default_rng(11)

    def rpoly(deg):
        return sum(sp.Integer(int(rng.integers(-3, 4))) * x1 ** i * x2 ** j
                   for i in range(deg + 1) for j in range(deg + 1 - i))

    Jop = lambda X, f: sp.expand((moyal(X, f, xs, th) + moyal(f, X, xs, th)) / 2)
    adop = lambda X, f: sp.expand(moyal(X, f, xs, th) - moyal(f, X, xs, th))
    pb = lambda a, b: sp.expand(sum(th[i][j] * sp.diff(a, xs[i]) * sp.diff(b, xs[j]) for i in range(2) for j in range(2)))

    good = True
    for _ in range(3):
        X = rpoly(4); f = rpoly(1)
        good &= sp.simplify(Jop(X, f) - sp.expand(X * f)) == 0
    ok('V2.1 J_X f = X f for affine f (any polynomial X)', good)
    fq = rpoly(2); Xc = rpoly(3)
    tooth('V2.1 J_X f != X f for quadratic f', sp.simplify(Jop(Xc, fq) - sp.expand(Xc * fq)) != 0)

    good = True
    for _ in range(3):
        X = rpoly(2); f = rpoly(4)
        corr = -sp.Rational(1, 8) * sum(th[a][b] * th[c][e] * sp.diff(X, xs[a], xs[c]) * sp.diff(f, xs[b], xs[e])
                                        for a in range(2) for b in range(2) for c in range(2) for e in range(2))
        good &= sp.expand(Jop(X, f) - X * f - corr) == 0
        good &= sp.expand(adop(X, f) - sp.I * pb(X, f)) == 0
    ok('V2.2 quadratic X: J_X = X - (1/8) th th d2X d2 and ad_X = i{X,.} exactly', good)
    Xcub = x1 ** 3 + x2; f4 = x2 ** 3 + x1 * x2
    tooth('V2.2 cubic X: ad_X has a third-order remainder', sp.expand(adop(Xcub, f4) - sp.I * pb(Xcub, f4)) != 0)

    good = True
    for _ in range(3):
        X1, X2, f = rpoly(3), rpoly(3), rpoly(4)
        C = sp.expand(moyal(X1, X2, xs, th) - moyal(X2, X1, xs, th))
        lhs = sp.expand(Jop(X1, Jop(X2, f)) - Jop(X2, Jop(X1, f)))
        good &= sp.expand(lhs - adop(C, f) / 4) == 0
    ok('V2.3 [J_X1,J_X2] = (1/4) ad_C on polynomials', good)

    a = sp.Integer(1)
    X1, X2 = x1 + a * x1 * x2, x2
    C = sp.expand(moyal(X1, X2, xs, th) - moyal(X2, X1, xs, th))
    f = x1 ** 2 * x2 + x2 ** 2
    nonc = sp.expand(Jop(X1, Jop(X2, f)) - Jop(X2, Jop(X1, f)))
    ok('V2.4 quadratic background X1=x1+x1x2, X2=x2: C = i th (1 + x2) (nonconstant)',
       sp.expand(C - sp.I * t * (1 + x2)) == 0, 'C=%s' % C)
    tooth('V2.4 the J of that background do not commute', nonc != 0, '[J1,J2]f=%s' % nonc)


# ------------------------------------------------------------------ V3 4D symbolic
def V3():
    print('--- V3 4D symbolic')
    xs = sp.symbols('x0:4', real=True)
    th0 = sp.Matrix([[0, 2, 0, 0], [-2, 0, 0, 0], [0, 0, 0, 3], [0, 0, -3, 0]])
    rot = sp.Matrix([[1, 0, 1, 0], [0, 1, 0, 0], [0, 0, 1, 0], [1, 0, 0, 1]])
    th = rot * th0 * rot.T                                   # generic nondegenerate antisymmetric
    assert th.det() != 0
    thl = [[th[i, j] for j in range(4)] for i in range(4)]
    rng = np.random.default_rng(21)

    def rpoly(deg):
        mons = [m for m in itertools.product(range(deg + 1), repeat=4) if sum(m) <= deg]
        return sum(sp.Integer(int(rng.integers(-2, 3))) * sp.prod([xs[k] ** m[k] for k in range(4)]) for m in mons)

    A = [rpoly(3) for _ in range(4)]
    thA = [sp.expand(sum(th[m, b] * A[b] for b in range(4))) for m in range(4)]
    F = [[sp.diff(A[b], xs[a]) - sp.diff(A[a], xs[b]) for b in range(4)] for a in range(4)]
    good = True
    for m in range(4):
        for v in range(m + 1, 4):
            lin = moyal(xs[m], thA[v], xs, thl, nmax=1) - moyal(thA[v], xs[m], xs, thl, nmax=1) \
                + moyal(thA[m], xs[v], xs, thl, nmax=1) - moyal(xs[v], thA[m], xs, thl, nmax=1)
            target = sp.I * sum(th[m, a] * th[v, b] * F[a][b] for a in range(4) for b in range(4))
            good &= sp.expand(lin - target) == 0
    ok('V3.1 linear part of [x+thA, x+thA] = i th F th (exact)', good)

    Gp = rpoly(3)
    dG = [sp.diff(Gp, xs[a]) for a in range(4)]
    thdG = [sp.expand(sum(th[m, a] * dG[a] for a in range(4))) for m in range(4)]
    good = True
    for m in range(4):
        for v in range(m + 1, 4):
            lin = moyal(xs[m], thdG[v], xs, thl, nmax=1) - moyal(thdG[v], xs[m], xs, thl, nmax=1) \
                + moyal(thdG[m], xs[v], xs, thl, nmax=1) - moyal(xs[v], thdG[m], xs, thl, nmax=1)
            good &= sp.expand(lin) == 0
    ok('V3.2 x + th dG is Darboux at first order (linear part vanishes)', good)
    tooth('V3.2 x + th A with dA != 0 is not', any(F[a][b] != 0 for a in range(4) for b in range(4)))

    h = sp.Matrix([[2, 1, 0, 0], [1, 3, 0, 1], [0, 0, 1, 0], [0, 1, 0, 2]])
    K = th.T * h * th
    f = rpoly(4)
    ad = lambda m, g: sp.expand(sp.I * sum(th[m, a] * sp.diff(g, xs[a]) for a in range(4)))
    lhs = sp.expand(sum(K[a, b] * sp.diff(f, xs[a], xs[b]) for a in range(4) for b in range(4)))
    rhs = sp.expand(-sum(h[m, v] * ad(m, ad(v, f)) for m in range(4) for v in range(4)))
    ok('V3.3 K^{ab} d_a d_b = -h_{mu nu} ad_mu ad_nu, K = th^T h th', sp.expand(lhs - rhs) == 0)
    b = [rpoly(3) for _ in range(4)]
    thb = [sum(th[v, bb] * b[bb] for bb in range(4)) for v in range(4)]
    lor = sp.expand(sum(h[m, v] * ad(m, thb[v]) for m in range(4) for v in range(4)))
    tgt = sp.expand(sp.I * sum(K[a, bb] * sp.diff(b[bb], xs[a]) for a in range(4) for bb in range(4)))
    ok('V3.4 h_{mu nu}[x^mu, (th b)^nu] = i K^{ab} d_a b_b', sp.expand(lor - tgt) == 0)
    tgt_wrong = sp.expand(sp.I * sum(h[a, bb] * sp.diff(b[bb], xs[a]) for a in range(4) for bb in range(4)))
    tooth('V3.4 h in place of K = th^T h th fails', sp.expand(lor - tgt_wrong) != 0)

    # V3.5 quadratic symbols in 4D: J_sigma = sigma - (1/8) th th d2 sigma d2 and ad_sigma = i th d sigma d, exactly
    sig = sp.expand(sum(sp.Integer(int(rng.integers(-2, 3))) * xs[i] * xs[j] for i in range(4) for j in range(i, 4))
                    + sum(sp.Integer(int(rng.integers(-2, 3))) * xs[i] for i in range(4)))
    f = rpoly(3)
    Jf = sp.expand((moyal(sig, f, xs, thl, nmax=2) + moyal(f, sig, xs, thl, nmax=2)) / 2)
    corr = -sp.Rational(1, 8) * sum(th[a, bb] * th[c, e] * sp.diff(sig, xs[a], xs[c]) * sp.diff(f, xs[bb], xs[e])
                                    for a in range(4) for bb in range(4) for c in range(4) for e in range(4))
    adf = sp.expand(moyal(sig, f, xs, thl, nmax=2) - moyal(f, sig, xs, thl, nmax=2))
    pbf = sp.expand(sp.I * sum(th[a, bb] * sp.diff(sig, xs[a]) * sp.diff(f, xs[bb]) for a in range(4) for bb in range(4)))
    ok('V3.5 4D quadratic sigma: J and ad closed forms exact', sp.expand(Jf - sig * f - corr) == 0 and sp.expand(adf - pbf) == 0)
    tooth('V3.5 dropping the -1/8 term fails', sp.expand(Jf - sig * f) != 0)


# ------------------------------------------------------------------ V4 first-order least squares on a grid
def V4():
    print('--- V4 4D Fourier grid, first order')
    n, Lbox = 10, 2 * np.pi * 3
    k1 = 2 * np.pi * np.fft.fftfreq(n, d=Lbox / n)
    kk = np.array(np.meshgrid(k1, k1, k1, k1, indexing='ij'))      # (4,n,n,n,n)
    nz = (kk ** 2).sum(0) > 0
    allpass = dict(stat=0.0, conv=1e9, gauge=0.0, Fform=0.0, pure=0.0, hdep=1e9, lor=1e9)
    for seed in range(4):
        rng = np.random.default_rng(1000 + seed)
        Mr = rng.normal(size=(4, 4)); th = Mr - Mr.T
        if abs(np.linalg.det(th)) < 1e-2:
            th += np.array([[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]])
        Hm = rng.normal(size=(4, 4)); h = Hm @ Hm.T + 0.5 * np.eye(4)        # positive definite
        K = th.T @ h @ th
        env = np.exp(-(kk ** 2).sum(0) / 2.0)
        Ah = np.array([env * (rng.normal(size=kk.shape[1:]) + 1j * rng.normal(size=kk.shape[1:])) for _ in range(4)])
        Ah[:, ~nz] = 0

        def perp(Ah, K):
            kKk = np.einsum('a...,ab,b...->...', kk, K, kk)
            kKA = np.einsum('a...,ab,b...->...', kk, K, Ah)
            Gh = np.zeros_like(kKk, dtype=complex); Gh[nz] = (-1j * kKA[nz]) / kKk[nz]   # minimiser: d.K(dG - A)=0
            bh = 1j * kk * Gh - Ah                                                      # b = dG - A in Fourier
            return Gh, bh, kKk

        def Sval(bh, K):
            return np.einsum('a...,ab,b...->...', bh.conj(), K, bh).sum().real

        Gh, bh, kKk = perp(Ah, K)
        stat = np.abs(np.einsum('a...,ab,b...->...', kk, K, bh)).max()
        allpass['stat'] = max(allpass['stat'], stat)
        S0 = Sval(bh, K)
        for _ in range(5):
            eta = rng.normal(size=kk.shape[1:]) + 1j * rng.normal(size=kk.shape[1:]); eta[~nz] = 0
            for tt in (1e-3, 1e-1, 1.0):
                allpass['conv'] = min(allpass['conv'], Sval(bh + tt * 1j * kk * eta, K) - S0)
        lam = env * (rng.normal(size=kk.shape[1:]) + 1j * rng.normal(size=kk.shape[1:])); lam[~nz] = 0
        _, bh2, _ = perp(Ah + 1j * kk * lam, K)
        allpass['gauge'] = max(allpass['gauge'], np.abs(bh2 - bh).max())
        Fh = 1j * (kk[:, None] * Ah[None, :] - kk[None, :] * Ah[:, None])           # F_ab = i(k_a A_b - k_b A_a)
        KkF = np.einsum('ag,g...,ab...->b...', K, kk, Fh)
        Pform = np.zeros_like(Ah); Pform[:, nz] = (-1j * KkF[:, nz]) / kKk[nz]
        allpass['Fform'] = max(allpass['Fform'], np.abs(Pform + bh).max())        # Y - X = th b = -th P_perp A
        _, bhp, _ = perp(1j * kk * lam, K)
        allpass['pure'] = max(allpass['pure'], np.abs(bhp).max())
        Hm2 = rng.normal(size=(4, 4)); h2 = Hm2 @ Hm2.T + 0.5 * np.eye(4)
        _, bh_h2, _ = perp(Ah, th.T @ h2 @ th)
        allpass['hdep'] = min(allpass['hdep'], np.abs(bh_h2 - bh).max() / np.abs(bh).max())
        hl = np.diag([-1.0, 1.0, 1.0, 1.0]); Kl = th.T @ hl @ th
        kKl = np.einsum('a...,ab,b...->...', kk, Kl, kk)
        neg = (kKl < -1e-9) & nz
        eta = np.zeros(kk.shape[1:], dtype=complex); eta[neg] = 1.0
        allpass['lor'] = min(allpass['lor'], Sval(1j * kk * eta, Kl))
    ok('V4.1 stationarity d.K(dG - A) = 0 at the computed minimiser', allpass['stat'] < 1e-9, '%.1e' % allpass['stat'])
    ok('V4.2 strict minimum: S(G + t eta) - S(G) >= 0 (positive-definite h)', allpass['conv'] > -1e-8, 'min %.2e' % allpass['conv'])
    ok('V4.3 Y - X invariant under A -> A + d lambda', allpass['gauge'] < 1e-9, '%.1e' % allpass['gauge'])
    ok('V4.4 P_perp A = -i K k F / (k K k): depends on F only', allpass['Fform'] < 1e-9, '%.1e' % allpass['Fform'])
    ok('V4.5 pure gauge (constant commutator) -> Y = X', allpass['pure'] < 1e-9, '%.1e' % allpass['pure'])
    tooth('V4.6 another positive h gives another Y (selection depends on h)', allpass['hdep'] > 1e-2, 'min rel %.2e' % allpass['hdep'])
    tooth('V4.7 Lorentzian h: S unbounded below along dG with k.K.k<0', allpass['lor'] < 0, 'S=%.2e' % allpass['lor'])


if __name__ == '__main__':
    V1(); V2(); V3(); V4()
    npass = sum(r for _, r in RESULTS)
    print('SUMMARY %d/%d PASS' % (npass, len(RESULTS)))
    sys.exit(0 if npass == len(RESULTS) else 1)
