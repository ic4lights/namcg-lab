# -*- coding: utf-8 -*-
"""Item 172 numerics: localized defect operators W(P)W(h) on the rank-4 chart at the recorded frame
(p_*=0, zeta_*=(r_*/l,0)), for the recorded defect symbols P and the chart (h = chi o x) and frozen
(h = chi o M) localizers of the window profile chi = eta_delta(|z-z_*|/s) eta_delta(|w-w_*|/t).
Everything is computed in u = R(y-y_*): {.,.}_y = eps {.,.}_u, dmu = (2pi)^-2 d^4y = (2pi)^-2 eps^-2 d^4u.
Normalisation r_*=1, t=1, s=sigma, l=eps*sigma (every recorded quantity depends on (sigma, eps) and an
overall power of t only). Checks:
  C1  sharp window integrals G_P(s,t) and G_P(s',t') vs the recorded closed forms (coordinate: appH L769-785;
      model: L673-681, L733-735, L771 implied a_0 value);
  C2  layer-cake identity ||W(Ph)||^2 = int int G_P(S,T) dnu(S) dnu(T) with the recorded closed forms;
  C3  cross-term identity 2Re<Ph,B_1(P,h)> = -int {R,I} h^2 (complex P = r_02, drift);
  C4  the two-sided bound  G(W) + X1 - 2c||B>=2|| <= ||W(P)W(h)||^2 <= G(W') + X1 + 2c||B>=2|| + ||B>=1||^2;
  C5  relative error |N/G(W) - 1| at delta = eps over an (sigma, eps) grid;
  T1-T4 teeth (see the printed headers).
Run from the repo root:  python proposals/172-a-rank4-localized-coordinate-symbols/num172.py [quick]"""
import sys, itertools, math
import numpy as np
import sympy as sp

PART = sys.argv[1] if len(sys.argv) > 1 else 'all'
QUICK = PART == 'quick'
uz1, uz2, up1, up2 = U = sp.symbols('uz1 uz2 up1 up2', real=True)
tau = sp.Symbol('tau', positive=True)
sig_s, eps_s, del_s = sp.symbols('sigma epsilon delta', positive=True)

# ---- smooth step eta (1 on (-inf,0], 0 on [1,inf)) and K(tau)=eta((sqrt(tau)-1)/delta), derivatives in tau ----
T_ = sp.Symbol('T_', positive=True)
f = lambda a: sp.exp(-1 / a)
eta = f(1 - T_) / (f(1 - T_) + f(T_))
eta_d = [sp.lambdify(T_, sp.diff(eta, T_, k), 'numpy') for k in range(5)]
def eta_k(k, x):
    x = np.asarray(x, dtype=float); out = np.zeros_like(x)
    m = (x > 0) & (x < 1)
    with np.errstate(over='ignore', invalid='ignore', divide='ignore'):
        out[m] = eta_d[k](x[m])
    if k == 0:
        out[x <= 0] = 1.0
    return np.nan_to_num(out)
# K(tau) = eta((sqrt(tau)-1)/delta): d^k/dtau^k via Faa di Bruno computed symbolically with abstract eta
E = sp.Function('E')
Kexpr = E((sp.sqrt(tau) - 1) / del_s)
Kd_sym = [sp.diff(Kexpr, tau, k) for k in range(5)]
CUR = {'delta': 0.1}
def _build_K():
    funcs = []
    for k in range(5):
        ex = Kd_sym[k]
        reps = {}
        for sb in ex.atoms(sp.Subs):
            order = sb.expr.derivative_count if isinstance(sb.expr, sp.Derivative) else 0
            reps[sb] = sp.Function('E%d' % order)(sb.point[0])
        ex = ex.xreplace(reps)
        ex = ex.replace(lambda e: isinstance(e, sp.Function) and e.func == E, lambda e: sp.Function('E0')(e.args[0]))
        mods = {'E%d' % j: (lambda j: (lambda x: eta_k(j, x)))(j) for j in range(5)}
        g = sp.lambdify((tau, del_s), ex, [mods, 'numpy'])
        funcs.append((lambda g: (lambda x: g(x, CUR['delta'])))(g))
    return funcs
