# -*- coding: utf-8 -*-
"""Verification pack for proposal 214 r2 (Problem A, rank-4 point): uniformity in the coupling
replaces the scaling property modulo constant shifts.

Usage: python verify214_r2.py [N] [seed] [lam]      (defaults 5 214 1.7)

Finite-matrix analogues (H = C^N, gauge group U(N)); constant shifts are multiples of 1, and
the analogue of (Tr a, c) is Tr(Y_k - X_k). Each check prints PASS/FAIL; teeth print CTRL and must fire.

V0  (sympy) A_{4,12}: sum_nu w_nu ad_nu^2 E_mu = (w_0 - w_1) P_23 E_mu (record L156): stationary iff w_0 = w_1;
    CTRL: the same sum with w_0 = 1, w_1 = -1 is nonzero
V1  S_g[X+g f]-S_g[X] = g^-1 s_1 + s_2 + g s_3 + g^2 s_4 exactly (Laurent fit, 6 couplings); s_1 = 0 at a
    stationary X (commuting X), s_1 != 0 at a random X (CTRL); s_3, s_4 equal the recorded formulas
    -1/2 sum w w Tr(k1 k2), -1/4 sum w w Tr(k2 k2) (g = 1)
V2  S_g[delta_lam(X+g f)] - S_g[X] = lam^2 (S_{lam g}[X+lam g f] - S_{lam g}[X])
V3  gauge action on canonical fluctuations f -> V f V* + g^-1 gamma_V preserves A_g; with g' != g it does not (CTRL)
V4  positive witnesses T = T_c + kappa, T_c(Y) = U Y U* (Ad U fixes X), kappa = sigma(Tr(Y-X)) - Tr part,
    sigma NON-homogeneous ((Tr a_2)^2, arctan-type): the transported family delta_lam T delta_lam^-1 is gauge
    covariant for several lam (uniform family), Delta S preserved, translation identity for several r,
    T delta_t - delta_t T is a multiple of 1 in each component; (S) fails (CTRL)
V5  the transported family of a uniform witness equals T_c + kappa_lam with sigma_lam(x) = lam sigma(x/lam)
V6  T_s(Y) = exp(sH)Y exp(-sH), H = [Y_2,Y_3], [X_2,X_3] = 0: covariant and Delta-S preserving at lam = 1,
    NOT covariant for lam != 1 (CTRL: single coupling does not give uniformity)
V6c (r2) one FIXED NON-TRIVIAL U (random unitary, W = U V U*): the transported T_s is not covariant with it at
    lam in {0.5, 1, lam} (CTRL fires at each)
V6d (r2) every W at once: the linear system A_k W = W B_k (A_k = T_lam(V Y V*)_k, B_k = T_lam(Y)_k, three Y, four k)
    has only W = 0 for lam in {0.5, lam} (CTRL-V6e: relative smallest singular value > 1e-6), so no unitary W, hence
    no unitary or antiunitary U (W = U V U* is a linear unitary in both cases), makes that member covariant;
    positive controls: at lam = 1 the T_s system is solvable (W = V), and for the uniform witness with the
    non-trivial U of V4 the system at lam is solvable (W = U V U*)
V7  truncation functional equation: arctan example limit lim_j theta(x_2 + j c_2) = (pi/2) sgn c_2 or arctan x_2;
    continuous sigma_0 = c_0 + x_2^2 is not truncation compatible (limit diverges), as the continuity argument predicts;
    Psi(x+c,c) = Psi(x,c) and Psi(x,mc) = Psi(x,c) on the arctan example
"""
import sys
import numpy as np
from scipy.linalg import expm
import sympy as sp

N = int(sys.argv[1]) if len(sys.argv) > 1 else 5
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 214
LAM = float(sys.argv[3]) if len(sys.argv) > 3 else 1.7
rng = np.random.default_rng(SEED)
FAIL = []
TOL = 1e-8
W = np.array([-1.0, 1.0, 1.0, 1.0])
I = np.eye(N)


def check(name, ok, info=''):
    print('%s %s %s' % ('PASS' if ok else 'FAIL', name, info))
    if not ok:
        FAIL.append(name)


def herm(n):
    a = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    return (a + a.conj().T) / 2


