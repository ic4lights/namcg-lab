"""Verification pack for proposal 308 (rotation positivity on the strict time-zero-field class, chaos 1).

Conventions (constant block, Theta^{12}=th1, Theta^{34}=th2; kinetic metric diag(th1^2,th1^2,th2^2,th2^2)):
  u-propagator  Ct(p) = 1/(th1^2 P^2 + th2^2 q^2 + mu^2),  P^2 = p1^2+p2^2, q = (p3,p4)
  nonplanar     ktilde(p) = C_v(Theta p) = A * phi(P^2+q^2),  phi(s) = m K1(m sqrt s)/sqrt s   (A>0)
  one loop, v contracted, Dyson resummed:  W = 1/D,  D(z) = th1^2 z + th2^2 q^2 + mu^2 - 2 eps phi(z+q^2),  z = P^2
  (the local coincident value c is absorbed in mu^2; eps>0 carries g_YM^2 and A).
Slice data at x2=0 paired by the rotation: per transverse q the kernel is w_q(s+t), w_q(r) = 2D radial transform of W.

Sections
  A  spectral identity phi(s) = 1/s - m int_0^inf J1(m tau)/(tau^2+s) dtau  (teeth: flipped continuum sign fails)
  B  cut discontinuity Im phi(-tau^2+i0) = pi m J1(m tau)/(2 tau)
  C  Laplace/Abel: K0(t r) = int_t^inf e^{-lam r}(lam^2-t^2)^{-1/2} dlam; 2D transform of 1/(th1^2P^2+M^2) = K0(M r/th1)/(2 pi th1^2)
  D  first-order Laplace density below threshold: negative and diverging like (omega-lam)^{-3/2} iff J1(m tau_w)>0
     (teeth: m tau_w = 5 gives positive divergence; m = 0 gives a positive density on the window)
  E  resummed one loop: physical-sheet zero of D off the real axis iff J1(m tau_w)>0 (argument principle);
     Im z* vs first-order prediction; m = 0: two real poles with positive residues, z+- < 0 iff q^2 > x+ (IR teeth)
  F  fuzzy-torus lattice Gaussian (seam cut, sigma1-RP): strict slice rotation Gram positive definite; the same
     predicate FAILS on closed-half-space data (teeth); planar mass-shift ratio [C^2]/[C] on slice pairs grows
     strictly with the distance d and its maximum grows with N (no uniform relative bound; values printed only)
Usage: python verify_308.py [--offdef]
"""
import sys
import numpy as np
import mpmath as mp

mp.mp.dps = 25
OFF = '--offdef' in sys.argv
PASS = []
CTRL = []


def check(name, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + name + ('  ' + info if info else ''))
    PASS.append(bool(ok))


def ctrl(name, fired, info=''):
    print(('CTRL-FIRED ' if fired else 'CTRL-DEAD ') + name + ('  ' + info if info else ''))
    CTRL.append(bool(fired))


def phi(s, m):
    if m == 0:
        return 1/s
    r = mp.sqrt(s)
    return m*mp.besselk(1, m*r)/r


# ---------------- A ----------------
def secA():
    ms = (0.7, 1.3) if not OFF else (0.45, 2.1)
    ss = (0.3, 2.0) if not OFF else (0.11, 5.5)
    for m in ms:
        for s in ss:
            cont = mp.quadosc(lambda t: mp.besselj(1, m*t)/(t*t+s), [0, mp.inf], omega=m)
            lhs = phi(s, m)
            err = abs(lhs - (1/s - m*cont))/abs(lhs)
            check(f'A1 spectral identity m={m} s={s}', err < 1e-12, f'rel err {mp.nstr(err, 3)}')
            bad = abs(lhs - (1/s + m*cont))/abs(lhs)
            ctrl(f'A1 teeth: flipped continuum sign fails m={m} s={s}', bad > 1e-3, f'rel err {mp.nstr(bad, 3)}')


# ---------------- B ----------------
def secB():
    pairs = ((1.0, 0.8), (1.5, 1.2)) if not OFF else ((0.6, 2.3), (2.2, 0.4))
    for m, tau in pairs:
        val = mp.im(phi(mp.mpc(-tau**2, mp.mpf('1e-22')), m))
        pred = mp.pi*m*mp.besselj(1, m*tau)/(2*tau)
        check(f'B1 Im phi(-tau^2+i0) = pi m J1(m tau)/(2 tau)  m={m} tau={tau}', abs(val-pred) < 1e-12*max(1, abs(pred)),
              f'{mp.nstr(val, 12)} vs {mp.nstr(pred, 12)}')


