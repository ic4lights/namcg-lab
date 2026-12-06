# -*- coding: utf-8 -*-
"""Item 176 numerical checks (numpy).  Run from the repo root (about 2-4 min):
    python proposals/176-a-rank4-dm-second-quantization/dm176_num.py
One-particle space H_- = L^2(z1>0, d^2 zeta).  For product data f(x,w)=a(x)b(w) the w-factor is a common
L^2(dw) inner product, so every check below is on the z1-factor with measure z1 dz1 and
   g_a(z1) = i * ~a(z1),   ~a(z1) = int a(x) e^{i x z1} dx      (the vectors of L for real a, supp a in (0,oo)).
Operators on functions of z1 alone (w-independent): E0 = z1 d/dz1 + 1, X0/ell = i E0, -X2/ell = z1 (=P).
N1 kernel: <g_a,g_h> by z1-quadrature; Im<g_a,g_h> = pi int a h'   (locality: 0 for disjoint supports)
N2 Moebius isometry: V g_a = g_{a o phi^{-1}}, phi(x)=x/(c-x), preserves inner products of complex data with
   support in (0,c); positive control: a non-Moebius diffeomorphism of (0,c) onto (0,oo) fails
N3 entropies of coherent vectors, S = -(g, log Delta g), with log Delta from the matrix formulas
   M: log D = 2 pi i E0;  N=R(T(1)L): log D = 2 pi i E0 + 2 pi z1;  (0,c): log D = 2 pi (i E0 - z1^{-1}E0(E0-1)/c)
   against 2 pi^2 int x a'^2,  2 pi^2 int (x-1) a'^2,  2 pi^2 int x(1-x/c) a'^2;  S_M - S_N = 2 pi (g,P g) = 2 pi^2 int a'^2
N4 finite-mode check of the cited second-quantization statements (Longo, Prop. 2.1(c), Prop. 3.1) in a
   one-mode Gaussian model: relative entropy of a displaced reduced state, computed by Williamson normal form,
   equals -(h, log Delta_H h); KMS form (W^{-1} conj W)^{it} = B^{-1} Delta_H^{it} B on several random B
"""
import numpy as np
rng = np.random.default_rng(176)
OK = True
def rep(name, val, ref, tol, ctrl=None, scale=None):
    """relative error |val-ref|/scale, scale=|ref| (or the given magnitude when ref=0); a control value must
    miss the reference by more than 100*tol on the same scale (else the control is reported DEAD and fails)."""
    global OK
    sc = scale if scale is not None else (abs(ref) if ref != 0 else 1.0)
    err = abs(val - ref) / sc
    good = err < tol
    s = '%-66s %s  (val %.10g, ref %.10g, rel.err %.2e)' % (name, 'PASS' if good else 'FAIL', np.real(val), np.real(ref), err)
    if ctrl is not None:
        cerr = abs(ctrl - ref) / sc
        s += '  [control err %.2e -> %s]' % (cerr, 'FIRES' if cerr > 100 * tol else 'DEAD')
        good = good and cerr > 100 * tol
    OK &= good
    print(s)

def bump(x, lo, hi, p=0.0, q=0.0, cplx=0.0):
    u = (x - lo) / (hi - lo)
    out = np.zeros_like(x, dtype=complex)
    m = (u > 0) & (u < 1)
    um = u[m]
    out[m] = np.exp(-1.0 / (um * (1 - um))) * (1 + p * um + q * um ** 2) * np.exp(1j * cplx * um)
    return out

# z1 grid and Fourier transform by direct quadrature on a fine x grid (chunked)
Z = np.concatenate([np.linspace(0, 20, 4001)[:-1], np.linspace(20, 700, 34001)])
def ft(xg, ag):
    dx = xg[1] - xg[0]
    out = np.empty(Z.size, dtype=complex)
    for i in range(0, Z.size, 4000):
        zz = Z[i:i + 4000]
        out[i:i + 4000] = (np.exp(1j * np.outer(zz, xg)) @ ag) * dx
    return out
def zint(y):
    return np.trapezoid(y, Z) if hasattr(np, 'trapezoid') else np.trapz(y, Z)
def ip(ta, th):            # <g_a, g_h> with measure z1 dz1 (the factor i of g cancels)
    return zint(Z * np.conj(ta) * th)
def E0(tf):
    return Z * np.gradient(tf, Z, edge_order=2) + tf
def xgrid(lo, hi, n=6001):
    return np.linspace(lo, hi, n)

