#!/usr/bin/env python3
"""Package 292 verification.  Run from the repository root:
    python proposals/292-a-kernel-gauge-about-Yh/verify_292.py
Euclidean section, w = delta, constant block x, Weyl calculus of x, plane waves e_k = e^{ik.y}.
Conventions (as in the 205 paragraph): e^{iq.y} * e^{ik.y} = e^{-(i/2) q.theta0.k} e^{i(q+k).y};
ad^x_mu e_k = [x^mu, e_k]_* = p_mu(k) e_k with p(k) = -theta0 k;  chi = e^{iq.y}, z = q.theta0.k;
i ad_chi e_k = 2 sin(z/2) e_{k+q},  L_s e_k = z e_{k+q},  N_chi e_k = (2 sin(z/2) - z) e_{k+q}.
On the fluctuation 4-vector a, D_x(k) = L(k) 1 - p p^T, L = |p|^2;  G_x a = sum_mu [x^mu, a^mu] -> p(k)^T;
Gaussian operator P = D_x + xi^{-1} G_x^* G_x.  An operator O shifting k -> k+q with scalar factor o(q,k) acting
componentwise has [O, A](k -> k+q) = o(q,k) (A(k) - A(k+q)) for a translation-invariant matrix multiplier A.

 C1  Moyal factors of i ad_chi, L_s, N_chi, ad^x_mu (symbolic, general nondegenerate theta0 in 4D).
 C2  [i ad_chi, ad^x_mu] = ad_{s^mu}, s = theta0 d chi  (plane waves; exact Jacobi in finite matrices: C9).
 C3  moving the gauge background Y -> e^{-i eps chi} Y e^{i eps chi} changes G^*G by -eps [i ad_chi, G^*G]
     (exact algebra: [M,G]^*G + G^*[M,G] = [M, G^*G] for antihermitian componentwise M; checked symbolically).
 C4  Feynman: D + xi^{-1} (hp)(hp)^T = L 1 for all k iff h = +-sqrt(xi) 1; teeth h' = diag(2,1,1,1) never.
 C5  effective first-order perturbation, gauge term about Y_h:  [N, D] + xi^{-1}[N - i ad_chi, G^*G]
       = n (D(k) - D(k+q)) - xi^{-1} z (p_k p_k^T - p_{k+q} p_{k+q}^T),  n = 2 sin(z/2) - z;
     gauge term about X (item 205): [N, P] = n (P(k) - P(k+q)); difference = -xi^{-1}[i ad_chi, G^*G].
 C6  transverse block: Pi(k+q) [any gauge-function change] Pi(k) = 0;  Pi(k+q)[N,Q]Pi(k) =
     n (1/L(k) - 1/L(k+q)) Pi(k+q)Pi(k), independent of xi;  nonzero (teeth) for z != 0, L(k) != L(k+q).
 C7  sizes: n/z = -z^2/24 + O(z^4); the Y_h-kernel extra term has factor z on the longitudinal blocks.
 C8  base with gauge weights h' not prop. to 1: Q(k) has a block between Pi and 1-Pi (teeth for the Feynman-family
     restriction of C6's xi-independence), while Pi Q Pi is the same as for weights delta (gauge-term independence).
 C9  finite matrices: Jacobi C2 exactly; first-order chain for a unitarily invariant F with finite differences;
     Gaussian identity Pi Q Pi independent of G when D T = 0, and its failure when D T != 0 (off-shell teeth).
 C10 4D quadrature: two-point function of smeared field strengths F_{01}: first-order change identical for the
     kernels about X and about Y_h, nonzero; contribution of the gauge-term change = 0;
     for a smeared component a^2 (not gauge invariant) the two kernels differ (teeth); a^0 is not used since
     for q in the 2,3-plane and theta0 block diagonal its (0,0) entry vanishes identically.
Parameter coverage: random nondegenerate theta0 (several seeds), theta0^{01} != theta0^{23}, xi in {1/3,1,2,7},
several q, k; every identity has a perturbed-ingredient control that must FAIL.
"""
import math
import time
_T0 = time.time()
import random

import numpy as np
import sympy as sp

ok_all = True


def report(name, ok):
    global ok_all
    ok_all &= bool(ok)
    print('%-78s %s  [%.0fs]' % (name, 'OK' if ok else 'FAIL', time.time() - _T0), flush=True)


