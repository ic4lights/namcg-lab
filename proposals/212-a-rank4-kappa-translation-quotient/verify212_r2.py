# -*- coding: utf-8 -*-
"""Verification for proposal 212 r2: kappa and the consumers of the rank-4 symmetry class.

Finite-matrix model of the item-210 setting: fluctuations f = a + c*1 on C^N with the
finite-rank parts a_k Hermitian, supported in the first n < N coordinates (the stand-in
for range in D_0), and c_k real; the scalar part is read off the last diagonal entry (the
rule b + s = s on the kernel of a finite-rank b), as in the item-210 paragraph.
Maps: L(a + c)_k = R_k^l U a_l U^* + mu_k^l Tr a_l + M_k^l c_l, U unitary or antiunitary
acting on the support block only.

Usage: python verify212_r2.py [N n seed]   (defaults 14 5 212)
Checks:
 V1 composition law (R,U,mu,M)(R',U',mu',M') = (RR', UU', mu R' + M mu', MM') incl. antiunitary U
 V2 modulo constant shifts every T agrees with T_c (independent of mu, M); teeth: full image depends on mu, M
 V3 commutator functionals (kinetic Delta S, a K_0-type derivation functional) are kappa-blind;
    teeth: mass term Tr Y^2 and regulated functional Tr(Lambda(Y-X)) with Tr Lambda != 0 see kappa
 V4 lifted flows g_t = flow + t nu Tr a form a one-parameter group on configurations; their induced
    group on the quotient is the flow's; the positive complex structure J = A(-A^2)^{-1/2} agrees;
    pure-kappa one-parameter groups induce the identity (every vector fixed)
 V5 cocycle mu_t = (int_0^t e^{um} du) nu, M_t = e^{tm} (sympy exact + numeric)
 V6 joint kernel of the derivations ad X_k on Hermitian matrices = scalars for an irreducible set;
    teeth: a reducible (block) set has a larger kernel
 V8 (r2) covariance under U_0 = {1 + finite rank} cancels the mu-term (finite-part trace 0); teeth: non-unitary V
 V7 the item-210 sequence Q_j/j: quotient image HS norm -> 0 for every mu, scalar part == mu
    (the discontinuity sits in the constant-shift component only)
"""
import sys
import numpy as np
import scipy.linalg as sla
import sympy as sp

N = int(sys.argv[1]) if len(sys.argv) > 1 else 14
n = int(sys.argv[2]) if len(sys.argv) > 2 else 5
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 212
assert 2 <= n < N
rng = np.random.default_rng(seed)
TOL = 1e-9
fails = []


def ok(name, cond, info=''):
    print('%-4s %-62s %s' % ('PASS' if cond else 'FAIL', name, info))
    if not cond:
        fails.append(name)


def herm_block(r=None):
    """Hermitian finite-rank matrix supported in the first n coordinates."""
    A = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    A = (A + A.conj().T) / 2
    if r is not None:
        w, V = np.linalg.eigh(A)
        w[r:] = 0
        A = V @ np.diag(w) @ V.conj().T
    out = np.zeros((N, N), complex)
    out[:n, :n] = A
    return out


def rand_U():
    Z = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    Q, _ = np.linalg.qr(Z)
    W = np.eye(N, dtype=complex)
    W[:n, :n] = Q
    return (W, bool(rng.integers(0, 2)))


def conjU(U, a):
    W, anti = U
    b = a.conj() if anti else a
    return W @ b @ W.conj().T


def composeU(U, Up):
    """(U Up) acting as a -> U(Up a Up^*)U^*."""
    W, anti = U
    Wp, antip = Up
    Wp_eff = Wp.conj() if anti else Wp
    return (W @ Wp_eff, anti != antip)


w = np.array([-1.0, 1.0, 1.0, 1.0])
rng.shuffle(w)


def rand_R():
    G = rng.normal(size=(4, 4))
    A = G - np.diag(w) @ G.T @ np.diag(w)   # w-antisymmetric generator: A^T diag(w) + diag(w) A = 0
    R = sla.expm(0.3 * A)
    assert np.allclose(R.T @ np.diag(w) @ R, np.diag(w))
    return R


