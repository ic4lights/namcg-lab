#!/usr/bin/env python3
"""Package 293 r2 checks (numerical; checks, not proofs).  Run from anywhere:
    python proposals/293-fund-selection-input/verify_293_r2.py
Writes nothing.  numpy/scipy only.  Supersedes verify_293.py (kept unchanged as the r1 record).

r2 changes (review-r1 m1):
  * Gaussian Weyl quadrature resolution raised (Gauss-Hermite n = 90 per axis, |k| cutoff 400) so that C5 holds at
    stretched affine maps; C5 asserted at 1e-9 (resolution-matched: a convergence check C5r compares n = 90 with
    n = 110 and requires the quadrature change to be below the asserted tolerance).
  * C6 witnesses are asserted: for f > 0 the spectrum of f(J) leaves [0, 1] (min eigenvalue < -1e-3) and
    ||f(J)^2 - (f^2)(J)|| > 1e-2 for the non-commuting tuple; the commuting control satisfies both claims' negations.
  * Two parameter sets: DEFAULT (r1 values) and OFF (gatekeeper's off-default set: seed 7177, N = 6, other
    Gaussian, M = boost(-1.1).[[0.7, 0.2], [0.1, -1.3]] with det M < 0, other c, q, theta_0 and f).
  * Teeth controls (each must FAIL the corresponding check, i.e. the check must fire on a wrong identity):
      T1 C1 with W = exp(i k.X) (no 1/2);  T5 C5 with the translation c dropped;  T7a C7a with b sign-flipped;
      T7b C7b support with the layer thickened only by |b|/2;  T6 C6 witnesses on a commuting tuple (must be absent).

Objects.  For self-adjoint N x N matrices X^mu acting on phi in M_N(C) (vec row-major):
    L_A = A (x) 1,  R_A = 1 (x) A^T,  J_mu = (L_{X^mu} + R_{X^mu})/2,
    f(J) = (2 pi)^{-d} int ftilde(k) exp(i k.J) dk,  exp(i k.J) phi = W_k phi W_k,  W_k = exp(i k.X/2).
Checks C1-C8 as in verify_293.py; see the header there.
"""
import numpy as np
from scipy.linalg import expm

OK = []


def rep(tag, name, ok, val):
    OK.append(ok)
    print('%-8s %-5s %-5s %s' % (tag, name, 'PASS' if ok else 'FAIL', val))


def L(A):
    return np.kron(A, np.eye(A.shape[0]))


def R(A):
    return np.kron(np.eye(A.shape[0]), A.T)


def Jtuple(X):
    return [(L(x) + R(x)) / 2 for x in X]


def expmh(H, t):
    """exp(i t H) for Hermitian H via eigh."""
    w, V = np.linalg.eigh(H)
    return (V * np.exp(1j * t * w)) @ V.conj().T


def weyl_gauss(Xt, m, P, n=90, kcut=400.0, half=True):
    """f(y) = exp(-(y-m).P.(y-m)/2), d = 2; returns f(J^{Xt}) by Gauss-Hermite quadrature in k."""
    N = Xt[0].shape[0]
    Sig = np.linalg.inv(P)
    Rc = np.linalg.cholesky(Sig)
    T = np.linalg.inv(Rc).T                           # k = T z  ->  k.Sig.k = z.z
    z, wz = np.polynomial.hermite_e.hermegauss(n)
    pref = 2 * np.pi / np.sqrt(np.linalg.det(P)) * abs(np.linalg.det(T)) / (2 * np.pi) ** 2
    out = np.zeros((N * N, N * N), complex)
    fac = 0.5 if half else 1.0
    for i in range(n):
        for j in range(n):
            w = wz[i] * wz[j]
            if w < 1e-300:
                continue
            k = T @ np.array([z[i], z[j]])
            if np.linalg.norm(k) > kcut:
                continue
            W = expmh(k[0] * Xt[0] + k[1] * Xt[1], fac)
            out += w * np.exp(-1j * k @ m) * (L(W) @ R(W))
    return pref * out