# ---------------------------------------------------------------- symbolic setup (general theta0, 4D)
t = sp.symbols('t01 t02 t03 t12 t13 t23', real=True)
Th = sp.Matrix([[0, t[0], t[1], t[2]], [-t[0], 0, t[3], t[4]], [-t[1], -t[3], 0, t[5]], [-t[2], -t[4], -t[5], 0]])
qs = sp.Matrix(sp.symbols('q0:4', real=True))
ks = sp.Matrix(sp.symbols('k0:4', real=True))
ys = sp.Matrix(sp.symbols('y0:4', real=True))
xi = sp.Symbol('xi', positive=True)
E = lambda v: sp.exp(sp.I * (v.T * ys)[0])


def star(a, b):
    return sp.exp(-sp.I * (a.T * Th * b)[0] / 2) * E(a + b)


z = (qs.T * Th * ks)[0]
# C1 (phases only: e^{ia.y} * e^{ib.y} = phase(a,b) e^{i(a+b).y}, the common exponential cancels)
ph = lambda a, b: sp.exp(-sp.I * (a.T * Th * b)[0] / 2)
anti = sp.expand((ks.T * Th * qs)[0] + z) == 0          # k.theta.q = -z
zs = sp.Symbol('zs', real=True)
iad = sp.I * (sp.exp(-sp.I * zs / 2) - sp.exp(sp.I * zs / 2))   # phases e^{-iz/2}, e^{+iz/2} by antisymmetry
report('C1 i ad_chi e_k -> 2 sin(z/2) e_{k+q}', anti and sp.simplify(sp.expand_complex(iad - 2 * sp.sin(zs / 2))) == 0)
# L_s e_k: s^mu = theta0^{mu a} d_a chi = theta0^{mu a} (i q_a) e_q;  s.d e_k = (i k_mu) s^mu
s_coef = Th * (sp.I * qs)
Ls = sum(s_coef[m] * sp.I * ks[m] for m in range(4))
report('C1 L_s e_k -> z e_{k+q}', sp.expand(Ls - z) == 0)
# [x^mu, f]_* = i theta0^{mu a} d_a f (x linear) -> on e_k: i theta0^{mu a} (i k_a) = -(theta0 k)^mu
p_k = sp.Matrix([sp.I * sum(Th[m, a] * sp.I * ks[a] for a in range(4)) for m in range(4)])
report('C1 ad^x_mu e_k = p_mu(k) e_k with p(k) = -theta0 k', sp.expand(p_k + Th * ks) == sp.zeros(4, 1))
pk_ = lambda kk: -Th * kk
n = 2 * sp.sin(z / 2) - z

# C2: [i ad_chi, ad_mu] e_k = 2 sin(z/2) (p(k) - p(k+q));  ad_{s^mu} e_k with s^mu = c^mu e_q:
# ad_{e_q} e_k = (e^{-iz/2} - e^{iz/2}) e_{q+k} = -2i sin(z/2) e_{q+k};  c = theta0 (i q)
c = Th * (sp.I * qs)
lhs = 2 * sp.sin(z / 2) * (pk_(ks) - pk_(ks + qs))
rhs = c * (-2 * sp.I * sp.sin(z / 2))
report('C2 [i ad_chi, ad^x_mu] = ad_{s^mu} on plane waves', sp.expand(lhs - rhs) == sp.zeros(4, 1))
report('C2 teeth: with L_s in place of i ad_chi the identity fails',
       any(abs(complex(e.subs(dict(zip(list(t) + list(qs) + list(ks),
           [0.7, 0.2, -0.4, 0.5, 0.3, 1.1, 0.3, -0.6, 0.2, 0.9, 1.0, 0.4, -0.8, 0.5]))))) > 1e-6
           for e in (z * (pk_(ks) - pk_(ks + qs)) - rhs)))

