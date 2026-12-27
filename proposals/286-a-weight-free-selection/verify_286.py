#!/usr/bin/env python3
"""Package 286 verification. Run from the repository root:
    python proposals/286-a-weight-free-selection/verify_286.py
Checks (each with a counterexample tooth):
 V1 the second variation of the quartic action contracted with a constant form w has outer weights w and
    Laplacian weights w (formula of appH S_2), for w = delta and w = eta, random finite Hermitian matrices;
 V2 the middle term of S_2 equals -||sum_l w_l [X_l,a_l]||^2, so a background gauge term with weights h cancels it
    for some xi>0 iff h = c w; tooth: h != c w leaves a residual;
 V3 Fourier form of V2 on the constant block: (h th k)(h th k)^T = xi (w th k)(w th k)^T for all k iff h = +-sqrt(xi) w
    (sympy, symbolic in h);
 V4 invariant symmetric forms: so(4) -> lambda*delta, so(3,1) -> lambda*eta (dimension 1, sympy nullspace);
    stabiliser of theta_0 in so(4): invariant forms of dimension 2 for |th1| != |th2|, 1 for |th1| = |th2|;
    h(theta_0) = theta_0^T theta_0 is equivariant (random R in SO(4)) and gives P_K != P_delta when |th1| != |th2|;
 V5 covariance identity S_h[RY;RX] = S_{R^T h R}[Y;X] (random matrices, random R);
 V6 route (b): D annihilates gauge directions at a stationary point and is symmetric, so S_2^x(a + [x,u]) = S_2^x(a);
    tooth: at a non-stationary point it does not; Fourier form on the constant block for delta and eta;
 V7 Lorentzian: K = theta_0^T eta theta_0 has signature (1,3); the first-order slice multiplier is unbounded and
    ||P_K A||^2 restricted to |k.Kk| > d grows like 1/d, while for delta it converges.
"""
import numpy as np
import sympy as sp

rng = np.random.default_rng(286)
OK = []

def check(name, cond):
    print(('PASS ' if cond else 'FAIL ') + name)
    OK.append(bool(cond))

def comm(a, b):
    return a @ b - b @ a

def herm(n):
    m = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    return (m + m.conj().T) / 2

def S(X, w):
    s = 0
    for m in range(4):
        for n in range(4):
            c = comm(X[m], X[n])
            s += -0.25 * w[m] * w[n] * np.trace(c @ c)
    return s.real

def Dop(X, a, w):
    out = []
    for k in range(4):
        t = 0
        for l in range(4):
            t = t + w[l] * (comm(X[l], comm(X[l], a[k])) - comm(X[k], comm(X[l], a[l]))
                            - 2 * comm(comm(X[l], X[k]), a[l]))
        out.append(t)
    return out

def S2(X, a, w):
    Da = Dop(X, a, w)
    return 0.5 * sum(w[k] * np.trace(a[k] @ Da[k]) for k in range(4)).real

def quad_coeff(f):
    ts = np.array([-2., -1., 0., 1., 2.])
    vals = np.array([f(t) for t in ts])
    c = np.polyfit(ts, vals, 4)
    return c[2]

W = {'delta': np.array([1., 1., 1., 1.]), 'eta': np.array([-1., 1., 1., 1.])}
n = 6
for wn, w in W.items():
    for trial in range(3):
        X = [herm(n) for _ in range(4)]
        a = [herm(n) for _ in range(4)]
        q = quad_coeff(lambda t: S([X[i] + t * a[i] for i in range(4)], w))
        check('V1 %s trial %d: t^2 coefficient of S(X+ta) = S_2 (rel err %.1e)' % (wn, trial, abs(q - S2(X, a, w)) / abs(q)),
              abs(q - S2(X, a, w)) < 1e-8 * max(1, abs(q)))
    # tooth: wrong outer weight
    wbad = w * np.array([2., 1., 1., 1.])
    Da = Dop(X, a, w)
    wrong = 0.5 * sum(wbad[k] * np.trace(a[k] @ Da[k]) for k in range(4)).real
    check('V1 %s tooth: outer weights other than w fail' % wn, abs(q - wrong) > 1e-6 * abs(q))
# Euclidean positivity of S_2's Laplacian part
X = [herm(n) for _ in range(4)]; a = [herm(n) for _ in range(4)]
lap = sum(np.trace(a[k] @ comm(X[l], comm(X[l], a[k]))) for k in range(4) for l in range(4)).real
check('V1 delta: Laplacian part sum_k,l Tr(a_k[X_l,[X_l,a_k]]) >= 0 (%.3f)' % lap, lap >= 0)

