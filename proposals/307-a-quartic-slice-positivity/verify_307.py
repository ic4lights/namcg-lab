"""Verification pack for proposal 307 (rotation positivity beyond the Gaussian order).

Sections
  A  fuzzy torus: Weyl map, R = parity conjugation (inner), sigma2 = transpose, sigma1 = P o transpose o P;
     commutator square invariant under R, sigma1, sigma2 in 2D (teeth: a non-symmetry changes it)
  B  symmetrization lemma on a finite toy measure (exact); teeth: fails for non-rho-invariant functionals
  C  4D parity split of the commutator square for plane waves (sympy): odd part = (1/2) sin A sin B
  D  tadpole: (D1) Fourier identity for the nonplanar kernel (2D numeric); (D2) m=0 cross kernel PSD on
     random 4D half-space points; (D3) m>0 explicit negative certificate (mpmath, Hankel on the x1 axis);
     (D4) per-mode log-concavity 2x2 certificate e^{-k sqrt(r^2+m^2)}
  E  four-leg first-order Gram on OS-null product vectors (fuzzy torus, seam-cut lattice Gaussian):
     indefinite; controls: site-local vertex -> 0; positive-type cross vertex -> PSD; antiferro -> NSD
  F  strict slice (ray) class: Gaussian rotation Gram positive definite (no null directions)
Usage: python verify_307.py [--offdef]
"""
import sys, itertools
import numpy as np

OFF = '--offdef' in sys.argv
PASS = []
def check(name, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + name + ('  ' + info if info else ''))
    PASS.append(bool(ok))

# ---------------- fuzzy torus ----------------
def ft_setup(N):
    w = np.exp(2j*np.pi/N); h = (N+1)//2
    U = np.diag(w**np.arange(N)); V = np.roll(np.eye(N), 1, axis=0)
    Up = [np.linalg.matrix_power(U, a) for a in range(N)]
    Vp = [np.linalg.matrix_power(V, b) for b in range(N)]
    T = np.empty((N, N, N, N), complex)
    for a in range(N):
        for b in range(N):
            T[a, b] = w**((-h*a*b) % N) * Up[a] @ Vp[b]
    return U, V, T

def Wmap(phi, T, N):
    return np.einsum('ab,abij->ij', np.fft.fft2(phi)/N**2, T)

def neg(N): return (-np.arange(N)) % N

def secA(N):
    U, V, T = ft_setup(N)
    check(f'A0 UV=wVU (N={N})', np.allclose(U@V, np.exp(2j*np.pi/N)*V@U))
    rng = np.random.default_rng(7)
    u = rng.normal(size=(N, N)); v = rng.normal(size=(N, N))
    Mu, Mv = Wmap(u, T, N), Wmap(v, T, N)
    check('A1 real symbol -> Hermitian', np.abs(Mu-Mu.conj().T).max() < 1e-12)
    P = np.zeros((N, N)); P[neg(N), np.arange(N)] = 1
    Ru = u[neg(N)][:, neg(N)]; s2u = u[:, neg(N)]; s1u = u[neg(N), :]
    check('A2 R (x->-x) = parity conjugation (inner)', np.abs(P@Mu@P.T - Wmap(Ru, T, N)).max() < 1e-12)
    check('A3 sigma2 (x2->-x2) = transpose', np.abs(Mu.T - Wmap(s2u, T, N)).max() < 1e-12)
    check('A4 sigma1 (x1->-x1) = P transpose P', np.abs((P@Mu@P.T).T - Wmap(s1u, T, N)).max() < 1e-12)
    cs = lambda A, B: np.linalg.norm(A@B-B@A)**2
    base = cs(Mu, Mv)
    for nm, f in (('R', lambda x: x[neg(N)][:, neg(N)]), ('sigma1', lambda x: x[neg(N), :]), ('sigma2', lambda x: x[:, neg(N)])):
        check(f'A5 ||[u,v]||^2 invariant under {nm} (2D)', abs(cs(Wmap(f(u), T, N), Wmap(f(v), T, N)) - base) < 1e-9*base)
    # teeth: the dilation x1 -> 2 x1 (mod N) is a lattice bijection but not symplectic (SL(2,Z) maps are automorphisms)
    sh = lambda x: x[(2*np.arange(N)) % N, :]
    d = abs(cs(Wmap(sh(u), T, N), Wmap(sh(v), T, N)) - base)/base
    check('A6 teeth: non-symplectic dilation changes the commutator square', d > 1e-3, f'rel change {d:.3e}')
    shr = lambda x: np.array([[x[(i+j) % N, j] for j in range(N)] for i in range(N)])
    d2 = abs(cs(Wmap(shr(u), T, N), Wmap(shr(v), T, N)) - base)/base
    check('A7 symplectic shear (SL(2,Z)) preserves it, as an automorphism must', d2 < 1e-12, f'{d2:.1e}')
    return T

