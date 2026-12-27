#!/usr/bin/env python3
"""Package 288 verification: the Faddeev-Popov / measure structure and the Darboux-tuple selection.
Run from the repository root:  python proposals/288-a-fp-measure-selection/verify_288.py
Parts:
  P1  finite-N algebra (any signature): M_{Y,X}=h ad_Y ad_X, M - M^T = -ad_c, c = h[Y,X];
      symmetric <=> c = 0 <=> Y critical for S_h on the U(N) orbit; d^2/dt^2 S_h(e^{itg}Ye^{-itg}) = 2 Tr(g M g).
  P2  finite-dim gauge model (Myers fuzzy sphere, D=3): on-shell F-independence of Gamma_1, off-shell
      dependence, Nielsen identity dGamma = -Tr[G B M^{-1} dF], affine-in-s structure at O(eps^2),
      ghost factor alone quadratic in s at O(eps^2).
  P3  Darboux/Feynman cancellation identity: for R commuting with every ad_{x_k},
      sum_k Tr(R ad_{E_k} R ad_{[g,x_k]}) = Tr(R ad_{sum_k [x_k,E_k]} R ad_g); Noether kills it.
  P4  first-order on-shell condition in class (ii): Euclidean K>0 => F=0; Lorentzian cone has extra kernel.
  P5  Weyl-calculus tensor of the ghost factor: cutoff k.Kk<=L^2 gives (pi^2 L^2/4) h/sqrt(det h)/|det th|,
      prop. to h; other cutoff not prop. to h.
"""
import numpy as np
import scipy.linalg as sla
import sympy as sp

rng = np.random.default_rng(288)
NPASS = 0
NFAIL = 0


def check(name, ok, info=''):
    global NPASS, NFAIL
    if ok:
        NPASS += 1
    else:
        NFAIL += 1
    print('%s  %s  %s' % ('PASS' if ok else 'FAIL', name, info))


def herm_basis(N, traceless=False):
    B = []
    for i in range(N):
        E = np.zeros((N, N), complex); E[i, i] = 1; B.append(E)
    for i in range(N):
        for j in range(i + 1, N):
            E = np.zeros((N, N), complex); E[i, j] = E[j, i] = 1 / np.sqrt(2); B.append(E)
            E = np.zeros((N, N), complex); E[i, j] = 1j / np.sqrt(2); E[j, i] = -1j / np.sqrt(2); B.append(E)
    if traceless:
        V = np.array([b.reshape(-1) for b in B]).T  # N^2 x N^2
        I = np.eye(N).reshape(-1) / np.sqrt(N)
        # project out identity direction, orthonormalize (real inner product Re Tr(A B))
        Vr = np.vstack([V.real, V.imag])
        Ir = np.concatenate([I.real, I.imag])
        P = Vr - np.outer(Ir, Ir @ Vr)
        Q, Rr = np.linalg.qr(P)
        keep = np.abs(np.diag(Rr)) > 1e-10
        Q = Q[:, keep][:, :N * N - 1] if keep.sum() >= N * N - 1 else None
        # rebuild from SVD for robustness
        U, s, Wt = np.linalg.svd(P, full_matrices=False)
        Q = U[:, :N * N - 1]
        B = [(Q[:N * N, k] + 1j * Q[N * N:, k]).reshape(N, N) for k in range(N * N - 1)]
    return B


def vec(A, B):
    return np.array([np.trace(b @ A).real for b in B])


def opmat(f, B):
    """matrix of a real-linear map on Hermitian matrices in the orthonormal basis B (Tr pairing)."""
    return np.array([vec(f(b), B) for b in B]).T


def comm(a, b):
    return a @ b - b @ a


def rand_herm(N, s=1.0):
    A = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
    return s * (A + A.conj().T) / 2


def rand_sym_pd(D):
    A = rng.normal(size=(D, D))
    return A @ A.T + 0.5 * np.eye(D)


def conj_tuple(G, Y, t):
    U = sla.expm(1j * t * G)
    return [U @ y @ U.conj().T for y in Y]


# ----------------------------------------------------------------- P1
print('== P1 finite-N FP-operator symmetry and Hessian (any signature) ==')


def M_op(h, Y, X):
    D = len(Y)
    return lambda u: sum(h[m, n] * comm(Y[m], comm(X[n], u)) for m in range(D) for n in range(D))


