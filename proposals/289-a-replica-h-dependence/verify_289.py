#!/usr/bin/env python3
"""Package 289 verification: h-dependence of the replica data of the Darboux-tuple cut.

Run from the repository root:
    python proposals/289-a-replica-h-dependence/verify_289.py
Parts
  A  finite-N exact: covariance of the background-gauge Gaussian kernel and of Fock-factorised entropies /
     Renyi-2 under joint transport; teeth (state-only transport changes data); first-order response depends on
     the generator only through its part that moves the cut projection; state-commuting generator gives zero.
  B  exact Moyal (sympy, polynomial symbols, 2 and 4 dimensions): [x,G]_* = i theta dG; [ad_G, J_s] = J_[G,s];
     (J - mult)_s = 0 for affine s and = -(1/8) theta theta d d s d d for s of degree <= 3; first-order chain for
     the raw and the dressed tuples: raw difference eps*J_{theta dchi}, dressed difference eps*(J-mult)_{theta dchi};
     teeth (the undressed formula fails for the dressed tuple, the dressed formula fails for the raw tuple).
  C  Fourier grid (4D): chi = G_h - G_h' with hat chi = -i u.hat A; divergence-free displacement s = theta0 dchi;
     d_1 s^1 on the slice x^1=0 nonzero for a time-shifted source; teeth (unshifted source -> 0 on the slice,
     h'=h -> 0); grid convergence; consistency with (P_K' - P_K)A = d chi.
  D  small-ball area: first variation of the area of the image of S^2 under I+eps M is (8 pi/3) tr M (quadrature),
     so the raw relabelling changes the area of a small slice ball by eps (8 pi r^2/3)(-d_1 s^1).
  E  scaling of the dressed remainder relative to the displacement at k ~ theta^{-1/2}: proportional to theta/l^2.
"""
import itertools
import math
import sys

import numpy as np
import sympy as sp
from scipy.linalg import expm, sqrtm

rng = np.random.default_rng(289)
FAIL = []


def check(name, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + name + ('  ' + info if info else ''))
    if not ok:
        FAIL.append(name)


# =====================================================================================================
# Part A: finite N
# =====================================================================================================
def herm_basis(N):
    B = []
    for i in range(N):
        E = np.zeros((N, N), complex); E[i, i] = 1; B.append(E)
    for i in range(N):
        for j in range(i + 1, N):
            E = np.zeros((N, N), complex); E[i, j] = E[j, i] = 1 / np.sqrt(2); B.append(E)
            E = np.zeros((N, N), complex); E[i, j] = 1j / np.sqrt(2); E[j, i] = -1j / np.sqrt(2); B.append(E)
    return B


def comm(a, b):
    return a @ b - b @ a


def action(Z, w):
    s = 0.0
    d = len(Z)
    for k in range(d):
        for l in range(d):
            c = comm(Z[k], Z[l])
            s += -0.25 * w[k] * w[l] * np.trace(c @ c).real
    return s


def total(X, a, w, m2):
    # kinetic action at X+a, background gauge term about X with weights w (xi=1), mass regulator m2
    Z = [X[k] + a[k] for k in range(len(X))]
    G = sum(w[l] * comm(X[l], a[l]) for l in range(len(X)))
    gt = 0.5 * np.trace(G.conj().T @ G).real
    ms = 0.5 * m2 * sum(np.trace(a[k] @ a[k]).real for k in range(len(X)))
    return action(Z, w) + gt + ms


def kernel(X, w, m2, B):
    """Hessian of the quadratic part of total(X, t a) in real coordinates (exact degree-4 extraction)."""
    d, nb = len(X), len(B)
    n = d * nb

    def vec2a(v):
        return [sum(v[k * nb + i] * B[i] for i in range(nb)) for k in range(d)]

    def q(v):
        a = vec2a(v)
        S = {t: total(X, [t * x for x in a], w, m2) for t in (-2, -1, 0, 1, 2)}
        return (16 * (S[1] + S[-1]) - (S[2] + S[-2]) - 30 * S[0]) / 24.0

    E = np.eye(n)
    qd = np.array([q(E[i]) for i in range(n)])
    H = np.zeros((n, n))
    for i in range(n):
        H[i, i] = 2 * qd[i]
        for j in range(i + 1, n):
            H[i, j] = H[j, i] = q(E[i] + E[j]) - qd[i] - qd[j]
    return H