# V2 middle term
def Gh(X, a, h):
    return sum(h[l, m] * comm(X[l], a[m]) for l in range(4) for m in range(4))

def hs2(m):
    return np.trace(m @ m.conj().T).real

for wn, w in W.items():
    X = [herm(n) for _ in range(4)]; a = [herm(n) for _ in range(4)]
    mid = sum(w[k] * np.trace(a[k] @ (-sum(w[l] * comm(X[k], comm(X[l], a[l])) for l in range(4)))) for k in range(4)).real
    G = Gh(X, a, np.diag(w))
    check('V2 %s: middle-term form = -||G_w||^2' % wn, abs(mid + hs2(G)) < 1e-8 * max(1, abs(mid)))
    # tooth: h not proportional to w -> no xi makes ||G_h||^2/xi = ||G_w||^2 for all a
    h = np.diag(w) + 0.3 * np.eye(4)[[1, 0, 2, 3]]  # symmetric off-diagonal perturbation
    ratios = []
    for _ in range(6):
        a = [herm(n) for _ in range(4)]
        ratios.append(hs2(Gh(X, a, h)) / hs2(Gh(X, a, np.diag(w))))
    check('V2 %s tooth: h != c w gives a-dependent ratio ||G_h||^2/||G_w||^2 (spread %.3f)' % (wn, np.ptp(ratios)), np.ptp(ratios) > 1e-3)
    ratios = []
    for _ in range(6):
        a = [herm(n) for _ in range(4)]
        ratios.append(hs2(Gh(X, a, 2.5 * np.diag(w))) / hs2(Gh(X, a, np.diag(w))))
    check('V2 %s: h = 2.5 w gives constant ratio 6.25' % wn, np.ptp(ratios) < 1e-9 and abs(ratios[0] - 6.25) < 1e-9)

# V3 symbolic
k = sp.symbols('k0:4')
t1, t2 = sp.symbols('theta1 theta2', nonzero=True)
th = sp.zeros(4); th[0, 1] = t1; th[1, 0] = -t1; th[2, 3] = t2; th[3, 2] = -t2
hs = sp.symbols('h0:10')
H = sp.Matrix(4, 4, lambda i, j: hs[[0, 1, 2, 3, 1, 4, 5, 6, 2, 5, 7, 8, 3, 6, 8, 9][4 * i + j]])
kv = sp.Matrix(k)
for wn, w in W.items():
    Wm = sp.diag(*[int(x) for x in w])
    vh = H * th * kv; vw = Wm * th * kv
    eqs = []
    for i in range(4):
        for j in range(i + 1, 4):
            expr = sp.expand(vh[i] * vw[j] - vh[j] * vw[i])
            eqs += sp.Poly(expr, *k).coeffs()
    sol = sp.solve(eqs, hs, dict=True)
    Hs = H.subs(sol[0])
    free = Hs.free_symbols - {t1, t2}
    lam = list(free)
    ok = len(sol) == 1 and len(lam) == 1 and sp.simplify(Hs - lam[0] * Wm) == sp.zeros(4)
    check('V3 %s: (h th k) parallel to (w th k) for all k  <=>  h = lambda w  (solution %s)' % (wn, sp.simplify(Hs / lam[0]).diagonal() if ok else sol), ok)

# V4 invariant forms
def gens(eta):
    G = []
    for i in range(4):
        for j in range(i + 1, 4):
            E = sp.zeros(4); E[i, j] = 1; E[j, i] = -1
            G.append(sp.Matrix(eta) * E)  # L = eta E with E antisymmetric satisfies L^T eta + eta L = 0 for eta^2=1
    return G

def inv_forms(G):
    eqs = []
    for L in G:
        M = L.T * H + H * L
        eqs += list(M)
    A, _ = sp.linear_eq_to_matrix(eqs, hs)
    return A.nullspace()

for wn, w in W.items():
    Wm = sp.diag(*[int(x) for x in w])
    G = gens(Wm)
    assert all(sp.simplify(L.T * Wm + Wm * L) == sp.zeros(4) for L in G)
    ns = inv_forms(G)
    Hn = H.subs(dict(zip(hs, ns[0]))) if len(ns) == 1 else None
    ok = len(ns) == 1 and sp.simplify(Hn - Hn[1, 1] * Wm) == sp.zeros(4)
    check('V4 %s: invariant symmetric forms of the identity component = span(%s) (dim %d)' % (wn, wn, len(ns)), ok)