def S_h(h, Y, X):
    D = len(Y)
    return sum(h[m, n] * np.trace((Y[m] - X[m]) @ (Y[n] - X[n])).real for m in range(D) for n in range(D))


def cvec(h, Y, X):
    D = len(Y)
    return sum(h[m, n] * comm(Y[m], X[n]) for m in range(D) for n in range(D))


def flow_to_critical(h, Y, X, B, steps=4000, tol=1e-12):
    """gradient descent on the U(N) orbit, then Newton steps with the quadratic model
    S(e^{ig}Ye^{-ig}) = S - 2i Tr(g c) + Tr(g M g) + ...  (c = h[Y,X], M = M_{Y,X})."""
    Y = [y.copy() for y in Y]
    nrm = max(np.linalg.norm(y) for y in Y + X)
    tau = 0.02 / (nrm ** 2 * np.abs(h).sum())
    it = 0
    from scipy.optimize import minimize
    Ystart = [y.copy() for y in Y]
    for it in range(3):
        fobj = lambda v: S_h(h, conj_tuple(sum(c_ * b for c_, b in zip(v, B)), Ystart, 1.0), X)
        res = minimize(fobj, np.zeros(len(B)), method='BFGS', options={'gtol': 1e-9, 'maxiter': 5000})
        Y = conj_tuple(sum(c_ * b for c_, b in zip(res.x, B)), Ystart, 1.0)
        Ystart = Y
    for k in range(60):
        c = cvec(h, Y, X)
        if np.linalg.norm(c) < tol:
            return Y, it + k
        gam = np.array([(-2j * np.trace(b @ c)).real for b in B])
        Mm = opmat(M_op(h, Y, X), B)
        Hs = Mm + Mm.T
        gv = -np.linalg.lstsq(Hs, gam, rcond=1e-10)[0]
        S0 = S_h(h, Y, X)
        st = 1.0
        while st > 1e-6:
            Yn = conj_tuple(sum(v * b for v, b in zip(gv, B)), Y, st)
            if S_h(h, Yn, X) <= S0 + 1e-12 * max(1, abs(S0)):
                break
            st /= 2
        Y = Yn
    return Y, it + 60


for N in (3, 4):
    B = herm_basis(N)
    for sig, hname in ((None, 'random PD h'), ('eta', 'eta=diag(-1,1,1,1)'), ('delta', 'delta')):
        D = 4
        h = rand_sym_pd(D) if sig is None else (np.diag([-1., 1, 1, 1]) if sig == 'eta' else np.eye(D))
        X = [rand_herm(N) for _ in range(D)]
        Y0 = [rand_herm(N) for _ in range(D)]
        # (a) M - M^T = -ad_c at a generic (non-critical) pair
        Mm = opmat(M_op(h, Y0, X), B)
        c = cvec(h, Y0, X)
        adc = opmat(lambda u: comm(c, u), B)
        err = min(np.abs(Mm - Mm.T + adc).max(), np.abs(Mm - Mm.T - adc).max())
        sgn = '-' if np.abs(Mm - Mm.T + adc).max() < np.abs(Mm - Mm.T - adc).max() else '+'
        check('P1a N=%d %s: M - M^T = %sad_c exactly' % (N, hname, sgn), err < 1e-10, 'err=%.1e' % err)
        asym0 = np.abs(Mm - Mm.T).max() / np.abs(Mm).max()
        check('P1a-teeth N=%d %s: generic Y not critical, M asymmetric' % (N, hname), asym0 > 1e-2,
              'rel asym=%.2e |c|=%.2e' % (asym0, np.linalg.norm(c)))
        # (b) second derivative along e^{itg} equals 2 Tr(g M g) at generic Y
        g = rand_herm(N)
        dt = 1e-3
        Sp, S0, Sm = (S_h(h, conj_tuple(g, Y0, t), X) for t in (dt, 0, -dt))
        d2 = (Sp - 2 * S0 + Sm) / dt ** 2
        gv = vec(g, B)
        q = 2 * gv @ Mm @ gv
        check('P1b N=%d %s: d2 S_h/dt2 = 2 Tr(g M_{Y,X} g) (generic Y)' % (N, hname),
              abs(d2 - q) < 1e-4 * max(1, abs(q)), 'd2=%.6f 2<g,Mg>=%.6f' % (d2, q))
        MYY = opmat(M_op(h, Y0, Y0), B)
        q2 = 2 * gv @ MYY @ gv
        check('P1b-teeth N=%d %s: ghost operator of Y alone does not give it' % (N, hname),
              abs(d2 - q2) > 1e-2 * max(1, abs(d2)), '2<g,M_YY g>=%.4f' % q2)
        # (c) flow to a critical point: c=0, M symmetric, Hessian at crit is 2M, PSD at a minimum
        Yc, its = flow_to_critical(h, Y0, X, B)
        cc = cvec(h, Yc, X)
        Mc = opmat(M_op(h, Yc, X), B)
        asym = np.abs(Mc - Mc.T).max() / np.abs(Mc).max()
        check('P1c N=%d %s: critical point reached (|h[Y,X]|<1e-11) and M symmetric' % (N, hname),
              np.linalg.norm(cc) < 1e-11 and asym < 1e-10, 'iters=%d rel asym=%.1e' % (its, asym))
        # Hessian by finite differences in the tangent basis u_i = basis elements
        n = len(B)
        Hs = np.zeros((n, n))
        e = 2e-3
        S00 = S_h(h, Yc, X)
        for i in range(n):
            for j in range(i, n):
                gij = lambda a, b: S_h(h, conj_tuple(a * B[i] + b * B[j], Yc, 1.0), X)
                Hs[i, j] = Hs[j, i] = (gij(e, e) - gij(e, -e) - gij(-e, e) + gij(-e, -e)) / (4 * e * e)
        herr = np.abs(Hs - 2 * Mc).max() / np.abs(Mc).max()
        check('P1c N=%d %s: Hessian of S_h on the orbit at the critical point = 2 M_{Y,X}' % (N, hname),
              herr < 1e-4, 'rel err=%.1e' % herr)
        ev = np.linalg.eigvalsh((Mc + Mc.T) / 2)
        check('P1c N=%d %s: M >= 0 at the minimum reached by descent' % (N, hname), ev.min() > -1e-8,
              'min eig=%.2e (zero modes = stabiliser)' % ev.min())

