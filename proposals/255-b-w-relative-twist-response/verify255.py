#!/usr/bin/env python3
"""Item 255 verification: exact-twist response of the Renyi cover w under the pull-back of radial profiles,
and the flux of delta omega through Sigma on directions with delta rho = 0.

Run one part at a time (each within the 10-minute cap):
  python proposals/255-b-w-relative-twist-response/verify255.py A   # exact Laguerre anchors (threshold mechanism)
  python proposals/255-b-w-relative-twist-response/verify255.py B1  # pull-back g_B on every twisted block, n=2,3,4
  python proposals/255-b-w-relative-twist-response/verify255.py B2  # other profiles, diagonal blocks, offset shifts, teeth
  python proposals/255-b-w-relative-twist-response/verify255.py C   # all sectors |l|<=40, K-independence, n=1 block, scale
  python proposals/255-b-w-relative-twist-response/verify255.py E   # Poisson limit: area density, flux, Stokes (sympy)
Units 2 theta = 1, Phi_0(x) = x + 1 (the cover w of the Renyi-trace paragraph has mu^2_{np+r} = Phi_0(p + r/n)).
Every check prints PASS/FAIL, every control prints CTRL ... FIRED. Exit code 0 iff all pass.
"""
import sys, time
import numpy as np
from scipy.linalg import eigh_tridiagonal, eigvalsh_tridiagonal

NPASS = 0; NFAIL = 0; NCTRL = 0
def check(name, ok, info=''):
    global NPASS, NFAIL
    if ok: NPASS += 1; print('PASS', name, info, flush=True)
    else:  NFAIL += 1; print('FAIL', name, info, flush=True)
def ctrl(name, fired, info=''):
    global NCTRL, NFAIL
    if fired: NCTRL += 1; print('CTRL', name, 'FIRED', info, flush=True)
    else: NFAIL += 1; print('FAIL control did not fire:', name, info, flush=True)

# ---------------------------------------------------------------- chains of the cover (exact, any weights)
def chain(PL, PR, l, M):
    """sector l of the block with left weights mu^2 = PL[p], right weights mu^2 = PR[q] (q = p + l):
    diag 1/2(mu_{p-1}^2 + mu_p^2 + mu_{q-1}^2 + mu_q^2), offdiag -mu_p mu_q (Renyi-trace / algebra-replica paragraphs)."""
    p0 = max(0, -l); p1 = min(M - 1, M - 1 - l); p = np.arange(p0, p1 + 1); q = p + l
    def XXd(m2, k): return np.where(k <= M - 2, m2[np.minimum(k, M - 2)], 0.0)
    def XdX(m2, k): return np.where(k >= 1, m2[np.maximum(k - 1, 0)], 0.0)
    return 0.5 * (XXd(PL, p) + XdX(PL, p) + XXd(PR, q) + XdX(PR, q)), -np.sqrt(PL[p[:-1]] * PR[q[:-1]])
def dchain(PL, PR, gL, gR, l, M):
    """first-order change of chain() under PL -> PL + eps gL, PR -> PR + eps gR (exact derivative)."""
    p0 = max(0, -l); p1 = min(M - 1, M - 1 - l); p = np.arange(p0, p1 + 1); q = p + l
    def XXd(m2, k): return np.where(k <= M - 2, m2[np.minimum(k, M - 2)], 0.0)
    def XdX(m2, k): return np.where(k >= 1, m2[np.maximum(k - 1, 0)], 0.0)
    sL = PL[p[:-1]]; sR = PR[q[:-1]]
    return (0.5 * (XXd(gL, p) + XdX(gL, p) + XXd(gR, q) + XdX(gR, q)),
            -0.5 * (gL[p[:-1]] * np.sqrt(sR / sL) + gR[q[:-1]] * np.sqrt(sL / sR)))
def resp_full(d, e, dd, de, ts):
    """-t Tr(V e^{-tK}) with all eigenvectors (Duhamel, exact first order)."""
    w, V = eigh_tridiagonal(d, e)
    r = dd[:, None] * V**2
    if len(de): r[:-1] += 2 * de[:, None] * V[:-1] * V[1:]
    return -ts * (np.exp(-np.outer(ts, w)) @ r.sum(0))