ev_eta = np.linalg.eigvalsh(np.diag(W['eta']))
check('V4 eta: every nonzero multiple of eta is indefinite (eigenvalue signs of eta: %s), so no positive-definite invariant form' % np.sign(ev_eta), ev_eta.min() < 0 < ev_eta.max())

# stabiliser of theta_0 in so(4)
cs = sp.symbols('c0:6')
basis = gens(sp.eye(4))
for lab, (a1, a2) in {'|th1|!=|th2|': (1, 2), '|th1|=|th2|': (1, 1), 'th1=-th2': (1, -1)}.items():
    th0 = sp.zeros(4); th0[0, 1] = a1; th0[1, 0] = -a1; th0[2, 3] = a2; th0[3, 2] = -a2
    L = sum((c * B for c, B in zip(cs, basis)), sp.zeros(4))
    A, _ = sp.linear_eq_to_matrix(list(L * th0 + th0 * L.T), cs)
    stab = [sum((v[i] * basis[i] for i in range(6)), sp.zeros(4)) for v in A.nullspace()]
    ns = inv_forms(stab)
    expect = 2 if abs(a1) != abs(a2) else 1
    check('V4 stabiliser of theta_0 (%s): dim stab = %d, invariant forms dim = %d (expect %d)' % (lab, len(stab), len(ns), expect), len(ns) == expect)

# equivariance of theta_0^T theta_0 and its teeth
def rand_SO4():
    q, r = np.linalg.qr(rng.normal(size=(4, 4)))
    q = q * np.sign(np.diag(r))
    if np.linalg.det(q) < 0:
        q[:, 0] *= -1
    return q
thn = np.zeros((4, 4)); thn[0, 1], thn[1, 0], thn[2, 3], thn[3, 2] = 1.0, -1.0, 2.0, -2.0
hf = lambda T: T.T @ T
R = rand_SO4()
lhs = hf(R @ thn @ R.T); rhs = R @ hf(thn) @ R.T  # R^{-T} h R^{-1} = R h R^T for orthogonal R
check('V4 h(theta_0)=theta_0^T theta_0 is SO(4)-equivariant', np.allclose(lhs, rhs))
check('V4 h(theta_0)=theta_0^T theta_0 not proportional to delta for |th1|!=|th2|', not np.allclose(hf(thn) / hf(thn)[0, 0], np.eye(4)))
def PK(K, kk):
    Kk = K @ kk
    return np.eye(4) - np.outer(kk, Kk) / (kk @ Kk)
K1 = thn.T @ np.eye(4) @ thn; K2 = thn.T @ hf(thn) @ thn
kk = np.array([0.3, -0.7, 0.5, 0.2])
check('V4 tooth: P_K for h=delta and h=theta_0^T theta_0 differ (|th1|!=|th2|)', not np.allclose(PK(K1, kk), PK(K2, kk)))
thq = np.zeros((4, 4)); thq[0, 1], thq[1, 0], thq[2, 3], thq[3, 2] = 1.5, -1.5, 1.5, -1.5
check('V4 |th1|=|th2|: theta_0^T theta_0 proportional to delta', np.allclose(hf(thq) / hf(thq)[0, 0], np.eye(4)))

# V5 covariance identity
X = [herm(n) for _ in range(4)]; Y = [herm(n) for _ in range(4)]
Rm = rand_SO4(); h = np.diag([1., 2., 3., 4.]) + 0.1
h = (h + h.T) / 2
def Sh(Y, X, h):
    d = [Y[i] - X[i] for i in range(4)]
    return sum(h[m, nn] * np.trace(d[m] @ d[nn]) for m in range(4) for nn in range(4)).real
RX = [sum(Rm[m, nn] * X[nn] for nn in range(4)) for m in range(4)]
RY = [sum(Rm[m, nn] * Y[nn] for nn in range(4)) for m in range(4)]
check('V5 S_h[RY;RX] = S_{R^T h R}[Y;X]', abs(Sh(RY, RX, h) - Sh(Y, X, Rm.T @ h @ Rm)) < 1e-9)
check('V5 tooth: S_h[RY;RX] != S_h[Y;X] for h not invariant', abs(Sh(RY, RX, h) - Sh(Y, X, h)) > 1e-6)