# ----------------------------------------------------------------- P2
print('== P2 finite-dim gauge model: on-shell independence, Nielsen identity, O(eps^2) structure ==')
kappa = 1.0


def su2_irrep(N):
    j = (N - 1) / 2
    m = np.arange(j, -j - 1, -1)
    Jz = np.diag(m).astype(complex)
    Jp = np.zeros((N, N), complex)
    for k in range(1, N):
        Jp[k - 1, k] = np.sqrt(j * (j + 1) - m[k] * (m[k] + 1))
    Jx = (Jp + Jp.conj().T) / 2
    Jy = (Jp - Jp.conj().T) / (2j)
    return [Jx, Jy, Jz]


EPS3 = np.zeros((3, 3, 3))
for a, b, c_ in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
    EPS3[a, b, c_] = 1
    EPS3[a, c_, b] = -1


def action(X):
    s = 0.0
    for a in range(3):
        for b in range(3):
            cab = comm(X[a], X[b])
            s += -0.25 * np.trace(cab @ cab).real
    for a in range(3):
        for b in range(3):
            for c_ in range(3):
                if EPS3[a, b, c_]:
                    s += (2j * kappa / 3 * EPS3[a, b, c_] * np.trace(X[a] @ X[b] @ X[c_])).real
    return s


def eom(X):
    return [sum(comm(X[b], comm(X[b], X[a])) for b in range(3))
            + 1j * kappa * sum(EPS3[a, b, c_] * comm(X[b], X[c_]) for b in range(3) for c_ in range(3))
            for a in range(3)]


def deom(X, A):
    out = []
    for a in range(3):
        t = sum(comm(A[b], comm(X[b], X[a])) + comm(X[b], comm(A[b], X[a])) + comm(X[b], comm(X[b], A[a]))
                for b in range(3))
        t = t + 1j * kappa * sum(EPS3[a, b, c_] * (comm(A[b], X[c_]) + comm(X[b], A[c_]))
                                 for b in range(3) for c_ in range(3))
        out.append(t)
    return out


N = 3
Bt = herm_basis(N, traceless=True)
m = len(Bt)
n = 3 * m


def tvec(T):
    return np.concatenate([vec(t, Bt) for t in T])


def tmat(v):
    return [sum(v[k * m + i] * Bt[i] for i in range(m)) for k in range(3)]


def hess(X):
    return np.array([tvec(deom(X, tmat(e))) for e in np.eye(n)]).T


