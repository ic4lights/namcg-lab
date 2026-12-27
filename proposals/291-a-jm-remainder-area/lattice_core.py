#!/usr/bin/env python3
"""Lattice core for package 291: first-order response of the replica (von Neumann) entropy of a fixed cut to a
rotation of the Gaussian state by a generator built from a gauge function chi.

Model (the canonical subclass of the proposal): one bosonic component of the flat Gaussian operator (K_w = 1),
Euclidean time x^1, chi = chi(x^2, x^3) on the theta-pair (2,3) with theta^{23} = theta.  N then commutes with the
time translations and with d/dx^0; after a Fourier transform in x^0 each mode is a 2+1 free field of mass M on the
(x^2, x^3) plane.  One such mode is put on an n x n periodic grid of spacing a = Lb/n (cell centres x = (m+1/2)a),
with the spectral dispersion w = sqrt(k^2 + M^2) and the sharp momentum cutoff |k_i| < pi/a (Nyquist row removed).

Generators, as matrices in the plane-wave basis, <k+q| G |k> = chihat_q * g(q, k), with z = q.theta.k
(q.theta.k = q_a theta^{ab} k_b = theta (q_2 k_3 - q_3 k_2)):
    full : g = 2 sin(z/2)             (i ad_chi: the undressed cut, J^{Y_h} - J^{Y_h'} = eps [i ad_chi, M_x])
    flow : g = z                      (L_s, s = theta d chi: relabelling of regions by 1 + eps s)
    rem  : g = 2 sin(z/2) - z         (N_chi = i ad_chi - L_s: the dressed cut, J'_h - J'_h' = eps [N_chi, M_x])
    rem3 : g = -z^3/24                (leading Moyal term of rem, the (J - M)_s formula of degree <= 3)
    grad : antihermitian part of 2 sin(theta q.k/2) - theta q.k  (control: third-order generator whose
           coefficient tensor d^3 chi is NOT of the Hamiltonian form (theta d)^3 chi)
Only pairs with k and k+q both inside the open Brillouin zone are kept, so every generator is exactly
antihermitian (real antisymmetric on real fields): g(-q, k+q) = -g(q, k) for full/flow/rem/rem3.
"""
import numpy as np


class Grid:
    def __init__(self, n, Lb, M, theta=1.0):
        self.n, self.Lb, self.M, self.theta = n, Lb, M, theta
        self.a = Lb / n
        self.x1d = (np.arange(n) + 0.5) * self.a
        self.m1d = np.rint(np.fft.fftfreq(n, d=1.0 / n)).astype(int)   # integer momenta, k = 2 pi m / Lb
        self.k1d = 2 * np.pi * self.m1d / Lb
        K2, K3 = np.meshgrid(self.k1d, self.k1d, indexing='ij')
        self.K2, self.K3 = K2, K3
        m2, m3 = np.meshgrid(self.m1d, self.m1d, indexing='ij')
        self.mm2, self.mm3 = m2, m3
        self.inside = (np.abs(m2) < n / 2) & (np.abs(m3) < n / 2)    # open BZ (Nyquist removed for even n)
        self.w = np.sqrt(K2 ** 2 + K3 ** 2 + M ** 2)
        self.Xk = np.where(self.inside, 0.5 / self.w, 0.0)
        self.Pk = np.where(self.inside, 0.5 * self.w, 0.0)
        # <phi(x) phi(y)> = (1/n^2) sum_k Xk e^{ik(x-y)}: function of the index difference
        self.Xf = np.real(np.fft.ifft2(self.Xk))
        self.Pf = np.real(np.fft.ifft2(self.Pk))
        X2, X3 = np.meshgrid(self.x1d, self.x1d, indexing='ij')
        self.X2, self.X3 = X2, X3

    def sites(self, pred):
        return np.flatnonzero(pred(self.X2, self.X3).ravel())

    def corr(self, F, D):
        j2, j3 = np.divmod(D, self.n)
        return F[(j2[:, None] - j2[None, :]) % self.n, (j3[:, None] - j3[None, :]) % self.n]


def chihat_gauss(G, c, ell, amp, qmax_sig=9.0):
    """Fourier-series coefficients of the periodised Gaussian amp*exp(-|x-c|^2/(2 ell^2)) on the torus."""
    n, Lb = G.n, G.Lb
    mq = int(np.ceil(qmax_sig / ell * Lb / (2 * np.pi)))
    mq = min(mq, n - 1)
    out = []
    for p in range(-mq, mq + 1):
        for r in range(-mq, mq + 1):
            q2, q3 = 2 * np.pi * p / Lb, 2 * np.pi * r / Lb
            v = amp * 2 * np.pi * ell ** 2 / Lb ** 2 * np.exp(-0.5 * ell ** 2 * (q2 * q2 + q3 * q3)) \
                * np.exp(-1j * (q2 * c[0] + q3 * c[1]))
            if abs(v) > 1e-14 * abs(amp):
                out.append((p, r, v))
    return out