def resp_stream(d, e, dd, de, ts, Lam):
    """-t Tr(V e^{-tK}) from the eigenpairs with eigenvalue <= Lam; eigenvectors of the truncated Jacobi matrix by
    forward recurrence from the tip site (exact eigenvectors of the truncation), streamed (O(#modes) memory)."""
    lam = eigvalsh_tridiagonal(d, e, select='v', select_range=(-1e-9, Lam))
    M = len(d); pm1 = np.zeros_like(lam); p = np.ones_like(lam)
    nrm = p**2; acc = dd[0] * p**2
    for m in range(M - 1):
        pn = ((lam - d[m]) * p - (e[m - 1] * pm1 if m > 0 else 0.0)) / e[m]
        acc += 2 * de[m] * p * pn + dd[m + 1] * pn**2
        nrm += pn**2
        pm1, p = p, pn
    return -ts * (np.exp(-np.outer(ts, lam)) @ (acc / nrm))

gA = lambda x: np.where(x < 6, np.sin(np.pi * np.minimum(x, 6) / 6)**2, 0.0)   # finitely supported
gB = lambda x: (x + 1) * np.exp(-x / 8.0)                                         # exponential tail
gC = lambda x: 3.0 * np.exp(-((x - 20.0) / 5.0)**2)                               # bump away from the tip
gD = lambda x: (x + 1.0)**(-1.5)                                                  # summable power tail
PROF = {'gA': gA, 'gB': gB, 'gC': gC, 'gD': gD}
def twisted_blocks(n): return [(r, s) for r in range(n) for s in range(r + 1, n)]

def block_sector_stream(n, r, s, l, gl, gr, ts, M, Lam=0.6):
    p = np.arange(M - 1); PL = p + r / n + 1.0; PR = p + s / n + 1.0
    d, e = chain(PL, PR, l, M); dd, de = dchain(PL, PR, gl(p + r / n), gr(p + s / n), l, M)
    return resp_stream(d, e, dd, de, ts, Lam)

def decade_test(R, ts, i, j, L):
    """ratio R(t_j)/R(t_i) against (t_j/t_i)^(-L): a nonzero large-t constant would push the ratio to 1."""
    pred = (ts[j] / ts[i])**(-L); rat = R[j] / R[i]
    return rat / pred, rat, pred

T0 = time.time()
part = sys.argv[1] if len(sys.argv) > 1 else 'A'