def Tmap(X):
    return np.array([tvec([1j * comm(x, b) for x in X]) for b in Bt]).T   # n x m


def Fmap(h, Y):
    return np.array([vec(-1j * sum(h[p, q] * comm(Y[p], tmat(e)[q]) for p in range(3) for q in range(3)), Bt)
                     for e in np.eye(n)]).T   # m x n


def Gamma1(h, xi, Y, X, parts=False):
    H = hess(X)
    F = Fmap(h, Y)
    M = F @ Tmap(X)
    P = H + F.T @ F / xi
    sP, lP = np.linalg.slogdet(P)
    sM, lM = np.linalg.slogdet(M)
    g = 0.5 * lP - lM + 0.5 * m * np.log(xi)
    if parts:
        return g, lM, P, M, H, F
    return g


x = su2_irrep(N)
# gradient check of eom
A = [rand_herm(N) for _ in range(3)]
A = [a - np.trace(a) / N * np.eye(N) for a in A]
d = 1e-6
num = (action([xx + d * aa for xx, aa in zip(x, A)]) - action([xx - d * aa for xx, aa in zip(x, A)])) / (2 * d)
Xr = [xx + 0.3 * aa for xx, aa in zip(x, A)]
num2 = (action([xx + d * aa for xx, aa in zip(Xr, A)]) - action([xx - d * aa for xx, aa in zip(Xr, A)])) / (2 * d)
ana2 = sum(np.trace(e @ aa).real for e, aa in zip(eom(Xr), A))
check('P2 gradient of the toy action equals eom (off-shell point)', abs(num2 - ana2) < 1e-6, '%.3e' % abs(num2 - ana2))
check('P2 x = J (kappa=1) is stationary', max(np.abs(e).max() for e in eom(x)) < 1e-12)
H0 = hess(x)
T0 = Tmap(x)
check('P2 Hessian symmetric', np.abs(H0 - H0.T).max() < 1e-10)
check('P2 on-shell: H_x T_x = 0', np.abs(H0 @ T0).max() < 1e-10)
ev = np.linalg.eigvalsh(H0)
nz = int((np.abs(ev) < 1e-8).sum())
check('P2 kernel of H_x = gauge directions only (dim %d)' % m, nz == m and ev.min() > -1e-8,
      'zero modes=%d, min eig=%.2e' % (nz, ev.min()))

hs = [np.eye(3), rand_sym_pd(3), np.diag([1., 2., 3.])]
xis = [1.0, 0.5, 3.0]
# on-shell independence: X = U x U^*, several Y (in the orbit of x and generic)
G0 = rand_herm(N)
Xon = conj_tuple(G0, x, 0.7)
vals = []
for h in hs:
    for xi in xis:
        for k in range(3):
            Y = conj_tuple(rand_herm(N), x, 1.0) if k < 2 else [xx + 0.2 * rand_herm(N) for xx in x]
            vals.append(Gamma1(h, xi, Y, Xon))
spread = max(vals) - min(vals)
check('P2 on-shell: Gamma_1[Y;X] independent of Y, h, xi (27 cases)', spread < 1e-9, 'spread=%.1e' % spread)
# off-shell dependence (teeth)
a = [rand_herm(N) for _ in range(3)]
a = [aa - np.trace(aa) / N * np.eye(N) for aa in a]
Xoff = [xx + 0.1 * aa for xx, aa in zip(x, a)]
vals = [Gamma1(np.eye(3), 1.0, conj_tuple(rand_herm(N), x, 1.0), Xoff) for _ in range(4)]
check('P2-teeth off-shell: Gamma_1 depends on Y', max(vals) - min(vals) > 1e-4, 'spread=%.2e' % (max(vals) - min(vals)))

