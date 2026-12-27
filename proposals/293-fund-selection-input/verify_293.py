#!/usr/bin/env python3
"""Package 293 r1 checks (numerical; checks, not proofs).  Run from anywhere:
    python proposals/293-fund-selection-input/verify_293.py
Writes nothing.  Uses numpy/scipy only.

Objects.  For a tuple of self-adjoint N x N matrices X^mu (mu = 1..d) acting on phi in M_N(C) (vec row-major):
    L_A = A (x) 1,  R_A = 1 (x) A^T,  J_mu = (L_{X^mu} + R_{X^mu})/2.
Weyl functional calculus of the tuple J (no selection, no form):
    f(J) = (2 pi)^{-d} int fhat(k) exp(i k.J) dk,   fhat(k) = int f(y) exp(-i k.y) dy.
Checks
  C1  exp(i k.J) = L_W R_W with W = exp(i k.X/2)            (exact identity; X non-commuting)
  C2  commuting tuple: Weyl calculus = joint spectral calculus (quadrature)
  C3  covariance  f(J^{U X U*}) = Ad_U f(J^X) Ad_U^*          (quadrature, non-commuting X)
  C4  reality: f real -> f(J) self-adjoint and f(J)(phi^dagger) = (f(J) phi)^dagger
  C5  affine covariance with NO form: f(J^{M X + c}) = (f o a)(J^X), a(y) = M y + c, M a 1+1 boost
      (independent quadratures of f and f o a with their own Fourier transforms)
  C6  norm bound ||f(J)|| <= (2 pi)^{-d} ||fhat||_1 and non-idempotence for non-commuting X
  C7  first-order (Duhamel) derivative of the Weyl calculus at the commuting multiplication tuple M_y along
      V = (Jordan - Mult)_g, g = c e^{i q.y}:   closed form
        D_f[V] phi(y) = e^{i q.y} [ 1/2 int_0^1 (c.grad f)(y+u b) du phi(y+b)
                                   + 1/2 int_0^1 (c.grad f)(y-u b) du phi(y-b) - (c.grad f)(y) phi(y) ],
      b = theta_0 q / 2, compared with a finite-difference derivative of the quadrature Weyl calculus on a
      2-d grid (interior points), and its support: zero where f is constant within distance |b|.
  C8  plane-wave factor of (Jordan - Mult)_{e^{iq.y}} on e^{ik.y} is cos(k.b) - 1: nonzero for generic k
"""
import numpy as np
from scipy.linalg import expm

rng = np.random.default_rng(293)
OK = []


def rep(name, ok, val):
    OK.append(ok)
    print('%-4s %-5s %s' % (name, 'PASS' if ok else 'FAIL', val))


def herm(N):
    A = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
    return (A + A.conj().T) / 2


def L(A):
    return np.kron(A, np.eye(A.shape[0]))


def R(A):
    return np.kron(np.eye(A.shape[0]), A.T)


def Jtuple(X):
    return [(L(x) + R(x)) / 2 for x in X]


N, d = 5, 2
X = [herm(N), herm(N)]
J = Jtuple(X)
comm = np.linalg.norm(J[0] @ J[1] - J[1] @ J[0])

# C1
err = 0.0
for _ in range(5):
    k = rng.normal(size=d) * 2
    kJ = sum(kk * jj for kk, jj in zip(k, J))
    W = expm(0.5j * sum(kk * xx for kk, xx in zip(k, X)))
    err = max(err, np.linalg.norm(expm(1j * kJ) - L(W) @ R(W)))
rep('C1', err < 1e-10, 'max ||exp(ik.J) - L_W R_W|| = %.2e  (||[J1,J2]|| = %.3f, non-commuting)' % (err, comm))


# Gaussian Weyl calculus by Gauss-Hermite quadrature in k.
def weyl_gauss(Xt, m, P, n=48):
    """f(y) = exp(-(y-m).P.(y-m)/2), d = 2; returns f(J^{Xt})."""
    Sig = np.linalg.inv(P)
    Rc = np.linalg.cholesky(Sig)                      # Sig = Rc Rc^T
    T = np.linalg.inv(Rc).T                           # k = T z  ->  k.Sig.k = z.z
    z, wz = np.polynomial.hermite_e.hermegauss(n)     # weight exp(-z^2/2)
    pref = (2 * np.pi) ** (d / 2) / np.sqrt(np.linalg.det(P)) * abs(np.linalg.det(T)) / (2 * np.pi) ** d
    out = np.zeros((N * N, N * N), complex)
    for i in range(n):
        for j in range(n):
            k = T @ np.array([z[i], z[j]])
            if np.linalg.norm(k) > 60:
                continue
            W = expm(0.5j * (k[0] * Xt[0] + k[1] * Xt[1]))
            out += wz[i] * wz[j] * np.exp(-1j * k @ m) * (L(W) @ R(W))
    return pref * out