def ad_matrix(U, B, d):
    nb = len(B)
    O1 = np.array([[np.trace(B[i].conj().T @ (U @ B[j] @ U.conj().T)).real for j in range(nb)] for i in range(nb)])
    return np.kron(np.eye(d), O1)


def cut_basis(Y, R, B, d):
    """Orthonormal real basis (in coordinates of B, all components) of the range of 1_R(J^Y), Y commuting."""
    N = Y[0].shape[0]
    # joint eigenbasis of commuting Y
    M = sum((k + 1.234) * Y[k] for k in range(len(Y)))
    ev, V = np.linalg.eigh(M)
    yv = np.array([[np.real(V[:, i].conj() @ Y[k] @ V[:, i]) for k in range(len(Y))] for i in range(N)])
    cols = []
    for i in range(N):
        for j in range(i, N):
            mid = 0.5 * (yv[i] + yv[j])
            if R(mid):
                if i == j:
                    E = np.zeros((N, N), complex); E[i, i] = 1; mats = [E]
                else:
                    E1 = np.zeros((N, N), complex); E1[i, j] = E1[j, i] = 1 / np.sqrt(2)
                    E2 = np.zeros((N, N), complex); E2[i, j] = 1j / np.sqrt(2); E2[j, i] = -1j / np.sqrt(2)
                    mats = [E1, E2]
                for E in mats:
                    F = V @ E @ V.conj().T
                    cols.append([np.trace(B[a].conj().T @ F).real for a in range(len(B))])
    C1 = np.array(cols).T
    return np.kron(np.eye(d), C1)


def data(H, Bc):
    """Ground state of 1/2 pi.pi + 1/2 a.H a; entropy and Renyi-2 of the restriction to span(Bc)."""
    Hs = 0.5 * (H + H.T)
    ev, W = np.linalg.eigh(Hs)
    assert ev.min() > 1e-8, ev.min()
    Xc = 0.5 * W @ np.diag(ev ** -0.5) @ W.T
    Pc = 0.5 * W @ np.diag(ev ** 0.5) @ W.T
    Xr = Bc.T @ Xc @ Bc
    Pr = Bc.T @ Pc @ Bc
    nu = np.sqrt(np.clip(np.linalg.eigvals(Xr @ Pr).real, 0.25, None))
    S = 0.0
    for v in nu:
        if v - 0.5 > 1e-13:
            S += (v + 0.5) * np.log(v + 0.5) - (v - 0.5) * np.log(v - 0.5)
    R2 = float(np.sum(np.log(2 * nu)))
    return S, R2


def randh(N, scale=1.0):
    A = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
    return scale * (A + A.conj().T) / 2


def randU(N):
    return expm(1j * randh(N))