# Nielsen identity
for h, xi in ((np.eye(3), 1.0), (rand_sym_pd(3), 0.7)):
    Y = conj_tuple(rand_herm(N), x, 0.5)
    g = rand_herm(N)
    dtt = 1e-5
    num = (Gamma1(h, xi, conj_tuple(g, Y, dtt), Xoff) - Gamma1(h, xi, conj_tuple(g, Y, -dtt), Xoff)) / (2 * dtt)
    _, _, P, M, H, F = Gamma1(h, xi, Y, Xoff, parts=True)
    T = Tmap(Xoff)
    Bm = H @ T
    Ydot = [1j * comm(g, y) for y in Y]
    Fdot = Fmap(h, Ydot)  # F is linear in Y
    nielsen = -np.trace(np.linalg.solve(P, Bm) @ np.linalg.solve(M, Fdot))
    check('P2 Nielsen identity dGamma/dt = -Tr[P^-1 (H T) M^-1 dF]', abs(num - nielsen) < 1e-6 * max(1, abs(num)),
          'fd=%.8f formula=%.8f' % (num, nielsen))
    # B = H_X T_X equals i ad_E (Noether form)
    E = eom(Xoff)
    Bn = np.array([tvec([1j * comm(e, b) for e in E]) for b in Bt]).T
    err = min(np.abs(Bm - Bn).max(), np.abs(Bm + Bn).max())
    check('P2 H_X T_X = +-(i ad_{E_k}) (off-shell gauge breaking is the eom)', err < 1e-9, 'err=%.1e' % err)

# O(eps^2) structure along Y_s = e^{i eps s g} x e^{-i eps s g}, X = x + eps a
g = rand_herm(N)


def lin_coeff(h, xi, eps):
    """exact d/ds Gamma_1 at s=0 by the Nielsen formula (validated above)."""
    X = [xx + eps * aa for xx, aa in zip(x, a)]
    _, _, P, M, H, F = Gamma1(h, xi, x, X, parts=True)
    Bm = H @ Tmap(X)
    Fdot = Fmap(h, [1j * eps * comm(g, y) for y in x])
    return -np.trace(np.linalg.solve(P, Bm) @ np.linalg.solve(M, Fdot))


svals = np.array([-1.0, -0.5, 0.0, 0.5, 1.0])
hr = rand_sym_pd(3)
for h, xi, lab in ((np.eye(3), 1.0, 'h=delta xi=1'), (np.eye(3), 0.3, 'h=delta xi=0.3'),
                   (2 * np.eye(3), 4.0, 'h=2delta xi=4'), (hr, 0.6, 'random h xi=0.6'),
                   (np.diag([1., 2., 3.]), 1.0, 'h=diag(1,2,3) xi=1')):
    out = {}
    for eps in (2e-2, 1e-2, 5e-3):
        X = [xx + eps * aa for xx, aa in zip(x, a)]
        G = [Gamma1(h, xi, conj_tuple(g, x, eps * s), X) for s in svals]
        Gh = [Gamma1(h, xi, conj_tuple(g, x, eps * s), X, parts=True)[1] for s in svals]
        Sv = [S_h(h, conj_tuple(g, x, eps * s), X) for s in svals]
        out[eps] = (np.polyfit(svals, G, 4)[::-1][2], np.polyfit(svals, Gh, 4)[::-1][2],
                    np.polyfit(svals, Sv, 4)[::-1][2])
    lins = [lin_coeff(h, xi, e) / e ** 2 for e in (1e-2, 1e-3, 1e-4)]
    print('  %s: lin/eps^2 at eps=1e-2,1e-3,1e-4: %s' % (lab, ' '.join('%+.4e' % v for v in lins)))
    print('  %s: s^2 coeff (Gamma_1, ghost factor, S_h) at eps=2e-2,1e-2,5e-3:' % lab)
    for eps in (2e-2, 1e-2, 5e-3):
        print('     eps=%.4f  %+.4e  %+.4e  %+.4e' % ((eps,) + out[eps]))
    rq = out[1e-2][0] / out[5e-3][0]
    rgh = out[1e-2][1] / out[5e-3][1]
    rS = out[1e-2][2] / out[5e-3][2]
    check('P2 %s: no s^2 term in Gamma_1 at O(eps^2) (ratio per halving >= 7)' % lab, rq >= 7, 'ratio=%.3f' % rq)
    check('P2 %s: S_h has s^2 term of order eps^2 (ratio ~4), positive' % lab,
          abs(rS - 4) < 0.05 and out[5e-3][2] > 0, 'ratio=%.3f' % rS)
    check('P2 %s: ghost factor alone has s^2 term of order eps^2 (ratio ~4)' % lab, abs(rgh - 4) < 0.2,
          'ratio=%.3f' % rgh)
    if np.allclose(h, h[0, 0] * np.eye(3)):
        check('P2 %s: linear term is O(eps^3): lin/eps^2 drops x10 per decade (h prop. to delta)' % lab,
              abs(lins[0] / lins[1] - 10) < 0.2 and abs(lins[1] / lins[2] - 10) < 0.2,
              'lin/eps^2 -> %.2e' % lins[2])
    else:
        check('P2-teeth %s: linear term of exact order eps^2, nonzero (affine, no critical point)' % lab,
              abs(lins[2]) > 1e-2 and abs(lins[2] - lins[1]) < 1e-1 * abs(lins[2]),
              'lin/eps^2 -> %.4e' % lins[2])

