#!/usr/bin/env python3
"""Package 284 r1 verification: dependence of the Darboux-tuple Jordan cut on the selection weights h.

Run from the repository root:
    python proposals/284-a-selection-gauge-slice/verify_284.py

Parts
  S  exact symbolic (sympy) Moyal-product checks: translation identity, relabelling criterion with
     positive controls (cubic generator must fail), leading term of M_p - Jordan(p), witness numbers.
  P  Fourier-symbol checks of P_K: gauge annihilation, scale invariance, u.k = 0, F-formula,
     iff-criterion K' ~ K over random positive-definite h, h' (with proportional controls).
  N  4D FFT-grid comparison h = delta vs h' = diag(2,1,1,1) for A_a = delta_{a0} exp(-|x|^2/2):
     the relative symbol of Y_h' in the calculus of Y_h is non-affine (Hessian of Lambda nonzero);
     controls: h' = 3h, pure-gauge A, and an A with u.A^ = 0 give zero; two distinct minimisers.
  F  finite-dimensional Faddeev-Popov check: gauge-fixed Gaussian expectations of invariant
     observables are independent of the gauge-fixing weights; non-invariant ones are not (teeth).
Every check prints PASS/FAIL; the last line is 'ALL PASS' or 'FAILURES: n'.
"""
import itertools
import numpy as np
import sympy as sp

FAILS = []


def check(name, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + name + ((' : ' + info) if info else ''))
    if not ok:
        FAILS.append(name)


# ---------------------------------------------------------------- S: Moyal product (exact, polynomials)
def moyal(f, g, ys, th, order):
    """f * g = sum_n (i/2)^n/n! th^{a1b1}..th^{anbn} d_{a..}f d_{b..}g, truncated at 'order' (exact when
    one factor is a polynomial of degree <= order)."""
    n = len(ys)
    tot = f * g
    for m in range(1, order + 1):
        term = 0
        for idx_a in itertools.product(range(n), repeat=m):
            for idx_b in itertools.product(range(n), repeat=m):
                c = 1
                for a, b in zip(idx_a, idx_b):
                    c *= th[a, b]
                if c == 0:
                    continue
                df = f
                for a in idx_a:
                    df = sp.diff(df, ys[a])
                if df == 0:
                    continue
                dg = g
                for b in idx_b:
                    dg = sp.diff(dg, ys[b])
                term += c * df * dg
        tot += (sp.I / 2) ** m / sp.factorial(m) * term
    return sp.expand(tot)


y0, y1 = sp.symbols('y0 y1', real=True)
Y2 = [y0, y1]
TH2 = sp.Matrix([[0, 1], [-1, 0]])

# S0 canonical relation and associativity sanity
c01 = moyal(y0, y1, Y2, TH2, 2) - moyal(y1, y0, Y2, TH2, 2)
check('S0 [y0,y1]_* = i theta^{01}', sp.simplify(c01 - sp.I) == 0, str(c01))
fa, fb, fc = y0**2 * y1, y1**2 + y0, y0 * y1**2 + 3 * y0
lhs = moyal(moyal(fa, fb, Y2, TH2, 6), fc, Y2, TH2, 6)
rhs = moyal(fa, moyal(fb, fc, Y2, TH2, 6), Y2, TH2, 6)
check('S0 associativity on cubic samples', sp.simplify(lhs - rhs) == 0)

# S1 translation identity: E_a * f = E_a f(y + th a/2), f * E_a = E_a f(y - th a/2)
a0, a1 = sp.symbols('a0 a1', real=True)
E = sp.exp(sp.I * (a0 * y0 + a1 * y1))
f = y0**3 + 2 * y0 * y1**2 - y1 + 5
tha = TH2 * sp.Matrix([a0, a1])
left = moyal(E, f, Y2, TH2, 3)
right = moyal(f, E, Y2, TH2, 3)
fp = f.subs({y0: y0 + tha[0] / 2, y1: y1 + tha[1] / 2}, simultaneous=True)
fm = f.subs({y0: y0 - tha[0] / 2, y1: y1 - tha[1] / 2}, simultaneous=True)
check('S1 E_a*f = E_a f(y+theta a/2)', sp.simplify(left - E * fp) == 0)
check('S1 f*E_a = E_a f(y-theta a/2)', sp.simplify(right - E * fm) == 0)
# S1b multiplication by E_k is phi -> W_{k/2} phi W_{k/2}: E_{k/2} * f * E_{k/2} = E_k f
Eh = sp.exp(sp.I * (a0 * y0 + a1 * y1) / 2)
sand = moyal(moyal(Eh, f, Y2, TH2, 3), Eh, Y2, TH2, 3)
check('S1b E_{k/2}*f*E_{k/2} = E_k f', sp.simplify(sand - E * f) == 0)


