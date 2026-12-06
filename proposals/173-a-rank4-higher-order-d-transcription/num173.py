# -*- coding: utf-8 -*-
"""Item 173 r1: numerical checks.
 N1  kernel steps of the Wirtinger truncation bound on random Fourier pairs (with positive controls);
 N2  the Wirtinger truncation bound itself for isotropic Gaussians f=exp(-a|y|^2), g=exp(-b|y|^2) in two
     degrees of freedom, LHS from the exact Gaussian Moyal product, RHS in closed form, over a parameter grid;
     positive control: the bound with the factor 2^N removed is violated somewhere on the grid;
 N3  the window HS transcription bound for a compactly supported bump on coordinate windows, at the frame
     (w_*=0) and off the frame (w_*!=0), several (ell, r_*, s', t'), by quadrature in the one-point coordinates
     (d^4y = d^4x/(ell^2 r^2)); positive control: the closed form with the q>=1 terms dropped fails.
Run from the repo root:  python proposals/173-a-rank4-higher-order-d-transcription/num173.py
"""
import sys, itertools, math
import numpy as np
import sympy as sp
import mpmath as mp

rng = np.random.default_rng(173)
PARTS = sys.argv[1] if len(sys.argv) > 1 else 'N1N2N3'
import time, functools
print = functools.partial(print, flush=True)
T0 = time.time()
fails = 0
def report(tag, ok, expect=True):
    global fails
    good = (ok == expect)
    if not good:
        fails += 1
    print('%-78s %s%s' % (tag, 'PASS' if ok else 'FAIL', '' if good else '   <-- UNEXPECTED'))

# ---------------- N1 kernel steps
def part_N1():
    global fails
    print('--- N1 kernel steps')
    M = 200000
    a = rng.normal(size=(M, 4)) * rng.exponential(2.0, size=(M, 1)); b = rng.normal(size=(M, 4)) * rng.exponential(2.0, size=(M, 1))
    sig = a[:, 0]*b[:, 2] + a[:, 1]*b[:, 3] - a[:, 2]*b[:, 0] - a[:, 3]*b[:, 1]
    al_a = np.hypot(a[:, 0], a[:, 1]); pi_a = np.hypot(a[:, 2], a[:, 3]); al_b = np.hypot(b[:, 0], b[:, 1]); pi_b = np.hypot(b[:, 2], b[:, 3])
    report('N1a |sigma(a,b)| <= |alpha_a||pi_b| + |pi_a||alpha_b|  (2e5 samples)', bool(np.all(np.abs(sig) <= al_a*pi_b + pi_a*al_b + 1e-12)))
    report('N1b CTRL |sigma| <= |alpha_a||pi_b| alone (must FAIL)', bool(np.all(np.abs(sig) <= al_a*pi_b + 1e-12)), expect=False)
    ph = np.linspace(-40, 40, 40001)
    ok = True
    for N in range(1, 9):
        tay = sum((1j*ph)**n/math.factorial(n) for n in range(N))
        ok &= bool(np.all(np.abs(np.exp(1j*ph) - tay) <= np.abs(ph)**N/math.factorial(N)*(1+1e-12) + 1e-12))
    report('N1c |e^{i phi} - sum_{n<N}(i phi)^n/n!| <= |phi|^N/N!, N<=8', ok)
    # Wirtinger Fourier multipliers: |FT(d_zeta^k d_pbar^m h)| = 2^{-k-m}|alpha|^k|pi|^m|FT h|  (check on a plane wave)
    z1, z2, q1, q2 = sp.symbols('z1 z2 q1 q2', real=True); A1, A2, P1, P2 = sp.symbols('A1 A2 P1 P2', real=True)
    e = sp.exp(sp.I*(A1*z1 + A2*z2 + P1*q1 + P2*q2))
    dze = lambda G: (sp.diff(G, z1) - sp.I*sp.diff(G, z2))/2
    dpb = lambda G: (sp.diff(G, q1) + sp.I*sp.diff(G, q2))/2
    okm = True
    for k in range(4):
        for m in range(4):
            G = e
            for _ in range(k): G = dze(G)
            for _ in range(m): G = dpb(G)
            mult = sp.simplify(G/e)
            okm &= sp.simplify(sp.Abs(mult)**2 - ((A1**2 + A2**2)**k*(P1**2 + P2**2)**m)/4**(k + m)) == 0
    report('N1d |multiplier of d_zeta^k d_pbar^m| = 2^{-k-m}|alpha|^k|pi|^m, k,m<=3', okm)

