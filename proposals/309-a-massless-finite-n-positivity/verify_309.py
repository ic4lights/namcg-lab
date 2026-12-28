"""verify_309.py -- Problem A route (b) sub-problem 2, avenue (1) of item 220:
massless (m=0) resummed one-loop two-point rotation form on the time-zero fields, with the
odd-N clock-and-shift (fuzzy torus) regularisation, and the N -> infinity limit.

Sections
  A  matrix-level identities (odd N clock/shift): twisted phase e_k e_p e_-k = w^{sigma(k,p)} e_p,
     e_-k = e_k^dagger, parity inner (pi-rotation), and E[ad_v^2] multiplier = 2 sum_k Ct(k)(1-cos(2 pi sigma/N))
  B  sum rule  sum_{y!=0} kappa_mu(1-cos(2 pi y_mu/N))/Lam(y) summed over mu = (N^4-1)/2 (exact)
  C  M_N >= 0, M_N(p)=0 iff p=0, D_N >= Lam > 0 for p != 0 (no tachyon at any q)
  D  Gaussian order (lam=0): time-zero Hankel PD (exact structure check)
  E  finite N, lam>0: time-zero Hankel min eigenvalue, high precision (two precisions), computed families
  F  teeth: Gaussian-shaped J (M>=0, D>0) fails; planar-subtracted (counterterm) kernel fails at small q;
     full x1-reflection (all x2 data) fails in the sector p_perp=0
  G  continuum: CBF lemma checks (C_a=1/(s+a^2); two-pole Stieltjes C), 308 finite-c tooth,
     heat-kernel regulator: nonreal zeros of D with D>0 on z>=0
  H  N -> infinity at fixed theta: G_N(0)/N^4, G_N(e1)/N^4, nonplanar asymptotics, counterterm tachyon
  H3 (r2) anisotropic weights: G_N(p)/N^4 -> 1/(4 pi^2 k12 k34 sum_mu p_mu^2/k_mu) (general form passes);
     tooth: the bare 1/(4 pi^2 |p|^2) form fails at kappa=(1,0.5)
Run:  python -u verify_309.py            (default)
      python -u verify_309.py --offdef   (off-default parameter sets)
"""
import sys, itertools
import numpy as np
import mpmath as mp
sys.path.insert(0, __file__.rsplit('\\', 1)[0] if '\\' in __file__ else '.')
from mpcheck import run as mprun

OFF = '--offdef' in sys.argv
PASS = []; CTRL = []
def check(name, ok, info=''):
    PASS.append(bool(ok)); print(('PASS ' if ok else 'FAIL ') + name + ('  ' + info if info else ''), flush=True)
def ctrl(name, fired, info=''):
    CTRL.append(bool(fired)); print(('CTRL-FIRED ' if fired else 'CTRL-DEAD ') + name + ('  ' + info if info else ''), flush=True)

def S(n, N): return 4*np.sin(np.pi*np.asarray(n)/N)**2
def lam4(N, k12, k34):
    s = S(np.arange(N), N)
    return k12*(s[:,None,None,None]+s[None,:,None,None]) + k34*(s[None,None,:,None]+s[None,None,None,:])
def Gfull(N, k12, k34):
    L = lam4(N, k12, k34); J = np.zeros_like(L); J[L > 0] = 1/L[L > 0]
    return np.real(np.fft.fftn(J)), L, J          # Gfull(p) = sum_{y!=0} cos(2pi p.y/N)/Lam(y)
def Dfrom(N, lam, J, L, sub=1.0):
    Gh = np.real(np.fft.fftn(J))
    return L + 2*lam*(sub*Gh[0,0,0,0] - Gh)