# C3: [M,G]^*G + G^*[M,G] = [M, G^*G] for antihermitian M acting componentwise (finite matrices, random)
rng = np.random.default_rng(292)
for dim in (3, 5):
    nn = dim
    A = rng.normal(size=(nn, nn)) + 1j * rng.normal(size=(nn, nn))
    Mh = A - A.conj().T                                       # antihermitian on scalars
    Mv = np.kron(np.eye(4), Mh)                               # componentwise on 4-vectors
    Gm = rng.normal(size=(nn, 4 * nn)) + 1j * rng.normal(size=(nn, 4 * nn))
    MG = Mh @ Gm - Gm @ Mv
    lhs3 = MG.conj().T @ Gm + Gm.conj().T @ MG
    rhs3 = Mv @ (Gm.conj().T @ Gm) - (Gm.conj().T @ Gm) @ Mv
    report('C3 [M,G]^*G + G^*[M,G] = [M,G^*G]  (dim %d)' % dim, np.allclose(lhs3, rhs3))
    B = rng.normal(size=(nn, nn)) + 1j * rng.normal(size=(nn, nn))
    Mbad = B                                                  # not antihermitian: must fail
    MGb = Mbad @ Gm - Gm @ np.kron(np.eye(4), Mbad)
    l3b = MGb.conj().T @ Gm + Gm.conj().T @ MGb
    r3b = np.kron(np.eye(4), Mbad) @ (Gm.conj().T @ Gm) - (Gm.conj().T @ Gm) @ np.kron(np.eye(4), Mbad)
    report('C3 teeth: non-antihermitian generator breaks it (dim %d)' % dim, not np.allclose(l3b, r3b))

# C4: Feynman condition, w = delta
pv = sp.Matrix(sp.symbols('p0:4', real=True))
Lp = (pv.T * pv)[0]
Dp = Lp * sp.eye(4) - pv * pv.T
hs = sp.symbols('h0:4', real=True)
H = sp.diag(*hs)
cond = (Dp + (H * pv) * (H * pv).T / xi - Lp * sp.eye(4)).expand()
eqs = set()
for i in range(4):
    for j in range(4):
        poly = sp.Poly(cond[i, j], *pv)
        eqs |= set(poly.coeffs())
sol = sp.solve(list(eqs), hs, dict=True)
good = all(all(sp.simplify(d[hh] ** 2 - xi) == 0 for hh in hs) and len({sp.simplify(d[hh]) for hh in hs}) == 1
           for d in sol)
report('C4 D + (hp)(hp)^T/xi = L 1 for all p  iff  h = +-sqrt(xi) 1   (%d solutions)' % len(sol), good and len(sol) == 2)
Hb = sp.diag(2, 1, 1, 1)
eqb = set()
condb = (Dp + (Hb * pv) * (Hb * pv).T / xi - Lp * sp.eye(4)).expand()
for i in range(4):
    for j in range(4):
        eqb |= set(sp.Poly(condb[i, j], *pv).coeffs())
report('C4 teeth: h\' = diag(2,1,1,1) gives no xi > 0', sp.solve(list(eqb), xi, dict=True) == [])

# C5: effective first-order perturbation kernels (numeric over random parameters, exact formula check)
def kern(theta0, q, k, xv, which):
    p1, p2 = -theta0 @ k, -theta0 @ (k + q)
    zz = q @ theta0 @ k
    nn_ = 2 * math.sin(zz / 2) - zz
    D = lambda p: (p @ p) * np.eye(4) - np.outer(p, p)
    GG = lambda p: np.outer(p, p)
    if which == 'X':      # [N, P]
        return nn_ * ((D(p1) + GG(p1) / xv) - (D(p2) + GG(p2) / xv))
    if which == 'Y':      # [N, P] - xi^{-1}[i ad_chi, G^*G]
        return nn_ * ((D(p1) + GG(p1) / xv) - (D(p2) + GG(p2) / xv)) - 2 * math.sin(zz / 2) * (GG(p1) - GG(p2)) / xv
    raise ValueError


def rand_theta(rr, split=False):
    if split:
        a, b = rr.uniform(0.3, 2), rr.uniform(0.3, 2)
        T = np.zeros((4, 4)); T[0, 1], T[2, 3] = a, b
        return T - T.T
    while True:
        T = np.triu(np.array([[rr.uniform(-1.5, 1.5) for _ in range(4)] for _ in range(4)]), 1)
        T = T - T.T
        if abs(np.linalg.det(T)) > 0.05:
            return T