if part == 'A':
    print('== Part A: exact Laguerre anchors for the threshold mechanism')
    ts = np.array([10., 100., 1000.]); M = 40000
    for alpha in (0.0, 0.25, 0.5, 0.75):
        m = np.arange(M); d = 2 * m + 1 + alpha; e = -np.sqrt((m[:-1] + 1) * (m[:-1] + 1 + alpha))
        dd = np.zeros(M); dd[0] = 1.0; de = np.zeros(M - 1)
        R = resp_stream(d, e, dd, de, ts, 2.0); ex = -ts / (1 + ts)**(1 + alpha)
        check('A1 alpha=%.2f tip potential: response = -t (1+t)^(-1-alpha) exactly' % alpha,
              np.abs(R - ex).max() < 1e-7, 'num %s exact %s' % (np.array2string(R, precision=6), np.array2string(ex, precision=6)))
        if alpha == 0.0:
            ctrl('A1 teeth: alpha=0 (untwisted, l=0) tip potential leaves a constant: |R(1000)| > 0.99', abs(R[-1]) > 0.99, '%.5f' % R[-1])
        else:
            check('A1 alpha=%.2f decays as t^-alpha: t^alpha R(t) -> -1 (t=1000 within 1%%)' % alpha,
                  abs(R[-1] * ts[-1]**alpha + 1) < 0.01, '%.5f' % (R[-1] * ts[-1]**alpha))
    # A2: adjoint conductance change at alpha = 0: V = kappa (e0 - e1)(e0 - e1)^T, V 1 = 0, exact -2 kappa t/(1+t)^3
    m = np.arange(M); d = 2 * m + 1.0; e = -(m[:-1] + 1.0)
    dd = np.zeros(M); de = np.zeros(M - 1); dd[0] = 1.0; dd[1] = 1.0; de[0] = -1.0
    check('A2 conductance perturbation annihilates the constant vector (V 1 = 0)', abs(dd[0] + de[0]) + abs(dd[1] + de[0]) == 0)
    R = resp_stream(d, e, dd, de, ts, 2.0); ex = -2 * ts / (1 + ts)**3
    check('A2 alpha=0 adjoint perturbation: response = -2 t/(1+t)^3 exactly (no constant)', np.abs(R - ex).max() < 1e-7,
          'num %s exact %s' % (np.array2string(R, precision=8), np.array2string(ex, precision=8)))
    # A3: chain of block (0,s), l=0 of the cover = Laguerre(alpha=a) minus a/2 at the tip site (exact identification)
    for n, s in ((2, 1), (3, 1), (3, 2), (4, 1), (4, 3)):
        a = s / n; Mm = 50; p = np.arange(Mm - 1)
        d0, e0 = chain(p + 1.0, p + 1.0 + a, 0, Mm)
        mm = np.arange(Mm); dl = 2 * mm + 1 + a; el = -np.sqrt((mm[:-1] + 1) * (mm[:-1] + 1 + a)); dl[0] -= a / 2
        # the truncation edge (last site) differs: compare away from it
        check('A3 n=%d s=%d block (0,s) l=0 = Laguerre(a) - (a/2)|0><0| (a=%.3f)' % (n, s, a),
              np.abs(d0[:-1] - dl[:-1]).max() < 1e-12 and np.abs(e0 - el).max() < 1e-12)
    # A4: rank-one tip: spectral density at the tip ~ 4 lambda^a / Gamma(1+a) (Aronszajn-Krein, 1 - (a/2)(1/a) = 1/2)
    #     => tip-potential response ~ -4 t^-a ; checked at t = 1e3, 1e4 (M = 2e5)
    ts4 = np.array([1e3, 1e4]); M4 = 200000
    for a in (0.25, 0.5, 2 / 3):
        mm = np.arange(M4); d = 2 * mm + 1 + a; e = -np.sqrt((mm[:-1] + 1) * (mm[:-1] + 1 + a)); d[0] -= a / 2
        dd = np.zeros(M4); dd[0] = 1.0; de = np.zeros(M4 - 1)
        R = resp_stream(d, e, dd, de, ts4, 0.06)
        dev = [abs(R[i] * ts4[i]**a + 4) for i in (0, 1)]
        if a >= 0.5:
            check('A4 a=%.3f Laguerre minus a/2 at tip: t^a R(t) -> -4 (t=1e4 within 3%%; moving towards -4)' % a,
                  dev[1] < 0.12 and dev[1] < dev[0], 't^a R = %.4f, %.4f' % (R[0] * ts4[0]**a, R[1] * ts4[1]**a))
        else:
            check('A4 a=%.3f Laguerre minus a/2 at tip: |t^a R + 4| shrinks per decade by 10^-a within 20%% (subleading lambda^2a)' % a,
                  abs((dev[1] / dev[0]) / 10**(-a) - 1) < 0.2, 't^a R = %.4f, %.4f; deviation ratio %.4f vs %.4f' %
                  (R[0] * ts4[0]**a, R[1] * ts4[1]**a, dev[1] / dev[0], 10**(-a)))