def gfun(G, p, r, kind):
    th = G.theta
    q2, q3 = 2 * np.pi * p / G.Lb, 2 * np.pi * r / G.Lb
    K2, K3 = G.K2, G.K3
    z = th * (q2 * K3 - q3 * K2)
    if kind == 'full':
        return 2 * np.sin(z / 2)
    if kind == 'flow':
        return z
    if kind == 'rem':
        return 2 * np.sin(z / 2) - z
    if kind == 'rem3':
        return -z ** 3 / 24.0
    if kind == 'grad':
        y = th * (q2 * K2 + q3 * K3)
        y2 = -th * (q2 * (K2 + q2) + q3 * (K3 + q3))
        f = lambda t: 2 * np.sin(t / 2) - t
        return 0.5 * (f(y) - f(y2))
    raise ValueError(kind)


def shifted_mask(G, p, r):
    n = G.n
    s2 = G.mm2 + p
    s3 = G.mm3 + r
    return G.inside & (np.abs(s2) < n / 2) & (np.abs(s3) < n / 2), s2 % n, s3 % n


def delta_corr(G, D, chq, kind, which):
    """Exact first-order change [N, C]_{DD} of C = X or P under the generator `kind`.
    <k+q|[N,C]|k> = chihat_q g(q,k) (C_k - C_{k+q}); in sites, with F[k,x] = e^{-ikx}/n,
    [N,C](x,y) = (1/n^2) sum_q e^{iqx} sum_k Mq(k) e^{ik(x-y)}."""
    n = G.n
    Ck = G.Xk if which == 'X' else G.Pk
    j2, j3 = np.divmod(D, n)
    di2 = (j2[:, None] - j2[None, :]) % n
    di3 = (j3[:, None] - j3[None, :]) % n
    xj2, xj3 = G.x1d[j2], G.x1d[j3]
    a = G.a
    out = np.zeros((len(D), len(D)), dtype=complex)
    for p, r, v in chq:
        mask, s2, s3 = shifted_mask(G, p, r)
        g = gfun(G, p, r, kind)
        Mq = np.where(mask, v * g * (Ck - Ck[s2, s3]), 0.0)
        h = np.fft.ifft2(Mq)          # (1/n^2) sum_k Mq e^{2 pi i k.d/n} = (1/n^2) sum_k Mq e^{ik (x-y)}
        q2, q3 = 2 * np.pi * p / G.Lb, 2 * np.pi * r / G.Lb
        ph = np.exp(1j * (q2 * xj2 + q3 * xj3))
        out += ph[:, None] * h[di2, di3]
    R = out.real
    imag = np.abs(out.imag).max() / max(np.abs(R).max(), 1e-300)
    sym = np.abs(R - R.T).max() / max(np.abs(R).max(), 1e-300)
    return R, max(imag, sym)


def entropy(XD, PD):
    w, V = np.linalg.eigh(XD)
    Xh = (V * np.sqrt(np.clip(w, 0, None))) @ V.T
    nu2 = np.linalg.eigvalsh(Xh @ PD @ Xh)
    nu = np.sqrt(np.clip(nu2, 0.25 + 1e-15, None))
    a, b = nu + 0.5, nu - 0.5
    with np.errstate(divide='ignore', invalid='ignore'):
        t = np.where(b > 1e-300, b * np.log(b), 0.0)
    return float(np.sum(a * np.log(a) - t))


def dS_sites(G, D, chq, kind, eps=1e-4):
    """First-order change of S of the site cut D under X -> e^{eps N} X e^{-eps N}, P likewise (central diff).
    Returns (dS/deps, S0, worst relative imaginary/asymmetry residue of [N,X]_DD and [N,P]_DD)."""
    XD, PD = G.corr(G.Xf, D), G.corr(G.Pf, D)
    dX, e1 = delta_corr(G, D, chq, kind, 'X')
    dP, e2 = delta_corr(G, D, chq, kind, 'P')
    sp = entropy(XD + eps * dX, PD + eps * dP)
    sm = entropy(XD - eps * dX, PD - eps * dP)
    return (sp - sm) / (2 * eps), entropy(XD, PD), max(e1, e2)


# ---- dense versions (small n): full generator matrices, Jordan cut of a smoothed symbol ----

def dft_matrix(G):
    """Unitary map site basis -> plane waves: F[k, x] = e^{-i k x}/n."""
    n = G.n
    return np.exp(-1j * (np.outer(G.K2.ravel(), G.X2.ravel()) + np.outer(G.K3.ravel(), G.X3.ravel()))) / n


