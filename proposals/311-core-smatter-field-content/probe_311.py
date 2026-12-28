"""Package 311 FEASIBILITY PROBE (not a result, not for integration).

Question (H1 of the 309 review): with the IKKT content (10 Hermitian matrices, ghosts,
one 16-component Weyl spinor, background Feynman gauge, one common shift varsigma on all
squared operators), does the one-loop second variation (self-energy) of a transverse
fluctuation u cancel where the bosonic content alone gives the 309-type planar term?

Euclidean conventions (eta = delta), D_a = ad_{X_a} (self-adjoint in the HS product):
  vector   H_V = P^2 (x) 1_10 + 2 ad_{F_ab},  P^2 = sum_a D_a^2,  F_ab = [X_a, X_b]
  ghost    P^2                                   (weight -1 on ln det)
  fermion  M^dag M = sum_ab sig_a^dag sig_b D_a D_b (16 comps, weight -1/4 on ln det)
  Gamma = 1/2 lndet(H_V+s) - lndet(P^2+s) - 1/4 lndet(M^dag M + s)
F^0 count: 5 - 1 - 4 = 0.

Checks:
 C1 operator H_V equals the brute-force Hessian of S_E + gauge fixing (sign control).
 C2 SO(10) chiral blocks: sig_a^dag sig_b + sig_b^dag sig_a = 2 delta_ab.
 C3 commuting background (appH item on one loop about commuting matrices): full content
    gives Gamma(t)-Gamma(0) = O(t^4) (second variation ~ 0); bosonic content alone does not
    (teeth: control must fire).
 C4 fuzzy-torus background (odd N clock/shift, Hermitian embedding X1..X4, rest 0):
    second variation along u = e_p in transverse direction 5; bosonic vs full; ratio vs N.
Run: python probe_311.py   (single factor N in {3,5,7,9}; two-factor N=3)
"""
import numpy as np, itertools, sys, time

rng = np.random.default_rng(311)

def gammas10():
    sx = np.array([[0, 1], [1, 0]], complex); sy = np.array([[0, -1j], [1j, 0]]); sz = np.diag([1, -1]).astype(complex)
    I2 = np.eye(2)
    def kron(*ms):
        out = np.array([[1]], complex)
        for m in ms: out = np.kron(out, m)
        return out
    G = []
    for k in range(5):
        pre = [sz] * k; post = [I2] * (4 - k)
        G.append(kron(*(pre + [sx] + post)))
        G.append(kron(*(pre + [sy] + post)))
    G11 = np.eye(32, dtype=complex)
    for g in G: G11 = G11 @ g
    G11 = G11 * (1j ** 5) if not np.allclose(G11 @ G11, np.eye(32)) else G11
    if not np.allclose(G11 @ G11, np.eye(32)): G11 = G11 * 1j
    w, V = np.linalg.eigh((G11 + G11.conj().T) / 2)
    Pp = V[:, w > 0]; Pm = V[:, w < 0]
    sig = [Pp.conj().T @ g @ Pm for g in G]  # maps minus-chirality -> plus-chirality, 16x16
    return G, sig

def ad(X):
    n = X.shape[0]; I = np.eye(n)
    return np.kron(X, I) - np.kron(I, X.T)  # row-major vec: vec(XY - YX)

def ops(Xs):
    D = [ad(X) for X in Xs]
    n2 = D[0].shape[0]; d = len(Xs)
    P2 = sum(Da @ Da for Da in D)
    HV = np.kron(np.eye(d), P2).astype(complex)
    for a in range(d):
        for b in range(d):
            if a == b: continue
            Fab = Xs[a] @ Xs[b] - Xs[b] @ Xs[a]
            HV[a*n2:(a+1)*n2, b*n2:(b+1)*n2] += 2 * ad(Fab)
    return D, P2, HV

def lndet_h(H, s):
    w = np.linalg.eigvalsh((H + H.conj().T) / 2 + s * np.eye(H.shape[0]))
    return np.sum(np.log(np.abs(w))), w.min()  # log|.|: torus H_V has negative modes (non-solution background)

def gamma(Xs, s, sig, content):
    D, P2, HV = ops(Xs)
    gV, mV = lndet_h(HV, s); gG, _ = lndet_h(P2, s)
    out = 0.5 * gV - gG
    if content == 'full':
        M = sum(np.kron(sig[a], D[a]) for a in range(len(Xs)))
        gF, _ = lndet_h(M.conj().T @ M, s)
        out += -0.25 * gF
    return out, mV

def second_variation(X0, u_dir, U, s, sig, content, h=2e-3):
    def G(t):
        Xs = [x.copy() for x in X0]; Xs[u_dir] = Xs[u_dir] + t * U
        return gamma(Xs, s, sig, content)[0]
    g0 = G(0.0); gp = G(h); gm = G(-h); gp2 = G(2*h); gm2 = G(-2*h)
    d2h = (gp - 2*g0 + gm) / h**2; d2h2 = (gp2 - 2*g0 + gm2) / (2*h)**2
    return (4*d2h - d2h2) / 3, g0

