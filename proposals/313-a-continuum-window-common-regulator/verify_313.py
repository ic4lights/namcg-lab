"""Package 313: common proper-time regulator for the one-loop self-energy at the constant block.

Checks (PASS/FAIL lines; teeth marked TOOTH must FIRE, i.e. detect a planted error or a non-cancelling content)
  S1  sympy: proper-time (Laplace) identities linking the regulated traces to the resolvent traces of item 223,
      and the proper-time-regulated covariance at Theta p:  int_eps^oo (4 pi t)^-2 e^{-s/4t} dt = (1-e^{-s/(4 eps)})/(4 pi^2 s).
  S2  4D Gauss-Hermite quadrature of the per-unit-volume Moyal traces against the closed forms
        I1(t)   = int d4q/(2pi)^4 sin^2(p^q/2) e^{-t|Theta q|^2}            = (1-e^{-|p|^2/4t}) / (32 pi^2 t^2 th1^2 th2^2)
        I2(t,s) = int d4q/(2pi)^4 sin^2(p^q/2) e^{-st|Theta(q+p)|^2-(1-s)t|Theta q|^2}
                = e^{-ts(1-s)|Theta p|^2} (1-e^{-|p|^2/4t}) / (32 pi^2 t^2 th1^2 th2^2)
      at off-default theta_1 != theta_2, generic p, t, s.  TOOTH: |Theta p| in place of |p| in the nonplanar exponent fails.
  S3  finite matrices, commuting background (4 nonzero diagonal directions, 6 zero), random Hermitian A:
      per proper time t, d^2/dl^2 Tr e^{-t H_i} = d_i tau1(t) + 4 k_i tau2(t) for every species (FD vs exact Duhamel),
      species sum = c0 tau1 + 4 c2 tau2; zero at (10,16) at every t (2nd and 3rd derivative);
      TOOTH: count-balanced (6, s=8) and (4, Dirac s=4) give nonzero sums.  Also a Pauli-Villars combination and a
      common background window g(P0) Tr[g ln(H_i+vs)] cancel at (10,16).
  S4  continuum constant block, transverse plane wave: per-species regulated second variation per unit volume
        d2G_i(eps,vs) = |alpha|^2/(4 pi^2 th1^2 th2^2) int_eps^oo dt e^{-t vs}(1-e^{-|p|^2/4t}) [d_i/t^2 + 2 k_i |Theta p|^2 J(t)/t]
      finite at eps>0 for vs>0 AND vs=0; vector alone diverges like 1/eps; count-balanced (6,8) like log(1/eps)
      with slope 2 c2 |Theta p|^2 |alpha|^2/(4 pi^2 th1^2 th2^2); at (10,16) the integrand vanishes identically.
  S5  item-221 class: the proper-time-regulated nonplanar covariance C(s) and its coincident value are (1-e^{-as})/s, a,
      a = 1/(4 eps)  (numerical quadrature).
  S6  Pfaffian phase, D=10 Weyl operator M[X] = sum_a sigma^a (x) ad X_a, sigma = (gamma^1..gamma^9 real symmetric, i 1):
      Pf(M[R X]) = conj Pf(M[X]) for the reflection of axis 10; Pf real for configurations in 9 directions; for X = Xbar + l A
      with Xbar spanning d directions, Im Pf(X)/Pf(Xbar) scales as l^(10-d) (d = 4 -> 6; teeth d = 7, 8, 9 -> 3, 2, 1).
Run:  python proposals/313-a-continuum-window-common-regulator/verify_313.py [--offdef]
"""
import itertools
import sys
import numpy as np
import sympy as sp
from numpy.polynomial.hermite import hermgauss
from scipy import integrate
from scipy.linalg import expm

OFF = '--offdef' in sys.argv
FAIL = []
FIRED = []


def check(name, ok, info=''):
    print('%s %s %s' % ('PASS' if ok else 'FAIL', name, info))
    if not ok:
        FAIL.append(name)


def tooth(name, fired, info=''):
    print('%s %s %s' % ('TOOTH-FIRED' if fired else 'TOOTH-DEAD', name, info))
    (FIRED if fired else FAIL).append(name)


