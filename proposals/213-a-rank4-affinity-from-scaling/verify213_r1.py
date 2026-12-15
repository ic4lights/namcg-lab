# -*- coding: utf-8 -*-
"""Verification pack for proposal 213 r1 (Problem A, rank-4 point): the scaling property
replaces the affinity property modulo constant shifts; smoothness does not.

Usage: python verify213_r1.py [N] [seed] [s]      (defaults 5 213 0.7)

Finite-matrix analogues (H = C^N, gauge group U(N)) of the infinite-dimensional statements, plus
symbolic checks on the rank-4 realization. Each check prints PASS/FAIL; teeth (counterexamples)
are printed as CTRL lines and must fire.

V1  gamma_{V_theta} = (cos th - 1) A(v) + sin th B(v) for V_theta = 1 + (e^{i th}-1) P_v (exact identity)
V2  span{V X V* - X} = (traceless)^4 iff the X_k are linearly independent modulo 1 (teeth: dependent X)
V3  the constructive step: -[P_w,[P_v,X]] = M(beta), beta_k = <w, X_k v>; complex span of beta's = C^4
V4  Tr(V X V* - X) = 0 for V - 1 supported on a small subspace E, X not preserving E (infinite-dim style)
V5  commutant of Ad_{U(N)} on traceless Hermitian matrices (real-linear) is 1-dimensional (teeth: torus only)
V6  positive family T = Y + sigma(Tr a) e_0, sigma nonlinear positively homogeneous: (S),(G),(K) hold,
    translation identity holds, additive along traceless directions, NOT affine
V7  teeth (S)+(K) without (G): homogeneous configuration-dependent shift |<u,(Y_2-X_2)u>| (item-204 type)
V8  teeth (S)+Ad-covariance without configuration-level (G): N(a) = a + eps e_2 (a_2^3 - ...)/Tr a_2^2
V9  smoothness no-go: T_s(Y) = e^{s[Y_2,Y_3]} Y e^{-s[Y_2,Y_3]} with [X_2,X_3]=0: (G),(K),T(X)=X, group law;
    (S) fails; second t-derivative of the X_2 component at X along t P_u e_3 has <u,.u> = -2 s^2 l^3 kappa_3
    (finite analogue with X_2 = -l Z, Z diagonal); kappa_3 = 0 control
V10 identity <u,[D,[D,Z]]u> = 2 kappa_3(u), D = [Z,P_u], for random Hermitian Z (and symbolic in moments)
V11 linear independence modulo 1 of X_0..X_3 of the rank-4 realization on test functions (sympy)
V12 residual step: rho(x,c) = R x forced by two base vectors u0, u1 (symbolic)
"""
import sys
import numpy as np
from scipy.linalg import expm
import sympy as sp

N = int(sys.argv[1]) if len(sys.argv) > 1 else 5
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 213
S = float(sys.argv[3]) if len(sys.argv) > 3 else 0.7
rng = np.random.default_rng(SEED)
FAIL = []
TOL = 1e-9


def check(name, ok, info=''):
    print('%s %s %s' % ('PASS' if ok else 'FAIL', name, info))
    if not ok:
        FAIL.append(name)


def herm(n):
    a = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    return (a + a.conj().T) / 2


def unit(n):
    v = rng.normal(size=n) + 1j * rng.normal(size=n)
    return v / np.linalg.norm(v)


def unitary(n):
    return expm(1j * herm(n))


def proj(v):
    return np.outer(v, v.conj())


def comm(a, b):
    return a @ b - b @ a


def real_vec(tup):
    """4-tuple of Hermitian matrices -> real vector (real-linear coordinates)."""
    return np.concatenate([np.concatenate([m.real.ravel(), m.imag.ravel()]) for m in tup])


W = np.array([-1.0, 1.0, 1.0, 1.0])
I = np.eye(N)


def S_kin(Y):
    tot = 0.0
    for k in range(4):
        for l in range(4):
            c = comm(Y[k], Y[l])
            tot += W[k] * W[l] * np.trace(c @ c).real
    return -0.25 * tot


X = [herm(N) for _ in range(4)]