def unitary(n):
    return expm(1j * herm(n))


def comm(a, b):
    return a @ b - b @ a


def S(Y, g=1.0):
    tot = 0.0
    for m in range(4):
        for n in range(4):
            K = comm(Y[m], Y[n])
            tot += W[m] * W[n] * np.trace(K @ K).real
    return -tot / (4 * g * g)


def add(Y, Z, s=1.0):
    return [Y[k] + s * Z[k] for k in range(4)]


def conj(V, Y):
    return [V @ Y[k] @ V.conj().T for k in range(4)]


def dil(X, Y, t):
    return [X[k] + t * (Y[k] - X[k]) for k in range(4)]


def nrm(Y):
    return max(np.linalg.norm(y) for y in Y)


def scalar_defect(M):
    return np.linalg.norm(M - np.trace(M) / N * I)


# ---------------- V0 sympy: stationarity of A_{4,12}
w = sp.symbols('w0:4')
c = {(0, 2): {2: 1}, (0, 3): {3: 1}, (1, 2): {3: 1}, (1, 3): {2: -1}}


def br(u, v):
    out = [sp.Integer(0)] * 4
    for i in range(4):
        for j in range(4):
            if u[i] == 0 or v[j] == 0:
                continue
            if (i, j) in c:
                for m, cc in c[(i, j)].items():
                    out[m] += u[i] * v[j] * cc
            elif (j, i) in c:
                for m, cc in c[(j, i)].items():
                    out[m] -= u[i] * v[j] * cc
    return out


E = [[sp.Integer(int(i == k)) for i in range(4)] for k in range(4)]
ok0 = True
for mu in range(4):
    J = [sp.Integer(0)] * 4
    for nu in range(4):
        t = br(E[nu], br(E[nu], E[mu]))  # ad_nu^2 E_mu = -[E_nu,[E_mu,E_nu]]
        J = [J[i] + w[nu] * t[i] for i in range(4)]
    target = [(w[0] - w[1]) * E[mu][i] if mu in (2, 3) else 0 for i in range(4)]
    ok0 &= all(sp.simplify(J[i] - target[i]) == 0 for i in range(4))
ctl0 = any(sp.simplify(sum(w[nu] * br(E[nu], br(E[nu], E[2]))[i] for nu in range(4)).subs({w[0]: 1, w[1]: -1})) != 0
           for i in range(4))
print('CTRL V0 w0 != w1 not stationary %s' % ('FIRED' if ctl0 else 'NOT FIRED'))
if not ctl0:
    FAIL.append('CTRL-V0')
check('V0', ok0, 'sum_nu w_nu ad_nu^2 = (w0-w1) P_23 on A_{4,12} (stationary iff w0 = w1)')

# ---------------- V1 expansion in the coupling
Xs = [np.diag(rng.normal(size=N)).astype(complex) for _ in range(4)]  # commuting: stationary
Xr = [herm(N) for _ in range(4)]                                       # generic: not stationary
f = [herm(N) for _ in range(4)]
gs = np.array([0.3, 0.55, 0.9, 1.4, 2.1, 3.3])


def laurent(X):
    A = np.array([[g ** p for p in (-1, 0, 1, 2)] for g in gs])
    b = np.array([S(add(X, f, g), g) - S(X, g) for g in gs])
    coef, res, *_ = np.linalg.lstsq(A, b, rcond=None)
    return coef, np.max(np.abs(A @ coef - b))


cs, rs = laurent(Xs)
cr, rr = laurent(Xr)
k1 = lambda X, m, n: comm(X[m], f[n]) + comm(f[m], X[n])
k2 = lambda m, n: comm(f[m], f[n])
s3 = lambda X: -0.5 * sum(W[m] * W[n] * np.trace(k1(X, m, n) @ k2(m, n)).real for m in range(4) for n in range(4))
s4 = -0.25 * sum(W[m] * W[n] * np.trace(k2(m, n) @ k2(m, n)).real for m in range(4) for n in range(4))
check('V1a', rs < 1e-8 and abs(cs[0]) < 1e-8, 'stationary X: fit residual %.1e, g^-1 coefficient %.1e' % (rs, cs[0]))
check('V1b', abs(cs[2] - s3(Xs)) < 1e-8 * (1 + abs(s3(Xs))) and abs(cs[3] - s4) < 1e-8 * (1 + abs(s4)),
      's_3 = %.6f (formula %.6f), s_4 = %.6f (formula %.6f)' % (cs[2], s3(Xs), cs[3], s4))