# ---------------------------------------------------------------- S1
def s1():
    print('== S1 sympy proper-time identities')
    t, s, vs, a, b, eps, S = sp.symbols('t s varsigma a b epsilon S', positive=True)
    inner = sp.integrate(t * sp.exp(-t * (vs + s * a + (1 - s) * b)), (t, 0, sp.oo), conds='none')
    lhs = sp.integrate(sp.simplify(inner), (s, 0, 1), conds='none')
    check('S1a  int t e^{-t vs} int ds e^{-t(sa+(1-s)b)} = 1/((vs+a)(vs+b))',
          sp.simplify(lhs - 1 / ((vs + a) * (vs + b))) == 0, str(sp.simplify(lhs)))
    lhs2 = sp.integrate(sp.exp(-t * (vs + b)), (t, 0, sp.oo))
    check('S1b  -1/2 int dt/t e^{-t vs} (-2t) e^{-tb} = 1/(vs+b)  (tadpole: 1/2 d_i T1)', sp.simplify(lhs2 - 1 / (vs + b)) == 0)
    Ck = sp.integrate((4 * sp.pi * t) ** -2 * sp.exp(-S / (4 * t)), (t, eps, sp.oo))
    check('S1c  int_eps^oo (4 pi t)^-2 e^{-S/4t} dt = (1-e^{-S/(4eps)})/(4 pi^2 S)',
          sp.simplify(Ck - (1 - sp.exp(-S / (4 * eps))) / (4 * sp.pi ** 2 * S)) == 0, str(sp.simplify(Ck)))
    q = sp.symbols('q1:5', real=True); th1, th2 = sp.symbols('theta1 theta2', positive=True)
    gauss = sp.exp(-t * (th1 ** 2 * (q[0] ** 2 + q[1] ** 2) + th2 ** 2 * (q[2] ** 2 + q[3] ** 2)))
    I = gauss
    for qq in q:
        I = sp.integrate(I, (qq, -sp.oo, sp.oo))
    dens = sp.simplify(I / (2 * sp.pi) ** 4)
    check('S1e Tr e^{-t(-Box)} per unit symbol volume = 1/(16 pi^2 t^2 th1^2 th2^2); per state of H (x 4 pi^2 th1 th2) = 1/(4 t^2 th1 th2)',
          sp.simplify(dens - 1 / (16 * sp.pi ** 2 * t ** 2 * th1 ** 2 * th2 ** 2)) == 0 and
          sp.simplify(dens * 4 * sp.pi ** 2 * th1 * th2 - 1 / (4 * t ** 2 * th1 * th2)) == 0, str(dens))
    C0 = sp.limit((1 - sp.exp(-S / (4 * eps))) / (4 * sp.pi ** 2 * S), S, 0)
    check('S1d  coincident value C(0) = 1/(16 pi^2 eps) = a/(4 pi^2) with a = 1/(4 eps)', sp.simplify(C0 - 1 / (16 * sp.pi ** 2 * eps)) == 0)


# ---------------------------------------------------------------- S2
def theta_mat(th1, th2):
    T = np.zeros((4, 4))
    T[0, 1], T[1, 0], T[2, 3], T[3, 2] = th1, -th1, th2, -th2
    return T


def quad4(f, centers, widths, n=34):
    x, w = hermgauss(n)
    grids = np.meshgrid(*[x] * 4, indexing='ij')
    W = np.einsum('i,j,k,l->ijkl', w, w, w, w)
    q = [centers[j] + grids[j] / widths[j] for j in range(4)]
    vals = f(q) * np.exp(sum(g ** 2 for g in grids))  # undo the Hermite weight (integrand already has its Gaussian)
    return np.sum(W * vals) / np.prod(widths)