rr = random.Random(2921)
c5 = True
c5teeth = True
for trial in range(60):
    T = rand_theta(rr, split=(trial % 3 == 0))
    q = np.array([rr.uniform(-1, 1) for _ in range(4)])
    k = np.array([rr.uniform(-2, 2) for _ in range(4)])
    xv = [1 / 3, 1.0, 2.0, 7.0][trial % 4]
    zz = q @ T @ k
    nn_ = 2 * math.sin(zz / 2) - zz
    p1, p2 = -T @ k, -T @ (k + q)
    D = lambda p: (p @ p) * np.eye(4) - np.outer(p, p)
    formula = nn_ * (D(p1) - D(p2)) - zz * (np.outer(p1, p1) - np.outer(p2, p2)) / xv
    c5 &= np.allclose(kern(T, q, k, xv, 'Y'), formula)
    c5 &= np.allclose(kern(T, q, k, xv, 'Y') - kern(T, q, k, xv, 'X'),
                      -2 * math.sin(zz / 2) * (np.outer(p1, p1) - np.outer(p2, p2)) / xv)
    # teeth: replacing -z by +z (wrong sign of the transport) must break the formula
    bad = nn_ * (D(p1) - D(p2)) + zz * (np.outer(p1, p1) - np.outer(p2, p2)) / xv
    c5teeth &= not np.allclose(kern(T, q, k, xv, 'Y'), bad)
report('C5 Y_h kernel: [N,D] - xi^{-1} z (p p^T)|_k^{k+q}  (60 random theta0, q, k, xi)', c5)
report('C5 teeth: sign-flipped transport term rejected in all 60 trials', c5teeth)
# xi = 1: Y_h total = n (L_k - L_{k+q}) 1 - 2 sin(z/2) (p_k p_k^T - p_{k+q} p_{k+q}^T)
T = rand_theta(rr); q = np.array([0.3, -0.7, 0.2, 0.5]); k = np.array([1.1, 0.4, -0.9, 0.6])
zz = q @ T @ k; p1, p2 = -T @ k, -T @ (k + q)
f1 = (2 * math.sin(zz / 2) - zz) * ((p1 @ p1) - (p2 @ p2)) * np.eye(4) - 2 * math.sin(zz / 2) * (np.outer(p1, p1) - np.outer(p2, p2))
report('C5 xi = 1 compact form n (L_k - L_{k+q}) 1 - 2 sin(z/2)(p p^T)|', np.allclose(kern(T, q, k, 1.0, 'Y'), f1))

# C6: transverse block
def Pi(p):
    return np.eye(4) - np.outer(p, p) / (p @ p)


c6a = c6b = c6xi = True
c6teeth = True
for trial in range(60):
    T = rand_theta(rr, split=(trial % 2 == 0))
    q = np.array([rr.uniform(-1, 1) for _ in range(4)])
    k = np.array([rr.uniform(-2, 2) for _ in range(4)])
    p1, p2 = -T @ k, -T @ (k + q)
    # generic first-order change of the gauge function: G -> G + eps dG, dG an arbitrary k->k+q row r^T,
    # plus its adjoint part from k+q -> k (r2); plus a change of 1/xi
    r = np.array([rr.uniform(-1, 1) for _ in range(4)]); r2 = np.array([rr.uniform(-1, 1) for _ in range(4)])
    dGG = np.outer(p2, r) + np.outer(r2, p1) + rr.uniform(-1, 1) * (np.outer(p1, p1) - np.outer(p2, p2))
    c6a &= np.allclose(Pi(p2) @ dGG @ Pi(p1), 0)
    for xv in (1 / 3, 1.0, 2.0, 7.0):
        Q = lambda p: np.linalg.inv((p @ p) * np.eye(4) - np.outer(p, p) + np.outer(p, p) / xv)
        zz = q @ T @ k
        nn_ = 2 * math.sin(zz / 2) - zz
        lhs6 = Pi(p2) @ (nn_ * (Q(p1) - Q(p2))) @ Pi(p1)
        rhs6 = nn_ * (1 / (p1 @ p1) - 1 / (p2 @ p2)) * Pi(p2) @ Pi(p1)
        c6b &= np.allclose(lhs6, rhs6)
        c6xi &= np.allclose(Q(p1) @ Pi(p1), Pi(p1) / (p1 @ p1))
    c6teeth &= np.linalg.norm(Pi(p2) @ Pi(p1)) > 0.5 and abs(1 / (p1 @ p1) - 1 / (p2 @ p2)) > 0
    # teeth: a non-gauge change (e.g. a transverse rank-one kick) is seen by the transverse block
    v = Pi(p2) @ np.array([1.0, 0.3, -0.2, 0.4]); u = Pi(p1) @ np.array([0.2, -1.0, 0.5, 0.1])
    c6teeth &= np.linalg.norm(Pi(p2) @ np.outer(v, u) @ Pi(p1)) > 1e-6