# ---------------- B: symmetrization lemma ----------------
def secB():
    # configuration space: phi on 4 points of the (x1,x2) plane: (+,+),(+,-),(-,+),(-,-) (x1 sign, x2 sign), values in {0,1,2}
    vals = [0, 1, 2]
    confs = list(itertools.product(vals, repeat=4))
    idx = {c: i for i, c in enumerate(confs)}
    # point order: 0=(+,+),1=(+,-),2=(-,+),3=(-,-); R: (s1,s2)->(-s1,-s2): 0<->3,1<->2; sigma1: 0<->2,1<->3; rho: 0<->1,2<->3
    perm = {'R': [3, 2, 1, 0], 's1': [2, 3, 0, 1], 'rho': [1, 0, 3, 2]}
    act = lambda p, c: tuple(c[p[k]] for k in range(4))
    rng = np.random.default_rng(3)
    w = rng.random(len(confs))
    w = 0.5*(w + np.array([w[idx[act(perm['R'], c)]] for c in confs]))  # R-invariant, not sigma1-invariant
    nonsym = np.abs(w - np.array([w[idx[act(perm['s1'], c)]] for c in confs])).max()
    check('B0 toy measure R-invariant but not sigma1-invariant', nonsym > 1e-3, f'{nonsym:.3f}')
    ws = 0.5*(w + np.array([w[idx[act(perm['s1'], c)]] for c in confs]))
    def rand_F(rho_inv):
        F = rng.normal(size=len(confs)) + 1j*rng.normal(size=len(confs))
        # functionals of the x1>0 points only (0,1): F(c) = f(c0,c1)
        tab = rng.normal(size=(3, 3)) + 1j*rng.normal(size=(3, 3))
        if rho_inv: tab = tab + tab.T
        return np.array([tab[c[0], c[1]] for c in confs])
    def pull(p, F): return np.array([F[idx[act(perm[p], c)]] for c in confs])
    for rho_inv in (True, False):
        Fs = [rand_F(rho_inv) for _ in range(4)]
        GR = np.array([[np.sum(w*np.conj(pull('R', Fi))*Fj) for Fj in Fs] for Fi in Fs])
        GS = np.array([[np.sum(ws*np.conj(pull('s1', Fi))*Fj) for Fj in Fs] for Fi in Fs])
        d = np.abs(GR-GS).max()
        if rho_inv:
            check('B1 lemma: rotation Gram (mu) = sigma1 Gram (mu_s) for rho-invariant F', d < 1e-12, f'{d:.1e}')
        else:
            check('B2 teeth: differs for non-rho-invariant F', d > 1e-3, f'{d:.3f}')

# ---------------- C: 4D parity split ----------------
def secC():
    import sympy as sp
    A, B = sp.symbols('A B', real=True)
    lhs = sp.sin((A+B)/2)**2
    even = (sp.sin((A+B)/2)**2 + sp.sin((B-A)/2)**2)/2
    odd = (sp.sin((A+B)/2)**2 - sp.sin((B-A)/2)**2)/2
    check('C1 odd part of sin^2((A+B)/2) under A->-A equals (1/2) sin A sin B',
          sp.simplify(sp.expand_trig(odd - sp.sin(A)*sp.sin(B)/2)) == 0)
    check('C2 even part is (1/2)(1 - cos A cos B)', sp.simplify(sp.expand_trig(even - (1 - sp.cos(A)*sp.cos(B))/2)) == 0)