def s2():
    print('== S2 Moyal traces per unit volume: quadrature vs closed forms')
    cases = [(0.7, 1.9, np.array([0.8, -0.3, 0.5, 1.1]), 0.37, 0.29), (1.3, 0.45, np.array([-0.4, 0.9, 1.7, 0.2]), 1.6, 0.71)]
    if OFF:
        cases = [(2.2, 0.6, np.array([1.3, 0.2, -0.7, 0.4]), 0.21, 0.13), (0.5, 0.5, np.array([0.1, 2.0, 0.3, -0.9]), 3.1, 0.88)]
    for th1, th2, p, t, s in cases:
        T = theta_mat(th1, th2)
        th = np.array([th1, th1, th2, th2])
        tp = T @ p
        nTp2, np2 = tp @ tp, p @ p

        def wedge(q):
            return sum(p[m] * sum(T[m, n] * q[n] for n in range(4)) for m in range(4))

        def normT2(q):
            return sum((th[j] * q[j]) ** 2 for j in range(4))

        # I1: Gaussian e^{-t |Theta q|^2}; widths sqrt(t) th_j, centre 0
        f1 = lambda q: np.sin(wedge(q) / 2) ** 2 * np.exp(-t * normT2(q)) / (2 * np.pi) ** 4
        I1 = quad4(f1, np.zeros(4), np.sqrt(t) * th)
        I1c = (1 - np.exp(-np2 / (4 * t))) / (32 * np.pi ** 2 * t ** 2 * th1 ** 2 * th2 ** 2)
        check('S2a I1 th=(%.2f,%.2f) t=%.2f' % (th1, th2, t), abs(I1 - I1c) < 1e-8 * abs(I1c), 'quad=%.10e closed=%.10e' % (I1, I1c))

        def f2(q):
            qp = [q[j] + p[j] for j in range(4)]
            return np.sin(wedge(q) / 2) ** 2 * np.exp(-s * t * normT2(qp) - (1 - s) * t * normT2(q)) / (2 * np.pi) ** 4
        I2 = quad4(f2, -s * p, np.sqrt(t) * th)
        I2c = np.exp(-t * s * (1 - s) * nTp2) * (1 - np.exp(-np2 / (4 * t))) / (32 * np.pi ** 2 * t ** 2 * th1 ** 2 * th2 ** 2)
        check('S2b I2 th=(%.2f,%.2f) t=%.2f s=%.2f' % (th1, th2, t, s), abs(I2 - I2c) < 1e-8 * abs(I2c), 'quad=%.10e closed=%.10e' % (I2, I2c))
        wrong = np.exp(-t * s * (1 - s) * nTp2) * (1 - np.exp(-nTp2 / (4 * t))) / (32 * np.pi ** 2 * t ** 2 * th1 ** 2 * th2 ** 2)
        tooth('S2c |Theta p| in nonplanar exponent', abs(I2 - wrong) > 1e-4 * abs(I2c), 'rel.dev=%.2e' % (abs(I2 - wrong) / abs(I2c)))


# ---------------------------------------------------------------- S3 finite matrices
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
    S = [[None] * D for _ in range(D)]
    for a in range(D):
        for b in range(D):
            m = np.zeros((D, D)); m[a, b] += 1; m[b, a] -= 1
            S[a][b] = -m.astype(complex)
    return S


def content(D, spin):
    sp_ = [(1.0, vector_gens(D), D), (-2.0, None, 1)]
    if spin is not None:
        g = spinor_gens(D, spin)
        sp_.append((-0.5, g, g[0][0].shape[0]))
    return sp_


def kconst(S):
    return 0.0 if S is None else np.trace(S[0][1] @ S[0][1]).real


def ad(X):
    n = X.shape[0]
    return np.kron(X, np.eye(n)) - np.kron(np.eye(n), X.T)


def herm(n, rng):
    M = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    return (M + M.conj().T) / 2


def Hs(Xs, S, d):
    D = len(Xs)
    adX = [ad(x) for x in Xs]
    P2 = sum(a @ a for a in adX)
    H = np.kron(np.eye(d), P2)
    if S is not None:
        for a in range(D):
            for b in range(D):
                if a != b:
                    H = H + np.kron(S[a][b], ad(Xs[a] @ Xs[b] - Xs[b] @ Xs[a]))
    return H


def heat(H, t):
    w = np.linalg.eigvalsh((H + H.conj().T) / 2)
    return np.sum(np.exp(-t * w))