def partA():
    print('--- Part A: finite N (exact covariance, first-order response) ---')
    for (N, d, wsig) in [(3, 2, (1, 1)), (3, 4, (1, 1, 1, 1)), (4, 2, (1, 2))]:
        w = np.array(wsig, float)
        B = herm_basis(N)
        X = [randh(N, 0.6) for _ in range(d)]
        # mass regulator chosen once per configuration so that the kernel is positive (covariant: m2 * identity)
        H0 = kernel(X, w, 0.0, B)
        m2 = 1.0 + max(0.0, -np.linalg.eigvalsh(0.5 * (H0 + H0.T)).min())
        # commuting cut tuple Y (two coordinates) in a random basis
        V = randU(N)
        Y = [V @ np.diag(rng.normal(size=N)) @ V.conj().T for _ in range(2)]
        R = lambda m: (m[0] > -0.3) and (m[1] < 0.8)
        H = kernel(X, w, m2, B)
        U = randU(N)
        O = ad_matrix(U, B, d)
        XU = [U @ x @ U.conj().T for x in X]
        YU = [U @ y @ U.conj().T for y in Y]
        HU = kernel(XU, w, m2, B)
        e1 = np.abs(HU - O @ H @ O.T).max()
        check('A1 N=%d d=%d w=%s: kernel covariance K[UXU*] = Ad_U K[X] Ad_U*' % (N, d, wsig), e1 < 1e-9, 'maxdiff %.2e' % e1)
        Bc = cut_basis(Y, R, B, d)
        BcU = cut_basis(YU, R, B, d)
        # BcU spans O Bc
        span = np.abs(BcU @ BcU.T - (O @ Bc) @ (O @ Bc).T).max()
        check('A2a N=%d d=%d: cut projection of UYU* = Ad_U (cut projection of Y)' % (N, d), span < 1e-10, '%.2e' % span)
        S0, R0 = data(H, Bc)
        S1, R1 = data(HU, BcU)
        check('A2b N=%d d=%d: data invariant under joint transport (S, Renyi-2)' % (N, d),
              abs(S1 - S0) < 1e-8 and abs(R1 - R0) < 1e-8, 'S %.10f vs %.10f; R2 %.10f vs %.10f' % (S0, S1, R0, R1))
        S2, R2 = data(HU, Bc)
        check('A3 N=%d d=%d (teeth): transporting the state alone changes the data' % (N, d),
              abs(S2 - S0) > 1e-4, 'S %.6f vs %.6f' % (S0, S2))
        # first order: generator g commuting with Y (diagonal in Y's eigenbasis) vs generic
        gY = V @ np.diag(rng.normal(size=N)) @ V.conj().T
        gO = randh(N)
        dt = 1e-4

        def fprime(g):
            Sp = data(kernel([expm(1j * dt * g) @ x @ expm(-1j * dt * g) for x in X], w, m2, B), Bc)[0]
            Sm = data(kernel([expm(-1j * dt * g) @ x @ expm(1j * dt * g) for x in X], w, m2, B), Bc)[0]
            return (Sp - Sm) / (2 * dt)

        fY = fprime(gY); fO = fprime(gO); fS = fprime(gY + gO)
        check('A4a N=%d d=%d: generator commuting with the cut tuple gives zero first-order response' % (N, d),
              abs(fY) < 1e-6, '%.2e' % fY)
        check('A4b N=%d d=%d (teeth): generic generator gives nonzero response' % (N, d), abs(fO) > 1e-3, '%.4e' % fO)
        check('A4c N=%d d=%d: response depends only on the part that moves the cut (additivity)' % (N, d),
              abs(fS - fY - fO) < 1e-5, '%.2e' % (fS - fY - fO))
        # finite transport by e^{itg}, g commuting with Y: exact invariance at finite t
        Ug = expm(1j * 0.7 * gY)
        Sg = data(kernel([Ug @ x @ Ug.conj().T for x in X], w, m2, B), Bc)[0]
        check('A4d N=%d d=%d: finite transport of the state by a cut-commuting unitary leaves data unchanged' % (N, d),
              abs(Sg - S0) < 1e-8, '%.2e' % (Sg - S0))
    # state-commuting generator: X_k = x_k (x) 1_2, g = 1 (x) s, cut generic
    N, d, w = 4, 2, np.array([1.0, 1.0])
    B = herm_basis(N)
    xs = [randh(2, 0.7) for _ in range(d)]
    X = [np.kron(x, np.eye(2)) for x in xs]
    g = np.kron(np.eye(2), np.array([[1, 0.3 - 0.2j], [0.3 + 0.2j, -1]]))
    V = randU(N)
    Y = [V @ np.diag([-1.5, -0.5, 0.4, 1.3]) @ V.conj().T, V @ np.diag(rng.normal(size=N)) @ V.conj().T]
    Bc = cut_basis(Y, lambda m: m[0] > 0.0, B, d)
    check('A5 setup: the cut is a proper nonzero subspace', 0 < Bc.shape[1] < d * N * N, 'dim %d of %d' % (Bc.shape[1], d * N * N))
    H = kernel(X, w, 3.0, B)
    S0 = data(H, Bc)[0]
    Ug = expm(1j * 0.9 * g)
    Sg = data(kernel([Ug @ x @ Ug.conj().T for x in X], w, 3.0, B), Bc)[0]
    check('A5: generator commuting with every X_k leaves the data unchanged (state invariant)', abs(Sg - S0) < 1e-8,
          '%.2e' % (Sg - S0))
    gY = [Ug @ y @ Ug.conj().T for y in Y]
    moved = np.abs(cut_basis(gY, lambda m: m[0] > 0.0, B, d) @ cut_basis(gY, lambda m: m[0] > 0.0, B, d).T
                   - Bc @ Bc.T).max()
    check('A5 (teeth): the same unitary moves the cut projection', moved > 1e-3, '%.3f' % moved)