# ---------------- D: tadpole kernel ----------------
def secD():
    from scipy.special import k0
    # D1: 2D Moyal, theta: <v * u * v> multiplier C(Theta p); kernel F^{-1}[C(Theta p)](y) = Ctilde(Theta^{-1} y)/(2pi)^2/theta^2
    th, m = (1.3, 0.8) if not OFF else (0.6, 1.7)
    Ct = lambda k2: 1.0/(th**2*k2 + m**2)                   # momentum-space covariance, Q(k)=theta^2|k|^2
    Cpos = lambda r: k0(m*r/abs(th))/(2*np.pi*th**2)       # position-space covariance (2D)
    # radial 2D Fourier: kernel(y) = (1/2pi) int_0^inf C(|Theta p|) J0(p|y|) p dp, |Theta p| = |th| p
    from scipy.integrate import quad
    from scipy.special import j0
    errs = []
    for y in (0.7, 1.5, 2.6):
        val = quad(lambda p: Cpos(abs(th)*p)*j0(p*y)*p, 0, np.inf, limit=400)[0]/(2*np.pi)
        pred = Ct((y/th)**2)/((2*np.pi)**2*th**2)   # Ctilde(Theta^{-1}y)/((2pi)^2 |det Theta|)
        errs.append(abs(val-pred)/pred)
    check('D1 nonplanar kernel = Ctilde(Theta^{-1}y)/theta^2 (2D, normalised)', max(errs) < 2e-3, f'max rel err {max(errs):.1e}')
    # D2: m=0 cross kernel 1/|sigma y - z|^2 PSD on random 4D half-space points
    rng = np.random.default_rng(11 if not OFF else 23)
    for trial in range(3):
        Y = rng.random((40, 4))*np.array([2.0, 3, 3, 3]) + np.array([0.05, -1.5, -1.5, -1.5])
        Ys = Y*np.array([-1, 1, 1, 1])
        D2 = ((Ys[:, None, :]-Y[None, :, :])**2).sum(-1)
        ev = np.linalg.eigvalsh(1.0/D2)
        check(f'D2 m=0 cross kernel PSD (trial {trial})', ev[0] > -1e-10*ev[-1], f'min/max {ev[0]/ev[-1]:.2e}')
    # D3: m>0 negative certificate on the x1 axis (Hankel h(s+t) = 1/((s+t)^2+m^2))
    import mpmath as mp
    mp.mp.dps = 40
    for mm in ((1.0, 0.5) if not OFF else (2.0, 0.3)):
        s = np.linspace(0.02, 3.0, 24)*mm
        H = 1.0/((s[:, None]+s[None, :])**2 + mm**2)
        ev, vec = np.linalg.eigh(H)
        c = vec[:, 0]
        q = mp.fsum(mp.mpf(c[i])*mp.mpf(c[j])/((mp.mpf(s[i])+mp.mpf(s[j]))**2 + mp.mpf(mm)**2) for i in range(len(s)) for j in range(len(s)))
        check(f'D3 m={mm}: Hankel cross kernel has a negative direction (mp-certified)', q < 0, f'q={mp.nstr(q, 5)}')
        H0 = 1.0/((s[:, None]+s[None, :])**2)
        e0 = np.linalg.eigvalsh(H0)
        check(f'D3t teeth: same nodes at m=0 give no negative direction beyond roundoff', e0[0] > -1e-12*e0[-1], f'{e0[0]/e0[-1]:.1e}')
    # D4: per transverse mode, h(r)=exp(-k sqrt(r^2+m^2)): 2x2 Hankel det h(2s)h(2t)-h(s+t)^2 <0 for m>0, =... >=0 for m=0
    k, mm = (1.0, 0.7) if not OFF else (2.5, 1.2)
    h = lambda r, m_: np.exp(-k*np.sqrt(r**2+m_**2))
    for (s_, t_) in ((0.1, 0.6), (0.3, 1.2)):
        dm = h(2*s_, mm)*h(2*t_, mm) - h(s_+t_, mm)**2
        d0 = h(2*s_, 0)*h(2*t_, 0) - h(s_+t_, 0)**2
        check(f'D4 log-concave mode (s,t)=({s_},{t_}): det<0 at m>0, det=0 at m=0', dm < 0 and abs(d0) < 1e-14, f'{dm:.3e}, {d0:.1e}')