# ----------------------------------------------------------------- P3
print('== P3 Darboux / Feynman cancellation identity ==')


def adm(Z):
    Nn = Z.shape[0]
    I = np.eye(Nn)
    return np.kron(Z, I) - np.kron(I, Z.T)   # acts on row-major vec of complex matrices


for Nn in (3, 5):
    D = 4
    xs = [np.diag(rng.normal(size=Nn)).astype(complex) for _ in range(D)]   # mutually commuting
    L = sum(adm(xx) @ adm(xx) for xx in xs)
    R = np.linalg.inv(L + np.eye(Nn * Nn))
    check('P3 N=%d: R=(L+1)^-1 commutes with every ad_{x_k}' % Nn,
          max(np.abs(R @ adm(xx) - adm(xx) @ R).max() for xx in xs) < 1e-12)
    g = rand_herm(Nn)
    Er = [rand_herm(Nn) for _ in range(D)]
    lhs = sum(np.trace(R @ adm(Er[k]) @ R @ adm(comm(g, xs[k]))) for k in range(D))
    rhs = np.trace(R @ adm(sum(comm(xs[k], Er[k]) for k in range(D))) @ R @ adm(g))
    check('P3 N=%d: sum_k Tr(R ad_E_k R ad_[g,x_k]) = Tr(R ad_{sum[x_k,E_k]} R ad_g)' % Nn,
          abs(lhs - rhs) < 1e-9 * max(1, abs(lhs)), '|lhs|=%.3e diff=%.1e' % (abs(lhs), abs(lhs - rhs)))
    check('P3-teeth N=%d: random E (no Noether identity) gives a nonzero trace' % Nn, abs(lhs) > 1e-3)
    # E = linearised eom at the stationary commuting x: (D_x b)_k, C=0, w=delta
    b = [rand_herm(Nn) for _ in range(D)]
    Eb = [sum(comm(xs[l], comm(xs[l], b[k])) - comm(xs[k], comm(xs[l], b[l])) - 2 * comm(comm(xs[l], xs[k]), b[l])
              for l in range(D)) for k in range(D)]
    noe = sum(comm(xs[k], Eb[k]) for k in range(D))
    check('P3 N=%d: linearised Noether identity sum_k [x_k, (D_x b)_k] = 0' % Nn, np.abs(noe).max() < 1e-10)
    tr = sum(np.trace(R @ adm(Eb[k]) @ R @ adm(comm(g, xs[k]))) for k in range(D))
    check('P3 N=%d: Feynman-gauge O(eps^2) linear term vanishes for E = D_x b' % Nn, abs(tr) < 1e-9,
          '|tr|=%.1e' % abs(tr))
    # teeth: noncommuting x -> R does not commute with ad_x and identity fails
    xn = [rand_herm(Nn) for _ in range(D)]
    Ln = sum(adm(xx) @ adm(xx) for xx in xn)
    Rn = np.linalg.inv(Ln + np.eye(Nn * Nn))
    lhs = sum(np.trace(Rn @ adm(Er[k]) @ Rn @ adm(comm(g, xn[k]))) for k in range(D))
    rhs = np.trace(Rn @ adm(sum(comm(xn[k], Er[k]) for k in range(D))) @ Rn @ adm(g))
    check('P3-teeth N=%d: noncommuting ad_x breaks the identity' % Nn, abs(lhs - rhs) > 1e-4,
          'diff=%.2e' % abs(lhs - rhs))