# ---- V1 -------------------------------------------------------------------
v = unit(N)
P = proj(v)
ok = True
for th in (0.3, 1.1, np.pi / 2, np.pi, 2.5):
    V = I + (np.exp(1j * th) - 1) * P
    for k in range(4):
        g = V @ X[k] @ V.conj().T - X[k]
        A = P @ X[k] + X[k] @ P - 2 * P @ X[k] @ P
        B = 1j * comm(P, X[k])
        ok &= np.allclose(g, (np.cos(th) - 1) * A + np.sin(th) * B, atol=TOL)
check('V1 gamma_theta = (cos-1)A + sin B', ok)

# ---- V2 -------------------------------------------------------------------
def span_dim(Xs, samples):
    rows = []
    for _ in range(samples):
        V = unitary(N)
        rows.append(real_vec([V @ x @ V.conj().T - x for x in Xs]))
    return np.linalg.matrix_rank(np.array(rows), tol=1e-8)


def rank_mod1(Xs):
    return np.linalg.matrix_rank(np.array([real_vec([x - np.trace(x) / N * I]) for x in Xs]), tol=1e-8)


RK = rank_mod1(X)
target = RK * (N * N - 1)
print('INFO rank of X_0..X_3 modulo 1: %d (4 needs N >= 3; at N = 2 traceless Hermitian is 3-dimensional)' % RK)
d = span_dim(X, 4 * (N * N - 1) + 40)
check('V2 span{VXV*-X} has dim rank_mod1 * (N^2-1) (= 4(N^2-1) when independent)', d == target, '(dim %d, target %d)' % (d, target))
Xdep = [X[0], X[1], X[2], 2.0 * X[2] + 3.0 * I]
d2 = span_dim(Xdep, 4 * (N * N - 1) + 40)
t2 = rank_mod1(Xdep) * (N * N - 1)
print('CTRL V2 teeth: X_3 = 2X_2 + 3: dim %d = rank_mod1 %d x (N^2-1), < 4(N^2-1) -> %s' % (d2, rank_mod1(Xdep), 'FIRED' if (d2 == t2 and d2 < 4 * (N * N - 1)) else 'NOT FIRED'))
if not (d2 == t2 and d2 < 4 * (N * N - 1)):
    FAIL.append('V2 teeth')
# rank-one phase gates only (the generators used in the proof)
rows = []
for _ in range(4 * (N * N - 1) + 40):
    w_ = unit(N)
    Vg = I + (np.exp(1j * rng.uniform(0, 2 * np.pi)) - 1) * proj(w_)
    rows.append(real_vec([Vg @ x @ Vg.conj().T - x for x in X]))
d3 = np.linalg.matrix_rank(np.array(rows), tol=1e-8)
check('V2b span over rank-one phase gates = rank_mod1 * (N^2-1)', d3 == target, '(dim %d)' % d3)
# traces of gamma_V vanish
V = unitary(N)
check('V2c Tr(VX_kV*-X_k)=0', all(abs(np.trace(V @ x @ V.conj().T - x)) < 1e-9 for x in X))

# ---- V3 -------------------------------------------------------------------
v = unit(N)
w0 = unit(N)
w0 = w0 - (v.conj() @ w0) * v
w0 /= np.linalg.norm(w0)
Pv, Pw = proj(v), proj(w0)
beta = np.array([w0.conj() @ X[k] @ v for k in range(4)])
ok = True
for k in range(4):
    lhs = -comm(Pw, comm(Pv, X[k]))
    rhs = beta[k] * np.outer(w0, v.conj()) + np.conj(beta[k]) * np.outer(v, w0.conj())
    ok &= np.allclose(lhs, rhs, atol=TOL)
check('V3a -[P_w,[P_v,X_k]] = beta_k|w><v| + h.c.', ok)
# phase on w multiplies beta by e^{i phi}
phi = 0.83
Vp = I + (np.exp(1j * phi) - 1) * Pw
ok = True
for k in range(4):
    lhs = Vp @ (-comm(Pw, comm(Pv, X[k]))) @ Vp.conj().T
    b2 = np.exp(1j * phi) * beta[k]
    rhs = b2 * np.outer(w0, v.conj()) + np.conj(b2) * np.outer(v, w0.conj())
    ok &= np.allclose(lhs, rhs, atol=TOL)