# ---- N1 kernel / locality
xg = xgrid(0.0, 3.0, 4001)
a = bump(xg, 0.2, 0.9, p=0.7).real
h = bump(xg, 0.5, 1.4, q=-0.5).real
h2 = bump(xg, 1.2, 2.0, p=0.3).real
ta, th, th2 = ft(xg, a), ft(xg, h), ft(xg, h2)
pi_ah = np.pi * np.trapezoid(a * np.gradient(h, xg), xg)
rep('N1 Im<g_a,g_h> = pi int a h\' (overlapping supports)', ip(ta, th).imag, pi_ah, 2e-4, ctrl=-pi_ah)
rep('N1 locality: Im<g_a,g_h2> = 0 (supp a=(0.2,0.9), supp h2=(1.2,2))', ip(ta, th2).imag, 0.0, 2e-5,
    ctrl=ip(ta, th).imag, scale=abs(ip(ta, th).imag))

# ---- N2 Moebius isometry on (0,c), c=1 and c=2.5 (off-default), complex data
for c in (1.0, 2.5):
    xs = xgrid(0.0, c, 4001)
    f1 = bump(xs, 0.15 * c, 0.6 * c, p=0.4, cplx=1.3)
    f2 = bump(xs, 0.3 * c, 0.85 * c, q=0.8, cplx=-0.7)
    phi_inv = lambda y: c * y / (1 + y)                  # inverse of phi(x) = x/(c-x)
    yg = xgrid(0.0, 0.85 / 0.15 * 1.05 + 1.0, 9001)     # support of f o phi^{-1} lies in (0, 0.85/0.15)
    F1 = bump(phi_inv(yg), 0.15 * c, 0.6 * c, p=0.4, cplx=1.3)
    F2 = bump(phi_inv(yg), 0.3 * c, 0.85 * c, q=0.8, cplx=-0.7)
    # non-Moebius control: psi(x) = (x/(c-x))^2 maps (0,c) onto (0,oo); inverse y -> c sqrt(y)/(1+sqrt(y))
    psi_inv = lambda y: c * np.sqrt(np.abs(y)) / (1 + np.sqrt(np.abs(y)))
    G1 = bump(psi_inv(yg), 0.15 * c, 0.6 * c, p=0.4, cplx=1.3)
    G2 = bump(psi_inv(yg), 0.3 * c, 0.85 * c, q=0.8, cplx=-0.7)
    t1, t2 = ft(xs, f1), ft(xs, f2)
    T1, T2 = ft(yg, F1), ft(yg, F2)
    S1, S2 = ft(yg, G1), ft(yg, G2)
    rep('N2 c=%.1f  ||V g_f1||^2 = ||g_f1||^2' % c, ip(T1, T1).real, ip(t1, t1).real, 2e-4, ctrl=ip(S1, S1).real)
    v, r = ip(T1, T2), ip(t1, t2)
    rep('N2 c=%.1f  Re<V g_f1, V g_f2> = Re<g_f1,g_f2>' % c, v.real, r.real, 2e-4, ctrl=ip(S1, S2).real)
    rep('N2 c=%.1f  Im<V g_f1, V g_f2> = Im<g_f1,g_f2>' % c, v.imag, r.imag, 2e-4, ctrl=ip(S1, S2).imag)

# ---- N3 entropies from the matrix formulas
def S_of(tf, logD):        # -(g, log Delta g) ; g = i ~f, the factor i cancels
    return -ip(tf, logD(tf))
logD_M = lambda tf: 2j * np.pi * E0(tf)
logD_N = lambda tf: 2j * np.pi * E0(tf) + 2 * np.pi * Z * tf
def logD_int(c):
    def L(tf):
        e = E0(tf)
        q = E0(e) - e
        with np.errstate(divide='ignore', invalid='ignore'):
            qq = np.where(Z > 0, q / np.where(Z > 0, Z, 1), 0.0)
        # at z1=0, E0(E0-1)~f = -i z1 ~(x^2 f') vanishes linearly; use the limit from the next points
        qq[0] = 2 * qq[1] - qq[2]
        return 2 * np.pi * (1j * e - qq / c)
    return L
xs = xgrid(0.0, 3.0, 4001)
for (lo, hi, p) in ((0.2, 0.9, 0.7), (0.05, 0.6, -0.3)):
    f = bump(xs, lo, hi, p=p).real
    tf = ft(xs, f); fp = np.gradient(f, xs)
    ref = 2 * np.pi ** 2 * np.trapezoid(xs * fp ** 2, xs)
    rep('N3 S_M(f), supp (%.2f,%.2f)  vs 2pi^2 int x f\'^2' % (lo, hi), S_of(tf, logD_M).real, ref, 2e-3,
        ctrl=S_of(tf, lambda u: -logD_M(u)).real)
    for c in (1.0, 2.5):
        if hi < c:
            refK = 2 * np.pi ** 2 * np.trapezoid(xs * (1 - xs / c) * fp ** 2, xs)
            rep('N3 S_(0,%.1f)(f) from 2pi(D-C/c)  vs 2pi^2 int x(1-x/c) f\'^2' % c, S_of(tf, logD_int(c)).real,
                refK, 3e-3, ctrl=S_of(tf, logD_int(-c)).real)