elif part in ('B1', 'B2'):
    M = 200000; ts = np.array([3e2, 3e3, 3e4])
    if part == 'B1':
        print('== Part B1: pull-back g_B = (x+1) e^{-x/8} on every twisted block, n = 2,3,4, sectors l = 0,-1 (M=%d)' % M)
        jobs = [(n, r, s, 'gB') for n in (2, 3, 4) for (r, s) in twisted_blocks(n)]
    else:
        print('== Part B2: profiles gA, gC, gD on the n=3 twisted blocks; diagonal blocks; offset shifts and teeth (M=%d)' % M)
        jobs = [(3, r, s, g) for g in ('gA', 'gC', 'gD') for (r, s) in twisted_blocks(3)]
    for (n, r, s, gname) in jobs:
        g = PROF[gname]
        for l in (0, -1):
            L = abs(l + (s - r) / n)
            R = block_sector_stream(n, r, s, l, g, g, ts, M)
            q, rat, pred = decade_test(R, ts, 1, 2, L)
            check('B n=%d (%d,%d) l=%d |L|=%.3f %s: R(3e4)/R(3e3) = 10^-|L| within 25%% (decay, no constant)' % (n, r, s, l, L, gname),
                  0.75 < q < 1.33, 'R=%s ratio %.4f pred %.4f t^|L|R(3e3,3e4)=%.4f,%.4f' %
                  (np.array2string(R, precision=4), rat, pred, R[1] * ts[1]**L, R[2] * ts[2]**L))
    if part == 'B2':
        one = lambda x: np.ones_like(x); zero = lambda x: np.zeros_like(x)
        # diagonal (untwisted) blocks r = s > 0: l = 0 decays as t^-2 (V 1 = 0 and V symmetric give
        # <p(lam), V p(lam)> = <p(lam) - 1, V (p(lam) - 1)> = O(lam^2), as in A2)
        for (n, r) in ((2, 1), (3, 1), (3, 2)):
            R = block_sector_stream(n, r, r, 0, gB, gB, ts, M)
            q, rat, pred = decade_test(R, ts, 1, 2, 2.0)
            check('B2 diagonal block n=%d (%d,%d) l=0 gB: decays as t^-2 within 25%%' % (n, r, r), 0.75 < q < 1.33,
                  'R=%s ratio %.4f' % (np.array2string(R, precision=4), rat))
        # common offset shift (pull-back of g = 1): L unchanged, decays; right-only shift changes L: constants -1/2, +1/2
        ts2 = np.array([1e3, 1e4]); M2 = 300000
        for (n, r, s) in ((2, 0, 1), (3, 0, 2), (3, 1, 2)):
            for l in (0, -1):
                L = abs(l + (s - r) / n)
                Rc = block_sector_stream(n, r, s, l, one, one, ts2, M2)
                q, rat, pred = decade_test(Rc, ts2, 0, 1, L)
                check('B2 common shift (pull-back of g=1) n=%d (%d,%d) l=%d: R(1e4)/R(1e3) = 10^-|L| within 30%%' % (n, r, s, l),
                      0.7 < q < 1.43, 'R=%s ratio %.4f pred %.4f' % (np.array2string(Rc, precision=4), rat, pred))
                Rr = block_sector_stream(n, r, s, l, zero, one, ts2, M2)
                sign = -1 if l == 0 else 1
                ctrl('B2 teeth: right-only shift n=%d (%d,%d) l=%d keeps a constant of sign %+d, |R(1e4)| > 0.35' % (n, r, s, l, sign),
                     sign * Rr[1] > 0.35, 'R=%s' % np.array2string(Rr, precision=4))
                ctrl('B2 teeth: right-only shift fails the decade test used above', not (0.7 < decade_test(Rr, ts2, 0, 1, L)[0] < 1.43))