check('V1c', abs(cs[2]) > 1e-3 and abs(cs[3]) > 1e-3, 'cubic and quartic coefficients nonzero')
print('CTRL V1 generic X: g^-1 coefficient %.4f (must be nonzero) %s' % (cr[0], 'FIRED' if abs(cr[0]) > 1e-3 else 'NOT FIRED'))
if not abs(cr[0]) > 1e-3:
    FAIL.append('CTRL-V1')

# ---------------- V2 dilation = change of coupling
for g in (0.4, 1.3):
    for lam in (0.6, LAM):
        lhs = S(dil(Xr, add(Xr, f, g), lam), g) - S(Xr, g)
        rhs = lam ** 2 * (S(add(Xr, f, lam * g), lam * g) - S(Xr, lam * g))
        check('V2 g=%.1f lam=%.2f' % (g, lam), abs(lhs - rhs) < 1e-8 * (1 + abs(lhs)), '%.6f vs %.6f' % (lhs, rhs))

# ---------------- V3 gauge action on canonical fluctuations
V = unitary(N)
gam = [V @ Xr[k] @ V.conj().T - Xr[k] for k in range(4)]
Ag = lambda g, h: S(add(Xr, h, g), g) - S(Xr, g)
for g in (0.5, 2.0):
    fg = [V @ f[k] @ V.conj().T + gam[k] / g for k in range(4)]
    check('V3 g=%.1f' % g, abs(Ag(g, fg) - Ag(g, f)) < 1e-8 * (1 + abs(Ag(g, f))), 'A_g invariant under f -> VfV* + gamma_V/g')
fw = [V @ f[k] @ V.conj().T + gam[k] / 0.5 for k in range(4)]
d3 = abs(Ag(2.0, fw) - Ag(2.0, f))
print('CTRL V3 action at g=2 of the g=0.5 gauge map: defect %.4f %s' % (d3, 'FIRED' if d3 > 1e-3 else 'NOT FIRED'))
if not d3 > 1e-3:
    FAIL.append('CTRL-V3')

# ---------------- V4 positive witnesses: uniform, covariant, Delta-S preserving, not (S)
p = 3
Ufin = np.diag(np.exp(2j * np.pi * np.arange(N) / p))
B = [herm(N) for _ in range(4)]
X = [sum(np.linalg.matrix_power(Ufin, m) @ B[k] @ np.linalg.matrix_power(Ufin, m).conj().T for m in range(p)) / p
     for k in range(4)]
check('V4.0', nrm([Ufin @ X[k] @ Ufin.conj().T - X[k] for k in range(4)]) < 1e-12, 'Ad U fixes X (class element, R = 1, C = 0)')


def make_T(sig):
    def T(Y):
        a = [Y[k] - X[k] for k in range(4)]
        x = np.array([np.trace(a[k]).real for k in range(4)])
        sg = sig(x)
        # T_c + kappa: U a U* with its trace part replaced by sigma(x): finite analogue of R U a U* + sigma(Tr a, c)
        return [X[k] + Ufin @ a[k] @ Ufin.conj().T - x[k] / N * I + sg[k] / N * I for k in range(4)]
    return T


