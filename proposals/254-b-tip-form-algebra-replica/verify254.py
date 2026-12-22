#!/usr/bin/env python3
"""Item 254 verification: the Renyi cover of the constant-Theta state as a background displacement.

Parts
  A  exact algebra of the twisted cover w_n = (+)_r X^{(1+r/n)} (finite truncation, dense superoperators)
  B  tree-level Hessian of rotation-covariant displacements of the Heisenberg configuration (exact / sympy)
  C  heat traces of the single-twist block on l-chains (2 theta = 1): transported part, first order in T,
     exact difference, second a-derivative
Every check prints PASS/FAIL; every control prints CTRL ... FIRED. Exit code 0 iff all pass.
Run:  python proposals/254-b-tip-form-algebra-replica/verify254.py
"""
import sys, time
import numpy as np
import sympy as sp
from scipy.linalg import eigh_tridiagonal

NPASS = 0; NFAIL = 0; NCTRL = 0
def check(name, ok, info=''):
    global NPASS, NFAIL
    if ok: NPASS += 1; print('PASS', name, info)
    else:  NFAIL += 1; print('FAIL', name, info)
def ctrl(name, fired):
    global NCTRL, NFAIL
    if fired: NCTRL += 1; print('CTRL', name, 'FIRED')
    else: NFAIL += 1; print('FAIL control did not fire:', name)

T0 = time.time()
# ------------------------------------------------------------------ Part A: exact algebra of the cover
def shift(M, c, theta=0.5):
    X = np.zeros((M, M))
    for p in range(M - 1):
        X[p, p + 1] = np.sqrt(2 * theta * (p + c))
    return X
def L(a): return np.kron(a, np.eye(a.shape[0]))          # row-major vec: vec(a phi) = (a (x) I) vec(phi)
def R(b): return np.kron(np.eye(b.shape[0]), b.T)        # vec(phi b) = (I (x) b^T) vec(phi)
def ad(a): return L(a) - R(a)
def Bform(Y, Z):
    Yd, Zd = Y.conj().T, Z.conj().T
    return 0.25 * (ad(Y) @ ad(Zd) + ad(Z) @ ad(Yd) + ad(Yd) @ ad(Z) + ad(Zd) @ ad(Y))
def A(Y): return Bform(Y, Y)
def DA(Y, Z): return 2 * Bform(Y, Z)
def D2A(Z, W): return 2 * Bform(Z, W)
def blockdiag(mats):
    n = len(mats); m = mats[0].shape[0]; out = np.zeros((n * m, n * m), dtype=complex)
    for r, a in enumerate(mats): out[r*m:(r+1)*m, r*m:(r+1)*m] = a
    return out
def sheet_ptrace(S, n, m):
    # S acts on vec of (n m) x (n m) matrices; index ((r,p),(s,q)); partial trace over (r,s)
    S6 = S.reshape(n, m, n, m, n, m, n, m)       # out (r,p,s,q) ; in (r',p',s',q')
    return np.einsum('rpsqrPsQ->pqPQ', S6).reshape(m * m, m * m)