# ---------------- C ----------------
def secC():
    for t, r in (((0.7, 1.3), (1.9, 0.4)) if not OFF else ((0.35, 2.2), (2.6, 0.9))):
        lap = mp.quad(lambda u: mp.exp(-(t*mp.cosh(u))*r), [0, 2, 6, 12])   # lam = t cosh u
        check(f'C1 K0(t r) as Laplace of (lam^2-t^2)^(-1/2)_+  t={t} r={r}', abs(lap - mp.besselk(0, t*r)) < 1e-15)
    # C2: the 2D transform of 1/(th1^2 P^2 + M^2) at distance r is K0(M r/th1)/(2 pi th1^2), via the Schwinger form
    # 1/(th1^2P^2+M^2) = int_0^inf e^{-u(th1^2P^2+M^2)} du and the 2D Gaussian transform (1/(4 pi u th1^2)) e^{-r^2/(4 u th1^2)}
    th1, M = (1.0, 1.2) if not OFF else (0.6, 0.8)
    for r in (0.7, 1.9):
        val = mp.quad(lambda u: mp.exp(-u*M**2 - r**2/(4*u*th1**2))/(4*mp.pi*u*th1**2), [0, 1, mp.inf])
        pred = mp.besselk(0, M*r/th1)/(2*mp.pi*th1**2)
        check(f'C2 2D transform of 1/(th1^2P^2+M^2) th1={th1} M={M} r={r}', abs(val-pred) < 1e-15, f'{mp.nstr(val, 12)}')


# ---------------- D ----------------
def nu1(lam, P):
    """first-order Laplace density for |q| < lam < omega (overall positive factor eps/pi dropped)"""
    th1, th2, q, mu, m = P
    w2 = (th2**2*q**2 + mu**2)/th1**2
    tw2 = w2 - q**2
    T = mp.sqrt(lam**2 - q**2)
    delta_term = 1/(th1**2*tw2)**2/mp.sqrt(lam**2 - q**2)
    if m == 0:
        return delta_term
    f = lambda a: m*mp.besselj(1, m*T*mp.sin(a))/(th1**2*(tw2 - (T*mp.sin(a))**2))**2
    return delta_term - mp.quad(f, [0, mp.pi/2])


def secD():
    base = [(1, 1, 0.5, 1.0, 1.0), (1, 1, 0.3, 0.7, 0.7), (1, 1, 0.6, 1.5, 1.5)] if not OFF else \
           [(0.5, 0.8, 0.4, 0.9, 0.6), (1.3, 0.7, 0.5, 1.4, 0.9)]
    teeth = (1, 1, 0.5, 5**0.5, 5**0.5)          # m tau_w = 5, J1(5) < 0
    for P in base + [teeth, (1, 1, 0.5, 1.0, 0)]:
        th1, th2, q, mu, m = P
        w = mp.sqrt((th2**2*q**2 + mu**2)/th1**2)
        tw = mp.sqrt(w**2 - q**2)
        J = mp.besselj(1, m*tw)
        vals = []
        for dl in (mp.mpf('1e-2'), mp.mpf('1e-3'), mp.mpf('1e-4')):
            T = tw - dl
            lam = mp.sqrt(T**2 + q**2)
            vals.append(nu1(lam, P))
        if m == 0:
            grid = [nu1(q + (w-q)*k/10, P) for k in range(1, 10)]
            check(f'D3 control m=0: first-order density positive on the window P={P}', min(grid) > 0)
            continue
        pref = m*J/(th1**4*4*tw**2*mp.sqrt(2*tw))*mp.pi/2       # predicted coefficient of -(tau_w-T)^{-3/2}
        r4 = -vals[2]*mp.mpf('1e-4')**1.5/pref
        info = f'J1({mp.nstr(m*tw, 4)})={mp.nstr(J, 4)} nu1 at T=tau_w-1e-2,-3,-4: ' + ', '.join(mp.nstr(v, 4) for v in vals) + f'; asym ratio {mp.nstr(r4, 4)}'
        if P is teeth:
            ctrl('D2 teeth: J1<0 gives a POSITIVE divergence below threshold', vals[2] > 0 and vals[2] > vals[1] > 0, info)
        else:
            check(f'D1 nu1 < 0 and diverging ~(omega-lam)^(-3/2) below threshold P={P}',
                  J > 0 and vals[0] < 0 and vals[2] < vals[1] < vals[0] and abs(r4-1) < 0.05, info)