sig_sq = lambda x: np.array([x[0] + x[2] ** 2, x[1], x[2], x[3]])
sig_at = lambda x: np.array([x[0] + np.arctan(x[2]), x[1], x[2], x[3]])
for name, sig in (('(Tr a_2)^2', sig_sq), ('arctan', sig_at)):
    T = make_T(sig)
    Y = add(X, [herm(N) for _ in range(4)])
    Vv = unitary(N)
    Wv = Ufin @ Vv @ Ufin.conj().T
    worst = 0.0
    for lam in (0.37, 1.0, LAM, 4.2):
        Tl = lambda Z, lam=lam: dil(X, T(dil(X, Z, 1 / lam)), lam)
        worst = max(worst, nrm([u - v for u, v in zip(Tl(conj(Vv, Y)), conj(Wv, Tl(Y)))]))
    check('V4a %s' % name, worst < 1e-8, 'transported family gauge covariant at lam in {0.37,1,%.2f,4.2}: %.1e' % (LAM, worst))
    dS = abs((S(T(Y)) - S(X)) - (S(Y) - S(X)))
    check('V4b %s' % name, dS < 1e-8 * (1 + abs(S(Y))), 'Delta S preserved: %.1e' % dS)
    nmap = lambda h: [T(add(X, h))[k] - X[k] for k in range(4)]
    h = [herm(N) for _ in range(4)]
    gV = [Vv @ X[k] @ Vv.conj().T - X[k] for k in range(4)]
    gW = [Wv @ X[k] @ Wv.conj().T - X[k] for k in range(4)]
    tw = 0.0
    for r in (-3.7, 0.2, 11.0):
        tw = max(tw, nrm([u - v - r * gg for u, v, gg in zip(nmap(add(h, gV, r)), nmap(h), gW)]))
    check('V4c %s' % name, tw < 1e-8, 'translation identity n(f + r gamma_V) = n(f) + r gamma_W, r in {-3.7,0.2,11}: %.1e' % tw)
    sc = 0.0
    for t in (0.5, 2.5):
        D = [u - v for u, v in zip(T(dil(X, Y, t)), dil(X, T(Y), t))]
        sc = max(sc, max(scalar_defect(Dk) for Dk in D))
    check('V4d %s' % name, sc < 1e-8, 'T delta_t - delta_t T is a multiple of 1 in each component: %.1e' % sc)
    D = [u - v for u, v in zip(T(dil(X, Y, 2.5)), dil(X, T(Y), 2.5))]
    dd = nrm(D)
    print('CTRL V4 %s: scaling defect at t=2.5 %.4f %s' % (name, dd, 'FIRED' if dd > 1e-3 else 'NOT FIRED'))
    if not dd > 1e-3:
        FAIL.append('CTRL-V4 ' + name)

# ---------------- V5 transported family = T_c + kappa_lam, sigma_lam(x) = lam sigma(x/lam)
T = make_T(sig_sq)
Y = add(X, [herm(N) for _ in range(4)])
for lam in (0.37, LAM):
    Tl = dil(X, T(dil(X, Y, 1 / lam)), lam)
    Tpred = make_T(lambda x, lam=lam: lam * sig_sq(x / lam))(Y)
    check('V5 lam=%.2f' % lam, nrm([u - v for u, v in zip(Tl, Tpred)]) < 1e-8, 'delta T delta^-1 = T_c + kappa with lam sigma(./lam)')

# ---------------- V6 T_s: covariant at one coupling only
Xc = [herm(N), herm(N), np.diag(rng.normal(size=N)).astype(complex), np.diag(rng.normal(size=N)).astype(complex)]
s_ = 0.8


def Ts(Y):
    H = comm(Y[2], Y[3])
    E1 = expm(s_ * H)
    return [E1 @ Y[k] @ expm(-s_ * H) for k in range(4)]


Y = add(Xc, [0.4 * herm(N) for _ in range(4)])
Vv = unitary(N)
d1 = nrm([u - v for u, v in zip(Ts(conj(Vv, Y)), conj(Vv, Ts(Y)))])
check('V6a', d1 < 1e-8, 'T_s gauge covariant at the coupling g_YM (lam = 1): %.1e' % d1)
dS6 = abs(S(Ts(Y)) - S(Y))
check('V6b', dS6 < 1e-8 * (1 + abs(S(Y))), 'T_s preserves the action: %.1e' % dS6)
for lam in (0.5, LAM):
    Tl = lambda Z, lam=lam: dil(Xc, Ts(dil(Xc, Z, 1 / lam)), lam)
    dl = nrm([u - v for u, v in zip(Tl(conj(Vv, Y)), conj(Vv, Tl(Y)))])
    print('CTRL V6 transported T_s at lam=%.2f: covariance defect %.4f %s' % (lam, dl, 'FIRED' if dl > 1e-3 else 'NOT FIRED'))
    if not dl > 1e-3:
        FAIL.append('CTRL-V6 lam=%.2f' % lam)

