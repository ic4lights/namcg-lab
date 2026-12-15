"""Item 215 r2: symbolic general-jet verification of the pointwise first-order formulas at a point of Sigma on a
GENERAL radial block background (F = F0 + F1 r^2, b a general 2-jet: 8 symbolic parameters; only F0 > 0 and b0 > 0 are assumed, the
other six are real symbols of either sign), including
(T) D[tau_Omega] = -D[R_ijij] (frame-transported J and fixed matrix-index J).

Directions.  Every quantity at the origin uses only the x-degree <= 2 jet of d(varpi).  Gauge-fixed cubic one-forms
varpi = (0, v2, v3, v4) with v2 = monomials containing x1, v3 = monomials containing x1 or x2, v4 = monomials
containing x1, x2 or x3 (degree 1..3) parametrise the closed 2-form jets of degree <= 2 bijectively
(15 + 25 + 31 = 71 = 140 - 69); delta rho = 0 through x-degree 2 is solved for the 15 coefficients of v2
(unique solution, rational in the background parameters), leaving 56 free coefficients: the space of second-order
jets at the point of closed first-order directions with delta rho = 0 (dimension 56).

Linearity.  All data are first order in t (t-degree <= 1 truncation is exact) and the t^1 parts of G, G^-1, Theta,
rho, sqrt(G_Sigma) and of every curvature are linear in d(varpi); the delta-rho solution is linear in the free
coefficients.  Hence D[Q] is a linear form in the 56 free coefficients with coefficients rational in the 8 background
parameters, and an identity between such forms holds for every direction iff it holds on the 56 basis directions.
Each basis direction is computed with the 8 background parameters symbolic (field QQ(F0,...,b44)); a random rational
combination of 8 of them is computed separately and compared with the combined basis data (linearity check).

Usage: python sym215_r2.py [workers]   (default 12 worker processes; SYM_SEED selects the combination)
"""
import os, sys, time, random
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sympy as sp

X = sp.symbols('x1 x2 x3 x4')
x1, x2, x3, x4 = X
F0, b0 = sp.symbols('F0 b0', positive=True)
F1, b3, b4, b33, b34, b44 = sp.symbols('F1 b3 b4 b33 b34 b44', real=True)
BG = (F0, F1, b0, b3, b4, b33, b34, b44)
r2 = x1**2 + x2**2
FE = F0 + F1 * r2
BE = b0 + b3 * x3 + b4 * x4 + b33 * x3**2 / 2 + b34 * x3 * x4 + b44 * x4**2 / 2
KEYS = ('DR', 'DRijij', 'DRii', 'DRS', 'Dtau', 'Dtaufix', 'da', 'lpw', 'Jt', 'lapdab2')


def gauge_basis():
    monos = sorted(sp.itermonomials(X, 3), key=sp.default_sort_key)
    deg = lambda m: sp.Poly(m, *X).degree_list()
    p1, pf = [], []
    for comp in (1, 2, 3):
        for m in monos:
            if m == 1:
                continue
            d = deg(m)
            if (comp == 1 and d[0] >= 1) or (comp == 2 and d[0] + d[1] >= 1) or (comp == 3 and d[0] + d[1] + d[2] >= 1):
                (p1 if comp == 1 else pf).append((comp, m))
    return p1, pf


def direction(coeffs):
    """coeffs: list of 56 rationals for the free coefficients; returns fixed-volume varpi (background symbolic)."""
    p1, pf = gauge_basis()
    ks = sp.symbols('k0:%d' % len(p1))
    v = [sp.Integer(0)] * 4
    for k, (comp, m) in zip(ks, p1):
        v[comp] += k * m
    for c, (comp, m) in zip(coeffs, pf):
        v[comp] += c * m
    dw34 = sp.diff(v[3], x3) - sp.diff(v[2], x4)
    dw12 = sp.diff(v[1], x1) - sp.diff(v[0], x2)
    P = sp.Poly(sp.expand(-(FE * dw34 + BE * dw12)), *X)
    eqs = [c for mono, c in P.terms() if sum(mono) <= 2]
    sol = sp.solve(eqs, ks, dict=True)
    assert len(sol) == 1 and len(sol[0]) == len(ks)
    return [sp.expand(sp.sympify(e).subs(sol[0])) for e in v]