report('C6 Pi(k+q) [gauge-function change] Pi(k) = 0  (60 random, generic dG, d(1/xi))', c6a)
report('C6 Pi[N,Q]Pi = n (1/L_k - 1/L_{k+q}) Pi(k+q)Pi(k), all xi in {1/3,1,2,7}', c6b)
report('C6 Q(k) Pi(k) = Pi(k)/L(k) for every xi (no transverse-longitudinal block)', c6xi)
report('C6 teeth: Pi(k+q)Pi(k) != 0, L_k != L_{k+q}; non-gauge kick is seen', c6teeth)
# symbolic: transverse block of [N, D] for general theta0 equals n (L_k - L_{k+q}) on Pi(k+q) .. Pi(k)
P1, P2 = pk_(ks), pk_(ks + qs)
L1, L2 = (P1.T * P1)[0], (P2.T * P2)[0]
D1, D2 = L1 * sp.eye(4) - P1 * P1.T, L2 * sp.eye(4) - P2 * P2.T
# D(k) v = L(k) v for v orthogonal to p(k): test on the explicit vectors
vv = sp.Matrix(sp.symbols('v0:4', real=True))
vt1 = vv - P1 * (P1.T * vv)[0] / L1
report('C6 symbolic: D(k) Pi(k) v = L(k) Pi(k) v (general theta0)', sp.expand(sp.cancel(L1 * (D1 * vt1 - L1 * vt1))) == sp.zeros(4, 1))
report('C6 symbolic: G(k) Pi(k) v = 0, so Pi G^* = 0', sp.expand(sp.cancel(L1 * (P1.T * vt1)[0])) == 0)

# C7: sizes
w_ = sp.Symbol('w')
report('C7 (2 sin(w/2) - w)/w = -w^2/24 + O(w^4)',
       sp.simplify(sp.series((2 * sp.sin(w_ / 2) - w_) / w_, w_, 0, 4).removeO() + w_ ** 2 / 24) == 0)
report('C7 (2 sin(w/2))/w -> 1: the Y_h extra term is of first order in derivatives',
       sp.limit(2 * sp.sin(w_ / 2) / w_, w_, 0) == 1)

# C8: base with gauge weights h' = diag(2,1,1,1), xi = 1
c8lt = True
c8tt = True
for trial in range(30):
    T = rand_theta(rr)
    k = np.array([rr.uniform(-2, 2) for _ in range(4)])
    p = -T @ k
    Hh = np.diag([2.0, 1, 1, 1])
    for xv in (1 / 3, 1.0, 2.0, 7.0):
        Qh = np.linalg.inv((p @ p) * np.eye(4) - np.outer(p, p) + np.outer(Hh @ p, Hh @ p) / xv)
        Qd = np.linalg.inv((p @ p) * np.eye(4))
        c8tt &= np.allclose(Pi(p) @ Qh @ Pi(p), Pi(p) @ Qd @ Pi(p))
        c8lt &= np.linalg.norm((np.eye(4) - Pi(p)) @ Qh @ Pi(p)) > 1e-8
report('C8 Pi Q Pi identical for weights h\' and delta (gauge-term independence at x)', c8tt)
report('C8 teeth: weights h\' give a longitudinal-transverse block of Q (all trials)', c8lt)

# C9: finite matrices
c9 = True
for nn in (3, 4, 6):
    Hm = lambda: (lambda A: A + A.conj().T)(rng.normal(size=(nn, nn)) + 1j * rng.normal(size=(nn, nn)))
    chi_m, X_m = Hm(), Hm()
    ad = lambda Amat: (np.kron(Amat, np.eye(nn)) - np.kron(np.eye(nn), Amat.T))   # vec(A B - B A), row-major
    lhsJ = 1j * (ad(chi_m) @ ad(X_m) - ad(X_m) @ ad(chi_m))
    rhsJ = ad(1j * (chi_m @ X_m - X_m @ chi_m))
    c9 &= np.allclose(lhsJ, rhsJ)