# ---------------- E ----------------
def Dfun(z, P, eps):
    th1, th2, q, mu, m = P
    return th1**2*z + th2**2*q**2 + mu**2 - 2*eps*phi(z+q**2, m)


def argcount(P, eps, x0, x1, y0, y1, n=300):
    pts = [mp.mpc(x0, y0), mp.mpc(x1, y0), mp.mpc(x1, y1), mp.mpc(x0, y1)]
    tot = 0
    for a, b in zip(pts, pts[1:] + pts[:1]):
        prev = Dfun(a, P, eps)
        for k in range(1, n+1):
            z = a + (b-a)*k/n
            cur = Dfun(z, P, eps)
            tot += mp.im(mp.log(cur/prev))
            prev = cur
    return tot/(2*mp.pi)


def secE():
    cases = [((1, 1, 0.5, 1.0, 1.0), 0.03), ((1, 1, 0.6, 0.8, 1.2), 0.02), ((1, 1, 0.4, 0.7, 0.7), 0.01)] if not OFF else \
            [((0.5, 0.8, 0.4, 0.9, 0.6), 0.01), ((1.3, 0.7, 0.5, 1.4, 0.9), 0.02)]
    teeth = ((1, 1, 0.5, 5**0.5, 5**0.5), 0.03)
    for P, eps in cases + [teeth]:
        th1, th2, q, mu, m = P
        w2 = (th2**2*q**2 + mu**2)/th1**2
        tw = mp.sqrt(w2 - q**2)
        J = mp.besselj(1, m*tw)
        D0 = Dfun(mp.mpf(0), P, eps)
        n = argcount(P, eps, -1.5*w2, -0.5*w2, mp.mpf('1e-7'), 0.6*w2)
        pred = 2*eps*mp.pi*m*J/(2*tw)/th1**2
        info = f'J1={mp.nstr(J, 4)} D(0)={mp.nstr(D0, 4)} count={mp.nstr(n, 4)}'
        if (P, eps) == teeth:
            ctrl('E2 teeth: J1<0 gives no zero off the axis in the upper box', abs(n) < 1e-6, info)
            continue
        z = mp.findroot(lambda zz: Dfun(zz, P, eps), mp.mpc(-w2, pred))
        info += f' z*={mp.nstr(z, 8)} Im pred {mp.nstr(pred, 5)}'
        check(f'E1 physical-sheet pole off the axis, D>0 on [0,inf) P={P} eps={eps}',
              J > 0 and D0 > 0 and abs(n-1) < 1e-6 and mp.im(z) > 0 and abs(mp.im(z)/pred - 1) < 0.25, info)
    # m = 0: two real poles with positive residues
    for (th1, th2, q, mu, eps) in (((1, 1, 0.5, 1.0, 0.03), (1, 1, 0.8, 0.0, 0.05)) if not OFF else ((0.5, 0.8, 0.4, 0.9, 0.01), (1.3, 0.7, 0.6, 0.3, 0.02))):
        P = (th1, th2, q, mu, 0)
        beta = (th2**2 - th1**2)*q**2 + mu**2
        xp = (-beta + mp.sqrt(beta**2 + 8*eps*th1**2))/(2*th1**2)
        xm = (-beta - mp.sqrt(beta**2 + 8*eps*th1**2))/(2*th1**2)
        rp = xp/(th1**2*(xp-xm)); rm = xm/(th1**2*(xm-xp))
        zs = [mp.mpc(0.37, 0.21), mp.mpc(-0.9, 0.4), mp.mpf(1.7)]
        rec = max(abs(1/Dfun(zz, P, eps) - (rp/(zz+q**2-xp) + rm/(zz+q**2-xm))) for zz in zs)
        n = argcount(P, eps, -3.0, 1.0, mp.mpf('1e-7'), 2.0)
        check(f'E3 m=0: W = r+/(z+q^2-x+) + r-/(z+q^2-x-), r+- > 0, no zero off the axis (th1,th2,q,mu,eps)={(th1, th2, q, mu, eps)}',
              rp > 0 and rm > 0 and rec < 1e-15 and abs(n) < 1e-6 and xp < q**2,
              f'x+={mp.nstr(xp, 6)} x-={mp.nstr(xm, 6)} r+={mp.nstr(rp, 5)} r-={mp.nstr(rm, 5)} q^2={q**2}')
        qbad = mp.sqrt(xp)/2
        Pb = (th1, th2, qbad, mu, 0)
        betab = (th2**2 - th1**2)*qbad**2 + mu**2
        xpb = (-betab + mp.sqrt(betab**2 + 8*eps*th1**2))/(2*th1**2)
        ctrl('E4 teeth: m=0 below the IR scale q^2 < x+ the pole sits at Euclidean z>0', xpb - qbad**2 > 0 and Dfun(mp.mpf(0), Pb, eps) < 0,
             f'q={mp.nstr(qbad, 4)} z+={mp.nstr(xpb-qbad**2, 4)}')