def data(coeffs):
    import jet211 as jt
    import jet215 as J5
    v = direction(coeffs)
    J = jt.Jets(list(BG))
    f, bb, omb = jt.background(J, FE, BE)
    dom = jt.d_of_oneform(J, v)
    om, Th, G, Gi, rho = jt.fields(J, omb, dom)
    assert all(m[4] == 0 for m in rho.monoms()), 'delta rho != 0'
    s0, s1 = jt.sigma_density(J, G)
    Rlo = J5.riemann_low(J, G, Gi)
    nd = J5.normal_data(J, G, Gi, Rlo)
    RS = J5.sigma_curvature(J, G)
    out = {'DR': jt.Dof(J, s0, s1, nd['R']), 'DRijij': jt.Dof(J, s0, s1, nd['Rijij']),
           'DRii': jt.Dof(J, s0, s1, nd['Rii']), 'DRS': jt.Dof(J, s0, s1, RS)}
    for mode, key in (('frame', 'Dtau'), ('fixed', 'Dtaufix')):
        (t0, t1), _, _ = J5.connection_curvature_tau(J, om, Th, G, Gi, nd['N'], mode)
        out[key] = sp.factor(s0 * t1 + s1 * t0)
        out['tau0_' + mode] = sp.simplify(t0)
    jd = J5.jet_data({'J': J, 'dom': dom}, FE, BE)
    out.update(da=sp.simplify(jd['da']), lpw=sp.simplify(jd['lap_perp_w']), Jt=sp.simplify(jd['Jt']),
               lapdab2=sp.simplify(jd['lap_da_b2']), s1=sp.simplify(s1), Rn0=sp.simplify(J.K.to_sympy(J.at(nd['Rijij'], 0))))
    return {k: (str(v) if not isinstance(v, str) else v) for k, v in out.items()}


def job(i_coeffs):
    i, coeffs = i_coeffs
    t = time.time()
    d = data(coeffs)
    return i, d, time.time() - t