print('== Part A: exact algebra of the twisted cover')
M = 7
X1 = shift(M, 1.0)
for n in (2, 3):
    Xs = [shift(M, 1.0 + r / n) for r in range(n)]
    w = blockdiag(Xs); Xl = np.kron(np.eye(n), X1); Dl = w - Xl
    lhs = A(w); rhs = A(Xl) + DA(Xl, Dl) + 0.5 * D2A(Dl, Dl)
    check('A1 n=%d A(w)=A(I(x)X)+DA[Delta]+1/2 D2A[Delta,Delta]' % n, np.abs(lhs - rhs).max() < 1e-10,
          'max|diff|=%.1e' % np.abs(lhs - rhs).max())
    # n^2-copy normalisation at equal offsets
    I_lift = A(Xl); blocks_ok = True
    m = M
    for r in range(n):
        for s in range(n):
            idx = [((r*m + p) * n * m + s*m + q) for p in range(m) for q in range(m)]
            blocks_ok &= np.abs(I_lift[np.ix_(idx, idx)] - A(X1)).max() < 1e-12
    check('A2 n=%d equal offsets give n^2 copies of A(X)' % n, blocks_ok)
    # block-diagonality of A(w) in the sheet pairs (r,s)
    S6 = lhs.reshape(n, m, n, m, n, m, n, m)
    off = 0.0
    for r in range(n):
        for s in range(n):
            for r2 in range(n):
                for s2 in range(n):
                    if (r, s) != (r2, s2): off = max(off, np.abs(S6[r, :, s, :, r2, :, s2, :]).max())
    check('A3 n=%d A(w) preserves every block (r,s)' % n, off < 1e-12, 'max off-block=%.1e' % off)
    # partial traces
    pt1 = sheet_ptrace(DA(Xl, Dl), n, m)
    ref1 = n * sum(DA(X1, Xs[r] - X1) for r in range(n))
    check('A4 n=%d Tr_sh DA(I(x)X)[Delta] = n sum_r DA(X)[Delta_r]' % n, np.abs(pt1 - ref1).max() < 1e-10)
    Ds = [Xs[r] - X1 for r in range(n)]; Sig = sum(Ds)
    one = sum(0.5 * (L(d @ d.T + d.T @ d) + R(d @ d.T + d.T @ d)) for d in Ds)
    cross = L(Sig) @ R(Sig.T) + L(Sig.T) @ R(Sig)
    pt2 = sheet_ptrace(0.5 * D2A(Dl, Dl), n, m)
    ref2 = n * one - cross
    check('A5 n=%d Tr_sh 1/2 D2A[Delta,Delta] = n sum_r (one-sided) - cross(sum Delta)' % n,
          np.abs(pt2 - ref2).max() < 1e-10)
    ctrl('A5 n=%d cross-term sign' % n, np.abs(pt2 - (n * one + cross)).max() > 1e-3)
# control: a non-quadratic perturbation breaks A1
bad = A(w) + 1e-3 * np.eye(A(w).shape[0])
ctrl('A1 injected non-polynomial term', np.abs(bad - (A(Xl) + DA(Xl, Dl) + 0.5 * D2A(Dl, Dl))).max() > 1e-6)

# Faulhaber / Bernoulli lemma
nn, a, b = sp.symbols('n a b')
def S(k):  # sum_{r=0}^{n-1} r^k as polynomial in n
    r = sp.symbols('r'); return sp.expand(sp.summation(r**k, (r, 0, nn - 1)))
lemma_ok = True; vals = {}
for i in range(0, 5):
    for j in range(0, 5):
        if i == 0 and j == 0: continue
        f = n_expr = nn**(-i - j) * (S(i) if i else nn) * (S(j) if j else nn)
        d = sp.nsimplify(sp.diff(f, nn).subs(nn, 1))
        vals[(i, j)] = d
        if i >= 1 and j >= 1: lemma_ok &= (d == 0)
check('A6 d/dn [n^{-i-j} S_i S_j]_{n=1} = 0 for i,j>=1 (i,j<=4)', lemma_ok)
check('A7 d/dn [n^{1-j} S_j]_{n=1} = B_j(1): j=1..4 -> 1/2,1/6,0,-1/30',
      [vals[(0, j)] for j in range(1, 5)] == [sp.Rational(1, 2), sp.Rational(1, 6), 0, sp.Rational(-1, 30)],
      str([vals[(0, j)] for j in range(1, 5)]))
k = sp.symbols('k')
col = sp.simplify(sp.summation(-(k / nn) * (1 - k / nn) / 2, (k, 0, nn - 1)))
check('A8 sum_k -(k/2n)(1-k/n) = (1/n - n)/12', sp.simplify(col - (1 / nn - nn) / 12) == 0, str(sp.factor(col)))
lin = sp.diff(sp.summation(-(k / nn) / 2, (k, 0, nn - 1)), nn).subs(nn, 1)
quad = sp.diff(sp.summation((k / nn)**2 / 2, (k, 0, nn - 1)), nn).subs(nn, 1)
check('A9 split of d/dn at n=1: linear -1/4, quadratic +1/12, total -1/6',
      (lin, quad, lin + quad) == (sp.Rational(-1, 4), sp.Rational(1, 12), sp.Rational(-1, 6)), str((lin, quad)))