KF = _build_K()
def make_K(delta):
    CUR['delta'] = delta
    return KF

# ---- multi-indices and Moyal assembly in u (unit bivector, zeta_j paired with p_j) ----
def moyal_terms(n):
    """list of (coef, alpha_f, alpha_g) with B_n(f,g) = sum coef * d^alpha_f f * d^alpha_g g."""
    out = []
    for m in itertools.product(range(n + 1), repeat=4):
        if sum(m) != n: continue
        m1, m2, m3, m4 = m      # (z1 x p1), (z2 x p2), (p1 x z1), (p2 x z2)
        coef = (1j / 2) ** n / math.factorial(n) * math.factorial(n) / (math.factorial(m1) * math.factorial(m2) * math.factorial(m3) * math.factorial(m4)) * (-1) ** (m3 + m4)
        out.append((coef, (m1, m2, m3, m4), (m3, m4, m1, m2)))
    return out
MT = {n: moyal_terms(n) for n in range(1, 5)}

def dsym(expr, alpha):
    for var, k in zip(U, alpha):
        if k: expr = sp.diff(expr, var, k)
    return expr

# ---- symbols P(u) at the frame, normalised r_*=1, t=1, s=sigma, l=eps sigma ----
def symbols_P(sigma, eps):
    t = 1.0; r = 1.0; s = sigma; l = eps * sigma
    up_dot = uz1 * up1 + uz2 * up2
    a0 = -t * up1; a2 = -r - s * uz1
    x20 = -sigma * t * up_dot
    P = {
        'S-defect l^2/2': sp.Float(l ** 2 / 2),
        'a_0': a0,
        'x2_0 (N_0)': x20,
        'r_00': sp.expand(2 * a0 * x20 + x20 ** 2 + l ** 2 / 2),
        'r_02': sp.expand(x20 * a2 + sp.I * l / 2 * (-s * uz1)),
        'drift': sp.expand(sp.I * l / 2 * (-s * uz1)),
    }
    return P, dict(t=t, r=r, s=s, l=l)

def closed_forms(name, kind, S, T, l, r):
    """recorded closed forms G_P(S,T) (coordinate: kind='chart'; model: kind='frozen')."""
    if kind == 'chart':
        Lam = math.log(r * r / (r * r - S * S)); lam = S * S / (r * r)
        if name.startswith('S-defect'): return l * l * T * T / 16 * Lam
        if name == 'a_0': return r * r * S * S * T ** 4 / (16 * l * l * (r * r - S * S) ** 2)
        if name == 'r_02': return (r * r * T * T * (2 * l * l + T * T) / (32 * l * l) * Lam
                                   + S * S * T * T * (S * S * T * T - 2 * r * r * T * T - l * l * S * S - 4 * l * l * r * r) / (64 * l * l * r * r))
        if name == 'r_00': return ((2 * l ** 4 * T * T + 2 * l * l * T ** 4 + T ** 6) / (32 * l * l) * Lam
                                   + S * S * T ** 4 / (192 * l * l * (r * r - S * S) ** 4) * (-12 * l * l * r * r * (r * r - S * S) ** 2
                                   + T * T * (-6 * r ** 6 + 29 * r ** 4 * S * S - 16 * r * r * S ** 4 + 2 * S ** 6)))
        if name == 'drift': return T * T * r * r / 16 * (Lam - lam - lam * lam / 4)
    else:
        if name.startswith('S-defect'): return l * l * S * S * T * T / (16 * r * r)
        if name == 'a_0': return S * S * T ** 4 / (16 * l * l * r * r)
        if name == 'r_02': return S ** 4 * T * T / (64 * r * r) + S ** 4 * T ** 4 / (32 * l * l * r * r) + S ** 6 * T ** 4 / (96 * l * l * r ** 4)
        if name == 'r_00': return S * S * T * T / (96 * l * l * r ** 6) * (6 * l ** 4 * r ** 4 + 3 * l * l * r * r * S * S * T * T + S * S * T ** 4 * (4 * r * r + S * S))
        if name == 'drift': return S ** 4 * T * T / (64 * r * r)
    return None