def main():
    T0 = time.time()
    workers = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    p1, pf = gauge_basis()
    n = len(pf)
    print('gauge-fixed parametrisation: %d coefficients solved by delta rho = 0, %d free' % (len(p1), n))
    rng = random.Random(int(os.environ.get('SYM_SEED', '2151')))
    sub = sorted(rng.sample(range(n), 8))
    comb = [sp.Rational(rng.choice([-1, 1]) * rng.randint(1, 9), rng.randint(1, 7)) if j in sub else 0 for j in range(n)]
    print('linearity check: random rational combination of basis directions %s' % sub)
    tasks = [(n, comb)] + [(i, [1 if j == i else 0 for j in range(n)]) for i in range(n)]
    from multiprocessing import Pool
    with Pool(workers) as pool:
        res = dict((i, (d, dt)) for i, d, dt in pool.imap_unordered(job, tasks))
    print('computed %d directions (56 basis + 1 combination); per-direction time: basis max %.1fs, sum %.1fs; combination %.1fs; wall %.1fs'
          % (len(res), max(res[i][1] for i in range(n)), sum(res[i][1] for i in range(n)), res[n][1], time.time() - T0))
    S = lambda s: sp.sympify(s, locals={str(b): b for b in BG})
    assert all(S(str(b)) == b for b in BG)
    basis = [{k: S(res[i][0][k]) for k in KEYS} for i in range(n)]
    cmb = {k: S(res[n][0][k]) for k in KEYS}
    PASS = FAIL = CTRL = DEAD = 0

    def ok(c, msg):
        nonlocal PASS, FAIL
        if c: PASS += 1; print('  ok:', msg)
        else: FAIL += 1; print('  FAIL:', msg)

    def ctl(c, msg):
        nonlocal CTRL, DEAD
        if c: CTRL += 1; print('  control FIRED:', msg)
        else: DEAD += 1; print('  control DEAD:', msg)

    z = lambda e: sp.cancel(sp.together(e)) == 0
    base = lambda d: -16 * F1 / F0**3 * d['da']
    pred = {'R': lambda d: d['DR'] - (base(d) - 2 * d['Jt'] / F0**2),
            'Rn': lambda d: d['DRijij'] - (base(d) - 2 * b0 * d['lpw'] / F0**2),
            'Ri': lambda d: d['DRii'] - (base(d) - d['Jt'] / F0**2 - b0 * d['lpw'] / F0**2 + d['lapdab2'] / 2),
            'RS': lambda d: d['DRS'] + d['lapdab2'],
            'T': lambda d: d['Dtau'] + d['DRijij'],
            'Tfix': lambda d: d['Dtaufix'] - d['Dtau']}
    print('S1 general background (8 symbols), all 56 basis directions')
    for name, fn in pred.items():
        bad = [i for i in range(n) if not z(fn(basis[i]))]
        ok(not bad, '(%s) holds identically on every basis direction%s' % (name, '' if not bad else ' FAILS at %s' % bad))
    tau0 = {res[i][0]['tau0_frame'] for i in range(n)} | {res[i][0]['tau0_fixed'] for i in range(n)}
    Rn0 = {res[i][0]['Rn0'] for i in range(n)}
    ok(len(tau0) == 1 and len(Rn0) == 1 and z(S(tau0.pop()) + S(Rn0.pop())),
       'background: tau_Omega = -R_ijij at t^0 (both J), R_ijij = %s' % res[0][0]['Rn0'])
    ok(z(S(res[0][0]['Rn0']) + 8 * F1 / F0**3), 'background: R_ijij = -8 F1/F0^3 on Sigma')
    print('S2 linearity: random combination of 8 basis directions (independent computation)')
    for k in KEYS:
        ok(z(cmb[k] - sum(c * b[k] for c, b in zip(comb, basis))), 'combination datum %s = combination of basis data' % k)
    for name, fn in pred.items():
        ok(z(fn(cmb)), '(%s) holds on the combination' % name)
    print('S3 teeth')
    ctl(any(not z(b['Dtau']) for b in basis), 'D[tau] is not identically zero on the basis (T is not vacuous)')
    ctl(any(not z(b['Dtau'] - b['DRijij']) for b in basis), 'sign-flipped relation D[tau] = +D[R_ijij] is rejected')
    ctl(any(not z(b['Dtau'] + b['DRijij'] - b['Jt'] / F0**2) for b in basis),
        'relation perturbed by Jt/F0^2 (the R_G - R_ijij difference) is rejected')
    ctl(any(not z(b['Dtau'] + b['DR']) for b in basis), 'D[tau] = -D[R_G] is rejected (tau tracks R_ijij, not R_G)')
    ctl(any(not z(b['DRijij'] - base(b)) for b in basis), 'dropping the lpw term of (Rn) is rejected')
    ctl(all(any(not z(b[k]) for b in basis) for k in ('da', 'lpw', 'Jt', 'lapdab2')),
        'every term of the formulas (delta a, Delta_perp dw34, Jt, Delta_par(da/b^2)) is exercised by the basis')
    M = sp.Matrix([[b[k] for k in ('da', 'lpw', 'Jt')] for b in basis])
    ctl(M.subs({F0: 2, F1: -3, b0: 3, b3: 1, b4: -2, b33: 5, b34: 1, b44: 7}).rank() == 3,
        'delta a, Delta_perp dw34 and Jt are linearly independent linear forms on the jet space')
    print('checks PASS=%d FAIL=%d | CONTROLS fired=%d dead=%d' % (PASS, FAIL, CTRL, DEAD))
    good = FAIL == 0 and DEAD == 0
    print('SYM215-R2', 'PASS' if good else 'FAIL', '(PASS=%d FAIL=%d) elapsed %.1fs' % (PASS, FAIL, time.time() - T0))
    return 0 if good else 1


if __name__ == '__main__':
    sys.exit(main())