# ---------------- F ----------------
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


def pd(G):
    ev = np.linalg.eigvalsh(0.5*(G+G.T))
    return ev[0] > 1e-13*abs(ev).max(), ev


def secF():
    Ns = (21, 31, 41) if not OFF else (23, 29, 37)
    mphys = 1.0 if not OFF else 0.7
    maxr = []
    for N in Ns:
        asp = np.sqrt(2*np.pi/N); mu2 = (mphys*asp)**2
        K, c = build_gauss(N, mu2)
        C = np.linalg.inv(K)
        idx = lambda i, j: i*N+j
        s1 = lambda i: (-i) % N
        sym = np.abs(C[np.ix_([idx(s1(i), j) for i in range(N) for j in range(N)], [idx(s1(i), j) for i in range(N) for j in range(N)])] - C).max()
        check(f'F0 sigma1 symmetry of the seam-cut Gaussian N={N}', sym < 1e-12)
        ray = [i for i in range(N) if 1 <= c[i] <= 6]
        G = np.array([[C[idx(s1(i), 0), idx(k, 0)] for k in ray] for i in ray])
        ok, ev = pd(G)
        check(f'F1 strict slice: rotation Gram positive definite N={N}', ok, f'min/max {ev[0]:.3e}/{ev[-1]:.3e}')
        half = [(i, j) for i in range(N) for j in range(N) if 0 <= c[i] <= 3]
        Gh = np.array([[C[idx(s1(i), j), idx(k, l)] for (k, l) in half] for (i, j) in half])
        okh, evh = pd(Gh)
        nz = int((np.abs(evh) < 1e-13*abs(evh).max()).sum())
        ctrl(f'F2 teeth: same predicate FAILS on closed-half-space data (x1>=a, all x2) N={N}', (not okh) and nz >= len(half) - N,
             f'size {len(half)}, min/max {evh[0]:.2e}/{evh[-1]:.2e}, null eigenvalues {nz} >= size-N = {len(half)-N} (Markov: rank <= N)')
        C2 = C @ C
        ds = [d for d in range(1, (N-1)//2 - 1)]
        rat = [C2[idx(s1(d), 0), idx(d, 0)]/C[idx(s1(d), 0), idx(d, 0)] for d in ds]
        check(f'F3 mass-shift ratio [C^2]/[C] on slice pairs strictly increasing in d N={N}', all(b > a for a, b in zip(rat, rat[1:])),
              f'd=1: {rat[0]:.3f}, d={ds[-1]}: {rat[-1]:.3f}')
        maxr.append(rat[-1])
    check('F4 its maximum grows with N (C not uniform in N)', all(b > a for a, b in zip(maxr, maxr[1:])), ', '.join(f'{x:.3f}' for x in maxr))


if __name__ == '__main__':
    import time
    SECS = [x for x in sys.argv[1:] if not x.startswith('--')] or list('ABCDEF')
    for nm in SECS:
        t0 = time.time(); globals()['sec' + nm](); print(f'[section {nm}: {time.time()-t0:.1f} s]', flush=True)
    print(f'CTRL fired {sum(CTRL)}/{len(CTRL)}')
    print('ALL PASS' if all(PASS) and all(CTRL) else 'SOME FAIL', f'({sum(PASS)}/{len(PASS)})')