# ---- quadrature in (u_zeta, q), q=(1+sig_h conj(u_zeta)) u_p ----
def grid(delta, sig_h, nin, ncol, nth1, nth2):
    gl_in = np.polynomial.legendre.leggauss(nin); gl_c = np.polynomial.legendre.leggauss(ncol)
    def rad(a, b, gl):
        x, w = gl; return (a + b) / 2 + (b - a) / 2 * x, (b - a) / 2 * w
    blocks = {}
    th1 = 2 * np.pi * np.arange(nth1) / nth1; w1 = np.full(nth1, 2 * np.pi / nth1)
    th2 = 2 * np.pi * np.arange(nth2) / nth2; w2 = np.full(nth2, 2 * np.pi / nth2)
    radial = {'I': (0.0, 1.0, gl_in), 'C': (1.0, 1.0 + delta, gl_c)}
    for b1 in 'IC':
        for b2 in 'IC':
            r1, wr1 = rad(*radial[b1]); r2, wr2 = rad(*radial[b2])
            R1, TH1, R2, TH2 = np.meshgrid(r1, th1, r2, th2, indexing='ij')
            W = np.einsum('a,b,c,d->abcd', wr1 * r1, w1, wr2 * r2, w2)
            Z1 = R1 * np.cos(TH1); Z2 = R1 * np.sin(TH1)
            Q1 = R2 * np.cos(TH2); Q2 = R2 * np.sin(TH2)
            # u_p = q / (1 + sig_h conj(u_zeta)) (complex)
            den = (1 + sig_h * Z1) - 1j * sig_h * Z2
            upc = (Q1 + 1j * Q2) / den
            W = W / np.abs(den) ** 2
            blocks[b1 + b2] = dict(uz1=Z1.ravel(), uz2=Z2.ravel(), up1=upc.real.ravel(), up2=upc.imag.ravel(), w=W.ravel())
    return blocks

SH = sp.Symbol('sig_h', real=True)
def h_symbolic():
    K = sp.Function('K')
    rho1sq = uz1 ** 2 + uz2 ** 2
    qre = (1 + SH * uz1) * up1 + SH * uz2 * up2
    qim = (1 + SH * uz1) * up2 - SH * uz2 * up1
    rho2sq = sp.expand(qre ** 2 + qim ** 2)
    return K(rho1sq) * K(rho2sq), K

_HCACHE = {}
def lambdify_h_derivs(sig_h, alphas, Kf):
    hexpr, K = h_symbolic()
    mods = {'K%d' % j: (lambda j: (lambda x: KF[j](x)))(j) for j in range(5)}
    out = {}
    for al in alphas:
        if al not in _HCACHE:
            ex = dsym(hexpr, al)
            reps = {}
            for sb in ex.atoms(sp.Subs):
                order = sb.expr.derivative_count if isinstance(sb.expr, sp.Derivative) else 0
                reps[sb] = sp.Function('K%d' % order)(sb.point[0])
            ex = ex.xreplace(reps)
            ex = ex.replace(lambda e: isinstance(e, sp.Function) and e.func == K, lambda e: sp.Function('K0')(e.args[0]))
            _HCACHE[al] = sp.lambdify(U + (SH,), ex, [mods, 'numpy'])
        out[al] = (lambda g, sh: (lambda *a: g(*a, sh)))(_HCACHE[al], sig_h)
    return out