def DDmat(lam, t):
    L1, L2 = np.meshgrid(lam, lam, indexing='ij')
    diff = L2 - L1
    E1, E2 = np.exp(-t * L1), np.exp(-t * L2)
    with np.errstate(divide='ignore', invalid='ignore'):
        out = (E1 - E2) / (t * diff)
    same = np.abs(diff) < 1e-10
    out[same] = E1[same]
    return out  # int_0^1 ds e^{-s t l_m - (1-s) t l_n}


def taus(Xb, A, t):
    D = len(Xb)
    adX = [ad(x) for x in Xb]; adA = [ad(a) for a in A]
    P0 = sum(a @ a for a in adX)
    lam, U = np.linalg.eigh(P0)
    dP = sum(adX[a] @ adA[a] + adA[a] @ adX[a] for a in range(D))
    d2P = 2 * sum(adA[a] @ adA[a] for a in range(D))
    E = np.exp(-t * lam)
    DD = DDmat(lam, t)
    dPe = U.conj().T @ dP @ U
    d2Pe = U.conj().T @ d2P @ U
    tau1 = -t * np.sum(np.diag(d2Pe).real * E) + t * t * np.sum(np.abs(dPe) ** 2 * DD)
    tau2 = 0.0
    for a in range(D):
        for b in range(a + 1, D):
            dF = Xb[a] @ A[b] - A[b] @ Xb[a] + A[a] @ Xb[b] - Xb[b] @ A[a]
            Ke = U.conj().T @ ad(dF) @ U
            tau2 += t * t * np.sum((Ke * Ke.T).real * DD)  # Tr(K e K e) = sum K_mn K_nm DD
    return tau1, tau2


def fd(f, h, order):
    if order == 2:
        return (-f(2 * h) + 16 * f(h) - 30 * f(0) + 16 * f(-h) - f(-2 * h)) / (12 * h * h)
    return (f(2 * h) - 2 * f(h) + 2 * f(-h) - f(-2 * h)) / (2 * h ** 3)