elif part == 'C':
    print('== Part C: all sectors |l| <= 40 at moderate t; K-independence; n=1 block; scale deformation')
    ts = np.array([5., 20., 80., 320.]); Lc = 40
    def block_all(n, r, s, g, M, l_list):
        p = np.arange(M - 1); PL = p + r / n + 1.0; PR = p + s / n + 1.0
        out = {}
        for l in l_list:
            d, e = chain(PL, PR, l, M); dd, de = dchain(PL, PR, g(p + r / n), g(p + s / n), l, M)
            out[l] = resp_full(d, e, dd, de, ts)
        return out
    ls = list(range(-Lc, Lc + 1))
    for gname in ('gA', 'gB'):
        g = PROF[gname]
        for M in (3000,):
            o00 = block_all(1, 0, 0, g, M, ls)
            tot = sum(o00.values())
            check('C1 %s n=1 block (M=3000): first-order response vanishes, |.| < 1e-9 at t<=80 and < 1e-6 at t=320 (truncation edge)' % gname,
                  np.abs(tot[:3]).max() < 1e-9 and abs(tot[3]) < 1e-6, np.array2string(tot, precision=2))
            ctrl('C1 teeth %s: individual sectors of the n=1 block respond (|l=0 part| > 1e-3 at t=5)' % gname,
                 abs(o00[0][0]) > 1e-3, '%.4f' % o00[0][0])
    for (n, r, s) in ((2, 0, 1), (3, 0, 1), (3, 1, 2)):
        oa = block_all(n, r, s, gB, 1500, ls); ob = block_all(n, r, s, gB, 3000, ls)
        ta = sum(oa.values()); tb = sum(ob.values())
        low = sum(ob[l] for l in range(-3, 4)); high = tb - low
        check('C2 n=%d (%d,%d) gB: |l|<=40 response independent of the sites kept (1500 vs 3000): change < 1e-9 at t<=80, < 1e-6 at t=320; no ln K' % (n, r, s),
              np.abs(ta - tb)[:3].max() < 1e-9 and abs(ta - tb)[3] < 1e-6,
              'tot(3000)=%s |diff|=%s' % (np.array2string(tb, precision=5), np.array2string(np.abs(ta - tb), precision=2)))
        check('C3 n=%d (%d,%d) gB: sectors 4<=|l|<=40 contribute < 2e-3 at t>=80 and decrease' % (n, r, s),
              np.abs(high[2:]).max() < 2e-3 and abs(high[3]) < abs(high[2]), 'high=%s' % np.array2string(high, precision=5))
    # per-column bookkeeping at n = 2, 3 (all blocks; transpose symmetry H_(s,r) = H_(r,s))
    for n in (2, 3):
        col = np.zeros(len(ts))
        for r in range(n):
            for s in range(r, n):
                o = sum(block_all(n, r, s, gB, 1500, ls).values())
                col += o if r == s else 2 * o
        col = col / n   # minus n * (n=1 response), which is 0 by C1
        check('C4 n=%d per-column first-order response decreases in magnitude from t=80 to 320' % n,
              abs(col[3]) < abs(col[2]), np.array2string(col, precision=5))
    # C5 scale deformation g = Phi_0: dK = K exactly, so the response is t d/dt of the heat trace
    for (n, r, s) in ((2, 0, 1), (3, 1, 2)):
        M = 300; p = np.arange(M - 1); PL = p + r / n + 1.0; PR = p + s / n + 1.0
        ok = True
        for l in (-2, 0, 1, 3):
            d, e = chain(PL, PR, l, M); dd, de = dchain(PL, PR, PL, PR, l, M)
            ok &= np.abs(dd - d).max() < 1e-12 and np.abs(de - e).max() < 1e-12
        check('C5 n=%d (%d,%d) pull-back of the rescaling g = Phi_0 gives dK = K exactly (response = t d/dt H)' % (n, r, s), ok)
    p = np.arange(299); PL = p + 1.0; PR = p + 1.5
    d, e = chain(PL, PR, 0, 300); dd, de = dchain(PL, PR, PL, 0 * PR, 0, 300)
    ctrl('C5 teeth: rescaling one side only is not proportional to K', np.abs(dd - d).max() > 0.1)