def tz_worst(N, D, qset=None):
    nh = (N-1)//2; s = np.arange(1, nh+1); worst = 1; at = None
    F = np.zeros_like(D); F[D != 0] = 1/D[D != 0]; F[0,0,0,0] = 0
    f = np.real(np.fft.fft(F.sum(axis=1), axis=0))
    qs = qset if qset is not None else [(b, c) for b in range(N) for c in range(N)]
    for (b, c) in qs:
        H = f[(s[:,None]+s[None,:]) % N, b, c]
        if (b, c) == (0, 0):
            Bm = np.zeros((nh, nh-1))
            for i in range(nh-1): Bm[i,i] = 1; Bm[i+1,i] = -1
            H = Bm.T @ H @ Bm
        ev = np.linalg.eigvalsh(H); r = ev.min()/np.abs(ev).max()
        if r < worst: worst, at = r, (b, c)
    return worst, at
def sector_worst(N, D, sectors):
    nh = (N-1)//2; s = np.arange(1, nh+1); out = {}
    F = np.zeros_like(D); F[D != 0] = 1/D[D != 0]; F[0,0,0,0] = 0
    f = np.real(np.fft.fft(F, axis=0))
    for sec in sectors:
        H = f[(s[:,None]+s[None,:]) % N, sec[0], sec[1], sec[2]]
        if sec == (0,0,0):
            Bm = np.zeros((nh, nh-1))
            for i in range(nh-1): Bm[i,i] = 1; Bm[i+1,i] = -1
            H = Bm.T @ H @ Bm
        ev = np.linalg.eigvalsh(H); out[sec] = ev.min()/np.abs(ev).max()
    return out

# ---------------- A: matrix-level identities ----------------
def secA(N):
    w = np.exp(2j*np.pi/N); h = (N+1)//2                     # h = 2^{-1} mod N
    Cl = np.diag([w**j for j in range(N)]); Sh = np.roll(np.eye(N), 1, axis=0)
    def mpow(M, a): return np.linalg.matrix_power(M, a % N)
    def e2(a, b): return w**((-h*a*b) % N) * mpow(Cl, a) @ mpow(Sh, b)   # Cl Sh = w Sh Cl
    idx = [(a, b) for a in range(N) for b in range(N)]
    E = {k: e2(*k) for k in idx}
    sig = lambda k, p: (k[0]*p[1] - k[1]*p[0])
    err1 = max(np.abs(E[k] @ E[p] @ E[((-k[0]) % N, (-k[1]) % N)] - w**(sig(k, p) % N)*E[p]).max() for k in idx for p in idx)
    err2 = max(np.abs(E[((-k[0]) % N, (-k[1]) % N)] - E[k].conj().T).max() for k in idx)
    P = np.zeros((N, N)); P[(-np.arange(N)) % N, np.arange(N)] = 1   # parity j -> -j
    err3 = max(np.abs(P @ E[k] @ P.T - E[((-k[0]) % N, (-k[1]) % N)]).max() for k in idx)
    check(f'A1 N={N} e_k e_p e_-k = w^sigma(k,p) e_p (symmetric Weyl order, h=2^-1 mod N)', err1 < 1e-11, f'err {err1:.1e}')
    check(f'A2 N={N} e_-k = e_k^dagger', err2 < 1e-12, f'err {err2:.1e}')
    check(f'A3 N={N} parity P inner: P e_k P^-1 = e_-k (pi-rotation about the origin of the symbol lattice)', err3 < 1e-12, f'err {err3:.1e}')
    # E[ad_v^2] for a diagonal covariance Ct(k) (random positive), in the e_p basis, 2-torus
    rng = np.random.default_rng(N)
    Ct = {k: (0.0 if k == (0, 0) else rng.uniform(0.2, 2.0)) for k in idx}
    for k in idx:
        mk = ((-k[0]) % N, (-k[1]) % N); Ct[mk] = Ct[k] if k < mk else Ct[mk]
    worst = 0; minmult = 1e9
    for p in idx:
        acc = np.zeros((N, N), complex)
        for k in idx:
            mk = ((-k[0]) % N, (-k[1]) % N)
            inner = E[mk] @ E[p] - E[p] @ E[mk]
            acc += Ct[k]*(E[k] @ inner - inner @ E[k])
        pred = 2*sum(Ct[k]*(1 - np.cos(2*np.pi*sig(k, p)/N)) for k in idx)
        worst = max(worst, np.abs(acc - pred*E[p]).max()); minmult = min(minmult, pred if p != (0, 0) else 1e9)
    check(f'A4 N={N} E[ad_v^2] e_p = 2 sum_k Ct(k)(1-cos(2pi sigma(k,p)/N)) e_p (diagonal, real)', worst < 1e-9, f'err {worst:.1e}')
    check(f'A5 N={N} multiplier > 0 for p != 0 (random Ct>0)', minmult > 0, f'min {minmult:.3f}')