def run(tag, seed, N, m0, s, M, c, theta_scale, qv0, cvec, mf, sf, grid):
    rng = np.random.default_rng(seed)

    def herm(n_):
        A = rng.normal(size=(n_, n_)) + 1j * rng.normal(size=(n_, n_))
        return (A + A.conj().T) / 2

    d = 2
    X = [herm(N), herm(N)]
    J = Jtuple(X)
    comm = np.linalg.norm(J[0] @ J[1] - J[1] @ J[0])

    # C1 and teeth T1
    err, errT = 0.0, 0.0
    for _ in range(5):
        k = rng.normal(size=d) * 2
        kJ = sum(kk * jj for kk, jj in zip(k, J))
        lhs = expm(1j * kJ)
        W = expm(0.5j * (k[0] * X[0] + k[1] * X[1]))
        Wbad = expm(1j * (k[0] * X[0] + k[1] * X[1]))
        err = max(err, np.linalg.norm(lhs - L(W) @ R(W)))
        errT = max(errT, np.linalg.norm(lhs - L(Wbad) @ R(Wbad)))
    rep(tag, 'C1', err < 1e-10, 'max ||exp(ik.J) - L_W R_W|| = %.2e (||[J1,J2]|| = %.3f)' % (err, comm))
    rep(tag, 'T1', errT > 1e-2, 'teeth: W without 1/2 gives %.2e (must fire)' % errT)

    P0 = np.eye(2) / s ** 2

    # C2 commuting reduction
    Xc = [np.diag(rng.normal(size=N)), np.diag(rng.normal(size=N))]
    Fc = weyl_gauss(Xc, m0, P0)
    ev = [np.diag(j).real for j in Jtuple(Xc)]
    joint = np.diag(np.exp(-((ev[0] - m0[0]) ** 2 + (ev[1] - m0[1]) ** 2) / (2 * s ** 2)))
    e2 = np.linalg.norm(Fc - joint)
    rep(tag, 'C2', e2 < 1e-8, 'commuting tuple: ||Weyl - joint|| = %.2e' % e2)

    # C3 unitary covariance
    F = weyl_gauss(X, m0, P0)
    U = expm(1j * herm(N))
    FU = weyl_gauss([U @ x @ U.conj().T for x in X], m0, P0)
    AdU = np.kron(U, U.conj())
    e3 = np.linalg.norm(FU - AdU @ F @ AdU.conj().T)
    rep(tag, 'C3', e3 < 1e-8, '||f(J^{UXU*}) - Ad_U f(J^X) Ad_U*|| = %.2e' % e3)

    # C4 reality
    e4a = np.linalg.norm(F - F.conj().T)
    phi = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
    lhs = (F @ phi.conj().T.reshape(-1)).reshape(N, N)
    rhs = (F @ phi.reshape(-1)).reshape(N, N).conj().T
    e4b = np.linalg.norm(lhs - rhs)
    rep(tag, 'C4', e4a < 1e-8 and e4b < 1e-8, 'self-adjoint %.2e; dagger-commuting %.2e' % (e4a, e4b))

    # C5 affine covariance (no form), det M sign reported; teeth T5 drops the translation
    XM = [M[0, 0] * X[0] + M[0, 1] * X[1] + c[0] * np.eye(N), M[1, 0] * X[0] + M[1, 1] * X[1] + c[1] * np.eye(N)]
    lhs5 = weyl_gauss(XM, m0, P0)
    Pa = M.T @ P0 @ M
    rhs5 = weyl_gauss(X, np.linalg.solve(M, m0 - c), Pa)
    e5 = np.linalg.norm(lhs5 - rhs5)
    rep(tag, 'C5', e5 < 1e-9, '||f(J^{MX+c}) - (f o a)(J^X)|| = %.2e  (det M = %+.3f)' % (e5, np.linalg.det(M)))
    rhs5r = weyl_gauss(X, np.linalg.solve(M, m0 - c), Pa, n=110, kcut=500.0)
    e5r = np.linalg.norm(rhs5 - rhs5r)
    rep(tag, 'C5r', e5r < 1e-9, 'quadrature change n 90 -> 110, |k| cut 400 -> 500: %.2e (< tolerance)' % e5r)
    rhsT = weyl_gauss(X, np.linalg.solve(M, m0), Pa)
    eT5 = np.linalg.norm(lhs5 - rhsT)
    rep(tag, 'T5', eT5 > 1e-3, 'teeth: translation dropped gives %.2e (must fire)' % eT5)

    # C6 norm bound and asserted witnesses (non-commuting); T6 commuting control has neither witness
    nrm = np.linalg.norm(F, 2)
    spec = np.linalg.eigvalsh((F + F.conj().T) / 2)
    e6 = np.linalg.norm(F @ F - weyl_gauss(X, m0, 2 * P0))
    ok6 = nrm <= 1 + 1e-9 and spec.min() < -1e-3 and e6 > 1e-2
    rep(tag, 'C6', ok6, '||f(J)|| = %.4f <= 1; min eig %.4f < 0 (leaves range (0,1] of f); '
        '||f(J)^2-(f^2)(J)|| = %.3e > 0' % (nrm, spec.min(), e6))
    specc = np.linalg.eigvalsh((Fc + Fc.conj().T) / 2)
    e6c = np.linalg.norm(Fc @ Fc - weyl_gauss(Xc, m0, 2 * P0))
    rep(tag, 'T6', specc.min() > -1e-9 and e6c < 1e-8, 'commuting control: min eig %.2e >= 0, '
        '||f(J)^2-(f^2)(J)|| = %.2e (witnesses absent)' % (specc.min(), e6c))

    # C7 Duhamel derivative along (Jordan - Mult)_g on a 2-d grid, interior comparison; T7a sign-flipped b
    n = grid
    ys = np.arange(n) - (n - 1) / 2
    Y1, Y2 = np.meshgrid(ys, ys, indexing='ij')
    y1, y2 = Y1.reshape(-1), Y2.reshape(-1)
    dim = n * n
    theta0 = np.array([[0, 1.0], [-1.0, 0]]) * theta_scale
    bi = np.rint(theta0 @ qv0 / 2.0).astype(int)
    b = bi.astype(float)
    qv = np.linalg.solve(theta0, 2 * b)

    def shift(v):
        S = np.zeros((dim, dim))
        for i in range(n):
            for j in range(n):
                ii, jj = i + v[0], j + v[1]
                if 0 <= ii < n and 0 <= jj < n:
                    S[i * n + j, ii * n + jj] = 1.0
        return S

    Sp, Sm = shift(bi), shift(-bi)
    Eq = np.diag(np.exp(1j * (qv[0] * y1 + qv[1] * y2)))
    Vs = Eq @ (0.5 * (Sp + Sm) - np.eye(dim))

    def fgauss(a1, a2):
        return np.exp(-((a1 - mf[0]) ** 2 + (a2 - mf[1]) ** 2) / (2 * sf ** 2))

    def cgradf(a1, a2):
        return fgauss(a1, a2) * (-(cvec[0] * (a1 - mf[0]) + cvec[1] * (a2 - mf[1])) / sf ** 2)

    z, wz = np.polynomial.hermite_e.hermegauss(40)
    Dnum = np.zeros((dim, dim), complex)
    T0 = [np.diag(y1), np.diag(y2)]
    for i in range(len(z)):
        for j in range(len(z)):
            k = np.array([z[i], z[j]]) / sf
            if np.linalg.norm(k) > 12:
                continue
            w = wz[i] * wz[j] * np.exp(-1j * k @ mf) / (2 * np.pi)
            A0 = 1j * (k[0] * T0[0] + k[1] * T0[1])
            B = 1j * (k @ cvec) * Vs
            big = np.block([[A0, B], [np.zeros_like(A0), A0]])
            Dnum += w * expm(big)[:dim, dim:]
    uu, wu = np.polynomial.legendre.leggauss(30)
    uu, wu = (uu + 1) / 2, wu / 2

    def closed(cg, bb, Sp_, Sm_):
        Ip = sum(wk * cg(y1 + uk * bb[0], y2 + uk * bb[1]) for uk, wk in zip(uu, wu))
        Im = sum(wk * cg(y1 - uk * bb[0], y2 - uk * bb[1]) for uk, wk in zip(uu, wu))
        return Eq @ (0.5 * np.diag(Ip) @ Sp_ + 0.5 * np.diag(Im) @ Sm_ - np.diag(cg(y1, y2)))

    Dcf = closed(cgradf, b, Sp, Sm)
    inner = [(i * n + j) for i in range(n) for j in range(n)
             if abs(bi[0]) <= i < n - abs(bi[0]) and abs(bi[1]) <= j < n - abs(bi[1])]
    rel = np.abs(Dnum[inner] - Dcf[inner]).max() / np.abs(Dcf[inner]).max()
    rep(tag, 'C7a', rel < 1e-8, 'b = %s; Duhamel vs closed form, interior rows rel %.2e' % (bi.tolist(), rel))
    Dbad = closed(cgradf, -b, Sp, Sm)                   # wrong sign of b in I_pm
    relT = np.abs(Dnum[inner] - Dbad[inner]).max() / np.abs(Dcf[inner]).max()
    rep(tag, 'T7a', relT > 1e-3, 'teeth: b sign-flipped in I_pm gives rel %.2e (must fire)' % relT)

    # C7b support with a smooth step (1 on r < r1, 0 on r > r2); T7b layer thickened only by |b|/2
    r1, r2 = 0.28 * n, 0.43 * n
    rad = np.hypot(y1, y2)

    def step(rr):
        t = np.clip((rr - r1) / (r2 - r1), 0, 1)
        return 1 - t * t * (3 - 2 * t)

    def cgrad_step(a1, a2, hh=1e-5):
        g1 = (step(np.hypot(a1 + hh, a2)) - step(np.hypot(a1 - hh, a2))) / (2 * hh)
        g2 = (step(np.hypot(a1, a2 + hh)) - step(np.hypot(a1, a2 - hh))) / (2 * hh)
        return cvec[0] * g1 + cvec[1] * g2

    Dst = closed(cgrad_step, b, Sp, Sm)
    bn = np.linalg.norm(b)
    far = (rad < r1 - bn - 1e-9) | (rad > r2 + bn + 1e-9)
    mx_far = np.abs(Dst[far]).max() if far.any() else 0.0
    mx_near = np.abs(Dst[~far]).max()
    rep(tag, 'C7b', far.any() and mx_far < 1e-12 and mx_near > 1e-3,
        'step on [%.2f, %.2f], |b| = %.2f: off thickened layer %.1e, on it %.3f' % (r1, r2, bn, mx_far, mx_near))
    farT = (rad < r1 - bn / 2 - 1e-9) | (rad > r2 + bn / 2 + 1e-9)
    mxT = np.abs(Dst[farT]).max()
    rep(tag, 'T7b', mxT > 1e-4, 'teeth: layer thickened by |b|/2 only: max off it %.2e (must fire)' % mxT)

    # C8 plane-wave factor of (Jordan - Mult)_{e^{iq.y}} on e^{ik.y}
    ks = rng.normal(size=(1000, 2)) * 3
    fac = np.cos(ks @ (theta0 @ qv0 / 2)) - 1
    frac = (np.abs(fac) > 1e-6).mean()
    rep(tag, 'C8', frac > 0.99, 'fraction of random k with |cos(k.b)-1| > 1e-6: %.3f' % frac)


def boost(r):
    return np.array([[np.cosh(r), np.sinh(r)], [np.sinh(r), np.cosh(r)]])


run('DEFAULT', 293, 5, np.array([0.2, -0.1]), 0.9, boost(0.6), np.array([0.3, -0.25]),
    2.0, np.array([0.7, -0.4]), np.array([0.5 + 0.2j, -0.3 + 0.1j]), np.array([0.4, -0.3]), 1.6, 14)
run('OFF', 7177, 6, np.array([-0.35, 0.15]), 1.2, boost(-1.1) @ np.array([[0.7, 0.2], [0.1, -1.3]]),
    np.array([-0.4, 0.55]), 3.0, np.array([0.45, 0.9]), np.array([-0.2 + 0.6j, 0.45 - 0.15j]),
    np.array([-0.7, 0.5]), 1.3, 16)
print('ALL PASS' if all(OK) else 'SOME FAIL')