# ---------------- E: four-leg null-vector test ----------------
def build_gauss(N, mu2):
    c = np.arange(N); c = np.where(c > (N-1)//2, c-N, c)
    idx = lambda i, j: i*N+j
    K = np.zeros((N*N, N*N))
    for i in range(N):
        for j in range(N):
            a = idx(i, j); K[a, a] += mu2
            b = idx(i, (j+1) % N); K[a, a] += 1; K[b, b] += 1; K[a, b] -= 1; K[b, a] -= 1
            if c[i] != (N-1)//2:
                b = idx((i+1) % N, j); K[a, a] += 1; K[b, b] += 1; K[a, b] -= 1; K[b, a] -= 1
    return K, c

def secE(N, mphys, mode, T=None):
    if T is None: _, _, T = ft_setup(N)
    asp = np.sqrt(2*np.pi/N); mu2 = (mphys*asp)**2
    K, c = build_gauss(N, mu2)
    idx = lambda i, j: i*N+j
    plus = [idx(i, j) for i in range(N) for j in range(N) if c[i] >= 1]
    ep = [idx(i, j) for i in range(N) for j in range(N) if c[i] >= 0]
    sig1 = lambda v: v.reshape(N, N)[neg(N), :].reshape(-1)
    KPP = K[np.ix_(plus, plus)]
    X1 = {'near': (0.5, 1.0, 1.5), 'far': (2.0, 2.5, 3.0)}[mode.split('-')[0]]
    if mode.endswith('ray'): X2 = (0.0,)
    elif mode.endswith('even'): X2 = (0.0, 0.5, 1.0)
    else: X2 = (-1.0, -0.5, 0.0, 0.5, 1.0)
    pts = sorted(set((max(1, int(round(x1/asp))), int(round(x2/asp))) for x1 in X1 for x2 in X2))
    G = []
    for (x1, x2) in pts:
        s = np.zeros((N, N)); s[x1 % N, x2 % N] += 1
        if mode.endswith('even') or mode.endswith('ray'):
            if x2 != 0: s[x1 % N, (-x2) % N] += 1
        s = s.reshape(-1); g = np.zeros(N*N); g[plus] = np.linalg.solve(KPP, s[plus]); G.append(g)
    nul = max(np.abs(sig1(g)[ep]).max() for g in G)
    Gm = np.array([Wmap(g.reshape(N, N), T, N) for g in G])
    sGm = np.array([Wmap(sig1(g).reshape(N, N), T, N) for g in G])
    L = len(G)
    com = lambda A, B: A@B - B@A
    A_ = np.array([[com(sGm[i], sGm[j]) for j in range(L)] for i in range(L)]).reshape(L, L, -1)
    B_ = np.array([[com(Gm[k], Gm[l]) for l in range(L)] for k in range(L)]).reshape(L, L, -1)
    C_ = np.array([[com(sGm[i], Gm[l]) for l in range(L)] for i in range(L)]).reshape(L, L, -1)
    D_ = np.array([[com(Gm[k], sGm[j]) for j in range(L)] for k in range(L)]).reshape(L, L, -1)
    t1 = np.einsum('ijx,klx->ijkl', A_.conj(), B_)
    t3 = np.einsum('ilx,kjx->ijkl', C_.conj(), D_)
    Q = (t1 + t1.conj() + t3 + t3.conj()).reshape(L*L, L*L)
    G1 = -0.5*Q
    herm = np.abs(G1 - G1.conj().T).max()
    G1 = 0.5*(G1 + G1.conj().T)
    ev = np.linalg.eigvalsh(G1)
    # controls with the same legs: site-local vertex u^2 v^2 (4-leg = 4 sum_x u1 u2 v1 v2)
    Gs = np.array(G); sGs = np.array([sig1(g) for g in G])
    loc = np.abs(4*np.einsum('ix,kx,jx,lx->ijkl', sGs, Gs, sGs, Gs)).max()
    # positive-type cross control: V_c = -(l + sigma1 l)^2, l(u,v) = sum_{x in plus} a(x) u(x) v(x)
    rng = np.random.default_rng(5)
    a = np.zeros(N*N); a[plus] = rng.random(len(plus))
    lfun = lambda U_, V_: np.sum(a*U_*V_)
    lsig = lambda U_, V_: np.sum(a*sig1(U_)*sig1(V_))
    def Qc(sign):
        M = np.zeros((L, L, L, L))
        for i, j, k, l in itertools.product(range(L), repeat=4):
            u1, u2, v1, v2 = sGs[i], Gs[k], sGs[j], Gs[l]
            L11 = lfun(u1, v1)+lsig(u1, v1); L22 = lfun(u2, v2)+lsig(u2, v2)
            L12 = lfun(u1, v2)+lsig(u1, v2); L21 = lfun(u2, v1)+lsig(u2, v1)
            M[i, j, k, l] = sign*2*(L11*L22 + L12*L21)   # 4-leg of sign*(l+sl)^2
        return -0.5*M.reshape(L*L, L*L)
    Lsmall = L <= 9
    info = f'N={N} m={mphys} mode={mode} L={L}: min/max {ev[0]:.3e}/{ev[-1]:.3e}, neg {int((ev < -1e-10*abs(ev).max()).sum())}/{len(ev)}'
    check(f'E0 OS-null legs (sigma1 G vanishes on edge+plus)', nul == 0.0)
    check(f'E1 first-order Gram Hermitian', herm < 1e-15)
    check(f'E2 four-leg first-order Gram on OS-null products is indefinite [{mode}]', ev[0] < -1e-6*ev[-1] and ev[-1] > 0, info)
    check('E3 control: site-local vertex gives exactly 0 on null products', loc == 0.0)
    if Lsmall:
        ep_ = np.linalg.eigvalsh(Qc(-1.0)); en_ = np.linalg.eigvalsh(Qc(+1.0))
        check('E4 control: positive-type cross vertex -(l+sigma l)^2 gives PSD', ep_[0] > -1e-12*abs(ep_).max() and ep_[-1] > 0)
        check('E5 control: antiferro cross vertex +(l+sigma l)^2 gives NSD', en_[-1] < 1e-12*abs(en_).max() and en_[0] < 0)
    return ev

# ---------------- F: strict slice class ----------------
def secF(N, mphys):
    asp = np.sqrt(2*np.pi/N); mu2 = (mphys*asp)**2
    K, c = build_gauss(N, mu2)
    C = np.linalg.inv(K)
    idx = lambda i, j: i*N+j
    ray = [idx(i, 0) for i in range(N) if 1 <= c[i] <= 6]
    rray = [idx((-i) % N, 0) for i in range(N) if 1 <= c[i] <= 6]
    G = C[np.ix_(rray, ray)]
    G = 0.5*(G+G.T)
    ev = np.linalg.eigvalsh(G)
    check(f'F1 ray (slice) Gaussian rotation Gram positive definite (N={N})', ev[0] > 0, f'min {ev[0]:.3e} max {ev[-1]:.3e}')

if __name__ == '__main__':
    NA = 15 if not OFF else 13
    secA(NA)
    secB()
    secC()
    secD()
    if not OFF:
        runs = [(21, 1.0, 'near-even'), (31, 1.0, 'near-even'), (31, 1.0, 'near-ray'), (31, 1.0, 'far-even'), (21, 1.0, 'near')]
    else:
        runs = [(25, 0.7, 'near-even'), (35, 1.5, 'near-even'), (27, 1.2, 'far-ray'), (41, 1.0, 'near-even')]
    for (N, m_, md) in runs:
        secE(N, m_, md)
    secF(31 if not OFF else 25, 1.0)
    print('ALL PASS' if all(PASS) else 'SOME FAIL', f'({sum(PASS)}/{len(PASS)})')