# =====================================================================================================
# Part B: exact Moyal
# =====================================================================================================
def make_moyal(dim):
    y = sp.symbols('y0:%d' % dim, real=True)
    t1, t2 = sp.symbols('theta1 theta2', positive=True)
    th = sp.zeros(dim, dim)
    th[0, 1], th[1, 0] = t1, -t1
    if dim == 4:
        th[2, 3], th[3, 2] = t2, -t2
    pairs = [(a, b, th[a, b]) for a in range(dim) for b in range(dim) if th[a, b] != 0]

    def star(f, g, nmax=8):
        res = f * g
        terms = [(f, g)]
        for n in range(1, nmax + 1):
            new = []
            for (F, G) in terms:
                for (a, b, c) in pairs:
                    dF = sp.diff(F, y[a]); dG = sp.diff(G, y[b])
                    if dF != 0 and dG != 0:
                        new.append((c * dF, dG))
            if not new:
                break
            terms = new
            res += (sp.I / 2) ** n / sp.factorial(n) * sum(F * G for F, G in terms)
        return sp.expand(res)

    def tdg(G):  # (theta d G)^mu = theta^{mu a} d_a G
        return [sp.expand(sum(th[mu, a] * sp.diff(G, y[a]) for a in range(dim))) for mu in range(dim)]

    return y, th, star, tdg


def rpoly(y, deg, seed):
    r = np.random.default_rng(seed)
    monos = [m for m in itertools.product(range(deg + 1), repeat=len(y)) if sum(m) <= deg]
    return sp.expand(sum(sp.Rational(int(r.integers(-3, 4)), int(r.integers(1, 4))) *
                         sp.prod([y[i] ** m[i] for i in range(len(y))]) for m in monos))