check('V3b Ad(phase on w) M(beta) = M(e^{i phi} beta)', ok)
# also i[P_w, s] extracted from Ad_{V_theta} s - s at theta = pi/2 and pi
s_t = [1j * comm(Pv, x) for x in X]
ok = True
for k in range(4):
    g = lambda th: (I + (np.exp(1j * th) - 1) * Pw) @ s_t[k] @ (I + (np.exp(1j * th) - 1) * Pw).conj().T - s_t[k]
    ok &= np.allclose(g(np.pi / 2) - g(np.pi) / 2, 1j * comm(Pw, s_t[k]), atol=TOL)
check('V3c i[P_w,s] = (Ad_{pi/2} s - s) - (Ad_pi s - s)/2', ok)
betas = []
for _ in range(12):
    vv = unit(N)
    ww = unit(N)
    ww = ww - (vv.conj() @ ww) * vv
    ww /= np.linalg.norm(ww)
    betas.append([ww.conj() @ X[k] @ vv for k in range(4)])
rk = np.linalg.matrix_rank(np.array(betas), tol=1e-8)
check('V3d complex span of beta vectors = C^rank_mod1 (C^4 when independent)', rk == RK, '(rank %d)' % rk)
betas_dep = []
for _ in range(12):
    vv = unit(N)
    ww = unit(N)
    ww = ww - (vv.conj() @ ww) * vv
    ww /= np.linalg.norm(ww)
    betas_dep.append([ww.conj() @ Xdep[k] @ vv for k in range(4)])
rkd = np.linalg.matrix_rank(np.array(betas_dep), tol=1e-8)
print('CTRL V3d teeth: dependent X gives complex rank %d < 4 -> %s' % (rkd, 'FIRED' if rkd < 4 else 'NOT FIRED'))
if not rkd < 4:
    FAIL.append('V3d teeth')

# ---- V4 -------------------------------------------------------------------
NB, dE = 40, 3
Xb = herm(NB)
VE = expm(1j * herm(dE))
Vb = np.eye(NB, dtype=complex)
Vb[:dE, :dE] = VE
Db = Vb @ Xb @ Vb.conj().T - Xb
check('V4 Tr(VXV*-X)=0, V-1 on E, X not preserving E', abs(np.trace(Db)) < 1e-9 and np.linalg.matrix_rank(Db, tol=1e-9) <= 2 * dE,
      '(|tr| %.1e, rank %d)' % (abs(np.trace(Db)), np.linalg.matrix_rank(Db, tol=1e-9)))

# ---- V5 -------------------------------------------------------------------
def su_basis(n):
    B = []
    for i in range(n):
        for j in range(i + 1, n):
            m = np.zeros((n, n), complex); m[i, j] = m[j, i] = 1; B.append(m)
            m = np.zeros((n, n), complex); m[i, j] = -1j; m[j, i] = 1j; B.append(m)
    for i in range(n - 1):
        m = np.zeros((n, n), complex); m[i, i] = 1; m[i + 1, i + 1] = -1; B.append(m)
    return B


def commutant_dim(n, gens):
    Bs = su_basis(n)
    G = np.array([np.concatenate([b.real.ravel(), b.imag.ravel()]) for b in Bs]).T
    pinv = np.linalg.pinv(G)
    dim = len(Bs)
    eqs = []
    for V in gens:
        Ad = np.array([pinv @ np.concatenate([(V @ b @ V.conj().T).real.ravel(), (V @ b @ V.conj().T).imag.ravel()]) for b in Bs]).T
        # L Ad - Ad L = 0, L a dim x dim real matrix -> kron form
        eqs.append(np.kron(Ad.T, np.eye(dim)) - np.kron(np.eye(dim), Ad))
    M = np.vstack(eqs)
    return dim * dim - np.linalg.matrix_rank(M, tol=1e-7)


n5 = min(N, 4)
cd = commutant_dim(n5, [unitary(n5) for _ in range(3)])
check('V5 commutant of Ad_U(N) on traceless Hermitian is 1-dim (N=%d)' % n5, cd == 1, '(dim %d)' % cd)
tor = [np.diag(np.exp(1j * rng.uniform(0, 6, size=n5))) for _ in range(3)]
cdt = commutant_dim(n5, tor)
print('CTRL V5 teeth: diagonal torus only -> commutant dim %d > 1 -> %s' % (cdt, 'FIRED' if cdt > 1 else 'NOT FIRED'))
if not cdt > 1:
    FAIL.append('V5 teeth')