# ---------------- B, C ----------------
def secBC(N, k12, k34, lams):
    G, L, J = Gfull(N, k12, k34)
    s = S(np.arange(N), N)
    kap = [k12, k12, k34, k34]
    tot = 0.0; per = []
    for mu in range(4):
        sh = [1, 1, 1, 1]; sh[mu] = N
        t = np.sum(kap[mu]*(s.reshape(sh)/2)*J)          # (1-cos) = S/2
        per.append(t); tot += t
    check(f'B1 N={N} k=({k12},{k34}) sum_mu sum_y kappa_mu(1-cos)/Lam = (N^4-1)/2', abs(tot - (N**4-1)/2) < 1e-7*N**4, f'{tot:.6f} vs {(N**4-1)/2}')
    if k12 == k34:
        e1 = (G[0,0,0,0] - G[1,0,0,0])*k12
        check(f'B2 N={N} isotropic: G(0)-G(e1) = (N^4-1)/(8 kappa)', abs(e1 - (N**4-1)/8) < 1e-7*N**4, f'{e1:.6f}')
    for lam in lams:
        D = L + 2*lam*(G[0,0,0,0] - G)
        M = D - L
        nz = L > 0
        check(f'C1 N={N} k=({k12},{k34}) lam={lam:g}: M_N >= 0, M_N(0)=0, min_{{p!=0}} M_N > 0',
              (M[nz].min() > 0) and abs(M[0,0,0,0]) < 1e-9, f'min M {M[nz].min():.3e}')
        check(f'C2 N={N} lam={lam:g}: D_N >= Lam > 0 on p != 0 (no tachyon, every q incl. q=0)', (D[nz] - L[nz]).min() >= -1e-9 and D[nz].min() > 0, f'min D {D[nz].min():.4e}')

# ---------------- D ----------------
def secD(N, k12, k34):
    m, r = mprun(N, 0.0, k12, k34, dps=50, verbose=False)
    w = min(r, key=lambda t: t[1])
    check(f'D1 N={N} k=({k12},{k34}) lam=0: time-zero Hankel PD for every q (q=0 on mean-zero data), dps 50', all(x > 0 for _, x in r), f'min rel eig {mp.nstr(w[1],6)} at q={w[0]}')

# ---------------- E ----------------
def secE(fams):
    for (N, Et, k12, k34) in fams:
        lam = Et/N**4
        m1, r1 = mprun(N, lam, k12, k34, dps=40, verbose=False)
        m2, r2 = mprun(N, lam, k12, k34, dps=70, verbose=False)
        w1 = min(r1, key=lambda t: t[1]); w2 = min(r2, key=lambda t: t[1])
        agree = all(abs(a[1]-b[1]) <= mp.mpf(10)**-12*max(abs(b[1]), mp.mpf(10)**-30) + mp.mpf(10)**-30 for a, b in zip(r1, r2))
        allpos = all(r > 0 for _, r in r2)
        q0 = [r for q, r in r2 if q == (0, 0)][0]
        check(f'E N={N} lam=E/N^4, E={Et:g}, k=({k12},{k34}): time-zero Hankel PSD at every q (q=0 mean-zero), dps 40 vs 70 agree',
              allpos and agree, f'worst q={w2[0]} minrel={mp.nstr(w2[1],6)}; q=0 minrel={mp.nstr(q0,6)}; minD={mp.nstr(m2,6)}')

