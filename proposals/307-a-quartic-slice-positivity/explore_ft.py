"""Exploratory: fuzzy-torus first-order null-vector test (four-leg vertex of ||[u,v]||^2).
Usage: python explore_ft.py N mu2 [rho_even 0/1]
"""
import sys, numpy as np

def setup(N):
    w = np.exp(2j*np.pi/N); h = (N+1)//2
    U = np.diag(w**np.arange(N)); V = np.roll(np.eye(N), 1, axis=0)  # V|j>=|j+1>
    assert np.allclose(U@V, w*V@U)
    ks = np.arange(N)
    T = np.empty((N, N, N, N), complex)
    Up = [np.linalg.matrix_power(U, a) for a in range(N)]
    Vp = [np.linalg.matrix_power(V, b) for b in range(N)]
    for a in range(N):
        for b in range(N):
            T[a, b] = w**((-h*a*b) % N) * Up[a] @ Vp[b]
    return w, U, V, T

def W(phi, T, N, w):
    """symbol phi[x1,x2] on Z_N^2 -> matrix sum_k phihat_k T_k"""
    ph = np.fft.fft2(phi)/N**2  # phihat_k = 1/N^2 sum_x phi(x) w^{-k.x}
    return np.einsum('ab,abij->ij', ph, T)