report('C9 Jacobi: [i ad_chi, ad_X] = ad_{i[chi,X]} in finite matrices (n = 3,4,6)', c9)


def gauss_TT(D, G, T_, ):
    Q = np.linalg.inv(D + G.conj().T @ G)
    U, S, Vh = np.linalg.svd(T_, full_matrices=True)
    r = T_.shape[1]
    Pt = np.eye(D.shape[0]) - U[:, :r] @ U[:, :r].conj().T
    return Pt @ Q @ Pt


dim, r = 9, 3
T_ = rng.normal(size=(dim, r))
Uo = np.linalg.svd(T_)[0][:, r:]
Bm = rng.normal(size=(dim - r, dim - r)); Dm = Uo @ (Bm @ Bm.T + np.eye(dim - r)) @ Uo.T    # D T = 0, D >= 0
G1, G2 = rng.normal(size=(r, dim)), rng.normal(size=(r, dim))
report('C9 Gaussian identity: Pi Q Pi independent of G when D T = 0',
       np.allclose(gauss_TT(Dm, G1, T_), gauss_TT(Dm, G2, T_)))
Doff = Dm + 0.3 * (lambda A: A + A.T)(rng.normal(size=(dim, dim)))
Doff = Doff + (abs(min(np.linalg.eigvalsh(Doff))) + 0.1) * np.eye(dim) * 0  # keep generic; invertibility of D+G*G
report('C9 teeth: off shell (D T != 0) Pi Q Pi depends on G',
       not np.allclose(gauss_TT(Doff, G1, T_), gauss_TT(Doff, G2, T_)))

# first-order chain with a unitarily invariant F(Q, Pr) = Tr log(1 + Pr Q Pr), Pr a projection
def F(Q, Pr):
    return np.real(np.trace(__import__('scipy.linalg', fromlist=['logm']).logm(np.eye(Q.shape[0]) + Pr @ Q @ Pr)))


try:
    import scipy.linalg as sla
    dim = 8
    A = rng.normal(size=(dim, dim)); P0 = A @ A.T + dim * np.eye(dim)
    Nm = (lambda B: B - B.T)(rng.normal(size=(dim, dim)))         # real antisymmetric = antihermitian
    dg = (lambda B: B + B.T)(rng.normal(size=(dim, dim)))
    Pr = np.diag([1.0] * 4 + [0.0] * 4)
    eps = 1e-5
    Q0 = np.linalg.inv(P0)
    # data(h') = F(Q_{g'}, e^{-eps N} Pr e^{eps N}),  Q_{g'} = (P0 + eps dg)^{-1}
    Qp = np.linalg.inv(P0 + eps * dg)
    Rn = sla.expm(-eps * Nm)
    lhs = (F(Qp, Rn @ Pr @ Rn.T) - F(Q0, Pr)) / eps
    dQ = (Nm @ Q0 - Q0 @ Nm) - Q0 @ dg @ Q0
    rhs = (F(Q0 + 1e-6 * dQ, Pr) - F(Q0 - 1e-6 * dQ, Pr)) / 2e-6
    report('C9 first-order chain: d data = dF_Q[[N,Q] - Q dg Q]  (finite differences)', abs(lhs - rhs) < 1e-4 * (1 + abs(rhs)))
    rhs_bad = (F(Q0 + 1e-6 * (-dQ + 2 * (Nm @ Q0 - Q0 @ Nm)), Pr) - F(Q0 - 1e-6 * (-dQ + 2 * (Nm @ Q0 - Q0 @ Nm)), Pr)) / 2e-6
    report('C9 teeth: wrong sign of the rotation term is rejected', abs(lhs - rhs_bad) > 1e-3)
except ImportError:
    report('C9 first-order chain (scipy missing)', False)