def secE2(fams):
    """q=0 sector (traceless data constant in x3,x4): negative at finite N on these families; every q!=0 PSD."""
    for (N, Et, k12, k34) in fams:
        lam = Et/N**4
        m1, r1 = mprun(N, lam, k12, k34, dps=50, verbose=False)
        m2, r2 = mprun(N, lam, k12, k34, dps=80, verbose=False)
        q0a = [v for q, v in r1 if q == (0, 0)][0]; q0b = [v for q, v in r2 if q == (0, 0)][0]
        nz = [(q, v) for q, v in r1 if q != (0, 0)]
        w = min(nz, key=lambda t: t[1])
        agree = all(abs(x[1] - y[1]) <= mp.mpf(10)**-12*abs(y[1]) + mp.mpf(10)**-40 for x, y in zip(r1, r2))
        check(f'E2 N={N} g^2N^2={Et:g} k=({k12},{k34}): time-zero Hankel PSD at every q!=0 and NEGATIVE at q=0 on traceless data (dps 50 vs 80 agree at every q)',
              all(v > 0 for _, v in nz) and q0b < 0 and agree,
              f'q=0 minrel={mp.nstr(q0b,6)}; worst q!=0 {w[0]} {mp.nstr(w[1],5)}; #q={len(r1)}')

# ---------------- F ----------------
def secF(N, k12, k34, lam):
    G, L, J = Gfull(N, k12, k34)
    n = np.arange(N); d = np.minimum(n, N-n).astype(float)
    r2 = d[:,None,None,None]**2 + d[None,:,None,None]**2 + d[None,None,:,None]**2 + d[None,None,None,:]**2
    Jg = np.exp(-r2/2.0); Jg[0,0,0,0] = 0
    Dg = Dfrom(N, 10*lam, Jg, L)
    wv, at = tz_worst(N, Dg)
    nz = L > 0
    ctrl(f'F1 N={N} Gaussian-shaped J (M>=0, D>0, minD={Dg[nz].min():.3g}): time-zero Hankel NOT PSD', wv < -1e-6 and Dg[nz].min() > 0, f'min rel eig {wv:.3e} at q={at}')
    # counterterm: planar part removed, D_ren = Lam + mu2 - 2 lam G(p)
    mu2 = 0.01; lam_ct = 10.0/N**4
    Dr = L + mu2 - 2*lam_ct*G
    wv2, at2 = tz_worst(N, Dr)
    wv3, at3 = tz_worst(N, Dr, qset=[(b, c) for b in range(N) for c in range(N) if min(b, N-b)**2 + min(c, N-c)**2 >= 8])
    ctrl(f'F2 N={N} planar-subtracted kernel (mu2={mu2}, lam=10/N^4): D_ren(e1)={Dr[1,0,0,0]:.3g}<0; time-zero Hankel fails at small q, PSD on |q|^2>=8', wv2 < -1e-6 and Dr[1,0,0,0] < 0 and wv3 > 0, f'worst {wv2:.3e} at q={at2}; on |q|^2>=8: {wv3:.3e}')
    D = L + 2*lam*(G[0,0,0,0] - G)
    sec = sector_worst(N, D, [(0,0,0), (1,0,0), (0,1,0), (2,1,1)])
    ctrl(f'F3 N={N} lam={lam:g}: full x1-reflection (all x2 data) not PSD in sector p_perp=(0,0,0)', sec[(0,0,0)] < -1e-6,
         ' '.join(f'{k}:{v:.2e}' for k, v in sec.items()))
    # F4: cross-line part of the nonplanar coupling J(z)=1/Lam(z): Hankel in r=s+t, per transverse sector
    Jh = np.real(np.fft.fftn(J, axes=(1, 2, 3)))
    nh = (N-1)//2; ss = np.arange(1, nh+1)
    vals = {}
    for sct in [(0,0,0), (1,0,0), (0,1,0), (0,0,1)]:
        H = Jh[(ss[:,None]+ss[None,:]) % N, sct[0], sct[1], sct[2]]
        ev = np.linalg.eigvalsh(H); vals[sct] = ev.min()/np.abs(ev).max()
    ctrl(f'F4 N={N} k=({k12},{k34}): cross-line kernel of J=1/Lam not of positive type (sector p_perp=0)', vals[(0,0,0)] < -1e-6,
         ' '.join(f'{k}:{v:.2e}' for k, v in vals.items()))