def partB():
    print('--- Part B: exact Moyal identities (polynomial symbols) ---')
    eps = sp.symbols('epsilon')
    for dim in (2, 4):
        y, th, star, tdg = make_moyal(dim)
        cm = lambda f, g: sp.expand(star(f, g) - star(g, f))
        J = lambda s, f: sp.expand((star(s, f) + star(f, s)) / 2)
        dg = 3 if dim == 4 else 4
        G = rpoly(y, dg, 11 + dim); s = rpoly(y, 3, 12 + dim); f = rpoly(y, 3 if dim == 4 else 4, 13 + dim)
        ok = all(sp.simplify(cm(y[mu], G) - sp.I * tdg(G)[mu]) == 0 for mu in range(dim))
        check('B1 dim=%d: [x^mu, G]_* = i theta^{mu a} d_a G' % dim, ok)
        lhs = sp.expand(cm(G, J(s, f)) - J(s, cm(G, f)))
        rhs = J(cm(G, s), f)
        check('B2 dim=%d: [ad_G, J_s] = J_{[G,s]_*}' % dim, sp.expand(lhs - rhs) == 0)
        # teeth for B2: mult in place of J fails? [ad_G, mult_s] != mult_{[G,s]}
        lhs2 = sp.expand(cm(G, s * f) - s * cm(G, f))
        check('B2 dim=%d (teeth): [ad_G, mult_s] != mult_{[G,s]_*} for polynomial G of degree >2' % dim,
              sp.expand(lhs2 - cm(G, s) * f) != 0)
        aff = rpoly(y, 1, 21 + dim)
        check('B3a dim=%d: (J - mult)_s = 0 for affine s' % dim, sp.expand(J(aff, f) - aff * f) == 0)

        def second(s, f):
            return sp.expand(-sp.Rational(1, 8) * sum(th[a, b] * th[c, e] * sp.diff(s, y[a], y[c]) * sp.diff(f, y[b], y[e])
                                                      for a in range(dim) for b in range(dim)
                                                      for c in range(dim) for e in range(dim)))
        for deg in (2, 3):
            sq = rpoly(y, deg, 30 + deg + dim)
            check('B3b dim=%d: (J - mult)_s = -(1/8) th th dd s dd f exactly, deg s = %d' % (dim, deg),
                  sp.expand(J(sq, f) - sq * f - second(sq, f)) == 0)
        if dim == 2:
            s4 = rpoly(y, 4, 77)
            f4 = rpoly(y, 4, 78)
            check('B3c dim=2 (teeth): degree-4 s has a fourth-order Moyal term beyond the second',
                  sp.expand(J(s4, f4) - s4 * f4 - second(s4, f4)) != 0)
        # first-order chain
        Gh = rpoly(y, 3, 41 + dim); Gp = rpoly(y, 3, 42 + dim)
        A = [rpoly(y, 2, 50 + 3 * mu + dim) for mu in range(dim)]
        tA = [sp.expand(sum(th[mu, a] * A[a] for a in range(dim))) for mu in range(dim)]
        ft = rpoly(y, 2, 60 + dim)

        def trunc(e):
            e = sp.expand(e)
            return sp.expand(e.subs(eps, 0) + eps * sp.diff(e, eps).subs(eps, 0))

        def Ad(Gs, F):
            return sp.expand(F + sp.I * eps * cm(Gs, F))

        def Adinv(Gs, F):
            return sp.expand(F - sp.I * eps * cm(Gs, F))

        def dressed(Gs, mu):
            sig = sp.expand(y[mu] + eps * (tA[mu] - tdg(Gs)[mu]))
            return trunc(Ad(Gs, sp.expand(sig * Adinv(Gs, ft))))

        def raw(Gs, mu):
            return trunc(Ad(Gs, J(y[mu], Adinv(Gs, ft))))

        chi = sp.expand(Gh - Gp)
        ok_d = ok_r = ok_form = ok_198 = True
        for mu in range(dim):
            Dh, Dp = dressed(Gh, mu), dressed(Gp, mu)
            Rh, Rp = raw(Gh, mu), raw(Gp, mu)
            sc = tdg(chi)[mu]
            form = sp.expand((y[mu] + eps * tA[mu]) * ft + eps * (J(tdg(Gh)[mu], ft) - tdg(Gh)[mu] * ft))
            ok_form &= sp.expand(Dh - form) == 0
            ok_d &= sp.expand(Dh - Dp - eps * (J(sc, ft) - sc * ft)) == 0
            ok_r &= sp.expand(Rh - Rp - eps * J(sc, ft)) == 0
            # 198: J'_h - J^X = eps (mult - J)_{theta P_K A}, P_K A = A - dG_h
            sP = sp.expand(tA[mu] - tdg(Gh)[mu])
            JX = J(sp.expand(y[mu] + eps * tA[mu]), ft)
            ok_198 &= sp.expand(Dh - JX - eps * (sP * ft - J(sP, ft))) == 0
        check('B4a dim=%d: dressed tuple J\'_h = mult(x + eps theta A) + eps (J - mult)_{theta dG_h} + O(eps^2)' % dim, ok_form)
        check('B4b dim=%d: J\'_h - J\'_h\' = eps (J - mult)_{theta d chi} + O(eps^2), chi = G_h - G_h\'' % dim, ok_d)
        check('B4c dim=%d: raw J^{Y_h} - J^{Y_h\'} = eps J_{theta d chi} + O(eps^2)' % dim, ok_r)
        check('B4d dim=%d: consistent with the recorded J\'-J^X = eps (mult - J)_{theta P_K A}' % dim, ok_198)
        mu = 0
        sc = tdg(chi)[mu]
        t1 = sp.expand(dressed(Gh, mu) - dressed(Gp, mu) - eps * J(sc, ft)) != 0
        t2 = sp.expand(raw(Gh, mu) - raw(Gp, mu) - eps * (J(sc, ft) - sc * ft)) != 0
        check('B4e dim=%d (teeth): raw formula fails for the dressed tuple and vice versa' % dim, t1 and t2)


# =====================================================================================================
# Part C: Fourier grid
# =====================================================================================================
TH = np.zeros((4, 4)); TH[0, 1], TH[1, 0], TH[2, 3], TH[3, 2] = 1.0, -1.0, 1.0, -1.0