def herm_rand(n):
    A = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); return (A + A.conj().T) / 2

def check_C1():
    n = 3; d = 10
    Xs = [herm_rand(n) for _ in range(4)] + [np.zeros((n, n))] * 6
    def SE(Y):
        s = 0
        for a in range(d):
            for b in range(d):
                C = Y[a] @ Y[b] - Y[b] @ Y[a]; s += -0.25 * np.trace(C @ C).real
        return s
    def Sgf(E):
        g = sum(Xs[a] @ E[a] - E[a] @ Xs[a] for a in range(d)); return -0.5 * np.trace(g @ g).real
    # random Hermitian fluctuation, compare quadratic forms
    E = [herm_rand(n) for _ in range(d)]
    t = 1e-3
    q_num = (SE([Xs[a] + t*E[a] for a in range(d)]) - 2*SE(Xs) + SE([Xs[a] - t*E[a] for a in range(d)])) / (2*t*t) + Sgf(E)
    _, _, HV = ops(Xs)
    v = np.concatenate([e.reshape(-1) for e in E])
    q_op = 0.5 * np.vdot(v, HV @ v).real
    return q_num, q_op

def clock_shift(N):
    w = np.exp(2j*np.pi/N)
    C = np.diag(w ** np.arange(N)); S = np.roll(np.eye(N), 1, axis=0)
    return C, S

def torus_bg(N, r=1.0, factors=1):
    C, S = clock_shift(N)
    herm = lambda U: ((U + U.conj().T)/2, (U - U.conj().T)/(2j))
    if factors == 1:
        X = list(herm(C)) + list(herm(S))
    else:
        I = np.eye(N)
        X = [np.kron(m, I) for m in list(herm(C)) + list(herm(S))] + [np.kron(I, m) for m in list(herm(C)) + list(herm(S))]
    X = [r * x for x in X]
    n = X[0].shape[0]
    return X + [np.zeros((n, n))] * (10 - len(X))

def weyl_e(N, p, factors=1):
    C, S = clock_shift(N)
    w = np.exp(2j*np.pi/N)
    def e1(p1, p2):
        # symmetrically ordered C^p1 S^p2 (odd N: 1/2 = (N+1)/2 mod N)
        half = (N + 1) // 2
        return (w ** (-(p1*p2*half) % N)) * np.linalg.matrix_power(C, p1 % N) @ np.linalg.matrix_power(S, p2 % N)
    if factors == 1: E = e1(*p)
    else: E = np.kron(e1(p[0], p[1]), e1(p[2], p[3]))
    U = (E + E.conj().T) / 2
    return U / np.sqrt(np.trace(U @ U).real)

if __name__ == '__main__':
    t0 = time.time()
    G, sig = gammas10()
    ok2 = all(np.allclose(sig[a].conj().T @ sig[b] + sig[b].conj().T @ sig[a], 2*(a == b)*np.eye(16)) for a in range(10) for b in range(10))
    print(f"C2 SO(10) chiral blocks Clifford: {'PASS' if ok2 else 'FAIL'}")
    qn, qo = check_C1(); print(f"C1 Hessian vs operator: brute={qn:.10f} op={qo:.10f} {'PASS' if abs(qn-qo) < 1e-5*max(1,abs(qn)) else 'FAIL'}")
    # C3 commuting background
    n = 4; s = 0.5
    X0 = [np.diag(rng.normal(size=n)).astype(complex) for _ in range(4)] + [np.zeros((n, n), complex)] * 6
    U = herm_rand(n); U /= np.linalg.norm(U)
    for content in ('bos', 'full'):
        d2, _ = second_variation(X0, 5, U, s, sig, content)
        print(f"C3 commuting bg, N={n}, s={s}, content={content}: second variation = {d2:+.3e}")
    # C4 torus
    print("C4 fuzzy torus (odd N, Hermitian clock/shift embedding), u = e_p along direction 5, s common")
    for factors, Ns in ((1, (3, 5, 7, 9)), (2, (3,))):
        for N in Ns:
            Xb = torus_bg(N, 1.0, factors)
            ps = [(1, 0), (1, 1), ((N-1)//2, 0)] if factors == 1 else [(1, 0, 0, 0), (1, 1, 1, 0)]
            for p in ps:
                U = weyl_e(N, p, factors)
                for s in (1e-2, 1.0):
                    mV = gamma(Xb, s, sig, 'bos')[1]
                    rb, _ = second_variation(Xb, 5, U, s, sig, 'bos')
                    rf, _ = second_variation(Xb, 5, U, s, sig, 'full')
                    print(f"  factors={factors} N={N} p={p} s={s}: bos={rb:+.5e} full={rf:+.5e} ratio full/bos={rf/rb:+.3e} min eig(H_V+s)={mV:+.3f}  [{time.time()-t0:.0f}s]")
                    sys.stdout.flush()