def scalar_part(f):
    return f[N - 1, N - 1].real


def L(data, fl):
    """fl = list of 4 NxN fluctuations a_k + c_k 1; returns the image list."""
    R, U, mu, M = data
    a = [f - scalar_part(f) * np.eye(N) for f in fl]
    c = np.array([scalar_part(f) for f in fl])
    tr = np.array([np.trace(x).real for x in a])
    Ua = [conjU(U, x) for x in a]
    out = []
    for k in range(4):
        fin = sum(R[k, l] * Ua[l] for l in range(4))
        s = mu[k] @ tr + M[k] @ c
        out.append(fin + s * np.eye(N))
    return out


def rand_data(kappa=True):
    R = rand_R()
    U = rand_U()
    mu = rng.normal(size=(4, 4)) if kappa else np.zeros((4, 4))
    M = (R + rng.normal(size=(4, 4))) if kappa else R.copy()
    return (R, U, mu, M)


def rand_fl(rank=2):
    return [herm_block(rank) + rng.normal() * np.eye(N) for _ in range(4)]


def dist(F, G):
    return max(np.abs(x - y).max() for x, y in zip(F, G))


def quotient(F):
    return [f - scalar_part(f) * np.eye(N) for f in F]


# ---------------- V1 composition law
worst = 0.0
for _ in range(20):
    d1, d2 = rand_data(), rand_data()
    fl = rand_fl()
    lhs = L(d1, L(d2, fl))
    R, U, mu, M = d1
    Rp, Up, mup, Mp = d2
    d12 = (R @ Rp, composeU(U, Up), mu @ Rp + M @ mup, M @ Mp)
    worst = max(worst, dist(lhs, L(d12, fl)))
ok('V1 composition law (block matrix [[R,0],[mu,M]]), antiunitary incl.', worst < TOL, 'max dev %.2e' % worst)
# teeth: the naive law mu'' = mu + mup is wrong
d1, d2 = rand_data(), rand_data()
fl = rand_fl()
R, U, mu, M = d1
Rp, Up, mup, Mp = d2
bad = (R @ Rp, composeU(U, Up), mu + mup, M @ Mp)
ok('V1-teeth naive mu-composition detected as wrong', dist(L(d1, L(d2, fl)), L(bad, fl)) > 1e-3)
# section and kernel
R0, U0 = rand_R(), rand_U()
cls = (R0, U0, np.zeros((4, 4)), R0)
ker = (np.eye(4), (np.eye(N, dtype=complex), False), rng.normal(size=(4, 4)), rng.normal(size=(4, 4)) + 3 * np.eye(4))
fl = rand_fl()
ok('V1 kernel elements act trivially modulo constant shifts', dist(quotient(L(ker, fl)), quotient(fl)) < TOL)
ok('V1 kernel element is not the identity on configurations (teeth)', dist(L(ker, fl), fl) > 1e-3)
# normality: g k g^{-1} in kernel: check quotient action of commutator-conjugate trivial
ginv_fl = None  # conjugate check via composition law on data
Rinv = np.linalg.inv(R0)
W0, anti0 = U0
Uinv = (W0.conj().T if not anti0 else W0.T, anti0)
cls_inv = (Rinv, Uinv, np.zeros((4, 4)), Rinv)
x = L(cls, L(ker, L(cls_inv, fl)))
ok('V1 kernel is normal (g k g^-1 trivial modulo shifts)', dist(quotient(x), quotient(fl)) < 1e-8)
ok('V1 inverse of class element is correct', dist(L(cls, L(cls_inv, fl)), fl) < 1e-8)

# ---------------- V2 quotient independence
worst = 0.0
seen = 0.0
for _ in range(20):
    R, U, mu, M = rand_data()
    fl = rand_fl()
    Tc = L((R, U, np.zeros((4, 4)), R), fl)
    T = L((R, U, mu, M), fl)
    worst = max(worst, dist(quotient(T), quotient(Tc)))
    seen = max(seen, dist(T, Tc))