# ------------------------------------------------------------------ Part B: tree Hessian
print('== Part B: tree-level Hessian of rotation-covariant displacements')
th = 0.37; M = 40; K = 25   # compare entries away from the truncation edge (indices < K)
def shiftt(c, M=M): return shift(M, c, theta=th)
def eom(Y): return Y @ (Y @ Y.conj().T - Y.conj().T @ Y) - (Y @ Y.conj().T - Y.conj().T @ Y) @ Y   # [Y,[Y,Y^+]]
def deom(Y, Z, h=1e-6): return (eom(Y + h * Z) - eom(Y - h * Z)) / (2 * h)
X = shiftt(1.0); Nop = np.diag(np.arange(M, dtype=float))
u = 0.5 * np.linalg.inv(Nop + np.eye(M)) @ X
check('B1 u = d/dc X^{(c)} at c=1 equals 1/2 (N+1)^{-1} X', np.abs(u - (shiftt(1 + 1e-6) - shiftt(1 - 1e-6)) / 2e-6)[:K, :K].max() < 1e-6)
uXd = u @ X.T; com = u @ X.T - X.T @ u
E00 = np.zeros((K, K)); E00[0, 0] = 1
check('B2 u X^+ = theta I and [u,X^+] = theta |0><0| (away from the edge)',
      np.abs(uXd[:K, :K] - th * np.eye(K)).max() < 1e-12 and np.abs(com[:K, :K] - th * E00).max() < 1e-12)
for c in (1.0, 1.3, 0.6):
    Y = shiftt(c); E = eom(Y)[:K, :K]; ref = np.zeros((K, K)); ref[0, 1] = -2 * th * (c - 1) * np.sqrt(2 * th * c)
    check('B3 EOM of X^{(c)} = -2 theta (c-1) mu_0 |0><1|, c=%.1f' % c, np.abs(E - ref).max() < 1e-10)
H_u = deom(X, u)[:K, :K]; ref = np.zeros((K, K)); ref[0, 1] = -2 * th * np.sqrt(2 * th)
check('B4 H_S u = -2 theta mu_0 |0><1| (tip only, nonzero)', np.abs(H_u - ref).max() < 1e-6 and abs(H_u[0, 1]) > 0.1,
      'H_S u[0,1]=%.6f' % H_u[0, 1])
rng = np.random.default_rng(254)
Lam = np.zeros((M, M), dtype=complex); Lam[:8, :8] = rng.normal(size=(8, 8)) + 1j * rng.normal(size=(8, 8)); Lam = Lam + Lam.conj().T
modes = {'dilation X': X.astype(complex), 'rotation iX': 1j * X, 'gauge i[Lam,X]': 1j * (Lam @ X - X @ Lam),
         'translation I': np.eye(M, dtype=complex)}
for name, z in modes.items():
    v = np.abs(deom(X.astype(complex), z)[:K, :K]).max()
    check('B5 symmetry/zero mode %s: H_S = 0' % name, v < 1e-6, '%.1e' % v)
ctrl('B5 teeth: anti-Hermitian [Lam,X] (not a real gauge direction) is not a zero mode',
     np.abs(deom(X.astype(complex), Lam @ X - X @ Lam)[:K, :K]).max() > 1e-3)
ctrl('B5 teeth: generic finitely supported rotation-covariant displacement is not a zero mode',
     np.abs(deom(X, np.diag(rng.normal(size=M)) @ X * (np.arange(M) < 6)[:, None])[:K, :K]).max() > 1e-3)