def s3():
    print('== S3 finite matrices, commuting background: per-t identity d2 Tr e^{-tH_i} = d_i tau1 + 4 k_i tau2')
    n = 3
    seeds = (11, 12) if not OFF else (21, 22)
    tlist = (0.05, 0.4, 2.3) if not OFF else (0.013, 0.77, 4.1)
    for D, spin, seed in [(10, 'weyl', seeds[0]), (6, 'weyl', seeds[1]), (4, 'dirac', seeds[1] + 5)]:
        rng = np.random.default_rng(seed)
        spc = content(D, spin)
        c0 = sum(w * d for w, _, d in spc)
        c2 = sum(w * kconst(S) for w, S, _ in spc)
        Xb = [np.zeros((n, n), complex) for _ in range(D)]
        for a in range(4):
            Xb[a] = np.diag(rng.normal(size=n)).astype(complex)
        A = [herm(n, rng) for _ in range(D)]
        nr = np.sqrt(sum(np.sum(np.abs(a) ** 2) for a in A)); A = [a / nr for a in A]
        for t in tlist:
            tau1, tau2 = taus(Xb, A, t)
            tot = 0.0; scale = 0.0
            for w, S, d in spc:
                f = lambda l, S=S, d=d: heat(Hs([Xb[a] + l * A[a] for a in range(D)], S, d), t)
                num = fd(f, 2e-3, 2)
                pred = d * tau1 + 4 * kconst(S) * tau2
                sc = max(abs(num), abs(d * tau1), 1e-3)
                check('S3a D=%d %s t=%.3f species d=%d k=%.2f' % (D, spin, t, d, kconst(S)), abs(num - pred) < 2e-5 * sc,
                      'FD=%+.6e Duhamel=%+.6e' % (num, pred))
                tot += w * num; scale = max(scale, abs(w * num))
            pred_sum = c0 * tau1 + 4 * c2 * tau2
            if abs(c0) < 1e-12 and abs(c2) < 1e-12:
                check('S3b (10,16) species sum zero, t=%.3f' % t, abs(tot) < 1e-6 * scale, 'sum=%+.2e  max species=%.2e' % (tot, scale))
                f3 = lambda l: sum(w * heat(Hs([Xb[a] + l * A[a] for a in range(D)], S, d), t) for w, S, d in spc)
                d3 = (4 * fd(f3, 2.5e-3, 3) - fd(f3, 5e-3, 3)) / 3
                fv = lambda l: heat(Hs([Xb[a] + l * A[a] for a in range(D)], spc[0][1], spc[0][2]), t)
                d3v = (4 * fd(fv, 2.5e-3, 3) - fd(fv, 5e-3, 3)) / 3
                check('S3c (10,16) third derivative zero, t=%.3f' % t, abs(d3) < 1e-4 * abs(d3v),
                      'd3(sum)=%+.2e  d3(vector)=%+.2e' % (d3, d3v))
            else:
                tooth('S3d D=%d %s (c0=%.2f c2=%.2f) sum nonzero, t=%.3f' % (D, spin, c0, c2, t),
                      abs(tot) > 1e-3 * scale and abs(tot - pred_sum) < 2e-5 * max(scale, 1e-3),
                      'sum=%+.4e c0 tau1+4c2 tau2=%+.4e' % (tot, pred_sum))
        if D == 10:
            vs = 0.6 if not OFF else 0.17
            # Pauli-Villars: Phi(H) = ln(H+vs) - 2 ln(H+vs+M1) + ln(H+vs+M2)-type combination with common masses
            Ms = (0.0, 3.0, 7.5) if not OFF else (0.0, 1.7, 11.0)
            cs = (1.0, -2.0, 1.0)

            def gpv(l):
                out = 0.0
                for w, S, d in spc:
                    H = Hs([Xb[a] + l * A[a] for a in range(D)], S, d)
                    ev = np.linalg.eigvalsh((H + H.conj().T) / 2)
                    out += 0.5 * w * sum(c * np.sum(np.log(ev + vs + M)) for c, M in zip(cs, Ms))
                return out
            d2 = fd(gpv, 2e-3, 2)
            sc = max(abs(0.5 * cs[1] * np.sum(np.log(np.linalg.eigvalsh(Hs(Xb, None, 1)) + vs + Ms[1]))), 1.0)
            check('S3e (10,16) Pauli-Villars common masses: 2nd variation zero', abs(d2) < 1e-6 * sc, 'd2=%+.2e' % d2)
            # common background window g(P0): Tr[(g(P0) (x) 1) ln(H_i + vs)]
            P0 = sum(ad(x) @ ad(x) for x in Xb)
            g = expm(-P0 / 5.0)

            def gwin(l):
                out = 0.0
                for w, S, d in spc:
                    H = Hs([Xb[a] + l * A[a] for a in range(D)], S, d) + vs * np.eye(d * n * n)
                    ev, V = np.linalg.eigh((H + H.conj().T) / 2)
                    lnH = V @ np.diag(np.log(ev)) @ V.conj().T
                    out += 0.5 * w * np.trace(np.kron(np.eye(d), g) @ lnH).real
                return out
            d2w = fd(gwin, 2e-3, 2)
            check('S3f (10,16) common window g(P0): 2nd variation zero', abs(d2w) < 1e-6, 'd2=%+.2e' % d2w)