# S2 relabelling criterion: J^{Y'} commutes with all M_{E_k} iff
#    (s(.-v)-s)*f + f*(s(.+v)-s) = 0 for all f, v  iff  s affine
def crit(s, f, v):
    sm = s.subs({y0: y0 - v[0], y1: y1 - v[1]}, simultaneous=True)
    spl = s.subs({y0: y0 + v[0], y1: y1 + v[1]}, simultaneous=True)
    return sp.simplify(moyal(sp.expand(sm - s), f, Y2, TH2, 6) + moyal(f, sp.expand(spl - s), Y2, TH2, 6))


def jordan(s, f):
    return sp.expand((moyal(s, f, Y2, TH2, 6) + moyal(f, s, Y2, TH2, 6)) / 2)


v0, v1 = sp.symbols('v0 v1', real=True)
ftest = y0**2 * y1 + y1**3 - 2 * y0
# affine symplectic s (2D: det M = 1), c arbitrary
M = sp.Matrix([[2, 3], [1, 2]])
check('S2 M theta M^T = theta for the test M', sp.simplify(M * TH2 * M.T - TH2) == sp.zeros(2))
s_aff = [M[0, 0] * y0 + M[0, 1] * y1 + sp.Rational(1, 3), M[1, 0] * y0 + M[1, 1] * y1 - 2]
for mu in range(2):
    check('S2 affine s^%d: criterion holds' % mu, crit(s_aff[mu], ftest, (v0, v1)) == 0)
    check('S2 affine s^%d: Jordan(s) = multiplication' % mu, sp.simplify(jordan(s_aff[mu], ftest) - s_aff[mu] * ftest) == 0)
# quadratic generator Lambda (Hamiltonian flow affine) -> s affine: positive case
eps = sp.Symbol('eps')
for lam_name, Lam in [('quadratic', y0**2 + 3 * y0 * y1 - y1**2 + y0),
                      ('cubic', y0**3 + y0 * y1**2), ('quartic', y0**2 * y1**2)]:
    gradL = sp.Matrix([sp.diff(Lam, y0), sp.diff(Lam, y1)])
    s = [y0 + eps * (TH2 * gradL)[0], y1 + eps * (TH2 * gradL)[1]]
    viol = [sp.expand(crit(s[mu], ftest, (v0, v1))) for mu in range(2)]
    nz = any(sp.simplify(x) != 0 for x in viol)
    if lam_name == 'quadratic':
        check('S2 Lambda quadratic: criterion holds (relabelling)', not nz)
    else:
        check('S2-CTRL Lambda %s: criterion FAILS (teeth)' % lam_name, nz)
        # first order in eps already nonzero
        first = [sp.expand(sp.diff(x, eps).subs(eps, 0)) for x in viol]
        check('S2-CTRL Lambda %s: violation at first order in eps' % lam_name, any(x != 0 for x in first))

# S3 leading term: M_p f - Jordan(p) f = (1/8) th th d d p d d f (exact for p quadratic), zero for p affine
def eighth(p, f, ys, th):
    n = len(ys)
    tot = 0
    for a, b, c, d in itertools.product(range(n), repeat=4):
        if th[a, b] == 0 or th[c, d] == 0:
            continue
        tot += th[a, b] * th[c, d] * sp.diff(p, ys[a], ys[c]) * sp.diff(f, ys[b], ys[d])
    return sp.expand(tot / 8)


p_aff = 3 * y0 - y1 + 2
check('S3 p affine: M_p - Jordan(p) = 0', sp.simplify(p_aff * ftest - jordan(p_aff, ftest)) == 0)
p_quad = y0**2 - 2 * y0 * y1 + 5 * y1**2 + y0
d_quad = sp.expand(p_quad * ftest - jordan(p_quad, ftest))
check('S3 p quadratic: M_p - Jordan(p) = (1/8) th th ddp ddf exactly',
      sp.simplify(d_quad - eighth(p_quad, ftest, Y2, TH2)) == 0)
p_quart = y0**4 + y0 * y1**3
ftest2 = y0**4 * y1 + y1**5
d_quart = sp.expand(p_quart * ftest2 - jordan(p_quart, ftest2))
rem = sp.expand(d_quart - eighth(p_quart, ftest2, Y2, TH2))
check('S3-CTRL p quartic: remainder beyond 1/8 term nonzero (higher Moyal terms exist)', rem != 0)
check('S3 p quartic: remainder has degree <= deg - 4 in total derivatives',
      sp.Poly(rem, y0, y1).total_degree() <= 5 + 4 - 8)