# exact classification of real rotation-covariant tree zero modes (sympy, K0 sites)
K0 = 8; t_ = sp.symbols('theta', positive=True)
eps = sp.symbols('e0:%d' % (K0 + 1))
mu = [sp.sqrt(2 * t_ * (p + 1)) for p in range(K0 + 1)]
d = [2 * mu[p] * eps[p] - (2 * mu[p - 1] * eps[p - 1] if p > 0 else 0) for p in range(K0 + 1)]
eqs = [mu[p] * (d[p + 1] - d[p]) for p in range(K0)]
Mx = sp.Matrix([[sp.diff(e, v) for v in eps] for e in eqs])
ns = Mx.nullspace()
dil = sp.Matrix([mu[p] for p in range(K0 + 1)])
ok = len(ns) == 1 and sp.simplify(ns[0] / ns[0][0] - dil / dil[0]) == sp.zeros(K0 + 1, 1)
check('B6 real rotation-covariant tree zero modes (K0=%d sites, symbolic theta) = span(dilation)' % K0, ok, 'nullity=%d' % len(ns))
uvec = sp.Matrix([mu[p] / (2 * (p + 1)) for p in range(K0 + 1)])
ctrl('B6 teeth: offset generator u is not in the null space', any(sp.simplify(x) != 0 for x in (Mx * uvec)))
# imaginary rotation-covariant displacements are gauge directions i[Phi,X], Phi diagonal
eta = rng.normal(size=M - 1); dXi = np.zeros((M, M), dtype=complex)
for p_ in range(M - 1): dXi[p_, p_ + 1] = 1j * eta[p_] * X[p_, p_ + 1]
phi = np.concatenate([[0.0], -np.cumsum(eta)])          # phi_p - phi_{p+1} = eta_p
gauge = 1j * (np.diag(phi) @ X - X @ np.diag(phi))
check('B8 imaginary rotation-covariant displacement = i[Phi,X] with Phi diagonal, and H_S = 0',
      np.abs(gauge - dXi).max() < 1e-10 and np.abs(deom(X.astype(complex), dXi)[:K, :K]).max() < 1e-6)
# algebra replica generator: d/dn lambda_m^2 at n=1 with lambda_m^2 = ((n+1)(m+c))^{2/(n+1)}, c=1
nsym, msym = sp.symbols('n m', positive=True)
lam2 = ((nsym + 1) * (msym + 1))**(2 / (nsym + 1))
g = sp.simplify(sp.diff(lam2, nsym).subs(nsym, 1))
dd = [float((g.subs(msym, p) - (g.subs(msym, p - 1) if p > 0 else 0))) for p in range(6)]
second = [dd[p + 1] - dd[p] for p in range(5)]
check('B7 algebra-replica generator changes [X,X^+] nonuniformly at every site (not a tree zero mode)',
      all(abs(s) > 1e-3 for s in second), 'second differences ' + ' '.join('%.4f' % s for s in second))

# ------------------------------------------------------------------ Part C: heat traces on l-chains (2 theta = 1)
print('== Part C: heat traces of the single-twist block (2 theta = 1)')
def blockchain(muL, muR, l, M):
    p0 = max(0, -l); p1 = min(M - 1, M - 1 - l); p = np.arange(p0, p1 + 1); q = p + l
    def XXd(m, k): return np.where(k <= M - 2, m[np.minimum(k, M - 2)]**2, 0.0)
    def XdX(m, k): return np.where(k >= 1, m[np.maximum(k - 1, 0)]**2, 0.0)
    dg = 0.5 * (XXd(muL, p) + XdX(muL, p) + XXd(muR, q) + XdX(muR, q))
    e = -(muL[p[:-1]] * muR[q[:-1]])
    return dg, e
def linpart(mu, dL, dR, l, M):
    p0 = max(0, -l); p1 = min(M - 1, M - 1 - l); p = np.arange(p0, p1 + 1); q = p + l
    def a1(m, dm, k): return np.where(k <= M - 2, 2 * m[np.minimum(k, M - 2)] * dm[np.minimum(k, M - 2)], 0.0)
    def a2(m, dm, k): return np.where(k >= 1, 2 * m[np.maximum(k - 1, 0)] * dm[np.maximum(k - 1, 0)], 0.0)
    dg = 0.5 * (a1(mu, dL, p) + a2(mu, dL, p) + a1(mu, dR, q) + a2(mu, dR, q))
    e = -(dL[p[:-1]] * mu[q[:-1]] + mu[p[:-1]] * dR[q[:-1]])
    return dg, e
def diagel(dg, e, V):
    r = dg[:, None] * V**2
    if len(e): r[:-1] += 2 * e[:, None] * V[:-1] * V[1:]
    return r.sum(0)