ok('V2 T == T_c modulo constant shifts for random (mu, M)', worst < TOL, 'max dev %.2e' % worst)
ok('V2-teeth T != T_c on configurations (kappa visible there)', seen > 1e-2, 'max dev %.2e' % seen)

# ---------------- V3 consumers built from commutators vs functionals seeing scalars
X = []
for _ in range(4):
    B = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
    X.append((B + B.conj().T) / 2)


def comm(A, B):
    return A @ B - B @ A


def S_kin(Y):
    s = 0
    for m in range(4):
        for v in range(4):
            K = comm(Y[m], Y[v])
            s += w[m] * w[v] * np.trace(K @ K)
    return (-s / 4).real


def F_deriv(Y):
    """a K_0-type functional: built from X, a fixed operator H and the derivations [X_l, Y_k - X_k]."""
    H = X[0] @ X[1] + X[1] @ X[0]
    s = 0
    for k in range(4):
        for l in range(4):
            s += np.trace(X[k] @ comm(X[l], Y[k] - X[k]) @ H @ comm(X[l], Y[k] - X[k]))
    return s.real


Lam = np.diag(rng.uniform(0.5, 1.0, size=N))   # Tr Lam != 0 (stand-in for a trace-class regulator)


def F_reg(Y):
    return sum(np.trace(Lam @ (Y[k] - X[k])).real for k in range(4))


def F_mass(Y):
    return sum(np.trace(Y[k] @ Y[k]).real for k in range(4))


worst_kin = worst_der = 0.0
min_reg = min_mass = np.inf
for _ in range(10):
    R, U, mu, M = rand_data()
    fl = rand_fl()
    Tc = L((R, U, np.zeros((4, 4)), R), fl)
    T = L((R, U, mu, M), fl)
    Yc = [X[k] + Tc[k] for k in range(4)]
    Yk = [X[k] + T[k] for k in range(4)]
    worst_kin = max(worst_kin, abs(S_kin(Yk) - S_kin(Yc)) / (1 + abs(S_kin(Yc))))
    worst_der = max(worst_der, abs(F_deriv(Yk) - F_deriv(Yc)) / (1 + abs(F_deriv(Yc))))
    kap = np.array([scalar_part(T[k]) - scalar_part(Tc[k]) for k in range(4)])
    pred = np.trace(Lam).real * kap.sum()
    min_reg = min(min_reg, abs(F_reg(Yk) - F_reg(Yc)))
    ok_reg = abs((F_reg(Yk) - F_reg(Yc)) - pred) < 1e-8 * (1 + abs(pred))
    if not ok_reg:
        fails.append('V3 regulated functional formula')
    min_mass = min(min_mass, abs(F_mass(Yk) - F_mass(Yc)))
ok('V3 kinetic term (commutators) blind to kappa', worst_kin < 1e-10, 'rel dev %.2e' % worst_kin)
ok('V3 derivation-built functional (K_0-type) blind to kappa', worst_der < 1e-10, 'rel dev %.2e' % worst_der)
ok('V3-teeth Tr(Lambda(Y-X)) changes by Tr(Lambda) * sum kappa (Tr Lambda != 0)', min_reg > 1e-6, 'min |change| %.2e' % min_reg)
ok('V3-teeth mass term Tr Y^2 sees kappa', min_mass > 1e-6, 'min |change| %.2e' % min_mass)
# Lambda with zero trace is blind on the scalar direction: control the other way
Lam0 = Lam - np.trace(Lam) / N * np.eye(N)
F0 = lambda Y: sum(np.trace(Lam0 @ (Y[k] - X[k])).real for k in range(4))
R, U, mu, M = rand_data()
fl = rand_fl()
Tc = L((R, U, np.zeros((4, 4)), R), fl)
T = L((R, U, mu, M), fl)
ok('V3 traceless Lambda: functional blind to kappa (the scalar direction)',
   abs(F0([X[k] + T[k] for k in range(4)]) - F0([X[k] + Tc[k] for k in range(4)])) < 1e-9)