# ---- maps on configurations Y = X + a (finite analogue: constant shifts are part of a) -------
def dil(Y, t):
    return [X[k] + t * (Y[k] - X[k]) for k in range(4)]


def conj(V, Y):
    return [V @ y @ V.conj().T for y in Y]


def resid_S(T, Y, t):
    lhs = T(dil(Y, t))
    rhs = dil(T(Y), t)
    return max(np.abs(lhs[k] - rhs[k]).max() for k in range(4))


def resid_G(T, Y, V):
    lhs = T(conj(V, Y))
    rhs = conj(V, T(Y))
    return max(np.abs(lhs[k] - rhs[k]).max() for k in range(4))


def resid_K(T, Y):
    return abs(S_kin(T(Y)) - S_kin(Y))


def rand_Y(scale=0.5):
    return [X[k] + scale * herm(N) for k in range(4)]


def traceless(m):
    return m - np.trace(m) / N * I


# ---- V6 positive family ----------------------------------------------------
def sigma(x):
    return abs(x[2]) + max(x[3].real, 0.0)


def T_sig(Y):
    x = [np.trace(Y[k] - X[k]).real for k in range(4)]
    out = list(Y)
    out[0] = Y[0] + sigma(x) * I
    return out


Y1 = rand_Y()
Vr = unitary(N)
rS = max(resid_S(T_sig, Y1, t) for t in (0.3, 1.7, 4.0))
rG = resid_G(T_sig, Y1, Vr)
rK = resid_K(T_sig, Y1)
check('V6a T_sigma satisfies (S),(G),(K)', rS < 1e-9 and rG < 1e-9 and rK < 1e-8, '(%.1e %.1e %.1e)' % (rS, rG, rK))


def Nmap(T, f):
    return [T([X[k] + f[k] for k in range(4)])[k] - X[k] for k in range(4)]


f1 = [0.4 * herm(N) for _ in range(4)]
g_tl = [traceless(0.4 * herm(N)) for _ in range(4)]
lhs = Nmap(T_sig, [f1[k] + g_tl[k] for k in range(4)])
rhs = [Nmap(T_sig, f1)[k] + Nmap(T_sig, g_tl)[k] for k in range(4)]
check('V6b T_sigma additive along traceless directions', max(np.abs(lhs[k] - rhs[k]).max() for k in range(4)) < 1e-9)
gam = [Vr @ X[k] @ Vr.conj().T - X[k] for k in range(4)]
r = -1.37
lhs = Nmap(T_sig, [f1[k] + r * gam[k] for k in range(4)])
rhs = [Nmap(T_sig, f1)[k] + r * gam[k] for k in range(4)]
check('V6c translation identity N(f + r gamma_V) = N(f) + r gamma_W (U=1)', max(np.abs(lhs[k] - rhs[k]).max() for k in range(4)) < 1e-9)
h1 = [0 * I, 0 * I, I / N, 0 * I]
h2 = [0 * I, 0 * I, -I / N, 0 * I]
nonaff = np.abs(Nmap(T_sig, [h1[k] + h2[k] for k in range(4)])[0] - Nmap(T_sig, h1)[0] - Nmap(T_sig, h2)[0]).max()
print('CTRL V6d T_sigma is not affine (trace sector): additivity defect %.3f -> %s' % (nonaff, 'FIRED' if nonaff > 0.5 else 'NOT FIRED'))
if not nonaff > 0.5:
    FAIL.append('V6d teeth')

# ---- V7 teeth: homogeneous, not covariant ------------------------------------
u7 = unit(N)


def T_abs(Y):
    out = list(Y)
    out[0] = Y[0] + S * abs((u7.conj() @ (Y[2] - X[2]) @ u7).real) * I
    return out


rS7 = max(resid_S(T_abs, Y1, t) for t in (0.3, 1.7))
rK7 = resid_K(T_abs, Y1)
rG7 = resid_G(T_abs, Y1, Vr)
check('V7a item-204-type shift satisfies (S) and (K)', rS7 < 1e-9 and rK7 < 1e-8)
print('CTRL V7b it violates (G): residual %.3e -> %s' % (rG7, 'FIRED' if rG7 > 1e-6 else 'NOT FIRED'))
if not rG7 > 1e-6:
    FAIL.append('V7 teeth')

# ---- V8 teeth: homogeneous + Ad-covariant N, configuration-level (G) fails ---
EPS = 0.3