m0 = np.array([0.2, -0.1])
s = 0.9
P0 = np.eye(2) / s ** 2

# C2 commuting reduction
Xc = [np.diag(rng.normal(size=N)), np.diag(rng.normal(size=N))]
Fc = weyl_gauss(Xc, m0, P0)
ev = [np.diag(j) for j in Jtuple(Xc)]
joint = np.diag(np.exp(-((ev[0] - m0[0]) ** 2 + (ev[1] - m0[1]) ** 2) / (2 * s ** 2)))
rep('C2', np.linalg.norm(Fc - joint) < 1e-8, 'commuting tuple: ||Weyl - joint|| = %.2e' % np.linalg.norm(Fc - joint))

# C3 covariance
F = weyl_gauss(X, m0, P0)
U = expm(1j * herm(N))
XU = [U @ x @ U.conj().T for x in X]
FU = weyl_gauss(XU, m0, P0)
AdU = np.kron(U, U.conj())
e3 = np.linalg.norm(FU - AdU @ F @ AdU.conj().T)
rep('C3', e3 < 1e-8, '||f(J^{UXU*}) - Ad_U f(J^X) Ad_U*|| = %.2e' % e3)

# C4 reality
e4a = np.linalg.norm(F - F.conj().T)
phi = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
lhs = (F @ phi.conj().T.reshape(-1)).reshape(N, N)
rhs = (F @ phi.reshape(-1)).reshape(N, N).conj().T
e4b = np.linalg.norm(lhs - rhs)
rep('C4', e4a < 1e-8 and e4b < 1e-8, 'self-adjoint %.2e; dagger-commuting %.2e' % (e4a, e4b))

# C5 affine covariance with a 1+1 boost (no metric, no form)
r = 0.6
M = np.array([[np.cosh(r), np.sinh(r)], [np.sinh(r), np.cosh(r)]])
c = np.array([0.3, -0.25])
XM = [M[0, 0] * X[0] + M[0, 1] * X[1] + c[0] * np.eye(N), M[1, 0] * X[0] + M[1, 1] * X[1] + c[1] * np.eye(N)]
lhs = weyl_gauss(XM, m0, P0)
# (f o a)(y) = exp(-(My+c-m0).P0.(My+c-m0)/2) = Gaussian with P = M^T P0 M, mean M^{-1}(m0 - c)
rhs = weyl_gauss(X, np.linalg.solve(M, m0 - c), M.T @ P0 @ M)
e5 = np.linalg.norm(lhs - rhs)
rep('C5', e5 < 1e-7, '||f(J^{MX+c}) - (f o a)(J^X)||, M = boost(0.6): %.2e' % e5)

# C6 norm bound and non-idempotence
nrm = np.linalg.norm(F, 2)
spec = np.linalg.eigvalsh((F + F.conj().T) / 2)
g2 = weyl_gauss(X, m0, 2 * P0)                       # f^2 for this Gaussian
e6 = np.linalg.norm(F @ F - g2)
rep('C6', nrm <= 1 + 1e-9, '||f(J)|| = %.4f <= 1 = (2pi)^-2 ||fhat||_1; spec in [%.4f, %.4f]; '
    '||f(J)^2 - (f^2)(J)|| = %.3e (Weyl calculus not multiplicative for non-commuting X)'
    % (nrm, spec.min(), spec.max(), e6))

# C7 Duhamel derivative along (Jordan - Mult)_g on a 2-d grid (zero padding), interior comparison
n = 14
ys = np.arange(n) - (n - 1) / 2
Y1, Y2 = np.meshgrid(ys, ys, indexing='ij')
y1, y2 = Y1.reshape(-1), Y2.reshape(-1)
dim = n * n
theta0 = np.array([[0, 1.0], [-1.0, 0]]) * 2.0
qv = np.array([0.7, -0.4])
b = theta0 @ qv / 2.0
bi = np.rint(b).astype(int)
b = bi.astype(float)                       # choose q so that b is a lattice vector
qv = np.linalg.solve(theta0, 2 * b)
cvec = np.array([0.5 + 0.2j, -0.3 + 0.1j])


def shift(v):
    S = np.zeros((dim, dim))
    for i in range(n):
        for j in range(n):
            ii, jj = i + v[0], j + v[1]
            if 0 <= ii < n and 0 <= jj < n:
                S[i * n + j, ii * n + jj] = 1.0     # (S phi)(y) = phi(y + v)
    return S


Sp, Sm = shift(bi), shift(-bi)
Eq = np.diag(np.exp(1j * (qv[0] * y1 + qv[1] * y2)))
Vs = Eq @ (0.5 * (Sp + Sm) - np.eye(dim))           # scalar part of (Jordan - Mult)_{e^{iq.y}}
mf = np.array([0.4, -0.3])
sf = 1.6