# ---------------- V4 lifted flows and the positive complex structure
hdiag = np.exp(rng.uniform(-1.5, 1.5, size=n))
hdiag = np.sort(hdiag)
assert np.min(np.diff(np.log(hdiag))) > 1e-3
idx = [(i, j) for i in range(n) for j in range(i + 1, n)]   # off-diagonal real basis: no fixed vectors


def basis():
    B = []
    for (i, j) in idx:
        E = np.zeros((N, N), complex); E[i, j] = E[j, i] = 1 / np.sqrt(2); B.append(E)
        F = np.zeros((N, N), complex); F[i, j] = -1j / np.sqrt(2); F[j, i] = 1j / np.sqrt(2); B.append(F)
    return B


BAS = basis()
dimV = len(BAS)


def coords(a):
    return np.array([np.trace(b @ a).real for b in BAS])


def flow_data(t, nu=None, m=None):
    U = (np.diag(np.concatenate([hdiag ** (1j * t), np.ones(N - n)])), False)
    mu = np.zeros((4, 4)) if nu is None else t * nu
    M = np.eye(4) if m is None else sla.expm(t * m)
    if nu is not None and m is not None:
        # mu_t = (int_0^t e^{um} du) nu
        Big = np.zeros((8, 8)); Big[:4, :4] = m; Big[:4, 4:] = np.eye(4)
        Phi = sla.expm(t * Big)[:4, 4:]          # exact int_0^t e^{um} du (Van Loan block)
        mu = Phi @ nu
    return (np.eye(4), U, mu, M)


def induced_matrix(data, label=2):
    """matrix of the induced real-linear map on the label-'label' fluctuations modulo shifts."""
    cols = []
    for b in BAS:
        fl = [np.zeros((N, N), complex) for _ in range(4)]
        fl[label] = b.copy()
        img = quotient(L(data, fl))[label]
        cols.append(coords(img))
    return np.array(cols).T


def Jpos(A):
    S = -A @ A
    ev, V = np.linalg.eigh((S + S.T) / 2)
    assert ev.min() > 1e-10, 'generator has fixed vectors'
    return A @ V @ np.diag(ev ** -0.5) @ V.T


eps = 1e-6
A_flow = (induced_matrix(flow_data(eps)) - induced_matrix(flow_data(-eps))) / (2 * eps)
J_flow = Jpos(A_flow)
ok('V4 flow generator antisymmetric, J^2 = -1, J orthogonal',
   np.allclose(A_flow, -A_flow.T, atol=1e-6) and np.allclose(J_flow @ J_flow, -np.eye(dimV), atol=1e-6))
nu = rng.normal(size=(4, 4))
mgen = 0.2 * rng.normal(size=(4, 4))
devs = []
for (nuu, mm) in ((nu, None), (nu, mgen), (None, mgen)):
    Ap = (induced_matrix(flow_data(eps, nuu, mm)) - induced_matrix(flow_data(-eps, nuu, mm))) / (2 * eps)
    devs.append(np.abs(Jpos(Ap) - J_flow).max())