def N_cub(f):
    a2 = f[2]
    q = np.trace(a2 @ a2).real
    extra = np.zeros_like(a2) if q < 1e-14 else EPS * traceless(a2 @ a2 @ a2) / q
    out = list(f)
    out[2] = f[2] + extra
    return out


def T_cub(Y):
    f = [Y[k] - X[k] for k in range(4)]
    n = N_cub(f)
    return [X[k] + n[k] for k in range(4)]


rS8 = max(resid_S(T_cub, Y1, t) for t in (0.3, 1.7))
fA = [0.4 * herm(N) for _ in range(4)]
lin = N_cub([Vr @ x @ Vr.conj().T for x in fA])
rl = conj(Vr, N_cub(fA))
rAd = max(np.abs(lin[k] - rl[k]).max() for k in range(4))
rG8 = resid_G(T_cub, Y1, Vr)
check('V8a cubic map satisfies (S) and linear Ad-covariance', rS8 < 1e-9 and rAd < 1e-9, '(%.1e %.1e)' % (rS8, rAd))
print('CTRL V8b it violates configuration-level (G): residual %.3e -> %s' % (rG8, 'FIRED' if rG8 > 1e-6 else 'NOT FIRED'))
if not rG8 > 1e-6:
    FAIL.append('V8 teeth')

# ---- V9 smoothness no-go ----------------------------------------------------
ELL = 0.9
zdiag = rng.normal(size=N)
zdiag2 = rng.normal(size=N)
Xs = [herm(N), herm(N), -ELL * np.diag(zdiag).astype(complex), -ELL * np.diag(zdiag2).astype(complex)]


def T_exp(Y, s=S):
    H = comm(Y[2], Y[3])
    V = expm(s * H)
    return [V @ y @ V.conj().T for y in Y]


Xsave = X
X = Xs
Y9 = rand_Y(0.3)
r_fix = max(np.abs(T_exp(Xs)[k] - Xs[k]).max() for k in range(4))
rG9 = resid_G(T_exp, Y9, Vr)
rK9 = resid_K(T_exp, Y9)
grp = max(np.abs(T_exp(T_exp(Y9, 0.4), 0.5)[k] - T_exp(Y9, 0.9)[k]).max() for k in range(4))
check('V9a T_exp fixes X, satisfies (G) with U=1 and (K), one-parameter group', r_fix < 1e-12 and rG9 < 1e-9 and rK9 < 1e-7 and grp < 1e-9,
      '(%.1e %.1e %.1e %.1e)' % (r_fix, rG9, rK9, grp))
rS9 = resid_S(T_exp, Y9, 2.0)
print('CTRL V9b T_exp violates (S): residual %.3e -> %s' % (rS9, 'FIRED' if rS9 > 1e-6 else 'NOT FIRED'))
if not rS9 > 1e-6:
    FAIL.append('V9b teeth')
u9 = unit(N)
Pu = proj(u9)
a = [0 * I, 0 * I, 0 * I, Pu]


def comp2(t):
    return T_exp([Xs[k] + t * a[k] for k in range(4)])[2] - Xs[2]


hstep = 1e-3
d2 = (comp2(hstep) - 2 * comp2(0.0) + comp2(-hstep)) / hstep ** 2
pr = np.abs(u9) ** 2
m1, m2, m3 = (pr * zdiag).sum(), (pr * zdiag ** 2).sum(), (pr * zdiag ** 3).sum()
k3 = m3 - 3 * m1 * m2 + 2 * m1 ** 3
val = (u9.conj() @ d2 @ u9).real
pred = -2 * S ** 2 * ELL ** 3 * k3
check('V9c <u, d^2/dt^2 T(X+tP_u e_3)_2 u> = -2 s^2 l^3 kappa_3', abs(val - pred) < 1e-4 * max(1, abs(pred)), '(%.6f vs %.6f)' % (val, pred))
H1 = comm(Xs[2], Pu)
exact2 = S ** 2 * comm(H1, comm(H1, Xs[2]))
check('V9d second derivative equals s^2 [H1,[H1,X_2]] (finite difference)', np.abs(d2 - exact2).max() < 1e-4)
print('CTRL V9e nonzero second derivative (kappa_3=%.4f): |<u,.u>| = %.4f -> %s' % (k3, abs(val), 'FIRED' if abs(val) > 1e-6 else 'NOT FIRED'))
if not abs(val) > 1e-6:
    FAIL.append('V9e teeth')