def evaluate(sigma, eps, delta, kind, names=None, res=None):
    sp_ = sigma * (1 + delta)          # angular resolution follows sigma' = (1+varpi) sigma (rational in the zeta angle)
    res = res or ((10, 18, 24, 12) if kind == 'frozen' else ((12, 18, 32, 12) if sp_ < 0.5 else ((12, 18, 64, 12) if sp_ < 0.7 else (12, 18, 160, 12))))
    P, par = symbols_P(sigma, eps)
    names = names or list(P)
    sig_h = sigma if kind == 'chart' else 0.0
    Kf = make_K(delta)
    alphas = set([(0, 0, 0, 0)])
    for n in range(1, 5):
        for c, af, ag in MT[n]: alphas.add(ag)
    hd = lambdify_h_derivs(sig_h, sorted(alphas), Kf)
    blocks = grid(delta, sig_h, *res)
    pref = 1 / ((2 * np.pi) ** 2 * eps ** 2)       # dmu = pref d^4u
    results = {}
    HC = {bn: {} for bn in blocks}
    def hget(bn, ag):
        if ag not in HC[bn]:
            B = blocks[bn]
            HC[bn][ag] = np.broadcast_to(np.asarray(hd[ag](B['uz1'], B['uz2'], B['up1'], B['up2']), dtype=float), B['w'].shape)
        return HC[bn][ag]
    for nm in names:
        Pe = P[nm]
        deg = sp.Poly(Pe, *U).total_degree() if Pe.free_symbols else 0
        dP = {}
        for n in range(1, deg + 1):
            for c, af, ag in MT[n]:
                if af not in dP: dP[af] = sp.lambdify(U, dsym(Pe, af), 'numpy')
        Pf = sp.lambdify(U, Pe, 'numpy')
        Rp, Ip = sp.re(Pe), sp.im(Pe)
        RI = sp.lambdify(U, sum(sp.diff(Rp, U[j]) * sp.diff(Ip, U[j + 2]) - sp.diff(Rp, U[j + 2]) * sp.diff(Ip, U[j]) for j in range(2)), 'numpy')
        acc = dict(GW=0.0, GWp=0.0, Ph2=0.0, N=0.0, X1=0.0, X1direct=0.0, B2p=0.0, B1p=0.0, cross2=0.0, collarP2=0.0)
        for bn, B in blocks.items():
            args = (B['uz1'], B['uz2'], B['up1'], B['up2']); w = B['w']
            Pv = np.broadcast_to(np.asarray(Pf(*args), dtype=complex), w.shape)
            h = hget(bn, (0, 0, 0, 0))
            acc['GWp'] += np.sum(w * np.abs(Pv) ** 2)
            if bn == 'II': acc['GW'] += np.sum(w * np.abs(Pv) ** 2)
            Ph = Pv * h
            acc['Ph2'] += np.sum(w * np.abs(Ph) ** 2)
            Bs = {}
            for n in range(1, deg + 1):
                tot = np.zeros(w.shape, dtype=complex)
                if bn != 'II':
                    for c, af, ag in MT[n]:
                        dpv = np.asarray(dP[af](*args), dtype=complex)
                        if np.all(dpv == 0): continue
                        tot += c * eps ** n * dpv * hget(bn, ag)
                Bs[n] = tot
            Bge1 = sum(Bs.values()) if Bs else np.zeros(w.shape)
            Bge2 = sum(Bs[n] for n in Bs if n >= 2) if Bs else np.zeros(w.shape)
            full = Ph + Bge1
            acc['N'] += np.sum(w * np.abs(full) ** 2)
            acc['B1p'] += np.sum(w * np.abs(Bge1) ** 2)
            acc['B2p'] += np.sum(w * np.abs(Bge2) ** 2)
            acc['cross2'] += 2 * np.sum(w * np.real(np.conj(Ph) * Bge2))
            if 1 in Bs: acc['X1direct'] += 2 * np.sum(w * np.real(np.conj(Ph) * Bs[1]))
            acc['X1'] += -eps * np.sum(w * np.asarray(RI(*args), dtype=float) * h ** 2)
            if bn != 'II': acc['collarP2'] += np.sum(w * np.abs(Ph) ** 2)
        for k in acc: acc[k] *= pref
        acc['deg'] = deg
        results[nm] = acc
    return results, par