# ---------------------------------------------------------------- S4 continuum
def s4():
    print('== S4 continuum constant block, transverse plane wave, proper-time regulator')
    th1, th2 = (0.8, 1.7) if not OFF else (2.1, 0.35)
    p = np.array([0.6, -1.1, 0.4, 0.9]) if not OFF else np.array([-0.2, 0.3, 1.4, -0.6])
    T = theta_mat(th1, th2)
    nTp2, np2 = (T @ p) @ (T @ p), p @ p
    alpha2 = 1.0
    pref = alpha2 / (4 * np.pi ** 2 * th1 ** 2 * th2 ** 2)

    def J(t):
        return integrate.quad(lambda s: np.exp(-t * s * (1 - s) * nTp2), 0, 1)[0]

    def integrand(t, d, k, vs):
        return np.exp(-t * vs) * (1 - np.exp(-np2 / (4 * t))) * (d / t ** 2 + 2 * k * nTp2 * J(t) / t)

    def d2G(d, k, eps, vs):
        a = integrate.quad(integrand, eps, 1.0, args=(d, k, vs), limit=400, points=[eps * 10] if eps < 0.1 else None)[0]
        b = integrate.quad(integrand, 1.0, np.inf, args=(d, k, vs), limit=400)[0]
        return pref * (a + b)
    species = {'vector(D=10)': (1.0, 10, -2.0), 'ghost': (-2.0, 1, 0.0), 'spinor(s=16)': (-0.5, 16, -4.0)}
    for vs in ((0.5, 0.0) if not OFF else (1.9, 0.0)):
        for eps in (1e-2, 1e-3):
            vals = {k: d2G(d, kk, eps, vs) for k, (w, d, kk) in species.items()}
            tot = sum(species[k][0] * vals[k] for k in vals)
            mx = max(abs(species[k][0] * vals[k]) for k in vals)
            check('S4a (10,16) eps=%.0e vs=%.2f per-species finite, sum zero' % (eps, vs),
                  all(np.isfinite(v) for v in vals.values()) and abs(tot) < 1e-9 * mx,
                  ' '.join('%s=%+.4e' % (k, species[k][0] * vals[k]) for k in vals) + '  sum=%+.1e' % tot)
    # integrand identity: w-weighted species integrand vanishes pointwise
    tt = np.geomspace(1e-4, 1e3, 23)
    pt = max(abs(sum(w * integrand(t, d, k, 0.0) for w, d, k in species.values())) / max(abs(integrand(t, 10, -2.0, 0.0)), 1e-300) for t in tt)
    check('S4b (10,16) species-summed integrand vanishes at every t (vs=0)', pt < 1e-12, 'max rel=%.1e' % pt)
    # divergences of single species / count-balanced content as eps -> 0
    vs = 0.5
    v1, v2 = d2G(10, -2.0, 1e-4, vs), d2G(10, -2.0, 1e-5, vs)
    tooth('S4c vector alone diverges like 1/eps', abs(v2 * 1e-5 - v1 * 1e-4) < 0.1 * abs(v2 * 1e-5) and abs(v2) > 5 * abs(v1),
          'eps*d2G: %.4e %.4e  (ratio d2G(1e-5)/d2G(1e-4)=%.2f)' % (v1 * 1e-4, v2 * 1e-5, v2 / v1))
    # content-summed integrand (weights inside the integrand, log variable): c0/t^2 + 2 c2 |Theta p|^2 J(t)/t
    def d2G_content(c0, c2, eps, vs):
        f = lambda u: np.exp(u) * np.exp(-np.exp(u) * vs) * (1 - np.exp(-np2 / (4 * np.exp(u)))) * (
            c0 / np.exp(2 * u) + 2 * c2 * nTp2 * J(np.exp(u)) / np.exp(u))
        return pref * integrate.quad(f, np.log(eps), np.log(1e4), limit=400)[0]
    # (D,s)=(6,8): vector 6 (k=-2), ghosts, Weyl 8 (k=-2): c0=0, c2=-1; transverse plane wave exists (D>4)
    a1, a2 = d2G_content(0.0, -1.0, 1e-6, vs), d2G_content(0.0, -1.0, 1e-8, vs)
    slope = (a2 - a1) / np.log(100.0)
    pred = 2 * (-1.0) * nTp2 * pref
    tooth('S4d count-balanced (6,8) log-divergent, slope 2 c2 |Theta p|^2 pref', abs(slope - pred) < 1e-3 * abs(pred),
          'slope=%+.6e pred=%+.6e' % (slope, pred))
    b1, b2 = d2G_content(0.0, 0.0, 1e-6, vs), d2G_content(0.0, 0.0, 1e-8, vs)
    check('S4e (10,16) content-summed value zero for every eps', b1 == 0.0 and b2 == 0.0, '%r %r' % (b1, b2))