# kappa_3 = 0 control: symmetric two-point distribution
zs = np.zeros(N); zs[0], zs[1] = 1.0, -1.0
us = np.zeros(N, complex); us[0] = us[1] = 1 / np.sqrt(2)
Ds = comm(np.diag(zs).astype(complex), proj(us))
q0 = (us.conj() @ comm(Ds, comm(Ds, np.diag(zs).astype(complex))) @ us).real
check('V9f symmetric u (kappa_3 = 0) gives zero expectation', abs(q0) < 1e-12, '(%.1e)' % q0)
X = Xsave

# ---- V10 identity for random Hermitian Z ------------------------------------
ok = True
for _ in range(5):
    Z = herm(N)
    uu = unit(N)
    D = comm(Z, proj(uu))
    lhs = (uu.conj() @ comm(D, comm(D, Z)) @ uu)
    mm = [(uu.conj() @ np.linalg.matrix_power(Z, n) @ uu).real for n in (1, 2, 3)]
    rhs = 2 * (mm[2] - 3 * mm[0] * mm[1] + 2 * mm[0] ** 3)
    ok &= abs(lhs - rhs) < 1e-9
check('V10a <u,[D,[D,Z]]u> = 2 kappa_3 (random Hermitian Z)', ok)
m1s, m2s, m3s = sp.symbols('m1 m2 m3', real=True)
expr = 2 * ((2 * m1s ** 2 - 2 * m2s) * m1s - (m1s * m2s - m3s))
check('V10b symbolic: 2 Re<e,DCe> = 2(m3 - 3 m1 m2 + 2 m1^3)', sp.expand(expr - 2 * (m3s - 3 * m1s * m2s + 2 * m1s ** 3)) == 0)

# ---- V11 independence modulo 1 of the rank-4 X_k ------------------------------
z1, z2, l = sp.symbols('zeta1 zeta2 ell', positive=True)
f = sp.Function('f')(z1, z2)
c = sp.symbols('c0:5')
X0 = lambda g: sp.I * l * (z1 * sp.diff(g, z1) + z2 * sp.diff(g, z2) + g)
X1 = lambda g: sp.I * l * (z2 * sp.diff(g, z1) - z1 * sp.diff(g, z2))
X2 = lambda g: -l * z1 * g
X3 = lambda g: -l * z2 * g
comb = sp.expand(c[0] * X0(f) + c[1] * X1(f) + c[2] * X2(f) + c[3] * X3(f) + c[4] * f)
d1, d2_ = sp.diff(f, z1), sp.diff(f, z2)
coef_d1 = sp.expand(comb.coeff(d1))
coef_d2 = sp.expand(comb.coeff(d2_))
coef_f = sp.expand(comb.subs({d1: 0, d2_: 0}).coeff(f))
eqs = []
for e in (coef_d1, coef_d2, coef_f):
    poly = sp.Poly(e, z1, z2)
    eqs += poly.coeffs()
sol = sp.solve(eqs, c, dict=True)
check('V11 sum c_k X_k + c_4 = 0 on test functions forces c = 0', sol == [{ci: 0 for ci in c}] or (len(sol) == 1 and all(v_ == 0 for v_ in sol[0].values()) and len(sol[0]) == 5), str(sol))
# brackets: [X_2,X_3] = 0 used by V9
g = sp.Function('g')(z1, z2)
check('V11b [X_2,X_3] = 0 on test functions', sp.simplify(X2(X3(g)) - X3(X2(g))) == 0)

# ---- V12 residual step --------------------------------------------------------
rho, Rx = sp.symbols('rho Rx', real=True)
# (rho - Rx) U(P_u0 - P_u1)U* = 0 with P_u0 - P_u1 != 0  (2x2 model of the span of Uu0, Uu1)
Pdiff = sp.Matrix([[1, 0], [0, -1]])
solr = sp.solve(list((rho - Rx) * Pdiff), rho)
check('V12 rho(x,c) = R x', solr == {rho: Rx} or solr == [Rx], str(solr))

print('params N=%d seed=%d s=%g' % (N, SEED, S))
print('VERIFY213 %s (%d failures)' % ('PASS' if not FAIL else 'FAIL', len(FAIL)))
sys.exit(0 if not FAIL else 1)