elif part == 'E':
    import sympy as sp
    print('== Part E: Poisson limit about the constant block (theta1, theta2): area density, flux, Stokes')
    t1, t2, eps = sp.symbols('theta1 theta2 epsilon', positive=True)
    W = sp.Matrix(4, 4, lambda i, j: 0)
    w = sp.symbols('w12 w13 w14 w23 w24 w34')
    idx = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    for (i, j), s_ in zip(idx, w): W[i, j] = s_; W[j, i] = -s_
    Thb = sp.Matrix([[0, t1, 0, 0], [-t1, 0, 0, 0], [0, 0, 0, t2], [0, 0, -t2, 0]])
    omb = Thb.inv()
    check('E0 background omega_12 = -1/theta1, omega_34 = -1/theta2, Pf = 1/(theta1 theta2) = rho',
          sp.simplify(omb[0, 1] + 1 / t1) == 0 and sp.simplify(omb[2, 3] + 1 / t2) == 0
          and sp.simplify(omb[0, 1] * omb[2, 3] - omb[0, 2] * omb[1, 3] + omb[0, 3] * omb[1, 2] - 1 / (t1 * t2)) == 0)
    om = omb + eps * W
    Th1 = sp.simplify(-Thb * W * Thb)               # first order of Theta = om^{-1}
    Th = Thb + eps * Th1
    Ginv = Th * Th.T                                # G^{-1} = Theta delta Theta^T (Euclidean section)
    G = sp.simplify(Ginv.inv())
    GS = G[2:, 2:]
    dens1 = sp.simplify(sp.diff(sp.sqrt(GS.det()), eps).subs(eps, 0))
    check('E1 generic first-order deformation: d/deps sqrt(det G_Sigma) = -2 delta omega_34/theta2 (other five components drop out)',
          sp.simplify(dens1 + 2 * w[5] / t2) == 0, 'dens1 = %s' % dens1)
    ctrl('E1 teeth: the mixed components of G^{-1} on Sigma are first order nonzero for generic delta omega',
         any(sp.simplify(sp.diff(Ginv[i, j], eps).subs(eps, 0)) != 0 for i in (0, 1) for j in (2, 3)))
    Pf = lambda A: A[0, 1] * A[2, 3] - A[0, 2] * A[1, 3] + A[0, 3] * A[1, 2]
    dPf = sp.simplify(sp.diff(Pf(om), eps).subs(eps, 0))
    check('E2 first-order density: d/deps Pf(omega) = -(theta1 dw12 + theta2 dw34)/(theta1 theta2)',
          sp.simplify(dPf + (t1 * w[0] + t2 * w[5]) / (t1 * t2)) == 0, 'dPf = %s' % dPf)
    # explicit rotation-invariant delta-rho = 0 direction with Gaussian decay and nonconstant area density
    x1, x2, x3, x4 = X = sp.symbols('x1 x2 x3 x4', real=True)
    s = x1**2 + x2**2; q = x3**2 + x4**2
    k = (1 - 2 * x3**2) * sp.exp(-q)
    A = -t2 / (2 * t1) * sp.exp(-s) * k
    B4 = (1 - s) * sp.exp(-s) * x3 * sp.exp(-q); B3 = sp.Integer(0); Cc = sp.Integer(0)
    varpi = [-A * x2 + Cc * x1, A * x1 + Cc * x2, B3, B4]
    dw = sp.Matrix(4, 4, lambda i, j: sp.diff(varpi[j], X[i]) - sp.diff(varpi[i], X[j]))
    check('E3 example: theta1 dw12 + theta2 dw34 = 0 identically (delta rho = 0)', sp.simplify(t1 * dw[0, 1] + t2 * dw[2, 3]) == 0)
    on_S = {x1: 0, x2: 0}
    dw34S = sp.simplify(dw[2, 3].subs(on_S))
    check('E3 example: delta omega_34 on Sigma equals k = (1 - 2 x3^2) e^{-q} (nonconstant)', sp.simplify(dw34S - k) == 0, str(dw34S))
    flux = sp.integrate(sp.integrate(dw34S, (x3, -sp.oo, sp.oo)), (x4, -sp.oo, sp.oo))
    check('E3 example: flux of delta omega through Sigma = 0, hence delta A_G(Sigma) = 0', sp.simplify(flux) == 0, str(flux))
    vol = sp.integrate(sp.integrate(sp.simplify(dw[0, 1]), (x1, -sp.oo, sp.oo)), (x2, -sp.oo, sp.oo))
    check('E3 example: delta omega_12 integrates to 0 over each (x1,x2) plane', sp.simplify(vol) == 0, str(sp.simplify(vol)))
    # rotation invariance of the example (varpi of the stated form: A, B, C functions of (r^2, x3, x4))
    check('E3 example: A, B depend on (x1,x2) through r^2 only', all(sp.simplify(sp.diff(f, x1) * x2 - sp.diff(f, x2) * x1) == 0 for f in (A, B4)))
    # E4 generic (non-rotation-invariant) Schwartz varpi: flux through Sigma vanishes (Stokes)
    rng = np.random.default_rng(255)
    cs = [int(c) for c in rng.integers(-3, 4, size=12)]
    gauss = sp.exp(-(x1**2 + x2**2 + x3**2 + x4**2))
    vp = [(cs[3 * i] + cs[3 * i + 1] * X[(i + 1) % 4] + cs[3 * i + 2] * X[(i + 2) % 4] * X[(i + 3) % 4]) * gauss for i in range(4)]
    dw4 = sp.Matrix(4, 4, lambda i, j: sp.diff(vp[j], X[i]) - sp.diff(vp[i], X[j]))
    for pt in ((0, 0), (sp.Rational(1, 2), -1)):
        f4 = sp.simplify(dw4[2, 3].subs({x1: pt[0], x2: pt[1]}))
        fl = sp.integrate(sp.integrate(sp.expand(f4), (x3, -sp.oo, sp.oo)), (x4, -sp.oo, sp.oo))
        check('E4 generic Schwartz varpi (coeffs %s): flux of delta omega through {x1,x2}=%s is 0' % (cs, pt), sp.simplify(fl) == 0, str(fl))
    vol4 = sp.integrate(sp.expand(t1 * dw4[0, 1] + t2 * dw4[2, 3]), (x1, -sp.oo, sp.oo), (x2, -sp.oo, sp.oo), (x3, -sp.oo, sp.oo), (x4, -sp.oo, sp.oo))
    check('E5 generic Schwartz varpi: the integral of the first-order density change over R^4 vanishes', sp.simplify(vol4) == 0, str(vol4))
    dens_loc = sp.simplify(dw4[2, 3].subs({x1: 0, x2: 0, x3: 0, x4: 0}))
    print('   E4 local value of delta omega_34 at the origin of Sigma:', dens_loc)
    # teeth: flux-carrying directions
    R_ = sp.symbols('R', positive=True); rr, ph = sp.symbols('r phi', positive=True)
    cconst = sp.symbols('c', nonzero=True)
    vS = [-cconst * x4 / 2, cconst * x3 / 2]                 # constant relative rescaling on Sigma: delta omega_34 = c
    d34 = sp.diff(vS[1], x3) - sp.diff(vS[0], x4)
    discflux = sp.integrate(sp.integrate(d34.subs({x3: rr * sp.cos(ph), x4: rr * sp.sin(ph)}) * rr, (rr, 0, R_)), (ph, 0, 2 * sp.pi))
    ctrl('E-T1 teeth: constant relative rescaling carries flux c pi R^2 through a disc of Sigma', sp.simplify(discflux - cconst * sp.pi * R_**2) == 0, str(discflux))
    vS2 = [-x4 / (1 + q), x3 / (1 + q)]                     # restriction decaying like 1/R
    d34b = sp.simplify(sp.diff(vS2[1], x3) - sp.diff(vS2[0], x4))
    fl2 = sp.integrate(sp.integrate(d34b.subs({x3: rr * sp.cos(ph), x4: rr * sp.sin(ph)}) * rr, (rr, 0, sp.oo)), (ph, 0, 2 * sp.pi))
    ctrl('E-T2 teeth: a restriction of varpi decaying like 1/R carries flux 2 pi through Sigma', sp.simplify(fl2 - 2 * sp.pi) == 0, 'dw34 = %s, flux = %s' % (d34b, fl2))

print('runtime %.0f s' % (time.time() - T0))
print('SUMMARY part %s: %d PASS, %d FAIL, %d controls fired' % (part, NPASS, NFAIL, NCTRL))
if NFAIL == 0: print('ALL 255 PART %s CHECKS PASSED' % part)
sys.exit(1 if NFAIL else 0)