for (lo, hi) in ((1.2, 2.0), (1.05, 2.6)):
    f = bump(xs, lo, hi, q=0.6).real
    tf = ft(xs, f); fp = np.gradient(f, xs)
    refN = 2 * np.pi ** 2 * np.trapezoid((xs - 1) * fp ** 2, xs)
    SN = S_of(tf, logD_N).real; SM = S_of(tf, logD_M).real
    rep('N3 S_N(f), supp (%.2f,%.2f)  vs 2pi^2 int (x-1) f\'^2' % (lo, hi), SN, refN, 2e-3,
        ctrl=S_of(tf, lambda u: 2j * np.pi * E0(u) - 2 * np.pi * Z * u).real)
    rep('N3 S_M - S_N = 2 pi (g,Pg) = 2 pi^2 int f\'^2  (>0)', SM - SN, 2 * np.pi ** 2 * np.trapezoid(fp ** 2, xs),
        2e-3)
    rep('N3 2 pi (g,Pg) by quadrature', 2 * np.pi * zint(Z * Z * np.abs(tf) ** 2), 2 * np.pi ** 2 * np.trapezoid(fp ** 2, xs), 2e-3)

# ---- N4 finite-mode checks of the cited second-quantization statements
def mpow(Mat, z):
    w, U = np.linalg.eig(Mat)
    return U @ np.diag(np.exp(z * np.log(w.astype(complex)))) @ np.linalg.inv(U)
def delta_H(B):
    A = B @ np.linalg.inv(np.conj(B))        # S = A K (K complex conjugation): S(Bc+iBd) = Bc-iBd
    return A.T @ np.conj(A)                  # Delta = S^*S
for n in (2, 4, 6):
    for trial in range(2):
        B = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        W = np.conj(B.T) @ B                 # <Bc, Bc'> = c^T W c'
        Dl = delta_H(B)
        tt = 0.37
        lhs = np.linalg.inv(B) @ mpow(Dl, 1j * tt) @ B
        rhs = mpow(np.linalg.inv(W) @ np.conj(W), 1j * tt)
        bad = mpow(np.linalg.inv(W) @ np.conj(W), -1j * tt)
        rep('N4 n=%d #%d  B^{-1}Delta_H^{it}B = (W^{-1}conj W)^{it} (KMS form)' % (n, trial),
            np.linalg.norm(lhs - rhs), 0.0, 1e-8, ctrl=np.linalg.norm(lhs - bad))
        rep('N4 n=%d #%d  B^{-1}Delta_H^{it}B is real (H invariant)' % (n, trial), np.linalg.norm(lhs.imag), 0.0, 1e-8)
# one mode: relative entropy of a displaced Gaussian vs -(h, log Delta_H h), h in H
for trial in range(4):
    B = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
    W = np.conj(B.T) @ B
    G, Sg = W.real, W.imag                   # fields phi(Bc): <phi(h)phi(k)> = <h,k>, [phi(h),phi(k)] = 2i Im<h,k>
    s = Sg[0, 1]
    if s < 0:
        B = B[:, ::-1]; W = np.conj(B.T) @ B; G, Sg = W.real, W.imag; s = Sg[0, 1]
    V = G / (2 * s)                          # covariance of r = phi(Bc_j)/sqrt(2s), [r1,r2]=i
    nu = np.sqrt(np.linalg.det(V))
    eps = 2 * np.arctanh(1 / (2 * nu))       # coth(eps/2) = 2 nu
    M = eps * nu * np.linalg.inv(V)          # K = -log rho = 1/2 r^T M r + const
    c = rng.normal(size=2); hvec = B @ c     # h in H
    # displacement of r_j under Ad V(h): <V(h)Om, phi(k) V(h)Om> = 2 Im<h,k>
    d = np.array([2 * np.imag(np.vdot(hvec, B[:, j])) for j in range(2)]) / np.sqrt(2 * s)
    S_gauss = 0.5 * d @ M @ d
    Dl = delta_H(B)
    w_, U_ = np.linalg.eig(Dl)
    logD = U_ @ np.diag(np.log(w_.astype(complex))) @ np.linalg.inv(U_)
    S_longo = -np.vdot(hvec, logD @ hvec).real
    rep('N4 one mode #%d  S(phi_h||omega) Gaussian = -(h, log Delta_H h)' % trial, S_gauss, S_longo, 1e-8,
        ctrl=-S_longo)
print('ALL NUMERICAL CHECKS PASS' if OK else 'SOME CHECK FAILED')