def chi_field(n, L, c, hp, comp=0, h=np.eye(4)):
    x1 = (np.arange(n) - n // 2) * (L / n)
    k1 = 2 * np.pi * np.fft.fftfreq(n, d=L / n)
    X = np.meshgrid(*([x1] * 4), indexing='ij')
    Kg = np.meshgrid(*([k1] * 4), indexing='ij')
    A = [np.zeros((n,) * 4) for _ in range(4)]
    A[comp] = np.exp(-sum((X[i] - c[i]) ** 2 for i in range(4)) / 2)
    Ah = [np.fft.fftn(np.fft.ifftshift(a)) for a in A]
    K = TH.T @ h @ TH
    Kp = TH.T @ hp @ TH
    kKk = sum(K[a, b] * Kg[a] * Kg[b] for a in range(4) for b in range(4))
    kKpk = sum(Kp[a, b] * Kg[a] * Kg[b] for a in range(4) for b in range(4))
    zero = kKk == 0
    kKk[zero] = 1; kKpk[zero] = 1
    u = [sum(K[a, b] * Kg[b] for b in range(4)) / kKk - sum(Kp[a, b] * Kg[b] for b in range(4)) / kKpk
         for a in range(4)]
    for a in range(4):
        u[a][zero] = 0
    chih = -1j * sum(u[a] * Ah[a] for a in range(4))
    # (P_K A) and (P_K' A) in Fourier: A - k (k.K A)/(k.K k)
    PK = [Ah[b] - Kg[b] * sum(Kg[a] * K[a, g] * Ah[g] for a in range(4) for g in range(4)) / kKk for b in range(4)]
    PKp = [Ah[b] - Kg[b] * sum(Kg[a] * Kp[a, g] * Ah[g] for a in range(4) for g in range(4)) / kKpk for b in range(4)]
    for b in range(4):
        PK[b][zero] = Ah[b][zero]; PKp[b][zero] = Ah[b][zero]
    return x1, Kg, chih, PK, PKp, K, Kp


def back(fh):
    return np.fft.fftshift(np.fft.ifftn(fh))


def partC():
    print('--- Part C: Fourier grid, theta0^{01}=theta0^{23}=1, h=delta, h\'=diag(2,1,1,1) ---')
    hp = np.diag([2.0, 1, 1, 1])
    res = {}
    for n in (24, 32, 40):
        x1, Kg, chih, PK, PKp, K, Kp = chi_field(n, 14.0, (0.0, 0.5, 0.0, 0.0), hp)
        if n == 32:
            check('C0: K = 1 and K\' = diag(1,2,1,1)', np.allclose(K, np.eye(4)) and np.allclose(Kp, np.diag([1, 2, 1, 1])))
            # consistency: (P_K' - P_K) A = d chi
            err = max(np.abs(PKp[b] - PK[b] - 1j * Kg[b] * chih).max() for b in range(4))
            check('C1: (P_K\' - P_K)A = d chi with hat chi = -i u.hat A', err < 1e-12, '%.2e' % err)
            # s^mu = theta^{mu a} d_a chi ; divergence
            sh = [sum(TH[mu, a] * 1j * Kg[a] * chih for a in range(4)) for mu in range(4)]
            div = back(sum(1j * Kg[mu] * sh[mu] for mu in range(4)))
            ref = np.abs(back(1j * Kg[1] * sh[1])).max()
            check('C2: s = theta0 d chi is divergence free', np.abs(div).max() < 1e-12 * max(ref, 1), '%.2e (scale %.2e)' % (np.abs(div).max(), ref))
        d1s1 = back(1j * Kg[1] * sum(TH[1, a] * 1j * Kg[a] * chih for a in range(4))).real
        o = n // 2
        res[n] = d1s1[o, o, o, o]
        if n == 32:
            slab = d1s1[:, o, :, :]
            check('C3: d_1 s^1 on the slice x^1=0 is nonzero (time-shifted source)', np.abs(slab).max() > 1e-3,
                  'max %.4e; at origin %.6f' % (np.abs(slab).max(), res[n]))
    conv = abs(res[40] - res[32])
    check('C4: grid convergence of d_1 s^1 at the origin (n=24,32,40)', conv < 1e-3 * max(abs(res[40]), 1e-6) + 1e-6,
          ' '.join('%d:%.8f' % (k, v) for k, v in res.items()))
    # teeth: unshifted source -> d_1 s^1 vanishes on the slice (odd in x^1); h' = h -> chi = 0
    x1, Kg, chih, *_ = chi_field(32, 14.0, (0.0, 0.0, 0.0, 0.0), hp)
    d1s1 = back(1j * Kg[1] * sum(TH[1, a] * 1j * Kg[a] * chih for a in range(4))).real
    check('C5 (teeth): unshifted source gives d_1 s^1 = 0 on the slice x^1=0', np.abs(d1s1[:, 16, :, :]).max() < 1e-10,
          '%.2e' % np.abs(d1s1[:, 16, :, :]).max())
    x1, Kg, chih, *_ = chi_field(32, 14.0, (0.0, 0.5, 0.0, 0.0), np.eye(4))
    check('C6 (teeth): h\' = h gives chi = 0', np.abs(chih).max() < 1e-12)
    x1, Kg, chih, *_ = chi_field(32, 14.0, (0.0, 0.5, 0.0, 0.0), 3.0 * np.eye(4))
    check('C7 (teeth): h\' = 3h gives chi = 0 (scale invariance)', np.abs(chih).max() < 1e-12)
    # other component and other pair of weights: still nonzero
    x1, Kg, chih, *_ = chi_field(32, 14.0, (0.3, 0.5, -0.2, 0.1), np.diag([1.0, 1, 1.5, 1]), comp=2)
    d1s1 = back(1j * Kg[1] * sum(TH[1, a] * 1j * Kg[a] * chih for a in range(4))).real
    check('C8: other source component and weights also give nonzero d_1 s^1 on the slice',
          np.abs(d1s1[:, 16, :, :]).max() > 1e-4, '%.4e' % np.abs(d1s1[:, 16, :, :]).max())
    return res[40]


# =====================================================================================================
# Part D: small-ball area first variation
# =====================================================================================================
def area_image(M, eps, nt=400, nph=800):
    th = (np.arange(nt) + 0.5) * np.pi / nt
    ph = (np.arange(nph) + 0.5) * 2 * np.pi / nph
    T, P = np.meshgrid(th, ph, indexing='ij')
    def r(T, P):
        x = np.stack([np.sin(T) * np.cos(P), np.sin(T) * np.sin(P), np.cos(T)])
        return np.einsum('ij,j...->i...', np.eye(3) + eps * M, x)
    dT = np.stack([np.cos(T) * np.cos(P), np.cos(T) * np.sin(P), -np.sin(T)])
    dP = np.stack([-np.sin(T) * np.sin(P), np.sin(T) * np.cos(P), np.zeros_like(T)])
    F = np.eye(3) + eps * M
    a = np.einsum('ij,j...->i...', F, dT); b = np.einsum('ij,j...->i...', F, dP)
    cr = np.cross(a, b, axis=0)
    return np.sum(np.linalg.norm(cr, axis=0)) * (np.pi / nt) * (2 * np.pi / nph)


def partD(d1s1):
    print('--- Part D: first variation of the area of a small slice ball ---')
    for trial in range(3):
        M = rng.normal(size=(3, 3))
        e = 1e-5
        slope = (area_image(M, e) - area_image(M, -e)) / (2 * e)
        pred = 8 * np.pi / 3 * np.trace(M)
        check('D1 trial %d: dA/deps = (8 pi/3) tr M' % trial, abs(slope - pred) < 1e-4 * (1 + abs(pred)),
              '%.6f vs %.6f' % (slope, pred))
    Mt = rng.normal(size=(3, 3)); Mt -= np.trace(Mt) / 3 * np.eye(3)
    e = 1e-5
    slope = (area_image(Mt, e) - area_image(Mt, -e)) / (2 * e)
    check('D2 (teeth): traceless slice Jacobian gives zero first variation', abs(slope) < 1e-4, '%.2e' % slope)
    print('INFO small-ball raw relabelling: dA/(eps r^2) = (8 pi/3)(-d_1 s^1) = %.6f at the origin' % (8 * np.pi / 3 * (-d1s1)))


# =====================================================================================================
# Part E: scaling of the dressed remainder
# =====================================================================================================
def partE():
    print('--- Part E: dressed remainder / displacement at k ~ theta^{-1/2} scales as theta/l^2 ---')
    ratios = []
    ells = [2.0, 4.0, 8.0, 16.0]
    th = 1.0
    for l in ells:
        x = np.linspace(-6 * l, 6 * l, 20001)
        s = np.exp(-x ** 2 / (2 * l ** 2))
        d2 = np.gradient(np.gradient(s, x), x)
        ratios.append((th ** 2 * np.abs(d2).max() / 8 * (1 / th)) / np.abs(s).max())
    sl = np.polyfit(np.log(ells), np.log(ratios), 1)[0]
    check('E1: log-log slope of remainder/displacement vs l is -2', abs(sl + 2) < 1e-2, 'slope %.4f' % sl)


if __name__ == '__main__':
    partB()
    partA()
    v = partC()
    partD(v)
    partE()
    print('SUMMARY: %d failures' % len(FAIL) + ('' if not FAIL else ' ' + ', '.join(FAIL)))
    sys.exit(1 if FAIL else 0)