def f(yy1, yy2):
    return np.exp(-((yy1 - mf[0]) ** 2 + (yy2 - mf[1]) ** 2) / (2 * sf ** 2))


def cgradf(yy1, yy2):
    return f(yy1, yy2) * (-(cvec[0] * (yy1 - mf[0]) + cvec[1] * (yy2 - mf[1])) / sf ** 2)


z, wz = np.polynomial.hermite_e.hermegauss(40)
Dnum = np.zeros((dim, dim), complex)
T0 = [np.diag(y1), np.diag(y2)]
for i in range(len(z)):
    for j in range(len(z)):
        k = np.array([z[i], z[j]]) / sf
        if np.linalg.norm(k) > 12:
            continue
        w = wz[i] * wz[j] * np.exp(-1j * k @ mf) * sf ** 2 / (2 * np.pi) / sf ** 2
        A0 = 1j * (k[0] * T0[0] + k[1] * T0[1])
        B = 1j * (k @ cvec) * Vs
        big = np.block([[A0, B], [np.zeros_like(A0), A0]])
        Dnum += w * expm(big)[:dim, dim:]          # Van Loan: exact Frechet derivative of expm
uu, wu = np.polynomial.legendre.leggauss(30)
uu, wu = (uu + 1) / 2, wu / 2
Ip = sum(wk * cgradf(y1 + uk * b[0], y2 + uk * b[1]) for uk, wk in zip(uu, wu))
Im = sum(wk * cgradf(y1 - uk * b[0], y2 - uk * b[1]) for uk, wk in zip(uu, wu))
Dcf = Eq @ (0.5 * np.diag(Ip) @ Sp + 0.5 * np.diag(Im) @ Sm - np.diag(cgradf(y1, y2)))
inner = [(i * n + j) for i in range(n) for j in range(n)
         if abs(bi[0]) <= i < n - abs(bi[0]) and abs(bi[1]) <= j < n - abs(bi[1])]
e7 = np.abs(Dnum[inner] - Dcf[inner]).max()
rel = e7 / np.abs(Dcf[inner]).max()
rep('C7a', rel < 1e-8, 'b = %s; Duhamel derivative vs closed form, interior rows: max abs %.2e (rel %.2e)'
    % (bi.tolist(), e7, rel))
# support: replace f by a function constant (=1) on a disc of radius 4 and 0 outside radius 6 (smooth step);
# rows at points farther than |b| from the transition annulus vanish in the closed form
rad = np.hypot(y1, y2)


def step(rr):
    t = np.clip((rr - 4.0) / 2.0, 0, 1)
    return 1 - t * t * (3 - 2 * t)


def cgrad_step(yy1, yy2, h=1e-5):
    g1 = (step(np.hypot(yy1 + h, yy2)) - step(np.hypot(yy1 - h, yy2))) / (2 * h)
    g2 = (step(np.hypot(yy1, yy2 + h)) - step(np.hypot(yy1, yy2 - h))) / (2 * h)
    return cvec[0] * g1 + cvec[1] * g2


Ip = sum(wk * cgrad_step(y1 + uk * b[0], y2 + uk * b[1]) for uk, wk in zip(uu, wu))
Im = sum(wk * cgrad_step(y1 - uk * b[0], y2 - uk * b[1]) for uk, wk in zip(uu, wu))
Dst = Eq @ (0.5 * np.diag(Ip) @ Sp + 0.5 * np.diag(Im) @ Sm - np.diag(cgrad_step(y1, y2)))
bn = np.linalg.norm(b)
far = (rad < 4.0 - bn - 1e-9) | (rad > 6.0 + bn + 1e-9)
mx_far = np.abs(Dst[far]).max() if far.any() else 0.0
mx_near = np.abs(Dst[~far]).max()
rep('C7b', mx_far < 1e-12 and mx_near > 1e-3, 'smooth step (1 on r<4, 0 on r>6), |b| = %.2f: max row entry '
    'off the thickened layer %.1e, on it %.3f' % (bn, mx_far, mx_near))

# C8 plane-wave factor of (Jordan - Mult) on e^{ik.y}
th = np.array([[0, 1.0], [-1.0, 0]])
q = np.array([0.3, 0.8])
ks = rng.normal(size=(1000, 2)) * 3
fac = np.cos(ks @ (th @ q / 2)) - 1
rep('C8', (np.abs(fac) > 1e-6).mean() > 0.99, 'fraction of random k with |cos(k.b)-1| > 1e-6: %.3f'
    % (np.abs(fac) > 1e-6).mean())

print('ALL PASS' if all(OK) else 'SOME FAIL')