# S4 witness numbers (4D, theta^{01} = theta^{23} = 1)
TH4 = sp.zeros(4)
TH4[0, 1], TH4[1, 0], TH4[2, 3], TH4[3, 2] = 1, -1, 1, -1
h = sp.eye(4)
hp = sp.diag(2, 1, 1, 1)
Kf = lambda hh: sp.simplify(TH4.T * hh * TH4)  # K^{ab} = th^{mu a} h_{mu nu} th^{nu b}
K, Kp = Kf(h), Kf(hp)
check('S4 K(delta) = 1', K == sp.eye(4))
check("S4 K(h') = diag(1,2,1,1)", Kp == sp.diag(1, 2, 1, 1), str(Kp))
kk = sp.Matrix([1, 1, 0, 0])
u = K * kk / (kk.T * K * kk)[0] - Kp * kk / (kk.T * Kp * kk)[0]
check('S4 u(1,1,0,0) = (1/6,-1/6,0,0)', u == sp.Matrix([sp.Rational(1, 6), -sp.Rational(1, 6), 0, 0]), str(list(u)))
kv = sp.symbols('k0:4', real=True)
ks = sp.Matrix(kv)
u_s = K * ks / (ks.T * K * ks)[0] - Kp * ks / (ks.T * Kp * ks)[0]
k2 = sum(x**2 for x in kv)
check('S4 u_0 = k0/|k|^2 - k0/(|k|^2+k1^2)', sp.simplify(u_s[0] - (kv[0] / k2 - kv[0] / (k2 + kv[1]**2))) == 0)
check('S4 u.k = 0 identically', sp.simplify((u_s.T * ks)[0]) == 0)
w_s = 1 / k2 - 1 / (k2 + kv[1]**2)
check('S4 u_j = k_j (1/|k|^2 - 1/(|k|^2+k1^2)) for j = 0,2,3', all(sp.simplify(u_s[j] - kv[j] * w_s) == 0 for j in (0, 2, 3)))
check('S4 u.A = 0 for A along (0,0,k3,-k2) (transverse control)', sp.simplify(u_s[2] * kv[3] - u_s[3] * kv[2]) == 0)

# ---------------------------------------------------------------- P: Fourier symbols of P_K
rng = np.random.default_rng(284)
TH = np.array(TH4.tolist(), dtype=float)


def Kof(hh):
    return TH.T @ hh @ TH


def PK(K, k, A):  # (P_K A)^ = A - k (k.K A)/(k.K k)
    return A - k * (k @ K @ A) / (k @ K @ k)


def rand_pd(n=4):
    B = rng.normal(size=(n, n))
    return B @ B.T + 0.2 * np.eye(n)


worst_gauge = worst_scale = worst_F = worst_uk = 0.0
min_viol = np.inf
for trial in range(400):
    hh, hh2 = rand_pd(), rand_pd()
    K1, K2 = Kof(hh), Kof(hh2)
    check_pd = np.all(np.linalg.eigvalsh(K1) > 0)
    if not check_pd:
        FAILS.append('P K positive definite')
    k = rng.normal(size=4)
    A = rng.normal(size=4) + 1j * rng.normal(size=4)
    lam = rng.normal() + 1j * rng.normal()
    worst_gauge = max(worst_gauge, np.abs(PK(K1, k, 1j * k * lam)).max())
    c = np.exp(rng.normal())
    worst_scale = max(worst_scale, np.abs(PK(c * K1, k, A) - PK(K1, k, A)).max())
    F = 1j * (np.outer(k, A) - np.outer(A, k))          # F_ab = i(k_a A_b - k_b A_a)
    viaF = -1j * (K1 @ k) @ F / (k @ K1 @ k)              # -i K^{ag} k_g F_ab / (kKk)
    worst_F = max(worst_F, np.abs(viaF - PK(K1, k, A)).max())
    uu = K1 @ k / (k @ K1 @ k) - K2 @ k / (k @ K2 @ k)
    worst_uk = max(worst_uk, abs(uu @ k))
    # maximise |(P_K1 - P_K2) A| over A: equals |k| |u| for unit A along u
    min_viol = min(min_viol, np.linalg.norm(k) * np.linalg.norm(uu) / np.linalg.norm(k) ** 0)