def main():
    N = int(sys.argv[1]); mphys = float(sys.argv[2]); rev = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    mode = sys.argv[4] if len(sys.argv) > 4 else 'near'
    asp = np.sqrt(2*np.pi/N); mu2 = (mphys*asp)**2
    w, U, V, T = setup(N)
    # checks: real symbol -> Hermitian; rotation = parity conj; sigma2 = transpose
    rng = np.random.default_rng(1)
    phi = rng.normal(size=(N, N)); M = W(phi, T, N, w)
    print('herm', np.abs(M-M.conj().T).max())
    P = np.zeros((N, N)); P[(-np.arange(N)) % N, np.arange(N)] = 1
    Rphi = phi[(-np.arange(N)) % N][:, (-np.arange(N)) % N]
    print('R inner', np.abs(P@M@P.T - W(Rphi, T, N, w)).max())
    s2 = phi[:, (-np.arange(N)) % N]
    print('sigma2=transpose', np.abs(M.T - W(s2, T, N, w)).max())
    s1 = phi[(-np.arange(N)) % N, :]
    print('sigma1=P transpose P', np.abs((P@M@P.T).T - W(s1, T, N, w)).max())
    # Gaussian: lattice Laplacian on symbol lattice, x1-seam bond cut; coordinates c in -(N-1)/2..(N-1)/2
    n = N; c = np.arange(N); c = np.where(c > (N-1)//2, c-N, c)
    idx = lambda i, j: i*N+j
    K = np.zeros((N*N, N*N))
    for i in range(N):
        for j in range(N):
            a = idx(i, j); K[a, a] += mu2
            # bond in x2 (periodic)
            b = idx(i, (j+1) % N); K[a, a] += 1; K[b, b] += 1; K[a, b] -= 1; K[b, a] -= 1
            # bond in x1 unless seam
            if not (c[i] == (N-1)//2):
                b = idx((i+1) % N, j); K[a, a] += 1; K[b, b] += 1; K[a, b] -= 1; K[b, a] -= 1
    plus = [idx(i, j) for i in range(N) for j in range(N) if c[i] >= 1]
    sig1 = lambda v: v.reshape(N, N)[(-np.arange(N)) % N, :].reshape(-1)
    KPP = K[np.ix_(plus, plus)]
    def dirichlet(src):
        g = np.zeros(N*N); g[plus] = np.linalg.solve(KPP, src[plus]); return g
    C = np.linalg.inv(K)
    # sources near edge
    X1 = {'near': (0.5, 1.0, 1.5), 'far': (2.0, 2.5, 3.0)}[mode.replace('ray','') or 'near']
    X2 = (0.0,) if 'ray' in mode else ((0.0, 0.5, 1.0) if rev else (-1.0, -0.5, 0.0, 0.5, 1.0))
    pts = sorted(set((max(1, int(round(x1/asp))), int(round(x2/asp))) for x1 in X1 for x2 in X2))
    print("lattice a", asp, 'pts', pts)
    srcs = []
    for (x1, x2) in pts:
        s = np.zeros((N, N)); s[x1 % N, x2 % N] += 1
        if rev:
            s[x1 % N, (-x2) % N] += 1
        srcs.append(s.reshape(-1))
    G = [dirichlet(s) for s in srcs]
    # OS-null check: <u_D(sigma f) u(z)> = (sigma G)(z) must vanish for z in plus and edge
    edge_plus = [idx(i, j) for i in range(N) for j in range(N) if c[i] >= 0]
    print('null check', max(np.abs(sig1(g)[edge_plus]).max() for g in G))
    # Dirichlet = C restricted? check G = C f - harmonic: verify K G = f on plus
    print('dirichlet eq', max(np.abs((K@g)[plus]-s[plus]).max() for g, s in zip(G, srcs)))
    Gm = np.array([W(g.reshape(N, N), T, N, w) for g in G])
    sGm = np.array([W(sig1(g).reshape(N, N), T, N, w) for g in G])
    L = len(G)
    com = lambda A, B: A@B - B@A
    ip = lambda A, B: np.vdot(A, B)
    # Q(u1,u2;v1,v2) with u1=sG_i,u2=G_k,v1=sH_j,v2=H_l (H=G same family)
    A = np.array([[com(sGm[i], sGm[j]) for j in range(L)] for i in range(L)]).reshape(L, L, -1)   # [u1,v1]
    B = np.array([[com(Gm[k], Gm[l]) for l in range(L)] for k in range(L)]).reshape(L, L, -1)     # [u2,v2]
    C1 = np.array([[com(sGm[i], Gm[l]) for l in range(L)] for i in range(L)]).reshape(L, L, -1)   # [u1,v2]
    D1 = np.array([[com(Gm[k], sGm[j]) for j in range(L)] for k in range(L)]).reshape(L, L, -1)   # [u2,v1]
    t1 = np.einsum('ijx,klx->ijkl', A.conj(), B)
    t3 = np.einsum('ilx,kjx->ijkl', C1.conj(), D1)
    Q = t1 + np.conj(t1) + t3 + np.conj(t3)  # <a,b>+<b,a> = 2 Re
    G1 = -0.5*Q.reshape(L*L, L*L)
    print('herm G1', np.abs(G1-G1.conj().T).max(), 'imag', np.abs(Q.imag).max())
    G1 = 0.5*(G1+G1.conj().T)
    ev = np.linalg.eigvalsh(G1)
    Lq=L
    Psw=np.zeros((L*L,L*L))
    for i in range(L):
        for j in range(L): Psw[i*L+j, j*L+i]=1
    S=(np.eye(L*L)+Psw)/2; Aa=(np.eye(L*L)-Psw)/2
    def restr(Pm):
        w_,v_=np.linalg.eigh(Pm); B_=v_[:,w_>0.5]; e_=np.linalg.eigvalsh(B_.T@G1@B_); return e_[0],e_[-1],(e_< -1e-12*abs(e_).max()).sum(),len(e_)
    print('sym block', restr(S)); print('antisym block', restr(Aa))
    print('trace G1', np.trace(G1))
    print('N', N, 'mu2', mu2, 'rev', rev, 'eig min/max', ev[0], ev[-1], 'n_neg', (ev < -1e-12*abs(ev).max()).sum(), 'of', len(ev))
    # control: site-local vertex sum u^2 v^2 -> 4-leg = 4 sum_x sG G sH H
    Gs = np.array(G); sGs = np.array([sig1(g) for g in G])
    loc = 4*np.einsum('ix,kx,jx,lx->ijkl', sGs, Gs, sGs, Gs).reshape(L*L, L*L)
    print('local control max', np.abs(loc).max())

main()