ok('V4 lifted flows (nu, m) induce the same J as the flow', max(devs) < 1e-6, 'max dev %.2e' % max(devs))
# group law of the lift on configurations (exact composition law, mu_t = t nu, M = 1)
fl = rand_fl()
t, s = 0.37, -0.81
g = lambda tt: flow_data(tt, nu)
lhs = L(g(t), L(g(s), fl))
rhs = L(g(t + s), fl)
ok('V4 lift t -> flow + t nu Tr a is a one-parameter group on configurations', dist(lhs, rhs) < 1e-9, 'dev %.2e' % dist(lhs, rhs))
ok('V4-teeth lift differs from the flow on configurations', dist(L(g(t), fl), L(flow_data(t), fl)) > 1e-3)
# pure-kappa one-parameter group: induced identity
pure = lambda tt: (np.eye(4), (np.eye(N, dtype=complex), False), tt * nu, sla.expm(tt * mgen))
Ak = (induced_matrix(pure(eps)) - induced_matrix(pure(-eps))) / (2 * eps)
ok('V4 pure-kappa group induces the identity modulo shifts (every vector fixed)', np.abs(Ak).max() < 1e-8)
# teeth: on (a, c)-coordinates the lift is not orthogonal (mu couples Tr a into c)
fl1 = [np.zeros((N, N), complex) for _ in range(4)]
P = np.zeros((N, N), complex); P[0, 0] = 1.0
fl1[2] = P
img = L(g(t), fl1)
shift = np.array([scalar_part(img[k]) for k in range(4)])
ok('V4-teeth the lift shifts the scalar component of P_u by t nu_{k2} (kappa nonzero)',
   np.allclose(shift, t * nu[:, 2], atol=1e-12) and np.abs(shift).max() > 1e-3)

# ---------------- V5 cocycle exact
t_, s_, u_ = sp.symbols('t s u', real=True)
m_ = sp.Matrix([[0, 1], [-2, 0]]) / 3
nu_ = sp.Matrix([1, 2])
Mt = lambda tt: (m_ * tt).exp()
mu_t = lambda tt: sp.integrate((m_ * u_).exp(), (u_, 0, tt)) * nu_
expr = sp.simplify(mu_t(t_ + s_) - (mu_t(t_) + Mt(t_) * mu_t(s_)))
ok('V5 cocycle mu_{t+s} = mu_t + M_t mu_s (sympy exact)', expr == sp.zeros(2, 1))
expr2 = sp.simplify(Mt(t_ + s_) - Mt(t_) * Mt(s_))
ok('V5 M_{t+s} = M_t M_s (sympy exact)', expr2 == sp.zeros(2, 2))
bad_mu = lambda tt: tt * nu_
expr3 = sp.simplify(bad_mu(t_ + s_) - (bad_mu(t_) + Mt(t_) * bad_mu(s_)))
ok('V5-teeth mu_t = t nu fails the cocycle when m != 0', expr3 != sp.zeros(2, 1))
# numeric check of the generator-level lift (m != 0) group law
gm = lambda tt: flow_data(tt, nu, mgen)
d = dist(L(gm(0.3), L(gm(0.5), fl)), L(gm(0.8), fl))
ok('V5 numeric lift with m != 0 is a one-parameter group', d < 1e-5, 'dev %.2e' % d)

# ---------------- V6 joint kernel of derivations = scalars
def ad_matrix(Xs, dim):
    rows = []
    E = []
    for i in range(dim):
        for j in range(dim):
            e = np.zeros((dim, dim), complex); e[i, j] = 1; E.append(e)
    for Xk in Xs:
        rows.append(np.array([comm(Xk, e).ravel() for e in E]).T)
    return np.vstack(rows)


dim = 6
Xs = []
for _ in range(2):
    B = rng.normal(size=(dim, dim)) + 1j * rng.normal(size=(dim, dim)); Xs.append((B + B.conj().T) / 2)
sv = np.linalg.svd(ad_matrix(Xs, dim), compute_uv=False)
null = int((sv < 1e-9 * sv.max()).sum())
ok('V6 joint kernel of ad X_k (irreducible pair) is 1-dimensional (scalars)', null == 1, 'nullity %d' % null)
Xr = [sla.block_diag(x[:3, :3], x[3:, 3:]) for x in Xs]
sv = np.linalg.svd(ad_matrix(Xr, dim), compute_uv=False)
null_r = int((sv < 1e-9 * sv.max()).sum())
ok('V6-teeth reducible (block) pair has larger joint kernel', null_r >= 2, 'nullity %d' % null_r)