# ---------------------------------------------------------------- S5
def s5():
    print('== S5 proper-time-regulated nonplanar covariance is the item-221 cut-off class')
    for eps, S in ((0.05, 0.7), (0.003, 2.4), (0.4, 0.01)):
        num = integrate.quad(lambda t: (4 * np.pi * t) ** -2 * np.exp(-S / (4 * t)), eps, np.inf, limit=200)[0]
        a = 1 / (4 * eps)
        cl = (1 - np.exp(-a * S)) / S / (4 * np.pi ** 2)
        check('S5 eps=%.3f s=%.2f' % (eps, S), abs(num - cl) < 1e-8 * cl, 'quad=%.10e (1-e^{-as})/(4pi^2 s)=%.10e' % (num, cl))
    num0 = integrate.quad(lambda t: (4 * np.pi * t) ** -2, 0.05, np.inf)[0]
    check('S5 coincident value = a/(4pi^2)', abs(num0 - (1 / (4 * 0.05)) / (4 * np.pi ** 2)) < 1e-10)


# ---------------------------------------------------------------- S6 Pfaffian phase
def pfaffian(A):
    A = np.array(A, dtype=complex)
    n = A.shape[0]
    if n % 2:
        return 0.0
    pf = 1.0 + 0j
    for k in range(0, n - 1, 2):
        kp = k + 1 + np.argmax(np.abs(A[k + 1:, k]))
        if kp != k + 1:
            A[[k + 1, kp], :] = A[[kp, k + 1], :]
            A[:, [k + 1, kp]] = A[:, [kp, k + 1]]
            pf *= -1
        if A[k + 1, k] == 0:
            return 0.0
        pf *= A[k, k + 1]
        if k + 2 < n:
            tau = A[k, k + 2:] / A[k, k + 1]
            A[k + 2:, k + 2:] += np.outer(tau, A[k + 2:, k + 1]) - np.outer(A[k + 2:, k + 1], tau)
    return pf


def so9_gammas():
    I = np.eye(2); X = np.array([[0, 1], [1, 0.]]); Z = np.diag([1., -1.]); Y = np.array([[0, 1], [-1, 0.]])
    P = {'I': I, 'X': X, 'Z': Z, 'Y': Y}
    cands = []
    for w in itertools.product('IXZY', repeat=4):
        if w.count('Y') % 2 == 0 and w != ('I',) * 4:
            M = np.array([[1.]])
            for c in w:
                M = np.kron(M, P[c])
            cands.append(M)
    anti = lambda A, B: np.allclose(A @ B + B @ A, 0)

    def search(chosen, start):
        if len(chosen) == 9:
            return chosen
        for i in range(start, len(cands)):
            if all(anti(cands[i], c) for c in chosen):
                r = search(chosen + [cands[i]], i + 1)
                if r:
                    return r
        return None
    G = search([], 0)
    return G


def su_basis(N):
    B = []
    for i in range(N):
        for j in range(i + 1, N):
            m = np.zeros((N, N), complex); m[i, j] = m[j, i] = 1 / np.sqrt(2); B.append(m)
            m = np.zeros((N, N), complex); m[i, j] = -1j / np.sqrt(2); m[j, i] = 1j / np.sqrt(2); B.append(m)
    for k in range(1, N):
        m = np.zeros((N, N), complex)
        m[:k, :k] = np.eye(k); m[k, k] = -k
        B.append(m / np.sqrt(k * (k + 1)))
    return B