# ---------------- G ----------------
def secG():
    rng = np.random.default_rng(7)
    sets = [(1.0, 1.0, 0.3, 0.5), (1.0, 0.6, 2.0, 0.2), (0.7, 1.3, 0.05, 1.5)] if not OFF else [(1.3, 0.8, 0.9, 0.35), (0.5, 1.7, 4.0, 0.8)]
    for (t1, t2, eps, a) in sets:
        for Q in [1e-8, 1e-3, 0.4, 3.0]:
            # D(z)(z+Q+a^2) = t1^2 z^2 + (t1^2(Q+a^2) + B)z + B(Q+a^2) + 2 eps Q/a^2 ... with B = t2^2 Q, mu=0, h(s)=s/(a^2(s+a^2))
            B = t2**2*Q
            c2 = t1**2; c1 = t1**2*(Q+a**2) + B + 2*eps/a**2; c0 = B*(Q+a**2) + 2*eps*Q/a**2
            roots = np.roots([c2, c1, c0])
            z0 = -(Q+a**2)
            real = np.all(np.abs(roots.imag) < 1e-12); rr = np.sort(roots.real)
            inter = real and rr[0] < z0 < rr[1] <= 0
            res = [(r - z0)/(c2*(r - rr[1-i])) for i, r in enumerate(rr)]   # residue of 1/D = (z-z0)/quad at roots
            check(f'G1 C_a: t1={t1} t2={t2} eps={eps} a={a} |q|^2={Q:g}: 1/D Stieltjes in P^2 (poles <=0 interlacing zero, residues>0)',
                  inter and all(x > 0 for x in res), f'poles {rr[0]:.4g},{rr[1]:.4g} zero {z0:.4g} res {res[0]:.3g},{res[1]:.3g}')
    # two-pole Stieltjes C
    for trial in range(3 if not OFF else 5):
        r1, r2 = rng.uniform(0.2, 2, 2); t_1, t_2 = rng.uniform(0.1, 3, 2); t1, t2, eps, Q = rng.uniform(0.5, 1.5), rng.uniform(0.5, 1.5), rng.uniform(0.1, 5), 10**rng.uniform(-6, 0.5)
        # D(z) = t1^2 z + t2^2 Q + 2 eps sum r_i [1/t_i - 1/(z+Q+t_i)]
        zz = np.poly1d([1, 0])
        den = np.poly1d([1, Q+t_1])*np.poly1d([1, Q+t_2])
        num = (np.poly1d([t1**2, t2**2*Q]) + 2*eps*(r1/t_1 + r2/t_2))*den - 2*eps*(r1*np.poly1d([1, Q+t_2]) + r2*np.poly1d([1, Q+t_1]))
        poles = np.sort(np.roots(num.coeffs).real) if np.all(np.abs(np.roots(num.coeffs).imag) < 1e-10) else None
        zeros = np.sort([-(Q+t_1), -(Q+t_2)])
        ok = poles is not None and np.all(poles <= 1e-12)
        if ok:
            resid = [den(p)/num.deriv()(p) for p in poles]
            ok = all(x > 0 for x in resid) and poles[0] < zeros[0] < poles[1] < zeros[1] < poles[2]
        check(f'G2 two-pole Stieltjes C, trial {trial}: 1/D Stieltjes in P^2 (3 real poles <=0 interlacing 2 zeros, residues>0)', ok,
              f'poles {np.array2string(poles, precision=4) if poles is not None else "complex"}')
    # 308 finite-c tooth (m=0, C=1/s, c finite absorbed): pole at P^2>0 for |q|^2 < x_+
    for (t1, t2, eps, mu2) in ([(1, 1, 0.5, 0.0), (1, 0.7, 2.0, 0.1)] if not OFF else [(1.2, 0.9, 1.1, 0.03)]):
        for Q in [1e-3, 0.1]:
            beta = (t2**2 - t1**2)*Q + mu2
            xp = (-beta + np.sqrt(beta**2 + 8*eps*t1**2))/(2*t1**2)
            if Q < xp:
                D0 = t2**2*Q + mu2 - 2*eps/Q
                ctrl(f'G3 308 finite-c (C=1/s): |q|^2={Q} < x+={xp:.4g}: pole at P^2 = x+ - |q|^2 > 0, D(0)<0', D0 < 0 and xp - Q > 0, f'D(0)={D0:.3g}')
    # heat-kernel regulator: C(s)=(1-exp(-a s))/s, c=C(0)=a: D entire, D>0 on z>=0, nonreal zeros exist
    mp.mp.dps = 40
    for (t1, t2, eps, a, Q) in ([(1, 1, 0.5, 1.0, 0.3), (1, 0.6, 2.0, 2.0, 0.05)] if not OFF else [(0.8, 1.4, 1.3, 0.7, 1.2)]):
        def Dhk(z):
            w = z + Q
            return t1**2*z + t2**2*Q + 2*eps*(a - (1 - mp.e**(-a*w))/w)
        zgrid = np.linspace(0, 50, 2001)
        pos = all(Dhk(mp.mpf(float(z))) > 0 for z in zgrid)
        found = None
        for k in range(1, 6):
            for guess in [mp.mpc(-2*mp.log(k*2*mp.pi/a + 1)/a - Q, 2*mp.pi*k/a), mp.mpc(-3/a - Q, (2*k+0.5)*mp.pi/a)]:
                try:
                    zs = mp.findroot(Dhk, guess)
                    if abs(Dhk(zs)) < mp.mpf(10)**-30 and abs(mp.im(zs)) > 1e-6:
                        found = zs; break
                except Exception:
                    pass
            if found is not None: break
        check(f'G4 heat-kernel C: t1={t1} t2={t2} eps={eps} a={a} |q|^2={Q}: D>0 on [0,50] and a nonreal zero z* of D exists',
              pos and found is not None, f'z*={mp.nstr(found, 8) if found is not None else None}')