# ---------------- N2 Gaussian truncation bound
def part_N2():
    global fails
    print('--- N2 Wirtinger truncation bound on isotropic Gaussians (2 d.o.f.)')
    y = sp.symbols('y0:4', real=True)   # zeta1, zeta2, p1, p2
    av, bv = sp.symbols('av bv', positive=True)
    def Dze(G):  return (sp.diff(G, y[0]) - sp.I*sp.diff(G, y[1]))/2
    def Dzeb(G): return (sp.diff(G, y[0]) + sp.I*sp.diff(G, y[1]))/2
    def Dp(G):   return (sp.diff(G, y[2]) - sp.I*sp.diff(G, y[3]))/2
    def Dpb(G):  return (sp.diff(G, y[2]) + sp.I*sp.diff(G, y[3]))/2
    def rep(op, G, n):
        for _ in range(n): G = op(G)
        return G
    r2 = sum(v**2 for v in y)
    fG, gG = sp.exp(-av*r2), sp.exp(-bv*r2)
    NMAX = 5
    Bn = []
    for n in range(NMAX):
        out = 0
        for m1, m2, m3 in itertools.product(range(n + 1), repeat=3):
            m4 = n - m1 - m2 - m3
            if m4 < 0: continue
            fa = rep(Dp, rep(Dpb, rep(Dzeb, rep(Dze, fG, m1), m2), m3), m4)
            gb = rep(Dzeb, rep(Dze, rep(Dp, rep(Dpb, gG, m1), m2), m3), m4)
            out += (-1)**(m3 + m4)*fa*gb/(math.factorial(m1)*math.factorial(m2)*math.factorial(m3)*math.factorial(m4))
        Bn.append(sp.expand(sp.powsimp(sp.expand(sp.I**n*out/(fG*gG)))))
    rho = sp.Symbol('rho', positive=True)
    dirs = [{y[0]: rho, y[1]: 0, y[2]: 0, y[3]: 0},
            {y[0]: rho/2, y[1]: rho/2, y[2]: -rho/2, y[3]: rho/2},
            {y[0]: 0, y[1]: 0, y[2]: rho*sp.Rational(3, 5), y[3]: rho*sp.Rational(4, 5)}]
    rad = [sp.simplify(Bk.subs(dirs[0])) for Bk in Bn]
    okrad = all(sp.simplify(Bn[k].subs(d) - rad[k]) == 0 for k in range(NMAX) for d in dirs[1:])
    report('N2a B_n(f,g)/(fg) radial (U(2) invariance), n<%d' % NMAX, okrad)
    exact = (1/(1 + av*bv))**2*sp.exp(-(av + bv)/(1 + av*bv)*rho**2)
    ser = sum(rad[k] for k in range(NMAX))*sp.exp(-(av + bv)*rho**2)
    chk = [abs(complex(sp.N((exact - sum(rad[k] for k in range(Nn))*sp.exp(-(av + bv)*rho**2)).subs({av: 0.1, bv: 0.07, rho: 0.8}))))
           for Nn in range(1, NMAX + 1)]
    report('N2b odd B_n vanish for isotropic Gaussians (B_1, B_3 = 0)', all(sp.simplify(rad[k]) == 0 for k in (1, 3)))
    report('N2b exact Gaussian product: errors fall by >5x per even step (a=0.1,b=0.07)',
           all(chk[i + 2] < 0.2*chk[i] for i in range(NMAX - 2)))
    print('     truncation errors at rho=0.8:', ['%.3e' % v for v in chk])
    radf = [sp.lambdify((rho, av, bv), rad[k], 'mpmath') for k in range(NMAX)]
    mp.mp.dps = 30
    def lhs(Nn, A, B):
        def integrand(r):
            ex = (1/(1 + A*B))**2*mp.e**(-(A + B)/(1 + A*B)*r**2)
            tr = sum(radf[k](r, A, B) for k in range(Nn))*mp.e**(-(A + B)*r**2)
            return abs(ex - tr)**2*2*mp.pi**2*r**3
        L2 = mp.sqrt(mp.quad(integrand, [0, 1, 3, 8, mp.inf]))
        return L2/(2*mp.pi)
    def radmom(k, c):  # int_{R^2} |v|^k exp(-|v|^2/c) d^2v
        return mp.pi*c**(mp.mpf(k)/2 + 1)*mp.gamma(mp.mpf(k)/2 + 1)
    def normA(k, m, A):  # (2pi)^-4 L1 of FT(d_zeta^k d_pbar^m e^{-A|y|^2})
        return (2*mp.pi)**-4*(mp.pi/A)**2*2**(-k - m)*radmom(k, 4*A)*radmom(m, 4*A)
    def normHS(k, m, B):  # ||Q(d_pbar^k d_zeta^m e^{-B|y|^2})||_HS = (2pi)^-3 ||FT||_L2
        L2sq = (mp.pi/B)**4*2**(-2*(k + m))*radmom(2*k, 2*B)*radmom(2*m, 2*B)
        return (2*mp.pi)**-3*mp.sqrt(L2sq)
    def rhs(Nn, A, B, fac=True):
        return (2**Nn if fac else 1)*sum(normA(k, Nn - k, A)*normHS(k, Nn - k, B)/(math.factorial(k)*math.factorial(Nn - k)) for k in range(Nn + 1))
    # sanity: normA(0,0) bounds sup f = 1 ; normHS(0,0) = (2pi)^-1 ||g||_L2
    report('N2c ||f||_A = 1 = sup f for the Gaussian', abs(normA(0, 0, mp.mpf('0.7')) - 1) < 1e-20)
    gl2 = mp.sqrt(mp.quad(lambda r: mp.e**(-2*mp.mpf('0.7')*r**2)*2*mp.pi**2*r**3, [0, mp.inf]))/(2*mp.pi)
    report('N2d ||Q(g)||_HS closed form = (2pi)^-1 ||g||_L2', abs(normHS(0, 0, mp.mpf('0.7')) - gl2) < 1e-20)
    grid = [mp.mpf(v) for v in ('0.05', '0.2', '0.5', '1', '2', '5')]
    worst = 0; viol_nofac = 0; rows = []
    for Nn in range(1, NMAX + 1):
        for A in grid:
            for B in grid:
                L = lhs(Nn, A, B); R = rhs(Nn, A, B); R0 = rhs(Nn, A, B, fac=False)
                worst = max(worst, L/R)
                if L > R0: viol_nofac += 1
                rows.append((Nn, float(A), float(B), float(L), float(R), float(L/R)))
    report('N2e LHS <= RHS on N=1..%d, a,b in {0.05,..,5} (%d cases); max LHS/RHS=%.4f' % (NMAX, len(rows), float(worst)), worst <= 1)
    report('N2f CTRL: bound without 2^N holds everywhere (must FAIL; %d violations)' % viol_nofac, viol_nofac == 0, expect=False)
    best = sorted(rows, key=lambda t: -t[5])[:5]
    for t in best:
        print('     tightest: N=%d a=%.2f b=%.2f LHS=%.4e RHS=%.4e ratio=%.4f' % t)