check('P gauge: P_K(i k lam) = 0', worst_gauge < 1e-12, '%.2e' % worst_gauge)
check('P scale: P_{cK} = P_K', worst_scale < 1e-12, '%.2e' % worst_scale)
check('P F-formula: P_K A = -i K k F/(kKk)', worst_F < 1e-12, '%.2e' % worst_F)
check('P u.k = 0', worst_uk < 1e-12, '%.2e' % worst_uk)
check('P random non-proportional h,h\': u != 0 at random k (all 400)', min_viol > 1e-6, 'min |u| = %.3e' % min_viol)
# proportional control
hh = rand_pd()
mx = 0.0
for trial in range(200):
    k = rng.normal(size=4)
    K1, K2 = Kof(hh), Kof(2.7 * hh)
    mx = max(mx, np.linalg.norm(K1 @ k / (k @ K1 @ k) - K2 @ k / (k @ K2 @ k)))
check("P-CTRL h' = 2.7 h: u = 0", mx < 1e-12, '%.2e' % mx)
# iff: u(k)=0 for all k forces K2 = c K1 -- test: fit c from one k and check residual on non-proportional pairs
res_min = np.inf
for trial in range(200):
    K1, K2 = Kof(rand_pd()), Kof(rand_pd())
    ks_ = rng.normal(size=(50, 4))
    U = np.array([K1 @ k / (k @ K1 @ k) - K2 @ k / (k @ K2 @ k) for k in ks_])
    res_min = min(res_min, np.abs(U).max())
check("P iff: non-proportional K' gives max_k |u| > 0 (200 random pairs)", res_min > 1e-3, '%.3e' % res_min)