def run(M, alist, ts, lcut, want_lin=True):
    p = np.arange(M - 1); mu0 = np.sqrt(p + 1.0); zero = np.zeros_like(mu0)
    out = {a: dict(D=np.zeros(len(ts)), D1=np.zeros(len(ts)), lin1=np.zeros(len(ts)), lin2=np.zeros(len(ts)))
           for a in alist}
    for l in range(-lcut, lcut + 1):
        d0, e0 = blockchain(mu0, mu0, l, M)
        if want_lin: w0, V = eigh_tridiagonal(d0, e0)
        else: w0 = eigh_tridiagonal(d0, e0, eigvals_only=True)
        E = np.exp(-np.outer(ts, w0)); base = E.sum(1)
        for a in alist:
            mua = np.sqrt(p + 1.0 + a); Da = mua - mu0
            da, ea = blockchain(mu0, mua, l, M)
            out[a]['D'] += np.exp(-np.outer(ts, eigh_tridiagonal(da, ea, eigvals_only=True))).sum(1) - base
            if want_lin:
                out[a]['D1'] += -ts * (E @ diagel(da - d0, ea - e0, V))
                dl, el = linpart(mu0, zero, Da, l, M); out[a]['lin1'] += -ts * (E @ diagel(dl, el, V))
                dl, el = linpart(mu0, Da, Da, l, M); out[a]['lin2'] += -ts * (E @ diagel(dl, el, V))
    return out
# C1 transported part, both-sided and one-sided linear response
ts = np.array([5., 20., 80., 320.])
r1 = run(1000, [0.25, 0.5, 0.75], ts, 200)
for a in (0.25, 0.5, 0.75):
    v2 = r1[a]['lin2']; v1 = r1[a]['lin1']
    print('C1 a=%.2f transported DA(X)[Delta_a] response t=5,20,80,320: %s ; one-sided: %s' %
          (a, ' '.join('%.4f' % x for x in v2), ' '.join('%.4f' % x for x in v1)))
    check('C1 a=%.2f transported response decreases by >3 per x4 in t' % a,
          all(abs(v2[i + 1]) * 3 < abs(v2[i]) for i in range(3)))
    check('C1 a=%.2f one-sided linear = half the both-sided (transpose symmetry)' % a,
          np.abs(v2 - 2 * v1).max() < 1e-3 * np.abs(v2).max() + 1e-6)
    check('C1 a=%.2f |transported response| at t=320 below 0.004' % a, abs(v2[-1]) < 0.004, '%.4f' % v2[-1])
# C2/C3/C4 first-order-in-T growth with M, exact convergence
ts2 = np.array([5., 20.])
res = {}
for Mv in (400, 800, 1600):
    res[Mv] = run(Mv, [0.25, 0.5], ts2, 150)
for a in (0.25, 0.5):
    D1 = [res[Mv][a]['D1'] for Mv in (400, 800, 1600)]
    Dx = [res[Mv][a]['D'] for Mv in (400, 800, 1600)]
    Q = [res[Mv][a]['D1'] - res[Mv][a]['lin1'] for Mv in (400, 800, 1600)]
    inc = [(D1[i + 1] - D1[i]) / np.log(2) for i in range(2)]
    pred = -a * a / 4
    print('C2 a=%.2f first-order-in-T D1 at M=400,800,1600 (t=5): %s ; slope per ln M: %s ; predicted -a^2/4=%.5f' %
          (a, ' '.join('%.4f' % x[0] for x in D1), ' '.join('%.5f' % s[0] for s in inc), pred))
    print('C2 a=%.2f                                       (t=20): %s ; slope per ln M: %s' %
          (a, ' '.join('%.4f' % x[1] for x in D1), ' '.join('%.5f' % s[1] for s in inc)))
    check('C2 a=%.2f D1 slope per ln M (last doubling) within 2.5%% of -a^2/4 at t=5 and within 6%% at t=20' % a,
          abs(inc[1][0] / pred - 1) < 0.025 and abs(inc[1][1] / pred - 1) < 0.06,
          ' '.join('%.4f' % (inc[1][j] / pred) for j in range(2)))
    check('C2 a=%.2f at t=20 the slope approaches -a^2/4 (last doubling closer than first)' % a,
          abs(inc[1][1] / pred - 1) < abs(inc[0][1] / pred - 1))
    qinc = [(Q[2][j] - Q[1][j]) / np.log(2) for j in range(2)]
    check('C3 a=%.2f the one-sided second-order (X-independent) part carries the growth' % a,
          all(abs(qinc[j] / pred - 1) < 0.06 for j in range(2)), ' '.join('%.4f' % (qinc[j] / pred) for j in range(2)))
    dx = [np.abs(Dx[i + 1] - Dx[i]).max() for i in range(2)]
    print('C4 a=%.2f exact D at M=400,800,1600 (t=5): %s ; (t=20): %s' %
          (a, ' '.join('%.4f' % x[0] for x in Dx), ' '.join('%.4f' % x[1] for x in Dx)))
    check('C4 a=%.2f exact difference converges in M (successive changes shrink, last < 0.002)' % a,
          dx[1] < dx[0] and dx[1] < 0.002, 'changes %.5f %.5f' % tuple(dx))
    ctrl('C4 a=%.2f teeth: first-order-in-T changes by more than 5x the exact change per doubling' % a,
         np.abs(D1[2] - D1[1]).max() > 5 * dx[1])