# ---------------- N3 window HS transcription bound
def part_N3():
    global fails
    print('--- N3 window HS transcription bound (compact bump)')
    X = sp.symbols('x0:4', real=True)
    x0, x1, x2, x3 = X
    def window_test(ell, rs, wstar, sp_, tp, mm, mpp, drop_q=False):
        ell = sp.nsimplify(ell)
        zz = x2 + sp.I*x3; ww = x0 + sp.I*x1
        Th = {(0, 2): ell*x2, (0, 3): ell*x3, (1, 2): ell*x3, (1, 3): -ell*x2}
        def Dk(k, F):
            out = 0
            for (i_, j_), v in Th.items():
                if i_ == k: out += v*sp.diff(F, X[j_])
                if j_ == k: out -= v*sp.diff(F, X[i_])
            return out
        Dw = lambda F: Dk(0, F) + sp.I*Dk(1, F)
        Dz = lambda F: Dk(2, F) + sp.I*Dk(3, F)
        # bump: product of radial bumps in z about z_*=(rs,0) radius sp_, and in w about w_* radius tp
        def bump(u2):  # smooth, support u2<1
            return sp.exp(-1/(1 - u2))
        uz = ((x2 - rs)**2 + x3**2)/sp_**2; uw = ((x0 - wstar.real)**2 + (x1 - wstar.imag)**2)/tp**2
        h = bump(uz)*bump(uw)
        # LHS: chart derivative d_zeta^mm d_pbar^mpp of h(x(y)), evaluated at y(x)
        z1, z2, p1, p2 = sp.symbols('z1 z2 p1 p2', real=True)
        chart = {x0: -ell*(z1*p1 + z2*p2), x1: ell*(z1*p2 - z2*p1), x2: -ell*z1, x3: -ell*z2}
        hy = h.subs(chart)
        G = hy
        for _ in range(mm): G = (sp.diff(G, z1) - sp.I*sp.diff(G, z2))/2
        for _ in range(mpp): G = (sp.diff(G, p1) + sp.I*sp.diff(G, p2))/2
        fL = sp.lambdify((z1, z2, p1, p2), G, 'numpy', cse=True)
        # closed form pieces (for the identity check) and the RHS words
        terms = []
        qs = [0] if drop_q else range(mm + 1)
        cf_total = 0
        for q in qs:
            H = h
            for _ in range(q + mpp): H = -Dz(H)/(2*ell)
            # Euler product expanded into powers of A = D_w/(2 ell)
            Asym = sp.Symbol('A')
            poly = sp.Poly(sp.prod([Asym - i_ for i_ in range(q, mm)]) if mm > q else sp.Integer(1), Asym)
            coeffs = poly.all_coeffs()[::-1]   # coeff of A^i
            words = []; Hi = H
            for i_ in range(len(coeffs)):
                words.append(Hi)
                Hi = Dw(Hi)/(2*ell)
            expr_q = sum(coeffs[i_]*words[i_] for i_ in range(len(coeffs)))
            cf_total += (-ell/zz)**mm*sp.binomial(mm, q)*(ww/zz)**q*expr_q
            terms.append((q, [sp.lambdify(tuple(X), wd, 'numpy', cse=True) for wd in words], math.factorial(mm)//math.factorial(q)))
        fC = sp.lambdify(tuple(X), cf_total, 'numpy', cse=True)
        # quadrature grid in x over the window (polar in z and w)
        n_r, n_t = 22, 26
        rr = (np.arange(n_r) + 0.5)/n_r; tt = (np.arange(n_t) + 0.5)/n_t*2*np.pi
        Rz, Tz, Rw, Tw = np.meshgrid(rr*sp_, tt, rr*tp, tt, indexing='ij')
        X2 = rs + Rz*np.cos(Tz); X3 = Rz*np.sin(Tz); X0 = wstar.real + Rw*np.cos(Tw); X1 = wstar.imag + Rw*np.sin(Tw)
        wgt = Rz*Rw*(sp_/n_r)*(2*np.pi/n_t)*(tp/n_r)*(2*np.pi/n_t)/(float(ell)**2*(X2**2 + X3**2))   # d^4y
        Zc = X2 + 1j*X3; Wc = X0 + 1j*X1
        zeta = -Zc/float(ell); pc = np.conj(Wc)/np.conj(Zc)          # p = wbar/zbar
        with np.errstate(all='ignore'):
            Lv = fL(zeta.real, zeta.imag, pc.real, pc.imag)
            Cv = fC(X0, X1, X2, X3)
        Lv = np.nan_to_num(np.asarray(Lv, dtype=complex)*np.ones_like(X0)); Cv = np.nan_to_num(np.asarray(Cv, dtype=complex)*np.ones_like(X0))
        hs = lambda arr: math.sqrt(float(np.sum(np.abs(arr)**2*wgt)))/(2*math.pi)
        lhsv = hs(Lv)
        ident_rel = hs(Lv - Cv)/max(lhsv, 1e-300)
        sup_lz = float(ell)/(rs - sp_); sup_wz = (abs(wstar) + tp)/(rs - sp_)
        rhsv = 0
        for q, wl, fq in terms:
            mx = 0
            for i_, f_ in enumerate(wl):
                with np.errstate(all='ignore'):
                    v = np.nan_to_num(np.asarray(f_(X0, X1, X2, X3), dtype=complex)*np.ones_like(X0))
                mx = max(mx, hs(v))
            rhsv += math.comb(mm, q)*sup_lz**mm*sup_wz**q*fq*mx
        return lhsv, rhsv, ident_rel
    cases = [(0.05, 1.0, 0j, 0.4, 0.3, 2, 1), (0.05, 1.0, 0j, 0.6, 0.5, 3, 0), (0.2, 2.0, 0.7 + 0.4j, 0.9, 0.5, 2, 1),
             (1.0, 3.0, -1.5 + 2j, 1.2, 0.8, 1, 2), (0.01, 0.5, 0.3j, 0.2, 0.05, 2, 0)]
    for (ell, rs, ws, sp_, tp, mm, mpp) in cases:
        L, R, idr = window_test(ell, rs, ws, sp_, tp, mm, mpp)
        report('N3a ell=%.2f r*=%.1f w*=%s s\'=%.2f t\'=%.2f m=%d m\'=%d: ident rel %.1e, LHS %.3e <= RHS %.3e'
               % (ell, rs, ws, sp_, tp, mm, mpp, idr, L, R), idr < 2e-6 and L <= R)
    L, R, idr = window_test(0.2, 2.0, 0.7 + 0.4j, 0.9, 0.5, 2, 1, drop_q=True)
    report('N3b CTRL closed form without the q>=1 terms reproduces the chart derivative (must FAIL; rel %.2e)' % idr, idr < 2e-6, expect=False)

for nm, fn in (('N1', part_N1), ('N2', part_N2), ('N3', part_N3)):
    if nm in PARTS:
        fn()
        print('[%s done at %.1f s]' % (nm, time.time() - T0))
print('SUMMARY: %s (unexpected outcomes: %d)' % ('ALL EXPECTED' if fails == 0 else 'FAILURES', fails))
sys.exit(1 if fails else 0)