def s6():
    print('== S6 Pfaffian phase of the D=10 Weyl operator')
    g9 = so9_gammas()
    check('S6a nine real symmetric anticommuting 16x16 gamma matrices', g9 is not None and all(np.allclose(g @ g, np.eye(16)) and np.allclose(g, g.T) for g in g9))
    sig = [g.astype(complex) for g in g9] + [1j * np.eye(16)]
    N = 4 if not OFF else 5
    B = su_basis(N)

    def adm(X):
        return np.array([[np.trace(Ba @ (X @ Bb - Bb @ X)) for Bb in B] for Ba in B])

    def Mop(Xs):
        return sum(np.kron(sig[a], adm(Xs[a])) for a in range(10))
    rng = np.random.default_rng(5 if not OFF else 55)

    def rnd():
        x = herm(N, rng)
        return x - np.trace(x) / N * np.eye(N)
    Xs = [rnd() for _ in range(10)]
    M = Mop(Xs)
    check('S6b M antisymmetric', np.allclose(M, -M.T))
    pf = pfaffian(M)
    sgn, lad = np.linalg.slogdet(M)
    dph = np.angle(np.exp(2j * np.angle(pf)) / sgn)
    check('S6c Pf^2 = det (log form)', abs(2 * np.log(abs(pf)) - lad) < 1e-8 * abs(lad) and abs(dph) < 1e-8,
          'Pf=%s' % pf)
    XR = Xs[:9] + [-Xs[9]]
    pfR = pfaffian(Mop(XR))
    check('S6d Pf(M[RX]) = conj Pf(M[X]) (reflection of axis 10)', abs(pfR - np.conj(pf)) < 1e-9 * abs(pf), 'Pf=%.6e%+.6ej  Pf(RX)=%.6e%+.6ej' % (pf.real, pf.imag, pfR.real, pfR.imag))
    check('S6e generic 10-direction configuration has a phase', abs(pf.imag) > 1e-3 * abs(pf))
    from scipy.stats import special_ortho_group
    O6 = special_ortho_group.rvs(6, random_state=7 if not OFF else 77)
    L = np.eye(10); L[4:, 4:] = O6
    XL = [sum(L[a, b] * Xs[b] for b in range(10)) for a in range(10)]
    pfL = pfaffian(Mop(XL))
    check('S6h Pf invariant under a random SO(6) of directions 5..10', abs(pfL - pf) < 1e-9 * abs(pf), 'Pf(LX)/Pf(X)=%s' % (pfL / pf))
    L2 = L.copy(); L2[9, :] *= -1
    XL2 = [sum(L2[a, b] * Xs[b] for b in range(10)) for a in range(10)]
    pfL2 = pfaffian(Mop(XL2))
    tooth('S6i improper element of O(6): Pf -> conj Pf (not invariant)', abs(pfL2 - np.conj(pf)) < 1e-9 * abs(pf) and abs(pfL2 - pf) > 1e-3 * abs(pf),
          'Pf(L2 X)/conj Pf(X)=%s' % (pfL2 / np.conj(pf)))
    A = [rnd() for _ in range(10)]
    for d, expect in ((4, 6), (7, 3), (8, 2), (9, 1)):
        lams = np.array([3e-3, 6e-3, 1.2e-2]) if d == 4 else np.array([1e-4, 2e-4, 4e-4])
        Xb = [rnd() if a < d else np.zeros((N, N), complex) for a in range(10)]
        p0 = pfaffian(Mop(Xb))
        ims = []
        for l in lams:
            ip = (pfaffian(Mop([Xb[a] + l * A[a] for a in range(10)])) / p0).imag
            im = (pfaffian(Mop([Xb[a] - l * A[a] for a in range(10)])) / p0).imag
            # parity projection in l: even part for even expected order, odd part for odd (removes the next order)
            ims.append(abs(0.5 * (ip + im)) if expect % 2 == 0 else abs(0.5 * (ip - im)))
        slope = np.polyfit(np.log(lams), np.log(ims), 1)[0]
        ok = abs(p0.imag) < 1e-9 * abs(p0) and abs(slope - expect) < 0.15 and min(ims) > 1e-13
        print('     d=%d  |Im Pf/Pf(Xb)| at l=%s: %s' % (d, lams, ['%.2e' % x for x in ims]))
        if d == 4:
            check('S6f background in 4 directions: Pf real, Im Pf(Xb+lA)/Pf(Xb) ~ l^6', ok, 'Im Pf(Xb)/|Pf|=%.1e slope=%.3f' % (abs(p0.imag) / abs(p0), slope))
        else:
            tooth('S6g background in %d directions: exponent 10-d=%d (lemma has teeth)' % (d, expect), ok, 'slope=%.3f' % slope)


if __name__ == '__main__':
    print('verify_313  offdef=%s' % OFF)
    s1(); s2(); s3(); s4(); s5(); s6()
    print('TEETH FIRED: %d' % len(FIRED))
    print('RESULT: %s' % ('ALL PASS' if not FAIL else 'FAIL ' + ', '.join(FAIL)))