def partC():
    print('=== C1/C2: sharp window integrals and layer-cake vs recorded closed forms ===')
    cases = [(0.3, 0.2, 0.2), (0.6, 0.1, 0.1)] if QUICK else [(0.1, 0.4, 0.4), (0.3, 0.2, 0.2), (0.6, 0.1, 0.1), (0.6, 0.05, 0.3)]
    worstC1 = 0.0; worstC2 = 0.0; worstC3 = 0.0; allC4 = True
    for sigma, eps, delta in cases:
        for kind in ('chart', 'frozen'):
            res, par = evaluate(sigma, eps, delta, kind)
            s, t, l, r = par['s'], par['t'], par['l'], par['r']
            for nm, a in res.items():
                cf = closed_forms(nm, kind, s, t, l, r)
                cfp = closed_forms(nm, kind, s * (1 + delta), t * (1 + delta), l, r) if cf is not None else None
                # layer cake with the closed forms: nu = -d(H^2) on [1,1+delta]
                line = '%-6s sig=%.2f eps=%.2f del=%.2f %-15s' % (kind, sigma, eps, delta, nm)
                if cf is not None and (kind == 'frozen' or s * (1 + delta) < r):
                    e1 = abs(a['GW'] / cf - 1); e1p = abs(a['GWp'] / cfp - 1)
                    worstC1 = max(worstC1, e1, e1p)
                    xg, wg = np.polynomial.legendre.leggauss(40)
                    rho = 1 + delta * (xg + 1) / 2; wr = delta / 2 * wg
                    dens = -2 * eta_k(0, (rho - 1) / delta) * eta_k(1, (rho - 1) / delta) / delta
                    lc = sum(wr[i] * dens[i] * wr[j] * dens[j] * closed_forms(nm, kind, s * rho[i], t * rho[j], l, r)
                             for i in range(len(rho)) for j in range(len(rho)))
                    e2 = abs(a['Ph2'] / lc - 1); worstC2 = max(worstC2, e2)
                    line += ' G(W) num/rec-1=%.1e G(W\') num/rec-1=%.1e layer-cake rel=%.1e' % (e1, e1p, e2)
                if a['deg'] >= 1 and abs(a['X1']) > 0:
                    e3 = abs(a['X1direct'] - a['X1']) / max(abs(a['X1']), 1e-300); worstC3 = max(worstC3, e3)
                    line += ' X1 direct/identity rel=%.1e' % e3
                c = math.sqrt(max(a['GWp'] - a['GW'], 0)); bge2 = math.sqrt(a['B2p'])
                lo = a['GW'] + a['X1'] - 2 * c * bge2; hi = a['GWp'] + a['X1'] + 2 * c * bge2 + a['B1p']
                ok = lo <= a['N'] * (1 + 1e-9) and a['N'] <= hi * (1 + 1e-9)
                allC4 &= ok
                line += ' C4 %s' % ok
                print(line)
    print('C1 worst rel. deviation from recorded closed forms: %.2e' % worstC1)
    print('C2 worst layer-cake rel. deviation: %.2e' % worstC2)
    print('C3 worst cross-term identity rel. deviation: %.2e' % worstC3)
    print('C4 two-sided bound holds on all cases:', allC4)
    assert worstC1 < 1e-6 and worstC2 < 1e-6 and worstC3 < 1e-6 and allC4
    print('PART C PASSED')