# ---------------- V7 discontinuity sits in the scalar component
R, U, mu, M = rand_data()
hs = []
sc = []
for j in range(1, n + 1):
    Q = np.zeros((N, N), complex); Q[:j, :j] = np.eye(j)
    fl = [np.zeros((N, N), complex) for _ in range(4)]
    fl[1] = Q / j
    img = L((R, U, mu, M), fl)
    hs.append(max(np.linalg.norm(quotient(img)[k]) for k in range(4)))
    sc.append(np.array([scalar_part(img[k]) for k in range(4)]))
ok('V7 quotient image HS norm = |R_k1| j^{-1/2} (-> 0)',
   all(abs(hs[j - 1] - np.abs(R[:, 1]).max() / np.sqrt(j)) < 1e-9 for j in range(1, n + 1)))
ok('V7 scalar component == mu_{k1} for every j (does not -> 0)',
   all(np.allclose(sc[j - 1], mu[:, 1], atol=1e-9) for j in range(1, n + 1)))

# ---------------- V8 (r2, review-212-r1 finding 3): covariance under U_0 leaves mu free
# V = 1 + A with A supported in the first n coordinates (stand-in for 1 + finite rank, range in D_0), V unitary.
# The finite-rank part of V X V^* - X is A X + X A^* + A X A^*; each term has finite rank, and its trace is
# Tr(X (A + A^* + A^* A)) = 0 because A + A^* + A^* A = V^* V - 1 = 0. The mu-term of T(V Y V^*) - W T(Y) W^*
# is mu Tr(finite-rank part of V X V^* - X), so it cancels. The individual terms are traced separately
# (no use of Tr(V X V^*) = Tr X, which is unavailable for an unbounded X).
Xb = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N))
Xb = (Xb + Xb.conj().T) / 2 + np.diag(np.arange(N) * 10.0)
Wb = rand_U()[0]
Ab = Wb - np.eye(N)
assert np.abs(Ab[n:, :]).max() < 1e-12 and np.abs(Ab[:, n:]).max() < 1e-12
terms = [Ab @ Xb, Xb @ Ab.conj().T, Ab @ Xb @ Ab.conj().T]
tr8 = sum(np.trace(t) for t in terms)
ok('V8 Tr of finite-rank part of VXV*-X vanishes for V = 1 + A unitary (A block)', abs(tr8) < 1e-8 * np.abs(Xb).max(),
   '|Tr| %.2e' % abs(tr8))
ok('V8 identity A + A* + A*A = 0 for V unitary', np.abs(Ab + Ab.conj().T + Ab.conj().T @ Ab).max() < 1e-12)
Ac = 0.3 * np.zeros((N, N)); Ac[:n, :n] = 0.3 * np.eye(n)
tr8c = sum(np.trace(t) for t in [Ac @ Xb, Xb @ Ac.conj().T, Ac @ Xb @ Ac.conj().T])
ok('V8-teeth non-unitary V = 1 + 0.3 P gives a nonzero trace (= Tr(X(0.6+0.09)P))',
   abs(tr8c - 0.69 * np.trace(Xb[:n, :n])) < 1e-8 * max(1.0, abs(tr8c)) and abs(tr8c) > 1e-6, 'Tr %.3e' % abs(tr8c))
# mu-term cancels: scalar part of T(V(X+a)V^*) - W T(X+a) W^* reduces to mu_k^l Tr(finite part of V X_l V^* - X_l) = 0
mu8 = rng.normal(size=(4, 4))
Xs8 = [Xb + k * np.diag(np.arange(N, dtype=float)) for k in range(4)]
tr_l = np.array([sum(np.trace(t) for t in [Ab @ Xl, Xl @ Ab.conj().T, Ab @ Xl @ Ab.conj().T]).real for Xl in Xs8])
ok('V8 mu-contribution mu_k^l Tr(finite part of V X_l V* - X_l) vanishes for every mu', np.abs(mu8 @ tr_l).max() < 1e-7,
   'max %.2e' % np.abs(mu8 @ tr_l).max())

print('params N=%d n=%d seed=%d w=%s' % (N, n, seed, w.tolist()))
print('VERIFY212', 'PASS' if not fails else 'FAIL %r' % fails)
sys.exit(0 if not fails else 1)