# ---------------------------------------------------------------- N: 4D FFT grid witness
N, L = 16, 14.0
x1d = (np.arange(N) - N // 2) * (L / N)
k1d = 2 * np.pi * np.fft.fftfreq(N, d=L / N)
X = np.meshgrid(*([x1d] * 4), indexing='ij')
Kg = np.meshgrid(*([k1d] * 4), indexing='ij')
kvec = np.stack(Kg)                      # (4,N,N,N,N)
r2 = sum(xx**2 for xx in X)
gauss = np.exp(-r2 / 2)


def ft(a):
    return np.fft.fftn(np.fft.ifftshift(a))


def ift(a):
    return np.fft.fftshift(np.fft.ifftn(a))


def lam_of(K, Ahat):
    """G with Delta_K G = d_a K^{ab} A_b ; in Fourier G^ = (k.K.A^)/(i (kKk))*(-1)... we return
    the gradient part g^ = k (k.K.A^)/(kKk) so that P_K A = A - g."""
    kKA = np.einsum('aijkl,ab,bijkl->ijkl', kvec, K, Ahat)
    kKk = np.einsum('aijkl,ab,bijkl->ijkl', kvec, K, kvec)
    kKk_safe = np.where(kKk == 0, 1.0, kKk)
    coef = np.where(kKk == 0, 0.0, kKA / kKk_safe)
    return coef                          # g^_b = k_b * coef ; Lambda^ = coef / (i)


def PKgrid(K, Ahat):
    coef = lam_of(K, Ahat)
    return Ahat - kvec * coef, coef


Kd = Kof(np.eye(4))
Kp_ = Kof(np.diag([2.0, 1, 1, 1]))
Ahat = np.zeros((4,) + (N,) * 4, dtype=complex)
Ahat[0] = ft(gauss)
PA1, c1 = PKgrid(Kd, Ahat)
PA2, c2 = PKgrid(Kp_, Ahat)
D = PA1 - PA2                            # = k (c2 - c1): gradient of Lambda with Lambda^ = (c2-c1)/i
Lhat = (c2 - c1) / 1j
hess = np.array([[ift(-kvec[a] * kvec[b] * Lhat) for b in range(4)] for a in range(4)])
hess_norm = np.sqrt(np.sum(np.abs(hess) ** 2))
A_norm = np.sqrt(np.sum(np.abs(ift(Ahat[0])) ** 2))
D_norm = np.sqrt(np.sum(np.abs(D) ** 2)) / N**2
check('N witness: (P_K - P_K\')A != 0', D_norm / (np.sqrt(np.sum(np.abs(Ahat) ** 2)) / N**2) > 1e-2,
      'relative %.4f' % (D_norm / (np.sqrt(np.sum(np.abs(Ahat) ** 2)) / N**2)))
check('N witness: Hessian of Lambda nonzero (relative symbol non-affine)', hess_norm / A_norm > 1e-2,
      'relative %.4f' % (hess_norm / A_norm))
curl = max(np.abs(kvec[a] * D[b] - kvec[b] * D[a]).max() for a in range(4) for b in range(4))
check('N difference is a gradient (k_a D_b - k_b D_a = 0)', curl < 1e-9 * np.abs(Ahat).max(), '%.2e' % curl)
# controls
PA3, _ = PKgrid(3.0 * Kd, Ahat)
check("N-CTRL h' = 3h: same P_K A", np.abs(PA3 - PA1).max() < 1e-10 * np.abs(Ahat).max())
lamhat = ft(np.exp(-r2 / 3) * X[1])
Agauge = 1j * kvec * lamhat
PG1, _ = PKgrid(Kd, Agauge)
PG2, _ = PKgrid(Kp_, Agauge)
gmask = (np.einsum('aijkl,aijkl->ijkl', kvec, kvec) > 0)
check('N-CTRL pure gauge A: P_K A = P_K\' A = 0', max(np.abs(PG1[:, gmask]).max(), np.abs(PG2[:, gmask]).max())
      < 1e-10 * np.abs(Agauge).max())
phihat = ft(gauss)
At = np.zeros_like(Ahat)
At[2] = 1j * kvec[3] * phihat
At[3] = -1j * kvec[2] * phihat
PT1, _ = PKgrid(Kd, At)
PT2, _ = PKgrid(Kp_, At)
check("N-CTRL A transverse in the (2,3) plane: u.A^ = 0, P_K A = P_K' A", np.abs(PT1 - PT2).max()
      < 1e-10 * np.abs(At).max())
# two distinct minimisers: S_h(G) ~ int (dG - A) K (dG - A); minimiser residual is P_K A
def Sform(K, R):
    return np.real(np.einsum('aijkl,ab,bijkl->', np.conj(R), K, R)) / N**4
S11, S12 = Sform(Kd, PA1), Sform(Kd, PA2)
S22, S21 = Sform(Kp_, PA2), Sform(Kp_, PA1)
check('N S_h(Y_h) < S_h(Y_h\') and S_h\'(Y_h\') < S_h\'(Y_h)', S11 < S12 and S22 < S21,
      'S_h: %.5f < %.5f ; S_h\': %.5f < %.5f' % (S11, S12, S22, S21))
# u.A^ criterion on the grid for the witness
kKk1 = np.einsum('aijkl,ab,bijkl->ijkl', kvec, Kd, kvec)
mask01 = (np.abs(kvec[0] * kvec[1]) > 0)
uz = np.where(kKk1 > 0, kvec[0] / np.where(kKk1 > 0, kKk1, 1) - kvec[0] /
              np.where(kKk1 > 0, kKk1 + kvec[1] ** 2, 1), 0)
check('N u_0 != 0 wherever k0 k1 != 0 (witness support)', np.all(np.abs(uz[mask01]) > 0))

# ---------------------------------------------------------------- F: finite-dim Faddeev-Popov
n, m = 7, 2
T = rng.normal(size=(n, m))                               # gauge directions
Pt = np.eye(n) - T @ np.linalg.solve(T.T @ T, T.T)        # projector off range(T)
B0 = rng.normal(size=(n, n))
Q = Pt @ (B0 @ B0.T + np.eye(n)) @ Pt                     # gauge-invariant quadratic form, Q T = 0


def fp_cov(Lmat):
    """covariance of the Gaussian exp(-a.Q.a/2) restricted to ker L (FP gauge-fixed, L T invertible)."""
    _, _, Vt = np.linalg.svd(Lmat)
    Nk = Vt[m:].T
    return Nk @ np.linalg.inv(Nk.T @ Q @ Nk) @ Nk.T


Binv = Pt @ (rng.normal(size=(n, n)) + rng.normal(size=(n, n)).T) @ Pt   # invariant observable a.B.a
Bnon = rng.normal(size=(n, n)); Bnon = Bnon + Bnon.T                      # non-invariant
vals_inv, vals_non = [], []
for trial in range(6):
    H = rand_pd(n)                                        # 'background-gauge weights': L_H = T^T H
    LH = T.T @ H
    assert abs(np.linalg.det(LH @ T)) > 1e-8
    C = fp_cov(LH)
    vals_inv.append(np.trace(Binv @ C))
    vals_non.append(np.trace(Bnon @ C))
spread_inv = max(vals_inv) - min(vals_inv)
spread_non = max(vals_non) - min(vals_non)
check('F invariant observable independent of gauge weights', spread_inv < 1e-9 * max(1, abs(vals_inv[0])),
      'spread %.2e' % spread_inv)
check('F-CTRL non-invariant observable depends on gauge weights', spread_non > 1e-3, 'spread %.3e' % spread_non)

print('ALL PASS' if not FAILS else 'FAILURES: %d %r' % (len(FAILS), FAILS))