def partC5(varpis=(1.0, 0.5), do_b=True):
    print('=== C5: residual of the exact layer-cake average, R = (N - Gbar - X_P)/Gbar with Gbar = ||W(Ph)||^2 ===')
    print('    (Gbar equals the layer-cake average of the recorded closed forms, checked in C2; X_P = bracket term)')
    print('    bound: |N - Gbar - X_P| <= 2 c ||B>=2|| + ||B>=1||^2 ; expected scaling at fixed varpi: eps^2')
    sigmas = (0.3,) if QUICK else (0.1, 0.3, 0.6)
    epss = (0.2, 0.1) if QUICK else (0.1, 0.05, 0.025)
    table = {}
    ok_all = True
    for varpi in varpis:
        for sigma in sigmas:
            if (1 + varpi) * sigma >= 0.95:
                continue
            for eps in epss:
                for kind in ('chart', 'frozen'):
                    res, par = evaluate(sigma, eps, varpi, kind, names=['a_0', 'r_00', 'r_02', 'x2_0 (N_0)'])
                    for nm, a in res.items():
                        Rr = (a['N'] - a['Ph2'] - a['X1']) / a['Ph2']
                        c = math.sqrt(max(a['GWp'] - a['GW'], 0))
                        bnd = (2 * c * math.sqrt(a['B2p']) + a['B1p']) / a['Ph2']
                        ok = abs(Rr) <= bnd * (1 + 1e-9) + 1e-12
                        ok_all &= ok
                        table[(varpi, kind, nm, sigma, eps)] = Rr
                        print('varpi=%.2f %-6s sig=%.2f eps=%.3f %-12s R=%+.4e  R/eps^2=%+.4f  bound=%.3e  |R|<=bound %s  X_P/Gbar=%+.3e  collar Gbar/G(W)-1=%.3e'
                              % (varpi, kind, sigma, eps, nm, Rr, Rr / eps ** 2, bnd, ok, a['X1'] / a['Ph2'], a['Ph2'] / a['GW'] - 1))
    # scaling: R/eps^2 at the two smallest eps should agree within a factor 1.5 (O(eps^2) residual)
    worst = 1.0
    for (varpi, kind, nm, sigma, eps), Rr in table.items():
        e2 = eps / 2
        if (varpi, kind, nm, sigma, e2) in table and abs(Rr) > 0:
            q = (table[(varpi, kind, nm, sigma, e2)] / e2 ** 2) / (Rr / eps ** 2)
            worst = max(worst, q, 1 / q) if q > 0 else float('inf')
    print('C5 bound holds everywhere: %s; worst ratio of R/eps^2 between eps and eps/2: %.3f' % (ok_all, worst))
    assert ok_all and worst < 1.5
    if not do_b:
        return table
    print('=== C5b: varpi = eps (collar width tied to eps): residual R and collar term Gbar/G(W)-1 ===')
    for eps in ((0.2, 0.1) if QUICK else (0.2, 0.1, 0.05)):
        for kind in ('chart', 'frozen'):
            res, par = evaluate(0.3, eps, eps, kind, names=['a_0', 'r_00'])
            for nm, a in res.items():
                Rr = (a['N'] - a['Ph2'] - a['X1']) / a['Ph2']
                print('varpi=eps=%.3f %-6s sig=0.30 %-5s R=%+.4e R/eps=%+.3f  collar Gbar/G(W)-1=%.4e (/eps=%.3f)'
                      % (eps, kind, nm, Rr, Rr / eps, a['Ph2'] / a['GW'] - 1, (a['Ph2'] / a['GW'] - 1) / eps))
    return table

def partT():
    print('=== T1/T2: fixed eps, delta -> 0 (sharp-cutoff limit at fixed eps is not the window value) ===')
    for kind in ('chart', 'frozen'):
        for delta in (0.1, 0.025, 0.00625):
            res, par = evaluate(0.3, 0.1, delta, kind, names=['a_0'], res=(14, 30, 32, 16))
            a = res['a_0']
            print('%-6s sig=0.30 eps=0.100 del=%.5f a_0: N/G(W)=%.4f  G(W\')/G(W)=%.4f  N>G(W\') (tail-free bracket violated): %s  ||B>=1||^2*del/eps^2/G(W)=%.4f'
                  % (kind, delta, a['N'] / a['GW'], a['GWp'] / a['GW'], a['N'] > a['GWp'], a['B1p'] * delta / 0.01 / a['GW']))
    print('=== T3: wrong pairing of localizer and window at fixed varpi=0.5 (chart-localized N vs the two layer-cake averages) ===')
    print('    Gbar_coord = ||W(P h_chart)||^2, Gbar_model = ||W(P h_frozen)||^2 (exact layer-cake averages of the recorded values, C2)')
    for sigma in (0.3, 0.6):
        for eps in (0.1, 0.05):
            rc, _ = evaluate(sigma, eps, 0.5, 'chart', names=['r_00', 'a_0', 'x2_0 (N_0)'])
            rf, _ = evaluate(sigma, eps, 0.5, 'frozen', names=['r_00', 'a_0', 'x2_0 (N_0)'])
            for nm in rc:
                N = rc[nm]['N']; gc = rc[nm]['Ph2']; gm = rf[nm]['Ph2']
                print('sig=%.2f eps=%.3f %-12s N_chart/Gbar_coord-1=%+.3e (/eps^2=%+.2f)   N_chart/Gbar_model-1=%+.3e'
                      % (sigma, eps, nm, N / gc - 1, (N / gc - 1) / eps ** 2, N / gm - 1))
    print('=== T4: localized G1 gap for k=2,3 (N_k=0): ||W((h-h_*)a_k)||/||W(h_* a_k)|| / sigma at fixed profile delta=1 ===')
    for k in (2, 3):
        lim = g1_limit_constant(1.0, k)
        print('k=%d predicted sigma->0 limit of ratio/sig = %.4f' % (k, lim))
        for sigma in (0.0125, 0.025, 0.05, 0.1, 0.2):
            ratio = g1_gap_k2(sigma, 1.0, k)
            print('k=%d sig=%.4f  ratio=%.5f  ratio/sig=%.4f  |ratio/sig - limit|=%.2e' % (k, sigma, ratio, ratio / sigma, abs(ratio / sigma - lim)))
            assert ratio > 0
        assert abs(g1_gap_k2(0.0125, 1.0, k) / 0.0125 - lim) < 0.05 * lim
    print('T4: first-order localizer gap with N_2 = N_3 = 0 confirmed')