# ---------------- H ----------------
def secH(Ns, Et):
    W = []
    for N in Ns:
        G, L, J = Gfull(N, 1.0, 1.0)
        g0 = G[0,0,0,0]/N**4; g1 = G[1,0,0,0]/N**4
        W.append((N, g0, g1))
        Dren_e1 = L[1,0,0,0] + 0.5/N - 2*(Et/N**4)*G[1,0,0,0]
        print(f'  H N={N}: G(0)/N^4={g0:.6f}  G(e1)/N^4={g1:.6f}  [G(0)-G(e1)]*8/(N^4-1)={(G[0,0,0,0]-G[1,0,0,0])*8/(N**4-1):.12f}  '
              f'D_ren(e1)[E={Et}, mu2_lat=0.5/N]={Dren_e1:.5f}', flush=True)
        if N == Ns[-1]:
            for p in [(3,0,0,0), (4,4,0,0), (5,3,2,0)]:
                rr = sum(x*x for x in p)
                print(f'    nonplanar asymptotics N={N} p={p}: G(p)/N^4 * 4 pi^2 |p|^2 = {G[p]/N**4*4*np.pi**2*rr:.4f}', flush=True)
    check('H1 G_N(e1) > 0 at every N computed (planar exceeds IR subtraction at e1)', all(w[2] > 0 for w in W))
    check('H2 G_N(0)/N^4 increasing and in (0.15, 0.16) on the N computed', all(0.15 < w[1] < 0.16 for w in W[1:]) and all(W[i][1] <= W[i+1][1] + 1e-12 for i in range(len(W)-1)),
          ', '.join(f'{w[0]}:{w[1]:.5f}' for w in W))