# ---------------- V6c fixed non-trivial U; V6d no W at all (linear test)
Unt = unitary(N)
Wn = Unt @ Vv @ Unt.conj().T
print('V6c fixed U: ||U - 1|| = %.3f, ||W - V|| = %.3f (non-trivial)' % (np.linalg.norm(Unt - I), np.linalg.norm(Wn - Vv)))
for lam in (0.5, 1.0, LAM):
    Tl = lambda Z, lam=lam: dil(Xc, Ts(dil(Xc, Z, 1 / lam)), lam)
    dl = nrm([u - v for u, v in zip(Tl(conj(Vv, Y)), conj(Wn, Tl(Y)))])
    print('CTRL V6c transported T_s at lam=%.2f with the fixed U: covariance defect %.4f %s' % (lam, dl, 'FIRED' if dl > 1e-3 else 'NOT FIRED'))
    if not dl > 1e-3:
        FAIL.append('CTRL-V6c lam=%.2f' % lam)


def w_ratio(Tmap, V_, Ys):
    rows = []
    for Yy in Ys:
        A_, B_ = Tmap(conj(V_, Yy)), Tmap(Yy)
        for k in range(4):
            rows.append(np.kron(I, A_[k]) - np.kron(B_[k].T, I))
    sv = np.linalg.svd(np.vstack(rows), compute_uv=False)
    return sv[-1] / sv[0]


Ys6 = [add(Xc, [0.4 * herm(N) for _ in range(4)]) for _ in range(3)]
r1_ = w_ratio(Ts, Vv, Ys6)
check('V6d lam=1', r1_ < 1e-9, 'positive control: T_s at lam = 1, A W = W B solvable (W = V): rel. smallest s.v. %.1e' % r1_)
Tw = make_T(sig_sq)
Ysw = [add(X, [herm(N) for _ in range(4)]) for _ in range(3)]
rw = w_ratio(lambda Z: dil(X, Tw(dil(X, Z, 1 / LAM)), LAM), Vv, Ysw)
check('V6d witness', rw < 1e-9, 'positive control: uniform witness with non-trivial U at lam=%.2f solvable (W = U V U*): %.1e' % (LAM, rw))
for lam in (0.5, LAM):
    rl = w_ratio(lambda Z, lam=lam: dil(Xc, Ts(dil(Xc, Z, 1 / lam)), lam), Vv, Ys6)
    print('CTRL V6e transported T_s at lam=%.2f: no W (unitary or not) solves A W = W B, rel. smallest s.v. %.2e %s'
          % (lam, rl, 'FIRED' if rl > 1e-6 else 'NOT FIRED'))
    if not rl > 1e-6:
        FAIL.append('CTRL-V6e lam=%.2f' % lam)

# ---------------- V7 truncation functional equation
theta = lambda x2, c2: np.arctan(x2) if c2 == 0 else np.pi / 2 * np.sign(c2)
J = 10 ** 9
ok7 = True
for x2 in (-1.3, 0.0, 2.2):
    for c2 in (-0.3, 0.0, 0.7):
        lim = np.arctan(x2 + J * c2)
        ok7 &= abs(lim - theta(x2, c2)) < 1e-8
        ok7 &= abs(theta(x2 + c2, c2) - theta(x2, c2)) < 1e-12 and abs(theta(x2, 3 * c2) - theta(x2, c2)) < 1e-12
check('V7a', ok7, 'arctan example: sigma(x,c)-c = lim_j sigma(x+jc,0); Psi(x+c,c)=Psi(x,c)=Psi(x,3c)')
jump = abs(theta(0.5, 1e-12) - theta(0.5, 0.0))
check('V7b', jump > 0.5, 'arctan example discontinuous in c_2 at 0 (jump %.3f): the continuity hypothesis is not met' % jump)
vals = [(0.5 + j * 0.7) ** 2 for j in (10, 100, 1000)]
check('V7c', vals[2] > vals[1] > vals[0] > 10, 'continuous sigma_0 = c_0 + x_2^2: lim_j sigma(x+jc,0) diverges (not truncation compatible)')

print('SUMMARY N=%d seed=%d lam=%.3f: %s' % (N, SEED, LAM, 'PASS, 0 failures' if not FAIL else 'FAIL %r' % FAIL))
sys.exit(0 if not FAIL else 1)