def main():
    np.seterr(all='ignore')
    if PART in ('all', 'quick', 'C'): partC()
    if PART in ('all', 'quick', 'C5'): partC5()
    if PART == 'C5v1': partC5((1.0,), False)
    if PART == 'C5v05': partC5((0.5,), True)
    if PART in ('all', 'T'): partT()
    print('NUMERICS DONE (part %s)' % PART)

def g1_limit_constant(delta, k=2, res=(16, 40, 32, 16)):
    """sigma->0 limit of ratio/sigma. Frozen profile Phi = Y(|u_z|) Y(|u_p|); (Phi o phi_sigma - Phi)/sigma -> D = u_z1 |u_p| Y(|u_z|) Y'(|u_p|).
    k=2 (frame, a_2 = -(1+sigma u_z1)): ||D||/||Phi||;  k=3 (a_3 = -sigma u_z2): ||u_z2 D||/||u_z2 Phi||."""
    make_K(delta)
    blocks = grid(delta, 0.0, *res)
    num = den = 0.0
    for B in blocks.values():
        rz = np.hypot(B['uz1'], B['uz2']); rp = np.hypot(B['up1'], B['up2'])
        Y1 = eta_k(0, (rz - 1) / delta); Y2 = eta_k(0, (rp - 1) / delta); Y2d = eta_k(1, (rp - 1) / delta) / delta
        m = 1.0 if k == 2 else B['uz2']
        num += np.sum(B['w'] * (m * B['uz1'] * rp * Y1 * Y2d) ** 2); den += np.sum(B['w'] * (m * Y1 * Y2) ** 2)
    return math.sqrt(num / den)

def g1_gap_k2(sigma, delta, k=2, res=(14, 40, 32, 16)):
    """||W((chi o x - chi o M) x_2)||_HS / ||W((chi o M) x_2)||_HS at the frame; x_2 = a_2 = -(1 + sigma u_z1) (r_*=1)."""
    Kf = make_K(delta)
    hc = lambdify_h_derivs(sigma, [(0, 0, 0, 0)], Kf)[(0, 0, 0, 0)]
    hf = lambdify_h_derivs(0.0, [(0, 0, 0, 0)], Kf)[(0, 0, 0, 0)]
    blocks = grid(delta * 3 + 2 * sigma / (1 - sigma), 0.0, *res)   # frozen-coordinate grid covering both supports
    num = den = 0.0
    for B in blocks.values():
        args = (B['uz1'], B['uz2'], B['up1'], B['up2']); w = B['w']
        a2 = -(1 + sigma * B['uz1']) if k == 2 else -sigma * B['uz2']
        num += np.sum(w * ((hc(*args) - hf(*args)) * a2) ** 2)
        den += np.sum(w * (hf(*args) * a2) ** 2)
    return math.sqrt(num / den)

if __name__ == '__main__':
    main()