def secH3(N, kappas, tol=0.1):
    """r2 (review M1): anisotropic Green-function asymptotics. Reference R1(p) = G(p)/N^4 * 4pi^2|p|^2 at kappa=(1,1).
    General form R_gen = G/N^4 * 4pi^2 k12 k34 sum p_mu^2/k_mu must agree with R1 within tol (kappa-independent);
    bare form R_bare = G/N^4 * 4pi^2 |p|^2 must disagree (tooth) for non-unit kappa. p is taken with a nonzero
    (x1,x2)-plane component: p=(0,0,4,0) at kappa=(1,0.5) gives bare/R1 = 0.96 and would not test the tooth."""
    ps = [(3,0,0,0), (4,4,0,0), (5,3,2,0)]
    G1, _, _ = Gfull(N, 1.0, 1.0)
    R1 = {p: G1[p]/N**4*4*np.pi**2*sum(x*x for x in p) for p in ps}
    for k12, k34 in kappas:
        G, _, _ = Gfull(N, k12, k34); kap = [k12, k12, k34, k34]
        gen = {p: G[p]/N**4*4*np.pi**2*k12*k34*sum(x*x/km for x, km in zip(p, kap)) for p in ps}
        bare = {p: G[p]/N**4*4*np.pi**2*sum(x*x for x in p) for p in ps}
        dg = max(abs(gen[p]/R1[p]-1) for p in ps); db = max(abs(bare[p]/R1[p]-1) for p in ps)
        info = ' '.join(f'{p}:gen/R1={gen[p]/R1[p]:.4f},bare/R1={bare[p]/R1[p]:.4f}' for p in ps)
        check(f'H3 N={N} kappa=({k12},{k34}): general form 1/(4pi^2 k12 k34 sum p^2/k) kappa-independent within {tol}', dg <= tol, info)
        ctrl(f'H3 N={N} kappa=({k12},{k34}): bare 1/(4pi^2|p|^2) form rejected (max dev {db:.3f} > {tol})', db > tol)

if __name__ == '__main__':
    print('verify_309', 'OFFDEF' if OFF else 'DEFAULT', flush=True)
    for N in ([3, 5] if not OFF else [7]):
        secA(N)
    if not OFF:
        secBC(9, 1.0, 1.0, [1e-3, 0.3]); secBC(11, 1.0, 0.4, [2e-4])
        secD(11, 1.0, 1.0); secD(13, 1.0, 0.4)
        secE([(9, 5.0, 1.0, 1.0), (13, 50.0, 1.0, 0.4), (17, 0.5, 1.0, 1.0), (21, 5.0, 0.6, 1.5)])
        secE2([(19, 10.0, 1.0, 1.0), (25, 10.0, 1.0, 1.0)])
        secF(11, 1.0, 1.0, 0.3)
        secG()
        secH([11, 17, 25, 33, 41], 5.0)
        secH3(41, [(1.0, 0.5), (2.0, 2.0)])
    else:
        secBC(15, 0.7, 1.9, [5e-5, 0.02]); secBC(13, 1.3, 1.3, [1e-2])
        secD(15, 0.7, 1.9)
        secE([(11, 200.0, 1.0, 1.0), (15, 2.0, 0.7, 1.9), (19, 20.0, 1.3, 0.5), (23, 1.0, 1.0, 1.0)])
        secE2([(21, 10.0, 1.0, 1.0), (23, 10.0, 1.0, 1.0), (27, 10.0, 1.0, 0.6)])
        secF(13, 0.7, 1.9, 1.0)
        secG()
        secH([13, 21, 29, 37, 45], 1.0)
        secH3(45, [(0.7, 1.9), (1.3, 0.5)])
    print(f'SUMMARY {"ALL PASS" if all(PASS) else "FAILURES"} {sum(PASS)}/{len(PASS)}; CTRL {sum(CTRL)}/{len(CTRL)} fired', flush=True)