# ----------------------------------------------------------------- P4
print('== P4 first-order on-shell condition in class (ii) ==')
th = sp.Matrix([[0, sp.Rational(3, 2), 0, 0], [-sp.Rational(3, 2), 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]])
for wname, w in (('delta', sp.eye(4)), ('eta', sp.diag(-1, 1, 1, 1))):
    K = th.T * w * th
    q = sp.symbols('q0:4')
    Ahat = sp.symbols('A0:4')
    qv = sp.Matrix(q)
    Kq = K * qv
    Fh = sp.Matrix(4, 4, lambda al, be: q[al] * Ahat[be] - q[be] * Ahat[al])
    Ecomp = [sum(Kq[al] * Fh[al, be] for al in range(4)) for be in range(4)]
    J = sp.Matrix([[sp.diff(e, A_) for A_ in Ahat] for e in Ecomp])
    if wname == 'delta':
        ranks = []
        for _ in range(6):
            sub = {qq: sp.Rational(int(rng.integers(-5, 6)), int(rng.integers(1, 4))) for qq in q}
            if all(v == 0 for v in sub.values()):
                continue
            Js = J.subs(sub)
            ns = Js.nullspace()
            ranks.append(Js.rank())
            # kernel must be span(q) -> F=0
            v = ns[0]
            Fk = Fh.subs(sub).subs({Ahat[i]: v[i] for i in range(4)})
            assert sp.simplify(Fk) == sp.zeros(4, 4)
        check('P4 Euclidean (K>0): kernel of A -> K-divergence of F is span(q) -> F=0', all(r == 3 for r in ranks),
              'ranks=%s' % ranks)
    else:
        # a point on the cone q.Kq=0, q != 0
        Kd = sp.diag(*[K[i, i] for i in range(4)])
        assert K == Kd
        qq = [sp.Integer(0)] * 4
        diag = [K[i, i] for i in range(4)]
        neg = [i for i in range(4) if diag[i] < 0]
        pos = [i for i in range(4) if diag[i] > 0]
        qq[neg[0]] = 1 / sp.sqrt(-diag[neg[0]])
        qq[pos[0]] = 1 / sp.sqrt(diag[pos[0]])
        sub = {q[i]: qq[i] for i in range(4)}
        qKq = sp.simplify((sp.Matrix(qq).T * K * sp.Matrix(qq))[0])
        Js = J.subs(sub)
        r = Js.rank()
        ns = Js.nullspace()
        nonpure = any(sp.simplify(Fh.subs(sub).subs({Ahat[i]: v[i] for i in range(4)})) != sp.zeros(4, 4) for v in ns)
        check('P4-teeth Lorentzian: on the cone q.Kq=0 the kernel contains A with F!=0', qKq == 0 and nonpure,
              'K diag=%s rank=%d' % (diag, r))

# ----------------------------------------------------------------- P5
print('== P5 Weyl-calculus tensor of the ghost factor under a cutoff ==')
nS = 2_000_000
om = rng.normal(size=(nS, 4))
om /= np.linalg.norm(om, axis=1)[:, None]
area = 2 * np.pi ** 2
for trial in range(3):
    h = rand_sym_pd(4)
    hw = om @ h
    wh = np.einsum('ij,ij->i', om, hw)
    # cutoff on v.h v <= 1 (spectrum of the ghost operator): T = 1/2 int (h w)(h w)^T /(w h w)^3 dOmega
    Tm = 0.5 * area * np.einsum('i,ij,ik->jk', 1 / wh ** 3, hw, hw) / nS
    Tex = (np.pi ** 2 / 4) * h / np.sqrt(np.linalg.det(h))
    rel = np.abs(Tm - Tex).max() / np.abs(Tex).max()
    check('P5 trial %d: cutoff on the ghost symbol gives (pi^2/4) h/sqrt(det h)' % trial, rel < 1e-2, 'rel=%.1e' % rel)
    hp = rand_sym_pd(4)
    whp = np.einsum('ij,jk,ik->i', om, hp, om)
    Tp = 0.5 * area * np.einsum('i,ij,ik->jk', 1 / (wh ** 2 * whp), hw, hw) / nS
    Rr = Tp @ np.linalg.inv(h)
    dev = np.abs(Rr - np.trace(Rr) / 4 * np.eye(4)).max() / abs(np.trace(Rr) / 4)
    check('P5-teeth trial %d: a cutoff on another symbol is not proportional to h' % trial, dev > 5e-2,
          'deviation=%.2e' % dev)
# exact angular identity behind P5: int_{|z|<1} z z^T/|z|^4 d^4z = (pi^2/4) 1
r = sp.symbols('r', positive=True)
val = sp.integrate(r ** 3 / r ** 2, (r, 0, 1)) * 2 * sp.pi ** 2 / 4
check('P5 exact: int_{|z|<1} z z^T |z|^-4 d^4z = (pi^2/4) I', sp.simplify(val - sp.pi ** 2 / 4) == 0, str(val))

print('SUMMARY: %d PASS, %d FAIL' % (NPASS, NFAIL))