# C10: 4D quadrature, smeared field strengths
def c10(theta1, theta2, qv, xv, Ngrid=26, K=4.0):
    T = np.zeros((4, 4)); T[0, 1], T[2, 3] = theta1, theta2; T = T - T.T
    g1 = np.linspace(-K, K, Ngrid)
    dk = (g1[1] - g1[0]) ** 4
    KK = np.stack(np.meshgrid(g1, g1, g1, g1, indexing='ij'), -1).reshape(-1, 4)
    KQ = KK + qv
    zz = KK @ (T.T @ qv)                       # q.theta.k
    nn_ = 2 * np.sin(zz / 2) - zz
    P1 = -(KK @ T.T); P2 = -(KQ @ T.T)
    L1 = np.einsum('ij,ij->i', P1, P1); L2 = np.einsum('ij,ij->i', P2, P2)
    m = (L1 > 1e-9) & (L2 > 1e-9)
    c1 = np.array([0.3, -0.2, 0.1, 0.4]); c2 = np.array([-0.2, 0.5, 0.0, -0.3])
    fh = lambda kk, cc: np.exp(-0.5 * np.einsum('ij,ij->i', kk, kk) * 0.8) * np.exp(1j * kk @ cc)
    # O_f a = <f, p_0 a_1 - p_1 a_0>  ->  vector v_f(k) = fh(k) (-p_1, p_0, 0, 0)
    def vF(P, kk, cc):
        v = np.zeros((len(kk), 4), complex); v[:, 0] = -P[:, 1]; v[:, 1] = P[:, 0]
        return v * fh(kk, cc)[:, None]
    def vA0(kk, cc):
        v = np.zeros((len(kk), 4), complex); v[:, 2] = 1.0   # a^2: q has a 2,3-part in every case below
        return v * fh(kk, cc)[:, None]
    # kernel of delta Q = -Q delta P Q  for delta P (k -> k+q) = kern; Q(k) = Pi/L + xi Pi_L/L
    def Qm(P, L):
        out = np.zeros((len(P), 4, 4))
        pp = np.einsum('ij,ik->ijk', P, P) / L[:, None, None]
        Id = np.eye(4)[None]
        return (Id - pp) / L[:, None, None] + xv * pp / L[:, None, None]
    Q1, Q2 = Qm(P1[m], L1[m]), Qm(P2[m], L2[m])
    D = lambda P, L: L[:, None, None] * np.eye(4)[None] - np.einsum('ij,ik->ijk', P, P)
    GG = lambda P: np.einsum('ij,ik->ijk', P, P)
    dPX = nn_[m][:, None, None] * ((D(P1[m], L1[m]) + GG(P1[m]) / xv) - (D(P2[m], L2[m]) + GG(P2[m]) / xv))
    dPg = -(2 * np.sin(zz[m] / 2))[:, None, None] * (GG(P1[m]) - GG(P2[m])) / xv
    dQX = -np.einsum('nij,njk,nkl->nil', Q2, dPX, Q1)
    dQg = -np.einsum('nij,njk,nkl->nil', Q2, dPg, Q1)
    def pair(v2, v1, dQ):        # <v2(k+q), dQ v1(k)>
        return np.sum(np.einsum('ni,nij,nj->n', v2.conj(), dQ, v1)) * dk
    vf1 = vF(P1[m], KK[m], c1); vf2 = vF(P2[m], KQ[m], c2)
    va1 = vA0(KK[m], c1); va2 = vA0(KQ[m], c2)
    return (pair(vf2, vf1, dQX), pair(vf2, vf1, dQg), pair(va2, va1, dQX), pair(va2, va1, dQg))


for (th1, th2, qv, xv) in [(1.0, 1.0, np.array([0.0, 0.0, 0.6, 0.3]), 1.0),
                           (0.5, 1.3, np.array([0.4, -0.3, 0.2, 0.5]), 2.0),
                           (1.2, 0.7, np.array([-0.5, 0.2, 0.6, 0.0]), 1 / 3)]:
    FX, Fg, AX, Ag = c10(th1, th2, qv, xv)
    tag = '(theta=%.1f,%.1f xi=%.2f)' % (th1, th2, xv)
    report('C10 field strength: gauge-term change contributes 0 %s' % tag, abs(Fg) < 1e-10 * (1 + abs(FX)))
    report('C10 field strength: N-rotation change nonzero, |.|=%.3e %s' % (abs(FX), tag), abs(FX) > 1e-6)
    report('C10 teeth: component a^2 sees the gauge-term change, |.|=%.3e %s' % (abs(Ag), tag), abs(Ag) > 1e-6)

print('ALL CHECKS PASS' if ok_all else 'SOME CHECK FAILED')