# V6 route (b)
for wn, w in W.items():
    Xs = [np.diag(rng.normal(size=n)).astype(complex) for _ in range(4)]  # commuting: stationary
    u = herm(n); a = [herm(n) for _ in range(4)]; b = [herm(n) for _ in range(4)]
    gauge = [comm(Xs[kk_], u) for kk_ in range(4)]
    Dg = Dop(Xs, gauge, w)
    check('V6 %s: D annihilates gauge directions at a stationary (commuting) point' % wn, max(np.abs(x).max() for x in Dg) < 1e-9)
    sym = abs(sum(w[q] * np.trace(a[q] @ Dop(Xs, b, w)[q]) for q in range(4)) - sum(w[q] * np.trace(b[q] @ Dop(Xs, a, w)[q]) for q in range(4)))
    check('V6 %s: w-weighted form of D symmetric' % wn, sym < 1e-9)
    ag = [a[q] + gauge[q] for q in range(4)]
    check('V6 %s: S_2^x(a + [x,u]) = S_2^x(a) at the stationary point' % wn, abs(S2(Xs, ag, w) - S2(Xs, a, w)) < 1e-8)
    Xn = [herm(n) for _ in range(4)]  # generic: not stationary
    gauge = [comm(Xn[q], u) for q in range(4)]
    ident = Dop(Xn, gauge, w)
    Ssum = sum(w[l] * comm(Xn[l], comm(Xn[l], Xn[0])) for l in range(4))
    check('V6 %s: identity (D[X,u])_0 = [sum_l w_l[X_l,[X_l,X_0]],u] for generic X' % wn, np.allclose(ident[0], comm(Ssum, u)))
    ag = [a[q] + gauge[q] for q in range(4)]
    check('V6 %s tooth: at a non-stationary point S_2 changes along gauge directions' % wn, abs(S2(Xn, ag, w) - S2(Xn, a, w)) > 1e-6)
    # Fourier form on the constant block: Q(a) = (p.wp)(a.wa) - (p.wa)^2, p = theta_0 k, invariant under a -> a + p phi
    p = thn @ rng.normal(size=4); av = rng.normal(size=4); wm = np.diag(w)
    Q = lambda v: (p @ wm @ p) * (v @ wm @ v) - (p @ wm @ v) ** 2
    check('V6 %s: constant-block symbol Q(a + p phi) = Q(a)' % wn, abs(Q(av + 0.77 * p) - Q(av)) < 1e-10)

# V7 Lorentzian
eta = np.diag([-1., 1., 1., 1.])
Kl = thn.T @ eta @ thn
ev = np.linalg.eigvalsh(Kl)
check('V7 K = theta_0^T eta theta_0 has signature (1,3): eigenvalues %s' % np.round(ev, 3), (ev < 0).sum() == 1 and (ev > 0).sum() == 3)
Ke = thn.T @ thn
# Monte Carlo with Gaussian importance sampling: A_alpha = delta_{alpha 0} exp(-|k|^2/2) in Fourier,
# singular part of P_K A is k (Kk)_0 A^/(k.Kk); its squared norm restricted to |k.Kk| > d.
mc = np.random.default_rng(2860)
KK = mc.normal(size=(4_000_000, 4))  # density prop. to exp(-|k|^2/2); integrand |k|^2 (Kk)_0^2 exp(-|k|^2)/q^2
def sing_norm(K, d):
    q = np.einsum('ni,ij,nj->n', KK, K, KK)
    Kk0 = (KK @ K)[:, 0]
    m = np.abs(q) > d
    val = np.zeros(len(q))
    val[m] = (KK[m] ** 2).sum(1) * Kk0[m] ** 2 * np.exp(-(KK[m] ** 2).sum(1) / 2) / q[m] ** 2
    return (2 * np.pi) ** 2 * val.mean()
ds = [0.2, 0.1, 0.05, 0.025]
vl = [sing_norm(Kl, d) for d in ds]; ve = [sing_norm(Ke, d) for d in ds]
print('   Lorentzian ||k (Kk)_0 A^/(k.Kk)||^2 on |k.Kk|>d, d=%s:' % ds, ['%.2f' % v for v in vl])
print('   Euclidean  same                                     :', ['%.3f' % v for v in ve])
rl = [vl[i + 1] / vl[i] for i in range(3)]; re_ = [ve[i + 1] / ve[i] for i in range(3)]
check('V7 Lorentzian: norm grows like 1/d (ratios as d halves %s, all > 1.6)' % ['%.2f' % r for r in rl], all(r > 1.6 for r in rl))
check('V7 Euclidean: norm converges (ratios %s, all < 1.02)' % ['%.4f' % r for r in re_], all(r < 1.02 for r in re_))

print('SUMMARY: %d/%d PASS' % (sum(OK), len(OK)))
assert all(OK)