def dense_gen(G, chq, kind):
    n = G.n
    n2 = n * n
    Nk = np.zeros((n2, n2), dtype=complex)
    src = np.arange(n2).reshape(n, n)
    for p, r, v in chq:
        mask, s2, s3 = shifted_mask(G, p, r)
        g = gfun(G, p, r, kind)
        Nk[(s2 * n + s3)[mask], src[mask]] += v * g[mask]
    F = dft_matrix(G)
    Nx = F.conj().T @ Nk @ F
    return Nx


def dense_jordan_box(G, lo, hi, sig):
    """Jordan operator of the Gaussian-smoothed indicator of [lo,hi]^2: <k+q|J_f|k> = fhat_q cos(q.theta.k/2)."""
    n, Lb, th = G.n, G.Lb, G.theta
    n2 = n * n
    Jk = np.zeros((n2, n2), dtype=complex)
    src = np.arange(n2).reshape(n, n)

    def fh(m):
        q = 2 * np.pi * m / Lb
        if m == 0:
            return (hi - lo) / Lb
        return np.exp(-0.5 * sig ** 2 * q ** 2) * (np.exp(-1j * q * lo) - np.exp(-1j * q * hi)) / (1j * q * Lb)
    for p in range(-(n - 1), n):
        for r in range(-(n - 1), n):
            v = fh(p) * fh(r)
            if abs(v) < 1e-13:
                continue
            mask, s2, s3 = shifted_mask(G, p, r)
            q2, q3 = 2 * np.pi * p / Lb, 2 * np.pi * r / Lb
            z = th * (q2 * G.K3 - q3 * G.K2)
            Jk[(s2 * n + s3)[mask], src[mask]] += v * np.cos(z / 2)[mask]
    F = dft_matrix(G)
    return F.conj().T @ Jk @ F


def dS_subspace(G, V, Nx, eps=1e-4):
    n2 = G.n * G.n
    allD = np.arange(n2)
    X, P = G.corr(G.Xf, allD), G.corr(G.Pf, allD)
    XV, PV = V.T @ X @ V, V.T @ P @ V
    dX = V.T @ (Nx @ X - X @ Nx) @ V
    dP = V.T @ (Nx @ P - P @ Nx) @ V
    sp = entropy(XV + eps * dX, PV + eps * dP)
    sm = entropy(XV - eps * dX, PV - eps * dP)
    return (sp - sm) / (2 * eps), entropy(XV, PV)


def ellipse_fhat(c, ae, be, sig, Lb):
    """Fourier-series coefficients of the Gaussian-smoothed indicator of the ellipse ((y-c)_2/ae)^2+((y-c)_3/be)^2<1."""
    from scipy.special import j1

    def fh(p, r):
        q2, q3 = 2 * np.pi * p / Lb, 2 * np.pi * r / Lb
        qq = np.hypot(ae * q2, be * q3)
        base = np.pi * ae * be if qq == 0 else 2 * np.pi * ae * be * j1(qq) / qq
        return base / Lb ** 2 * np.exp(-0.5 * sig ** 2 * (q2 * q2 + q3 * q3)) * np.exp(-1j * (q2 * c[0] + q3 * c[1]))
    return fh


def dense_symbol_cut(G, fh, moyal):
    """Range of the spectral projection at 1/2 of J_f (moyal=True: <k+q|J_f|k> = fhat_q cos(q.theta.k/2)) or of the
    band-limited multiplication M_f (moyal=False: cos -> 1).  Returns an orthonormal real basis V (columns)."""
    n, th = G.n, G.theta
    n2 = n * n
    Jk = np.zeros((n2, n2), dtype=complex)
    src = np.arange(n2).reshape(n, n)
    for p in range(-(n - 1), n):
        for r in range(-(n - 1), n):
            v = fh(p, r)
            if abs(v) < 1e-14:
                continue
            mask, s2, s3 = shifted_mask(G, p, r)
            if moyal:
                q2, q3 = 2 * np.pi * p / G.Lb, 2 * np.pi * r / G.Lb
                fac = np.cos(th * (q2 * G.K3 - q3 * G.K2) / 2)[mask]
            else:
                fac = 1.0
            Jk[(s2 * n + s3)[mask], src[mask]] += v * fac
    F = dft_matrix(G)
    J = F.conj().T @ Jk @ F
    asym = np.abs(J.imag).max()
    J = 0.5 * (J.real + J.real.T)
    w, U = np.linalg.eigh(J)
    gap = np.min(np.abs(w - 0.5))
    return U[:, w > 0.5], asym, gap