# C5 second derivative at a=0
ts3 = np.array([5., 20., 80.])
h = 0.01
r5 = run(800, [-h, 0.0, h], ts3, 200, want_lin=False)
d2 = (r5[h]['D'] - 2 * r5[0.0]['D'] + r5[-h]['D']) / h**2
d1 = (r5[h]['D'] - r5[-h]['D']) / (2 * h)
print('C5 second a-derivative of the exact difference at a=0, t=5,20,80: %s ; first derivative: %s' %
      (' '.join('%.3f' % x for x in d2), ' '.join('%.4f' % x for x in d1)))
check('C5 |d2 D/da2| grows monotonically with t (no saturation over t=5..80)', d2[0] > d2[1] > d2[2] and d2[2] < 3 * d2[0])
check('C5 first a-derivative at a=0 decays (|d1(80)| < |d1(5)|/10)', abs(d1[2]) < abs(d1[0]) / 10)
# C6 one-loop stationarity of the Heisenberg configuration: finitely supported displacements
p6 = np.arange(1000 - 1); mu6 = np.sqrt(p6 + 1.0)
v6 = np.zeros_like(mu6); v6[:6] = [0.3, -0.2, 0.5, 0.1, -0.4, 0.25]
k6 = np.zeros(3); ts6 = np.array([5., 20., 80.])
for l in range(-200, 201):
    d0, e0 = blockchain(mu6, mu6, l, 1000); w0, V = eigh_tridiagonal(d0, e0); E = np.exp(-np.outer(ts6, w0))
    dl, el = linpart(mu6, v6, v6, l, 1000); k6 += -ts6 * (E @ diagel(dl, el, V))
check('C6 finitely supported rotation-covariant displacement: first-order heat-trace response = 0 (t=5,20,80)',
      np.abs(k6).max() < 1e-10, ' '.join('%.1e' % x for x in k6))
# C7 generic (not rotation-covariant) finitely supported displacement, dense, K=36, 2theta=1
from scipy.linalg import eigh as _eigh
K7 = 36; X7 = shift(K7, 1.0).astype(complex)
v7 = np.zeros((K7, K7), complex); v7[:5, :5] = rng.normal(size=(5, 5)) + 1j * rng.normal(size=(5, 5))
vb = np.zeros((K7, K7), complex); vb[-5:, -5:] = v7[:5, :5]
def F7(Y, t): return np.exp(-t * _eigh(A(Y))[0]).sum()
for t in (1.0, 2.0):
    hh = 1e-5
    dv = (F7(X7 + hh * v7, t) - F7(X7 - hh * v7, t)) / (2 * hh)
    db = (F7(X7 + hh * vb, t) - F7(X7 - hh * vb, t)) / (2 * hh)
    check('C7 t=%.0f generic displacement supported at the origin: |response| < 1e-3' % t, abs(dv) < 1e-3, '%.2e' % dv)
    ctrl('C7 t=%.0f teeth: same displacement at the truncation edge has |response| > 0.1' % t, abs(db) > 0.1)
print('runtime %.0f s' % (time.time() - T0))
print('SUMMARY: %d PASS, %d FAIL, %d controls fired' % (NPASS, NFAIL, NCTRL))
if NFAIL == 0: print('ALL 254 CHECKS PASSED')
sys.exit(1 if NFAIL else 0)
